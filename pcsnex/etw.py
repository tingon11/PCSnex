"""Traffico per connessione (TCP e UDP) dal provider ETW Microsoft-Windows-Kernel-Network.

Serve l'esecuzione come amministratore. Una sessione ETW in tempo reale riceve un evento per ogni
invio/ricezione con PID, byte, indirizzi e porte: da qui i byte di ogni connessione TCP e le
"connessioni" UDP (QUIC, DNS, giochi, VoIP...) che le tabelle di Windows non mostrano.
Niente contenuti: solo metadati, come in DroidSnex.

    k = KernelNetTrace(); k.start()      # thread: ProcessTrace blocca finché la sessione è aperta
    for ev in k.drain(): ...             # (opcode, proto, ipver, pid, size, a1, p1, a2, p2)
    k.stop()
"""
from __future__ import annotations

import ctypes
import socket
import struct
import threading
import time
import uuid
from ctypes import wintypes

SESSION_NAME = "PCSnex-KernelNetwork"
PROVIDER = uuid.UUID("7DD42A49-5329-4832-8DFD-43D979153A88")     # Microsoft-Windows-Kernel-Network
KEYWORDS = 0x10 | 0x20                                          # IPv4 | IPv6
DNS_PROVIDER = uuid.UUID("1C95126E-7EEA-49A9-A3FE-A378B03DDB4D")  # Microsoft-Windows-DNS-Client
DNS_QUERY_DONE = 3008                                           # query completata: nome, tipo, esito, risposte
_NET_GUID = PROVIDER.bytes_le
_DNS_GUID = DNS_PROVIDER.bytes_le

# id evento -> (operazione, protocollo, versione IP)
EVENTS = {
    10: ("send", "TCP", 4), 11: ("recv", "TCP", 4), 12: ("connect", "TCP", 4), 13: ("disconnect", "TCP", 4),
    15: ("accept", "TCP", 4), 16: ("connect", "TCP", 4),
    26: ("send", "TCP", 6), 27: ("recv", "TCP", 6), 28: ("connect", "TCP", 6), 29: ("disconnect", "TCP", 6),
    31: ("accept", "TCP", 6), 32: ("connect", "TCP", 6),
    42: ("send", "UDP", 4), 43: ("recv", "UDP", 4), 58: ("send", "UDP", 6), 59: ("recv", "UDP", 6),
}

WNODE_FLAG_TRACED_GUID = 0x00020000
EVENT_TRACE_REAL_TIME_MODE = 0x00000100
EVENT_TRACE_CONTROL_STOP = 1
PROCESS_TRACE_MODE_REAL_TIME = 0x00000100
PROCESS_TRACE_MODE_EVENT_RECORD = 0x10000000
INVALID_HANDLE = 0xFFFFFFFFFFFFFFFF
ERROR_ALREADY_EXISTS = 183


class GUID(ctypes.Structure):
    _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD), ("Data3", wintypes.WORD),
                ("Data4", ctypes.c_ubyte * 8)]

    @classmethod
    def of(cls, u: uuid.UUID) -> "GUID":
        g = cls()
        ctypes.memmove(ctypes.byref(g), u.bytes_le, 16)
        return g


class WNODE_HEADER(ctypes.Structure):
    _fields_ = [("BufferSize", wintypes.ULONG), ("ProviderId", wintypes.ULONG), ("HistoricalContext", ctypes.c_uint64),
                ("TimeStamp", ctypes.c_int64), ("Guid", GUID), ("ClientContext", wintypes.ULONG),
                ("Flags", wintypes.ULONG)]


class EVENT_TRACE_PROPERTIES(ctypes.Structure):
    _fields_ = [("Wnode", WNODE_HEADER), ("BufferSize", wintypes.ULONG), ("MinimumBuffers", wintypes.ULONG),
                ("MaximumBuffers", wintypes.ULONG), ("MaximumFileSize", wintypes.ULONG), ("LogFileMode", wintypes.ULONG),
                ("FlushTimer", wintypes.ULONG), ("EnableFlags", wintypes.ULONG), ("AgeLimit", wintypes.LONG),
                ("NumberOfBuffers", wintypes.ULONG), ("FreeBuffers", wintypes.ULONG), ("EventsLost", wintypes.ULONG),
                ("BuffersWritten", wintypes.ULONG), ("LogBuffersLost", wintypes.ULONG),
                ("RealTimeBuffersLost", wintypes.ULONG), ("LoggerThreadId", wintypes.HANDLE),
                ("LogFileNameOffset", wintypes.ULONG), ("LoggerNameOffset", wintypes.ULONG)]


class _PropsBuf(ctypes.Structure):
    _fields_ = [("props", EVENT_TRACE_PROPERTIES), ("name", ctypes.c_wchar * 256)]


EVENT_RECORD_CALLBACK = ctypes.WINFUNCTYPE(None, ctypes.c_void_p)


class EVENT_TRACE_LOGFILEW(ctypes.Structure):
    _fields_ = [("LogFileName", wintypes.LPWSTR), ("LoggerName", wintypes.LPWSTR), ("CurrentTime", ctypes.c_int64),
                ("BuffersRead", wintypes.ULONG), ("ProcessTraceMode", wintypes.ULONG),
                ("CurrentEvent", ctypes.c_uint64 * 11),          # EVENT_TRACE (88 byte)
                ("LogfileHeader", ctypes.c_uint64 * 35),         # TRACE_LOGFILE_HEADER (280 byte)
                ("BufferCallback", ctypes.c_void_p), ("BufferSize", wintypes.ULONG), ("Filled", wintypes.ULONG),
                ("EventsLost", wintypes.ULONG), ("EventRecordCallback", EVENT_RECORD_CALLBACK),
                ("IsKernelTrace", wintypes.ULONG), ("Context", ctypes.c_void_p)]


def _api():
    adv = ctypes.WinDLL("advapi32.dll")
    adv.StartTraceW.argtypes = [ctypes.POINTER(ctypes.c_uint64), wintypes.LPCWSTR, ctypes.c_void_p]
    adv.StartTraceW.restype = wintypes.ULONG
    adv.ControlTraceW.argtypes = [ctypes.c_uint64, wintypes.LPCWSTR, ctypes.c_void_p, wintypes.ULONG]
    adv.ControlTraceW.restype = wintypes.ULONG
    adv.EnableTraceEx2.argtypes = [ctypes.c_uint64, ctypes.POINTER(GUID), wintypes.ULONG, ctypes.c_ubyte,
                                   ctypes.c_uint64, ctypes.c_uint64, wintypes.ULONG, ctypes.c_void_p]
    adv.EnableTraceEx2.restype = wintypes.ULONG
    adv.OpenTraceW.argtypes = [ctypes.POINTER(EVENT_TRACE_LOGFILEW)]
    adv.OpenTraceW.restype = ctypes.c_uint64
    adv.ProcessTrace.argtypes = [ctypes.POINTER(ctypes.c_uint64), wintypes.ULONG, ctypes.c_void_p, ctypes.c_void_p]
    adv.ProcessTrace.restype = wintypes.ULONG
    adv.CloseTrace.argtypes = [ctypes.c_uint64]
    adv.CloseTrace.restype = wintypes.ULONG
    return adv


def _props() -> _PropsBuf:
    b = _PropsBuf()
    p = b.props
    p.Wnode.BufferSize = ctypes.sizeof(_PropsBuf)
    p.Wnode.Flags = WNODE_FLAG_TRACED_GUID
    p.Wnode.ClientContext = 1                    # timestamp QPC
    p.LogFileMode = EVENT_TRACE_REAL_TIME_MODE
    p.BufferSize = 64                            # KB
    p.MinimumBuffers = 8
    p.MaximumBuffers = 64
    p.FlushTimer = 1                             # secondi
    p.LoggerNameOffset = _PropsBuf.name.offset
    return b


class KernelNetTrace(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True, name="KernelNetTrace")
        self.error: str | None = None
        self.running = False
        self._session = ctypes.c_uint64(0)
        self._trace = INVALID_HANDLE
        self._lock = threading.Lock()
        self._buf: list[tuple] = []
        self._cb = EVENT_RECORD_CALLBACK(self._on_event)      # riferimento tenuto: niente garbage collection
        self._ready = threading.Event()
        self.events = 0
        self.dns = False
        self._dns: list[tuple] = []

    # ------------------------------------------------------------------ avvio / stop
    def start(self) -> bool:  # type: ignore[override]
        """Apre la sessione ETW e avvia il thread di lettura. False (con `error`) se non è possibile."""
        try:
            self.adv = _api()
            props = _props()
            rc = self.adv.StartTraceW(ctypes.byref(self._session), SESSION_NAME, ctypes.byref(props))
            if rc == ERROR_ALREADY_EXISTS:           # sessione rimasta aperta da un'esecuzione precedente
                self.adv.ControlTraceW(0, SESSION_NAME, ctypes.byref(_props()), EVENT_TRACE_CONTROL_STOP)
                props = _props()
                rc = self.adv.StartTraceW(ctypes.byref(self._session), SESSION_NAME, ctypes.byref(props))
            if rc != 0:
                self.error = "StartTrace: " + (ctypes.FormatError(rc) or str(rc)).strip()
                return False
            guid = GUID.of(PROVIDER)
            rc = self.adv.EnableTraceEx2(self._session.value, ctypes.byref(guid), 1, 4, KEYWORDS, 0, 0, None)
            if rc != 0:
                self.error = "EnableTraceEx2: " + (ctypes.FormatError(rc) or str(rc)).strip()
                self._stop_session()
                return False
            # query DNS con il PID del processo che le fa (facoltativo: senza, restano la cache e il reverse DNS)
            dguid = GUID.of(DNS_PROVIDER)
            self.dns = self.adv.EnableTraceEx2(self._session.value, ctypes.byref(dguid), 1, 5, 0xFFFFFFFFFFFFFFFF,
                                               0, 0, None) == 0
            lf = EVENT_TRACE_LOGFILEW()
            lf.LoggerName = SESSION_NAME
            lf.ProcessTraceMode = PROCESS_TRACE_MODE_REAL_TIME | PROCESS_TRACE_MODE_EVENT_RECORD
            lf.EventRecordCallback = self._cb
            self._lf = lf
            self._trace = self.adv.OpenTraceW(ctypes.byref(lf))
            if self._trace == INVALID_HANDLE:
                self.error = "OpenTrace: " + ctypes.FormatError(ctypes.get_last_error() or 0).strip()
                self._stop_session()
                return False
        except (OSError, AttributeError) as e:
            self.error = str(e)
            return False
        self.running = True
        super().start()
        return True

    def run(self):
        h = ctypes.c_uint64(self._trace)
        try:
            self.adv.ProcessTrace(ctypes.byref(h), 1, None, None)
        except OSError as e:
            self.error = str(e)
        self.running = False

    def _stop_session(self):
        try:
            self.adv.ControlTraceW(self._session.value, None, ctypes.byref(_props()), EVENT_TRACE_CONTROL_STOP)
        except OSError:
            pass

    def stop(self):
        if self._trace != INVALID_HANDLE:
            try:
                self.adv.CloseTrace(self._trace)
            except OSError:
                pass
            self._trace = INVALID_HANDLE
        if self._session.value:
            self._stop_session()
            self._session = ctypes.c_uint64(0)
        self.running = False

    # ------------------------------------------------------------------ eventi
    def _on_event(self, rec):
        try:
            eid = ctypes.c_uint16.from_address(rec + 40).value
            prov = ctypes.string_at(rec + 24, 16)
            if prov == _DNS_GUID:
                if eid == DNS_QUERY_DONE:
                    self._on_dns(rec)
                return
            if prov != _NET_GUID:
                return
            kind = EVENTS.get(eid)
            if kind is None:
                return
            ln = ctypes.c_uint16.from_address(rec + 86).value
            ptr = ctypes.c_void_p.from_address(rec + 96).value
            if not ptr:
                return
            data = ctypes.string_at(ptr, ln)
            op, proto, ver = kind
            if ver == 4:
                if ln < 20:
                    return
                pid, size = struct.unpack_from("<II", data, 0)
                a1, a2 = socket.inet_ntoa(data[8:12]), socket.inet_ntoa(data[12:16])
                p1, p2 = struct.unpack_from(">HH", data, 16)
            else:
                if ln < 44:
                    return
                pid, size = struct.unpack_from("<II", data, 0)
                a1 = socket.inet_ntop(socket.AF_INET6, data[8:24])
                a2 = socket.inet_ntop(socket.AF_INET6, data[24:40])
                p1, p2 = struct.unpack_from(">HH", data, 40)
            # a1/p1 = destinazione, a2/p2 = sorgente (come nel manifest: daddr, saddr, dport, sport)
            with self._lock:
                self._buf.append((op, proto, ver, pid, size, a1, p1, a2, p2))
                self.events += 1
                if len(self._buf) > 500_000:          # il lettore è fermo: non si cresce all'infinito
                    del self._buf[:100_000]
        except Exception:  # noqa: BLE001 - mai eccezioni dentro la callback di ETW
            pass

    def _on_dns(self, rec):
        """Evento 3008: QueryName, QueryType (u32), QueryOptions (u64), QueryStatus (u32), QueryResults."""
        ln = ctypes.c_uint16.from_address(rec + 86).value
        ptr = ctypes.c_void_p.from_address(rec + 96).value
        if not ptr or ln < 18:
            return
        pid = ctypes.c_uint32.from_address(rec + 12).value
        data = ctypes.string_at(ptr, ln)
        end = 0
        while end + 1 < len(data) and data[end:end + 2] != bytes(2):
            end += 2
        name = data[:end].decode("utf-16-le", "replace")
        off = end + 2
        if off + 16 > len(data):
            return
        qtype, = struct.unpack_from("<I", data, off)
        status, = struct.unpack_from("<I", data, off + 12)
        results = data[off + 16:].decode("utf-16-le", "replace").split(chr(0), 1)[0]
        with self._lock:
            self._dns.append((time.time(), pid, name, qtype, status, results))
            if len(self._dns) > 50_000:
                del self._dns[:10_000]

    def drain_dns(self) -> list[tuple]:
        """[(istante, pid, nome, tipo, stato, risposte "type: 5 x;::ffff:1.2.3.4;"), ...]"""
        with self._lock:
            out, self._dns = self._dns, []
        return out

    def drain(self) -> list[tuple]:
        with self._lock:
            out, self._buf = self._buf, []
        return out
