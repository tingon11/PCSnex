"""Traceroute veloce, senza amministratore: la catena dei router fra il PC e una destinazione.

IPv4: API ICMP di Windows (IcmpSendEcho) con TTL crescente; tutti i TTL partono insieme in thread
separati, quindi una traccia completa dura circa quanto il timeout (~1-2 s) invece di decine di
secondi come tracert. IPv6: tracert -6 -d (più lento).
Un hop che non risponde è None ("*"): molti router non mandano il "TTL scaduto" o lo limitano.
Le CDN fanno finire la catena vicino: il server che risponde è spesso nella tua città.
"""
from __future__ import annotations

import ctypes
import re
import socket
import struct
import subprocess
import threading
from ctypes import wintypes
from dataclasses import dataclass

MAX_HOPS = 30
TIMEOUT_MS = 1200
IP_SUCCESS = 0
IP_TTL_EXPIRED_TRANSIT = 11013
IP_TTL_EXPIRED_REASSEM = 11014
IP_DEST_UNREACHABLE = (11002, 11003, 11004, 11005)


@dataclass
class Hop:
    ttl: int
    ip: str | None          # None = nessuna risposta ("*")
    rtt: int | None = None  # millisecondi
    final: bool = False     # ha risposto la destinazione


class _IP_OPTION_INFORMATION(ctypes.Structure):
    _fields_ = [("Ttl", ctypes.c_ubyte), ("Tos", ctypes.c_ubyte), ("Flags", ctypes.c_ubyte),
                ("OptionsSize", ctypes.c_ubyte), ("OptionsData", ctypes.c_void_p)]


class _ICMP_ECHO_REPLY(ctypes.Structure):
    _fields_ = [("Address", wintypes.ULONG), ("Status", wintypes.ULONG), ("RoundTripTime", wintypes.ULONG),
                ("DataSize", wintypes.USHORT), ("Reserved", wintypes.USHORT), ("Data", ctypes.c_void_p),
                ("Options", _IP_OPTION_INFORMATION)]


_icmp = None
_icmp_lock = threading.Lock()


def _api():
    """La DLL con i tipi già impostati. Con il lucchetto: i thread dei vari hop partono insieme e uno non
    deve usare IcmpCreateFile prima che abbia il tipo di ritorno giusto (handle a 64 bit troncato = crash)."""
    global _icmp
    with _icmp_lock:
        if _icmp is None:
            dll = ctypes.WinDLL("iphlpapi.dll")
            dll.IcmpCreateFile.restype = wintypes.HANDLE
            dll.IcmpCreateFile.argtypes = []
            dll.IcmpCloseHandle.argtypes = [wintypes.HANDLE]
            dll.IcmpCloseHandle.restype = wintypes.BOOL
            dll.IcmpSendEcho.argtypes = [wintypes.HANDLE, wintypes.ULONG, ctypes.c_void_p, wintypes.WORD,
                                         ctypes.POINTER(_IP_OPTION_INFORMATION), ctypes.c_void_p, wintypes.DWORD,
                                         wintypes.DWORD]
            dll.IcmpSendEcho.restype = wintypes.DWORD
            _icmp = dll
    return _icmp


def _probe(dst: int, ttl: int, timeout: int) -> tuple[str | None, int | None, int]:
    """Un pacchetto ICMP con quel TTL: (chi ha risposto, ms, stato)."""
    api = _api()
    h = api.IcmpCreateFile()
    if not h or h == wintypes.HANDLE(-1).value:
        return None, None, -1
    try:
        data = b"PCSnex-trace" + bytes(20)
        opts = _IP_OPTION_INFORMATION(ttl, 0, 0, 0, None)
        size = ctypes.sizeof(_ICMP_ECHO_REPLY) + len(data) + 8 + 64
        buf = ctypes.create_string_buffer(size)
        try:
            n = api.IcmpSendEcho(h, dst, data, len(data), ctypes.byref(opts), buf, size, timeout)
        except OSError:
            return None, None, -1
        if not n:
            return None, None, -1
        r = _ICMP_ECHO_REPLY.from_buffer(buf)
        return socket.inet_ntoa(struct.pack("<I", r.Address)), int(r.RoundTripTime), int(r.Status)
    finally:
        api.IcmpCloseHandle(h)


def _trace4(ip: str, max_hops: int, timeout: int) -> list[Hop]:
    dst = struct.unpack("<I", socket.inet_aton(ip))[0]
    res: dict[int, tuple] = {}

    def run(ttl):
        best = (None, None, -1)
        for _ in range(2):                         # due tentativi: un router può perdere il primo
            got = _probe(dst, ttl, timeout)
            if got[0]:
                best = got
                break
        res[ttl] = best
    threads = [threading.Thread(target=run, args=(t,), daemon=True) for t in range(1, max_hops + 1)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout / 1000 * 2 + 3)
    hops = []
    for ttl in range(1, max_hops + 1):
        addr, rtt, status = res.get(ttl, (None, None, -1))
        final = status == IP_SUCCESS and addr == ip
        if status in IP_DEST_UNREACHABLE and addr:
            final = True
        hops.append(Hop(ttl, addr if status in (IP_SUCCESS, IP_TTL_EXPIRED_TRANSIT, IP_TTL_EXPIRED_REASSEM)
                        or final else None, rtt if addr else None, final))
        if final:
            break
    # dopo l'ultimo hop che risponde ci sono solo "*": se ne tengono al massimo 2
    last = max((i for i, h in enumerate(hops) if h.ip), default=-1)
    return hops[:last + 3] if not hops[-1].final else hops


def _trace6(ip: str, max_hops: int, timeout: int) -> list[Hop]:
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        out = subprocess.run(["tracert", "-6", "-d", "-h", str(max_hops), "-w", str(timeout), ip], capture_output=True,
                             text=True, timeout=max_hops * timeout * 3 / 1000 + 10, creationflags=flags,
                             errors="replace").stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    hops = []
    for line in out.splitlines():
        m = re.match(r"\s*(\d+)\s+(.*)$", line)
        if not m:
            continue
        ttl, rest = int(m.group(1)), m.group(2)
        times = [int(x) for x in re.findall(r"(\d+)\s*ms", rest)]
        addr = rest.split()[-1] if rest.split() else ""
        ok = ":" in addr and not addr.endswith(".")
        hops.append(Hop(ttl, addr if ok else None, min(times) if times and ok else None, ok and addr == ip))
    return hops


def traceroute(ip: str, max_hops: int = MAX_HOPS, timeout: int = TIMEOUT_MS) -> list[Hop]:
    """Gli hop fino a `ip` (il primo è di solito il router di casa)."""
    if ":" in ip:
        return _trace6(ip, max_hops, timeout)
    return _trace4(ip, max_hops, timeout)
