"""Accesso alle API di Windows (ctypes, nessuna dipendenza esterna) per il monitor locale.

    tcp_table()          connessioni TCP IPv4/IPv6 con il PID del processo (GetExtendedTcpTable)
    process_path(pid)    percorso dell'eseguibile (QueryFullProcessImageNameW)
    version_info(path)   descrizione, azienda, prodotto e versione dell'eseguibile
    exe_icon_png(path)   icona dell'eseguibile in PNG (per il profilo app e il grafo)
    dns_cache()          nomi presenti nella cache DNS di Windows con i loro indirizzi
    is_admin()           il programma gira come amministratore? (serve per il traffico per connessione)
    pc_identity()        nome del PC, sistema operativo, utente, MachineGuid
"""
from __future__ import annotations

import ctypes
import io
import os
import platform
import socket
import struct
import sys
from ctypes import wintypes

IS_WINDOWS = sys.platform == "win32"

AF_INET, AF_INET6 = 2, 23
TCP_TABLE_OWNER_PID_ALL = 5
TCP_STATES = {1: "CLOSED", 2: "LISTEN", 3: "SYN_SENT", 4: "SYN_RCVD", 5: "ESTABLISHED", 6: "FIN_WAIT1",
              7: "FIN_WAIT2", 8: "CLOSE_WAIT", 9: "CLOSING", 10: "LAST_ACK", 11: "TIME_WAIT", 12: "DELETE_TCB"}
ACTIVE_STATES = {3, 4, 5, 6, 7, 8, 9, 10}      # connessione aperta (non in ascolto, non già chiusa)

if IS_WINDOWS:
    _iphlp = ctypes.WinDLL("iphlpapi.dll")
    _k32 = ctypes.WinDLL("kernel32.dll", use_last_error=True)
    _ver = ctypes.WinDLL("version.dll")
    _dns = ctypes.WinDLL("dnsapi.dll")
    _user32 = ctypes.WinDLL("user32.dll")
    _gdi32 = ctypes.WinDLL("gdi32.dll")
    _shell32 = ctypes.WinDLL("shell32.dll")

    _iphlp.GetExtendedTcpTable.argtypes = [ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD), wintypes.BOOL,
                                           wintypes.ULONG, ctypes.c_int, wintypes.ULONG]
    _iphlp.GetExtendedTcpTable.restype = wintypes.DWORD
    _k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    _k32.OpenProcess.restype = wintypes.HANDLE
    _k32.CloseHandle.argtypes = [wintypes.HANDLE]
    _k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                                ctypes.POINTER(wintypes.DWORD)]
    _k32.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4
    _k32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    _k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    _k32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.c_void_p]
    _k32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.c_void_p]


def _port(dw: int) -> int:
    """Le porte nelle tabelle IP Helper sono in ordine di rete nei 16 bit bassi."""
    return ((dw & 0xFF) << 8) | ((dw >> 8) & 0xFF)


def _raw_table(af: int) -> bytes:
    size = wintypes.DWORD(0)
    _iphlp.GetExtendedTcpTable(None, ctypes.byref(size), False, af, TCP_TABLE_OWNER_PID_ALL, 0)
    for _ in range(5):
        buf = ctypes.create_string_buffer(size.value + 4096)
        size = wintypes.DWORD(len(buf))
        rc = _iphlp.GetExtendedTcpTable(buf, ctypes.byref(size), False, af, TCP_TABLE_OWNER_PID_ALL, 0)
        if rc == 0:
            return buf.raw[:size.value]
        if rc != 122:            # ERROR_INSUFFICIENT_BUFFER: la tabella è cresciuta, si riprova
            return b""
    return b""


def tcp_table() -> list[tuple]:
    """[(ipver, ip_locale, porta_locale, ip_remoto, porta_remota, stato, pid), ...]"""
    out = []
    raw = _raw_table(AF_INET)
    if len(raw) >= 4:
        n = struct.unpack_from("<I", raw, 0)[0]
        for i in range(n):
            off = 4 + i * 24
            if off + 24 > len(raw):
                break
            state, la, lp, ra, rp, pid = struct.unpack_from("<IIIIII", raw, off)
            out.append((4, socket.inet_ntoa(struct.pack("<I", la)), _port(lp),
                        socket.inet_ntoa(struct.pack("<I", ra)), _port(rp), state, pid))
    raw = _raw_table(AF_INET6)
    if len(raw) >= 4:
        n = struct.unpack_from("<I", raw, 0)[0]
        for i in range(n):
            off = 4 + i * 56
            if off + 56 > len(raw):
                break
            la = raw[off:off + 16]
            _lscope, lp = struct.unpack_from("<II", raw, off + 16)
            ra = raw[off + 24:off + 40]
            _rscope, rp, state, pid = struct.unpack_from("<IIII", raw, off + 40)
            out.append((6, socket.inet_ntop(socket.AF_INET6, la), _port(lp),
                        socket.inet_ntop(socket.AF_INET6, ra), _port(rp), state, pid))
    return out


# ---------------------------------------------------------------------- processi
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000


def process_path(pid: int) -> str | None:
    if pid in (0, 4):
        return None
    h = _k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return None
    try:
        buf = ctypes.create_unicode_buffer(1024)
        size = wintypes.DWORD(len(buf))
        if _k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
            return buf.value
        return None
    finally:
        _k32.CloseHandle(h)


class _PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
                ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", wintypes.LONG), ("dwFlags", wintypes.DWORD),
                ("szExeFile", wintypes.WCHAR * 260)]


def process_names() -> dict[int, str]:
    """PID -> nome dell'eseguibile per tutti i processi (Toolhelp: funziona anche senza diritti di amministratore,
    quando il percorso completo di un servizio o di un processo di un altro utente non è leggibile)."""
    out: dict[int, str] = {}
    snap = _k32.CreateToolhelp32Snapshot(0x2, 0)       # TH32CS_SNAPPROCESS
    if not snap or snap == wintypes.HANDLE(-1).value:
        return out
    try:
        e = _PROCESSENTRY32W()
        e.dwSize = ctypes.sizeof(e)
        ok = _k32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            out[e.th32ProcessID] = e.szExeFile
            ok = _k32.Process32NextW(snap, ctypes.byref(e))
    finally:
        _k32.CloseHandle(snap)
    return out


def process_start(pid: int) -> int:
    """Istante di creazione del processo (FILETIME): distingue un PID riusato da un altro processo."""
    h = _k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return 0
    try:
        c, e, k, u = (wintypes.FILETIME() for _ in range(4))
        if _k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
            return (c.dwHighDateTime << 32) | c.dwLowDateTime
        return 0
    finally:
        _k32.CloseHandle(h)


def version_info(path: str) -> dict:
    """FileDescription, CompanyName, ProductName, FileVersion dalla risorsa di versione dell'eseguibile."""
    out: dict = {}
    try:
        size = _ver.GetFileVersionInfoSizeW(path, None)
        if not size:
            return out
        buf = ctypes.create_string_buffer(size)
        if not _ver.GetFileVersionInfoW(path, 0, size, buf):
            return out
        ptr, ln = ctypes.c_void_p(), wintypes.UINT()
        langs = []
        if _ver.VerQueryValueW(buf, "\\VarFileInfo\\Translation", ctypes.byref(ptr), ctypes.byref(ln)) and ln.value >= 4:
            data = ctypes.string_at(ptr.value, ln.value)
            for i in range(0, len(data) - 3, 4):
                lang, cp = struct.unpack_from("<HH", data, i)
                langs.append(f"{lang:04x}{cp:04x}")
        langs += ["040904b0", "040904e4", "000004b0"]
        for key, name in (("FileDescription", "description"), ("CompanyName", "company"),
                          ("ProductName", "product"), ("FileVersion", "version")):
            for lc in langs:
                if _ver.VerQueryValueW(buf, f"\\StringFileInfo\\{lc}\\{key}", ctypes.byref(ptr), ctypes.byref(ln)) \
                        and ln.value:
                    val = ctypes.wstring_at(ptr.value, ln.value).rstrip("\x00").strip()
                    if val:
                        out[name] = val
                        break
    except OSError:
        pass
    return out


# ---------------------------------------------------------------------- icone
class _BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG), ("biHeight", wintypes.LONG),
                ("biPlanes", wintypes.WORD), ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG), ("biYPelsPerMeter", wintypes.LONG),
                ("biClrUsed", wintypes.DWORD), ("biClrImportant", wintypes.DWORD)]


def exe_icon_png(path: str, size: int = 48) -> bytes | None:
    """Icona principale dell'eseguibile, disegnata in una bitmap a 32 bit e salvata in PNG (serve Pillow)."""
    try:
        from PIL import Image
    except ImportError:
        return None
    hicon = wintypes.HICON()
    try:
        n = _user32.PrivateExtractIconsW(path, 0, size, size, ctypes.byref(hicon), None, 1, 0)
    except OSError:
        n = 0
    if not n or not hicon:
        return None
    hdc = _user32.GetDC(None)
    mem = _gdi32.CreateCompatibleDC(hdc)
    bmi = _BITMAPINFOHEADER(ctypes.sizeof(_BITMAPINFOHEADER), size, -size, 1, 32, 0, 0, 0, 0, 0, 0)
    bits = ctypes.c_void_p()
    _gdi32.CreateDIBSection.restype = wintypes.HBITMAP
    _gdi32.CreateDIBSection.argtypes = [wintypes.HDC, ctypes.c_void_p, wintypes.UINT, ctypes.POINTER(ctypes.c_void_p),
                                        wintypes.HANDLE, wintypes.DWORD]
    _gdi32.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
    _gdi32.SelectObject.restype = wintypes.HGDIOBJ
    _gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
    _gdi32.DeleteDC.argtypes = [wintypes.HDC]
    _user32.DrawIconEx.argtypes = [wintypes.HDC, ctypes.c_int, ctypes.c_int, wintypes.HICON, ctypes.c_int, ctypes.c_int,
                                   wintypes.UINT, wintypes.HBRUSH, wintypes.UINT]
    _user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
    _user32.DestroyIcon.argtypes = [wintypes.HICON]
    dib = _gdi32.CreateDIBSection(mem, ctypes.byref(bmi), 0, ctypes.byref(bits), None, 0)
    try:
        if not dib or not bits:
            return None
        old = _gdi32.SelectObject(mem, dib)
        _user32.DrawIconEx(mem, 0, 0, hicon, size, size, 0, None, 3)      # DI_NORMAL
        _gdi32.SelectObject(mem, old)
        raw = ctypes.string_at(bits.value, size * size * 4)
        img = Image.frombuffer("RGBA", (size, size), raw, "raw", "BGRA", 0, 1)
        if img.getextrema()[3][1] == 0:          # icona vecchia senza canale alfa: opaca dove c'è colore
            alpha = img.convert("L").point(lambda v: 255 if v else 0)
            img.putalpha(alpha)
        out = io.BytesIO()
        img.save(out, "PNG")
        return out.getvalue()
    except Exception:  # noqa: BLE001 - un'icona è un di più
        return None
    finally:
        if dib:
            _gdi32.DeleteObject(dib)
        _gdi32.DeleteDC(mem)
        _user32.ReleaseDC(None, hdc)
        _user32.DestroyIcon(hicon)


# ---------------------------------------------------------------------- cache DNS
DNS_TYPES = {1: "A", 5: "CNAME", 28: "AAAA", 65: "HTTPS", 12: "PTR", 33: "SRV", 15: "MX", 16: "TXT"}
DNS_QUERY_NO_WIRE_QUERY = 0x10


class _DNS_CACHE_ENTRY(ctypes.Structure):
    pass


_DNS_CACHE_ENTRY._fields_ = [("pNext", ctypes.POINTER(_DNS_CACHE_ENTRY)), ("pszName", ctypes.c_void_p),
                             ("wType", wintypes.WORD), ("wDataLength", wintypes.WORD), ("dwFlags", wintypes.DWORD)]


class _DNS_RECORD(ctypes.Structure):
    pass


_DNS_RECORD._fields_ = [("pNext", ctypes.POINTER(_DNS_RECORD)), ("pName", ctypes.c_wchar_p), ("wType", wintypes.WORD),
                        ("wDataLength", wintypes.WORD), ("Flags", wintypes.DWORD), ("dwTtl", wintypes.DWORD),
                        ("dwReserved", wintypes.DWORD), ("Data", ctypes.c_byte * 16)]

if IS_WINDOWS:
    _dns.DnsQuery_W.argtypes = [wintypes.LPCWSTR, wintypes.WORD, wintypes.DWORD, ctypes.c_void_p,
                                ctypes.POINTER(ctypes.POINTER(_DNS_RECORD)), ctypes.c_void_p]
    _dns.DnsQuery_W.restype = ctypes.c_long
    _dns.DnsRecordListFree.argtypes = [ctypes.c_void_p, ctypes.c_int]
    _dns.DnsFree.argtypes = [ctypes.c_void_p, ctypes.c_int]


def dns_cache_names() -> list[tuple[str, int]]:
    """(nome, tipo) presenti nella cache del client DNS di Windows (funzione non documentata di dnsapi)."""
    out = []
    try:
        fn = _dns.DnsGetCacheDataTable
    except AttributeError:
        return out
    fn.argtypes = [ctypes.POINTER(ctypes.POINTER(_DNS_CACHE_ENTRY))]
    head = ctypes.POINTER(_DNS_CACHE_ENTRY)()
    if not fn(ctypes.byref(head)):
        return out
    p = head
    while p:
        e = p.contents
        nxt = e.pNext
        if e.pszName:
            out.append((ctypes.wstring_at(e.pszName), e.wType))
            _dns.DnsFree(e.pszName, 0)
        _dns.DnsFree(ctypes.cast(p, ctypes.c_void_p), 0)
        p = nxt
    return out


def dns_lookup_cached(name: str, qtype: int) -> dict | None:
    """Risposta presente in cache per (nome, tipo), senza fare query in rete. None se non c'è."""
    res = ctypes.POINTER(_DNS_RECORD)()
    rc = _dns.DnsQuery_W(name, qtype, DNS_QUERY_NO_WIRE_QUERY, None, ctypes.byref(res), None)
    if rc != 0:
        return {"rcode": 3, "answers": [], "cnames": [], "ttl": 0} if rc == 9003 else None   # DNS_ERROR_RCODE_NAME_ERROR
    answers, cnames, ttl = [], [], 0
    try:
        p = res
        while p:
            r = p.contents
            data = bytes(r.Data)
            if r.wType == 1:
                answers.append(socket.inet_ntoa(data[:4]))
            elif r.wType == 28:
                answers.append(socket.inet_ntop(socket.AF_INET6, data[:16]))
            elif r.wType == 5:
                ptr = ctypes.cast(ctypes.addressof(r) + _DNS_RECORD.Data.offset, ctypes.POINTER(ctypes.c_wchar_p))
                if ptr.contents.value:
                    cnames.append(ptr.contents.value)
            ttl = max(ttl, r.dwTtl)
            p = r.pNext
    finally:
        _dns.DnsRecordListFree(res, 1)
    return {"rcode": 0, "answers": answers, "cnames": cnames, "ttl": ttl}


def dns_servers() -> list[str]:
    """Server DNS configurati (dal registro delle interfacce): solo indicativi, per il tab DNS."""
    out: list[str] = []
    try:
        import winreg
        base = r"SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(winreg.QueryInfoKey(k)[0]):
                try:
                    with winreg.OpenKey(k, winreg.EnumKey(k, i)) as sub:
                        for v in ("NameServer", "DhcpNameServer"):
                            try:
                                val = winreg.QueryValueEx(sub, v)[0]
                            except OSError:
                                continue
                            for s in str(val).replace(",", " ").split():
                                if s and s not in out:
                                    out.append(s)
                except OSError:
                    continue
    except (ImportError, OSError):
        pass
    return out


# ---------------------------------------------------------------------- sistema
def is_admin() -> bool:
    try:
        return bool(_shell32.IsUserAnAdmin())
    except (OSError, AttributeError, NameError):
        return False


def pc_identity() -> dict:
    """Identità del PC per le sessioni e il report (al posto di modello/seriale/Android ID del telefono)."""
    host = socket.gethostname()
    d = {"serial": host, "model": host, "brand": "", "os": f"{platform.system()} {platform.release()} ({platform.version()})",
         "user": os.environ.get("USERNAME", ""), "arch": platform.machine()}
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Cryptography", 0,
                            winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as k:
            d["android_id"] = d["machine_id"] = winreg.QueryValueEx(k, "MachineGuid")[0]
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion") as k:
            name = winreg.QueryValueEx(k, "ProductName")[0]
            try:
                disp = winreg.QueryValueEx(k, "DisplayVersion")[0]
            except OSError:
                disp = ""
            build = winreg.QueryValueEx(k, "CurrentBuildNumber")[0]
            if int(build) >= 22000:
                name = name.replace("Windows 10", "Windows 11")
            d["os"] = f"{name} {disp} (build {build})".replace("  ", " ")
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\BIOS") as k:
            d["manufacturer"] = winreg.QueryValueEx(k, "SystemManufacturer")[0]
            d["product"] = winreg.QueryValueEx(k, "SystemProductName")[0]
    except (ImportError, OSError, ValueError):
        pass
    return d


# ---------------------------------------------------------------------- albero dei processi, riga di comando
def process_table() -> dict[int, tuple[str, int]]:
    """PID -> (nome dell'eseguibile, PID del padre) per tutti i processi (Toolhelp, senza amministratore)."""
    out: dict[int, tuple[str, int]] = {}
    snap = _k32.CreateToolhelp32Snapshot(0x2, 0)
    if not snap or snap == wintypes.HANDLE(-1).value:
        return out
    try:
        e = _PROCESSENTRY32W()
        e.dwSize = ctypes.sizeof(e)
        ok = _k32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            out[e.th32ProcessID] = (e.szExeFile, e.th32ParentProcessID)
            ok = _k32.Process32NextW(snap, ctypes.byref(e))
    finally:
        _k32.CloseHandle(snap)
    return out


class _UNICODE_STRING(ctypes.Structure):
    _fields_ = [("Length", wintypes.USHORT), ("MaximumLength", wintypes.USHORT), ("Buffer", ctypes.c_void_p)]


def process_cmdline(pid: int) -> str | None:
    """Riga di comando del processo (NtQueryInformationProcess, classe 60: Windows 8.1+). None se non leggibile
    (processi protetti o, senza amministratore, di altri utenti)."""
    if pid in (0, 4):
        return None
    h = _k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return None
    try:
        nt = ctypes.WinDLL("ntdll.dll")
        nt.NtQueryInformationProcess.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.ULONG,
                                                 ctypes.POINTER(wintypes.ULONG)]
        need = wintypes.ULONG(0)
        nt.NtQueryInformationProcess(h, 60, None, 0, ctypes.byref(need))
        if not need.value:
            return None
        buf = ctypes.create_string_buffer(need.value)
        if nt.NtQueryInformationProcess(h, 60, buf, need, ctypes.byref(need)) != 0:
            return None
        us = _UNICODE_STRING.from_buffer(buf)
        if not us.Buffer or not us.Length:
            return ""
        return ctypes.wstring_at(us.Buffer, us.Length // 2)
    except OSError:
        return None
    finally:
        _k32.CloseHandle(h)


# ---------------------------------------------------------------------- servizi (svchost)
class _SERVICE_STATUS_PROCESS(ctypes.Structure):
    _fields_ = [("dwServiceType", wintypes.DWORD), ("dwCurrentState", wintypes.DWORD),
                ("dwControlsAccepted", wintypes.DWORD), ("dwWin32ExitCode", wintypes.DWORD),
                ("dwServiceSpecificExitCode", wintypes.DWORD), ("dwCheckPoint", wintypes.DWORD),
                ("dwWaitHint", wintypes.DWORD), ("dwProcessId", wintypes.DWORD), ("dwServiceFlags", wintypes.DWORD)]


class _ENUM_SERVICE_STATUS_PROCESSW(ctypes.Structure):
    _fields_ = [("lpServiceName", wintypes.LPWSTR), ("lpDisplayName", wintypes.LPWSTR),
                ("ServiceStatusProcess", _SERVICE_STATUS_PROCESS)]


def services_by_pid() -> dict[int, list[tuple[str, str]]]:
    """PID -> [(nome del servizio, nome visualizzato), ...] dei servizi in esecuzione (senza amministratore)."""
    out: dict[int, list[tuple[str, str]]] = {}
    adv = ctypes.WinDLL("advapi32.dll")
    adv.OpenSCManagerW.restype = wintypes.HANDLE
    adv.OpenSCManagerW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD]
    adv.EnumServicesStatusExW.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.DWORD, wintypes.DWORD,
                                          ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD),
                                          ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(wintypes.DWORD), wintypes.LPCWSTR]
    adv.CloseServiceHandle.argtypes = [wintypes.HANDLE]
    scm = adv.OpenSCManagerW(None, None, 0x0004)          # SC_MANAGER_ENUMERATE_SERVICE
    if not scm:
        return out
    try:
        need, count, resume = wintypes.DWORD(0), wintypes.DWORD(0), wintypes.DWORD(0)
        adv.EnumServicesStatusExW(scm, 0, 0x30, 1, None, 0, ctypes.byref(need), ctypes.byref(count),
                                  ctypes.byref(resume), None)      # SERVICE_WIN32, SERVICE_ACTIVE
        buf = ctypes.create_string_buffer(need.value + 4096)
        resume = wintypes.DWORD(0)
        if not adv.EnumServicesStatusExW(scm, 0, 0x30, 1, buf, len(buf), ctypes.byref(need), ctypes.byref(count),
                                         ctypes.byref(resume), None):
            return out
        arr = ctypes.cast(buf, ctypes.POINTER(_ENUM_SERVICE_STATUS_PROCESSW))
        for i in range(count.value):
            e = arr[i]
            pid = e.ServiceStatusProcess.dwProcessId
            if pid:
                out.setdefault(pid, []).append((e.lpServiceName or "", e.lpDisplayName or e.lpServiceName or ""))
    finally:
        adv.CloseServiceHandle(scm)
    return out


# ---------------------------------------------------------------------- socket in ascolto
def _raw_udp(af: int) -> bytes:
    size = wintypes.DWORD(0)
    fn = _iphlp.GetExtendedUdpTable
    fn.argtypes = [ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD), wintypes.BOOL, wintypes.ULONG, ctypes.c_int,
                   wintypes.ULONG]
    fn(None, ctypes.byref(size), False, af, 1, 0)                  # UDP_TABLE_OWNER_PID
    for _ in range(5):
        buf = ctypes.create_string_buffer(size.value + 4096)
        size = wintypes.DWORD(len(buf))
        rc = fn(buf, ctypes.byref(size), False, af, 1, 0)
        if rc == 0:
            return buf.raw[:size.value]
        if rc != 122:
            return b""
    return b""


def udp_table() -> list[tuple]:
    """[(ipver, ip_locale, porta_locale, pid), ...]: socket UDP aperti (in ascolto o usati per inviare)."""
    out = []
    raw = _raw_udp(AF_INET)
    if len(raw) >= 4:
        n = struct.unpack_from("<I", raw, 0)[0]
        for i in range(n):
            off = 4 + i * 12
            if off + 12 > len(raw):
                break
            la, lp, pid = struct.unpack_from("<III", raw, off)
            out.append((4, socket.inet_ntoa(struct.pack("<I", la)), _port(lp), pid))
    raw = _raw_udp(AF_INET6)
    if len(raw) >= 4:
        n = struct.unpack_from("<I", raw, 0)[0]
        for i in range(n):
            off = 4 + i * 28
            if off + 28 > len(raw):
                break
            la = raw[off:off + 16]
            _scope, lp, pid = struct.unpack_from("<III", raw, off + 16)
            out.append((6, socket.inet_ntop(socket.AF_INET6, la), _port(lp), pid))
    return out
