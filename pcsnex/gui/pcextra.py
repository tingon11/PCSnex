"""Funzioni proprie di PCSnex nella GUI: scheda Porte, connessioni periodiche, firma e reputazione dei
programmi (VirusTotal), blocco/sblocco dal Firewall di Windows.

È un mixin di App (come analysis.py): App lo chiama alla costruzione (_build_pc_pages, _build_pc_config),
a ogni aggiornamento (_refresh_pc) e dal profilo dei programmi (_pc_profile_extra).
"""
from __future__ import annotations

import os
import threading
import time
import tkinter as tk
import webbrowser

import customtkinter as ctk

from .. import beacon, filecheck, firewall
from ..i18n import tr
from ..ipinfo import is_private
from . import theme
from .widgets import Card, Table, button, confirm

BEACON_EVERY = 15.0          # secondi fra due ricerche di connessioni periodiche
SIG_TEXT = {"Valid": "valida", "NotSigned": "assente", "HashMismatch": "non valida: file modificato",
            "NotTrusted": "certificato non attendibile", "UnknownError": "non verificabile",
            "Incompatible": "non verificabile"}


class PcMixin:
    # ================================================================ inizializzazione
    def _init_pc(self) -> None:
        self.alerts.app_info = lambda app: self.mon.apps.get(app) or {}
        self.alerts.proc_info = lambda pid: self.mon.procs.get(pid) or {}
        self._beacon_t = 0.0
        self._fw_rules: list[dict] = []
        self._ports_sig = None
        self._sel_app: str | None = None      # app scelta nel grafo o nel profilo (per il traceroute)

    # ================================================================ scheda Porte
    def _build_pc_pages(self) -> None:
        f = self.fonts
        card = Card(self.pages_box, tr("Porte in ascolto e connessioni in entrata"), f)
        self.ports_count = ctk.CTkLabel(card.head, text="0", font=f.title, text_color=theme.ACCENT)
        self.ports_count.pack(side="left", padx=(8, 0))
        ctk.CTkLabel(card.head, text=tr("in giallo: aperte su tutte le interfacce · in rosso: con connessioni da Internet"),
                     font=f.small, text_color=theme.TEXT_DIM).pack(side="right")
        card.body.grid_columnconfigure(0, weight=1)
        card.body.grid_rowconfigure(0, weight=1)
        cols = [("proto", tr("Proto"), 50, False, "center"), ("port", tr("Porta"), 60, False, "e"),
                ("ip", tr("Indirizzo"), 150, True, "w"), ("expo", tr("Esposizione"), 150, False, "w"),
                ("app", tr("Programma"), 220, True, "w"), ("pid", "PID", 60, False, "e"),
                ("inb", tr("In entrata"), 70, False, "e"), ("peers", tr("Da"), 260, True, "w")]
        self.ports_table = Table(card.body, cols, tags={"row": theme.TEXT, "all": theme.WARN, "inet": theme.ERR,
                                                        "local": theme.TEXT_DIM})
        self.ports_table.grid(row=0, column=0, sticky="nsew")
        self.ports_table.tree.bind("<<TreeviewSelect>>", lambda _e: self._ports_details())
        self.ports_table.tree.bind("<Double-Button-1>", lambda _e: self._ports_profile())
        self.pages["ports"] = card

    @staticmethod
    def _exposure(ip: str) -> tuple[str, str]:
        if ip in ("0.0.0.0", "::"):
            return tr("tutte le interfacce"), "all"
        if ip.startswith("127.") or ip == "::1":
            return tr("solo questo PC"), "local"
        return tr("solo {ip}", ip=ip), "row"

    def _refresh_ports(self) -> None:
        c = self.client
        listeners = list(getattr(c, "listeners", []) or [])
        inbound: dict[tuple, list] = {}
        for x in self.mon.snapshot():
            if x.direction == "in" and x.closed_ts is None:
                inbound.setdefault((x.proto, x.src_port), []).append(x)
        self.ports_count.configure(text=str(len(listeners)))
        self.tabbar.set_count("ports", len(listeners),
                              theme.ERR if any(not is_private(x.dst_ip) for v in inbound.values() for x in v) else theme.TEXT_DIM)
        if self.tab != "ports":
            return
        sig = (tuple((x["proto"], x["ip"], x["port"], x["pid"]) for x in listeners),
               tuple((k, len(v)) for k, v in sorted(inbound.items())))
        if sig == self._ports_sig:
            return
        self._ports_sig = sig
        tree = self.ports_table.tree
        sel = tree.selection()
        sel_v = tree.item(sel[0], "values")[:3] if sel else None
        tree.delete(*tree.get_children())
        self._ports_rows = {}
        rows = sorted(listeners, key=lambda x: (x["proto"], x["port"], x["ip"]))
        for x in rows:
            expo, tag = self._exposure(x["ip"])
            conns = inbound.get((x["proto"], x["port"]), [])
            peers = sorted({y.dst_ip for y in conns})
            if any(not is_private(p) for p in peers):
                tag = "inet"
            iid = tree.insert("", "end", tags=[tag], values=(
                x["proto"], x["port"], x["ip"], expo, self.mon.app_label(x["app"]), x["pid"], len(conns) or "",
                ", ".join(peers[:6]) + (" …" if len(peers) > 6 else "")))
            self._ports_rows[iid] = (x, conns)
            if sel_v and (x["proto"], str(x["port"]), x["ip"]) == tuple(map(str, sel_v)):
                tree.selection_set(iid)

    def _ports_details(self) -> None:
        sel = self.ports_table.tree.selection()
        if not sel or sel[0] not in getattr(self, "_ports_rows", {}):
            return
        x, conns = self._ports_rows[sel[0]]
        expo, _tag = self._exposure(x["ip"])
        proc = self.mon.procs.get(x["pid"]) or {}
        lines = [f"{x['proto']} {x['ip']}:{x['port']}", "", f"{tr('programma'):<13}{self.mon.app_label(x['app'])}",
                 f"{'PID':<13}{x['pid']}", f"{tr('esposizione'):<13}{expo}"]
        if proc.get("parent"):
            lines.append(f"{tr('avviato da'):<13}{proc['parent']}")
        if proc.get("cmdline"):
            lines += ["", tr("riga di comando"), proc["cmdline"]]
        lines += ["", f"{tr('IN ENTRATA')} ({len(conns)})"]
        lines += [f"  {y.dst_ip}:{y.dst_port}" + ("" if is_private(y.dst_ip) else "  ⚠ Internet") for y in conns[:40]]
        lines += ["", tr("doppio clic per il profilo del programma")]
        self._details_dest = None
        self._set_details("\n".join(lines))

    def _ports_profile(self) -> None:
        sel = self.ports_table.tree.selection()
        if sel and sel[0] in getattr(self, "_ports_rows", {}):
            self._show_app_profile(self._ports_rows[sel[0]][0]["app"])

    # ================================================================ aggiornamento
    def _refresh_pc(self, conns) -> None:
        self._refresh_ports()
        now = time.monotonic()
        if now - self._beacon_t >= BEACON_EVERY and conns:
            self._beacon_t = now
            for b in beacon.detect(conns, self.mon.dest_label):
                a = self.alerts.add_beacon(b, beacon.describe)
                if a is not None:
                    self.log(f"⚠ {tr('connessione periodica')}: {a.dest} ({self.mon.app_label(a.app)}) · {a.text}")

    def _recheck_program(self, pkg: str) -> None:
        """La firma di un programma arriva dopo le sue connessioni: le si ricontrolla."""
        for c in self.mon.snapshot():
            if c.app == pkg:
                for a in self.alerts.check_program(c, self.mon.dest_label(c)):
                    self._ui(self.log, f"⚠ {a.dest} ({self.mon.app_label(a.app)}) · {a.text}",
                             "err" if a.level == "err" else "")

    # ================================================================ profilo del programma
    def _pc_profile_lines(self, pkg: str, info: dict, rows) -> list[tuple[str, str, str]]:
        """Righe in più nel profilo: (etichetta, valore, stile) con stile "" | "warn" | "err"."""
        out = []
        sig = info.get("sig")
        if sig:
            st = sig.get("status", "")
            val = tr(SIG_TEXT.get(st, st))
            if sig.get("signer"):
                val += f" · {sig['signer']}"
            if sig.get("type") == "Catalog":
                val += f" ({tr('catalogo di Windows')})"
            out.append((tr("firma digitale"), val, "" if st == "Valid" else "err" if st != "NotSigned" else "warn"))
        elif info.get("path"):
            out.append((tr("firma digitale"), tr("controllo in corso…"), ""))
        for s in info.get("services") or []:
            out.append((tr("servizio"), f"{s.get('display')}  ({s.get('name')})", ""))
        pids = sorted({c.uid for c in rows if c.uid and c.uid > 0} | {p for p, d in self.mon.procs.items() if d.get("app") == pkg})
        for pid in pids[:6]:
            p = self.mon.procs.get(pid) or {}
            val = f"PID {pid}"
            if p.get("parent"):
                val += "  ←  " + p["parent"] + (f" (PID {p['ppid']})" if p.get("ppid") else "")
            out.append((tr("processo"), val, ""))
            if p.get("cmdline"):
                out.append(("", p["cmdline"], ""))
        return out

    def _pc_profile_buttons(self, foot, pkg: str, info: dict, status) -> None:
        """Pulsanti del profilo: VirusTotal (hash dell'eseguibile) e blocco/sblocco nel firewall."""
        path = info.get("path")
        if not path:
            return
        button(foot, "VirusTotal", lambda: self._vt_check(path, status)).pack(side="left", padx=(8, 0))
        button(foot, "⤳ Traceroute", lambda: self._trace_app(pkg)).pack(side="left", padx=(8, 0))
        name = self._fw_name_for_app(pkg, info)
        blocked = any(r["name"] == name for r in self._fw_rules)
        btn = button(foot, "", lambda: None, danger=not blocked)
        btn.pack(side="left", padx=(8, 0))

        def paint():
            on = any(r["name"] == name for r in self._fw_rules)
            btn.configure(text=("✓  " + tr("Sblocca")) if on else ("⛔  " + tr("Blocca nel firewall")),
                          command=(lambda: self._fw_unblock(name, after=paint)) if on else
                          (lambda: self._fw_block_app(pkg, info, after=paint)))
        paint()

    def _vt_check(self, path: str, status) -> None:
        key = (getattr(self.settings, "vt_key", "") or "").strip()
        status.configure(text=tr("calcolo dell'hash…"), text_color=theme.TEXT_DIM)

        def run():
            sha = filecheck.sha256(path)
            if not sha:
                return self._ui(status.configure, text=tr("file non leggibile"), text_color=theme.ERR)
            url = f"https://www.virustotal.com/gui/file/{sha}"
            if not key:
                self._ui(status.configure, text=f"SHA-256 {sha}\n" + tr("nessuna chiave VirusTotal (tab Config): apro la pagina nel browser"),
                         text_color=theme.WARN)
                webbrowser.open(url)
                return
            try:
                r = filecheck.virustotal_file(sha, key)
            except Exception as e:  # noqa: BLE001
                return self._ui(status.configure, text=f"SHA-256 {sha}\nVirusTotal: {e}", text_color=theme.ERR)
            if not r["found"]:
                txt, col = tr("VirusTotal non conosce questo file (mai analizzato)"), theme.WARN
            else:
                bad = r["malicious"] + r["suspicious"]
                txt = tr("VirusTotal: {m} motori lo segnalano come malevolo, {s} sospetto, {h} innocuo",
                         m=r["malicious"], s=r["suspicious"], h=r["harmless"] + r["undetected"])
                if r.get("label"):
                    txt += f" · {r['label']}"
                col = theme.ERR if r["malicious"] >= 3 else theme.WARN if bad else theme.OK
            self._ui(status.configure, text=f"SHA-256 {sha}\n{txt}", text_color=col)
            self.log(f"VirusTotal {os.path.basename(path)}: {txt}", "err" if col == theme.ERR else "")
        threading.Thread(target=run, daemon=True).start()

    # ================================================================ firewall
    @staticmethod
    def _fw_name_for_app(pkg: str, info: dict) -> str:
        if info.get("services") and len(info["services"]) == 1:
            return firewall.rule_name("servizio", info["services"][0]["name"])
        return firewall.rule_name("programma", pkg)

    def _fw_reload(self, after=None) -> None:
        def run():
            try:
                rules = firewall.list_rules()
            except firewall.FirewallError as e:
                return self.log(tr("firewall: {e}", e=e), "err")
            self._fw_rules = rules
            self._ui(self._fw_paint)
            if after:
                self._ui(after)
        threading.Thread(target=run, daemon=True).start()

    def _fw_job(self, fn, done_text: str, after=None) -> None:
        def run():
            try:
                fn()
            except firewall.FirewallError as e:
                return self.log(tr("firewall: {e}", e=tr(str(e))), "err")
            except Exception as e:  # noqa: BLE001
                return self.log(tr("firewall: {e}", e=e), "err")
            self.log(done_text, "ok")
            self._fw_reload(after)
        threading.Thread(target=run, daemon=True).start()

    def _fw_block_app(self, pkg: str, info: dict, after=None) -> None:
        label = self.mon.app_label(pkg)
        svc = info.get("services") or []
        what = tr("il servizio {s}", s=svc[0]["display"]) if len(svc) == 1 else label
        if len(svc) > 1:
            return self.log(tr("questo svchost ospita più servizi: si possono bloccare solo singoli servizi"), "err")

        def do():
            if len(svc) == 1:
                fn = lambda: firewall.block_service(svc[0]["name"], info["path"])      # noqa: E731
            else:
                fn = lambda: firewall.block_program(info["path"], pkg)                  # noqa: E731
            self._fw_job(fn, tr("bloccato nel firewall: {w}", w=what), after)
        confirm(self, tr("Blocca nel firewall"),
                tr("Bloccare tutto il traffico in uscita di {w}? Windows creerà una regola del firewall chiamata "
                   "\"{n}\". Si toglie con Sblocca (qui o nel tab Config).", w=what, n=self._fw_name_for_app(pkg, info)),
                tr("Blocca"), do, self.fonts)

    def _fw_block_dest(self) -> None:
        dest, g = self._find_detail_dest()
        if not dest or not g:
            return self.log(tr("seleziona prima una destinazione (riga, linea sulla mappa o nodo del grafo)"), "err")
        ips = sorted(g.ips)
        label = dest.removeprefix("[dns] ")
        name = firewall.rule_name("destinazione", label)
        if any(r["name"] == name for r in self._fw_rules):
            return self._fw_unblock(name)
        confirm(self, tr("Blocca nel firewall"),
                tr("Bloccare il traffico in uscita di tutti i programmi verso {d} ({ips})? Un IP di una CDN o di un "
                   "cloud può servire anche altri siti. Si toglie con Sblocca (qui o nel tab Config).",
                   d=label, ips=", ".join(ips[:6]) + (" …" if len(ips) > 6 else "")),
                tr("Blocca"), lambda: self._fw_job(lambda: firewall.block_ips(ips, label),
                                                   tr("bloccato nel firewall: {w}", w=label)), self.fonts)

    def _fw_unblock(self, name: str, after=None) -> None:
        self._fw_job(lambda: firewall.unblock(name), tr("sbloccato: {n}", n=name), after)

    def _fw_unblock_all(self) -> None:
        if not self._fw_rules:
            return self.log(tr("nessuna regola PCSnex nel firewall"))

        def do():
            def run():
                n = firewall.unblock_all()
                self.log(tr("tolte {n} regole PCSnex dal firewall", n=n), "ok")
            self._fw_job(run, tr("firewall ripulito"))
        confirm(self, tr("Sblocca tutto"), tr("Togliere tutte le {n} regole create da PCSnex nel Firewall di Windows?",
                                              n=len(self._fw_rules)), tr("Sblocca tutto"), do, self.fonts)

    def _build_pc_config(self, page, note, row: int) -> None:
        f = self.fonts
        fw = Card(page, tr("Firewall di Windows · regole PCSnex"), f)
        fw.grid(row=row, column=0, columnspan=2, sticky="nsew", pady=(theme.GAP, 0))
        b = fw.body
        b.grid_columnconfigure(0, weight=1)
        note(b, tr("Le regole create con 'Blocca nel firewall' (profilo del programma o riquadro Dettagli) hanno il nome "
                   "che comincia con \"PCSnex - \" e bloccano solo il traffico in uscita. Sono sempre reversibili: "
                   "seleziona e premi Sblocca, oppure Sblocca tutto. Senza diritti di amministratore Windows chiede "
                   "una conferma per ogni modifica.")).grid(row=0, column=0, sticky="ew", pady=(0, 6))
        cols = [("name", tr("Regola"), 320, True, "w"), ("on", tr("Attiva"), 60, False, "center"),
                ("desc", tr("Descrizione"), 420, True, "w")]
        self.fw_table = Table(b, cols, tags={"row": theme.TEXT})
        self.fw_table.grid(row=1, column=0, sticky="ew")
        self.fw_table.tree.configure(height=5)
        row_ = ctk.CTkFrame(b, fg_color="transparent")
        row_.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        button(row_, tr("Aggiorna"), lambda: self._fw_reload()).pack(side="left")
        button(row_, tr("Sblocca selezionata"), self._fw_unblock_selected).pack(side="left", padx=(8, 0))
        button(row_, tr("Sblocca tutto"), self._fw_unblock_all, danger=True).pack(side="left", padx=(8, 0))
        self._fw_paint()

    def _fw_paint(self) -> None:
        t = getattr(self, "fw_table", None)
        try:
            if t is None or not t.winfo_exists():
                return
        except tk.TclError:
            return
        tree = t.tree
        tree.delete(*tree.get_children())
        for r in self._fw_rules:
            tree.insert("", "end", tags=["row"], values=(r["name"], "✓" if r["enabled"] else "", r["description"]))

    def _fw_unblock_selected(self) -> None:
        sel = self.fw_table.tree.selection()
        if not sel:
            return self.log(tr("seleziona una regola"))
        name = self.fw_table.tree.item(sel[0], "values")[0]
        self._fw_unblock(name)

    # ================================================================ traceroute
    TRACE_MAX = 12            # destinazioni tracciate per un'app (le più usate)

    def _trace_selected(self) -> None:
        """Pulsante ⤳ Traceroute: l'app selezionata (grafo, profilo) oppure la destinazione selezionata."""
        app = getattr(self, "_sel_app", None)
        if app:
            return self._trace_app(app)
        dest, g = self._find_detail_dest()
        if not dest or not g:
            return self.log(tr("seleziona un'app (nodo del grafo o profilo) o una destinazione, poi premi Traceroute"), "err")
        ips = [ip for ip in sorted(g.ips) if not is_private(ip)][:4]
        self._trace_start(dest, [(dest, ip) for ip in ips])

    def _trace_app(self, pkg: str) -> None:
        by_ip: dict[str, list] = {}
        for c in self.mon.snapshot():
            if c.app == pkg and c.dst_port != 53 and not is_private(c.dst_ip):
                v = by_ip.setdefault(c.dst_ip, [self.mon.dest_label(c), 0])
                v[1] += c.bytes_in + c.bytes_out + 1
        targets = [(d, ip) for ip, (d, _w) in sorted(by_ip.items(), key=lambda kv: -kv[1][1])][:self.TRACE_MAX]
        self._trace_start(self.mon.app_label(pkg), targets)

    def _trace_start(self, title: str, targets: list[tuple[str, str]]) -> None:
        from .. import trace
        if not targets:
            return self.log(tr("nessuna destinazione pubblica da tracciare"), "err")
        if getattr(self, "_trace_busy", False):
            return self.log(tr("traceroute già in corso…"))
        self._trace_busy = True
        self._trace_title = title
        self._traces: list[dict] = []
        n = len(targets)
        self.map.set_traces([], tr("Traceroute {t}: 0/{n}…", t=title, n=n))
        if self.tab != "map" and not self._floating.get("map"):
            self._show_tab("map")
        self.log(tr("traceroute verso {n} destinazioni di {t}…", n=n, t=title))
        lock = threading.Lock()
        pending = list(targets)

        def enrich(h) -> dict:
            d = {"ttl": h.ttl, "ip": h.ip, "rtt": h.rtt, "final": h.final, "lat": None, "lon": None}
            if h.ip and not is_private(h.ip):
                p = self.geo.lookup(h.ip)
                if p:
                    d.update(lat=p.lat, lon=p.lon, place=p.name)
                a = self.mon.asn.lookup(h.ip)
                if a:
                    d["asn"], d["org"] = a
                d["name"] = self.rdns.get(h.ip) or ""
            return d

        def worker():
            while True:
                with lock:
                    if not pending:
                        return
                    dest, ip = pending.pop(0)
                try:
                    hops = [enrich(h) for h in trace.traceroute(ip)]
                except Exception as e:  # noqa: BLE001
                    self.log(f"traceroute {ip}: {e}", "err")
                    hops = []
                with lock:
                    self._traces.append({"title": dest, "ip": ip, "hops": hops})
                    done = len(self._traces)
                self._ui(self._trace_show, done, n)

        threads = [threading.Thread(target=worker, daemon=True) for _ in range(min(3, n))]
        for t in threads:
            t.start()

        def wait():
            for t in threads:
                t.join()
            self._trace_busy = False
            self.log(tr("traceroute finito: {n} destinazioni", n=n), "ok")
        threading.Thread(target=wait, daemon=True).start()

    def _trace_show(self, done: int, n: int) -> None:
        title = self._trace_title
        bar = tr("Traceroute {t}: {d}/{n}…", t=title, d=done, n=n) if done < n else tr("Traceroute {t}", t=title)
        self.map.set_traces(list(self._traces), bar)
        lines = [f"TRACEROUTE · {title}", tr("{d} di {n} destinazioni · * = router che non risponde", d=done, n=n), ""]
        for t in self._traces:
            reached = any(h["final"] for h in t["hops"])
            lines.append(f"{t['title']}  ({t['ip']})" + ("" if reached else "  · " + tr("non raggiunta")))
            for h in t["hops"]:
                if not h["ip"]:
                    lines.append(f"  {h['ttl']:>2}  *")
                    continue
                where = tr("rete locale / operatore") if is_private(h["ip"]) else (h.get("place") or "")
                org = f"{h.get('asn', '')} {h.get('org', '')}".strip()
                lines.append(f"  {h['ttl']:>2}  {h['ip']:<15} {str(h['rtt']) + ' ms' if h['rtt'] is not None else '':>7}  "
                             f"{org[:28]}" + (f" · {where}" if where else "") + (f" · {h['name']}" if h.get("name") else ""))
            lines.append("")
        self._details_dest = None
        self._set_details("\n".join(lines))

    def _trace_clear(self) -> None:
        self._traces = []
        self.map.set_traces([], "")
