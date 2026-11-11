"""Client dello stream JSON-lines dell'agent simulato (modalità demo, tools/fake_agent.py), con riconnessione."""
from __future__ import annotations

import json
import socket
import threading
from typing import Callable

from .i18n import tr

HEARTBEAT_TIMEOUT = 15.0   # l'agent invia un "ping" ogni 5 s se non ci sono eventi


class StreamClient(threading.Thread):
    """Si collega a host:port e consegna ogni evento a `on_event`; se la connessione cade si ricollega
    chiedendo gli eventi persi: {"cmd":"since","seq":<ultimo visto>}."""

    def __init__(self, host: str, port: int, on_event: Callable[[dict], None],
                 on_status: Callable[..., None], watchdog: int = 0):
        super().__init__(daemon=True, name="StreamClient")
        self.host, self.port = host, port
        self.on_event, self.on_status = on_event, on_status
        # watchdog > 0: l'agent si ferma da solo se resta senza questo PC per N secondi
        self.watchdog = watchdog
        self.last_seq = 0
        self.connected = False
        self.vpn_on: bool | None = None
        self.instance: str | None = None
        self._stop = threading.Event()
        self._sock: socket.socket | None = None

    def stop(self):
        self._stop.set()
        try:
            if self._sock:
                self._sock.close()
        except OSError:
            pass

    # ------------------------------------------------------------------
    def run(self):
        failures = 0
        while not self._stop.is_set():
            got_data = False
            try:
                got_data = self._session()
            except (OSError, ValueError) as e:
                self.on_status(tr("connessione persa: {e}", e=e), "err")
            self.connected = False
            if self._stop.is_set():
                break
            failures = 0 if got_data else failures + 1
            self._recover(failures)
            # backoff: 0.5 s, 1 s, 2 s ... fino a 5 s
            self._stop.wait(min(5.0, 0.5 * (2 ** min(failures, 4))) if failures else 0.5)

    def _session(self) -> bool:
        """Una sessione di lettura. Ritorna True se ha ricevuto almeno l'hello."""
        s = socket.create_connection((self.host, self.port), timeout=5)
        self._sock = s
        got_hello = False
        try:
            s.settimeout(HEARTBEAT_TIMEOUT)
            # Comando iniziale: ripresa dello stream dal punto in cui eravamo rimasti
            cmd = {"cmd": "since", "seq": self.last_seq}
            if self.watchdog:
                cmd["watchdog"] = self.watchdog
            s.sendall((json.dumps(cmd) + "\n").encode())
            buf = b""
            while not self._stop.is_set():
                try:
                    chunk = s.recv(65536)
                except socket.timeout:
                    self.on_status(tr("nessun dato da 15 s, riconnessione..."), "err")
                    return got_hello
                if not chunk:
                    if not got_hello:
                        self.on_status(tr("l'agent simulato non risponde"), "err")
                    return got_hello
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    if not line.strip():
                        continue
                    try:
                        ev = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    kind = ev.get("ev")
                    if kind == "hello":
                        got_hello = True
                        self.connected = True
                        self.vpn_on = ev.get("vpn")
                        # Se l'agent sul telefono è stato riavviato i numeri di sequenza
                        # ripartono da 1: ci ricolleghiamo chiedendo tutto dall'inizio.
                        inst = ev.get("instance")
                        if self.instance is not None and inst != self.instance and self.last_seq > 0:
                            self.instance, self.last_seq = inst, 0
                            self.on_status(tr("agent riavviato, risincronizzazione..."))
                            return True
                        self.instance = inst
                        self.on_status(tr("collegato (eventi recuperati: {n})", n=ev.get("replay", 0)), "ok")
                        continue
                    if kind in ("ping", "status"):
                        self.vpn_on = ev.get("vpn", self.vpn_on)
                    seq = ev.get("seq")
                    if isinstance(seq, int):
                        if seq <= self.last_seq:
                            continue        # duplicato (già ricevuto prima della disconnessione)
                        self.last_seq = seq
                    self.on_event(ev)
        finally:
            try:
                s.close()
            except OSError:
                pass
        return got_hello

    def _recover(self, failures: int):
        self.on_status(tr("riconnessione a {addr}...", addr=f"{self.host}:{self.port}"))
