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
    TRACE_INK = "#d97706"     # colore dei router nel grafo (sfondo chiaro)

    def _trace_selected(self) -> None:
        """Pulsante ⤳ Trace: l'app selezionata (grafo, profilo) oppure la destinazione selezionata."""
        app = getattr(self, "_sel_app", None)
        if app:
            return self._trace_app(app)
        dest, g = self._find_detail_dest()
        if not dest or not g:
            return self.log(tr("seleziona un'app (nodo del grafo o profilo) o una destinazione, poi premi Traceroute"), "err")
        ips = [ip for ip in sorted(g.ips) if not is_private(ip)][:4]
        apps = sorted({c.app for c in self.mon.snapshot() if self.mon.dest_label(c) == dest})
        self._trace_start(dest, [(dest, ip, apps) for ip in ips])

    def _trace_app(self, pkg: str) -> None:
        by_ip: dict[str, list] = {}
        for c in self.mon.snapshot():
            if c.app == pkg and c.dst_port != 53 and not is_private(c.dst_ip):
                v = by_ip.setdefault(c.dst_ip, [self.mon.dest_label(c), 0])
                v[1] += c.bytes_in + c.bytes_out + 1
        targets = [(d, ip, [pkg]) for ip, (d, _w) in sorted(by_ip.items(), key=lambda kv: -kv[1][1])][:self.TRACE_MAX]
        self._trace_start(self.mon.app_label(pkg), targets)

    def _trace_start(self, title: str, targets: list[tuple]) -> None:
        from .. import trace
        if not targets:
            return self.log(tr("nessuna destinazione pubblica da tracciare"), "err")
        if getattr(self, "_trace_busy", False):
            return self.log(tr("traceroute già in corso…"))
        self._trace_busy = True
        self._trace_title = title
        self._trace_on_map = True
        self.map.trace_focus = False             # un trace nuovo: niente animazione finché non è finito
        self.map._tanim = None
        n = len(targets)
        # stato di ogni destinazione: "wait" -> "run" -> "done". Le tracce fatte prima restano (mappa e grafo):
        # una destinazione già tracciata viene rifatta, le altre si aggiungono.
        batch = [{"title": d, "ip": ip, "apps": list(apps), "hops": [], "state": "wait"} for d, ip, apps in targets]
        new_ips = {t["ip"] for t in batch}
        old = [t for t in getattr(self, "_traces", []) if t["ip"] not in new_ips]
        self._trace_batch = batch
        self._traces = batch + old
        if self.tab not in ("map", "graph") and not self._floating.get("map"):
            self._show_tab("map")              # dal grafo resta il grafo: la catena si disegna lì
        self._graph_t = 0.0
        self._trace_window()
        self._trace_push()
        self.log(tr("traceroute verso {n} destinazioni di {t}…", n=n, t=title))
        lock = threading.Lock()
        queue_ = list(batch)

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
                    if not queue_:
                        return
                    t = queue_.pop(0)
                    t["state"] = "run"
                self._ui(self._trace_push)
                try:
                    hops = [enrich(h) for h in trace.traceroute(t["ip"])]
                except Exception as e:  # noqa: BLE001
                    self.log(f"traceroute {t['ip']}: {e}", "err")
                    hops = []
                t["hops"], t["state"] = hops, "done"
                self._graph_t = 0.0
                self._ui(self._trace_push)

        threads = [threading.Thread(target=worker, daemon=True) for _ in range(min(3, n))]
        for t in threads:
            t.start()

        def wait():
            for t in threads:
                t.join()
            time.sleep(2)                         # i nomi inversi arrivano dopo: un secondo giro
            for t in batch:
                for h in t["hops"]:
                    if h["ip"] and not is_private(h["ip"]) and not h.get("name"):
                        h["name"] = self.rdns.get(h["ip"]) or ""
            self._trace_busy = False
            self.log(tr("traceroute finito: {n} destinazioni", n=n), "ok")
            self._ui(self._trace_push)
            self._ui(self._trace_anim_start)
            # sul grafo la catena è cresciuta verso il basso: si inquadra tutto
            self._ui(lambda: self.after(2500, lambda: self.graph.fit() if self.tab == "graph" else None))
        threading.Thread(target=wait, daemon=True).start()

    def _trace_anim_start(self) -> None:
        """Trace finito: sulla mappa (solo lì) il percorso animato, finché la finestra del trace resta aperta."""
        w = getattr(self, "_trace_win", None)
        if w is None or not w.winfo_exists() or w.state() == "withdrawn":
            return
        batch = [t for t in getattr(self, "_trace_batch", []) if t["hops"] and any(self._app_shown(a) for a in t["apps"])]
        self.map.start_trace_anim(batch)

    def _trace_window_close(self) -> None:
        """Chiusura della finestra: la mappa torna com'era prima del trace (il grafo resta com'è)."""
        w = getattr(self, "_trace_win", None)
        if w is not None and w.winfo_exists():
            w.withdraw()
        self._trace_on_map = False
        self.map.trace_focus = False
        self.map._tanim = None
        self.map.set_traces([], "")
        self.map.redraw()

    def _trace_visible(self) -> list[dict]:
        """Le tracce delle app visibili (Nascondi tutte / app tolta dall'elenco le nascondono)."""
        return [t for t in getattr(self, "_traces", []) if t["hops"] and any(self._app_shown(a) for a in t["apps"])]

    def _trace_push(self) -> None:
        traces = getattr(self, "_traces", [])
        if not traces:
            self.map.set_traces([], "")
            return
        batch = getattr(self, "_trace_batch", traces)
        n = len(batch)
        done = sum(1 for t in batch if t["state"] == "done")
        title = self._trace_title
        bar = tr("Traceroute {t}: {d}/{n}…", t=title, d=done, n=n) if done < n else tr("Traceroute {t}", t=title)
        if len(traces) > n:
            bar += "  ·  " + tr("{n} catene in tutto", n=len(traces))
        if getattr(self, "_trace_on_map", True):
            self.map.set_traces(self._trace_visible(), bar)
        self._trace_window_update()

    def _trace_clear(self) -> None:
        self._traces = []
        self._trace_batch = []
        self._graph_t = 0.0
        self.map.trace_focus = False
        self.map._tanim = None
        self.map.set_traces([], "")
        w = getattr(self, "_trace_win", None)
        if w is not None and w.winfo_exists():
            w.destroy()

    # ---------------------------------------------------------------- finestra dei risultati
    def _trace_window(self) -> None:
        w = getattr(self, "_trace_win", None)
        if w is not None and w.winfo_exists():
            w.deiconify()
            w.lift()
            return
        f = self.fonts
        w = ctk.CTkToplevel(self, fg_color=theme.BG)
        w.title("Traceroute · PCSnex")
        w.geometry(f"900x560+{self.winfo_rootx() + 180}+{self.winfo_rooty() + 120}")
        w.transient(self)
        self._trace_win = w
        box = ctk.CTkFrame(w, fg_color=theme.PANEL, border_width=1, border_color=theme.BORDER, corner_radius=4)
        box.pack(fill="both", expand=True, padx=8, pady=8)
        self._tw_title = ctk.CTkLabel(box, text="", font=(theme.ui_font(), 16, "bold"), text_color=theme.TEXT, anchor="w")
        self._tw_title.pack(fill="x", padx=16, pady=(12, 2))
        self._tw_status = ctk.CTkLabel(box, text="", font=f.small, text_color=theme.TEXT_DIM, anchor="w", justify="left")
        self._tw_status.pack(fill="x", padx=16)
        self._tw_bar = ctk.CTkProgressBar(box, height=8, progress_color="#22e5ff")
        self._tw_bar.pack(fill="x", padx=16, pady=(6, 8))
        cols = [("dest", tr("Destinazione"), 200, True, "w"), ("hop", "Hop", 40, False, "e"), ("ip", "IP", 130, False, "w"),
                ("ms", "ms", 50, False, "e"), ("org", tr("Operatore"), 190, True, "w"), ("place", tr("Luogo"), 150, True, "w"),
                ("name", tr("Nome"), 200, True, "w")]
        self._tw_table = Table(box, cols, tags={"row": theme.TEXT, "head": "#22e5ff", "star": theme.TEXT_FAINT,
                                                "lan": theme.TEXT_DIM, "final": theme.OK})
        self._tw_table.pack(fill="both", expand=True, padx=16)
        ctk.CTkLabel(box, text=tr("* = il router non risponde (succede spesso) · in verde la destinazione raggiunta"),
                     font=f.small, text_color=theme.TEXT_DIM, anchor="w").pack(fill="x", padx=16, pady=(6, 0))
        foot = ctk.CTkFrame(box, fg_color="transparent")
        foot.pack(fill="x", padx=16, pady=10)
        button(foot, tr("Chiudi"), self._trace_window_close, primary=True).pack(side="right")
        button(foot, tr("Togli dalla mappa e dal grafo"), self._trace_clear, danger=True).pack(side="right", padx=(0, 8))
        button(foot, tr("Mappa"), lambda: self._show_tab("map")).pack(side="right", padx=(0, 8))
        button(foot, tr("Grafo"), lambda: self._show_tab("graph")).pack(side="right", padx=(0, 8))
        w.protocol("WM_DELETE_WINDOW", self._trace_window_close)
        w.bind("<Escape>", lambda _e: self._trace_window_close())
        w.after(60, lambda: w.lift() if w.winfo_exists() else None)

    def _trace_window_update(self) -> None:
        w = getattr(self, "_trace_win", None)
        try:
            if w is None or not w.winfo_exists():
                return
        except tk.TclError:
            return
        traces = self._traces
        batch = getattr(self, "_trace_batch", traces)
        n = len(batch)
        done = sum(1 for t in batch if t["state"] == "done")
        running = [t["title"] for t in batch if t["state"] == "run"]
        self._tw_title.configure(text=f"⤳ Traceroute · {self._trace_title}")
        status = tr("{d} di {n} destinazioni completate", d=done, n=n)
        if running:
            status += "  ·  " + tr("in corso: {x}", x=", ".join(running))
        elif done == n:
            reached = sum(1 for t in batch if any(h["final"] for h in t["hops"]))
            status += "  ·  " + tr("raggiunte {r} di {n}", r=reached, n=n)
        if len(traces) > n:
            status += "  ·  " + tr("{n} catene in tutto", n=len(traces))
        self._tw_status.configure(text=status)
        self._tw_bar.set(done / n if n else 0)
        tree = self._tw_table.tree
        y = tree.yview()[0]
        tree.delete(*tree.get_children())
        for t in traces:
            state = {"wait": tr("in attesa"), "run": tr("in corso…"), "done": ""}[t["state"]]
            reached = any(h["final"] for h in t["hops"])
            tree.insert("", "end", tags=["head"], values=(
                t["title"], "", t["ip"], "", state or (tr("raggiunta") if reached else tr("non raggiunta")), "", ""))
            for h in t["hops"]:
                if not h["ip"]:
                    tree.insert("", "end", tags=["star"], values=("", h["ttl"], "*", "", "", "", ""))
                    continue
                lan = is_private(h["ip"])
                tree.insert("", "end", tags=["final" if h["final"] else "lan" if lan else "row"], values=(
                    "", h["ttl"], h["ip"], h["rtt"] if h["rtt"] is not None else "",
                    tr("rete locale / operatore") if lan else f"{h.get('asn', '')} {h.get('org', '')}".strip(),
                    h.get("place", ""), h.get("name", "")))
        tree.yview_moveto(y)

    # ---------------------------------------------------------------- catena sul grafo
    def _trace_graph(self, nodes: dict, edges: dict, Node, Edge) -> None:
        """I router di ogni traccia vanno sulla linea che c'è già: organizzazione -> router 1 -> ... -> destinazione
        (la destinazione resta il suo nodo, niente doppioni). I router comuni a più tracce sono un nodo solo."""
        # la destinazione si ritrova per IP: il suo nome può cambiare dopo il trace (arriva il reverse DNS o il
        # nome dalla cache DNS), e cercandola per nome le catene dei trace precedenti sparivano dal grafo
        by_ip: dict[str, str] = {}
        for nid, n in nodes.items():
            if n.kind == "dest":
                for ip in n.info.get("ips") or ():
                    by_ip.setdefault(ip, nid)
        for t in self._trace_visible():
            did = by_ip.get(t["ip"]) or f"dest:{t['title']}"
            dest = nodes.get(did)
            if dest is None:
                continue
            top = dest.parent if dest.parent in nodes else next(
                (f"app:{a}" for a in t["apps"] if f"app:{a}" in nodes), None)
            if top is None:
                continue
            old = edges.get((top, did))
            chain = []
            for h in t["hops"]:
                if h["final"] or (h["ip"] and h["ip"] == t["ip"]):
                    break
                if not h["ip"]:
                    continue                             # router che non risponde ("*"): non si disegna
                lan = is_private(h["ip"])
                if lan and self.mon.hide_local:
                    continue                             # router della rete locale / dell'operatore: spunta
                hid = f"hop:{h['ip']}"
                label = h["ip"] + ("" if lan else f" · {(h.get('org') or '')[:22]}")
                chain.append((hid, label, h))
            if not chain:
                continue
            prev = top
            for hid, label, h in chain:
                if hid not in nodes:
                    nodes[hid] = Node(hid, "hop", label, color=self.TRACE_INK, glyph=str(h["ttl"]),
                                      size=16 if h["ip"] else 12, parent=prev, info={"hop": h, "trace": t["title"]})
                e = edges.setdefault((prev, hid), Edge(prev, hid, 1, color=self.TRACE_INK))
                if old is not None:                      # il traffico continua a scorrere lungo la catena
                    e.rate_out, e.rate_in, e.active = old.rate_out, old.rate_in, old.active
                prev = hid
            e = edges.setdefault((prev, did), Edge(prev, did, 1, color=self.TRACE_INK))
            if old is not None:
                e.rate_out, e.rate_in, e.active = old.rate_out, old.rate_in, old.active
                del edges[(top, did)]                    # la linea diretta diventa la catena dei router
            dest.parent = prev
