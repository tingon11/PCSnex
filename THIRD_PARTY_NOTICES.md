# Componenti di terze parti

PCSnex è distribuito con licenza **GPL-3.0-or-later** (vedi `LICENSE`).
Questo file elenca ciò che il progetto usa, include o scarica, con la licenza
e l'attribuzione richiesta. Le voci marcate **[incluso]** sono nel repository o
nell'eseguibile distribuito; quelle **[scaricato]** vengono scaricate
dall'utente a runtime da siti terzi e non sono ridistribuite con PCSnex;
quelle **[build]** servono solo per compilare.

Ultima verifica: novembre 2026.

---

## 1. Programma (Python)

| Componente | Uso | Licenza | Note |
|---|---|---|---|
| Python e libreria standard | [requisito], [incluso] nell'eseguibile | PSF License 2.0 | https://docs.python.org/3/license.html |
| Tcl/Tk (tkinter) | GUI, [incluso] nell'eseguibile | licenza BSD-style di Tcl/Tk | https://www.tcl.tk/software/tcltk/license.html |
| [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) | GUI (`requirements.txt`) | MIT, © 2023 Tom Schimansky | |
| ↳ font Roboto inclusi in CustomTkinter | GUI | Apache-2.0, © Google | testo in `LICENSES/Apache-2.0.txt` |
| ↳ [darkdetect](https://github.com/albertosottile/darkdetect) | dipendenza di CustomTkinter | BSD-3-Clause, © 2019 Alberto Sottile | |
| ↳ [packaging](https://github.com/pypa/packaging) | dipendenza di CustomTkinter | Apache-2.0 oppure BSD-2-Clause (a scelta) | |
| [Pillow](https://python-pillow.org) | GUI, mappa vettoriale, logo | MIT-CMU (HPND), © 1997-2011 Secret Labs AB, © 1995-2011 Fredrik Lundh e contributori, © 2010 Jeffrey A. Clark e contributori | |
| [windows-curses](https://github.com/zephyrproject-rtos/windows-curses) | facoltativo, tabella live da riga di comando | BSD-3-Clause (modulo) + PDCurses (pubblico dominio) | |
| [PyInstaller](https://pyinstaller.org) | [build] dell'eseguibile | GPL-2.0-or-later con eccezione per il bootloader | il bootloader incluso nell'exe è coperto dall'eccezione |

Nell'eseguibile (`dist/PCSnex/`) PyInstaller copia questi pacchetti; i loro
testi di licenza sono ai link indicati e nelle cartelle `*.dist-info`.

Il lettore del formato MaxMind DB (`geo.py`) è scritto da zero seguendo la
specifica pubblica (https://maxmind.github.io/MaxMind-DB/, CC BY-SA 3.0 per il
testo della specifica); non usa librerie MaxMind.

Le API di Windows (IP Helper, Toolhelp, ETW, Servizi, ICMP, Firewall tramite
`netsh`, posizione tramite .NET `System.Device`) sono usate con `ctypes` o con
i comandi di sistema: nessun componente Microsoft è incluso.

## 2. Dati geografici e di rete

### DB-IP City Lite / ASN Lite [scaricato] — attribuzione obbligatoria
- Fonte: https://db-ip.com/db/lite.php (file `dbip-city-lite-AAAA-MM.mmdb.gz`,
  facoltativo `dbip-asn-lite.mmdb`).
- Licenza: **Creative Commons Attribution 4.0 International (CC BY 4.0)**,
  https://creativecommons.org/licenses/by/4.0/
- Attribuzione richiesta da DB-IP, da mostrare dove si usano i dati:
  **"IP Geolocation by DB-IP"** con link a https://db-ip.com.
  È mostrata nella finestra *Informazioni e licenze* e in `NOTICE`.
- I database restano in `data/` (esclusa da git) e non sono ridistribuiti.

### MaxMind GeoLite2 (alternativa facoltativa)
PCSnex legge anche `GeoLite2-City.mmdb` / `GeoLite2-ASN.mmdb` se l'utente li
procura da sé. Sono soggetti alla GeoLite2 EULA di MaxMind (account
obbligatorio, attribuzione: *"This product includes GeoLite2 data created by
MaxMind, available from https://www.maxmind.com"*). PCSnex non li scarica
né li ridistribuisce.

### iptoasn.com (alternativa facoltativa)
`ip2asn-*.tsv` da https://iptoasn.com: dati rilasciati con
Public Domain Dedication and License (PDDL). Nessun obbligo di attribuzione.

### Natural Earth — pubblico dominio
- `pcsnex/gui/assets/world.json` (1:110m) e `vector-50m.json.gz` (1:50m)
  [incluso], generati con `tools/make_world.py` e `tools/make_vector.py`.
- 1:10m [scaricato] da `raw.githubusercontent.com/nvkelso/natural-earth-vector`.
- Licenza: pubblico dominio (https://www.naturalearthdata.com/about/terms-of-use/).
  L'attribuzione non è obbligatoria; per cortesia si indica
  "Made with Natural Earth".
- È l'unica mappa del programma: il mondo è disegnato da questi dati
  vettoriali, senza tile da server terzi.

### Liste di reputazione e range cloud [scaricato]
Si scaricano a richiesta dal tab Config in `data/` e non sono mai ridistribuite:
- StevenBlack/hosts: MIT (le liste sorgenti hanno licenze proprie).
- abuse.ch URLhaus (anche tramite il filtro malware-filter): CC0.
- Nodi di uscita Tor (`check.torproject.org`): dati pubblici del Tor Project.
- Range IP pubblicati da Amazon AWS, Google Cloud, Microsoft Azure, Cloudflare
  e Oracle Cloud: file pubblici dei rispettivi fornitori, soggetti ai loro termini.

### Servizi web (facoltativi)
- **ipify** (`api.ipify.org`): solo per conoscere l'IP pubblico del PC.
- **RDAP** (`rdap.org`): titolare di un blocco di indirizzi.
- **VirusTotal**, **AbuseIPDB**, **Shodan**, **ipinfo**: reputazione degli IP e
  delle impronte (hash) dei programmi, con la chiave API inserita dall'utente e
  alle condizioni d'uso di ciascun servizio.
- **Reverse DNS**: usa il resolver di sistema, nessun servizio terzo.

## 3. Grafica

### Logo PCSnex e carattere Panchang
Il logo (`pcsnex/gui/assets/`) è di Andrea Cumini ed è disegnato con il
carattere **Panchang** di Indian Type Foundry, distribuito da Fontshare
(https://www.fontshare.com/fonts/panchang) con la licenza gratuita
ITF/Fontshare: uso personale e commerciale consentito, nessuna attribuzione
obbligatoria, **vietato ridistribuire i file del carattere**.
Il carattere serve solo a `tools/make_logo.py`; nel progetto ci sono solo le
immagini già disegnate e nessun file `.ttf`/`.otf`.

### Caratteri di sistema
La GUI usa i caratteri già presenti in Windows (Segoe UI, Cascadia Mono,
Consolas, Segoe Fluent Icons, ecc.) senza includerli.

---

## Testi di licenza

- `LICENSE` — GNU GPL v3 (PCSnex)
- `LICENSES/Apache-2.0.txt` — Apache License 2.0 (font Roboto di CustomTkinter, packaging)
- Le altre licenze sono brevi e consultabili ai link indicati; i pacchetti
  Python portano il proprio testo di licenza nella cartella `*.dist-info`.
