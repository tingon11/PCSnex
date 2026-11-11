"""Interfaccia a riga di comando: monitor live delle connessioni di questo PC (o della demo)."""
from __future__ import annotations

import argparse
import os
import socket
import sys
import time

from . import __version__, winapi
from .collector import LocalCollector
from .export import export_all
from .model import Monitor
from .paths import HOME_DIR
from .resolve import AsnDb, ReverseDns
from .stream import StreamClient
from .ui import Controller, run_ui

HERE = HOME_DIR                                  # cartella di lavoro: quella del programma, accanto all'exe se impacchettato


def info(msg: str):
    print(f"[pcsnex] {msg}", flush=True)


def do_monitor(args, title: str):
    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)
    asn_path = args.asn_db or AsnDb.autodetect([os.path.join(HERE, "data"), HERE, os.getcwd()])
    asn = AsnDb(asn_path)
    if asn_path:
        info(f"db ASN: {asn_path} ({'ok' if asn.available else 'non disponibile: ' + str(asn.error)})")
    rdns = ReverseDns(enabled=not args.no_rdns)
    log_path = None if args.no_log else os.path.join(out_dir, time.strftime("stream-%Y%m%d-%H%M%S.jsonl"))
    mon = Monitor(rdns, asn, hide_dns=args.hide_dns, log_path=log_path)
    if log_path:
        info(f"stream grezzo salvato in {log_path}")

    def on_event(ev):
        ev["_inst"] = client.instance or ""
        mon.handle(ev)

    if args.cmd == "demo":
        client = StreamClient(args.host, args.port, on_event, mon.set_status)
    else:
        if not winapi.is_admin():
            info("senza diritti di amministratore: solo connessioni TCP (niente traffico per connessione, UDP e DNS "
                 "per programma). Per vedere tutto, apri il prompt come amministratore.")
        client = LocalCollector(on_event, mon.set_status, use_etw=not args.no_etw)

    def export():
        return export_all(mon.snapshot(), out_dir, label_for=mon.dest_label)

    ctrl = Controller(mon, title, export)
    client.start()
    try:
        if args.duration:
            # modalità non interattiva: raccoglie per N secondi ed esporta
            t_end = time.time() + args.duration
            while time.time() < t_end:
                time.sleep(1)
            ctrl.command("e")
            info(ctrl.message)
        else:
            run_ui(ctrl, plain=args.plain)
    except KeyboardInterrupt:
        pass
    finally:
        client.stop()
        if args.export_on_exit and not args.duration and mon.conns:
            info("Esportato: " + ", ".join(export()))
        rdns.shutdown()
        mon.close()
    info(f"{len(mon.conns)} connessioni osservate.")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="pcsnex", description="Monitor delle connessioni di rete di questo PC, per programma.")
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(dest="cmd")

    def common(sp):
        sp.add_argument("--out", default=os.path.join(HERE, "captures"), help="cartella per export e log")
        sp.add_argument("--asn-db", help="db ASN locale (ip2asn-*.tsv[.gz] o .mmdb)")
        sp.add_argument("--no-rdns", action="store_true", help="disattiva il reverse DNS")
        sp.add_argument("--hide-dns", action="store_true", help="nasconde le query DNS (porta 53)")
        sp.add_argument("--plain", action="store_true", help="tabella testuale invece della TUI curses")
        sp.add_argument("--no-log", action="store_true", help="non salvare lo stream grezzo .jsonl")
        sp.add_argument("--export-on-exit", action="store_true", help="esporta CSV/JSON/pcapng all'uscita")
        sp.add_argument("--duration", type=int, help="raccogli per N secondi, esporta ed esci (no TUI)")

    m = sub.add_parser("monitor", help="monitor delle connessioni di questo PC (predefinito)")
    common(m)
    m.add_argument("--no-etw", action="store_true", help="non usare ETW anche da amministratore (solo tabella TCP)")
    d = sub.add_parser("demo", help="collegati a un agent simulato (tools/fake_agent.py)")
    common(d)
    d.add_argument("--host", default="127.0.0.1")
    d.add_argument("--port", type=int, default=8899)
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or (argv[0] not in ("monitor", "demo") and argv[0] not in ("-h", "--help", "--version")):
        argv = ["monitor"] + argv          # senza sottocomando = monitor locale
    args = parser.parse_args(argv)
    try:
        do_monitor(args, f"{args.host}:{args.port}" if args.cmd == "demo" else socket.gethostname())
        return 0
    except KeyboardInterrupt:
        return 130
