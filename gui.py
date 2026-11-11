#!/usr/bin/env python3
"""Avvio dell'interfaccia grafica:  python gui.py   (oppure: python gui.py --demo 127.0.0.1:8899)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from pcsnex.gui import main  # noqa: E402
except ImportError as e:
    sys.exit(f"Manca una dipendenza della GUI ({e.name}). Installa con:  pip install -r requirements-gui.txt")

raise SystemExit(main())
