#!/usr/bin/env python3
"""Crea PCSnex.exe con PyInstaller, in una cartella (dist/PCSnex/).

    python tools\\build_exe.py              # cartella dist\\PCSnex\\ con PCSnex.exe e le risorse (+ zip)
    python tools\\build_exe.py --console    # exe con la finestra della console (per vedere gli errori)

Serve PyInstaller nello stesso ambiente Python della GUI:  pip install pyinstaller

Compilazione "in cartella" (onedir), senza UPX, con le informazioni di versione Windows e l'icona: sono le
scelte che riducono i falsi positivi degli antivirus (vedi DroidSnex). Il programma parte con i diritti
normali; il pulsante "Riavvia come amministratore" lo rilancia elevato quando servono il traffico per
connessione, l'UDP e le query DNS per programma (ETW).

Cosa resta FUORI: database DB-IP, mappa 1:10m, liste di reputazione e range cloud (si scaricano dal tab
Config), config.json, trusted.json, sessions/ e captures/ (dati personali).
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE = ("config.json", "trusted.json", "sessions", "captures", "data", "tools")
EXCLUDES = ["unittest", "pydoc", "doctest", "test", "tests", "lib2to3", "xmlrpc", "pdb", "cProfile", "profile",
            "tkinter.test", "distutils", "setuptools", "pip", "numpy", "matplotlib", "scipy", "pandas"]


def say(msg: str) -> None:
    print(f"[build] {msg}", flush=True)


def version() -> str:
    sys.path.insert(0, ROOT)
    try:
        from pcsnex import __version__
        return __version__
    except Exception:  # noqa: BLE001
        return "dev"


def version_tuple(v: str) -> tuple[int, int, int, int]:
    nums = []
    for part in v.split("."):
        digits = "".join(ch for ch in part if ch.isdigit())
        nums.append(int(digits) if digits else 0)
    return tuple((nums + [0, 0, 0, 0])[:4])  # type: ignore[return-value]


def write_version_info(path: str, ver: str) -> None:
    t = version_tuple(ver)
    txt = f"""# -*- coding: utf-8 -*-
VSVersionInfo(
  ffi=FixedFileInfo(filevers={t}, prodvers={t}, mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),
  kids=[
    StringFileInfo([StringTable('040904B0', [
      StringStruct('CompanyName', 'PCSnex'),
      StringStruct('FileDescription', 'PCSnex - monitor delle connessioni di rete del PC'),
      StringStruct('FileVersion', '{ver}'),
      StringStruct('InternalName', 'PCSnex'),
      StringStruct('LegalCopyright', 'Copyright (c) 2026 Andrea Cumini - GPL-3.0-or-later'),
      StringStruct('OriginalFilename', 'PCSnex.exe'),
      StringStruct('ProductName', 'PCSnex'),
      StringStruct('ProductVersion', '{ver}')])]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])
  ]
)
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(txt)


def build_exe(console: bool) -> str:
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        sys.exit("PyInstaller non installato:  pip install pyinstaller")
    sep = ";" if os.name == "nt" else ":"
    ver = version()
    build_dir = os.path.join(ROOT, "build")
    os.makedirs(build_dir, exist_ok=True)
    vinfo = os.path.join(build_dir, "version_info.txt")
    write_version_info(vinfo, ver)
    datas = [(os.path.join(ROOT, "pcsnex", "gui", "assets"), os.path.join("pcsnex", "gui", "assets"))]
    for name in ("LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md"):
        p = os.path.join(ROOT, name)
        if os.path.isfile(p):
            datas.append((p, "."))
    for d in ("LICENSES", "docs"):
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            datas.append((p, d))
    cmd = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onedir", "--name", "PCSnex", "--noupx",
           "--icon", os.path.join(ROOT, "pcsnex", "gui", "assets", "pcsnex.ico"),
           "--distpath", os.path.join(ROOT, "dist"), "--workpath", build_dir, "--specpath", build_dir,
           "--collect-all", "customtkinter",
           "--hidden-import", "PIL.ImageTk", "--hidden-import", "PIL._tkinter_finder", "--hidden-import", "PIL.ImageGrab",
           "--hidden-import", "tkinter.ttk", "--hidden-import", "tkinter.filedialog"]
    if os.name == "nt":
        cmd += ["--version-file", vinfo]
    for m in EXCLUDES:
        cmd += ["--exclude-module", m]
    if not console:
        cmd.append("--windowed")
    for src, dst in datas:
        cmd += ["--add-data", f"{src}{sep}{dst}"]
    cmd.append(os.path.join(ROOT, "gui.py"))
    say(" ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)
    folder = os.path.join(ROOT, "dist", "PCSnex")
    exe = os.path.join(folder, "PCSnex" + (".exe" if os.name == "nt" else ""))
    if not os.path.isfile(exe):
        sys.exit("PyInstaller non ha prodotto l'eseguibile (vedi i messaggi sopra)")
    for name in PRIVATE:                             # mai dati personali o file scaricati nella release
        if os.path.exists(os.path.join(folder, name)):
            sys.exit(f"dist/PCSnex/{name} non deve stare nella release: toglilo e rilancia")
    arch = "x64" if sys.maxsize > 2 ** 32 else "x86"
    archive = shutil.make_archive(os.path.join(ROOT, "dist", f"PCSnex-{ver}-{arch}"), "zip",
                                  root_dir=os.path.join(ROOT, "dist"), base_dir="PCSnex")
    say(f"fatto: {folder}  ·  zip: {os.path.basename(archive)}")
    return exe


def main() -> int:
    ap = argparse.ArgumentParser(description="PCSnex: eseguibile Windows in cartella")
    ap.add_argument("--console", action="store_true", help="exe con console (utile per vedere gli errori)")
    build_exe(ap.parse_args().console)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
