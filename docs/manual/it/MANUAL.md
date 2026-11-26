# PCSnex — Manuale utente

PCSnex mostra, in tempo reale, verso quali server si collega questo PC: quale programma, quale dominio, quale IP, in che paese, con quanto traffico. Le connessioni sono raggruppate per programma (Chrome, Edge, OneDrive, i servizi di Windows…). Si leggono solo i metadati delle connessioni: il contenuto del traffico non viene catturato né decifrato.

I numeri arancioni sulle immagini corrispondono agli elenchi numerati del testo.

## Indice

1. [Prima di iniziare](#1-prima-di-iniziare)
2. [Primo avvio: lingua e termini d'uso](#2-primo-avvio-lingua-e-termini-duso)
3. [Config](#3-config)
4. [La finestra principale](#4-la-finestra-principale)
5. [Avviare e fermare il monitor](#5-avviare-e-fermare-il-monitor)
6. [Untrusted e Trusted](#6-untrusted-e-trusted)
7. [La scala di pericolosità](#7-la-scala-di-pericolosità)
8. [Dettagli e Dettaglio IP](#8-dettagli-e-dettaglio-ip)
9. [Mappa](#9-mappa)
10. [Grafo](#10-grafo)
11. [Timeline](#11-timeline)
12. [DNS](#12-dns)
13. [Alert](#13-alert)
14. [Porte](#14-porte)
15. [Profilo del programma](#15-profilo-del-programma)
16. [Traceroute](#16-traceroute)
17. [Sessioni, replay, segnalibri e report](#17-sessioni-replay-segnalibri-e-report)
18. [Esportare i dati e Pulisci tutto](#18-esportare-i-dati-e-pulisci-tutto)
19. [Pannelli staccati](#19-pannelli-staccati)
20. [Info e licenze](#20-info-e-licenze)
21. [Problemi frequenti](#21-problemi-frequenti)

---

## 1. Prima di iniziare

Ti serve un PC con Windows 10 o 11. PCSnex non installa nulla nel sistema e non installa driver.

PCSnex funziona in due modi:

- **senza diritti di amministratore** vede tutte le connessioni TCP con il programma che le ha aperte;
- **come amministratore** vede anche il **traffico di ogni connessione** (byte in entrata e in uscita), i **flussi UDP** (QUIC, DNS, VoIP, giochi…) e le **query DNS di ogni programma**. Per questo usa Event Tracing for Windows, in sola lettura.

Il pulsante **🛡 Riavvia come amministratore** nella colonna sinistra rilancia il programma con i diritti di amministratore (Windows chiede la conferma). Quando PCSnex è già amministratore il pulsante non compare.

## 2. Primo avvio: lingua e termini d'uso

Alla prima apertura compare una finestra che non si può chiudere né spostare dietro alle altre.

![Scelta della lingua](01-language.png)

1. **Scegli la lingua** tra italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά e Shqip. Si può cambiare più tardi nel tab Config.

![Termini d'uso](02-terms.png)

1. **Leggi i termini d'uso** nella lingua scelta.
2. **Accetto** si attiva solo dopo aver fatto scorrere il testo fino in fondo. **Rifiuto** chiude il programma.

L'accettazione viene salvata: la finestra ricompare solo se i termini cambiano versione. I termini si rileggono da [Info e licenze](#20-info-e-licenze).

## 3. Config

Il tab **Config** raccoglie le impostazioni e i download. Ogni download parte solo quando premi il pulsante e si può fermare con **Interrompi**.

![Config](18-config.png)

1. **La tua posizione** — il punto da cui partono le linee sulla mappa e il paese usato dalla scala di pericolosità. Il modo più preciso è **⌖ Da Windows (Wi-Fi/GPS)**, che usa il servizio di localizzazione di Windows (di solito entro 100 m). Al primo avvio PCSnex la chiede da solo. In alternativa: clic destro sulla mappa › **Imposta qui la mia posizione**, i campi LATITUDINE, LONGITUDINE e NOME con **Salva posizione**, oppure **Rileva dal mio IP pubblico** (solo indicativo).
2. **Database città degli IP · DB-IP City Lite** — associa ogni IP alla sua città per disegnarlo sulla mappa. **Scarica / aggiorna**, oppure **Scegli file .mmdb…**.
3. **Mappa vettoriale · livello città** — **Scarica mappa** installa la mappa dettagliata (coste, fiumi, confini, nomi delle città); senza, si vede la versione base inclusa. **Mappa scura** cambia i colori.

Più in basso:

- **Organizzazioni degli IP · DB-IP ASN Lite** — l'organizzazione che gestisce ogni IP (Google, Microsoft, un hoster sconosciuto…). È la base del Grafo e della colonna Org / ASN.
- **Liste di reputazione · tracker e malware** — blocklist pubbliche di tracker, malware, nodi di uscita **Tor** e indicazioni sui provider **VPN**.
- **Dettaglio IP · range cloud** e **servizi con chiave API** — liste dei range cloud, permesso al contatto attivo (certificato TLS) e chiavi facoltative per VirusTotal, AbuseIPDB, Shodan e ipinfo.io. La chiave di VirusTotal serve anche per la reputazione dei programmi (vedi [capitolo 15](#15-profilo-del-programma)).

![Config, seconda parte](19-config-2.png)

1. **Firewall di Windows · regole PCSnex** — l'elenco delle regole create con *Blocca nel firewall*. Hanno tutte il nome che comincia con "PCSnex - " e bloccano solo il traffico in uscita. Seleziona una regola e premi **Sblocca selezionata** per toglierla.
2. **Sblocca tutto** toglie in un colpo tutte le regole create da PCSnex.
3. **Lingua · Language** — la lingua dell'interfaccia.
4. **Controlla aggiornamenti** verifica, solo quando lo premi, se c'è una versione più nuova e mostra il collegamento. Non scarica niente.

## 4. La finestra principale

![Finestra principale](03-main.png)

1. **▶ Start monitor** avvia il monitor; a monitor attivo lo stesso pulsante diventa **■ Stop monitor**. A monitor fermo, sotto compare **🗑 Pulisci tutto**.
2. **🔖 Segnalibro** (solo a monitor attivo) segna un momento della sessione con una nota (vedi [capitolo 17](#17-sessioni-replay-segnalibri-e-report)).
3. **Dati:** **Esporta CSV · JSON · pcapng**, **Report HTML**, **Report PDF** e **Apri cartella export**.
4. **📖 Manuale** apre questo manuale nella lingua dell'interfaccia. Nella finestra del manuale la casella di ricerca (**Ctrl+F**) evidenzia tutte le occorrenze: **Invio** o **F3** passa alla successiva, **Maiusc+Invio** alla precedente, **Esc** svuota la ricerca.
5. **Opzioni:** **Nascondi query DNS** (toglie dalle liste le righe che sono solo query DNS), **Indirizzi locali su grafo e mappa** (mostra o nasconde la rete di casa e i router locali dei traceroute; le tabelle mostrano sempre tutto), **Reverse DNS degli IP** (cerca un nome per gli IP che non ne hanno uno), **Pausa vista** (congela le liste per leggerle con calma).
6. **Stato:** le spie PC, ADMIN, DNS, BYTES e STREAM dicono cosa il monitor riesce a vedere: per esempio *ETW: traffico e UDP* da amministratore, *serve amministratore* senza.
7. **Contatori:** Connessioni, Destinazioni, Non fidate, Fidate, Traffico al secondo.
8. **Tab:** Config, Untrusted, Trusted, Mappa, Grafo, Timeline, DNS, Alert, Porte, Sessioni. Il numero accanto al nome conta gli elementi.
9. **Filtra dominio, IP o app** (**Ctrl+F**) e il menu **ORDINA** (ultima vista, n. connessioni, prima vista, destinazione, traffico).
10. **Dettagli** della riga selezionata, con i pulsanti **⛔** (blocca nel firewall), **⤳ Trace** (traceroute) e **Dettaglio IP**.
11. **Log** con i messaggi del programma e gli alert più importanti.

In alto a sinistra c'è il nome del PC; nella barra in basso il messaggio di stato, il sistema operativo, **F5 aggiorna stato** e il collegamento **Info e licenze**.

## 5. Avviare e fermare il monitor

1. Premi **▶ Start monitor**. Le connessioni compaiono subito nelle liste, raggruppate per destinazione, con il programma che le ha aperte.
2. Usa il PC come sempre: ogni programma che si collega a internet compare con le sue destinazioni.
3. Premi **■ Stop monitor** per finire. La sessione viene salvata nel tab [Sessioni](#17-sessioni-replay-segnalibri-e-report).

Il nome del programma è quello dell'eseguibile (chrome.exe, onedrive.exe…). I servizi di Windows, che girano tutti dentro *svchost.exe*, compaiono con il nome del servizio vero: per esempio *Client DNS* o *Windows Update*.

## 6. Untrusted e Trusted

Ogni destinazione (un dominio, o un IP quando il nome non è noto) sta in una delle due liste: **Untrusted** (non fidate, ogni nuova destinazione parte da qui) e **Trusted** (quelle che hai segnato come fidate).

![Destinazioni non fidate](04-untrusted.png)

1. **✓ TRUST** nella prima colonna sposta la destinazione tra le fidate.
2. Il **colore** della riga è la pericolosità (vedi [capitolo 7](#7-la-scala-di-pericolosità)); il pallino ● indica che ci sono connessioni ancora aperte.
3. **Org / ASN** — l'organizzazione che gestisce l'IP.
4. **Rep.** — il badge delle liste di reputazione: *tracker*, *malware*, *tor* o *vpn*.

Le altre colonne: IP risolti, Porte, App, Conn (numero di connessioni), Traffico, Prima e Ultima (orari). Clic sul titolo di una colonna per ordinare A-Z, un altro clic per Z-A.

![Destinazioni fidate](05-trusted.png)

1. **✕ UNTRUST** riporta la destinazione tra le non fidate.
2. **✕ Untrust tutti** le riporta tutte, dopo una conferma. Non si può annullare.

L'elenco delle fidate viene salvato e vale anche per le sessioni successive.

## 7. La scala di pericolosità

Nella lista Untrusted ogni riga ha un colore che indica quanto la destinazione è sospetta. PCSnex somma dei punti per ogni segnale:

| Segnale | Punti |
|---|---|
| solo IP, nessun nome | +1 |
| organizzazione sconosciuta (IP non presente nel database ASN) | +1 |
| paese diverso dal tuo | +1 |
| DNS cifrato (DoH/DoT) | +1 |
| porta insolita (non 80, 443, 53…) | +2 |
| provider VPN (indicativo) | +3 |
| tracker / pubblicità in lista | +4 |
| nodo di uscita Tor | +4 |
| malware in lista | +5 |

Il colore è il totale, fino a 5: **0 bianco · 1 giallo · 2 arancio · 3 rosso · 4 fucsia · 5 viola**. Nel riquadro Dettagli la riga *pericolosità* spiega quali segnali hanno contribuito.

## 8. Dettagli e Dettaglio IP

Seleziona una riga: il riquadro **Dettagli** mostra se la destinazione è fidata, le connessioni (e quante sono ancora aperte), protocolli, porte, gli IP con la fonte del nome, la pericolosità e le ultime connessioni con il programma.

Il pulsante **Dettaglio IP** apre una finestra con tutto ciò che si può sapere sull'IP:

![Dettaglio IP](06-ip-detail.png)

1. I risultati, sezione per sezione: domini visti su questo IP, PTR (reverse DNS), range cloud, RDAP / WHOIS (blocco, paese, titolare, abuse), certificato TLS (solo con il **contatto attivo** permesso) e i servizi con chiave API configurati in Config.
2. **Salva dettaglio** salva il risultato in un file JSON e in uno di testo.

PTR, domini, range cloud e RDAP sono passivi: nessun contatto con l'IP. Il certificato TLS è invece un contatto attivo: il PC si collega all'IP.

## 9. Mappa

![Mappa](07-map.png)

Il PC è disegnato nella tua posizione; da lì parte una linea verso la città di ogni destinazione: **verde** se fidata, colorata secondo la pericolosità se non fidata. Lo spessore cresce con i byte al secondo; i puntini colorati che scorrono verso la destinazione sono il traffico in uscita, quelli bianchi il traffico in entrata.

1. **Legenda:** quante linee fidate e non fidate, la scala di pericolosità e il traffico totale.
2. **+ / −** zoom (anche con la **rotella**). **Trascina** per spostare la mappa, **doppio clic** per avvicinare.
3. **⌖** chiede la posizione attuale a Windows e porta lì la mappa. **⌂** torna sul PC, **◯** mostra il mondo intero.
4. **◐** colora gli stati in base al traffico scambiato (più chiaro = più byte).
5. **Tutte / Fidate / Non fidate** — quali linee mostrare.
6. **✦ Solo connessioni nuove** — da quel momento mostra solo le connessioni che nascono dopo; premi di nuovo per tornare a tutte.
7. **App sulla mappa** — spunta i programmi da mostrare, con **Mostra tutte** e **Nascondi tutte**. Doppio clic su un programma apre il suo [profilo](#15-profilo-del-programma).

Clic su una linea o su un punto: i dettagli della destinazione. Da lontano le destinazioni vicine sono raggruppate in una pallina con il numero di IP: clic per ingrandire lì. **Clic destro** › **Imposta qui la mia posizione**. **⧉** stacca la mappa in una finestra separata.

## 10. Grafo

![Grafo](08-graph.png)

Il grafo mostra chi parla con chi: **PC → programma → organizzazione (ASN) → destinazione**.

1. In alto a sinistra: quanti programmi, organizzazioni e destinazioni, e come usare il grafo.
2. **Layout:** **Gerarchico** (predefinito, dall'alto in basso), **Organico**, **Circolare**, **Griglia**; **Riduci incroci** cerca la disposizione con meno linee incrociate.
3. **⧉** stacca il grafo in una finestra separata; sotto ci sono **+ / −**, **⌂** (adatta alla finestra) e **⟳** (ridispone).

**Clic** su un nodo lo evidenzia insieme ai vicini. **Doppio clic** su un programma o su un'organizzazione richiude o riapre il ramo; doppio clic su un programma apre il suo profilo. **Trascina** i nodi per sistemarli. Sui collegamenti scorrono gli impulsi del traffico come sulla mappa. Quando fai un [traceroute](#16-traceroute), i router compaiono come nodi arancioni sulla linea della destinazione.

## 11. Timeline

![Timeline](09-timeline.png)

La timeline mostra i byte al secondo di ogni programma nel tempo: sopra l'asse il traffico in entrata (↓), sotto quello in uscita (↑). Si vede subito quale programma parla in background e quale scarica. Scegli la finestra di tempo (**2, 5, 15 o 30 min**); clic su una voce della legenda per nasconderla o mostrarla; passa il mouse sul grafico per leggere i valori. Serve il traffico per connessione, cioè PCSnex da amministratore.

## 12. DNS

![Query DNS](10-dns.png)

Il tab **DNS** elenca le query DNS con il programma che le ha fatte (da amministratore).

1. **App** — il programma che ha chiesto il nome.
2. **Dominio**, tipo (A, AAAA, HTTPS…) e **Risposte** (gli IP).
3. **Esito** — OK, oppure *NXDOMAIN* quando il nome non esiste.

Alcuni programmi usano il **DNS cifrato** (DoH/DoT): le loro query non passano dal DNS di Windows e qui non compaiono. Quando PCSnex se ne accorge genera un alert.

## 13. Alert

![Alert](11-alerts.png)

Il tab **Alert** raccoglie gli eventi che meritano attenzione.

1. **Tipo** dell'alert:
   - *nuova destinazione* non fidata, *nuovo paese*, *porta insolita*;
   - *reputazione* (tracker o malware), *Tor / VPN*, *DNS cifrato*;
   - *senza firma* — un programma senza firma digitale si collega a Internet;
   - *firma non valida* — il file è stato modificato o il certificato non è attendibile;
   - *programma di sistema* — PowerShell, rundll32, mshta, certutil e simili escono in rete; è più grave se li ha avviati un documento (Word, Excel, un lettore PDF);
   - *in entrata* — qualcuno da Internet si collega a un programma in ascolto sul PC;
   - *connessione periodica* — un programma contatta la stessa destinazione a intervalli regolari, come fanno i malware che "chiamano casa" (ma anche telemetria e aggiornamenti).
2. **Dettaglio** — la spiegazione: per esempio chi ha avviato il programma, la sua riga di comando, ogni quanto si ripete la connessione.
3. **Svuota** cancella l'elenco.

## 14. Porte

![Porte](12-ports.png)

Il tab **Porte** elenca i programmi **in ascolto** sul PC, cioè quelli che accettano connessioni da fuori, e le connessioni in entrata.

1. **Esposizione:** *tutte le interfacce* (in giallo: raggiungibile dalla rete), *solo questo PC* (127.0.0.1) oppure un solo indirizzo.
2. **In entrata** — quante connessioni sono arrivate a quella porta. In rosso le porte con connessioni da Internet.
3. **Da** — gli indirizzi che si sono collegati.

Clic su una riga per i dettagli (chi ha avviato il programma, la riga di comando, gli indirizzi); doppio clic per il profilo del programma.

## 15. Profilo del programma

Doppio clic su un programma (nell'elenco della mappa, nel grafo o nella tabella delle porte) apre il suo profilo: icona, nome, versione, azienda, destinazioni con il traffico.

![Profilo del programma](13-profile.png)

1. **Programma:** descrizione, prodotto, azienda, versione, PID, percorso del file (in giallo se è fuori da Windows), **firma digitale** (chi l'ha firmato, oppure *assente* o *non valida*), il **servizio** per svchost, e per ogni processo **chi l'ha avviato** e la **riga di comando**.
2. **VirusTotal** calcola l'impronta SHA-256 del file e la cerca su VirusTotal (si invia solo l'impronta, mai il file): quanti motori lo segnalano come malevolo. Serve la chiave in Config; senza, si apre la pagina di VirusTotal nel browser.
3. **⤳ Traceroute** traccia il percorso verso le destinazioni del programma (vedi [capitolo 16](#16-traceroute)).
4. **⛔ Blocca nel firewall** crea una regola di Windows che blocca tutto il traffico in uscita del programma (per svchost blocca solo quel servizio). Dopo una conferma; il pulsante diventa **✓ Sblocca**. La regola si chiama "PCSnex - …" e si toglie anche da Config.

**Apri cartella** apre la cartella del file. Anche una destinazione si blocca: selezionala e premi **⛔** nel riquadro Dettagli (si bloccano i suoi IP per tutti i programmi). Senza diritti di amministratore Windows chiede la conferma per ogni modifica del firewall.

## 16. Traceroute

Il traceroute mostra la catena dei router fra il PC e la destinazione. Seleziona un programma (nodo del grafo, profilo) o una destinazione e premi **⤳ Trace**: PCSnex traccia fino a 12 destinazioni del programma, circa 2 secondi l'una, senza bisogno dell'amministratore.

![Finestra del traceroute](14-trace-window.png)

1. **Avanzamento:** quante destinazioni sono completate e quali sono in corso.
2. **Tabella** per ogni destinazione: hop, IP, ms, operatore (ASN), luogo e nome. **\*** = il router non risponde (succede spesso); in verde la destinazione raggiunta.
3. **Togli dalla mappa e dal grafo** cancella tutte le catene. **Chiudi** chiude la finestra.

I trace si sommano: uno nuovo aggiunge le sue destinazioni senza togliere le precedenti.

![Traceroute sul grafo](15-trace-graph.png)

1. **⤳ Trace** nel riquadro Dettagli. Sul grafo i router compaiono come nodi arancioni sulla linea organizzazione → destinazione; quelli comuni a più destinazioni sono un nodo solo, così si vede dove i percorsi si separano. I router che non rispondono non si disegnano; quelli locali solo con l'opzione *Indirizzi locali su grafo e mappa*.

![Traceroute sulla mappa](16-trace-map.png)

1. A trace finito, con la finestra aperta, sulla mappa restano solo i percorsi, in **ciano**: si disegnano un hop alla volta con i numeri, una destinazione dopo l'altra. All'arrivo compare *destinazione raggiunta* (o *la destinazione non risponde*); dopo 3 secondi il percorso ricomincia. Chiudendo la finestra la mappa torna com'era.

Le posizioni dei router vengono dal database delle città e per i router dei grandi operatori sono spesso imprecise: la catena può fare degli zig-zag. Le CDN fanno finire spesso il percorso vicino a te.

## 17. Sessioni, replay, segnalibri e report

Ogni monitoraggio, da Start a Stop, viene salvato come **sessione** con tutti gli eventi.

![Sessioni](17-sessions.png)

1. **PC e sessioni** — le sessioni salvate con inizio, durata, connessioni, non fidate e la colonna **Replay**. Selezionane una per il riepilogo a destra.
2. **Confronta** — seleziona due sessioni con **Ctrl+clic**: destinazioni in comune, nuove e scomparse, nuovi programmi, nuove organizzazioni e nuovi paesi.
3. **▶ Rivedi** — a monitor fermo, tutte le viste ripercorrono la sessione come dal vivo. La barra in basso ha play e pausa, le velocità **1x, 10x, 60x**, il cursore del tempo con i segnalibri e **■ Esci dal replay**.
4. **Report** — il report HTML della sessione, aperto nel browser.
5. **PDF** — lo stesso report salvato direttamente in PDF e aperto.

**Apri** carica una sessione da file, **Elimina** cancella quelle selezionate (non si può annullare), **Apri cartella** apre la cartella delle sessioni.

**Segnalibri:** durante il monitor premi **🔖 Segnalibro**, scrivi una nota (per esempio "ho aperto il programma X") e premi **Salva segnalibro**. Il segnalibro viene salvato con l'orario e uno screenshot dello schermo del PC.

## 18. Esportare i dati e Pulisci tutto

- **Esporta CSV · JSON · pcapng** salva le connessioni in tre formati: CSV (fogli di calcolo), JSON e pcapng (apribile con Wireshark, solo metadati). **Apri cartella export** apre la cartella.
- **Report HTML** crea un file HTML della sessione (quella in corso, in replay o scelta in Sessioni) e lo apre nel browser: riepilogo, PC, mappa, destinazioni non fidate in ordine di pericolosità con i motivi, fidate, traffico per programma e per stato, alert e segnalibri con gli screenshot.
- **⎙ Report PDF** crea lo stesso report direttamente in PDF, nei colori chiari di stampa, e lo apre. Serve Edge o Chrome installato (Windows ha Edge).
- **🗑 Pulisci tutto** (a monitor fermo) cancella connessioni, query DNS, alert, mappa, grafo e timeline della sessione corrente, dopo una conferma. Le sessioni salvate e l'elenco delle fidate restano.

## 19. Pannelli staccati

Mappa, Grafo, Dettagli e App sulla mappa hanno in alto a destra il pulsante **⧉**: il pannello si stacca in una finestra a parte, che puoi spostare e ridimensionare, per esempio su un secondo monitor, e continua ad aggiornarsi. Per rimetterlo a posto premi **⇲ Riaggancia**, chiudi la finestra, oppure premi **Riaggancia** nel tab vuoto.

## 20. Info e licenze

Clic su **Info e licenze** nella barra in basso: versione, autore, licenza, i dati e i componenti di terze parti con le loro licenze e, con **Termini d'uso**, i termini da rileggere. PCSnex è software libero, senza alcuna garanzia.

![Info e licenze](20-about.png)

## 21. Problemi frequenti

| Messaggio | Cosa fare |
|---|---|
| Senza diritti di amministratore… | Premi **🛡 Riavvia come amministratore** per il traffico per connessione, l'UDP e le query DNS di ogni programma. |
| Il traffico resta a 0 B | Serve PCSnex da amministratore. |
| Database delle città assente | Config › Database città degli IP › Scarica / aggiorna. |
| Imposta la tua posizione | Premi **⌖** sulla mappa oppure Config › **Da Windows (Wi-Fi/GPS)**. Se Windows nega la posizione: Impostazioni › Privacy e sicurezza › Posizione, attiva i servizi di localizzazione e l'accesso per le app desktop. |
| Nel traceroute quasi tutti gli hop sono "*" | Molti router non rispondono o limitano le risposte: dipende dalla rete, non dal programma. Riprova più tardi. |
| Il blocco nel firewall non parte | Conferma la richiesta di Windows (UAC); da amministratore non viene chiesta. |
| PDF non creato | Serve Edge o Chrome; altrimenti apri il Report HTML e usa *Stampa › Salva come PDF*. |
