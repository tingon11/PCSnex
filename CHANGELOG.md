# Changelog

The most recent section is used by `tools/build_exe.py` as the release notes
(`dist/release-notes-<version>.md`): first a one-line introduction, then the list of changes.

## 1.0.1

First public release of PCSnex: a Windows program that shows, in real time, which servers every program on this PC connects to — which program, which domain, which IP, in which country and with how much traffic. Only connection metadata is read from Windows; traffic content is never captured or decrypted.

### What's included
- **Live Untrusted / Trusted lists** grouped by program, with a 0–5 danger scale, reputation lists, alerts and filters by program and destination.
- **Map, Graph, Timeline, DNS, Alerts and Ports views**; a switch hides local addresses on the graph and the map only.
- **Per-connection traffic, UDP flows and DNS queries of every program** with *Restart as administrator* (Event Tracing for Windows, read-only, no driver installed).
- **Program analysis**: services hosted by each svchost.exe, digital signature of the executable, parent process and command line, beaconing detection, VirusTotal lookup of the file hash.
- **Firewall**: block a program or a destination with reversible Windows Firewall rules named "PCSnex - …", and *Unblock all* to remove them.
- **Per-program traceroute**: results window with progress, hops inserted on the existing lines of the graph, numbered route drawn hop by hop on the map.
- **Home position** from the Windows location service; smooth map panning and zoom.
- **IP detail** (PTR, RDAP/WHOIS, TLS certificate, cloud ranges, optional AbuseIPDB / Shodan / ipinfo / VirusTotal).
- **Recorded sessions** with replay, bookmarks and comparison; **PDF report** saved directly, CSV / JSON / pcapng export.
- **Interface and user manual in 9 languages** (English, Italian, German, French, Spanish, Dutch, Polish, Greek, Albanian), with annotated screenshots, opened with the 📖 Manual button.

