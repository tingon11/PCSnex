# PCSnex — User manual

PCSnex shows, in real time, which servers this PC connects to: which program, which domain, which IP, in which country, with how much traffic. Connections are grouped by program (Chrome, Edge, OneDrive, the Windows services…). Only connection metadata is read: the traffic content is never captured or decrypted.

The orange numbers on the pictures match the numbered lists in the text.

## Contents

1. [Before you start](#1-before-you-start)
2. [First start: language and terms of use](#2-first-start-language-and-terms-of-use)
3. [Settings](#3-settings)
4. [The main window](#4-the-main-window)
5. [Starting and stopping the monitor](#5-starting-and-stopping-the-monitor)
6. [Untrusted and Trusted](#6-untrusted-and-trusted)
7. [The danger scale](#7-the-danger-scale)
8. [Details and IP detail](#8-details-and-ip-detail)
9. [Map](#9-map)
10. [Graph](#10-graph)
11. [Timeline](#11-timeline)
12. [DNS](#12-dns)
13. [Alerts](#13-alerts)
14. [Ports](#14-ports)
15. [Program profile](#15-program-profile)
16. [Traceroute](#16-traceroute)
17. [Sessions, replay, bookmarks and reports](#17-sessions-replay-bookmarks-and-reports)
18. [Exporting data and Clear everything](#18-exporting-data-and-clear-everything)
19. [Detached panels](#19-detached-panels)
20. [Info and licenses](#20-info-and-licenses)
21. [Common problems](#21-common-problems)

---

## 1. Before you start

You need a PC with Windows 10 or 11. PCSnex installs nothing in the system and no drivers.

PCSnex works in two ways:

- **without administrator rights** it sees every TCP connection with the program that opened it;
- **as administrator** it also sees the **traffic of each connection** (bytes in and out), the **UDP flows** (QUIC, DNS, VoIP, games…) and the **DNS queries of each program**. For this it uses Event Tracing for Windows, read-only.

The **🛡 Restart as administrator** button in the left column relaunches the program with administrator rights (Windows asks for confirmation). When PCSnex already runs as administrator the button is not shown.

## 2. First start: language and terms of use

On first start a window appears that cannot be closed or moved behind the others.

![Language choice](01-language.png)

1. **Choose the language**: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά or Shqip. It can be changed later in the Settings tab.

![Terms of use](02-terms.png)

1. **Read the terms of use** in the chosen language.
2. **I accept** is enabled only after scrolling the text to the end. **I decline** closes the program.

Acceptance is saved: the window comes back only if the terms change version. The terms can be read again from [Info and licenses](#20-info-and-licenses).

## 3. Settings

The **Settings** tab collects the options and downloads. Each download starts only when you press its button and can be stopped with **Cancel**.

![Settings](18-config.png)

1. **Your position** — the point the lines on the map start from and the country used by the danger scale. The most precise way is **⌖ From Windows (Wi-Fi/GPS)**, which uses the Windows location service (usually within 100 m). On first start PCSnex asks for it by itself. Otherwise: right click on the map › **Set my position here**, the LATITUDE, LONGITUDE and NAME fields with **Save position**, or **Detect from my public IP** (approximate only).
2. **IP city database · DB-IP City Lite** — maps each IP to its city to draw it on the map. **Download / update**, or **Choose .mmdb file…**.
3. **Vector map · city level** — **Download map** installs the detailed map (coasts, rivers, borders, city names); without it you see the bundled basic version. **Dark map** changes the colours.

Further down:

- **IP organisations · DB-IP ASN Lite** — the organisation running each IP (Google, Microsoft, an unknown hoster…). It is the basis of the Graph and of the Org / ASN column.
- **Reputation lists · trackers and malware** — public blocklists of trackers, malware, **Tor** exit nodes and hints about **VPN** providers.
- **IP detail · cloud ranges** and **services with API key** — cloud range lists, permission for active contact (TLS certificate) and optional keys for VirusTotal, AbuseIPDB, Shodan and ipinfo.io. The VirusTotal key is also used for the reputation of programs (see [chapter 15](#15-program-profile)).

![Settings, second part](19-config-2.png)

1. **Windows Firewall · PCSnex rules** — the list of rules created with *Block in firewall*. Their names all start with "PCSnex - " and they block outbound traffic only. Select a rule and press **Unblock selected** to remove it.
2. **Unblock all** removes all the rules created by PCSnex at once.
3. **Lingua · Language** — the interface language.
4. **Check for updates** checks, only when you press it, whether a newer version exists and shows the link. It downloads nothing.

## 4. The main window

![Main window](03-main.png)

1. **▶ Start monitor** starts the monitor; while it runs the same button becomes **■ Stop monitor**. With the monitor stopped, **🗑 Clear everything** appears below.
2. **🔖 Bookmark** (only while the monitor runs) marks a moment of the session with a note (see [chapter 17](#17-sessions-replay-bookmarks-and-reports)).
3. **Data:** **Export CSV · JSON · pcapng**, **HTML report**, **PDF report** and **Open export folder**.
4. **📖 Manual** opens this manual in the interface language. In the manual window the search box (**Ctrl+F**) highlights every match: **Enter** or **F3** goes to the next one, **Shift+Enter** to the previous one, **Esc** clears the search.
5. **Options:** **Hide DNS queries** (removes the rows that are only DNS queries), **Local addresses on graph and map** (shows or hides the home network and the local routers of traceroutes; tables always show everything), **Reverse DNS of IPs** (looks up a name for IPs without one), **Pause view** (freezes the lists so you can read them calmly).
6. **Status:** the PC, ADMIN, DNS, BYTES and STREAM lights tell what the monitor can see: for example *ETW: traffic and UDP* as administrator, *needs administrator* without.
7. **Counters:** Connections, Destinations, Untrusted, Trusted, Traffic per second.
8. **Tabs:** Settings, Untrusted, Trusted, Map, Graph, Timeline, DNS, Alerts, Ports, Sessions. The number next to the name counts the items.
9. **Filter domain, IP or app** (**Ctrl+F**) and the **SORT** menu (last seen, no. of connections, first seen, destination, traffic).
10. **Details** of the selected row, with the **⛔** (block in firewall), **⤳ Trace** (traceroute) and **IP detail** buttons.
11. **Log** with the program messages and the most important alerts.

Top left shows the PC name; the bottom bar shows the status message, the operating system, **F5 refresh status** and the **Info and licenses** link.

## 5. Starting and stopping the monitor

1. Press **▶ Start monitor**. Connections appear in the lists right away, grouped by destination, with the program that opened them.
2. Use the PC as usual: every program that connects to the internet appears with its destinations.
3. Press **■ Stop monitor** to finish. The session is saved in the [Sessions](#17-sessions-replay-bookmarks-and-reports) tab.

The program name is the executable name (chrome.exe, onedrive.exe…). Windows services, which all run inside *svchost.exe*, appear with the real service name: for example *DNS Client* or *Windows Update*.

## 6. Untrusted and Trusted

Each destination (a domain, or an IP when the name is unknown) is in one of two lists: **Untrusted** (every new destination starts here) and **Trusted** (the ones you marked as trusted).

![Untrusted destinations](04-untrusted.png)

1. **✓ TRUST** in the first column moves the destination to the trusted ones.
2. The **colour** of the row is the danger level (see [chapter 7](#7-the-danger-scale)); the ● dot means there are connections still open.
3. **Org / ASN** — the organisation running the IP.
4. **Rep.** — the reputation-list badge: *tracker*, *malware*, *tor* or *vpn*.

The other columns: Resolved IPs, Ports, App, Conn (number of connections), Traffic, First and Last (times). Click a column title to sort A-Z, click again for Z-A.

![Trusted destinations](05-trusted.png)

1. **✕ UNTRUST** moves the destination back to the untrusted ones.
2. **✕ Untrust all** moves them all back, after a confirmation. It cannot be undone.

The trusted list is saved and also applies to later sessions.

## 7. The danger scale

In the Untrusted list every row has a colour showing how suspicious the destination is. PCSnex adds points for each signal:

| Signal | Points |
|---|---|
| IP only, no name | +1 |
| unknown organisation (IP not in the ASN database) | +1 |
| country different from yours | +1 |
| encrypted DNS (DoH/DoT) | +1 |
| unusual port (not 80, 443, 53…) | +2 |
| VPN provider (indicative) | +3 |
| listed tracker / advertising | +4 |
| Tor exit node | +4 |
| listed malware | +5 |

The colour is the total, up to 5: **0 white · 1 yellow · 2 orange · 3 red · 4 fuchsia · 5 violet**. In the Details panel the *danger* line explains which signals contributed.

## 8. Details and IP detail

Select a row: the **Details** panel shows whether the destination is trusted, its connections (and how many are still open), protocols, ports, the IPs with the source of the name, the danger level and the latest connections with their program.

The **IP detail** button opens a window with everything that can be known about the IP:

![IP detail](06-ip-detail.png)

1. The results, section by section: domains seen on this IP, PTR (reverse DNS), cloud ranges, RDAP / WHOIS (block, country, holder, abuse), TLS certificate (only with **active contact** allowed) and the services with an API key configured in Settings.
2. **Save detail** saves the result to a JSON file and a text file.

PTR, domains, cloud ranges and RDAP are passive: no contact with the IP. The TLS certificate is an active contact instead: the PC connects to the IP.

## 9. Map

![Map](07-map.png)

The PC is drawn at your position; from there a line goes to the city of each destination: **green** if trusted, coloured by danger level if untrusted. The thickness grows with the bytes per second; the coloured dots moving towards the destination are outbound traffic, the white ones inbound traffic.

1. **Legend:** how many trusted and untrusted lines, the danger scale and the total traffic.
2. **+ / −** zoom (also with the **mouse wheel**). **Drag** to move the map, **double click** to zoom in.
3. **⌖** asks Windows for the current position and moves the map there. **⌂** goes back to the PC, **◯** shows the whole world.
4. **◐** colours the countries by exchanged traffic (lighter = more bytes).
5. **All / Trusted / Untrusted** — which lines to show.
6. **✦ New connections only** — from that moment shows only the connections born afterwards; press again to go back to all.
7. **Apps on the map** — tick the programs to show, with **Show all** and **Hide all**. Double click a program to open its [profile](#15-program-profile).

Click a line or a point: the destination details. From far away nearby destinations are grouped in a ball with the number of IPs: click to zoom in there. **Right click** › **Set my position here**. **⧉** detaches the map into a separate window.

## 10. Graph

![Graph](08-graph.png)

The graph shows who talks to whom: **PC → program → organisation (ASN) → destination**.

1. Top left: how many programs, organisations and destinations, and how to use the graph.
2. **Layout:** **Hierarchical** (default, top to bottom), **Organic**, **Circular**, **Grid**; **Reduce crossings** looks for the arrangement with the fewest crossing lines.
3. **⧉** detaches the graph into a separate window; below are **+ / −**, **⌂** (fit to window) and **⟳** (re-arrange).

**Click** a node to highlight it with its neighbours. **Double click** a program or an organisation to collapse or expand the branch; double click a program to open its profile. **Drag** nodes to arrange them. Traffic pulses flow along the links as on the map. When you run a [traceroute](#16-traceroute), the routers appear as orange nodes on the line of the destination.

## 11. Timeline

![Timeline](09-timeline.png)

The timeline shows the bytes per second of each program over time: above the axis inbound traffic (↓), below it outbound (↑). You see at once which program talks in the background and which one downloads. Choose the time window (**2, 5, 15 or 30 min**); click a legend entry to hide or show it; move the mouse over the chart to read the values. It needs per-connection traffic, i.e. PCSnex as administrator.

## 12. DNS

![DNS queries](10-dns.png)

The **DNS** tab lists the DNS queries with the program that made them (as administrator).

1. **App** — the program that asked for the name.
2. **Domain**, type (A, AAAA, HTTPS…) and **Answers** (the IPs).
3. **Result** — OK, or *NXDOMAIN* when the name does not exist.

Some programs use **encrypted DNS** (DoH/DoT): their queries do not go through the Windows DNS and do not appear here. When PCSnex notices it, it raises an alert.

## 13. Alerts

![Alerts](11-alerts.png)

The **Alerts** tab collects the events worth a look.

1. **Type** of the alert:
   - untrusted *new destination*, *new country*, *unusual port*;
   - *reputation* (tracker or malware), *Tor / VPN*, *encrypted DNS*;
   - *unsigned* — a program without a digital signature connects to the Internet;
   - *invalid signature* — the file was modified or the certificate is not trusted;
   - *system program* — PowerShell, rundll32, mshta, certutil and similar go online; more serious if a document started them (Word, Excel, a PDF reader);
   - *inbound* — someone on the Internet connects to a program listening on the PC;
   - *periodic connection* — a program contacts the same destination at regular intervals, as malware "phoning home" does (but also telemetry and updates).
2. **Detail** — the explanation: for example who started the program, its command line, how often the connection repeats.
3. **Clear** empties the list.

## 14. Ports

![Ports](12-ports.png)

The **Ports** tab lists the programs **listening** on the PC, i.e. accepting connections from outside, and the inbound connections.

1. **Exposure:** *all interfaces* (yellow: reachable from the network), *this PC only* (127.0.0.1) or a single address.
2. **Inbound** — how many connections arrived on that port. Ports with connections from the Internet are red.
3. **From** — the addresses that connected.

Click a row for the details (who started the program, the command line, the addresses); double click for the program profile.

## 15. Program profile

Double click a program (in the map list, in the graph or in the ports table) to open its profile: icon, name, version, company, destinations with their traffic.

![Program profile](13-profile.png)

1. **Program:** description, product, company, version, PID, file path (yellow if outside Windows), **digital signature** (who signed it, or *none* or *invalid*), the **service** for svchost and, for each process, **who started it** and the **command line**.
2. **VirusTotal** computes the SHA-256 fingerprint of the file and looks it up on VirusTotal (only the fingerprint is sent, never the file): how many engines flag it as malicious. It needs the key in Settings; without it the VirusTotal page opens in the browser.
3. **⤳ Traceroute** traces the path to the program's destinations (see [chapter 16](#16-traceroute)).
4. **⛔ Block in firewall** creates a Windows rule that blocks all outbound traffic of the program (for svchost only that service). After a confirmation; the button becomes **✓ Unblock**. The rule is called "PCSnex - …" and can also be removed from Settings.

**Open folder** opens the file's folder. A destination can be blocked too: select it and press **⛔** in the Details panel (its IPs are blocked for all programs). Without administrator rights Windows asks for confirmation for every firewall change.

## 16. Traceroute

Traceroute shows the chain of routers between the PC and the destination. Select a program (graph node, profile) or a destination and press **⤳ Trace**: PCSnex traces up to 12 destinations of the program, about 2 seconds each, without administrator rights.

![Traceroute window](14-trace-window.png)

1. **Progress:** how many destinations are completed and which are running.
2. **Table** for each destination: hop, IP, ms, provider (ASN), place and name. **\*** = the router does not respond (common); the destination reached is green.
3. **Remove from map and graph** deletes all the chains. **Close** closes the window.

Traces add up: a new one adds its destinations without removing the previous ones.

![Traceroute on the graph](15-trace-graph.png)

1. **⤳ Trace** in the Details panel. On the graph the routers appear as orange nodes on the organisation → destination line; those shared by several destinations are a single node, so you see where the paths split. Routers that do not respond are not drawn; local ones only with the *Local addresses on graph and map* option.

![Traceroute on the map](16-trace-map.png)

1. When the trace is finished, with the window open, only the paths stay on the map, in **cyan**: they are drawn one hop at a time with their numbers, one destination after the other. On arrival *destination reached* (or *the destination does not respond*) appears; after 3 seconds the path starts again. Closing the window brings the map back as it was.

Router positions come from the city database and are often inaccurate for big carriers' routers: the chain may zig-zag. CDNs often make the path end close to you.

## 17. Sessions, replay, bookmarks and reports

Every monitoring, from Start to Stop, is saved as a **session** with all its events.

![Sessions](17-sessions.png)

1. **PCs and sessions** — the saved sessions with start, duration, connections, untrusted and the **Replay** column. Select one for the summary on the right.
2. **Compare** — select two sessions with **Ctrl+click**: common, new and vanished destinations, new programs, new organisations and new countries.
3. **▶ Replay** — with the monitor stopped, all views replay the session as if live. The bar at the bottom has play and pause, the **1x, 10x, 60x** speeds, the time slider with the bookmarks and **■ Exit replay**.
4. **Report** — the HTML report of the session, opened in the browser.
5. **PDF** — the same report saved directly as PDF and opened.

**Open** loads a session from file, **Delete** removes the selected ones (cannot be undone), **Open folder** opens the sessions folder.

**Bookmarks:** while the monitor runs press **🔖 Bookmark**, write a note (for example "I opened program X") and press **Save bookmark**. The bookmark is saved with the time and a screenshot of the PC screen.

## 18. Exporting data and Clear everything

- **Export CSV · JSON · pcapng** saves the connections in three formats: CSV (spreadsheets), JSON and pcapng (opens in Wireshark, metadata only). **Open export folder** opens the folder.
- **HTML report** creates an HTML file of the session (the running one, the one in replay or the one chosen in Sessions) and opens it in the browser: summary, PC, map, untrusted destinations by danger with the reasons, trusted ones, traffic per program and per country, alerts and bookmarks with screenshots.
- **⎙ PDF report** creates the same report directly as PDF, in the light print colours, and opens it. Edge or Chrome must be installed (Windows has Edge).
- **🗑 Clear everything** (monitor stopped) deletes connections, DNS queries, alerts, map, graph and timeline of the current session, after a confirmation. Saved sessions and the trusted list stay.

## 19. Detached panels

Map, Graph, Details and Apps on the map have the **⧉** button at the top right: the panel detaches into its own window, which you can move and resize, for example on a second monitor, and it keeps updating. To put it back press **⇲ Dock again**, close the window, or press **Dock again** in the empty tab.

## 20. Info and licenses

Click **Info and licenses** in the bottom bar: version, author, licence, third-party data and components with their licences and, with **Terms of use**, the terms to read again. PCSnex is free software, without any warranty.

![Info and licenses](20-about.png)

## 21. Common problems

| Message | What to do |
|---|---|
| Without administrator rights… | Press **🛡 Restart as administrator** for per-connection traffic, UDP and the DNS queries of each program. |
| Traffic stays at 0 B | PCSnex must run as administrator. |
| City database missing | Settings › IP city database › Download / update. |
| Set your position | Press **⌖** on the map or Settings › **From Windows (Wi-Fi/GPS)**. If Windows denies the position: Settings › Privacy & security › Location, turn on location services and access for desktop apps. |
| In the traceroute almost every hop is "*" | Many routers do not respond or limit their replies: it depends on the network, not on the program. Try again later. |
| Blocking in the firewall does not start | Confirm the Windows request (UAC); as administrator it is not asked. |
| PDF not created | Edge or Chrome is needed; otherwise open the HTML report and use *Print › Save as PDF*. |
