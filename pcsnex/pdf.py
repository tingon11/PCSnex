"""Report in PDF senza dipendenze: il report HTML (report.py) stampato da Edge o Chrome in modalità headless.

Il risultato è identico a "Stampa → Salva come PDF" dal browser (in stampa il report passa da solo ai colori
chiari), ma in un clic e senza finestre. Edge c'è su ogni Windows 10/11; in mancanza si prova Chrome.
"""
from __future__ import annotations

import os
import subprocess
import tempfile

_CANDIDATES = (
    r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
    r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe",
    r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
    r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
    r"%LocalAppData%\Google\Chrome\Application\chrome.exe",
)


class PdfError(RuntimeError):
    pass


def find_browser() -> str | None:
    for c in _CANDIDATES:
        p = os.path.expandvars(c)
        if os.path.isfile(p):
            return p
    return None


def html_to_pdf(html_path: str, pdf_path: str | None = None, timeout: float = 90) -> str:
    """Scrive il PDF accanto all'HTML (stesso nome, .pdf) e ne ritorna il percorso."""
    exe = find_browser()
    if not exe:
        raise PdfError("né Edge né Chrome trovati: apri il report HTML e usa Stampa → Salva come PDF")
    html_path = os.path.abspath(html_path)
    pdf_path = os.path.abspath(pdf_path or os.path.splitext(html_path)[0] + ".pdf")
    url = "file:///" + html_path.replace("\\", "/")
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    # profilo temporaneo: non tocca il browser dell'utente (schede, cronologia, estensioni) né ne dipende
    with tempfile.TemporaryDirectory(prefix="pcsnex-pdf-") as prof:
        cmd = [exe, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
               "--disable-extensions", f"--user-data-dir={prof}", "--no-pdf-header-footer",
               "--virtual-time-budget=4000", f"--print-to-pdf={pdf_path}", url]
        try:
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
            subprocess.run(cmd, capture_output=True, timeout=timeout, creationflags=flags)
        except subprocess.TimeoutExpired as e:
            raise PdfError("il browser non ha finito in tempo") from e
        except OSError as e:
            raise PdfError(str(e)) from e
    if not os.path.isfile(pdf_path) or os.path.getsize(pdf_path) < 1000:
        raise PdfError("il browser non ha prodotto il PDF")
    return pdf_path
