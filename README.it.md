# PCSnex

[English](README.md) · **Italiano**

> 📖 **Manuale utente** in 9 lingue, con screenshot annotati: [MANUAL.md](MANUAL.md) · [manuale in italiano](docs/manual/it/MANUAL.md)

Monitor delle connessioni di rete di **questo PC** (Windows). Mostra in tempo reale **verso quali
destinazioni (IP, dominio, porta) si collega ogni programma**, raggruppate per programma, con le stesse
viste, gli stessi filtri e le stesse analisi del gemello [DroidSnex](https://github.com/tingon11/DroidSnex)
(che fa lo stesso per un telefono Android via USB). Si raccolgono solo metadati delle connessioni:
nessun contenuto viene catturato o decifrato.

## Cosa si vede

* **Senza diritti di amministratore**: ogni connessione TCP con il suo programma (nome, versione,
  azienda, icona, percorso), reverse DNS, organizzazione (ASN), città, livello di rischio, liste di
  reputazione, alert, sessioni e replay.
* **Da amministratore** (pulsante *Riavvia come amministratore*): anche il **traffico di ogni
  connessione** (byte in entrata e in uscita, velocità sulla mappa e sul grafo), i **flussi UDP** (QUIC,
  DNS, VoIP, giochi…) e le **query DNS di ogni programma** (nome → IP, così le destinazioni hanno il nome
  di dominio). Usa Event Tracing for Windows (provider *Microsoft-Windows-Kernel-Network* e
  *Microsoft-Windows-DNS-Client*), in sola lettura, tramite `ctypes`: non si installa nessun driver.

L'"app" di una connessione è l'eseguibile del programma (`chrome.exe`, `svchost.exe`, …).

## Requisiti e avvio

Python 3.9+ su Windows 10/11.

```
pip install -r requirements.txt
python gui.py                      # interfaccia grafica
python run.py                      # tabella live nel terminale (--plain senza curses)
python run.py --duration 60        # raccoglie per 60 s, esporta CSV/JSON/pcapng ed esce
```

Demo senza toccare la rete: `python tools/fake_agent.py` e poi `python gui.py --demo 127.0.0.1:8899`.

Eseguibile: `python tools/build_exe.py` → `dist/PCSnex/PCSnex.exe` (+ zip).

## Licenza

GNU GPL v3 o successiva (vedi `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`).
