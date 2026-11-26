# PCSnex — Manuali i përdorimit

PCSnex tregon, në kohë reale, me cilët serverë lidhet ky PC: cili program, cili domen, cila IP, në cilin vend, me sa trafik. Lidhjet grupohen sipas programit (Chrome, Edge, OneDrive, shërbimet e Windows…). Lexohen vetëm metadatat e lidhjeve: përmbajtja e trafikut nuk kapet dhe nuk deshifrohet.

Numrat portokalli në figura përputhen me listat e numëruara në tekst.

## Përmbajtja

1. [Para se të filloni](#1-para-se-të-filloni)
2. [Nisja e parë: gjuha dhe kushtet e përdorimit](#2-nisja-e-parë-gjuha-dhe-kushtet-e-përdorimit)
3. [Cilësimet](#3-cilësimet)
4. [Dritarja kryesore](#4-dritarja-kryesore)
5. [Nisja dhe ndalimi i monitorimit](#5-nisja-dhe-ndalimi-i-monitorimit)
6. [Jo të besuara dhe Të besuara](#6-jo-të-besuara-dhe-të-besuara)
7. [Shkalla e rrezikshmërisë](#7-shkalla-e-rrezikshmërisë)
8. [Detajet dhe Detaje IP](#8-detajet-dhe-detaje-ip)
9. [Harta](#9-harta)
10. [Grafi](#10-grafi)
11. [Kronologjia](#11-kronologjia)
12. [DNS](#12-dns)
13. [Sinjalizimet](#13-sinjalizimet)
14. [Portat](#14-portat)
15. [Profili i programit](#15-profili-i-programit)
16. [Traceroute](#16-traceroute)
17. [Sesionet, rishikimi, shënimet dhe raportet](#17-sesionet-rishikimi-shënimet-dhe-raportet)
18. [Eksporti i të dhënave dhe Pastro gjithçka](#18-eksporti-i-të-dhënave-dhe-pastro-gjithçka)
19. [Panelet e shkëputura](#19-panelet-e-shkëputura)
20. [Info dhe licenca](#20-info-dhe-licenca)
21. [Probleme të shpeshta](#21-probleme-të-shpeshta)

---

## 1. Para se të filloni

Ju duhet një PC me Windows 10 ose 11. PCSnex nuk instalon asgjë në sistem dhe asnjë drejtues.

PCSnex punon në dy mënyra:

- **pa të drejta administratori** sheh çdo lidhje TCP me programin që e hapi;
- **si administrator** sheh edhe **trafikun e çdo lidhjeje** (bajtet hyrëse dhe dalëse), **rrjedhat UDP** (QUIC, DNS, VoIP, lojëra…) dhe **kërkesat DNS të çdo programi**. Për këtë përdor Event Tracing for Windows, vetëm për lexim.

Butoni **🛡 Rinis si administrator** në kolonën e majtë e rinis programin me të drejta administratori (Windows kërkon konfirmim). Kur PCSnex punon tashmë si administrator, butoni nuk shfaqet.

## 2. Nisja e parë: gjuha dhe kushtet e përdorimit

Në nisjen e parë shfaqet një dritare që nuk mbyllet dhe nuk shkon pas të tjerave.

![Zgjedhja e gjuhës](01-language.png)

1. **Zgjidhni gjuhën**: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά ose Shqip. Mund ta ndryshoni më vonë te skeda Cilësimet.

![Kushtet e përdorimit](02-terms.png)

1. **Lexoni kushtet e përdorimit** në gjuhën e zgjedhur.
2. **Pranoj** aktivizohet vetëm pasi ta keni rrëshqitur tekstin deri në fund. **Refuzoj** mbyll programin.

Pranimi ruhet: dritarja rishfaqet vetëm nëse ndryshon versioni i kushteve. Kushtet rilexohen te [Info dhe licenca](#20-info-dhe-licenca).

## 3. Cilësimet

Skeda **Cilësimet** mbledh opsionet dhe shkarkimet. Çdo shkarkim nis vetëm kur shtypni butonin e tij dhe ndalet me **Ndërprit**.

![Cilësimet](18-config.png)

1. **Vendndodhja jote** — pika nga nisen vijat në hartë dhe vendi që përdor shkalla e rrezikshmërisë. Mënyra më e saktë është **⌖ Nga Windows (Wi-Fi/GPS)**, që përdor shërbimin e vendndodhjes së Windows (zakonisht brenda 100 m). Në nisjen e parë PCSnex e kërkon vetë. Përndryshe: klik i djathtë në hartë › **Vendos këtu pozicionin tim**, fushat GJERËSIA, GJATËSIA dhe EMRI me **Ruaj vendndodhjen**, ose **Zbulo nga IP-ja ime publike** (vetëm orientuese).
2. **Baza e qyteteve të IP-ve · DB-IP City Lite** — lidh çdo IP me qytetin e saj për ta vizatuar në hartë. **Shkarko / përditëso**, ose **Zgjidh skedarin .mmdb…**.
3. **Hartë vektoriale · niveli i qyteteve** — **Shkarko hartën** instalon hartën e detajuar (bregdete, lumenj, kufij, emra qytetesh); pa të shihet versioni bazë i përfshirë. **Hartë e errët** ndryshon ngjyrat.

Më poshtë:

- **Organizatat e IP-ve · DB-IP ASN Lite** — organizata që menaxhon çdo IP (Google, Microsoft, një host i panjohur…). Është baza e Grafit dhe e kolonës Org / ASN.
- **Listat e reputacionit** — lista publike bllokimi për gjurmues, malware, nyje daljeje **Tor** dhe tregues për ofrues **VPN**.
- **Detaje IP · gamat cloud** dhe **shërbime me çelës API** — listat e gamave cloud, leja për kontaktin aktiv (certifikata TLS) dhe çelësa opsionalë për VirusTotal, AbuseIPDB, Shodan dhe ipinfo.io. Çelësi i VirusTotal shërben edhe për reputacionin e programeve (shih [kapitullin 15](#15-profili-i-programit)).

![Cilësimet, pjesa e dytë](19-config-2.png)

1. **Muri mbrojtës i Windows · rregullat e PCSnex** — lista e rregullave të krijuara me *Blloko në murin mbrojtës*. Emrat e tyre fillojnë të gjithë me "PCSnex - " dhe bllokojnë vetëm trafikun dalës. Zgjidhni një rregull dhe shtypni **Zhblloko të zgjedhurin** për ta hequr.
2. **Zhblloko të gjitha** heq njëherësh të gjitha rregullat e krijuara nga PCSnex.
3. **Gjuha · Language** — gjuha e ndërfaqes.
4. **Kontrollo përditësimet** kontrollon, vetëm kur e shtypni, nëse ka një version më të ri dhe tregon lidhjen. Nuk shkarkon asgjë.

## 4. Dritarja kryesore

![Dritarja kryesore](03-main.png)

1. **▶ Start monitor** nis monitorimin; ndërsa punon, i njëjti buton bëhet **■ Stop monitor**. Me monitorimin të ndalur, poshtë tij shfaqet **🗑 Pastro gjithçka**.
2. **🔖 Shënim** (vetëm kur punon monitorimi) shënon një moment të sesionit me një shënim (shih [kapitullin 17](#17-sesionet-rishikimi-shënimet-dhe-raportet)).
3. **Të dhënat:** **Eksporto CSV · JSON · pcapng**, **Raport HTML**, **Raport PDF** dhe **Hap dosjen e eksportit**.
4. **📖 Manuali** hap këtë manual në gjuhën e ndërfaqes. Në dritaren e manualit fusha e kërkimit (**Ctrl+F**) thekson të gjitha përputhjet: **Enter** ose **F3** kalon te tjetra, **Shift+Enter** te e mëparshmja, **Esc** pastron kërkimin.
5. **Opsionet:** **Fshih pyetjet DNS** (heq rreshtat që janë vetëm pyetje DNS), **Adresat lokale në graf dhe hartë** (shfaq ose fsheh rrjetin e shtëpisë dhe ruterët lokalë të traceroute; tabelat tregojnë gjithmonë gjithçka), **DNS i kundërt i IP-ve** (kërkon emër për IP-të pa emër), **Ndalo pamjen** (ngrin listat për t'i lexuar me qetësi).
6. **Gjendja:** treguesit PC, ADMIN, DNS, BYTES dhe STREAM tregojnë çfarë sheh monitorimi: për shembull *ETW: trafiku dhe UDP* si administrator, *duhet administrator* pa të drejta.
7. **Numëruesit:** Lidhjet, Destinacionet, Jo të besuara, Të besuara, Trafiku për sekondë.
8. **Skedat:** Cilësimet, Jo të besuara, Të besuara, Harta, Graf, Kronologji, DNS, Sinjalizime, Portat, Sesione. Numri pranë emrit numëron elementet.
9. **Filtro domenin, IP-në ose aplikacionin** (**Ctrl+F**) dhe menyja **RENDIT**.
10. **Detajet** e rreshtit të zgjedhur, me butonat **⛔** (blloko në murin mbrojtës), **⤳ Trace** (traceroute) dhe **Detaje IP**.
11. **Regjistri** me mesazhet e programit dhe sinjalizimet më të rëndësishme.

Lart majtas është emri i PC-së; shiriti i poshtëm tregon mesazhin e gjendjes, sistemin operativ, **F5 rifresko gjendjen** dhe lidhjen **Info dhe licenca**.

## 5. Nisja dhe ndalimi i monitorimit

1. Shtypni **▶ Start monitor**. Lidhjet shfaqen menjëherë në lista, të grupuara sipas destinacionit, me programin që i hapi.
2. Përdoreni PC-në si zakonisht: çdo program që lidhet me internetin shfaqet me destinacionet e tij.
3. Shtypni **■ Stop monitor** për të mbaruar. Sesioni ruhet te skeda [Sesione](#17-sesionet-rishikimi-shënimet-dhe-raportet).

Emri i programit është emri i skedarit të ekzekutueshëm (chrome.exe, onedrive.exe…). Shërbimet e Windows, që punojnë të gjitha brenda *svchost.exe*, shfaqen me emrin e vërtetë të shërbimit: për shembull *Klienti DNS* ose *Windows Update*.

## 6. Jo të besuara dhe Të besuara

Çdo destinacion (një domen, ose një IP kur emri nuk dihet) është në njërën nga dy listat: **Jo të besuara** (çdo destinacion i ri fillon këtu) dhe **Të besuara** (ato që i keni shënuar si të besuara).

![Destinacionet jo të besuara](04-untrusted.png)

1. **✓ TRUST** në kolonën e parë e kalon destinacionin te të besuarat.
2. **Ngjyra** e rreshtit është rrezikshmëria (shih [kapitullin 7](#7-shkalla-e-rrezikshmërisë)); pika ● tregon se ka ende lidhje të hapura.
3. **Org / ASN** — organizata që menaxhon IP-në.
4. **Rep.** — shenja e listave të reputacionit: *tracker*, *malware*, *tor* ose *vpn*.

Kolonat e tjera: IP-të e zgjidhura, Portat, Aplikacioni, Conn (numri i lidhjeve), Trafiku, E para dhe E fundit (oraret). Klik në titullin e një kolone rendit A-Z, një klik tjetër Z-A.

![Destinacionet e besuara](05-trusted.png)

1. **✕ UNTRUST** e kthen destinacionin te jo të besuarat.
2. **✕ Hiq besimin nga të gjitha** i kthen të gjitha, pas një konfirmimi. Nuk mund të zhbëhet.

Lista e të besuarave ruhet dhe vlen edhe për sesionet e mëvonshme.

## 7. Shkalla e rrezikshmërisë

Në listën Jo të besuara çdo rresht ka një ngjyrë që tregon sa i dyshimtë është destinacioni. PCSnex mbledh pikë për çdo sinjal:

| Sinjali | Pikë |
|---|---|
| vetëm IP, pa emër | +1 |
| organizatë e panjohur (IP-ja nuk është në bazën ASN) | +1 |
| vend i ndryshëm nga i juaji | +1 |
| DNS i enkriptuar (DoH/DoT) | +1 |
| portë e pazakontë (jo 80, 443, 53…) | +2 |
| ofrues VPN (orientues) | +3 |
| gjurmues / reklamë në listë | +4 |
| nyje daljeje Tor | +4 |
| malware në listë | +5 |

Ngjyra është shuma, deri në 5: **0 e bardhë · 1 e verdhë · 2 portokalli · 3 e kuqe · 4 fuksia · 5 vjollcë**. Në panelin Detajet rreshti *rrezikshmëria* shpjegon cilat sinjale kanë kontribuar.

## 8. Detajet dhe Detaje IP

Zgjidhni një rresht: paneli **Detajet** tregon nëse destinacioni është i besuar, lidhjet e tij (dhe sa janë ende të hapura), protokollet, portat, IP-të me burimin e emrit, rrezikshmërinë dhe lidhjet e fundit me programin e tyre.

Butoni **Detaje IP** hap një dritare me gjithçka që mund të dihet për IP-në:

![Detaje IP](06-ip-detail.png)

1. Rezultatet, seksion pas seksioni: domenet e para në këtë IP, PTR (DNS i kundërt), gamat cloud, RDAP / WHOIS (blloku, vendi, mbajtësi, abuse), certifikata TLS (vetëm me **kontaktin aktiv** të lejuar) dhe shërbimet me çelës API të vendosura te Cilësimet.
2. **Ruaj detajet** e ruan rezultatin në një skedar JSON dhe në një skedar teksti.

PTR, domenet, gamat cloud dhe RDAP janë pasive: asnjë kontakt me IP-në. Certifikata TLS përkundrazi është kontakt aktiv: PC-ja lidhet me IP-në.

## 9. Harta

![Harta](07-map.png)

PC-ja vizatohet në vendndodhjen tuaj; prej andej niset një vijë drejt qytetit të çdo destinacioni: **e gjelbër** nëse është i besuar, me ngjyrën e rrezikshmërisë nëse nuk është. Trashësia rritet me bajtet për sekondë; pikat me ngjyrë drejt destinacionit janë trafiku dalës, të bardhat trafiku hyrës.

1. **Legjenda:** sa vija të besuara dhe jo të besuara, shkalla e rrezikshmërisë dhe trafiku total.
2. **+ / −** zmadhim (edhe me **rrotën e miut**). **Tërhiqni** për ta lëvizur hartën, **klik i dyfishtë** për ta afruar.
3. **⌖** i kërkon Windows-it pozicionin aktual dhe e çon hartën atje. **⌂** kthehet te PC-ja, **◯** tregon gjithë botën.
4. **◐** ngjyros vendet sipas trafikut të shkëmbyer (më e çelët = më shumë bajte).
5. **Të gjitha / Të besuara / Jo të besuara** — cilat vija të shfaqen.
6. **✦ Vetëm lidhjet e reja** — nga ai moment shfaq vetëm lidhjet që lindin më pas; shtypni sërish për t'u kthyer te të gjitha.
7. **Aplikacionet në hartë** — shënoni programet për t'u shfaqur, me **Shfaqi të gjitha** dhe **Fshihi të gjitha**. Klik i dyfishtë mbi një program hap [profilin](#15-profili-i-programit) e tij.

Klik mbi një vijë ose pikë: detajet e destinacionit. Nga larg, destinacionet e afërta grupohen në një top me numrin e IP-ve: klik për ta zmadhuar atje. **Klik i djathtë** › **Vendos këtu pozicionin tim**. **⧉** e shkëput hartën në një dritare më vete.

## 10. Grafi

![Grafi](08-graph.png)

Grafi tregon kush flet me kë: **PC → program → organizatë (ASN) → destinacion**.

1. Lart majtas: sa programe, organizata dhe destinacione, dhe si përdoret grafi.
2. **Paraqitja:** **Hierarkik** (parazgjedhje, nga lart poshtë), **Organik**, **Rrethor**, **Rrjetë**; **Zvogëlo kryqëzimet** kërkon paraqitjen me sa më pak vija që kryqëzohen.
3. **⧉** e shkëput grafin në një dritare më vete; poshtë janë **+ / −**, **⌂** (përshtat me dritaren) dhe **⟳** (rirendit).

**Klik** mbi një nyje e thekson bashkë me fqinjët. **Klik i dyfishtë** mbi një program ose organizatë mbyll ose hap degën; klik i dyfishtë mbi një program hap profilin e tij. **Tërhiqni** nyjet për t'i rregulluar. Mbi lidhjet lëvizin impulset e trafikut si në hartë. Kur bëni një [traceroute](#16-traceroute), ruterët shfaqen si nyje portokalli në vijën e destinacionit.

## 11. Kronologjia

![Kronologjia](09-timeline.png)

Kronologjia tregon bajtet për sekondë të çdo programi në kohë: mbi bosht trafiku hyrës (↓), poshtë tij dalësi (↑). Shihet menjëherë cili program flet në sfond dhe cili shkarkon. Zgjidhni dritaren e kohës (**2, 5, 15 ose 30 min**); klik mbi një element të legjendës e fsheh ose e shfaq; kaloni miun mbi grafik për të lexuar vlerat. Kërkon trafikun për lidhje, pra PCSnex si administrator.

## 12. DNS

![Kërkesat DNS](10-dns.png)

Skeda **DNS** liston kërkesat DNS me programin që i bëri (si administrator).

1. **Aplikacioni** — programi që kërkoi emrin.
2. **Domeni**, lloji (A, AAAA, HTTPS…) dhe **Përgjigjet** (IP-të).
3. **Rezultati** — OK, ose *NXDOMAIN* kur emri nuk ekziston.

Disa programe përdorin **DNS të enkriptuar** (DoH/DoT): kërkesat e tyre nuk kalojnë nga DNS-ja e Windows dhe nuk shfaqen këtu. Kur PCSnex e vëren, krijon një sinjalizim.

## 13. Sinjalizimet

![Sinjalizimet](11-alerts.png)

Skeda **Sinjalizime** mbledh ngjarjet që meritojnë vëmendje.

1. **Lloji** i sinjalizimit:
   - *destinacion* i ri jo i besuar, *vend i ri*, *portë e pazakontë*;
   - *reputacion* (gjurmues ose malware), *Tor / VPN*, *DNS i enkriptuar*;
   - *pa nënshkrim* — një program pa nënshkrim dixhital lidhet me internetin;
   - *nënshkrim i pavlefshëm* — skedari është ndryshuar ose certifikata nuk është e besueshme;
   - *program sistemi* — PowerShell, rundll32, mshta, certutil e të ngjashme dalin në rrjet; më e rëndë nëse i nisi një dokument (Word, Excel, një lexues PDF);
   - *hyrëse* — dikush nga interneti lidhet me një program që dëgjon në PC;
   - *lidhje periodike* — një program kontakton të njëjtin destinacion në intervale të rregullta, siç bëjnë malware që "telefonojnë në shtëpi" (por edhe telemetria dhe përditësimet).
2. **Detaji** — shpjegimi: për shembull kush e nisi programin, rreshti i tij i komandës, sa shpesh përsëritet lidhja.
3. **Zbraz** fshin listën.

## 14. Portat

![Portat](12-ports.png)

Skeda **Portat** liston programet që **dëgjojnë** në PC, pra që pranojnë lidhje nga jashtë, dhe lidhjet hyrëse.

1. **Ekspozimi:** *të gjitha ndërfaqet* (e verdhë: e arritshme nga rrjeti), *vetëm ky PC* (127.0.0.1) ose një adresë e vetme.
2. **Hyrëse** — sa lidhje kanë mbërritur në atë portë. Portat me lidhje nga interneti janë të kuqe.
3. **Nga** — adresat që u lidhën.

Klik mbi një rresht për detajet (kush e nisi programin, rreshti i komandës, adresat); klik i dyfishtë për profilin e programit.

## 15. Profili i programit

Klik i dyfishtë mbi një program (në listën e hartës, në graf ose në tabelën e portave) hap profilin e tij: ikona, emri, versioni, kompania, destinacionet me trafikun e tyre.

![Profili i programit](13-profile.png)

1. **Programi:** përshkrimi, produkti, kompania, versioni, PID, shtegu i skedarit (i verdhë nëse është jashtë Windows), **nënshkrimi dixhital** (kush e nënshkroi, ose *mungon* ose *i pavlefshëm*), **shërbimi** për svchost dhe, për çdo proces, **kush e nisi** dhe **rreshti i komandës**.
2. **VirusTotal** llogarit gjurmën SHA-256 të skedarit dhe e kërkon në VirusTotal (dërgohet vetëm gjurma, kurrë skedari): sa motorë e shënojnë si dashakeq. Kërkon çelësin te Cilësimet; pa të, faqja e VirusTotal hapet në shfletues.
3. **⤳ Traceroute** gjurmon rrugën drejt destinacioneve të programit (shih [kapitullin 16](#16-traceroute)).
4. **⛔ Blloko në murin mbrojtës** krijon një rregull të Windows që bllokon gjithë trafikun dalës të programit (për svchost vetëm atë shërbim). Pas një konfirmimi; butoni bëhet **✓ Zhblloko**. Rregulli quhet "PCSnex - …" dhe hiqet edhe nga Cilësimet.

**Hap dosjen** hap dosjen e skedarit. Mund të bllokohet edhe një destinacion: zgjidheni dhe shtypni **⛔** në panelin Detajet (IP-të e tij bllokohen për të gjitha programet). Pa të drejta administratori Windows kërkon konfirmim për çdo ndryshim të murit mbrojtës.

## 16. Traceroute

Traceroute tregon zinxhirin e ruterëve midis PC-së dhe destinacionit. Zgjidhni një program (nyje e grafit, profil) ose një destinacion dhe shtypni **⤳ Trace**: PCSnex gjurmon deri në 12 destinacione të programit, rreth 2 sekonda secili, pa të drejta administratori.

![Dritarja e traceroute](14-trace-window.png)

1. **Ecuria:** sa destinacione kanë përfunduar dhe cilat janë në ecuri.
2. **Tabela** për çdo destinacion: hop, IP, ms, operatori (ASN), vendi dhe emri. **\*** = ruteri nuk përgjigjet (ndodh shpesh); destinacioni i arritur është i gjelbër.
3. **Hiqe nga harta dhe grafi** fshin të gjithë zinxhirët. **Mbyll** mbyll dritaren.

Gjurmimet mblidhen: një i ri shton destinacionet e veta pa hequr të mëparshmet.

![Traceroute në graf](15-trace-graph.png)

1. **⤳ Trace** në panelin Detajet. Në graf ruterët shfaqen si nyje portokalli në vijën organizatë → destinacion; ata të përbashkët për disa destinacione janë një nyje e vetme, kështu shihet ku ndahen rrugët. Ruterët që nuk përgjigjen nuk vizatohen; ata lokalë vetëm me opsionin *Adresat lokale në graf dhe hartë*.

![Traceroute në hartë](16-trace-map.png)

1. Kur gjurmimi përfundon, me dritaren të hapur, në hartë mbeten vetëm rrugët, me ngjyrë **cian**: vizatohen një hop në një kohë me numrat e tyre, një destinacion pas tjetrit. Në mbërritje shfaqet *destinacioni u arrit* (ose *destinacioni nuk përgjigjet*); pas 3 sekondash rruga fillon nga e para. Kur mbyllni dritaren, harta kthehet si ishte.

Pozicionet e ruterëve vijnë nga baza e qyteteve dhe për ruterët e operatorëve të mëdhenj shpesh janë të pasakta: zinxhiri mund të bëjë zigzag. CDN-të shpesh e bëjnë rrugën të mbarojë pranë jush.

## 17. Sesionet, rishikimi, shënimet dhe raportet

Çdo monitorim, nga Start në Stop, ruhet si **sesion** me të gjitha ngjarjet.

![Sesione](17-sessions.png)

1. **PC dhe sesione** — sesionet e ruajtura me fillimin, kohëzgjatjen, lidhjet, jo të besuarat dhe kolonën **Replay**. Zgjidhni një për përmbledhjen djathtas.
2. **Krahaso** — zgjidhni dy sesione me **Ctrl+klik**: destinacionet e përbashkëta, të reja dhe të zhdukura, programet e reja, organizatat e reja dhe vendet e reja.
3. **▶ Rishiko** — me monitorimin të ndalur, të gjitha pamjet e riprodhojnë sesionin si drejtpërdrejt. Shiriti poshtë ka luaj dhe pushim, shpejtësitë **1x, 10x, 60x**, rrëshqitësin e kohës me shënimet dhe **■ Dil nga riprodhimi**.
4. **Raport** — raporti HTML i sesionit, i hapur në shfletues.
5. **PDF** — i njëjti raport i ruajtur drejtpërdrejt si PDF dhe i hapur.

**Hap** ngarkon një sesion nga skedari, **Fshi** fshin ato të zgjedhura (nuk mund të zhbëhet), **Hap dosjen** hap dosjen e sesioneve.

**Shënimet:** ndërsa punon monitorimi shtypni **🔖 Shënim**, shkruani një shënim (për shembull "hapa programin X") dhe shtypni **Ruaj shënimin**. Shënimi ruhet me orën dhe një pamje të ekranit të PC-së.

## 18. Eksporti i të dhënave dhe Pastro gjithçka

- **Eksporto CSV · JSON · pcapng** i ruan lidhjet në tre formate: CSV (fletë llogaritëse), JSON dhe pcapng (hapet në Wireshark, vetëm metadata). **Hap dosjen e eksportit** hap dosjen.
- **Raport HTML** krijon një skedar HTML të sesionit (atij në ecuri, atij në rishikim ose atij të zgjedhur te Sesione) dhe e hap në shfletues: përmbledhje, PC, hartë, destinacionet jo të besuara sipas rrezikshmërisë me arsyet, të besuarat, trafiku sipas programit dhe vendit, sinjalizimet dhe shënimet me pamje ekrani.
- **⎙ Raport PDF** krijon të njëjtin raport drejtpërdrejt si PDF, me ngjyrat e çelëta të printimit, dhe e hap. Duhet Edge ose Chrome (Windows ka Edge).
- **🗑 Pastro gjithçka** (me monitorimin të ndalur) fshin lidhjet, kërkesat DNS, sinjalizimet, hartën, grafin dhe kronologjinë e sesionit aktual, pas një konfirmimi. Sesionet e ruajtura dhe lista e të besuarave mbeten.

## 19. Panelet e shkëputura

Harta, Grafi, Detajet dhe Aplikacionet në hartë kanë lart djathtas butonin **⧉**: paneli shkëputet në dritaren e vet, që mund ta lëvizni dhe t'ia ndryshoni madhësinë, për shembull në një ekran të dytë, dhe vazhdon të përditësohet. Për ta kthyer në vend shtypni **⇲ Ngjite përsëri**, mbyllni dritaren ose shtypni **Ngjite përsëri** në skedën bosh.

## 20. Info dhe licenca

Klik mbi **Info dhe licenca** në shiritin e poshtëm: versioni, autori, licenca, të dhënat dhe përbërësit e palëve të treta me licencat e tyre dhe, me **Kushtet e përdorimit**, kushtet për t'i rilexuar. PCSnex është softuer i lirë, pa asnjë garanci.

![Info dhe licenca](20-about.png)

## 21. Probleme të shpeshta

| Mesazhi | Çfarë të bëni |
|---|---|
| Pa të drejta administratori… | Shtypni **🛡 Rinis si administrator** për trafikun për lidhje, UDP-në dhe kërkesat DNS të çdo programi. |
| Trafiku mbetet 0 B | PCSnex duhet të punojë si administrator. |
| Mungon baza e qyteteve | Cilësimet › Baza e qyteteve të IP-ve › Shkarko / përditëso. |
| Vendosni vendndodhjen | Shtypni **⌖** në hartë ose Cilësimet › **Nga Windows (Wi-Fi/GPS)**. Nëse Windows e refuzon pozicionin: Cilësimet › Privatësia dhe siguria › Vendndodhja, aktivizoni shërbimet e vendndodhjes dhe qasjen për aplikacionet e desktopit. |
| Në traceroute pothuajse çdo hop është "*" | Shumë ruterë nuk përgjigjen ose kufizojnë përgjigjet: varet nga rrjeti, jo nga programi. Provoni më vonë. |
| Bllokimi në murin mbrojtës nuk nis | Konfirmoni kërkesën e Windows (UAC); si administrator nuk kërkohet. |
| PDF nuk u krijua | Duhet Edge ose Chrome; përndryshe hapni raportin HTML dhe përdorni *Printo › Ruaj si PDF*. |
