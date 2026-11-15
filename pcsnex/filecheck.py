"""Controlli sugli eseguibili: firma digitale (Authenticode) e SHA-256 per la reputazione su VirusTotal.

La firma si legge con Get-AuthenticodeSignature di PowerShell, che gestisce anche i file firmati tramite
catalogo (la gran parte dei programmi di Windows): un solo PowerShell per un gruppo di file, in un thread a
parte, così il monitor non si ferma.
"""
from __future__ import annotations

import hashlib
import json
import os
import queue
import subprocess
import threading
import urllib.error
import urllib.request
from typing import Callable

# esiti di Get-AuthenticodeSignature
SIG_OK = "Valid"
SIG_NONE = "NotSigned"
SIG_BAD = {"HashMismatch", "NotTrusted", "UnknownError", "Incompatible", "NotSupportedFileFormat"}

_PS = r"""
$ErrorActionPreference = 'SilentlyContinue'
$paths = [Console]::In.ReadToEnd() -split "`n" | Where-Object { $_.Trim() } | ForEach-Object { $_.Trim() }
$out = foreach ($p in $paths) {
  $s = Get-AuthenticodeSignature -LiteralPath $p
  $subj = ''
  if ($s.SignerCertificate) { $subj = $s.SignerCertificate.GetNameInfo('SimpleName', $false) }
  [pscustomobject]@{ p = $p; s = "$($s.Status)"; n = $subj; t = "$($s.SignatureType)" }
}
@($out) | ConvertTo-Json -Compress
"""


def check_signatures(paths: list[str], timeout: float = 60.0) -> dict[str, dict]:
    """percorso -> {"status": Valid|NotSigned|HashMismatch|..., "signer": "...", "type": Authenticode|Catalog}."""
    if not paths or os.name != "nt":
        return {}
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        res = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", _PS],
                             input="\n".join(paths), capture_output=True, text=True, timeout=timeout, creationflags=flags,
                             encoding="utf-8", errors="replace")
        data = json.loads(res.stdout.strip() or "[]")
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return {}
    if isinstance(data, dict):
        data = [data]
    out = {}
    for d in data:
        if isinstance(d, dict) and d.get("p"):
            out[d["p"]] = {"status": d.get("s") or "UnknownError", "signer": d.get("n") or "", "type": d.get("t") or ""}
    return out


class SignatureWorker(threading.Thread):
    """Controlla le firme in sottofondo: submit(percorso), on_result(percorso, esito) dal thread del worker."""

    def __init__(self, on_result: Callable[[str, dict], None]):
        super().__init__(daemon=True, name="SignatureWorker")
        self.on_result = on_result
        self.q: queue.Queue = queue.Queue()
        self.done: dict[str, dict] = {}
        self._asked: set[str] = set()

    def submit(self, path: str) -> None:
        if path and path not in self._asked:
            self._asked.add(path)
            self.q.put(path)

    def run(self):
        while True:
            batch = [self.q.get()]
            try:
                while len(batch) < 40:
                    batch.append(self.q.get(timeout=0.5))
            except queue.Empty:
                pass
            res = check_signatures(batch)
            for p in batch:
                r = res.get(p) or {"status": "UnknownError", "signer": "", "type": ""}
                self.done[p] = r
                try:
                    self.on_result(p, r)
                except Exception:  # noqa: BLE001
                    pass


def sha256(path: str) -> str | None:
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def virustotal_file(sha: str, key: str, timeout: float = 20) -> dict:
    """Esito di VirusTotal per l'hash (API v3). Si invia solo l'hash, mai il file.
    {"found": bool, "malicious": n, "suspicious": n, "harmless": n, "undetected": n, "name": "...", "tags": [...]}"""
    req = urllib.request.Request(f"https://www.virustotal.com/api/v3/files/{sha}",
                                 headers={"x-apikey": key, "User-Agent": "PCSnex"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            a = json.loads(r.read()).get("data", {}).get("attributes", {})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"found": False}
        raise
    st = a.get("last_analysis_stats") or {}
    return {"found": True, "malicious": st.get("malicious", 0), "suspicious": st.get("suspicious", 0),
            "harmless": st.get("harmless", 0), "undetected": st.get("undetected", 0),
            "name": a.get("meaningful_name") or "", "tags": a.get("tags") or [],
            "label": (a.get("popular_threat_classification") or {}).get("suggested_threat_label", "")}
