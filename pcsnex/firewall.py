"""Blocco e sblocco dal Firewall di Windows, sempre reversibile.

Ogni regola creata da PCSnex ha il nome che comincia con PREFIX ("PCSnex - "): così si ritrovano
tutte (elenco nel tab Config), si tolgono una per una ("Sblocca") o tutte insieme ("Sblocca tutto"),
e restano riconoscibili anche nel pannello "Windows Defender Firewall con sicurezza avanzata".
Le regole bloccano il traffico IN USCITA del programma (o verso gli IP della destinazione).

Modificare il firewall richiede l'amministratore: se PCSnex non lo è, il comando parte con la richiesta
UAC di Windows (una conferma per operazione). Leggere l'elenco delle regole non la richiede.
"""
from __future__ import annotations

import ctypes
import json
import os
import subprocess
from ctypes import wintypes

from . import winapi

PREFIX = "PCSnex - "
_FLAGS = getattr(subprocess, "CREATE_NO_WINDOW", 0)


class FirewallError(RuntimeError):
    pass


def rule_name(kind: str, target: str) -> str:
    """kind: "programma" | "servizio" | "destinazione"."""
    clean = "".join(ch for ch in target if ch not in '"\r\n')[:120]
    return f"{PREFIX}{kind} {clean}"


def _ps(script: str, timeout: float = 60) -> str:
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", script],
                           capture_output=True, text=True, timeout=timeout, creationflags=_FLAGS,
                           encoding="utf-8", errors="replace")
    except (OSError, subprocess.TimeoutExpired) as e:
        raise FirewallError(str(e)) from e
    return r.stdout


def list_rules() -> list[dict]:
    """Regole PCSnex presenti: [{"name", "enabled", "direction", "action", "description"}]."""
    out = _ps("$r = Get-NetFirewallRule -DisplayName '" + PREFIX + "*' -ErrorAction SilentlyContinue | "
              "Select-Object DisplayName, @{n='E';e={\"$($_.Enabled)\"}}, @{n='D';e={\"$($_.Direction)\"}}, "
              "@{n='A';e={\"$($_.Action)\"}}, Description; @($r) | ConvertTo-Json -Compress")
    try:
        data = json.loads(out.strip() or "[]")
    except ValueError:
        return []
    if isinstance(data, dict):
        data = [data]
    return [{"name": d.get("DisplayName", ""), "enabled": d.get("E") == "True", "direction": d.get("D", ""),
             "action": d.get("A", ""), "description": d.get("Description") or ""}
            for d in data if isinstance(d, dict) and d.get("DisplayName")]


class _SHELLEXECUTEINFOW(ctypes.Structure):
    _fields_ = [("cbSize", wintypes.DWORD), ("fMask", wintypes.ULONG), ("hwnd", wintypes.HWND),
                ("lpVerb", wintypes.LPCWSTR), ("lpFile", wintypes.LPCWSTR), ("lpParameters", wintypes.LPCWSTR),
                ("lpDirectory", wintypes.LPCWSTR), ("nShow", ctypes.c_int), ("hInstApp", wintypes.HINSTANCE),
                ("lpIDList", ctypes.c_void_p), ("lpClass", wintypes.LPCWSTR), ("hkeyClass", wintypes.HKEY),
                ("dwHotKey", wintypes.DWORD), ("hIcon", wintypes.HANDLE), ("hProcess", wintypes.HANDLE)]


def _run_netsh(args: list[str]) -> None:
    """netsh advfirewall ... : diretto se siamo amministratori, altrimenti con la richiesta UAC (e si aspetta)."""
    if winapi.is_admin():
        try:
            r = subprocess.run(["netsh", *args], capture_output=True, text=True, timeout=30, creationflags=_FLAGS,
                               errors="replace")
        except (OSError, subprocess.TimeoutExpired) as e:
            raise FirewallError(str(e)) from e
        if r.returncode != 0:
            raise FirewallError((r.stdout or r.stderr).strip().splitlines()[-1] if (r.stdout or r.stderr).strip()
                                else f"netsh: {r.returncode}")
        return
    sei = _SHELLEXECUTEINFOW()
    sei.cbSize = ctypes.sizeof(sei)
    sei.fMask = 0x00000040                       # SEE_MASK_NOCLOSEPROCESS
    sei.lpVerb = "runas"
    sei.lpFile = "netsh"
    sei.lpParameters = subprocess.list2cmdline(args)
    sei.nShow = 0
    sh = ctypes.windll.shell32
    sh.ShellExecuteExW.argtypes = [ctypes.POINTER(_SHELLEXECUTEINFOW)]
    if not sh.ShellExecuteExW(ctypes.byref(sei)):
        raise FirewallError("operazione annullata (richiesta di amministratore non confermata)")
    k32 = ctypes.windll.kernel32
    k32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    k32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    k32.WaitForSingleObject(sei.hProcess, 30000)
    code = wintypes.DWORD(0)
    k32.GetExitCodeProcess(sei.hProcess, ctypes.byref(code))
    k32.CloseHandle(sei.hProcess)
    if code.value != 0:
        raise FirewallError(f"netsh: codice {code.value}")


def _add(name: str, extra: list[str], description: str) -> str:
    _run_netsh(["advfirewall", "firewall", "add", "rule", f"name={name}", "dir=out", "action=block", "enable=yes",
                "profile=any", f"description={description}", *extra])
    return name


def block_program(path: str, label: str = "") -> str:
    """Blocca tutto il traffico in uscita dell'eseguibile."""
    if not path or not os.path.isabs(path):
        raise FirewallError("percorso del programma non disponibile")
    return _add(rule_name("programma", label or os.path.basename(path)), [f"program={path}"],
                f"Creata da PCSnex: blocca il traffico in uscita di {path}")


def block_service(service: str, path: str) -> str:
    """Blocca un singolo servizio ospitato da svchost (non tutto svchost)."""
    return _add(rule_name("servizio", service), [f"program={path}", f"service={service}"],
                f"Creata da PCSnex: blocca il traffico in uscita del servizio {service}")


def block_ips(ips: list[str], label: str) -> str:
    """Blocca il traffico in uscita verso gli IP (attenzione: un IP di una CDN può servire anche altri siti)."""
    ips = [ip for ip in ips if ip][:200]
    if not ips:
        raise FirewallError("nessun IP da bloccare")
    return _add(rule_name("destinazione", label), [f"remoteip={','.join(ips)}"],
                f"Creata da PCSnex: blocca il traffico in uscita verso {label} ({', '.join(ips[:10])})")


def unblock(name: str) -> None:
    if not name.startswith(PREFIX):
        raise FirewallError("PCSnex toglie solo le regole che ha creato")
    _run_netsh(["advfirewall", "firewall", "delete", "rule", f"name={name}"])


def unblock_all() -> int:
    """Toglie tutte le regole PCSnex (una sola richiesta UAC). Ritorna quante ne ha tolte."""
    names = [r["name"] for r in list_rules()]
    if not names:
        return 0
    if winapi.is_admin():
        for n in names:
            unblock(n)
        return len(names)
    # una sola conferma UAC: PowerShell elevato toglie tutto quello che comincia con il prefisso
    sei = _SHELLEXECUTEINFOW()
    sei.cbSize = ctypes.sizeof(sei)
    sei.fMask = 0x00000040
    sei.lpVerb = "runas"
    sei.lpFile = "powershell"
    sei.lpParameters = ("-NoProfile -NonInteractive -WindowStyle Hidden -Command \"Remove-NetFirewallRule -DisplayName '"
                        + PREFIX + "*'\"")
    sei.nShow = 0
    sh = ctypes.windll.shell32
    sh.ShellExecuteExW.argtypes = [ctypes.POINTER(_SHELLEXECUTEINFOW)]
    if not sh.ShellExecuteExW(ctypes.byref(sei)):
        raise FirewallError("operazione annullata (richiesta di amministratore non confermata)")
    k32 = ctypes.windll.kernel32
    k32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    k32.WaitForSingleObject(sei.hProcess, 60000)
    k32.CloseHandle(sei.hProcess)
    left = len(list_rules())
    return len(names) - left
