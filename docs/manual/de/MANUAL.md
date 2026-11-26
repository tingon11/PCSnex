# PCSnex — Benutzerhandbuch

PCSnex zeigt in Echtzeit, mit welchen Servern sich dieser PC verbindet: welches Programm, welche Domain, welche IP, in welchem Land, mit wie viel Datenverkehr. Die Verbindungen sind nach Programm gruppiert (Chrome, Edge, OneDrive, die Windows-Dienste…). Gelesen werden nur die Metadaten der Verbindungen: der Inhalt des Datenverkehrs wird weder aufgezeichnet noch entschlüsselt.

Die orangefarbenen Nummern auf den Bildern entsprechen den nummerierten Listen im Text.

## Inhalt

1. [Bevor Sie beginnen](#1-bevor-sie-beginnen)
2. [Erster Start: Sprache und Nutzungsbedingungen](#2-erster-start-sprache-und-nutzungsbedingungen)
3. [Einstellungen](#3-einstellungen)
4. [Das Hauptfenster](#4-das-hauptfenster)
5. [Monitor starten und stoppen](#5-monitor-starten-und-stoppen)
6. [Nicht vertraut und Vertraut](#6-nicht-vertraut-und-vertraut)
7. [Die Gefahrenskala](#7-die-gefahrenskala)
8. [Details und IP-Details](#8-details-und-ip-details)
9. [Karte](#9-karte)
10. [Graph](#10-graph)
11. [Zeitachse](#11-zeitachse)
12. [DNS](#12-dns)
13. [Alarme](#13-alarme)
14. [Ports](#14-ports)
15. [Programmprofil](#15-programmprofil)
16. [Traceroute](#16-traceroute)
17. [Sitzungen, Wiedergabe, Lesezeichen und Berichte](#17-sitzungen-wiedergabe-lesezeichen-und-berichte)
18. [Daten exportieren und Alles leeren](#18-daten-exportieren-und-alles-leeren)
19. [Abgedockte Bereiche](#19-abgedockte-bereiche)
20. [Info und Lizenzen](#20-info-und-lizenzen)
21. [Häufige Probleme](#21-häufige-probleme)

---

## 1. Bevor Sie beginnen

Sie brauchen einen PC mit Windows 10 oder 11. PCSnex installiert nichts im System und keine Treiber.

PCSnex arbeitet auf zwei Arten:

- **ohne Administratorrechte** sieht es jede TCP-Verbindung mit dem Programm, das sie geöffnet hat;
- **als Administrator** sieht es außerdem den **Datenverkehr jeder Verbindung** (Bytes ein und aus), die **UDP-Flüsse** (QUIC, DNS, VoIP, Spiele…) und die **DNS-Anfragen jedes Programms**. Dafür nutzt es Event Tracing for Windows, nur lesend.

Die Schaltfläche **🛡 Als Administrator neu starten** in der linken Spalte startet das Programm mit Administratorrechten neu (Windows fragt nach einer Bestätigung). Läuft PCSnex bereits als Administrator, wird sie nicht angezeigt.

## 2. Erster Start: Sprache und Nutzungsbedingungen

Beim ersten Start erscheint ein Fenster, das sich weder schließen noch hinter andere schieben lässt.

![Sprachauswahl](01-language.png)

1. **Sprache wählen**: Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά oder Shqip. Sie lässt sich später im Tab Einstellungen ändern.

![Nutzungsbedingungen](02-terms.png)

1. **Nutzungsbedingungen lesen** in der gewählten Sprache.
2. **Ich akzeptiere** wird erst aktiv, wenn Sie den Text bis zum Ende gescrollt haben. **Ich lehne ab** beendet das Programm.

Die Zustimmung wird gespeichert: das Fenster erscheint erst wieder, wenn sich die Version der Bedingungen ändert. Die Bedingungen lassen sich unter [Info und Lizenzen](#20-info-und-lizenzen) erneut lesen.

## 3. Einstellungen

Der Tab **Einstellungen** sammelt Optionen und Downloads. Jeder Download startet erst, wenn Sie die Schaltfläche drücken, und lässt sich mit **Abbrechen** stoppen.

![Einstellungen](18-config.png)

1. **Dein Standort** — der Punkt, von dem die Linien auf der Karte ausgehen, und das Land für die Gefahrenskala. Am genauesten ist **⌖ Von Windows (WLAN/GPS)**, das den Ortungsdienst von Windows nutzt (meist auf 100 m genau). Beim ersten Start fragt PCSnex ihn selbst ab. Alternativ: Rechtsklick auf die Karte › **Meine Position hier setzen**, die Felder BREITENGRAD, LÄNGENGRAD und NAME mit **Standort speichern**, oder **Aus meiner öffentlichen IP ermitteln** (nur ungefähr).
2. **IP-Städte-Datenbank · DB-IP City Lite** — ordnet jede IP ihrer Stadt zu, um sie auf der Karte zu zeichnen. **Herunterladen / aktualisieren** oder **.mmdb-Datei wählen…**.
3. **Vektorkarte · Stadtebene** — **Karte herunterladen** installiert die detaillierte Karte (Küsten, Flüsse, Grenzen, Städtenamen); ohne sie sehen Sie die mitgelieferte Grundversion. **Dunkle Karte** ändert die Farben.

Weiter unten:

- **Organisationen der IPs · DB-IP ASN Lite** — die Organisation, die jede IP betreibt (Google, Microsoft, ein unbekannter Hoster…). Grundlage des Graphen und der Spalte Org / ASN.
- **Reputationslisten** — öffentliche Sperrlisten von Trackern, Malware, **Tor**-Ausgangsknoten und Hinweise auf **VPN**-Anbieter.
- **IP-Details · Cloud-Bereiche** und **Dienste mit API-Schlüssel** — Listen der Cloud-Bereiche, Erlaubnis für den aktiven Kontakt (TLS-Zertifikat) und optionale Schlüssel für VirusTotal, AbuseIPDB, Shodan und ipinfo.io. Der VirusTotal-Schlüssel dient auch der Reputation der Programme (siehe [Kapitel 15](#15-programmprofil)).

![Einstellungen, zweiter Teil](19-config-2.png)

1. **Windows-Firewall · PCSnex-Regeln** — die Liste der Regeln, die mit *In der Firewall sperren* erstellt wurden. Ihre Namen beginnen alle mit "PCSnex - " und sie sperren nur ausgehenden Verkehr. Regel auswählen und **Auswahl entsperren** drücken, um sie zu entfernen.
2. **Alle entsperren** entfernt alle von PCSnex erstellten Regeln auf einmal.
3. **Sprache · Language** — die Sprache der Oberfläche.
4. **Nach Updates suchen** prüft, nur wenn Sie es drücken, ob es eine neuere Version gibt, und zeigt den Link. Es wird nichts heruntergeladen.

## 4. Das Hauptfenster

![Hauptfenster](03-main.png)

1. **▶ Start monitor** startet den Monitor; während er läuft, wird dieselbe Schaltfläche zu **■ Stop monitor**. Bei gestopptem Monitor erscheint darunter **🗑 Alles leeren**.
2. **🔖 Lesezeichen** (nur bei laufendem Monitor) markiert einen Moment der Sitzung mit einer Notiz (siehe [Kapitel 17](#17-sitzungen-wiedergabe-lesezeichen-und-berichte)).
3. **Daten:** **Export CSV · JSON · pcapng**, **HTML-Bericht**, **PDF-Bericht** und **Exportordner öffnen**.
4. **📖 Handbuch** öffnet dieses Handbuch in der Sprache der Oberfläche. Im Handbuchfenster markiert das Suchfeld (**Strg+F**) alle Treffer: **Enter** oder **F3** springt zum nächsten, **Umschalt+Enter** zum vorherigen, **Esc** leert die Suche.
5. **Optionen:** **DNS-Anfragen ausblenden** (entfernt die Zeilen, die nur DNS-Anfragen sind), **Lokale Adressen in Graph und Karte** (zeigt oder verbirgt das Heimnetz und die lokalen Router der Traceroutes; Tabellen zeigen immer alles), **Reverse-DNS der IPs** (sucht einen Namen für IPs ohne Namen), **Ansicht anhalten** (friert die Listen ein, damit Sie sie in Ruhe lesen können).
6. **Status:** die Lampen PC, ADMIN, DNS, BYTES und STREAM zeigen, was der Monitor sehen kann: zum Beispiel *ETW: Verkehr und UDP* als Administrator, *Administrator nötig* ohne.
7. **Zähler:** Verbindungen, Ziele, Nicht vertraut, Vertraut, Datenverkehr pro Sekunde.
8. **Tabs:** Einstellungen, Nicht vertraut, Vertraut, Karte, Graph, Zeitachse, DNS, Alarme, Ports, Sitzungen. Die Zahl neben dem Namen zählt die Einträge.
9. **Domain, IP oder App filtern** (**Strg+F**) und das Menü **SORTIEREN**.
10. **Details** der ausgewählten Zeile, mit den Schaltflächen **⛔** (in der Firewall sperren), **⤳ Trace** (Traceroute) und **IP-Details**.
11. **Log** mit den Meldungen des Programms und den wichtigsten Alarmen.

Oben links steht der Name des PCs; die untere Leiste zeigt die Statusmeldung, das Betriebssystem, **F5 Status aktualisieren** und den Link **Info und Lizenzen**.

## 5. Monitor starten und stoppen

1. Drücken Sie **▶ Start monitor**. Die Verbindungen erscheinen sofort in den Listen, nach Ziel gruppiert, mit dem Programm, das sie geöffnet hat.
2. Benutzen Sie den PC wie gewohnt: jedes Programm, das sich mit dem Internet verbindet, erscheint mit seinen Zielen.
3. Drücken Sie **■ Stop monitor**, um zu beenden. Die Sitzung wird im Tab [Sitzungen](#17-sitzungen-wiedergabe-lesezeichen-und-berichte) gespeichert.

Der Programmname ist der Name der ausführbaren Datei (chrome.exe, onedrive.exe…). Windows-Dienste, die alle in *svchost.exe* laufen, erscheinen mit dem echten Dienstnamen: zum Beispiel *DNS-Client* oder *Windows Update*.

## 6. Nicht vertraut und Vertraut

Jedes Ziel (eine Domain, oder eine IP, wenn der Name unbekannt ist) steht in einer von zwei Listen: **Nicht vertraut** (jedes neue Ziel beginnt hier) und **Vertraut** (die Sie als vertrauenswürdig markiert haben).

![Nicht vertraute Ziele](04-untrusted.png)

1. **✓ TRUST** in der ersten Spalte verschiebt das Ziel zu den vertrauten.
2. Die **Farbe** der Zeile ist die Gefahrenstufe (siehe [Kapitel 7](#7-die-gefahrenskala)); der Punkt ● bedeutet, dass noch Verbindungen offen sind.
3. **Org / ASN** — die Organisation, die die IP betreibt.
4. **Rep.** — das Abzeichen der Reputationslisten: *tracker*, *malware*, *tor* oder *vpn*.

Die übrigen Spalten: aufgelöste IPs, Ports, App, Conn (Anzahl der Verbindungen), Datenverkehr, Erste und Letzte (Uhrzeiten). Klick auf einen Spaltentitel sortiert A-Z, ein weiterer Klick Z-A.

![Vertraute Ziele](05-trusted.png)

1. **✕ UNTRUST** verschiebt das Ziel zurück zu den nicht vertrauten.
2. **✕ Allen misstrauen** verschiebt alle zurück, nach einer Bestätigung. Das lässt sich nicht rückgängig machen.

Die Liste der vertrauten Ziele wird gespeichert und gilt auch für spätere Sitzungen.

## 7. Die Gefahrenskala

In der Liste Nicht vertraut hat jede Zeile eine Farbe, die zeigt, wie verdächtig das Ziel ist. PCSnex addiert Punkte für jedes Signal:

| Signal | Punkte |
|---|---|
| nur IP, kein Name | +1 |
| unbekannte Organisation (IP nicht in der ASN-Datenbank) | +1 |
| anderes Land als Ihres | +1 |
| verschlüsseltes DNS (DoH/DoT) | +1 |
| ungewöhnlicher Port (nicht 80, 443, 53…) | +2 |
| VPN-Anbieter (Hinweis) | +3 |
| gelisteter Tracker / Werbung | +4 |
| Tor-Ausgangsknoten | +4 |
| gelistete Malware | +5 |

Die Farbe ist die Summe, bis 5: **0 weiß · 1 gelb · 2 orange · 3 rot · 4 fuchsia · 5 violett**. Im Bereich Details erklärt die Zeile *Gefahr*, welche Signale beigetragen haben.

## 8. Details und IP-Details

Wählen Sie eine Zeile: der Bereich **Details** zeigt, ob das Ziel vertraut ist, die Verbindungen (und wie viele noch offen sind), Protokolle, Ports, die IPs mit der Quelle des Namens, die Gefahrenstufe und die letzten Verbindungen mit ihrem Programm.

Die Schaltfläche **IP-Details** öffnet ein Fenster mit allem, was sich über die IP herausfinden lässt:

![IP-Details](06-ip-detail.png)

1. Die Ergebnisse, Abschnitt für Abschnitt: auf dieser IP gesehene Domains, PTR (Reverse-DNS), Cloud-Bereiche, RDAP / WHOIS (Block, Land, Inhaber, Abuse), TLS-Zertifikat (nur mit erlaubtem **aktivem Kontakt**) und die in den Einstellungen konfigurierten Dienste mit API-Schlüssel.
2. **Details speichern** speichert das Ergebnis in eine JSON- und eine Textdatei.

PTR, Domains, Cloud-Bereiche und RDAP sind passiv: kein Kontakt mit der IP. Das TLS-Zertifikat ist dagegen ein aktiver Kontakt: der PC verbindet sich mit der IP.

## 9. Karte

![Karte](07-map.png)

Der PC wird an Ihrem Standort gezeichnet; von dort führt eine Linie zur Stadt jedes Ziels: **grün**, wenn vertraut, nach Gefahrenstufe gefärbt, wenn nicht vertraut. Die Dicke wächst mit den Bytes pro Sekunde; die farbigen Punkte zum Ziel sind ausgehender Verkehr, die weißen eingehender.

1. **Legende:** wie viele vertraute und nicht vertraute Linien, die Gefahrenskala und der gesamte Datenverkehr.
2. **+ / −** Zoom (auch mit dem **Mausrad**). **Ziehen** verschiebt die Karte, **Doppelklick** zoomt hinein.
3. **⌖** fragt Windows nach der aktuellen Position und bewegt die Karte dorthin. **⌂** kehrt zum PC zurück, **◯** zeigt die ganze Welt.
4. **◐** färbt die Länder nach ausgetauschtem Verkehr (heller = mehr Bytes).
5. **Alle / Vertraut / Nicht vertraut** — welche Linien angezeigt werden.
6. **✦ Nur neue Verbindungen** — zeigt ab diesem Moment nur die danach entstehenden Verbindungen; erneut drücken, um wieder alle zu sehen.
7. **Apps auf der Karte** — Programme zum Anzeigen ankreuzen, mit **Alle zeigen** und **Alle ausblenden**. Doppelklick auf ein Programm öffnet sein [Profil](#15-programmprofil).

Klick auf eine Linie oder einen Punkt: die Details des Ziels. Aus der Ferne werden nahe Ziele in einer Kugel mit der Anzahl der IPs zusammengefasst: Klick zoomt dorthin. **Rechtsklick** › **Meine Position hier setzen**. **⧉** dockt die Karte in ein eigenes Fenster ab.

## 10. Graph

![Graph](08-graph.png)

Der Graph zeigt, wer mit wem spricht: **PC → Programm → Organisation (ASN) → Ziel**.

1. Oben links: wie viele Programme, Organisationen und Ziele, und wie man den Graphen bedient.
2. **Layout:** **Hierarchisch** (Standard, von oben nach unten), **Organisch**, **Kreisförmig**, **Raster**; **Kreuzungen reduzieren** sucht die Anordnung mit den wenigsten sich kreuzenden Linien.
3. **⧉** dockt den Graphen in ein eigenes Fenster ab; darunter **+ / −**, **⌂** (an das Fenster anpassen) und **⟳** (neu anordnen).

**Klick** auf einen Knoten hebt ihn mit seinen Nachbarn hervor. **Doppelklick** auf ein Programm oder eine Organisation klappt den Ast zu oder auf; Doppelklick auf ein Programm öffnet sein Profil. **Ziehen** Sie Knoten, um sie anzuordnen. Auf den Verbindungen laufen Verkehrsimpulse wie auf der Karte. Bei einem [Traceroute](#16-traceroute) erscheinen die Router als orange Knoten auf der Linie des Ziels.

## 11. Zeitachse

![Zeitachse](09-timeline.png)

Die Zeitachse zeigt die Bytes pro Sekunde jedes Programms über die Zeit: über der Achse eingehender Verkehr (↓), darunter ausgehender (↑). So sieht man sofort, welches Programm im Hintergrund spricht und welches herunterlädt. Wählen Sie das Zeitfenster (**2, 5, 15 oder 30 min**); Klick auf einen Legendeneintrag blendet ihn aus oder ein; mit der Maus über dem Diagramm lesen Sie die Werte. Dafür ist der Verkehr pro Verbindung nötig, also PCSnex als Administrator.

## 12. DNS

![DNS-Anfragen](10-dns.png)

Der Tab **DNS** listet die DNS-Anfragen mit dem Programm, das sie gestellt hat (als Administrator).

1. **App** — das Programm, das den Namen angefragt hat.
2. **Domain**, Typ (A, AAAA, HTTPS…) und **Antworten** (die IPs).
3. **Ergebnis** — OK, oder *NXDOMAIN*, wenn der Name nicht existiert.

Manche Programme nutzen **verschlüsseltes DNS** (DoH/DoT): ihre Anfragen laufen nicht über das DNS von Windows und erscheinen hier nicht. Bemerkt PCSnex das, löst es einen Alarm aus.

## 13. Alarme

![Alarme](11-alerts.png)

Der Tab **Alarme** sammelt die Ereignisse, die einen Blick wert sind.

1. **Typ** des Alarms:
   - neues nicht vertrautes *Ziel*, *neues Land*, *ungewöhnlicher Port*;
   - *Reputation* (Tracker oder Malware), *Tor / VPN*, *verschlüsseltes DNS*;
   - *unsigniert* — ein Programm ohne digitale Signatur verbindet sich mit dem Internet;
   - *ungültige Signatur* — die Datei wurde verändert oder das Zertifikat ist nicht vertrauenswürdig;
   - *Systemprogramm* — PowerShell, rundll32, mshta, certutil und ähnliche gehen ins Netz; ernster, wenn ein Dokument sie gestartet hat (Word, Excel, ein PDF-Reader);
   - *eingehend* — jemand aus dem Internet verbindet sich mit einem lauschenden Programm auf dem PC;
   - *periodische Verbindung* — ein Programm kontaktiert dasselbe Ziel in regelmäßigen Abständen, wie Malware, die "nach Hause telefoniert" (aber auch Telemetrie und Updates).
2. **Detail** — die Erklärung: zum Beispiel, wer das Programm gestartet hat, seine Befehlszeile, wie oft sich die Verbindung wiederholt.
3. **Leeren** löscht die Liste.

## 14. Ports

![Ports](12-ports.png)

Der Tab **Ports** listet die Programme, die auf dem PC **lauschen**, also Verbindungen von außen annehmen, und die eingehenden Verbindungen.

1. **Erreichbarkeit:** *alle Schnittstellen* (gelb: aus dem Netz erreichbar), *nur dieser PC* (127.0.0.1) oder eine einzelne Adresse.
2. **Eingehend** — wie viele Verbindungen an diesem Port angekommen sind. Ports mit Verbindungen aus dem Internet sind rot.
3. **Von** — die Adressen, die sich verbunden haben.

Klick auf eine Zeile für die Details (wer das Programm gestartet hat, die Befehlszeile, die Adressen); Doppelklick für das Programmprofil.

## 15. Programmprofil

Doppelklick auf ein Programm (in der Liste der Karte, im Graphen oder in der Port-Tabelle) öffnet sein Profil: Symbol, Name, Version, Firma, Ziele mit ihrem Verkehr.

![Programmprofil](13-profile.png)

1. **Programm:** Beschreibung, Produkt, Firma, Version, PID, Dateipfad (gelb, wenn außerhalb von Windows), **digitale Signatur** (wer signiert hat, oder *keine* oder *ungültig*), der **Dienst** bei svchost und für jeden Prozess, **wer ihn gestartet hat** und die **Befehlszeile**.
2. **VirusTotal** berechnet den SHA-256-Fingerabdruck der Datei und sucht ihn auf VirusTotal (gesendet wird nur der Fingerabdruck, nie die Datei): wie viele Engines sie als bösartig melden. Dafür ist der Schlüssel in den Einstellungen nötig; ohne ihn öffnet sich die VirusTotal-Seite im Browser.
3. **⤳ Traceroute** verfolgt den Weg zu den Zielen des Programms (siehe [Kapitel 16](#16-traceroute)).
4. **⛔ In der Firewall sperren** erstellt eine Windows-Regel, die den gesamten ausgehenden Verkehr des Programms sperrt (bei svchost nur diesen Dienst). Nach einer Bestätigung; die Schaltfläche wird zu **✓ Entsperren**. Die Regel heißt "PCSnex - …" und lässt sich auch in den Einstellungen entfernen.

**Ordner öffnen** öffnet den Ordner der Datei. Auch ein Ziel lässt sich sperren: auswählen und **⛔** im Bereich Details drücken (seine IPs werden für alle Programme gesperrt). Ohne Administratorrechte fragt Windows bei jeder Änderung der Firewall nach einer Bestätigung.

## 16. Traceroute

Traceroute zeigt die Kette der Router zwischen dem PC und dem Ziel. Wählen Sie ein Programm (Knoten im Graphen, Profil) oder ein Ziel und drücken Sie **⤳ Trace**: PCSnex verfolgt bis zu 12 Ziele des Programms, je etwa 2 Sekunden, ohne Administratorrechte.

![Traceroute-Fenster](14-trace-window.png)

1. **Fortschritt:** wie viele Ziele fertig sind und welche gerade laufen.
2. **Tabelle** für jedes Ziel: Hop, IP, ms, Anbieter (ASN), Ort und Name. **\*** = der Router antwortet nicht (häufig); das erreichte Ziel ist grün.
3. **Von Karte und Graph entfernen** löscht alle Ketten. **Schließen** schließt das Fenster.

Traces summieren sich: ein neuer fügt seine Ziele hinzu, ohne die vorherigen zu entfernen.

![Traceroute im Graphen](15-trace-graph.png)

1. **⤳ Trace** im Bereich Details. Im Graphen erscheinen die Router als orange Knoten auf der Linie Organisation → Ziel; Router, die mehrere Ziele gemeinsam haben, sind ein einziger Knoten, so sieht man, wo sich die Wege trennen. Router, die nicht antworten, werden nicht gezeichnet; lokale nur mit der Option *Lokale Adressen in Graph und Karte*.

![Traceroute auf der Karte](16-trace-map.png)

1. Ist der Trace fertig und das Fenster offen, bleiben auf der Karte nur die Wege, in **Cyan**: sie werden Hop für Hop mit ihren Nummern gezeichnet, ein Ziel nach dem anderen. Bei der Ankunft erscheint *Ziel erreicht* (oder *das Ziel antwortet nicht*); nach 3 Sekunden beginnt der Weg von vorn. Schließen Sie das Fenster, ist die Karte wieder wie vorher.

Die Positionen der Router stammen aus der Städte-Datenbank und sind bei Routern großer Anbieter oft ungenau: die Kette kann Zickzack laufen. CDNs lassen den Weg oft in Ihrer Nähe enden.

## 17. Sitzungen, Wiedergabe, Lesezeichen und Berichte

Jede Überwachung, von Start bis Stop, wird als **Sitzung** mit allen Ereignissen gespeichert.

![Sitzungen](17-sessions.png)

1. **PCs und Sitzungen** — die gespeicherten Sitzungen mit Beginn, Dauer, Verbindungen, nicht vertrauten und der Spalte **Replay**. Wählen Sie eine für die Zusammenfassung rechts.
2. **Vergleichen** — zwei Sitzungen mit **Strg+Klick** wählen: gemeinsame, neue und verschwundene Ziele, neue Programme, neue Organisationen und neue Länder.
3. **▶ Wiedergabe** — bei gestopptem Monitor spielen alle Ansichten die Sitzung wie live ab. Die Leiste unten hat Play und Pause, die Geschwindigkeiten **1x, 10x, 60x**, den Zeitregler mit den Lesezeichen und **■ Wiedergabe beenden**.
4. **Bericht** — der HTML-Bericht der Sitzung, im Browser geöffnet.
5. **PDF** — derselbe Bericht direkt als PDF gespeichert und geöffnet.

**Öffnen** lädt eine Sitzung aus einer Datei, **Löschen** entfernt die ausgewählten (nicht rückgängig zu machen), **Ordner öffnen** öffnet den Sitzungsordner.

**Lesezeichen:** während der Monitor läuft, drücken Sie **🔖 Lesezeichen**, schreiben eine Notiz (zum Beispiel "Programm X geöffnet") und drücken **Lesezeichen speichern**. Das Lesezeichen wird mit der Uhrzeit und einem Screenshot des PC-Bildschirms gespeichert.

## 18. Daten exportieren und Alles leeren

- **Export CSV · JSON · pcapng** speichert die Verbindungen in drei Formaten: CSV (Tabellenkalkulation), JSON und pcapng (öffnet sich in Wireshark, nur Metadaten). **Exportordner öffnen** öffnet den Ordner.
- **HTML-Bericht** erstellt eine HTML-Datei der Sitzung (der laufenden, der in der Wiedergabe oder der in Sitzungen gewählten) und öffnet sie im Browser: Zusammenfassung, PC, Karte, nicht vertraute Ziele nach Gefahr mit den Gründen, vertraute, Verkehr pro Programm und pro Land, Alarme und Lesezeichen mit Screenshots.
- **⎙ PDF-Bericht** erstellt denselben Bericht direkt als PDF, in den hellen Druckfarben, und öffnet ihn. Edge oder Chrome muss installiert sein (Windows hat Edge).
- **🗑 Alles leeren** (bei gestopptem Monitor) löscht Verbindungen, DNS-Anfragen, Alarme, Karte, Graph und Zeitachse der aktuellen Sitzung, nach einer Bestätigung. Gespeicherte Sitzungen und die Liste der vertrauten bleiben.

## 19. Abgedockte Bereiche

Karte, Graph, Details und Apps auf der Karte haben oben rechts die Schaltfläche **⧉**: der Bereich dockt in ein eigenes Fenster ab, das Sie verschieben und in der Größe ändern können, zum Beispiel auf einem zweiten Bildschirm, und er wird weiter aktualisiert. Zum Zurücksetzen drücken Sie **⇲ Wieder andocken**, schließen das Fenster oder drücken **Wieder andocken** im leeren Tab.

## 20. Info und Lizenzen

Klick auf **Info und Lizenzen** in der unteren Leiste: Version, Autor, Lizenz, Daten und Komponenten Dritter mit ihren Lizenzen und, mit **Nutzungsbedingungen**, die Bedingungen zum erneuten Lesen. PCSnex ist freie Software, ohne jede Gewährleistung.

![Info und Lizenzen](20-about.png)

## 21. Häufige Probleme

| Meldung | Was tun |
|---|---|
| Ohne Administratorrechte… | Drücken Sie **🛡 Als Administrator neu starten** für den Verkehr pro Verbindung, UDP und die DNS-Anfragen jedes Programms. |
| Der Verkehr bleibt bei 0 B | PCSnex muss als Administrator laufen. |
| Städte-Datenbank fehlt | Einstellungen › IP-Städte-Datenbank › Herunterladen / aktualisieren. |
| Standort festlegen | Drücken Sie **⌖** auf der Karte oder Einstellungen › **Von Windows (WLAN/GPS)**. Verweigert Windows die Position: Einstellungen › Datenschutz und Sicherheit › Standort, Ortungsdienste und Zugriff für Desktop-Apps aktivieren. |
| Im Traceroute ist fast jeder Hop "*" | Viele Router antworten nicht oder begrenzen ihre Antworten: das hängt vom Netz ab, nicht vom Programm. Später erneut versuchen. |
| Das Sperren in der Firewall startet nicht | Bestätigen Sie die Windows-Anfrage (UAC); als Administrator wird nicht gefragt. |
| PDF nicht erstellt | Edge oder Chrome ist nötig; sonst den HTML-Bericht öffnen und *Drucken › Als PDF speichern* verwenden. |
