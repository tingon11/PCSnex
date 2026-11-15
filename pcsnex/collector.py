"""Raccoglitore locale: le connessioni del PC, con gli stessi eventi dell'agent Android di DroidSnex.

Al posto dell'agent sul telefono (VPN + stream JSON via USB) qui un thread legge ogni secondo:

  * la tabella delle connessioni TCP di Windows (GetExtendedTcpTable) con il PID del processo
    -> eventi "conn" e "close";
  * la cache del client DNS di Windows -> eventi "dns" e nome delle destinazioni (host_src "dns");
  * se il programma gira come amministratore, il provider ETW Kernel-Network (etw.py): byte di ogni
    connessione (evento "bytes") e flussi UDP (QUIC, DNS, VoIP...), invisibili nelle tabelle;
  * il processo di ogni connessione -> evento "app" (nome, versione, azienda, percorso, icona).

L'"app" di una connessione è il nome dell'eseguibile (chrome.exe, svchost.exe, ...); il campo uid è il PID.
Gli eventi passano da on_event esattamente come quelli dello stream del telefono (model.Monitor.handle).
"""
from __future__ import annotations

import base64
import queue
import ipaddress
import os
import socket
import threading
import time
import uuid
from typing import Callable

from . import winapi
from .filecheck import SignatureWorker
from .i18n import tr

POLL = 1.0                 # secondi fra due letture della tabella TCP
DNS_POLL = 2.0             # secondi fra due letture della cache DNS
UDP_IDLE = 60.0            # un flusso UDP senza traffico per tanto si considera chiuso
LISTEN_POLL = 5.0          # secondi fra due letture delle porte in ascolto (scheda Porte)
EPHEMERAL = 49152          # da qui in su le porte UDP sono quasi sempre di client: non "in ascolto"
DNS_APP = "Windows DNS"    # "app" delle query DNS: le risolve il servizio Dnscache per tutti i processi


def _skip_remote(ip: str) -> bool:
    """Destinazioni da non mostrare: loopback, indirizzo nullo."""
    try:
        a = ipaddress.ip_address(ip.split("%")[0])
    except ValueError:
        return True
    if a.version == 6 and a.ipv4_mapped:
        a = a.ipv4_mapped
    return a.is_loopback or a.is_unspecified


def _norm(ip: str) -> str:
    """::ffff:1.2.3.4 -> 1.2.3.4 (socket dual-stack)."""
    if ip.startswith("::ffff:") and "." in ip:
        return ip[7:]
    return ip


class _Flow:
    __slots__ = ("id", "key", "pid", "app", "proto", "bytes_out", "bytes_in", "last", "reported", "opened", "named")

    def __init__(self, fid, key, pid, app, proto):
        self.id, self.key, self.pid, self.app, self.proto = fid, key, pid, app, proto
        self.bytes_out = self.bytes_in = 0
        self.last = self.opened = time.time()
        self.reported = (0, 0)
        self.named = False


class LocalCollector(threading.Thread):
    """Stessa interfaccia di StreamClient (stream.py): connected, vpn_on, instance, stop(), is_alive()."""

    def __init__(self, on_event: Callable[[dict], None], on_status: Callable[..., None], use_etw: bool = True):
        super().__init__(daemon=True, name="LocalCollector")
        self.on_event, self.on_status = on_event, on_status
        self.use_etw = use_etw
        self.connected = False
        self.vpn_on: bool | None = None          # qui: "traffico per connessione disponibile" (ETW attivo)
        self.instance = uuid.uuid4().hex[:8]
        self.admin = winapi.is_admin()
        self.etw = None
        self.etw_error: str | None = None
        self.dns_names = 0
        self._stop = threading.Event()
        self._seq = 0
        self._next_id = 0
        self._tcp: dict[tuple, _Flow] = {}          # (ipver, lip, lport, rip, rport) -> flusso
        self._udp: dict[tuple, _Flow] = {}
        self._closed_tcp: dict[tuple, float] = {}  # chiuse da poco: eventi ETW in ritardo non le riaprono
        self._apps: dict[int, tuple] = {}           # pid -> (avvio processo, nome app)
        self._reported_apps: set[str] = set()
        self._ip_names: dict[str, str] = {}         # IP -> nome (dalla cache DNS)
        self._dns_seen: dict[tuple, tuple] = {}     # (nome, tipo) -> (risposte, istante)
        self._local_ips: set[str] = {"0.0.0.0", "::"}
        self._dns_server = ""
        self._dns_recent: dict[tuple, float] = {}
        self._app_info: dict[str, dict] = {}       # app -> ultimo evento "app" (per ri-mandarlo con la firma)
        self._sig_q: queue.Queue = queue.Queue()    # esiti delle firme dal thread che le controlla
        self._sig = SignatureWorker(lambda path, r: self._sig_q.put((path, r)))
        self._services: dict[int, list] = {}
        self._services_t = 0.0
        self._ptable: dict[int, tuple] = {}
        self._ptable_t = 0.0
        self._listen_tcp: set[tuple] = set()        # (porta, pid) dei socket TCP in ascolto
        self.listeners: list[dict] = []             # scheda Porte: socket in ascolto con il loro programma
        self._listen_t = 0.0

    # ------------------------------------------------------------------ ciclo
    def stop(self):
        self._stop.set()
        if self.etw:
            self.etw.stop()

    def run(self):
        if not winapi.IS_WINDOWS:
            self.on_status(tr("il monitor locale funziona solo su Windows"), "err")
            return
        self._local_ips |= self._host_ips()
        servers = winapi.dns_servers()
        self._dns_server = servers[0] if servers else ""
        if self.use_etw and self.admin:
            from .etw import KernelNetTrace
            k = KernelNetTrace()
            if k.start():
                self.etw = k
                self.on_status(tr("traffico per connessione attivo (ETW Kernel-Network)"), "ok")
            else:
                self.etw_error = k.error
                self.on_status(tr("traffico per connessione non disponibile: {e}", e=k.error), "err")
        elif self.use_etw:
            self.on_status(tr("senza diritti di amministratore: connessioni TCP e DNS sì, traffico per connessione e UDP no"))
        self.vpn_on = bool(self.etw)
        self._sig.start()
        self.connected = True
        self._emit({"ev": "hello", "agent": "pcsnex-local", "instance": self.instance, "vpn": self.vpn_on})
        self.on_status(tr("monitor locale attivo"), "ok")
        last_dns = 0.0
        last_ping = time.time()
        while not self._stop.is_set():
            t0 = time.time()
            try:
                if t0 - last_dns >= DNS_POLL and not (self.etw and self.etw.dns):
                    last_dns = t0
                    self._poll_dns()
                self._poll_tcp()
                self._sig_results()
                if t0 - self._listen_t >= LISTEN_POLL:
                    self._listen_t = t0
                    self._poll_listeners()
                if self.etw:
                    self._poll_etw()
                self._expire_udp()
                self._report_bytes()
                if t0 - last_ping >= 5:
                    last_ping = t0
                    self._emit({"ev": "ping", "vpn": self.vpn_on})
            except Exception as e:  # noqa: BLE001 - un giro andato male non deve fermare il monitor
                self.on_status(tr("errore del monitor locale: {e}", e=e), "err")
            self._stop.wait(max(0.1, POLL - (time.time() - t0)))
        # chiusura: le connessioni ancora aperte restano aperte nella sessione (come con il telefono)
        self.connected = False
        if self.etw:
            self.etw.stop()

    # ------------------------------------------------------------------ eventi
    def _emit(self, ev: dict):
        self._seq += 1
        ev["seq"] = self._seq
        self.on_event(ev)

    def _host_ips(self) -> set[str]:
        out = set()
        try:
            for info in socket.getaddrinfo(socket.gethostname(), None):
                out.add(_norm(info[4][0].split("%")[0]))
        except OSError:
            pass
        return out

    def _app_of(self, pid: int) -> str:
        if pid == 4:
            return "System"
        if pid == 0:
            return "Idle"
        start = winapi.process_start(pid)
        cached = self._apps.get(pid)
        if cached and cached[0] == start:
            return cached[1]
        path = winapi.process_path(pid)
        ptab = self._proc_table()
        if path:
            app = os.path.basename(path).lower()
        else:                      # servizio o processo di un altro utente: almeno il nome dell'eseguibile
            app = ((ptab.get(pid) or ("",))[0] or f"pid {pid}").lower()
        services = None
        if app == "svchost.exe":
            # svchost ospita i servizi di Windows: l'"app" diventa il servizio (Windows Update, Client DNS...)
            services = self._services_of(pid)
            if services:
                app = "svchost.exe:" + services[0][0] + (f"+{len(services) - 1}" if len(services) > 1 else "")
                path = path or os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "System32", "svchost.exe")
        self._apps[pid] = (start, app)
        if path and app not in self._reported_apps:
            self._reported_apps.add(app)
            self._report_app(app, path, pid, services)
        self._report_proc(pid, app, ptab)
        return app

    def _proc_table(self) -> dict:
        if time.time() - self._ptable_t > 2:
            self._ptable, self._ptable_t = winapi.process_table(), time.time()
        return self._ptable

    def _services_of(self, pid: int) -> list:
        if pid not in self._services or time.time() - self._services_t > 30:
            self._services, self._services_t = winapi.services_by_pid(), time.time()
        return self._services.get(pid) or []

    def _report_proc(self, pid: int, app: str, ptab: dict):
        """Evento "proc": chi ha avviato il processo e con quale riga di comando (per gli alert sugli abusi)."""
        name, ppid = ptab.get(pid, ("", 0))
        pname = (ptab.get(ppid) or ("",))[0] if ppid else ""
        ppath = winapi.process_path(ppid) if ppid else None
        self._emit({"ev": "proc", "pid": pid, "app": app, "exe": name, "ppid": ppid, "parent": pname.lower(),
                    "parent_path": ppath or "", "cmdline": (winapi.process_cmdline(pid) or "")[:2000], "ts": int(time.time())})

    def _report_app(self, app: str, path: str, pid: int, services: list | None = None):
        vi = winapi.version_info(path)
        label = vi.get("description") or vi.get("product") or app
        if services:
            label = services[0][1] + (f" (+{len(services) - 1})" if len(services) > 1 else "")
        ev = {"ev": "app", "pkg": app, "uid": pid, "label": label,
              "version": vi.get("version", ""), "company": vi.get("company", ""), "product": vi.get("product", ""),
              "path": path, "system": path.lower().startswith(os.environ.get("WINDIR", r"C:\Windows").lower()),
              "perms": []}
        if services:
            ev["services"] = [{"name": n, "display": d} for n, d in services]
        try:
            st = os.stat(path)
            ev["installed"], ev["updated"] = int(st.st_ctime), int(st.st_mtime)
        except OSError:
            pass
        png = winapi.exe_icon_png(path)
        if png:
            ev["icon"] = base64.b64encode(png).decode()
        self._app_info[app] = dict(ev)
        self._emit(ev)
        self._sig.submit(path)

    def _sig_results(self):
        """Firme digitali controllate nel frattempo: si ri-manda la scheda delle app con l'esito."""
        while True:
            try:
                path, r = self._sig_q.get_nowait()
            except queue.Empty:
                return
            for app, info in self._app_info.items():
                if info.get("path") == path:
                    info["sig"] = r
                    self._emit(dict(info))

    def _open(self, table: dict, key: tuple, pid: int, proto: str, ts: float | None = None) -> _Flow:
        ver, lip, lport, rip, rport = key
        inbound = proto == "TCP" and (lport, pid) in self._listen_tcp
        self._next_id += 1
        app = self._app_of(pid)
        f = table[key] = _Flow(self._next_id, key, pid, app, proto)
        host = self._ip_names.get(rip)
        f.named = bool(host)
        now = ts or time.time()
        self._emit({"ev": "conn", "id": f.id, "ts": int(now), "ts_ms": int(now * 1000), "app": app, "uid": pid,
                    "proto": proto, "ipver": ver, "src_ip": lip, "src_port": lport, "dst_ip": rip, "dst_port": rport,
                    "host": host, "host_src": "dns" if host else None, "dir": "in" if inbound else "out"})
        return f

    def _close(self, f: _Flow):
        now = time.time()
        self._emit({"ev": "close", "id": f.id, "ts": int(now), "bytes_out": f.bytes_out, "bytes_in": f.bytes_in,
                    "duration_ms": int((now - f.opened) * 1000)})

    # ------------------------------------------------------------------ TCP (tabella di Windows)
    def _poll_tcp(self):
        seen = set()
        rows = winapi.tcp_table()
        self._listen_tcp = {(r[2], r[6]) for r in rows if r[5] == 2}
        for ver, lip, lport, rip, rport, state, pid in rows:
            lip, rip = _norm(lip), _norm(rip)
            self._local_ips.add(lip)
            if state not in winapi.ACTIVE_STATES or _skip_remote(rip) or pid == 0:
                continue
            key = (4 if "." in rip else 6, lip, lport, rip, rport)
            seen.add(key)
            if key not in self._tcp:
                self._open(self._tcp, key, pid, "TCP")
            else:
                self._tcp[key].last = time.time()
        gone = [k for k in self._tcp if k not in seen]
        if gone and self.etw:
            self._drain_into(None)            # i byte dell'ultimo secondo arrivano prima della chiusura
        now = time.time()
        for key in gone:
            self._close(self._tcp.pop(key))
            self._closed_tcp[key] = now
        if self._closed_tcp:
            self._closed_tcp = {k: t for k, t in self._closed_tcp.items() if now - t < 30}
        alive = {f.pid for f in self._tcp.values()} | {f.pid for f in self._udp.values()}
        for pid in [p for p in self._apps if p not in alive]:
            if len(self._apps) > 2000:
                self._apps.pop(pid, None)

    # ------------------------------------------------------------------ porte in ascolto
    def _poll_listeners(self):
        out = []
        for ver, lip, lport, _rip, _rport, state, pid in winapi.tcp_table():
            if state == 2:
                out.append({"proto": "TCP", "ip": _norm(lip), "port": lport, "pid": pid,
                            "app": self._app_of(pid) if pid else "System"})
        for ver, lip, lport, pid in winapi.udp_table():
            if lport < EPHEMERAL:
                out.append({"proto": "UDP", "ip": _norm(lip), "port": lport, "pid": pid,
                            "app": self._app_of(pid) if pid else "System"})
        self.listeners = out

    # ------------------------------------------------------------------ ETW: byte e UDP
    def _poll_etw(self):
        self._etw_dns()
        self._drain_into(None)

    def _etw_dns(self):
        """Query DNS dal provider ETW DNS-Client: con il processo che le ha fatte, come le query del telefono."""
        for ts, pid, name, qtype, status, results in self.etw.drain_dns():
            name = name.lower().rstrip(".")
            if not name:
                continue
            k = (pid, name, qtype, status, results)
            prev = self._dns_recent.get(k)
            if prev and ts - prev < 5:              # Windows registra la stessa query più volte
                continue
            self._dns_recent[k] = ts
            answers, cnames = [], []
            for part in results.split(";"):
                part = part.strip()
                if not part:
                    continue
                if part.startswith("type:"):
                    bits = part.split()
                    if len(bits) >= 3:
                        cnames.append(bits[-1].rstrip("."))
                else:
                    answers.append(_norm(part))
            app = self._app_of(pid) if pid else DNS_APP
            self._emit({"ev": "dns", "ts": int(ts), "app": app, "uid": pid, "qname": name,
                        "qtype": winapi.DNS_TYPES.get(qtype, str(qtype)),
                        "rcode": 0 if status == 0 else 3 if status == 9003 else 2,
                        "answers": answers, "cnames": cnames, "server": self._dns_server})
            self._learn_names(name, answers, ts)
        if len(self._dns_recent) > 5000:
            self._dns_recent.clear()

    def _learn_names(self, name: str, answers, now: float):
        """IP -> nome; le connessioni già aperte verso quegli IP ricevono il nome appena scoperto."""
        new = [ip for ip in answers if self._ip_names.get(ip) != name]
        for ip in answers:
            self._ip_names[ip] = name
        if not new:
            return
        for f in list(self._tcp.values()) + list(self._udp.values()):
            if f.key[3] in new and not f.named:
                f.named = True
                self._emit({"ev": "update", "id": f.id, "ts": int(now), "host": name, "host_src": "dns"})

    def _drain_into(self, _unused):
        if not self.etw:
            return
        now = time.time()
        for op, proto, ver, pid, size, a1, p1, a2, p2 in self.etw.drain():
            a1, a2 = _norm(a1), _norm(a2)
            # (a1, p1) = destinazione del pacchetto, (a2, p2) = sorgente; per le ricezioni sono invertite
            if op == "recv" or op == "accept":
                lip, lport, rip, rport = a1, p1, a2, p2
            else:
                lip, lport, rip, rport = a2, p2, a1, p1
            if rip in self._local_ips and lip not in self._local_ips:
                lip, lport, rip, rport = rip, rport, lip, lport
            if _skip_remote(rip):
                continue
            key = (4 if "." in rip else 6, lip, lport, rip, rport)
            if proto == "TCP":
                f = self._tcp.get(key)
                if f is None:
                    if op == "disconnect" or not pid or pid == 4:
                        continue
                    if key in self._closed_tcp and op not in ("connect", "accept"):
                        continue                  # coda di una connessione appena chiusa
                    # connessione breve, aperta e chiusa fra due letture della tabella: la si registra comunque
                    f = self._open(self._tcp, key, pid, "TCP")
                    self._closed_tcp.pop(key, None)
            else:
                f = self._udp.get(key)
                if f is None:
                    if not pid:
                        continue
                    f = self._open(self._udp, key, pid, "UDP")
            if op == "send":
                f.bytes_out += size
            elif op == "recv":
                f.bytes_in += size
            f.last = now

    def _expire_udp(self):
        now = time.time()
        for key in [k for k, f in self._udp.items() if now - f.last > UDP_IDLE]:
            self._close(self._udp.pop(key))

    def _report_bytes(self):
        flows = []
        for f in list(self._tcp.values()) + list(self._udp.values()):
            cur = (f.bytes_out, f.bytes_in)
            if cur != f.reported:
                f.reported = cur
                flows.append([f.id, f.bytes_out, f.bytes_in])
        if flows:
            self._emit({"ev": "bytes", "ts": int(time.time()), "flows": flows})

    # ------------------------------------------------------------------ cache DNS
    def _poll_dns(self):
        now = time.time()
        names = winapi.dns_cache_names()
        self.dns_names = len(names)
        for name, qtype in names:
            if qtype not in (1, 28, 5):
                continue
            k = (name.lower(), qtype)
            prev = self._dns_seen.get(k)
            if prev and now - prev[1] < 30:
                continue
            res = winapi.dns_lookup_cached(name, qtype)
            if res is None:
                continue
            answers = tuple(res["answers"])
            self._dns_seen[k] = (answers, now)
            if prev and prev[0] == answers:
                continue
            self._emit({"ev": "dns", "ts": int(now), "app": DNS_APP, "uid": -1, "qname": name.lower(),
                        "qtype": winapi.DNS_TYPES.get(qtype, str(qtype)), "rcode": res["rcode"], "answers": list(answers),
                        "cnames": res["cnames"], "server": self._dns_server, "ttl": res["ttl"]})
            self._learn_names(name.lower(), answers, now)
        if len(self._dns_seen) > 20000:
            self._dns_seen.clear()
