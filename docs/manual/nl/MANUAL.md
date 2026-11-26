# PCSnex — Handleiding

PCSnex toont in realtime met welke servers deze pc verbinding maakt: welk programma, welk domein, welk IP, in welk land, met hoeveel verkeer. De verbindingen zijn gegroepeerd per programma (Chrome, Edge, OneDrive, de Windows-services…). Alleen de metagegevens van de verbindingen worden gelezen: de inhoud van het verkeer wordt niet opgevangen en niet ontsleuteld.

De oranje nummers op de afbeeldingen komen overeen met de genummerde lijsten in de tekst.

## Inhoud

1. [Voordat je begint](#1-voordat-je-begint)
2. [Eerste start: taal en gebruiksvoorwaarden](#2-eerste-start-taal-en-gebruiksvoorwaarden)
3. [Instellingen](#3-instellingen)
4. [Het hoofdvenster](#4-het-hoofdvenster)
5. [De monitor starten en stoppen](#5-de-monitor-starten-en-stoppen)
6. [Niet vertrouwd en Vertrouwd](#6-niet-vertrouwd-en-vertrouwd)
7. [De gevarenschaal](#7-de-gevarenschaal)
8. [Details en IP-detail](#8-details-en-ip-detail)
9. [Kaart](#9-kaart)
10. [Graaf](#10-graaf)
11. [Tijdlijn](#11-tijdlijn)
12. [DNS](#12-dns)
13. [Meldingen](#13-meldingen)
14. [Poorten](#14-poorten)
15. [Programmaprofiel](#15-programmaprofiel)
16. [Traceroute](#16-traceroute)
17. [Sessies, replay, bladwijzers en rapporten](#17-sessies-replay-bladwijzers-en-rapporten)
18. [Gegevens exporteren en Alles wissen](#18-gegevens-exporteren-en-alles-wissen)
19. [Losgemaakte panelen](#19-losgemaakte-panelen)
20. [Info en licenties](#20-info-en-licenties)
21. [Veelvoorkomende problemen](#21-veelvoorkomende-problemen)

---

## 1. Voordat je begint

Je hebt een pc met Windows 10 of 11 nodig. PCSnex installeert niets in het systeem en geen stuurprogramma's.

PCSnex werkt op twee manieren:

- **zonder beheerdersrechten** ziet het elke TCP-verbinding met het programma dat haar opende;
- **als beheerder** ziet het ook het **verkeer van elke verbinding** (bytes in en uit), de **UDP-stromen** (QUIC, DNS, VoIP, games…) en de **DNS-query's van elk programma**. Daarvoor gebruikt het Event Tracing for Windows, alleen lezend.

De knop **🛡 Opnieuw starten als beheerder** in de linkerkolom start het programma opnieuw met beheerdersrechten (Windows vraagt om bevestiging). Draait PCSnex al als beheerder, dan verschijnt de knop niet.

## 2. Eerste start: taal en gebruiksvoorwaarden

Bij de eerste start verschijnt een venster dat je niet kunt sluiten of achter andere vensters kunt zetten.

![Taalkeuze](01-language.png)

1. **Kies de taal**: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά of Shqip. Je kunt hem later wijzigen op het tabblad Instellingen.

![Gebruiksvoorwaarden](02-terms.png)

1. **Lees de gebruiksvoorwaarden** in de gekozen taal.
2. **Ik accepteer** wordt pas actief als je de tekst tot het einde hebt gescrold. **Ik weiger** sluit het programma.

De acceptatie wordt opgeslagen: het venster komt alleen terug als de voorwaarden een nieuwe versie krijgen. De voorwaarden lees je opnieuw via [Info en licenties](#20-info-en-licenties).

## 3. Instellingen

Het tabblad **Instellingen** bundelt de opties en downloads. Elke download start pas als je op de knop drukt en kan worden gestopt met **Afbreken**.

![Instellingen](18-config.png)

1. **Jouw locatie** — het punt waar de lijnen op de kaart vertrekken en het land dat de gevarenschaal gebruikt. Het nauwkeurigst is **⌖ Van Windows (wifi/gps)**, dat de locatievoorziening van Windows gebruikt (meestal binnen 100 m). Bij de eerste start vraagt PCSnex hem zelf op. Anders: rechtermuisklik op de kaart › **Mijn positie hier instellen**, de velden BREEDTEGRAAD, LENGTEGRAAD en NAAM met **Locatie opslaan**, of **Detecteren via mijn publieke IP** (alleen indicatief).
2. **IP-stedendatabase · DB-IP City Lite** — koppelt elk IP aan zijn stad om het op de kaart te tekenen. **Downloaden / bijwerken**, of **.mmdb-bestand kiezen…**.
3. **Vectorkaart · stadsniveau** — **Kaart downloaden** installeert de gedetailleerde kaart (kusten, rivieren, grenzen, plaatsnamen); zonder zie je de meegeleverde basisversie. **Donkere kaart** verandert de kleuren.

Verder naar beneden:

- **Organisaties van de IP's · DB-IP ASN Lite** — de organisatie die elk IP beheert (Google, Microsoft, een onbekende hoster…). Het is de basis van de Graaf en van de kolom Org / ASN.
- **Reputatielijsten** — openbare blokkeerlijsten van trackers, malware, **Tor**-exitnodes en aanwijzingen over **VPN**-providers.
- **IP-detail · cloudbereiken** en **diensten met API-sleutel** — lijsten van cloudbereiken, toestemming voor het actieve contact (TLS-certificaat) en optionele sleutels voor VirusTotal, AbuseIPDB, Shodan en ipinfo.io. De sleutel van VirusTotal dient ook voor de reputatie van programma's (zie [hoofdstuk 15](#15-programmaprofiel)).

![Instellingen, tweede deel](19-config-2.png)

1. **Windows Firewall · PCSnex-regels** — de lijst van regels die met *Blokkeren in firewall* zijn gemaakt. Hun namen beginnen allemaal met "PCSnex - " en ze blokkeren alleen uitgaand verkeer. Selecteer een regel en druk op **Geselecteerde deblokkeren** om hem te verwijderen.
2. **Alles deblokkeren** verwijdert in één keer alle regels van PCSnex.
3. **Taal · Language** — de taal van de interface.
4. **Controleren op updates** controleert, alleen als je erop drukt, of er een nieuwere versie is en toont de link. Er wordt niets gedownload.

## 4. Het hoofdvenster

![Hoofdvenster](03-main.png)

1. **▶ Start monitor** start de monitor; terwijl hij draait wordt dezelfde knop **■ Stop monitor**. Met de monitor gestopt verschijnt eronder **🗑 Alles wissen**.
2. **🔖 Bladwijzer** (alleen als de monitor draait) markeert een moment van de sessie met een notitie (zie [hoofdstuk 17](#17-sessies-replay-bladwijzers-en-rapporten)).
3. **Gegevens:** **Exporteer CSV · JSON · pcapng**, **HTML-rapport**, **PDF-rapport** en **Exportmap openen**.
4. **📖 Handleiding** opent deze handleiding in de taal van de interface. In het venster van de handleiding markeert het zoekveld (**Ctrl+F**) alle treffers: **Enter** of **F3** gaat naar de volgende, **Shift+Enter** naar de vorige, **Esc** wist de zoekopdracht.
5. **Opties:** **DNS-query's verbergen** (haalt de rijen weg die alleen DNS-query's zijn), **Lokale adressen in graaf en kaart** (toont of verbergt het thuisnetwerk en de lokale routers van traceroutes; tabellen tonen altijd alles), **Reverse DNS van IP's** (zoekt een naam voor IP's zonder naam), **Weergave pauzeren** (bevriest de lijsten zodat je ze rustig kunt lezen).
6. **Status:** de lampjes PC, ADMIN, DNS, BYTES en STREAM tonen wat de monitor kan zien: bijvoorbeeld *ETW: verkeer en UDP* als beheerder, *beheerder nodig* zonder.
7. **Tellers:** Verbindingen, Bestemmingen, Niet vertrouwd, Vertrouwd, Verkeer per seconde.
8. **Tabbladen:** Instellingen, Niet vertrouwd, Vertrouwd, Kaart, Graaf, Tijdlijn, DNS, Meldingen, Poorten, Sessies. Het getal naast de naam telt de items.
9. **Filter domein, IP of app** (**Ctrl+F**) en het menu **SORTEREN**.
10. **Details** van de geselecteerde rij, met de knoppen **⛔** (blokkeren in firewall), **⤳ Trace** (traceroute) en **IP-detail**.
11. **Log** met de meldingen van het programma en de belangrijkste waarschuwingen.

Linksboven staat de naam van de pc; de onderste balk toont de statusmelding, het besturingssysteem, **F5 status vernieuwen** en de link **Info en licenties**.

## 5. De monitor starten en stoppen

1. Druk op **▶ Start monitor**. De verbindingen verschijnen meteen in de lijsten, gegroepeerd per bestemming, met het programma dat ze opende.
2. Gebruik de pc zoals altijd: elk programma dat verbinding maakt met internet verschijnt met zijn bestemmingen.
3. Druk op **■ Stop monitor** om te stoppen. De sessie wordt opgeslagen op het tabblad [Sessies](#17-sessies-replay-bladwijzers-en-rapporten).

De programmanaam is de naam van het uitvoerbare bestand (chrome.exe, onedrive.exe…). De Windows-services, die allemaal in *svchost.exe* draaien, verschijnen met de echte naam van de service: bijvoorbeeld *DNS-client* of *Windows Update*.

## 6. Niet vertrouwd en Vertrouwd

Elke bestemming (een domein, of een IP als de naam onbekend is) staat in een van twee lijsten: **Niet vertrouwd** (elke nieuwe bestemming begint hier) en **Vertrouwd** (die je als vertrouwd hebt gemarkeerd).

![Niet-vertrouwde bestemmingen](04-untrusted.png)

1. **✓ TRUST** in de eerste kolom zet de bestemming bij de vertrouwde.
2. De **kleur** van de rij is het gevarenniveau (zie [hoofdstuk 7](#7-de-gevarenschaal)); de stip ● betekent dat er nog verbindingen open zijn.
3. **Org / ASN** — de organisatie die het IP beheert.
4. **Rep.** — het label van de reputatielijsten: *tracker*, *malware*, *tor* of *vpn*.

De andere kolommen: opgeloste IP's, Poorten, App, Conn (aantal verbindingen), Verkeer, Eerste en Laatste (tijden). Klik op een kolomtitel om A-Z te sorteren, nog een klik voor Z-A.

![Vertrouwde bestemmingen](05-trusted.png)

1. **✕ UNTRUST** zet de bestemming terug bij de niet-vertrouwde.
2. **✕ Alles wantrouwen** zet ze allemaal terug, na een bevestiging. Dit kan niet ongedaan worden gemaakt.

De lijst met vertrouwde bestemmingen wordt opgeslagen en geldt ook voor latere sessies.

## 7. De gevarenschaal

In de lijst Niet vertrouwd heeft elke rij een kleur die aangeeft hoe verdacht de bestemming is. PCSnex telt punten op voor elk signaal:

| Signaal | Punten |
|---|---|
| alleen IP, geen naam | +1 |
| onbekende organisatie (IP niet in de ASN-database) | +1 |
| ander land dan het jouwe | +1 |
| versleutelde DNS (DoH/DoT) | +1 |
| ongebruikelijke poort (niet 80, 443, 53…) | +2 |
| VPN-provider (indicatief) | +3 |
| tracker / reclame op lijst | +4 |
| Tor-exitnode | +4 |
| malware op lijst | +5 |

De kleur is het totaal, tot 5: **0 wit · 1 geel · 2 oranje · 3 rood · 4 fuchsia · 5 violet**. In het paneel Details legt de regel *gevaar* uit welke signalen hebben bijgedragen.

## 8. Details en IP-detail

Selecteer een rij: het paneel **Details** toont of de bestemming vertrouwd is, de verbindingen (en hoeveel er nog open zijn), protocollen, poorten, de IP's met de bron van de naam, het gevarenniveau en de laatste verbindingen met hun programma.

De knop **IP-detail** opent een venster met alles wat over het IP te weten is:

![IP-detail](06-ip-detail.png)

1. De resultaten, sectie per sectie: domeinen gezien op dit IP, PTR (reverse DNS), cloudbereiken, RDAP / WHOIS (blok, land, houder, abuse), TLS-certificaat (alleen als het **actieve contact** is toegestaan) en de diensten met API-sleutel die in Instellingen zijn ingesteld.
2. **Detail opslaan** slaat het resultaat op in een JSON- en een tekstbestand.

PTR, domeinen, cloudbereiken en RDAP zijn passief: geen contact met het IP. Het TLS-certificaat is daarentegen een actief contact: de pc maakt verbinding met het IP.

## 9. Kaart

![Kaart](07-map.png)

De pc wordt op jouw locatie getekend; van daaruit loopt een lijn naar de stad van elke bestemming: **groen** als die vertrouwd is, gekleurd naar gevarenniveau als dat niet zo is. De dikte groeit met de bytes per seconde; de gekleurde puntjes richting de bestemming zijn uitgaand verkeer, de witte inkomend verkeer.

1. **Legenda:** hoeveel vertrouwde en niet-vertrouwde lijnen, de gevarenschaal en het totale verkeer.
2. **+ / −** zoom (ook met het **scrollwiel**). **Slepen** verplaatst de kaart, **dubbelklik** zoomt in.
3. **⌖** vraagt Windows om de huidige positie en brengt de kaart daarheen. **⌂** gaat terug naar de pc, **◯** toont de hele wereld.
4. **◐** kleurt de landen naar uitgewisseld verkeer (lichter = meer bytes).
5. **Alle / Vertrouwd / Niet vertrouwd** — welke lijnen worden getoond.
6. **✦ Alleen nieuwe verbindingen** — toont vanaf dat moment alleen de verbindingen die daarna ontstaan; druk nog eens om weer alles te zien.
7. **Apps op de kaart** — vink de programma's aan die je wilt zien, met **Alles tonen** en **Alles verbergen**. Dubbelklik op een programma opent zijn [profiel](#15-programmaprofiel).

Klik op een lijn of een punt: de details van de bestemming. Van ver worden nabije bestemmingen gegroepeerd in een bol met het aantal IP's: klik om daar in te zoomen. **Rechtermuisklik** › **Mijn positie hier instellen**. **⧉** maakt de kaart los in een apart venster.

## 10. Graaf

![Graaf](08-graph.png)

De graaf toont wie met wie praat: **pc → programma → organisatie (ASN) → bestemming**.

1. Linksboven: hoeveel programma's, organisaties en bestemmingen, en hoe je de graaf gebruikt.
2. **Indeling:** **Hiërarchisch** (standaard, van boven naar beneden), **Organisch**, **Cirkelvormig**, **Raster**; **Kruisingen verminderen** zoekt de indeling met de minste kruisende lijnen.
3. **⧉** maakt de graaf los in een apart venster; daaronder **+ / −**, **⌂** (aan het venster aanpassen) en **⟳** (opnieuw indelen).

**Klik** op een knooppunt om het met zijn buren te markeren. **Dubbelklik** op een programma of een organisatie om de tak in of uit te klappen; dubbelklik op een programma opent zijn profiel. **Sleep** knooppunten om ze te ordenen. Over de verbindingen lopen verkeerspulsen zoals op de kaart. Doe je een [traceroute](#16-traceroute), dan verschijnen de routers als oranje knooppunten op de lijn van de bestemming.

## 11. Tijdlijn

![Tijdlijn](09-timeline.png)

De tijdlijn toont de bytes per seconde van elk programma in de tijd: boven de as inkomend verkeer (↓), eronder uitgaand (↑). Je ziet meteen welk programma op de achtergrond praat en welk downloadt. Kies het tijdvenster (**2, 5, 15 of 30 min**); klik op een item van de legenda om het te verbergen of te tonen; beweeg de muis over de grafiek om de waarden te lezen. Daarvoor is het verkeer per verbinding nodig, dus PCSnex als beheerder.

## 12. DNS

![DNS-query's](10-dns.png)

Het tabblad **DNS** toont de DNS-query's met het programma dat ze deed (als beheerder).

1. **App** — het programma dat de naam opvroeg.
2. **Domein**, type (A, AAAA, HTTPS…) en **Antwoorden** (de IP's).
3. **Resultaat** — OK, of *NXDOMAIN* als de naam niet bestaat.

Sommige programma's gebruiken **versleutelde DNS** (DoH/DoT): hun query's gaan niet via de DNS van Windows en verschijnen hier niet. Merkt PCSnex dat op, dan maakt het een melding.

## 13. Meldingen

![Meldingen](11-alerts.png)

Het tabblad **Meldingen** verzamelt de gebeurtenissen die een blik waard zijn.

1. **Type** van de melding:
   - nieuwe niet-vertrouwde *bestemming*, *nieuw land*, *ongebruikelijke poort*;
   - *reputatie* (tracker of malware), *Tor / VPN*, *versleutelde DNS*;
   - *niet ondertekend* — een programma zonder digitale handtekening maakt verbinding met internet;
   - *ongeldige handtekening* — het bestand is gewijzigd of het certificaat is niet vertrouwd;
   - *systeemprogramma* — PowerShell, rundll32, mshta, certutil en dergelijke gaan online; ernstiger als een document ze startte (Word, Excel, een pdf-lezer);
   - *inkomend* — iemand op internet maakt verbinding met een programma dat op de pc luistert;
   - *periodieke verbinding* — een programma neemt met regelmatige tussenpozen contact op met dezelfde bestemming, zoals malware die "naar huis belt" (maar ook telemetrie en updates).
2. **Detail** — de uitleg: bijvoorbeeld wie het programma startte, zijn opdrachtregel, hoe vaak de verbinding zich herhaalt.
3. **Leegmaken** wist de lijst.

## 14. Poorten

![Poorten](12-ports.png)

Het tabblad **Poorten** toont de programma's die op de pc **luisteren**, dus verbindingen van buiten accepteren, en de inkomende verbindingen.

1. **Blootstelling:** *alle interfaces* (geel: bereikbaar vanaf het netwerk), *alleen deze pc* (127.0.0.1) of één adres.
2. **Inkomend** — hoeveel verbindingen op die poort zijn binnengekomen. Poorten met verbindingen vanaf internet zijn rood.
3. **Van** — de adressen die verbinding maakten.

Klik op een rij voor de details (wie het programma startte, de opdrachtregel, de adressen); dubbelklik voor het programmaprofiel.

## 15. Programmaprofiel

Dubbelklik op een programma (in de lijst van de kaart, in de graaf of in de poortentabel) opent zijn profiel: pictogram, naam, versie, bedrijf, bestemmingen met hun verkeer.

![Programmaprofiel](13-profile.png)

1. **Programma:** beschrijving, product, bedrijf, versie, PID, bestandspad (geel als het buiten Windows ligt), **digitale handtekening** (wie het ondertekende, of *geen* of *ongeldig*), de **service** bij svchost en voor elk proces **wie het startte** en de **opdrachtregel**.
2. **VirusTotal** berekent de SHA-256-vingerafdruk van het bestand en zoekt die op bij VirusTotal (alleen de vingerafdruk wordt verzonden, nooit het bestand): hoeveel engines het als kwaadaardig markeren. Hiervoor is de sleutel in Instellingen nodig; zonder opent de pagina van VirusTotal in de browser.
3. **⤳ Traceroute** volgt het pad naar de bestemmingen van het programma (zie [hoofdstuk 16](#16-traceroute)).
4. **⛔ Blokkeren in firewall** maakt een Windows-regel die al het uitgaande verkeer van het programma blokkeert (bij svchost alleen die service). Na een bevestiging; de knop wordt **✓ Deblokkeren**. De regel heet "PCSnex - …" en kan ook via Instellingen worden verwijderd.

**Map openen** opent de map van het bestand. Ook een bestemming kan worden geblokkeerd: selecteer haar en druk op **⛔** in het paneel Details (haar IP's worden voor alle programma's geblokkeerd). Zonder beheerdersrechten vraagt Windows bij elke wijziging van de firewall om bevestiging.

## 16. Traceroute

Traceroute toont de keten van routers tussen de pc en de bestemming. Selecteer een programma (knooppunt in de graaf, profiel) of een bestemming en druk op **⤳ Trace**: PCSnex volgt tot 12 bestemmingen van het programma, elk ongeveer 2 seconden, zonder beheerdersrechten.

![Traceroute-venster](14-trace-window.png)

1. **Voortgang:** hoeveel bestemmingen klaar zijn en welke bezig zijn.
2. **Tabel** voor elke bestemming: hop, IP, ms, provider (ASN), plaats en naam. **\*** = de router reageert niet (komt vaak voor); de bereikte bestemming is groen.
3. **Van kaart en graaf verwijderen** wist alle ketens. **Sluiten** sluit het venster.

Traces tellen op: een nieuwe voegt zijn bestemmingen toe zonder de vorige te verwijderen.

![Traceroute in de graaf](15-trace-graph.png)

1. **⤳ Trace** in het paneel Details. In de graaf verschijnen de routers als oranje knooppunten op de lijn organisatie → bestemming; routers die meerdere bestemmingen delen zijn één knooppunt, zo zie je waar de paden scheiden. Routers die niet reageren worden niet getekend; lokale alleen met de optie *Lokale adressen in graaf en kaart*.

![Traceroute op de kaart](16-trace-map.png)

1. Als de trace klaar is en het venster open staat, blijven op de kaart alleen de paden over, in **cyaan**: ze worden hop voor hop getekend met hun nummers, de ene bestemming na de andere. Bij aankomst verschijnt *bestemming bereikt* (of *de bestemming reageert niet*); na 3 seconden begint het pad opnieuw. Sluit je het venster, dan is de kaart weer zoals ervoor.

De posities van de routers komen uit de stedendatabase en zijn voor routers van grote providers vaak onnauwkeurig: de keten kan zigzaggen. CDN's laten het pad vaak dicht bij jou eindigen.

## 17. Sessies, replay, bladwijzers en rapporten

Elke monitoring, van Start tot Stop, wordt opgeslagen als **sessie** met al haar gebeurtenissen.

![Sessies](17-sessions.png)

1. **pc's en sessies** — de opgeslagen sessies met begin, duur, verbindingen, niet-vertrouwde en de kolom **Replay**. Selecteer er een voor de samenvatting rechts.
2. **Vergelijken** — selecteer twee sessies met **Ctrl+klik**: gemeenschappelijke, nieuwe en verdwenen bestemmingen, nieuwe programma's, nieuwe organisaties en nieuwe landen.
3. **▶ Opnieuw bekijken** — met de monitor gestopt spelen alle weergaven de sessie af alsof hij live is. De balk onderaan heeft afspelen en pauze, de snelheden **1x, 10x, 60x**, de tijdschuif met de bladwijzers en **■ Replay sluiten**.
4. **Rapport** — het HTML-rapport van de sessie, geopend in de browser.
5. **PDF** — hetzelfde rapport direct als pdf opgeslagen en geopend.

**Openen** laadt een sessie uit een bestand, **Verwijderen** wist de geselecteerde (kan niet ongedaan worden gemaakt), **Map openen** opent de sessiemap.

**Bladwijzers:** druk terwijl de monitor draait op **🔖 Bladwijzer**, schrijf een notitie (bijvoorbeeld "programma X geopend") en druk op **Bladwijzer opslaan**. De bladwijzer wordt opgeslagen met de tijd en een schermafbeelding van het pc-scherm.

## 18. Gegevens exporteren en Alles wissen

- **Exporteer CSV · JSON · pcapng** slaat de verbindingen op in drie formaten: CSV (spreadsheets), JSON en pcapng (opent in Wireshark, alleen metagegevens). **Exportmap openen** opent de map.
- **HTML-rapport** maakt een HTML-bestand van de sessie (de lopende, die in replay of die gekozen in Sessies) en opent het in de browser: samenvatting, pc, kaart, niet-vertrouwde bestemmingen op gevaar met de redenen, vertrouwde, verkeer per programma en per land, meldingen en bladwijzers met schermafbeeldingen.
- **⎙ PDF-rapport** maakt hetzelfde rapport direct als pdf, in de lichte afdrukkleuren, en opent het. Edge of Chrome moet geïnstalleerd zijn (Windows heeft Edge).
- **🗑 Alles wissen** (monitor gestopt) wist verbindingen, DNS-query's, meldingen, kaart, graaf en tijdlijn van de huidige sessie, na een bevestiging. Opgeslagen sessies en de lijst met vertrouwde blijven.

## 19. Losgemaakte panelen

Kaart, Graaf, Details en Apps op de kaart hebben rechtsboven de knop **⧉**: het paneel komt los in een eigen venster, dat je kunt verplaatsen en van grootte veranderen, bijvoorbeeld op een tweede scherm, en het blijft bijwerken. Om het terug te zetten druk je op **⇲ Weer vastzetten**, sluit je het venster of druk je op **Weer vastzetten** in het lege tabblad.

## 20. Info en licenties

Klik op **Info en licenties** in de onderste balk: versie, auteur, licentie, gegevens en onderdelen van derden met hun licenties en, met **Gebruiksvoorwaarden**, de voorwaarden om opnieuw te lezen. PCSnex is vrije software, zonder enige garantie.

![Info en licenties](20-about.png)

## 21. Veelvoorkomende problemen

| Melding | Wat te doen |
|---|---|
| Zonder beheerdersrechten… | Druk op **🛡 Opnieuw starten als beheerder** voor het verkeer per verbinding, UDP en de DNS-query's van elk programma. |
| Het verkeer blijft op 0 B | PCSnex moet als beheerder draaien. |
| Stedendatabase ontbreekt | Instellingen › IP-stedendatabase › Downloaden / bijwerken. |
| Stel je locatie in | Druk op **⌖** op de kaart of Instellingen › **Van Windows (wifi/gps)**. Weigert Windows de positie: Instellingen › Privacy en beveiliging › Locatie, zet de locatievoorzieningen en de toegang voor desktop-apps aan. |
| In de traceroute is bijna elke hop "*" | Veel routers reageren niet of beperken hun antwoorden: dat hangt van het netwerk af, niet van het programma. Probeer het later opnieuw. |
| Blokkeren in de firewall start niet | Bevestig het verzoek van Windows (UAC); als beheerder wordt het niet gevraagd. |
| Pdf niet gemaakt | Edge of Chrome is nodig; open anders het HTML-rapport en gebruik *Afdrukken › Opslaan als pdf*. |
