"""Alert sulle connessioni: cose che meritano uno sguardo mentre il monitor gira.

Regole (ognuna scatta una volta per destinazione/app):
  * new_untrusted  prima connessione verso una destinazione non fidata
  * new_country    primo IP in un paese mai visto in questa sessione
  * odd_port       porta diversa da quelle comuni (80, 443, 53, 853, 123, 5228...)
  * reputation     dominio presente in una lista di reputazione (tracker / malware)
  * doh            DNS-over-HTTPS/TLS: resolver pubblico contattato sulla 443/853,
                   che scavalca il DNS di sistema (e quindi il tab DNS)
Solo PCSnex (PC):
  * unsigned       programma senza firma digitale che si collega a Internet
  * badsig         firma digitale non valida (file modificato, certificato non attendibile...)
  * lolbin         programma di sistema spesso abusato (PowerShell, rundll32, mshta, certutil...)
                   che si collega a Internet; più grave se l'ha avviato Office o un lettore PDF
  * inbound        connessione in entrata verso un programma in ascolto
  * beacon         connessioni a intervalli regolari verso la stessa destinazione (beacon.py)
"""
from __future__ import annotations

import time
from dataclasses import dataclass

from .ipinfo import is_private

COMMON_PORTS = {80, 443, 53, 853, 123, 5228, 5229, 5230, 5223, 5222, 993, 995, 465, 587, 143, 110, 4070, 3478,
                3479, 19302, 19305, 19306, 19307, 19308, 19309, 443, 8443, 8080, 1900, 5353, 67, 68, 547, 546}
DOH_HOSTS = {"dns.google", "dns.google.com", "cloudflare-dns.com", "mozilla.cloudflare-dns.com", "one.one.one.one",
             "dns.quad9.net", "dns9.quad9.net", "dns.adguard.com", "dns.adguard-dns.com", "doh.opendns.com",
             "dns.nextdns.io", "doh.cleanbrowsing.org", "dns.alidns.com", "doh.pub", "dns.sb", "doh.dns.sb",
             "dns.mullvad.net", "dns.controld.com", "freedns.controld.com", "security.cloudflare-dns.com",
             "family.cloudflare-dns.com", "dns10.quad9.net", "dns11.quad9.net"}
DOH_IPS = {"8.8.8.8", "8.8.4.4", "1.1.1.1", "1.0.0.1", "9.9.9.9", "149.112.112.112", "94.140.14.14", "94.140.15.15",
           "208.67.222.222", "208.67.220.220", "45.90.28.0", "45.90.30.0", "2001:4860:4860::8888",
           "2001:4860:4860::8844", "2606:4700:4700::1111", "2606:4700:4700::1001", "2620:fe::fe", "2620:fe::9"}
LEVELS = {"new_untrusted": "info", "new_country": "warn", "odd_port": "warn", "reputation": "err", "doh": "warn",
          "anon": "warn", "unsigned": "warn", "badsig": "err", "lolbin": "err", "inbound": "warn", "beacon": "warn"}
# programmi di Windows che gli attaccanti usano per scaricare o eseguire codice ("living off the land")
LOLBINS = {"powershell.exe", "pwsh.exe", "powershell_ise.exe", "cmd.exe", "rundll32.exe", "regsvr32.exe", "mshta.exe",
           "certutil.exe", "bitsadmin.exe", "wscript.exe", "cscript.exe", "msbuild.exe", "installutil.exe",
           "regasm.exe", "regsvcs.exe", "cmstp.exe", "msiexec.exe", "hh.exe", "forfiles.exe", "pcalua.exe",
           "wmic.exe", "curl.exe", "finger.exe", "ftp.exe", "tftp.exe", "expand.exe", "esentutl.exe", "odbcconf.exe",
           "msxsl.exe", "ieexec.exe", "dnscmd.exe", "bash.exe", "wsl.exe", "mavinject.exe", "presentationhost.exe"}
# genitori sospetti per un programma di quella lista: documenti che lanciano comandi
DOC_PARENTS = {"winword.exe", "excel.exe", "powerpnt.exe", "outlook.exe", "msaccess.exe", "mspub.exe", "onenote.exe",
               "acrord32.exe", "acrobat.exe", "foxitpdfreader.exe", "foxitreader.exe", "wordpad.exe", "hwp.exe",
               "explorer.exe_preview"}
SIG_BAD = {"HashMismatch", "NotTrusted", "UnknownError", "Incompatible"}
REP_LABEL = {"malware": "malware", "tracker": "tracker / pubblicità", "tor": "nodo di uscita Tor", "vpn": "VPN (indicativo, da ASN)"}


@dataclass
class Alert:
    ts: float
    kind: str
    level: str          # info | warn | err
    app: str
    dest: str
    ip: str
    port: int
    text: str           # testo già tradotto, pronto da mostrare

    def to_dict(self) -> dict:
        return self.__dict__.copy()


class AlertEngine:
    """Tiene lo stato di cosa è già stato segnalato. Gli alert generati sono in `items` (max 2000)."""

    def __init__(self, trust, geo, reputation, tr, app_info=None, proc_info=None):
        self.trust, self.geo, self.rep, self.tr = trust, geo, reputation, tr
        # schede dei programmi (firma) e dei processi (padre, riga di comando): dal Monitor
        self.app_info = app_info or (lambda app: {})
        self.proc_info = proc_info or (lambda pid: {})
        self.seen_sig: set[str] = set()
        self.seen_lolbin: set[tuple[str, str]] = set()
        self.seen_inbound: set[tuple[str, int]] = set()
        self.seen_beacon: set[tuple[str, str]] = set()
        self.items: list[Alert] = []
        self.seen_dest: set[str] = set()
        self.seen_country: set[str] = set()
        self.seen_port: set[tuple[str, int]] = set()
        self.seen_rep: set[str] = set()
        self.seen_doh: set[tuple[str, str]] = set()
        self.counts = {"info": 0, "warn": 0, "err": 0}
        self.unread = 0
        self.started = time.time()
        self.now = time.time          # orologio: nel replay e' l'istante della sessione

    def reset(self) -> None:
        now = self.now
        self.__init__(self.trust, self.geo, self.rep, self.tr, self.app_info, self.proc_info)
        self.now = now

    def _add(self, kind: str, c, dest: str, text: str) -> Alert:
        a = Alert(self.now(), kind, LEVELS[kind], c.app, dest, c.dst_ip, c.dst_port, text)
        self.items.append(a)
        if len(self.items) > 2000:
            del self.items[:200]
        self.counts[a.level] += 1
        self.unread += 1
        return a

    def check(self, c, dest: str, first_time: bool) -> list[Alert]:
        """Controlla una connessione (nuova, o con il nome scoperto dopo). Ritorna gli alert nuovi."""
        tr, out = self.tr, []
        host = dest[6:] if dest.startswith("[dns] ") else dest
        trusted = self.trust.is_trusted(host, (c.dst_ip,))
        if c.dst_port == 53 or c.host_src == "dns-query":
            return out                                  # le query DNS hanno il loro tab
        if dest not in self.seen_dest:
            self.seen_dest.add(dest)
            if not trusted:
                out.append(self._add("new_untrusted", c, dest, tr("nuova destinazione non fidata")))
        if first_time:
            place = self.geo.lookup(c.dst_ip) if self.geo else None
            if place and place.country and place.country not in self.seen_country:
                first = not self.seen_country
                self.seen_country.add(place.country)
                if not first or len(self.seen_dest) > 1:
                    out.append(self._add("new_country", c, dest, tr("nuovo paese: {c}", c=place.country)
                                         + (f" · {place.city}" if place.city else "")))
            if c.dst_port not in COMMON_PORTS and (dest, c.dst_port) not in self.seen_port:
                self.seen_port.add((dest, c.dst_port))
                out.append(self._add("odd_port", c, dest, tr("porta insolita {p}/{proto}", p=c.dst_port, proto=c.proto)))
        rep = self.rep.lookup(host, (c.dst_ip,), c.org) if self.rep else None
        if rep and dest not in self.seen_rep:
            self.seen_rep.add(dest)
            cat, src = rep
            kind = "anon" if cat in ("tor", "vpn") else "reputation"
            out.append(self._add(kind, c, dest, f"{tr(REP_LABEL[cat])} ({src})"))
        if (host in DOH_HOSTS or c.dst_ip in DOH_IPS) and c.dst_port in (443, 853) and (c.app, host) not in self.seen_doh:
            self.seen_doh.add((c.app, host))
            out.append(self._add("doh", c, dest, tr("DNS cifrato (DoH/DoT): le query di questa app non passano dal DNS di sistema")))
        out += self.check_program(c, dest)
        return out

    def check_program(self, c, dest: str) -> list[Alert]:
        """Regole sul programma (PC): firma, programmi di sistema abusati, connessioni in entrata."""
        tr, out = self.tr, []
        public = not is_private(c.dst_ip)
        if getattr(c, "direction", "out") == "in":
            key = (c.app, c.src_port)
            if key not in self.seen_inbound and public:
                self.seen_inbound.add(key)
                out.append(self._add("inbound", c, dest, tr("connessione in entrata da Internet sulla porta {p}", p=c.src_port)))
            return out
        if not public:
            return out
        sig = (self.app_info(c.app) or {}).get("sig") or {}
        status = sig.get("status")
        if status and status != "Valid" and c.app not in self.seen_sig:
            self.seen_sig.add(c.app)
            if status == "NotSigned":
                out.append(self._add("unsigned", c, dest, tr("programma senza firma digitale che si collega a Internet")))
            else:
                out.append(self._add("badsig", c, dest, tr("firma digitale non valida ({s})", s=status)
                                     + (f" · {sig['signer']}" if sig.get("signer") else "")))
        proc = self.proc_info(c.uid) or {}
        exe = (proc.get("exe") or c.app.split(":", 1)[0]).lower()
        if exe in LOLBINS and (c.app, dest) not in self.seen_lolbin:
            self.seen_lolbin.add((c.app, dest))
            parent = (proc.get("parent") or "").lower()
            text = tr("{exe} si collega a Internet", exe=exe)
            if parent:
                text += " · " + tr("avviato da {p}", p=parent)
            if parent in DOC_PARENTS:
                text += " · " + tr("un documento che lancia comandi è un segnale tipico di attacco")
            cmd = proc.get("cmdline") or ""
            if cmd:
                text += " · " + (cmd if len(cmd) < 140 else cmd[:137] + "…")
            a = self._add("lolbin", c, dest, text)
            if parent not in DOC_PARENTS and exe in ("cmd.exe", "msiexec.exe", "curl.exe", "bash.exe", "wsl.exe"):
                a.level = "warn"                       # comuni anche nell'uso normale: avviso, non allarme
                self.counts["err"] -= 1
                self.counts["warn"] += 1
            out.append(a)
        return out

    def add_beacon(self, b, describe) -> Alert | None:
        """Una connessione periodica trovata da beacon.detect (una volta per programma e destinazione)."""
        key = (b.app, b.dest)
        if key in self.seen_beacon:
            return None
        self.seen_beacon.add(key)
        return self._add("beacon", b.last_conn, b.dest, self.tr("ogni {p} circa ({n} connessioni, regolarità {r}%)",
                                                               p=describe(b.period), n=b.count,
                                                               r=max(0, round(100 * (1 - b.jitter)))))
