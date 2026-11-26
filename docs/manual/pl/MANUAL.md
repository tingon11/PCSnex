# PCSnex — Podręcznik użytkownika

PCSnex pokazuje na żywo, z jakimi serwerami łączy się ten komputer: który program, jaka domena, jaki adres IP, w jakim kraju, z jakim ruchem. Połączenia są pogrupowane według programu (Chrome, Edge, OneDrive, usługi Windows…). Odczytywane są tylko metadane połączeń: treść ruchu nie jest przechwytywana ani odszyfrowywana.

Pomarańczowe numery na obrazkach odpowiadają numerowanym listom w tekście.

## Spis treści

1. [Zanim zaczniesz](#1-zanim-zaczniesz)
2. [Pierwsze uruchomienie: język i warunki użytkowania](#2-pierwsze-uruchomienie-język-i-warunki-użytkowania)
3. [Ustawienia](#3-ustawienia)
4. [Okno główne](#4-okno-główne)
5. [Uruchamianie i zatrzymywanie monitora](#5-uruchamianie-i-zatrzymywanie-monitora)
6. [Niezaufane i Zaufane](#6-niezaufane-i-zaufane)
7. [Skala zagrożenia](#7-skala-zagrożenia)
8. [Szczegóły i Szczegóły IP](#8-szczegóły-i-szczegóły-ip)
9. [Mapa](#9-mapa)
10. [Graf](#10-graf)
11. [Oś czasu](#11-oś-czasu)
12. [DNS](#12-dns)
13. [Alerty](#13-alerty)
14. [Porty](#14-porty)
15. [Profil programu](#15-profil-programu)
16. [Traceroute](#16-traceroute)
17. [Sesje, odtwarzanie, zakładki i raporty](#17-sesje-odtwarzanie-zakładki-i-raporty)
18. [Eksport danych i Wyczyść wszystko](#18-eksport-danych-i-wyczyść-wszystko)
19. [Odłączone panele](#19-odłączone-panele)
20. [Informacje i licencje](#20-informacje-i-licencje)
21. [Częste problemy](#21-częste-problemy)

---

## 1. Zanim zaczniesz

Potrzebny jest komputer z Windows 10 lub 11. PCSnex nie instaluje niczego w systemie ani żadnych sterowników.

PCSnex działa na dwa sposoby:

- **bez uprawnień administratora** widzi każde połączenie TCP wraz z programem, który je otworzył;
- **jako administrator** widzi także **ruch każdego połączenia** (bajty przychodzące i wychodzące), **przepływy UDP** (QUIC, DNS, VoIP, gry…) i **zapytania DNS każdego programu**. Używa do tego Event Tracing for Windows, tylko do odczytu.

Przycisk **🛡 Uruchom ponownie jako administrator** w lewej kolumnie uruchamia program ponownie z uprawnieniami administratora (Windows prosi o potwierdzenie). Gdy PCSnex działa już jako administrator, przycisku nie ma.

## 2. Pierwsze uruchomienie: język i warunki użytkowania

Przy pierwszym uruchomieniu pojawia się okno, którego nie można zamknąć ani przenieść za inne okna.

![Wybór języka](01-language.png)

1. **Wybierz język**: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά lub Shqip. Można go później zmienić w karcie Ustawienia.

![Warunki użytkowania](02-terms.png)

1. **Przeczytaj warunki użytkowania** w wybranym języku.
2. **Akceptuję** staje się aktywny dopiero po przewinięciu tekstu do końca. **Odrzucam** zamyka program.

Akceptacja jest zapisywana: okno wraca tylko wtedy, gdy zmieni się wersja warunków. Warunki można przeczytać ponownie w [Informacje i licencje](#20-informacje-i-licencje).

## 3. Ustawienia

Karta **Ustawienia** zbiera opcje i pobierania. Każde pobieranie zaczyna się dopiero po naciśnięciu przycisku i można je zatrzymać przyciskiem **Przerwij**.

![Ustawienia](18-config.png)

1. **Twoja lokalizacja** — punkt, z którego wychodzą linie na mapie, i kraj używany przez skalę zagrożenia. Najdokładniej działa **⌖ Z Windows (Wi-Fi/GPS)**, które korzysta z usługi lokalizacji Windows (zwykle z dokładnością do 100 m). Przy pierwszym uruchomieniu PCSnex sam o nią prosi. W przeciwnym razie: prawy klik na mapie › **Ustaw tutaj moją pozycję**, pola SZEROKOŚĆ, DŁUGOŚĆ i NAZWA z **Zapisz lokalizację**, albo **Wykryj z mojego publicznego IP** (tylko orientacyjnie).
2. **Baza miast dla IP · DB-IP City Lite** — przypisuje każdy adres IP do jego miasta, aby narysować go na mapie. **Pobierz / aktualizuj** lub **Wybierz plik .mmdb…**.
3. **Mapa wektorowa · poziom miast** — **Pobierz mapę** instaluje szczegółową mapę (wybrzeża, rzeki, granice, nazwy miast); bez niej widać dołączoną wersję podstawową. **Ciemna mapa** zmienia kolory.

Niżej:

- **Organizacje adresów IP · DB-IP ASN Lite** — organizacja zarządzająca każdym adresem IP (Google, Microsoft, nieznany hosting…). To podstawa Grafu i kolumny Org / ASN.
- **Listy reputacji** — publiczne listy blokujące trackerów, złośliwego oprogramowania, węzłów wyjściowych **Tor** i wskazówki o dostawcach **VPN**.
- **Szczegóły IP · zakresy chmur** i **usługi z kluczem API** — listy zakresów chmur, zgoda na aktywny kontakt (certyfikat TLS) i opcjonalne klucze do VirusTotal, AbuseIPDB, Shodan i ipinfo.io. Klucz VirusTotal służy też do reputacji programów (zob. [rozdział 15](#15-profil-programu)).

![Ustawienia, część druga](19-config-2.png)

1. **Zapora Windows · reguły PCSnex** — lista reguł utworzonych przyciskiem *Zablokuj w zaporze*. Wszystkie ich nazwy zaczynają się od "PCSnex - " i blokują tylko ruch wychodzący. Zaznacz regułę i naciśnij **Odblokuj zaznaczoną**, aby ją usunąć.
2. **Odblokuj wszystko** usuwa naraz wszystkie reguły utworzone przez PCSnex.
3. **Język · Language** — język interfejsu.
4. **Sprawdź aktualizacje** sprawdza, tylko gdy go naciśniesz, czy jest nowsza wersja, i pokazuje odnośnik. Niczego nie pobiera.

## 4. Okno główne

![Okno główne](03-main.png)

1. **▶ Start monitor** uruchamia monitor; gdy działa, ten sam przycisk staje się **■ Stop monitor**. Przy zatrzymanym monitorze pod spodem pojawia się **🗑 Wyczyść wszystko**.
2. **🔖 Zakładka** (tylko przy działającym monitorze) oznacza chwilę sesji notatką (zob. [rozdział 17](#17-sesje-odtwarzanie-zakładki-i-raporty)).
3. **Dane:** **Eksport CSV · JSON · pcapng**, **Raport HTML**, **Raport PDF** i **Otwórz folder eksportu**.
4. **📖 Podręcznik** otwiera ten podręcznik w języku interfejsu. W oknie podręcznika pole wyszukiwania (**Ctrl+F**) wyróżnia wszystkie wystąpienia: **Enter** lub **F3** przechodzi do następnego, **Shift+Enter** do poprzedniego, **Esc** czyści wyszukiwanie.
5. **Opcje:** **Ukryj zapytania DNS** (usuwa wiersze, które są tylko zapytaniami DNS), **Adresy lokalne na grafie i mapie** (pokazuje lub ukrywa sieć domową i lokalne routery traceroute; tabele zawsze pokazują wszystko), **Odwrotny DNS adresów IP** (szuka nazwy dla adresów IP bez nazwy), **Wstrzymaj widok** (zamraża listy, aby spokojnie je przeczytać).
6. **Stan:** kontrolki PC, ADMIN, DNS, BYTES i STREAM mówią, co monitor widzi: na przykład *ETW: ruch i UDP* jako administrator, *wymaga administratora* bez uprawnień.
7. **Liczniki:** Połączenia, Miejsca docelowe, Niezaufane, Zaufane, Ruch na sekundę.
8. **Karty:** Ustawienia, Niezaufane, Zaufane, Mapa, Graf, Oś czasu, DNS, Alerty, Porty, Sesje. Liczba obok nazwy liczy elementy.
9. **Filtruj domenę, IP lub aplikację** (**Ctrl+F**) i menu **SORTUJ**.
10. **Szczegóły** zaznaczonego wiersza, z przyciskami **⛔** (zablokuj w zaporze), **⤳ Trace** (traceroute) i **Szczegóły IP**.
11. **Dziennik** z komunikatami programu i najważniejszymi alertami.

W lewym górnym rogu jest nazwa komputera; dolny pasek pokazuje komunikat stanu, system operacyjny, **F5 odśwież stan** i odnośnik **Informacje i licencje**.

## 5. Uruchamianie i zatrzymywanie monitora

1. Naciśnij **▶ Start monitor**. Połączenia od razu pojawiają się na listach, pogrupowane według miejsca docelowego, wraz z programem, który je otworzył.
2. Używaj komputera jak zwykle: każdy program łączący się z internetem pojawia się ze swoimi miejscami docelowymi.
3. Naciśnij **■ Stop monitor**, aby zakończyć. Sesja zostaje zapisana w karcie [Sesje](#17-sesje-odtwarzanie-zakładki-i-raporty).

Nazwa programu to nazwa pliku wykonywalnego (chrome.exe, onedrive.exe…). Usługi Windows, które wszystkie działają w *svchost.exe*, pojawiają się z prawdziwą nazwą usługi: na przykład *Klient DNS* lub *Windows Update*.

## 6. Niezaufane i Zaufane

Każde miejsce docelowe (domena albo adres IP, gdy nazwa jest nieznana) jest na jednej z dwóch list: **Niezaufane** (każde nowe miejsce docelowe zaczyna tutaj) i **Zaufane** (te, które oznaczyłeś jako zaufane).

![Niezaufane miejsca docelowe](04-untrusted.png)

1. **✓ TRUST** w pierwszej kolumnie przenosi miejsce docelowe do zaufanych.
2. **Kolor** wiersza to poziom zagrożenia (zob. [rozdział 7](#7-skala-zagrożenia)); kropka ● oznacza, że są jeszcze otwarte połączenia.
3. **Org / ASN** — organizacja zarządzająca adresem IP.
4. **Rep.** — znacznik z list reputacji: *tracker*, *malware*, *tor* lub *vpn*.

Pozostałe kolumny: rozwiązane IP, Porty, Aplikacja, Conn (liczba połączeń), Ruch, Pierwsze i Ostatnie (godziny). Klik w tytuł kolumny sortuje A-Z, kolejny klik Z-A.

![Zaufane miejsca docelowe](05-trusted.png)

1. **✕ UNTRUST** przenosi miejsce docelowe z powrotem do niezaufanych.
2. **✕ Cofnij zaufanie wszystkim** przenosi wszystkie z powrotem, po potwierdzeniu. Nie można tego cofnąć.

Lista zaufanych jest zapisywana i obowiązuje także w następnych sesjach.

## 7. Skala zagrożenia

Na liście Niezaufane każdy wiersz ma kolor, który pokazuje, jak podejrzane jest miejsce docelowe. PCSnex dodaje punkty za każdy sygnał:

| Sygnał | Punkty |
|---|---|
| tylko IP, bez nazwy | +1 |
| nieznana organizacja (IP nie ma w bazie ASN) | +1 |
| kraj inny niż twój | +1 |
| szyfrowany DNS (DoH/DoT) | +1 |
| nietypowy port (nie 80, 443, 53…) | +2 |
| dostawca VPN (orientacyjnie) | +3 |
| tracker / reklama z listy | +4 |
| węzeł wyjściowy Tor | +4 |
| złośliwe oprogramowanie z listy | +5 |

Kolor to suma, do 5: **0 biały · 1 żółty · 2 pomarańczowy · 3 czerwony · 4 fuksja · 5 fioletowy**. W panelu Szczegóły wiersz *zagrożenie* wyjaśnia, które sygnały się złożyły.

## 8. Szczegóły i Szczegóły IP

Zaznacz wiersz: panel **Szczegóły** pokazuje, czy miejsce docelowe jest zaufane, jego połączenia (i ile jest jeszcze otwartych), protokoły, porty, adresy IP ze źródłem nazwy, poziom zagrożenia i ostatnie połączenia z ich programem.

Przycisk **Szczegóły IP** otwiera okno ze wszystkim, co można wiedzieć o adresie IP:

![Szczegóły IP](06-ip-detail.png)

1. Wyniki, sekcja po sekcji: domeny widziane na tym IP, PTR (odwrotny DNS), zakresy chmur, RDAP / WHOIS (blok, kraj, właściciel, abuse), certyfikat TLS (tylko przy dozwolonym **kontakcie aktywnym**) i usługi z kluczem API ustawione w Ustawieniach.
2. **Zapisz szczegóły** zapisuje wynik w pliku JSON i w pliku tekstowym.

PTR, domeny, zakresy chmur i RDAP są pasywne: bez kontaktu z adresem IP. Certyfikat TLS to natomiast kontakt aktywny: komputer łączy się z IP.

## 9. Mapa

![Mapa](07-map.png)

Komputer jest narysowany w twojej lokalizacji; stamtąd wychodzi linia do miasta każdego miejsca docelowego: **zielona**, jeśli jest zaufane, w kolorze zagrożenia, jeśli nie. Grubość rośnie z liczbą bajtów na sekundę; kolorowe kropki płynące do miejsca docelowego to ruch wychodzący, białe to ruch przychodzący.

1. **Legenda:** ile linii zaufanych i niezaufanych, skala zagrożenia i całkowity ruch.
2. **+ / −** powiększenie (także **kółkiem myszy**). **Przeciągnij**, aby przesunąć mapę, **dwuklik**, aby przybliżyć.
3. **⌖** pyta Windows o bieżącą pozycję i przesuwa tam mapę. **⌂** wraca do komputera, **◯** pokazuje cały świat.
4. **◐** koloruje kraje według wymienionego ruchu (jaśniej = więcej bajtów).
5. **Wszystkie / Zaufane / Niezaufane** — które linie pokazać.
6. **✦ Tylko nowe połączenia** — od tej chwili pokazuje tylko połączenia, które powstaną później; naciśnij ponownie, aby wrócić do wszystkich.
7. **Aplikacje na mapie** — zaznacz programy do pokazania, z **Pokaż wszystkie** i **Ukryj wszystkie**. Dwuklik na programie otwiera jego [profil](#15-profil-programu).

Klik na linii lub punkcie: szczegóły miejsca docelowego. Z daleka bliskie miejsca docelowe są zgrupowane w kulce z liczbą adresów IP: klik, aby tam przybliżyć. **Prawy klik** › **Ustaw tutaj moją pozycję**. **⧉** odłącza mapę do osobnego okna.

## 10. Graf

![Graf](08-graph.png)

Graf pokazuje, kto z kim rozmawia: **komputer → program → organizacja (ASN) → miejsce docelowe**.

1. W lewym górnym rogu: ile programów, organizacji i miejsc docelowych oraz jak używać grafu.
2. **Układ:** **Hierarchiczny** (domyślny, z góry na dół), **Organiczny**, **Kołowy**, **Siatka**; **Zmniejsz przecięcia** szuka układu z najmniejszą liczbą przecinających się linii.
3. **⧉** odłącza graf do osobnego okna; poniżej są **+ / −**, **⌂** (dopasuj do okna) i **⟳** (rozmieść ponownie).

**Klik** na węźle wyróżnia go razem z sąsiadami. **Dwuklik** na programie lub organizacji zwija lub rozwija gałąź; dwuklik na programie otwiera jego profil. **Przeciągaj** węzły, aby je ułożyć. Po połączeniach płyną impulsy ruchu, jak na mapie. Gdy wykonasz [traceroute](#16-traceroute), routery pojawiają się jako pomarańczowe węzły na linii miejsca docelowego.

## 11. Oś czasu

![Oś czasu](09-timeline.png)

Oś czasu pokazuje bajty na sekundę każdego programu w czasie: nad osią ruch przychodzący (↓), pod nią wychodzący (↑). Od razu widać, który program rozmawia w tle, a który pobiera. Wybierz okno czasu (**2, 5, 15 lub 30 min**); klik w pozycję legendy ukrywa ją lub pokazuje; najedź myszą na wykres, aby odczytać wartości. Potrzebny jest ruch na połączenie, czyli PCSnex jako administrator.

## 12. DNS

![Zapytania DNS](10-dns.png)

Karta **DNS** wymienia zapytania DNS z programem, który je wysłał (jako administrator).

1. **Aplikacja** — program, który zapytał o nazwę.
2. **Domena**, typ (A, AAAA, HTTPS…) i **Odpowiedzi** (adresy IP).
3. **Wynik** — OK albo *NXDOMAIN*, gdy nazwa nie istnieje.

Niektóre programy używają **szyfrowanego DNS** (DoH/DoT): ich zapytania nie przechodzą przez DNS Windows i nie pojawiają się tutaj. Gdy PCSnex to zauważy, tworzy alert.

## 13. Alerty

![Alerty](11-alerts.png)

Karta **Alerty** zbiera zdarzenia warte uwagi.

1. **Typ** alertu:
   - nowe niezaufane *miejsce docelowe*, *nowy kraj*, *nietypowy port*;
   - *reputacja* (tracker lub złośliwe oprogramowanie), *Tor / VPN*, *szyfrowany DNS*;
   - *bez podpisu* — program bez podpisu cyfrowego łączy się z internetem;
   - *nieprawidłowy podpis* — plik został zmieniony albo certyfikat nie jest zaufany;
   - *program systemowy* — PowerShell, rundll32, mshta, certutil i podobne łączą się z siecią; poważniej, jeśli uruchomił je dokument (Word, Excel, czytnik PDF);
   - *przychodzące* — ktoś z internetu łączy się z programem nasłuchującym na komputerze;
   - *połączenie okresowe* — program kontaktuje to samo miejsce docelowe w regularnych odstępach, tak jak złośliwe oprogramowanie „dzwoniące do domu” (ale też telemetria i aktualizacje).
2. **Szczegóły** — wyjaśnienie: na przykład kto uruchomił program, jego wiersz poleceń, jak często powtarza się połączenie.
3. **Wyczyść** opróżnia listę.

## 14. Porty

![Porty](12-ports.png)

Karta **Porty** wymienia programy **nasłuchujące** na komputerze, czyli przyjmujące połączenia z zewnątrz, oraz połączenia przychodzące.

1. **Ekspozycja:** *wszystkie interfejsy* (na żółto: osiągalne z sieci), *tylko ten komputer* (127.0.0.1) albo jeden adres.
2. **Przychodzące** — ile połączeń przyszło na ten port. Porty z połączeniami z internetu są czerwone.
3. **Od** — adresy, które się połączyły.

Klik na wierszu pokazuje szczegóły (kto uruchomił program, wiersz poleceń, adresy); dwuklik otwiera profil programu.

## 15. Profil programu

Dwuklik na programie (na liście mapy, w grafie lub w tabeli portów) otwiera jego profil: ikonę, nazwę, wersję, firmę, miejsca docelowe z ich ruchem.

![Profil programu](13-profile.png)

1. **Program:** opis, produkt, firma, wersja, PID, ścieżka pliku (na żółto, jeśli jest poza Windows), **podpis cyfrowy** (kto podpisał albo *brak* lub *nieprawidłowy*), **usługa** w przypadku svchost oraz dla każdego procesu **kto go uruchomił** i **wiersz poleceń**.
2. **VirusTotal** oblicza skrót SHA-256 pliku i szuka go w VirusTotal (wysyłany jest tylko skrót, nigdy plik): ile silników oznacza go jako złośliwy. Potrzebny jest klucz w Ustawieniach; bez niego strona VirusTotal otwiera się w przeglądarce.
3. **⤳ Traceroute** śledzi drogę do miejsc docelowych programu (zob. [rozdział 16](#16-traceroute)).
4. **⛔ Zablokuj w zaporze** tworzy regułę Windows blokującą cały ruch wychodzący programu (w svchost tylko tę usługę). Po potwierdzeniu; przycisk staje się **✓ Odblokuj**. Reguła nazywa się "PCSnex - …" i można ją usunąć także w Ustawieniach.

**Otwórz folder** otwiera folder pliku. Zablokować można też miejsce docelowe: zaznacz je i naciśnij **⛔** w panelu Szczegóły (jego adresy IP są blokowane dla wszystkich programów). Bez uprawnień administratora Windows prosi o potwierdzenie każdej zmiany zapory.

## 16. Traceroute

Traceroute pokazuje łańcuch routerów między komputerem a miejscem docelowym. Zaznacz program (węzeł grafu, profil) lub miejsce docelowe i naciśnij **⤳ Trace**: PCSnex śledzi do 12 miejsc docelowych programu, każde około 2 sekund, bez uprawnień administratora.

![Okno traceroute](14-trace-window.png)

1. **Postęp:** ile miejsc docelowych jest gotowych, a które są w toku.
2. **Tabela** dla każdego miejsca docelowego: hop, IP, ms, operator (ASN), miejsce i nazwa. **\*** = router nie odpowiada (to częste); osiągnięte miejsce docelowe jest zielone.
3. **Usuń z mapy i grafu** usuwa wszystkie łańcuchy. **Zamknij** zamyka okno.

Śledzenia się sumują: nowe dodaje swoje miejsca docelowe bez usuwania poprzednich.

![Traceroute na grafie](15-trace-graph.png)

1. **⤳ Trace** w panelu Szczegóły. Na grafie routery pojawiają się jako pomarańczowe węzły na linii organizacja → miejsce docelowe; routery wspólne dla kilku miejsc docelowych są jednym węzłem, więc widać, gdzie drogi się rozchodzą. Routery, które nie odpowiadają, nie są rysowane; lokalne tylko z opcją *Adresy lokalne na grafie i mapie*.

![Traceroute na mapie](16-trace-map.png)

1. Po zakończeniu śledzenia, przy otwartym oknie, na mapie zostają tylko drogi, w kolorze **cyjan**: rysują się hop po hopie z numerami, jedno miejsce docelowe po drugim. Na końcu pojawia się *miejsce docelowe osiągnięte* (lub *miejsce docelowe nie odpowiada*); po 3 sekundach droga zaczyna się od nowa. Po zamknięciu okna mapa wraca do poprzedniego stanu.

Pozycje routerów pochodzą z bazy miast i dla routerów dużych operatorów są często niedokładne: łańcuch może iść zygzakiem. Sieci CDN często sprawiają, że droga kończy się blisko ciebie.

## 17. Sesje, odtwarzanie, zakładki i raporty

Każde monitorowanie, od Start do Stop, jest zapisywane jako **sesja** ze wszystkimi zdarzeniami.

![Sesje](17-sessions.png)

1. **Komputery i sesje** — zapisane sesje z początkiem, czasem trwania, połączeniami, niezaufanymi i kolumną **Replay**. Zaznacz jedną, aby zobaczyć podsumowanie po prawej.
2. **Porównaj** — zaznacz dwie sesje z **Ctrl+klik**: wspólne, nowe i zniknięte miejsca docelowe, nowe programy, nowe organizacje i nowe kraje.
3. **▶ Odtwórz** — przy zatrzymanym monitorze wszystkie widoki odtwarzają sesję jak na żywo. Pasek na dole ma odtwarzanie i pauzę, prędkości **1x, 10x, 60x**, suwak czasu z zakładkami i **■ Zakończ odtwarzanie**.
4. **Raport** — raport HTML sesji, otwarty w przeglądarce.
5. **PDF** — ten sam raport zapisany bezpośrednio jako PDF i otwarty.

**Otwórz** wczytuje sesję z pliku, **Usuń** kasuje zaznaczone (nie można tego cofnąć), **Otwórz folder** otwiera folder sesji.

**Zakładki:** gdy monitor działa, naciśnij **🔖 Zakładka**, napisz notatkę (na przykład „otworzyłem program X”) i naciśnij **Zapisz zakładkę**. Zakładka jest zapisywana z godziną i zrzutem ekranu komputera.

## 18. Eksport danych i Wyczyść wszystko

- **Eksport CSV · JSON · pcapng** zapisuje połączenia w trzech formatach: CSV (arkusze kalkulacyjne), JSON i pcapng (otwiera się w Wiresharku, tylko metadane). **Otwórz folder eksportu** otwiera folder.
- **Raport HTML** tworzy plik HTML sesji (bieżącej, odtwarzanej lub wybranej w Sesjach) i otwiera go w przeglądarce: podsumowanie, komputer, mapa, niezaufane miejsca docelowe według zagrożenia z powodami, zaufane, ruch według programu i kraju, alerty i zakładki ze zrzutami ekranu.
- **⎙ Raport PDF** tworzy ten sam raport bezpośrednio jako PDF, w jasnych kolorach wydruku, i go otwiera. Potrzebny jest Edge lub Chrome (Windows ma Edge).
- **🗑 Wyczyść wszystko** (przy zatrzymanym monitorze) usuwa połączenia, zapytania DNS, alerty, mapę, graf i oś czasu bieżącej sesji, po potwierdzeniu. Zapisane sesje i lista zaufanych pozostają.

## 19. Odłączone panele

Mapa, Graf, Szczegóły i Aplikacje na mapie mają w prawym górnym rogu przycisk **⧉**: panel odłącza się do własnego okna, które można przesuwać i zmieniać jego rozmiar, na przykład na drugim monitorze, i nadal się aktualizuje. Aby przywrócić go na miejsce, naciśnij **⇲ Przypnij z powrotem**, zamknij okno albo naciśnij **Przypnij z powrotem** w pustej karcie.

## 20. Informacje i licencje

Klik na **Informacje i licencje** na dolnym pasku: wersja, autor, licencja, dane i komponenty innych firm z ich licencjami oraz, z przyciskiem **Warunki użytkowania**, warunki do ponownego przeczytania. PCSnex to wolne oprogramowanie, bez żadnej gwarancji.

![Informacje i licencje](20-about.png)

## 21. Częste problemy

| Komunikat | Co zrobić |
|---|---|
| Bez uprawnień administratora… | Naciśnij **🛡 Uruchom ponownie jako administrator**, aby mieć ruch na połączenie, UDP i zapytania DNS każdego programu. |
| Ruch pozostaje na 0 B | PCSnex musi działać jako administrator. |
| Brak bazy miast | Ustawienia › Baza miast dla IP › Pobierz / aktualizuj. |
| Ustaw swoją lokalizację | Naciśnij **⌖** na mapie lub Ustawienia › **Z Windows (Wi-Fi/GPS)**. Jeśli Windows odmawia lokalizacji: Ustawienia › Prywatność i zabezpieczenia › Lokalizacja, włącz usługi lokalizacji i dostęp dla aplikacji klasycznych. |
| W traceroute prawie każdy hop to „*” | Wiele routerów nie odpowiada lub ogranicza odpowiedzi: to zależy od sieci, nie od programu. Spróbuj później. |
| Blokowanie w zaporze nie startuje | Potwierdź prośbę Windows (UAC); jako administrator nie jest wyświetlana. |
| Nie utworzono pliku PDF | Potrzebny jest Edge lub Chrome; w przeciwnym razie otwórz raport HTML i użyj *Drukuj › Zapisz jako PDF*. |
