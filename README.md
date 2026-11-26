# PCSnex

**English** · [Italiano](README.it.md)

> 📖 **User manual** in 9 languages, with annotated screenshots: [MANUAL.md](MANUAL.md) · [English manual](docs/manual/en/MANUAL.md)

Network connection monitor for **this PC** (Windows). It shows in real time **which destinations
(IP, domain, port) every program connects to**, grouped by program, with the same views, filters and
analysis as its twin [DroidSnex](https://github.com/tingon11/DroidSnex) (which does the same for an
Android phone over USB). Only connection metadata is collected: no content is captured or decrypted.

```
 ┌───────────────────────── PC (Windows) ─────────────────────────┐
 │  TCP table (GetExtendedTcpTable) ──┐                            │
 │  ETW Kernel-Network  (admin) ──────┤  LocalCollector            │
 │  ETW DNS-Client      (admin) ──────┼─► same events as the  ──►  GUI / CLI
 │  DNS client cache ─────────────────┤   DroidSnex agent          │  (map, graph, timeline,
 │  process name, version, icon ──────┘   conn/close/bytes/dns/app │   DNS, alerts, sessions…)
 └────────────────────────────────────────────────────────────────┘
```

## What you see

* **Without administrator rights**: every TCP connection with its program (name, version, company, icon,
  path), reverse DNS, organisation (ASN), city, risk level, reputation lists, alerts, sessions and replay.
* **As administrator** (button *Restart as administrator*): also the **traffic of every connection**
  (bytes in/out, live rate on the map and graph), **UDP flows** (QUIC, DNS, VoIP, games…) and the
  **DNS queries of every program** (name → IP, so destinations show their domain name).
  This uses Event Tracing for Windows (providers *Microsoft-Windows-Kernel-Network* and
  *Microsoft-Windows-DNS-Client*), read-only, through `ctypes`: no driver is installed.

The "app" of a connection is the program's executable (`chrome.exe`, `svchost.exe`, …).

## Requirements and start

Python 3.9+ on Windows 10/11.

```
pip install -r requirements.txt
python gui.py                      # graphical interface
python run.py                      # live table in the terminal (add --plain without curses)
python run.py --duration 60        # collect for 60 s, export CSV/JSON/pcapng and exit
```

Demo without touching the network: `python tools/fake_agent.py` and then `python gui.py --demo 127.0.0.1:8899`.

Executable: `python tools/build_exe.py` → `dist/PCSnex/PCSnex.exe` (+ zip).

## Layout

```
gui.py, run.py           entry points (GUI, command line)
pcsnex/
  collector.py           local collector: TCP table, ETW, DNS, processes -> events
  winapi.py              Windows APIs via ctypes (TCP table, processes, version info, icons, DNS cache)
  etw.py                 real-time ETW session (Kernel-Network, DNS-Client)
  model.py               connections and grouping by destination / program
  gui/                   CustomTkinter interface (shared with DroidSnex)
  ...                    geo, ASN, reputation, risk, alerts, sessions, replay, report, export
tools/                   fake_agent.py (demo), build_exe.py, make_logo.py, make_vector.py, make_world.py
data/                    (created by Config) city and ASN databases, map, reputation lists
sessions/, captures/     recorded sessions and exports (personal data: never committed)
```

## License

GNU GPL v3 or later (see `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`).
