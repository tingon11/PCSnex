# PCSnex — termini d'uso ed esclusione di responsabilità.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Termini d'uso e disclaimer completo di PCSnex, in 9 lingue.

Vengono mostrati alla prima apertura (gui/welcome.py) e l'accettazione viene salvata in config.json
con la versione del testo (TERMS_VERSION) e la data: se la versione cambia, vengono richiesti di nuovo.
Lo stesso testo e' nella finestra "Informazioni e licenze" e nel file TERMS.md del progetto
(generato da questo modulo: python -m pcsnex.terms > TERMS.md).

    text(lang)   -> testo completo nella lingua (it se manca)
"""
from __future__ import annotations

TERMS_VERSION = "1.1"            # da aumentare quando il testo cambia in modo sostanziale
TERMS_DATE = "2026-11-26"

_IT = """\
TERMINI D'USO ED ESCLUSIONE DI RESPONSABILITÀ — PCSnex
Versione {v} del {d}

Leggi con attenzione. Premendo "Accetto" dichiari di aver letto, compreso e accettato integralmente questi termini. Se non li accetti, premi "Rifiuto": il programma si chiude e non puoi usarlo.

1. CHE COS'È PCSNEX
PCSnex è un programma per Windows che analizza il traffico di rete del PC su cui è installato. Legge dal sistema operativo le connessioni di rete aperte dai programmi (indirizzi, porte, processo, byte, query DNS), le mostra, le classifica, le confronta con liste di reputazione e database di geolocalizzazione e, se lo chiedi, le invia a servizi di terze parti (VirusTotal, AbuseIPDB, Shodan, ipinfo e simili) tramite le chiavi API che inserisci tu. Su tua richiesta può anche eseguire traceroute verso le destinazioni e creare o togliere regole del Firewall di Windows. Il contenuto del traffico non viene catturato né decifrato.

2. USO CONSENTITO E RESPONSABILITÀ DELL'UTENTE
Il software è destinato esclusivamente all'analisi, alla diagnostica e alla sicurezza di dispositivi che ti appartengono oppure per i quali hai un'autorizzazione esplicita, documentata e attuale del legittimo proprietario o dell'interessato. Sei l'unico responsabile di: (a) verificare che l'uso che ne fai sia lecito nel tuo paese e in quello in cui si trova il dispositivo analizzato; (b) ottenere ogni consenso o autorizzazione richiesti dalla legge, inclusi quelli in materia di protezione dei dati personali, segretezza delle comunicazioni, diritto del lavoro e informatica; (c) custodire e usare correttamente i dati raccolti, le sessioni salvate, gli screenshot e le esportazioni, che possono contenere dati personali, credenziali o informazioni riservate. È vietato usare il software per intercettare, sorvegliare o spiare comunicazioni di terzi senza il loro consenso, per aggirare misure di sicurezza, per violare diritti altrui o per qualunque scopo illecito. L'autore non controlla e non può controllare l'uso che ne fai.

3. NESSUNA GARANZIA ("AS IS")
NEI LIMITI MASSIMI CONSENTITI DALLA LEGGE APPLICABILE, IL PROGRAMMA È FORNITO "COSÌ COM'È" E "COME DISPONIBILE", SENZA GARANZIA DI ALCUN TIPO, ESPRESSA O IMPLICITA, INCLUSE, A TITOLO ESEMPLIFICATIVO E NON ESAUSTIVO, LE GARANZIE IMPLICITE DI COMMERCIABILITÀ, IDONEITÀ A UNO SCOPO PARTICOLARE, NON VIOLAZIONE DI DIRITTI DI TERZI, ACCURATEZZA, DISPONIBILITÀ E ASSENZA DI ERRORI. L'INTERO RISCHIO RELATIVO ALLA QUALITÀ E ALLE PRESTAZIONI DEL SOFTWARE È A TUO CARICO. SE IL SOFTWARE RISULTA DIFETTOSO, TI ASSUMI IL COSTO DI OGNI ASSISTENZA, RIPARAZIONE O CORREZIONE. In particolare non si garantisce che: le connessioni mostrate siano complete o esatte; le classificazioni "fidata"/"non fidata", i livelli di rischio, gli alert, le geolocalizzazioni, i nomi delle organizzazioni (ASN), le risoluzioni DNS inverse, le verifiche delle firme digitali e i risultati dei servizi di reputazione siano corretti, aggiornati o adatti a prendere decisioni; le regole del firewall create con il programma blocchino tutto e solo il traffico atteso senza effetti su altri programmi o servizi; il software sia privo di vulnerabilità.

4. ESCLUSIONE DI RESPONSABILITÀ
IN NESSUN CASO, SALVO QUANTO IMPOSTO INDEROGABILMENTE DALLA LEGGE, L'AUTORE, I COLLABORATORI O I DISTRIBUTORI DEL SOFTWARE POTRANNO ESSERE RITENUTI RESPONSABILI VERSO DI TE O VERSO TERZI PER QUALSIASI DANNO DIRETTO, INDIRETTO, INCIDENTALE, SPECIALE, ESEMPLARE, PUNITIVO O CONSEQUENZIALE (INCLUSI, SENZA LIMITAZIONE, PERDITA O CORRUZIONE DI DATI, PERDITA DI PROFITTI, DI AVVIAMENTO O DI OPPORTUNITÀ, INTERRUZIONE DI ATTIVITÀ, GUASTI O MALFUNZIONAMENTI DEL PC, PERDITA DI CONNETTIVITÀ, COSTI DI SERVIZI SOSTITUTIVI, SANZIONI, PRETESE DI TERZI) DERIVANTI DALL'USO O DALL'IMPOSSIBILITÀ DI USARE IL SOFTWARE, DA DECISIONI PRESE SULLA BASE DELLE SUE INDICAZIONI, DALLE MODIFICHE AL FIREWALL DI WINDOWS, DALL'USO CON DIRITTI DI AMMINISTRATORE, DALL'USO DI DATI E LISTE SCARICATI DAL PROGRAMMA O DALL'INVIO DI DATI A SERVIZI ESTERNI, ANCHE SE AVVISATI DELLA POSSIBILITÀ DI TALI DANNI E QUALUNQUE SIA IL TITOLO DELLA PRETESA (CONTRATTO, ILLECITO, RESPONSABILITÀ OGGETTIVA O ALTRO). Nei paesi che non ammettono l'esclusione totale, la responsabilità è limitata nella misura massima consentita.

5. DATI, PRIVACY E SERVIZI DI TERZE PARTI
Il software funziona in locale e non invia dati all'autore. Raccoglie metadati delle connessioni del PC (indirizzi, porte, byte, programmi, processi, query DNS) e, a tua richiesta, screenshot dello schermo; tutto resta sul PC, nelle sessioni e nelle esportazioni che crei. Le funzioni opzionali che interrogano servizi esterni (database DB-IP, liste di reputazione, mappe, VirusTotal, AbuseIPDB, Shodan, ipinfo, interrogazione del tuo IP pubblico, servizio di localizzazione di Windows) trasmettono a quei servizi indirizzi IP, nomi di dominio, impronte di file o altre informazioni della tua analisi, e sono soggette ai termini e alle informative sulla privacy di ciascun servizio, che accetti usandole. Traceroute e certificato TLS contattano direttamente gli indirizzi analizzati. L'autore non è responsabile per la condotta di tali servizi, per i loro costi, limiti o interruzioni, né per l'esattezza dei dati che restituiscono.

6. LICENZE E COMPONENTI DI TERZE PARTI
Il software è distribuito sotto licenza GNU GPL v3 o successiva (file LICENSE); le attribuzioni obbligatorie e le licenze delle componenti e dei dati di terze parti (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow e altri) sono in NOTICE e THIRD_PARTY_NOTICES.md. Sei tenuto a rispettarle, in particolare il divieto di ridistribuire i database e le liste scaricati. Questi termini si aggiungono alla GPL e non ne limitano i diritti di copia, modifica e ridistribuzione del codice; le clausole 3 e 4 riproducono e integrano le sezioni 15 e 16 della GPL v3.

7. MODIFICHE, LEGGE APPLICABILE E CLAUSOLE FINALI
Questi termini possono essere aggiornati nelle versioni successive del software; alla prima apertura di una versione con termini nuovi ti verranno riproposti. Se una clausola fosse invalida, le altre restano efficaci. Salvo norme inderogabili a tua tutela, si applica la legge italiana. Il software non è destinato a minori né a usi in cui un malfunzionamento potrebbe causare danni a persone o cose.

Premendo "Accetto" confermi di avere letto e accettato tutti i punti precedenti, di usare PCSnex solo su dispositivi tuoi o con autorizzazione, e di assumerti ogni responsabilità per l'uso che ne fai.
"""

_EN = """\
TERMS OF USE AND DISCLAIMER OF LIABILITY — PCSnex
Version {v} of {d}

Please read carefully. By pressing "I accept" you declare that you have read, understood and fully accepted these terms. If you do not accept them, press "I decline": the program closes and you may not use it.

1. WHAT PCSNEX IS
PCSnex is a Windows program that analyses the network traffic of the PC it is installed on. It reads from the operating system the network connections opened by programs (addresses, ports, process, bytes, DNS queries), displays and classifies them, compares them with reputation lists and geolocation databases and, if you ask, sends them to third-party services (VirusTotal, AbuseIPDB, Shodan, ipinfo and similar) through API keys that you provide. At your request it can also run traceroutes to the destinations and create or remove Windows Firewall rules. The content of the traffic is never captured or decrypted.

2. PERMITTED USE AND USER RESPONSIBILITY
The software is intended solely for the analysis, diagnostics and security of devices that you own or for which you hold the explicit, documented and current authorisation of the lawful owner or data subject. You alone are responsible for: (a) verifying that your use is lawful in your country and in the country where the analysed device is located; (b) obtaining every consent or authorisation required by law, including those on personal-data protection, secrecy of communications, labour law and computer-misuse law; (c) safeguarding and using correctly the collected data, saved sessions, screenshots and exports, which may contain personal data, credentials or confidential information. Using the software to intercept, monitor or spy on third parties' communications without their consent, to bypass security measures, to infringe others' rights or for any unlawful purpose is forbidden. The author does not and cannot control how you use it.

3. NO WARRANTY ("AS IS")
TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, THE PROGRAM IS PROVIDED "AS IS" AND "AS AVAILABLE", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, ACCURACY, AVAILABILITY AND FREEDOM FROM ERRORS. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR OR CORRECTION. In particular there is no guarantee that: the connections shown are complete or exact; the "trusted"/"untrusted" classifications, risk levels, alerts, geolocations, organisation names (ASN), reverse DNS results, digital-signature checks and reputation-service results are correct, up to date or suitable for taking decisions; firewall rules created with the program block all and only the expected traffic without affecting other programs or services; the software is free of vulnerabilities.

4. LIMITATION OF LIABILITY
IN NO EVENT, EXCEPT WHERE MANDATORY LAW PROVIDES OTHERWISE, SHALL THE AUTHOR, CONTRIBUTORS OR DISTRIBUTORS OF THE SOFTWARE BE LIABLE TO YOU OR TO ANY THIRD PARTY FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, PUNITIVE OR CONSEQUENTIAL DAMAGES (INCLUDING, WITHOUT LIMITATION, LOSS OR CORRUPTION OF DATA, LOSS OF PROFITS, GOODWILL OR OPPORTUNITIES, BUSINESS INTERRUPTION, FAILURE OR MALFUNCTION OF THE PC, LOSS OF CONNECTIVITY, COST OF SUBSTITUTE SERVICES, FINES, THIRD-PARTY CLAIMS) ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE, DECISIONS TAKEN ON THE BASIS OF ITS OUTPUT, CHANGES TO THE WINDOWS FIREWALL, USE WITH ADMINISTRATOR RIGHTS, THE USE OF DATA AND LISTS DOWNLOADED BY THE PROGRAM OR THE SENDING OF DATA TO EXTERNAL SERVICES, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES AND WHATEVER THE LEGAL THEORY (CONTRACT, TORT, STRICT LIABILITY OR OTHERWISE). In jurisdictions that do not allow a total exclusion, liability is limited to the maximum extent permitted.

5. DATA, PRIVACY AND THIRD-PARTY SERVICES
The software runs locally and sends no data to the author. It collects metadata of the PC's connections (addresses, ports, bytes, programs, processes, DNS queries) and, at your request, screenshots of the screen; everything stays on the PC, in the sessions and exports you create. The optional features that query external services (DB-IP databases, reputation lists, maps, VirusTotal, AbuseIPDB, Shodan, ipinfo, lookup of your public IP, Windows location service) transmit to those services IP addresses, domain names, file fingerprints or other information from your analysis, and are subject to each service's terms and privacy policy, which you accept by using them. Traceroute and the TLS certificate contact the analysed addresses directly. The author is not responsible for the conduct of such services, their costs, limits or outages, nor for the accuracy of the data they return.

6. LICENCES AND THIRD-PARTY COMPONENTS
The software is distributed under the GNU GPL v3 or later (file LICENSE); the mandatory attributions and the licences of third-party components and data (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow and others) are in NOTICE and THIRD_PARTY_NOTICES.md. You must comply with them, in particular the prohibition on redistributing the downloaded databases and lists. These terms are in addition to the GPL and do not limit its rights to copy, modify and redistribute the code; clauses 3 and 4 reproduce and supplement sections 15 and 16 of GPL v3.

7. CHANGES, GOVERNING LAW AND FINAL CLAUSES
These terms may be updated in later versions of the software; on first launch of a version with new terms you will be asked again. If any clause is invalid, the others remain in force. Subject to mandatory rules protecting you, Italian law applies. The software is not intended for minors nor for uses in which a malfunction could cause injury to persons or damage to property.

By pressing "I accept" you confirm that you have read and accepted all the points above, that you use PCSnex only on your own devices or with authorisation, and that you take full responsibility for your use of it.
"""

_DE = """\
NUTZUNGSBEDINGUNGEN UND HAFTUNGSAUSSCHLUSS — PCSnex
Version {v} vom {d}

Bitte sorgfältig lesen. Mit "Ich akzeptiere" erklären Sie, diese Bedingungen gelesen, verstanden und vollständig akzeptiert zu haben. Wenn Sie sie nicht akzeptieren, drücken Sie "Ich lehne ab": das Programm wird beendet und Sie dürfen es nicht verwenden.

1. WAS PCSNEX IST
PCSnex ist ein Windows-Programm, das den Netzwerkverkehr des PCs analysiert, auf dem es installiert ist. Es liest aus dem Betriebssystem die von Programmen geöffneten Netzwerkverbindungen (Adressen, Ports, Prozess, Bytes, DNS-Anfragen), zeigt und klassifiziert sie, vergleicht sie mit Reputationslisten und Geolokalisierungsdatenbanken und übermittelt sie auf Ihren Wunsch an Dienste Dritter (VirusTotal, AbuseIPDB, Shodan, ipinfo u. ä.) über die von Ihnen eingegebenen API-Schlüssel. Auf Ihren Wunsch kann es außerdem Traceroutes zu den Zielen ausführen und Regeln der Windows-Firewall erstellen oder entfernen. Der Inhalt des Datenverkehrs wird weder aufgezeichnet noch entschlüsselt.

2. ZULÄSSIGE NUTZUNG UND VERANTWORTUNG DES NUTZERS
Die Software ist ausschließlich für Analyse, Diagnose und Sicherheit von Geräten bestimmt, die Ihnen gehören oder für die Sie eine ausdrückliche, dokumentierte und aktuelle Erlaubnis des rechtmäßigen Eigentümers bzw. der betroffenen Person haben. Sie allein sind verantwortlich dafür: (a) zu prüfen, dass Ihre Nutzung in Ihrem Land und im Land des analysierten Geräts rechtmäßig ist; (b) jede gesetzlich erforderliche Einwilligung oder Genehmigung einzuholen, einschließlich Datenschutz, Fernmeldegeheimnis, Arbeitsrecht und Computerstrafrecht; (c) die erhobenen Daten, gespeicherten Sitzungen, Screenshots und Exporte, die personenbezogene Daten, Zugangsdaten oder vertrauliche Informationen enthalten können, sicher zu verwahren und korrekt zu verwenden. Es ist verboten, die Software zu verwenden, um die Kommunikation Dritter ohne deren Einwilligung abzufangen, zu überwachen oder auszuspähen, Sicherheitsmaßnahmen zu umgehen, Rechte anderer zu verletzen oder für irgendeinen rechtswidrigen Zweck. Der Autor kontrolliert Ihre Nutzung nicht und kann sie nicht kontrollieren.

3. KEINE GEWÄHRLEISTUNG („AS IS")
SOWEIT NACH ANWENDBAREM RECHT ZULÄSSIG, WIRD DAS PROGRAMM „WIE BESEHEN" UND „WIE VERFÜGBAR" OHNE JEGLICHE AUSDRÜCKLICHE ODER STILLSCHWEIGENDE GEWÄHRLEISTUNG BEREITGESTELLT, EINSCHLIESSLICH, ABER NICHT BESCHRÄNKT AUF DIE STILLSCHWEIGENDEN GEWÄHRLEISTUNGEN DER MARKTGÄNGIGKEIT, DER EIGNUNG FÜR EINEN BESTIMMTEN ZWECK, DER NICHTVERLETZUNG VON RECHTEN DRITTER, DER GENAUIGKEIT, DER VERFÜGBARKEIT UND DER FEHLERFREIHEIT. DAS GESAMTE RISIKO HINSICHTLICH QUALITÄT UND LEISTUNG DER SOFTWARE LIEGT BEI IHNEN. SOLLTE SICH DIE SOFTWARE ALS FEHLERHAFT ERWEISEN, TRAGEN SIE DIE KOSTEN ALLER ERFORDERLICHEN WARTUNGS-, REPARATUR- ODER KORREKTURMASSNAHMEN. Insbesondere wird nicht garantiert, dass: die angezeigten Verbindungen vollständig oder exakt sind; die Einstufungen „vertrauenswürdig"/„nicht vertrauenswürdig", Risikostufen, Alarme, Geolokalisierungen, Organisationsnamen (ASN), Reverse-DNS-Ergebnisse, Prüfungen digitaler Signaturen und Ergebnisse der Reputationsdienste korrekt, aktuell oder für Entscheidungen geeignet sind; mit dem Programm erstellte Firewall-Regeln genau den erwarteten Verkehr sperren, ohne andere Programme oder Dienste zu beeinträchtigen; die Software frei von Schwachstellen ist.

4. HAFTUNGSAUSSCHLUSS
IN KEINEM FALL, SOFERN NICHT ZWINGENDES RECHT ETWAS ANDERES VORSCHREIBT, HAFTEN DER AUTOR, MITWIRKENDE ODER VERTREIBER DER SOFTWARE IHNEN ODER DRITTEN GEGENÜBER FÜR DIREKTE, INDIREKTE, ZUFÄLLIGE, BESONDERE, EXEMPLARISCHE, STRAF- ODER FOLGESCHÄDEN (EINSCHLIESSLICH, OHNE EINSCHRÄNKUNG, DATENVERLUST ODER -BESCHÄDIGUNG, ENTGANGENER GEWINN, VERLUST VON GESCHÄFTSWERT ODER CHANCEN, BETRIEBSUNTERBRECHUNG, AUSFALL ODER FEHLFUNKTION DES PCS, VERLUST DER KONNEKTIVITÄT, KOSTEN FÜR ERSATZDIENSTE, BUSSGELDER, ANSPRÜCHE DRITTER), DIE SICH AUS DER NUTZUNG ODER DER UNMÖGLICHKEIT DER NUTZUNG DER SOFTWARE, AUS ENTSCHEIDUNGEN AUF GRUNDLAGE IHRER AUSGABEN, AUS ÄNDERUNGEN AN DER WINDOWS-FIREWALL, AUS DER NUTZUNG MIT ADMINISTRATORRECHTEN, AUS DER NUTZUNG VOM PROGRAMM HERUNTERGELADENER DATEN UND LISTEN ODER AUS DER ÜBERMITTLUNG VON DATEN AN EXTERNE DIENSTE ERGEBEN, SELBST WENN AUF DIE MÖGLICHKEIT SOLCHER SCHÄDEN HINGEWIESEN WURDE UND UNABHÄNGIG VON DER RECHTSGRUNDLAGE (VERTRAG, UNERLAUBTE HANDLUNG, GEFÄHRDUNGSHAFTUNG ODER SONSTIGES). In Rechtsordnungen, die einen vollständigen Ausschluss nicht zulassen, ist die Haftung im größtmöglichen zulässigen Umfang beschränkt.

5. DATEN, DATENSCHUTZ UND DIENSTE DRITTER
Die Software läuft lokal und sendet keine Daten an den Autor. Sie erfasst Metadaten der Verbindungen des PCs (Adressen, Ports, Bytes, Programme, Prozesse, DNS-Anfragen) und auf Ihren Wunsch Bildschirmfotos; alles bleibt auf dem PC, in den Sitzungen und Exporten, die Sie erstellen. Die optionalen Funktionen, die externe Dienste abfragen (DB-IP-Datenbanken, Reputationslisten, Karten, VirusTotal, AbuseIPDB, Shodan, ipinfo, Abfrage Ihrer öffentlichen IP, Windows-Ortungsdienst), übermitteln an diese Dienste IP-Adressen, Domainnamen, Datei-Fingerabdrücke oder andere Informationen Ihrer Analyse und unterliegen den Bedingungen und Datenschutzerklärungen des jeweiligen Dienstes, die Sie durch die Nutzung akzeptieren. Traceroute und TLS-Zertifikat kontaktieren die analysierten Adressen direkt. Der Autor ist nicht verantwortlich für das Verhalten dieser Dienste, deren Kosten, Limits oder Ausfälle noch für die Richtigkeit der zurückgegebenen Daten.

6. LIZENZEN UND KOMPONENTEN DRITTER
Die Software wird unter der GNU GPL v3 oder später (Datei LICENSE) vertrieben; die Pflichtangaben und Lizenzen der Komponenten und Daten Dritter (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow und andere) stehen in NOTICE und THIRD_PARTY_NOTICES.md. Sie sind verpflichtet, diese einzuhalten, insbesondere das Verbot der Weiterverbreitung heruntergeladener Datenbanken und Listen. Diese Bedingungen ergänzen die GPL und schränken deren Rechte zum Kopieren, Ändern und Weiterverbreiten des Codes nicht ein; die Klauseln 3 und 4 geben die Abschnitte 15 und 16 der GPL v3 wieder und ergänzen sie.

7. ÄNDERUNGEN, ANWENDBARES RECHT UND SCHLUSSBESTIMMUNGEN
Diese Bedingungen können in späteren Versionen der Software aktualisiert werden; beim ersten Start einer Version mit neuen Bedingungen werden sie erneut vorgelegt. Sollte eine Klausel unwirksam sein, bleiben die übrigen wirksam. Vorbehaltlich zwingender Vorschriften zu Ihrem Schutz gilt italienisches Recht. Die Software ist nicht für Minderjährige und nicht für Anwendungen bestimmt, bei denen eine Fehlfunktion Personen- oder Sachschäden verursachen könnte.

Mit "Ich akzeptiere" bestätigen Sie, alle vorstehenden Punkte gelesen und akzeptiert zu haben, PCSnex nur auf eigenen Geräten oder mit Erlaubnis zu verwenden und die volle Verantwortung für Ihre Nutzung zu übernehmen.
"""

_FR = """\
CONDITIONS D'UTILISATION ET EXCLUSION DE RESPONSABILITÉ — PCSnex
Version {v} du {d}

Lisez attentivement. En appuyant sur « J'accepte », vous déclarez avoir lu, compris et accepté intégralement ces conditions. Si vous ne les acceptez pas, appuyez sur « Je refuse » : le programme se ferme et vous ne pouvez pas l'utiliser.

1. CE QU'EST PCSNEX
PCSnex est un programme Windows qui analyse le trafic réseau du PC sur lequel il est installé. Il lit dans le système d'exploitation les connexions réseau ouvertes par les programmes (adresses, ports, processus, octets, requêtes DNS), les affiche, les classe, les compare à des listes de réputation et à des bases de géolocalisation et, si vous le demandez, les envoie à des services tiers (VirusTotal, AbuseIPDB, Shodan, ipinfo et similaires) au moyen des clés API que vous saisissez. À votre demande, il peut aussi exécuter des traceroutes vers les destinations et créer ou retirer des règles du pare-feu Windows. Le contenu du trafic n'est ni capturé ni déchiffré.

2. USAGE AUTORISÉ ET RESPONSABILITÉ DE L'UTILISATEUR
Le logiciel est destiné exclusivement à l'analyse, au diagnostic et à la sécurité d'appareils qui vous appartiennent ou pour lesquels vous disposez d'une autorisation explicite, documentée et en cours de validité du propriétaire légitime ou de la personne concernée. Vous êtes seul responsable : (a) de vérifier que votre usage est licite dans votre pays et dans celui où se trouve l'appareil analysé ; (b) d'obtenir tout consentement ou autorisation exigés par la loi, y compris en matière de protection des données personnelles, de secret des communications, de droit du travail et de criminalité informatique ; (c) de conserver et d'utiliser correctement les données collectées, les sessions enregistrées, les captures d'écran et les exports, qui peuvent contenir des données personnelles, des identifiants ou des informations confidentielles. Il est interdit d'utiliser le logiciel pour intercepter, surveiller ou espionner les communications de tiers sans leur consentement, pour contourner des mesures de sécurité, pour porter atteinte aux droits d'autrui ou à toute fin illicite. L'auteur ne contrôle pas et ne peut pas contrôler l'usage que vous en faites.

3. ABSENCE DE GARANTIE (« EN L'ÉTAT »)
DANS TOUTE LA MESURE PERMISE PAR LA LOI APPLICABLE, LE PROGRAMME EST FOURNI « EN L'ÉTAT » ET « SELON DISPONIBILITÉ », SANS GARANTIE D'AUCUNE SORTE, EXPRESSE OU IMPLICITE, Y COMPRIS, SANS S'Y LIMITER, LES GARANTIES IMPLICITES DE QUALITÉ MARCHANDE, D'ADÉQUATION À UN USAGE PARTICULIER, D'ABSENCE DE CONTREFAÇON, D'EXACTITUDE, DE DISPONIBILITÉ ET D'ABSENCE D'ERREURS. L'ENSEMBLE DU RISQUE QUANT À LA QUALITÉ ET AUX PERFORMANCES DU LOGICIEL EST À VOTRE CHARGE. SI LE LOGICIEL S'AVÈRE DÉFECTUEUX, VOUS ASSUMEZ LE COÛT DE TOUTE ASSISTANCE, RÉPARATION OU CORRECTION. En particulier, il n'est pas garanti que : les connexions affichées soient complètes ou exactes ; les classements « fiable »/« non fiable », niveaux de risque, alertes, géolocalisations, noms d'organisations (ASN), résolutions DNS inverses, vérifications des signatures numériques et résultats des services de réputation soient corrects, à jour ou adaptés à une prise de décision ; les règles de pare-feu créées avec le programme bloquent tout le trafic attendu et seulement celui-ci, sans effet sur d'autres programmes ou services ; le logiciel soit exempt de vulnérabilités.

4. EXCLUSION DE RESPONSABILITÉ
EN AUCUN CAS, SAUF DISPOSITION LÉGALE IMPÉRATIVE CONTRAIRE, L'AUTEUR, LES CONTRIBUTEURS OU LES DISTRIBUTEURS DU LOGICIEL NE POURRONT ÊTRE TENUS RESPONSABLES ENVERS VOUS OU ENVERS DES TIERS DE TOUT DOMMAGE DIRECT, INDIRECT, ACCESSOIRE, SPÉCIAL, EXEMPLAIRE, PUNITIF OU CONSÉCUTIF (Y COMPRIS, SANS LIMITATION, LA PERTE OU LA CORRUPTION DE DONNÉES, LA PERTE DE PROFITS, DE CLIENTÈLE OU D'OPPORTUNITÉS, L'INTERRUPTION D'ACTIVITÉ, LES PANNES OU DYSFONCTIONNEMENTS DU PC, LA PERTE DE CONNECTIVITÉ, LE COÛT DE SERVICES DE REMPLACEMENT, LES SANCTIONS, LES RÉCLAMATIONS DE TIERS) RÉSULTANT DE L'UTILISATION OU DE L'IMPOSSIBILITÉ D'UTILISER LE LOGICIEL, DE DÉCISIONS PRISES SUR LA BASE DE SES INDICATIONS, DES MODIFICATIONS DU PARE-FEU WINDOWS, DE L'UTILISATION AVEC DES DROITS D'ADMINISTRATEUR, DE L'UTILISATION DE DONNÉES ET DE LISTES TÉLÉCHARGÉES PAR LE PROGRAMME OU DE L'ENVOI DE DONNÉES À DES SERVICES EXTERNES, MÊME SI LA POSSIBILITÉ DE TELS DOMMAGES A ÉTÉ SIGNALÉE ET QUEL QUE SOIT LE FONDEMENT DE LA RÉCLAMATION (CONTRAT, DÉLIT, RESPONSABILITÉ SANS FAUTE OU AUTRE). Dans les pays qui n'admettent pas l'exclusion totale, la responsabilité est limitée dans toute la mesure permise.

5. DONNÉES, VIE PRIVÉE ET SERVICES TIERS
Le logiciel fonctionne en local et n'envoie aucune donnée à l'auteur. Il collecte les métadonnées des connexions du PC (adresses, ports, octets, programmes, processus, requêtes DNS) et, à votre demande, des captures d'écran ; tout reste sur le PC, dans les sessions et les exports que vous créez. Les fonctions facultatives qui interrogent des services externes (bases DB-IP, listes de réputation, cartes, VirusTotal, AbuseIPDB, Shodan, ipinfo, consultation de votre IP publique, service de localisation de Windows) transmettent à ces services des adresses IP, des noms de domaine, des empreintes de fichiers ou d'autres informations de votre analyse, et sont soumises aux conditions et politiques de confidentialité de chaque service, que vous acceptez en les utilisant. Le traceroute et le certificat TLS contactent directement les adresses analysées. L'auteur n'est pas responsable du comportement de ces services, de leurs coûts, limites ou interruptions, ni de l'exactitude des données qu'ils renvoient.

6. LICENCES ET COMPOSANTS TIERS
Le logiciel est distribué sous licence GNU GPL v3 ou ultérieure (fichier LICENSE) ; les attributions obligatoires et les licences des composants et données tiers (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow et autres) figurent dans NOTICE et THIRD_PARTY_NOTICES.md. Vous êtes tenu de les respecter, en particulier l'interdiction de redistribuer les bases et listes téléchargées. Ces conditions s'ajoutent à la GPL et ne limitent pas ses droits de copie, de modification et de redistribution du code ; les clauses 3 et 4 reprennent et complètent les sections 15 et 16 de la GPL v3.

7. MODIFICATIONS, LOI APPLICABLE ET CLAUSES FINALES
Ces conditions peuvent être mises à jour dans les versions ultérieures du logiciel ; à la première ouverture d'une version comportant de nouvelles conditions, elles vous seront soumises de nouveau. Si une clause est invalide, les autres restent en vigueur. Sous réserve des règles impératives vous protégeant, la loi italienne s'applique. Le logiciel n'est pas destiné aux mineurs ni aux usages dans lesquels un dysfonctionnement pourrait causer des dommages aux personnes ou aux biens.

En appuyant sur « J'accepte », vous confirmez avoir lu et accepté tous les points précédents, utiliser PCSnex uniquement sur vos propres appareils ou avec autorisation, et assumer l'entière responsabilité de l'usage que vous en faites.
"""

_ES = """\
TÉRMINOS DE USO Y EXCLUSIÓN DE RESPONSABILIDAD — PCSnex
Versión {v} de {d}

Lea con atención. Al pulsar «Acepto» declara haber leído, comprendido y aceptado íntegramente estos términos. Si no los acepta, pulse «Rechazo»: el programa se cierra y no puede usarlo.

1. QUÉ ES PCSNEX
PCSnex es un programa para Windows que analiza el tráfico de red del PC en el que está instalado. Lee del sistema operativo las conexiones de red abiertas por los programas (direcciones, puertos, proceso, bytes, consultas DNS), las muestra, las clasifica, las compara con listas de reputación y bases de datos de geolocalización y, si lo pide, las envía a servicios de terceros (VirusTotal, AbuseIPDB, Shodan, ipinfo y similares) mediante las claves API que usted introduce. A petición suya también puede ejecutar traceroutes hacia los destinos y crear o quitar reglas del Firewall de Windows. El contenido del tráfico no se captura ni se descifra.

2. USO PERMITIDO Y RESPONSABILIDAD DEL USUARIO
El software está destinado exclusivamente al análisis, el diagnóstico y la seguridad de dispositivos que le pertenecen o para los que dispone de una autorización explícita, documentada y vigente del propietario legítimo o del interesado. Usted es el único responsable de: (a) comprobar que el uso que hace es lícito en su país y en el país donde se encuentra el dispositivo analizado; (b) obtener todo consentimiento o autorización exigidos por la ley, incluidos los relativos a protección de datos personales, secreto de las comunicaciones, derecho laboral y delitos informáticos; (c) custodiar y usar correctamente los datos recogidos, las sesiones guardadas, las capturas de pantalla y las exportaciones, que pueden contener datos personales, credenciales o información confidencial. Está prohibido usar el software para interceptar, vigilar o espiar comunicaciones de terceros sin su consentimiento, para eludir medidas de seguridad, para violar derechos ajenos o para cualquier fin ilícito. El autor no controla ni puede controlar el uso que usted hace.

3. SIN GARANTÍA («TAL CUAL»)
EN LA MÁXIMA MEDIDA PERMITIDA POR LA LEY APLICABLE, EL PROGRAMA SE PROPORCIONA «TAL CUAL» Y «SEGÚN DISPONIBILIDAD», SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUIDAS, A TÍTULO ENUNCIATIVO Y NO LIMITATIVO, LAS GARANTÍAS IMPLÍCITAS DE COMERCIABILIDAD, IDONEIDAD PARA UN FIN PARTICULAR, NO INFRACCIÓN, EXACTITUD, DISPONIBILIDAD Y AUSENCIA DE ERRORES. TODO EL RIESGO EN CUANTO A LA CALIDAD Y EL RENDIMIENTO DEL SOFTWARE CORRE POR SU CUENTA. SI EL SOFTWARE RESULTA DEFECTUOSO, USTED ASUME EL COSTE DE TODA ASISTENCIA, REPARACIÓN O CORRECCIÓN. En particular, no se garantiza que: las conexiones mostradas sean completas o exactas; las clasificaciones «fiable»/«no fiable», los niveles de riesgo, las alertas, las geolocalizaciones, los nombres de organizaciones (ASN), las resoluciones DNS inversas, las comprobaciones de firmas digitales y los resultados de los servicios de reputación sean correctos, actuales o adecuados para tomar decisiones; las reglas de firewall creadas con el programa bloqueen todo y solo el tráfico esperado sin efectos sobre otros programas o servicios; el software esté libre de vulnerabilidades.

4. EXCLUSIÓN DE RESPONSABILIDAD
EN NINGÚN CASO, SALVO QUE LA LEY IMPERATIVA DISPONGA OTRA COSA, EL AUTOR, LOS COLABORADORES O LOS DISTRIBUIDORES DEL SOFTWARE SERÁN RESPONSABLES ANTE USTED O ANTE TERCEROS POR DAÑOS DIRECTOS, INDIRECTOS, INCIDENTALES, ESPECIALES, EJEMPLARES, PUNITIVOS O CONSECUENTES (INCLUIDOS, SIN LIMITACIÓN, LA PÉRDIDA O CORRUPCIÓN DE DATOS, LA PÉRDIDA DE BENEFICIOS, DE CLIENTELA O DE OPORTUNIDADES, LA INTERRUPCIÓN DE LA ACTIVIDAD, LAS AVERÍAS O FALLOS DEL PC, LA PÉRDIDA DE CONECTIVIDAD, EL COSTE DE SERVICIOS SUSTITUTIVOS, LAS SANCIONES, LAS RECLAMACIONES DE TERCEROS) DERIVADOS DEL USO O DE LA IMPOSIBILIDAD DE USAR EL SOFTWARE, DE DECISIONES TOMADAS SOBRE LA BASE DE SUS INDICACIONES, DE LAS MODIFICACIONES DEL FIREWALL DE WINDOWS, DEL USO CON DERECHOS DE ADMINISTRADOR, DEL USO DE DATOS Y LISTAS DESCARGADOS POR EL PROGRAMA O DEL ENVÍO DE DATOS A SERVICIOS EXTERNOS, AUNQUE SE HAYA ADVERTIDO DE LA POSIBILIDAD DE TALES DAÑOS Y CUALQUIERA QUE SEA EL FUNDAMENTO DE LA RECLAMACIÓN (CONTRATO, ILÍCITO, RESPONSABILIDAD OBJETIVA U OTRO). En los países que no admiten la exclusión total, la responsabilidad se limita en la máxima medida permitida.

5. DATOS, PRIVACIDAD Y SERVICIOS DE TERCEROS
El software funciona en local y no envía datos al autor. Recoge metadatos de las conexiones del PC (direcciones, puertos, bytes, programas, procesos, consultas DNS) y, a petición suya, capturas de pantalla; todo queda en el PC, en las sesiones y exportaciones que usted crea. Las funciones opcionales que consultan servicios externos (bases DB-IP, listas de reputación, mapas, VirusTotal, AbuseIPDB, Shodan, ipinfo, consulta de su IP pública, servicio de ubicación de Windows) transmiten a esos servicios direcciones IP, nombres de dominio, huellas de archivos u otra información de su análisis, y están sujetas a los términos y políticas de privacidad de cada servicio, que usted acepta al usarlas. El traceroute y el certificado TLS contactan directamente con las direcciones analizadas. El autor no es responsable de la conducta de dichos servicios, de sus costes, límites o interrupciones, ni de la exactitud de los datos que devuelven.

6. LICENCIAS Y COMPONENTES DE TERCEROS
El software se distribuye bajo licencia GNU GPL v3 o posterior (archivo LICENSE); las atribuciones obligatorias y las licencias de los componentes y datos de terceros (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow y otros) están en NOTICE y THIRD_PARTY_NOTICES.md. Está obligado a respetarlas, en particular la prohibición de redistribuir las bases de datos y listas descargadas. Estos términos se suman a la GPL y no limitan sus derechos de copia, modificación y redistribución del código; las cláusulas 3 y 4 reproducen y completan las secciones 15 y 16 de la GPL v3.

7. MODIFICACIONES, LEY APLICABLE Y CLÁUSULAS FINALES
Estos términos pueden actualizarse en versiones posteriores del software; en la primera apertura de una versión con términos nuevos se le volverán a presentar. Si alguna cláusula fuera inválida, las demás seguirán vigentes. Salvo normas imperativas que le protejan, se aplica la ley italiana. El software no está destinado a menores ni a usos en los que un mal funcionamiento pudiera causar daños a personas o bienes.

Al pulsar «Acepto» confirma haber leído y aceptado todos los puntos anteriores, usar PCSnex solo en dispositivos propios o con autorización, y asumir toda la responsabilidad por el uso que haga de él.
"""

_NL = """\
GEBRUIKSVOORWAARDEN EN UITSLUITING VAN AANSPRAKELIJKHEID — PCSnex
Versie {v} van {d}

Lees dit zorgvuldig. Door op "Ik accepteer" te drukken verklaart u deze voorwaarden te hebben gelezen, begrepen en volledig te aanvaarden. Accepteert u ze niet, druk dan op "Ik weiger": het programma sluit af en u mag het niet gebruiken.

1. WAT PCSNEX IS
PCSnex is een Windows-programma dat het netwerkverkeer analyseert van de pc waarop het is geïnstalleerd. Het leest uit het besturingssysteem de netwerkverbindingen die programma's openen (adressen, poorten, proces, bytes, DNS-query's), toont en classificeert ze, vergelijkt ze met reputatielijsten en geolocatiedatabases en stuurt ze, als u dat vraagt, naar diensten van derden (VirusTotal, AbuseIPDB, Shodan, ipinfo en dergelijke) via de API-sleutels die u invoert. Op uw verzoek kan het ook traceroutes naar de bestemmingen uitvoeren en regels van Windows Firewall maken of verwijderen. De inhoud van het verkeer wordt niet opgevangen en niet ontsleuteld.

2. TOEGESTAAN GEBRUIK EN VERANTWOORDELIJKHEID VAN DE GEBRUIKER
De software is uitsluitend bedoeld voor analyse, diagnose en beveiliging van apparaten die van u zijn of waarvoor u een uitdrukkelijke, gedocumenteerde en actuele toestemming van de rechtmatige eigenaar of betrokkene hebt. U alleen bent verantwoordelijk voor: (a) het nagaan of uw gebruik rechtmatig is in uw land en in het land waar het geanalyseerde apparaat zich bevindt; (b) het verkrijgen van elke wettelijk vereiste toestemming of machtiging, waaronder die inzake bescherming van persoonsgegevens, communicatiegeheim, arbeidsrecht en computercriminaliteit; (c) het veilig bewaren en correct gebruiken van de verzamelde gegevens, opgeslagen sessies, schermafbeeldingen en exports, die persoonsgegevens, inloggegevens of vertrouwelijke informatie kunnen bevatten. Het is verboden de software te gebruiken om communicatie van derden zonder hun toestemming te onderscheppen, te volgen of te bespioneren, om beveiligingsmaatregelen te omzeilen, om rechten van anderen te schenden of voor enig onrechtmatig doel. De auteur controleert uw gebruik niet en kan dat ook niet.

3. GEEN GARANTIE ("AS IS")
VOOR ZOVER TOEGESTAAN DOOR HET TOEPASSELIJK RECHT WORDT HET PROGRAMMA GELEVERD "ZOALS HET IS" EN "ZOALS BESCHIKBAAR", ZONDER ENIGE UITDRUKKELIJKE OF STILZWIJGENDE GARANTIE, MET INBEGRIP VAN, MAAR NIET BEPERKT TOT, STILZWIJGENDE GARANTIES VAN VERKOOPBAARHEID, GESCHIKTHEID VOOR EEN BEPAALD DOEL, NIET-INBREUK, NAUWKEURIGHEID, BESCHIKBAARHEID EN FOUTLOOSHEID. HET VOLLEDIGE RISICO MET BETREKKING TOT DE KWALITEIT EN PRESTATIES VAN DE SOFTWARE LIGT BIJ U. INDIEN DE SOFTWARE GEBREKKIG BLIJKT, DRAAGT U DE KOSTEN VAN ALLE NOODZAKELIJKE ONDERSTEUNING, REPARATIE OF CORRECTIE. In het bijzonder wordt niet gegarandeerd dat: de getoonde verbindingen volledig of juist zijn; de classificaties "vertrouwd"/"niet vertrouwd", risiconiveaus, meldingen, geolocaties, organisatienamen (ASN), reverse-DNS-resultaten, controles van digitale handtekeningen en resultaten van reputatiediensten juist, actueel of geschikt zijn om beslissingen te nemen; firewallregels die met het programma zijn gemaakt al het verwachte verkeer en alleen dat verkeer blokkeren zonder gevolgen voor andere programma's of services; de software vrij is van kwetsbaarheden.

4. UITSLUITING VAN AANSPRAKELIJKHEID
IN GEEN GEVAL, BEHOUDENS DWINGEND RECHT, ZIJN DE AUTEUR, MEDEWERKERS OF DISTRIBUTEURS VAN DE SOFTWARE JEGENS U OF DERDEN AANSPRAKELIJK VOOR ENIGE DIRECTE, INDIRECTE, INCIDENTELE, BIJZONDERE, EXEMPLARISCHE, PUNITIEVE OF GEVOLGSCHADE (WAARONDER, ZONDER BEPERKING, VERLIES OF BESCHADIGING VAN GEGEVENS, GEDERFDE WINST, VERLIES VAN GOODWILL OF KANSEN, BEDRIJFSONDERBREKING, STORING OF DEFECT VAN DE PC, VERLIES VAN CONNECTIVITEIT, KOSTEN VAN VERVANGENDE DIENSTEN, BOETES, AANSPRAKEN VAN DERDEN) VOORTVLOEIEND UIT HET GEBRUIK OF DE ONMOGELIJKHEID OM DE SOFTWARE TE GEBRUIKEN, UIT BESLISSINGEN GENOMEN OP BASIS VAN DE UITVOER ERVAN, UIT WIJZIGINGEN AAN WINDOWS FIREWALL, UIT GEBRUIK MET BEHEERDERSRECHTEN, UIT HET GEBRUIK VAN DOOR HET PROGRAMMA GEDOWNLOADE GEGEVENS EN LIJSTEN OF UIT HET VERZENDEN VAN GEGEVENS NAAR EXTERNE DIENSTEN, ZELFS INDIEN OP DE MOGELIJKHEID VAN DERGELIJKE SCHADE IS GEWEZEN EN ONGEACHT DE GRONDSLAG VAN DE VORDERING (OVEREENKOMST, ONRECHTMATIGE DAAD, RISICOAANSPRAKELIJKHEID OF ANDERSZINS). In rechtsstelsels die een volledige uitsluiting niet toestaan, is de aansprakelijkheid beperkt tot het maximaal toegestane.

5. GEGEVENS, PRIVACY EN DIENSTEN VAN DERDEN
De software werkt lokaal en stuurt geen gegevens naar de auteur. Ze verzamelt metagegevens van de verbindingen van de pc (adressen, poorten, bytes, programma's, processen, DNS-query's) en, op uw verzoek, schermafbeeldingen; alles blijft op de pc, in de sessies en exports die u maakt. De optionele functies die externe diensten raadplegen (DB-IP-databases, reputatielijsten, kaarten, VirusTotal, AbuseIPDB, Shodan, ipinfo, opvragen van uw publieke IP, locatievoorziening van Windows) sturen naar die diensten IP-adressen, domeinnamen, vingerafdrukken van bestanden of andere informatie uit uw analyse en zijn onderworpen aan de voorwaarden en het privacybeleid van elke dienst, die u door het gebruik aanvaardt. Traceroute en het TLS-certificaat nemen rechtstreeks contact op met de geanalyseerde adressen. De auteur is niet verantwoordelijk voor het gedrag van die diensten, hun kosten, limieten of storingen, noch voor de juistheid van de gegevens die ze teruggeven.

6. LICENTIES EN COMPONENTEN VAN DERDEN
De software wordt verspreid onder de GNU GPL v3 of later (bestand LICENSE); de verplichte naamsvermeldingen en de licenties van componenten en gegevens van derden (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow en andere) staan in NOTICE en THIRD_PARTY_NOTICES.md. U bent verplicht ze na te leven, in het bijzonder het verbod op het herverspreiden van gedownloade databases en lijsten. Deze voorwaarden komen bovenop de GPL en beperken de rechten om de code te kopiëren, wijzigen en verspreiden niet; de clausules 3 en 4 geven de secties 15 en 16 van de GPL v3 weer en vullen ze aan.

7. WIJZIGINGEN, TOEPASSELIJK RECHT EN SLOTBEPALINGEN
Deze voorwaarden kunnen in latere versies van de software worden bijgewerkt; bij de eerste start van een versie met nieuwe voorwaarden worden ze opnieuw voorgelegd. Is een clausule ongeldig, dan blijven de overige van kracht. Behoudens dwingende regels ter bescherming van u is Italiaans recht van toepassing. De software is niet bedoeld voor minderjarigen, noch voor toepassingen waarbij een storing letsel aan personen of schade aan zaken zou kunnen veroorzaken.

Door op "Ik accepteer" te drukken bevestigt u alle bovenstaande punten te hebben gelezen en aanvaard, PCSnex alleen op eigen apparaten of met toestemming te gebruiken en de volledige verantwoordelijkheid voor uw gebruik te dragen.
"""

_PL = """\
WARUNKI UŻYTKOWANIA I WYŁĄCZENIE ODPOWIEDZIALNOŚCI — PCSnex
Wersja {v} z dnia {d}

Przeczytaj uważnie. Naciskając „Akceptuję", oświadczasz, że przeczytałeś(-aś), zrozumiałeś(-aś) i w pełni akceptujesz niniejsze warunki. Jeśli ich nie akceptujesz, naciśnij „Odrzucam": program zostanie zamknięty i nie możesz z niego korzystać.

1. CZYM JEST PCSNEX
PCSnex to program dla Windows, który analizuje ruch sieciowy komputera, na którym jest zainstalowany. Odczytuje z systemu operacyjnego połączenia sieciowe otwierane przez programy (adresy, porty, proces, bajty, zapytania DNS), wyświetla je, klasyfikuje, porównuje z listami reputacji i bazami geolokalizacji oraz, na Twoje żądanie, wysyła je do usług stron trzecich (VirusTotal, AbuseIPDB, Shodan, ipinfo i podobnych) za pomocą wprowadzonych przez Ciebie kluczy API. Na Twoje żądanie może też wykonywać traceroute do miejsc docelowych oraz tworzyć lub usuwać reguły Zapory Windows. Treść ruchu nie jest przechwytywana ani odszyfrowywana.

2. DOZWOLONE UŻYCIE I ODPOWIEDZIALNOŚĆ UŻYTKOWNIKA
Oprogramowanie jest przeznaczone wyłącznie do analizy, diagnostyki i zabezpieczania urządzeń, które należą do Ciebie lub co do których posiadasz wyraźne, udokumentowane i aktualne upoważnienie prawowitego właściciela lub osoby, której dane dotyczą. Wyłącznie Ty odpowiadasz za: (a) sprawdzenie, czy Twoje użycie jest zgodne z prawem w Twoim kraju i w kraju, w którym znajduje się analizowane urządzenie; (b) uzyskanie wszelkich zgód lub zezwoleń wymaganych prawem, w tym dotyczących ochrony danych osobowych, tajemnicy komunikacji, prawa pracy i przestępstw komputerowych; (c) bezpieczne przechowywanie i prawidłowe wykorzystanie zebranych danych, zapisanych sesji, zrzutów ekranu i eksportów, które mogą zawierać dane osobowe, dane uwierzytelniające lub informacje poufne. Zabronione jest używanie oprogramowania do przechwytywania, monitorowania lub szpiegowania komunikacji osób trzecich bez ich zgody, do obchodzenia zabezpieczeń, do naruszania praw innych osób lub w jakimkolwiek niezgodnym z prawem celu. Autor nie kontroluje i nie może kontrolować sposobu, w jaki z niego korzystasz.

3. BRAK GWARANCJI („TAK JAK JEST")
W MAKSYMALNYM ZAKRESIE DOZWOLONYM PRZEZ OBOWIĄZUJĄCE PRAWO PROGRAM JEST DOSTARCZANY „TAK JAK JEST" I „W MIARĘ DOSTĘPNOŚCI", BEZ JAKIEJKOLWIEK GWARANCJI, WYRAŹNEJ LUB DOROZUMIANEJ, W TYM M.IN. DOROZUMIANYCH GWARANCJI PRZYDATNOŚCI HANDLOWEJ, PRZYDATNOŚCI DO OKREŚLONEGO CELU, NIENARUSZANIA PRAW, DOKŁADNOŚCI, DOSTĘPNOŚCI I BRAKU BŁĘDÓW. CAŁE RYZYKO ZWIĄZANE Z JAKOŚCIĄ I DZIAŁANIEM OPROGRAMOWANIA PONOSISZ TY. JEŻELI OPROGRAMOWANIE OKAŻE SIĘ WADLIWE, PONOSISZ KOSZT WSZELKIEJ OBSŁUGI, NAPRAWY LUB KOREKTY. W szczególności nie gwarantuje się, że: wyświetlane połączenia są kompletne lub dokładne; klasyfikacje „zaufane"/„niezaufane", poziomy ryzyka, alerty, geolokalizacje, nazwy organizacji (ASN), wyniki odwrotnego DNS, weryfikacje podpisów cyfrowych i wyniki usług reputacji są poprawne, aktualne lub odpowiednie do podejmowania decyzji; reguły zapory utworzone w programie blokują cały i wyłącznie oczekiwany ruch bez wpływu na inne programy lub usługi; oprogramowanie jest wolne od podatności.

4. WYŁĄCZENIE ODPOWIEDZIALNOŚCI
W ŻADNYM WYPADKU, O ILE BEZWZGLĘDNIE OBOWIĄZUJĄCE PRZEPISY NIE STANOWIĄ INACZEJ, AUTOR, WSPÓŁTWÓRCY ANI DYSTRYBUTORZY OPROGRAMOWANIA NIE PONOSZĄ ODPOWIEDZIALNOŚCI WOBEC CIEBIE ANI OSÓB TRZECICH ZA JAKIEKOLWIEK SZKODY BEZPOŚREDNIE, POŚREDNIE, PRZYPADKOWE, SZCZEGÓLNE, PRZYKŁADOWE, KARNE LUB WYNIKOWE (W TYM M.IN. UTRATĘ LUB USZKODZENIE DANYCH, UTRATĘ ZYSKÓW, RENOMY LUB SZANS, PRZERWĘ W DZIAŁALNOŚCI, AWARIĘ LUB WADLIWE DZIAŁANIE KOMPUTERA, UTRATĘ ŁĄCZNOŚCI, KOSZTY USŁUG ZASTĘPCZYCH, KARY, ROSZCZENIA OSÓB TRZECICH) WYNIKAJĄCE Z UŻYCIA LUB NIEMOŻNOŚCI UŻYCIA OPROGRAMOWANIA, Z DECYZJI PODJĘTYCH NA PODSTAWIE JEGO WSKAZAŃ, ZE ZMIAN W ZAPORZE WINDOWS, Z UŻYCIA Z UPRAWNIENIAMI ADMINISTRATORA, Z UŻYCIA DANYCH I LIST POBRANYCH PRZEZ PROGRAM LUB Z WYSYŁANIA DANYCH DO USŁUG ZEWNĘTRZNYCH, NAWET JEŚLI POINFORMOWANO O MOŻLIWOŚCI TAKICH SZKÓD I NIEZALEŻNIE OD PODSTAWY ROSZCZENIA (UMOWA, CZYN NIEDOZWOLONY, ODPOWIEDZIALNOŚĆ NA ZASADZIE RYZYKA LUB INNA). W krajach, które nie dopuszczają całkowitego wyłączenia, odpowiedzialność jest ograniczona w maksymalnym dopuszczalnym zakresie.

5. DANE, PRYWATNOŚĆ I USŁUGI OSÓB TRZECICH
Oprogramowanie działa lokalnie i nie wysyła danych do autora. Zbiera metadane połączeń komputera (adresy, porty, bajty, programy, procesy, zapytania DNS) oraz, na Twoje żądanie, zrzuty ekranu; wszystko pozostaje na komputerze, w tworzonych przez Ciebie sesjach i eksportach. Opcjonalne funkcje odpytujące usługi zewnętrzne (bazy DB-IP, listy reputacji, mapy, VirusTotal, AbuseIPDB, Shodan, ipinfo, sprawdzanie Twojego publicznego IP, usługa lokalizacji Windows) przekazują tym usługom adresy IP, nazwy domen, skróty plików lub inne informacje z Twojej analizy i podlegają warunkom oraz politykom prywatności każdej usługi, które akceptujesz, korzystając z nich. Traceroute i certyfikat TLS kontaktują się bezpośrednio z analizowanymi adresami. Autor nie odpowiada za działanie tych usług, ich koszty, limity lub przerwy ani za dokładność zwracanych przez nie danych.

6. LICENCJE I KOMPONENTY OSÓB TRZECICH
Oprogramowanie jest rozpowszechniane na licencji GNU GPL v3 lub nowszej (plik LICENSE); obowiązkowe informacje o autorstwie i licencje komponentów oraz danych osób trzecich (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow i inne) znajdują się w plikach NOTICE i THIRD_PARTY_NOTICES.md. Masz obowiązek ich przestrzegać, w szczególności zakazu redystrybucji pobranych baz i list. Niniejsze warunki uzupełniają GPL i nie ograniczają jej praw do kopiowania, modyfikowania i rozpowszechniania kodu; klauzule 3 i 4 odtwarzają i uzupełniają sekcje 15 i 16 GPL v3.

7. ZMIANY, PRAWO WŁAŚCIWE I POSTANOWIENIA KOŃCOWE
Niniejsze warunki mogą być aktualizowane w kolejnych wersjach oprogramowania; przy pierwszym uruchomieniu wersji z nowymi warunkami zostaną one przedstawione ponownie. Jeśli którekolwiek postanowienie jest nieważne, pozostałe zachowują moc. Z zastrzeżeniem bezwzględnie obowiązujących przepisów chroniących Ciebie, stosuje się prawo włoskie. Oprogramowanie nie jest przeznaczone dla osób niepełnoletnich ani do zastosowań, w których awaria mogłaby spowodować obrażenia osób lub szkody w mieniu.

Naciskając „Akceptuję", potwierdzasz, że przeczytałeś(-aś) i akceptujesz wszystkie powyższe punkty, że używasz PCSnex wyłącznie na własnych urządzeniach lub za upoważnieniem oraz że bierzesz pełną odpowiedzialność za sposób, w jaki z niego korzystasz.
"""

_EL = """\
ΟΡΟΙ ΧΡΗΣΗΣ ΚΑΙ ΑΠΟΠΟΙΗΣΗ ΕΥΘΥΝΗΣ — PCSnex
Έκδοση {v} της {d}

Διαβάστε προσεκτικά. Πατώντας «Αποδέχομαι» δηλώνετε ότι διαβάσατε, κατανοήσατε και αποδέχεστε πλήρως τους παρόντες όρους. Αν δεν τους αποδέχεστε, πατήστε «Απορρίπτω»: το πρόγραμμα κλείνει και δεν μπορείτε να το χρησιμοποιήσετε.

1. ΤΙ ΕΙΝΑΙ ΤΟ PCSNEX
Το PCSnex είναι πρόγραμμα για Windows που αναλύει τη δικτυακή κίνηση του υπολογιστή στον οποίο είναι εγκατεστημένο. Διαβάζει από το λειτουργικό σύστημα τις δικτυακές συνδέσεις που ανοίγουν τα προγράμματα (διευθύνσεις, θύρες, διεργασία, bytes, ερωτήματα DNS), τις εμφανίζει, τις ταξινομεί, τις συγκρίνει με λίστες φήμης και βάσεις γεωεντοπισμού και, αν το ζητήσετε, τις στέλνει σε υπηρεσίες τρίτων (VirusTotal, AbuseIPDB, Shodan, ipinfo και παρόμοιες) μέσω των κλειδιών API που εισάγετε. Κατόπιν αιτήματός σας μπορεί επίσης να εκτελεί traceroute προς τους προορισμούς και να δημιουργεί ή να αφαιρεί κανόνες του Τείχους προστασίας των Windows. Το περιεχόμενο της κίνησης δεν καταγράφεται ούτε αποκρυπτογραφείται.

2. ΕΠΙΤΡΕΠΟΜΕΝΗ ΧΡΗΣΗ ΚΑΙ ΕΥΘΥΝΗ ΤΟΥ ΧΡΗΣΤΗ
Το λογισμικό προορίζεται αποκλειστικά για ανάλυση, διάγνωση και ασφάλεια συσκευών που σας ανήκουν ή για τις οποίες έχετε ρητή, τεκμηριωμένη και ισχύουσα εξουσιοδότηση του νόμιμου ιδιοκτήτη ή του υποκειμένου των δεδομένων. Είστε ο μόνος υπεύθυνος για: (α) να ελέγξετε ότι η χρήση σας είναι νόμιμη στη χώρα σας και στη χώρα όπου βρίσκεται η αναλυόμενη συσκευή· (β) να λάβετε κάθε συγκατάθεση ή άδεια που απαιτεί ο νόμος, συμπεριλαμβανομένων εκείνων για την προστασία προσωπικών δεδομένων, το απόρρητο των επικοινωνιών, το εργατικό δίκαιο και τα εγκλήματα πληροφορικής· (γ) να φυλάσσετε και να χρησιμοποιείτε σωστά τα συλλεγόμενα δεδομένα, τις αποθηκευμένες συνεδρίες, τα στιγμιότυπα οθόνης και τις εξαγωγές, που μπορεί να περιέχουν προσωπικά δεδομένα, διαπιστευτήρια ή εμπιστευτικές πληροφορίες. Απαγορεύεται η χρήση του λογισμικού για υποκλοπή, παρακολούθηση ή κατασκοπεία επικοινωνιών τρίτων χωρίς τη συγκατάθεσή τους, για παράκαμψη μέτρων ασφαλείας, για παραβίαση δικαιωμάτων άλλων ή για οποιονδήποτε παράνομο σκοπό. Ο δημιουργός δεν ελέγχει και δεν μπορεί να ελέγξει τη χρήση που κάνετε.

3. ΚΑΜΙΑ ΕΓΓΥΗΣΗ («ΩΣ ΕΧΕΙ»)
ΣΤΟ ΜΕΓΙΣΤΟ ΒΑΘΜΟ ΠΟΥ ΕΠΙΤΡΕΠΕΙ Ο ΙΣΧΥΩΝ ΝΟΜΟΣ, ΤΟ ΠΡΟΓΡΑΜΜΑ ΠΑΡΕΧΕΤΑΙ «ΩΣ ΕΧΕΙ» ΚΑΙ «ΩΣ ΔΙΑΘΕΣΙΜΟ», ΧΩΡΙΣ ΚΑΝΕΝΟΣ ΕΙΔΟΥΣ ΕΓΓΥΗΣΗ, ΡΗΤΗ Ή ΣΙΩΠΗΡΗ, ΣΥΜΠΕΡΙΛΑΜΒΑΝΟΜΕΝΩΝ, ΕΝΔΕΙΚΤΙΚΑ, ΤΩΝ ΣΙΩΠΗΡΩΝ ΕΓΓΥΗΣΕΩΝ ΕΜΠΟΡΕΥΣΙΜΟΤΗΤΑΣ, ΚΑΤΑΛΛΗΛΟΤΗΤΑΣ ΓΙΑ ΣΥΓΚΕΚΡΙΜΕΝΟ ΣΚΟΠΟ, ΜΗ ΠΡΟΣΒΟΛΗΣ ΔΙΚΑΙΩΜΑΤΩΝ, ΑΚΡΙΒΕΙΑΣ, ΔΙΑΘΕΣΙΜΟΤΗΤΑΣ ΚΑΙ ΑΠΟΥΣΙΑΣ ΣΦΑΛΜΑΤΩΝ. ΟΛΟΣ Ο ΚΙΝΔΥΝΟΣ ΩΣ ΠΡΟΣ ΤΗΝ ΠΟΙΟΤΗΤΑ ΚΑΙ ΤΗΝ ΑΠΟΔΟΣΗ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ ΒΑΡΥΝΕΙ ΕΣΑΣ. ΑΝ ΤΟ ΛΟΓΙΣΜΙΚΟ ΑΠΟΔΕΙΧΘΕΙ ΕΛΑΤΤΩΜΑΤΙΚΟ, ΑΝΑΛΑΜΒΑΝΕΤΕ ΤΟ ΚΟΣΤΟΣ ΚΑΘΕ ΥΠΟΣΤΗΡΙΞΗΣ, ΕΠΙΣΚΕΥΗΣ Ή ΔΙΟΡΘΩΣΗΣ. Ειδικότερα δεν εγγυάται ότι: οι συνδέσεις που εμφανίζονται είναι πλήρεις ή ακριβείς· οι κατατάξεις «έμπιστο»/«μη έμπιστο», τα επίπεδα κινδύνου, οι ειδοποιήσεις, οι γεωεντοπισμοί, τα ονόματα οργανισμών (ASN), τα αποτελέσματα αντίστροφου DNS, οι έλεγχοι ψηφιακών υπογραφών και τα αποτελέσματα των υπηρεσιών φήμης είναι σωστά, επίκαιρα ή κατάλληλα για τη λήψη αποφάσεων· οι κανόνες τείχους προστασίας που δημιουργούνται με το πρόγραμμα αποκλείουν όλη και μόνο την αναμενόμενη κίνηση χωρίς επιπτώσεις σε άλλα προγράμματα ή υπηρεσίες· το λογισμικό είναι απαλλαγμένο από ευπάθειες.

4. ΑΠΟΠΟΙΗΣΗ ΕΥΘΥΝΗΣ
ΣΕ ΚΑΜΙΑ ΠΕΡΙΠΤΩΣΗ, ΕΚΤΟΣ ΑΝ ΟΡΙΖΕΤΑΙ ΔΙΑΦΟΡΕΤΙΚΑ ΑΠΟ ΑΝΑΓΚΑΣΤΙΚΟ ΔΙΚΑΙΟ, Ο ΔΗΜΙΟΥΡΓΟΣ, ΟΙ ΣΥΝΕΡΓΑΤΕΣ Ή ΟΙ ΔΙΑΝΟΜΕΙΣ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ ΔΕΝ ΕΥΘΥΝΟΝΤΑΙ ΑΠΕΝΑΝΤΙ ΣΑΣ Ή ΑΠΕΝΑΝΤΙ ΣΕ ΤΡΙΤΟΥΣ ΓΙΑ ΟΠΟΙΑΔΗΠΟΤΕ ΑΜΕΣΗ, ΕΜΜΕΣΗ, ΤΥΧΑΙΑ, ΕΙΔΙΚΗ, ΠΑΡΑΔΕΙΓΜΑΤΙΚΗ, ΤΙΜΩΡΗΤΙΚΗ Ή ΑΠΟΘΕΤΙΚΗ ΖΗΜΙΑ (ΣΥΜΠΕΡΙΛΑΜΒΑΝΟΜΕΝΗΣ, ΧΩΡΙΣ ΠΕΡΙΟΡΙΣΜΟ, ΤΗΣ ΑΠΩΛΕΙΑΣ Ή ΑΛΛΟΙΩΣΗΣ ΔΕΔΟΜΕΝΩΝ, ΤΗΣ ΑΠΩΛΕΙΑΣ ΚΕΡΔΩΝ, ΦΗΜΗΣ Ή ΕΥΚΑΙΡΙΩΝ, ΤΗΣ ΔΙΑΚΟΠΗΣ ΔΡΑΣΤΗΡΙΟΤΗΤΑΣ, ΤΗΣ ΒΛΑΒΗΣ Ή ΔΥΣΛΕΙΤΟΥΡΓΙΑΣ ΤΟΥ ΥΠΟΛΟΓΙΣΤΗ, ΤΗΣ ΑΠΩΛΕΙΑΣ ΣΥΝΔΕΣΙΜΟΤΗΤΑΣ, ΤΟΥ ΚΟΣΤΟΥΣ ΥΠΟΚΑΤΑΣΤΑΤΩΝ ΥΠΗΡΕΣΙΩΝ, ΠΡΟΣΤΙΜΩΝ, ΑΞΙΩΣΕΩΝ ΤΡΙΤΩΝ) ΠΟΥ ΠΡΟΚΥΠΤΕΙ ΑΠΟ ΤΗ ΧΡΗΣΗ Ή ΤΗΝ ΑΔΥΝΑΜΙΑ ΧΡΗΣΗΣ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ, ΑΠΟ ΑΠΟΦΑΣΕΙΣ ΠΟΥ ΕΛΗΦΘΗΣΑΝ ΒΑΣΕΙ ΤΩΝ ΕΝΔΕΙΞΕΩΝ ΤΟΥ, ΑΠΟ ΑΛΛΑΓΕΣ ΣΤΟ ΤΕΙΧΟΣ ΠΡΟΣΤΑΣΙΑΣ ΤΩΝ WINDOWS, ΑΠΟ ΤΗ ΧΡΗΣΗ ΜΕ ΔΙΚΑΙΩΜΑΤΑ ΔΙΑΧΕΙΡΙΣΤΗ, ΑΠΟ ΤΗ ΧΡΗΣΗ ΔΕΔΟΜΕΝΩΝ ΚΑΙ ΛΙΣΤΩΝ ΠΟΥ ΚΑΤΕΒΑΣΕ ΤΟ ΠΡΟΓΡΑΜΜΑ Ή ΑΠΟ ΤΗΝ ΑΠΟΣΤΟΛΗ ΔΕΔΟΜΕΝΩΝ ΣΕ ΕΞΩΤΕΡΙΚΕΣ ΥΠΗΡΕΣΙΕΣ, ΑΚΟΜΗ ΚΑΙ ΑΝ ΕΧΕΙ ΓΙΝΕΙ ΓΝΩΣΤΗ Η ΠΙΘΑΝΟΤΗΤΑ ΤΕΤΟΙΩΝ ΖΗΜΙΩΝ ΚΑΙ ΑΝΕΞΑΡΤΗΤΑ ΑΠΟ ΤΗ ΝΟΜΙΚΗ ΒΑΣΗ ΤΗΣ ΑΞΙΩΣΗΣ (ΣΥΜΒΑΣΗ, ΑΔΙΚΟΠΡΑΞΙΑ, ΑΝΤΙΚΕΙΜΕΝΙΚΗ ΕΥΘΥΝΗ Ή ΑΛΛΗ). Στις χώρες που δεν επιτρέπουν πλήρη αποκλεισμό, η ευθύνη περιορίζεται στον μέγιστο επιτρεπτό βαθμό.

5. ΔΕΔΟΜΕΝΑ, ΑΠΟΡΡΗΤΟ ΚΑΙ ΥΠΗΡΕΣΙΕΣ ΤΡΙΤΩΝ
Το λογισμικό λειτουργεί τοπικά και δεν στέλνει δεδομένα στον δημιουργό. Συλλέγει μεταδεδομένα των συνδέσεων του υπολογιστή (διευθύνσεις, θύρες, bytes, προγράμματα, διεργασίες, ερωτήματα DNS) και, κατόπιν αιτήματός σας, στιγμιότυπα οθόνης· όλα μένουν στον υπολογιστή, στις συνεδρίες και στις εξαγωγές που δημιουργείτε. Οι προαιρετικές λειτουργίες που ερωτούν εξωτερικές υπηρεσίες (βάσεις DB-IP, λίστες φήμης, χάρτες, VirusTotal, AbuseIPDB, Shodan, ipinfo, αναζήτηση της δημόσιας IP σας, υπηρεσία θέσης των Windows) διαβιβάζουν σε αυτές διευθύνσεις IP, ονόματα τομέων, αποτυπώματα αρχείων ή άλλες πληροφορίες της ανάλυσής σας και υπόκεινται στους όρους και στις πολιτικές απορρήτου κάθε υπηρεσίας, τους οποίους αποδέχεστε χρησιμοποιώντας τες. Το traceroute και το πιστοποιητικό TLS επικοινωνούν απευθείας με τις διευθύνσεις που αναλύονται. Ο δημιουργός δεν ευθύνεται για τη συμπεριφορά αυτών των υπηρεσιών, το κόστος, τα όρια ή τις διακοπές τους, ούτε για την ακρίβεια των δεδομένων που επιστρέφουν.

6. ΑΔΕΙΕΣ ΚΑΙ ΣΤΟΙΧΕΙΑ ΤΡΙΤΩΝ
Το λογισμικό διανέμεται υπό την άδεια GNU GPL v3 ή νεότερη (αρχείο LICENSE)· οι υποχρεωτικές αναφορές και οι άδειες των στοιχείων και δεδομένων τρίτων (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow και άλλα) βρίσκονται στα NOTICE και THIRD_PARTY_NOTICES.md. Οφείλετε να τις τηρείτε, ιδίως την απαγόρευση αναδιανομής των βάσεων και λιστών που κατεβάσατε. Οι παρόντες όροι προστίθενται στη GPL και δεν περιορίζουν τα δικαιώματα αντιγραφής, τροποποίησης και αναδιανομής του κώδικα· οι ρήτρες 3 και 4 αναπαράγουν και συμπληρώνουν τις ενότητες 15 και 16 της GPL v3.

7. ΤΡΟΠΟΠΟΙΗΣΕΙΣ, ΕΦΑΡΜΟΣΤΕΟ ΔΙΚΑΙΟ ΚΑΙ ΤΕΛΙΚΕΣ ΡΗΤΡΕΣ
Οι παρόντες όροι μπορεί να ενημερωθούν σε επόμενες εκδόσεις του λογισμικού· στο πρώτο άνοιγμα έκδοσης με νέους όρους θα σας ζητηθεί ξανά η αποδοχή. Αν κάποια ρήτρα είναι άκυρη, οι υπόλοιπες παραμένουν σε ισχύ. Με την επιφύλαξη αναγκαστικών διατάξεων για την προστασία σας, εφαρμόζεται το ιταλικό δίκαιο. Το λογισμικό δεν προορίζεται για ανηλίκους ούτε για χρήσεις στις οποίες μια δυσλειτουργία θα μπορούσε να προκαλέσει βλάβη σε πρόσωπα ή πράγματα.

Πατώντας «Αποδέχομαι» επιβεβαιώνετε ότι διαβάσατε και αποδέχεστε όλα τα παραπάνω σημεία, ότι χρησιμοποιείτε το PCSnex μόνο σε δικές σας συσκευές ή με εξουσιοδότηση και ότι αναλαμβάνετε κάθε ευθύνη για τη χρήση που κάνετε.
"""

_SQ = """\
KUSHTET E PËRDORIMIT DHE PËRJASHTIMI I PËRGJEGJËSISË — PCSnex
Versioni {v} i datës {d}

Lexoni me kujdes. Duke shtypur "Pranoj" deklaroni se i keni lexuar, kuptuar dhe pranuar plotësisht këto kushte. Nëse nuk i pranoni, shtypni "Refuzoj": programi mbyllet dhe nuk mund ta përdorni.

1. ÇFARË ËSHTË PCSNEX
PCSnex është një program për Windows që analizon trafikun e rrjetit të PC-së ku është instaluar. Lexon nga sistemi operativ lidhjet e rrjetit që hapin programet (adresat, portat, procesi, bajtet, kërkesat DNS), i shfaq, i klasifikon, i krahason me listat e reputacionit dhe bazat e gjeolokalizimit dhe, nëse e kërkoni, i dërgon te shërbime të palëve të treta (VirusTotal, AbuseIPDB, Shodan, ipinfo e të ngjashme) nëpërmjet çelësave API që futni ju. Me kërkesën tuaj mund të ekzekutojë edhe traceroute drejt destinacioneve dhe të krijojë ose heqë rregulla të murit mbrojtës të Windows. Përmbajtja e trafikut nuk kapet dhe nuk deshifrohet.

2. PËRDORIMI I LEJUAR DHE PËRGJEGJËSIA E PËRDORUESIT
Softueri është i destinuar ekskluzivisht për analizën, diagnostikimin dhe sigurinë e pajisjeve që ju përkasin ose për të cilat keni një autorizim të shprehur, të dokumentuar dhe të vlefshëm nga pronari i ligjshëm ose personi i interesuar. Ju jeni i vetmi përgjegjës për: (a) të verifikoni që përdorimi juaj është i ligjshëm në vendin tuaj dhe në vendin ku ndodhet pajisja e analizuar; (b) të merrni çdo pëlqim ose autorizim të kërkuar nga ligji, përfshirë ato për mbrojtjen e të dhënave personale, fshehtësinë e komunikimeve, të drejtën e punës dhe krimet kompjuterike; (c) të ruani dhe të përdorni saktë të dhënat e mbledhura, sesionet e ruajtura, pamjet e ekranit dhe eksportimet, që mund të përmbajnë të dhëna personale, kredenciale ose informacione konfidenciale. Ndalohet përdorimi i softuerit për të përgjuar, mbikëqyrur ose spiunuar komunikimet e të tretëve pa pëlqimin e tyre, për të anashkaluar masa sigurie, për të shkelur të drejtat e të tjerëve ose për çfarëdo qëllimi të paligjshëm. Autori nuk e kontrollon dhe nuk mund ta kontrollojë përdorimin që bëni.

3. ASNJË GARANCI ("SIÇ ËSHTË")
NË MASËN MAKSIMALE TË LEJUAR NGA LIGJI I ZBATUESHËM, PROGRAMI OFROHET "SIÇ ËSHTË" DHE "SIÇ ËSHTË I DISPONUESHËM", PA ASNJË LLOJ GARANCIE, TË SHPREHUR OSE TË NËNKUPTUAR, PËRFSHIRË, POR PA U KUFIZUAR NË TO, GARANCITË E NËNKUPTUARA TË TREGTUESHMËRISË, PËRSHTATSHMËRISË PËR NJË QËLLIM TË CAKTUAR, MOSSHKELJES, SAKTËSISË, DISPONUESHMËRISË DHE MUNGESËS SË GABIMEVE. I GJITHË RREZIKU LIDHUR ME CILËSINË DHE PERFORMANCËN E SOFTUERIT ËSHTË I JUAJI. NËSE SOFTUERI RREZULTON I DEFEKTSHËM, JU MERRNI PËRSIPËR KOSTON E ÇDO ASISTENCE, RIPARIMI OSE KORRIGJIMI. Në veçanti nuk garantohet që: lidhjet e shfaqura të jenë të plota ose të sakta; klasifikimet "e besuar"/"jo e besuar", nivelet e rrezikut, sinjalizimet, gjeolokalizimet, emrat e organizatave (ASN), rezultatet e DNS-së së kundërt, verifikimet e nënshkrimeve dixhitale dhe rezultatet e shërbimeve të reputacionit të jenë të sakta, të përditësuara ose të përshtatshme për të marrë vendime; rregullat e murit mbrojtës të krijuara me programin të bllokojnë gjithë dhe vetëm trafikun e pritur pa ndikuar te programe ose shërbime të tjera; softueri të jetë pa dobësi.

4. PËRJASHTIMI I PËRGJEGJËSISË
NË ASNJË RAST, PËRVEÇ KUR LIGJI I DETYRUESHËM PARASHIKON NDRYSHE, AUTORI, BASHKËPUNËTORËT OSE SHPËRNDARËSIT E SOFTUERIT NUK DO TË JENË PËRGJEGJËS NDAJ JUSH OSE NDAJ PALËVE TË TRETA PËR ÇFARËDO DËMI TË DREJTPËRDREJTË, TË TËRTHORTË, TË RASTËSISHËM, TË VEÇANTË, SHEMBULLOR, NDËSHKUES OSE PASUES (PËRFSHIRË, PA KUFIZIM, HUMBJEN OSE DËMTIMIN E TË DHËNAVE, HUMBJEN E FITIMEVE, TË REPUTACIONIT OSE TË MUNDËSIVE, NDËRPRERJEN E VEPRIMTARISË, PRISHJEN OSE KEQFUNKSIONIMIN E PC-SË, HUMBJEN E LIDHSHMËRISË, KOSTON E SHËRBIMEVE ZËVENDËSUESE, GJOBAT, PRETENDIMET E PALËVE TË TRETA) QË RRJEDHIN NGA PËRDORIMI OSE PAMUNDËSIA PËR TË PËRDORUR SOFTUERIN, NGA VENDIMET E MARRA MBI BAZËN E TREGUESVE TË TIJ, NGA NDRYSHIMET NË MURIN MBROJTËS TË WINDOWS, NGA PËRDORIMI ME TË DREJTA ADMINISTRATORI, NGA PËRDORIMI I TË DHËNAVE DHE LISTAVE TË SHKARKUARA NGA PROGRAMI OSE NGA DËRGIMI I TË DHËNAVE TE SHËRBIME TË JASHTME, EDHE NËSE ËSHTË NJOFTUAR MUNDËSIA E DËMEVE TË TILLA DHE PAVARËSISHT BAZËS LIGJORE TË PRETENDIMIT (KONTRATË, SHKELJE, PËRGJEGJËSI OBJEKTIVE OSE TJETËR). Në vendet që nuk e lejojnë përjashtimin e plotë, përgjegjësia kufizohet në masën maksimale të lejuar.

5. TË DHËNAT, PRIVATËSIA DHE SHËRBIMET E PALËVE TË TRETA
Softueri funksionon lokalisht dhe nuk i dërgon të dhëna autorit. Mbledh metadata të lidhjeve të PC-së (adresat, portat, bajtet, programet, proceset, kërkesat DNS) dhe, me kërkesën tuaj, pamje ekrani; gjithçka mbetet në PC, në sesionet dhe eksportet që krijoni. Funksionet opsionale që pyesin shërbime të jashtme (bazat DB-IP, listat e reputacionit, hartat, VirusTotal, AbuseIPDB, Shodan, ipinfo, kërkimi i IP-së suaj publike, shërbimi i vendndodhjes së Windows) u transmetojnë atyre shërbimeve adresa IP, emra domenesh, gjurmë skedarësh ose informacione të tjera të analizës suaj dhe u nënshtrohen kushteve dhe politikave të privatësisë së secilit shërbim, që i pranoni duke i përdorur. Traceroute dhe certifikata TLS kontaktojnë drejtpërdrejt adresat e analizuara. Autori nuk është përgjegjës për sjelljen e këtyre shërbimeve, kostot, kufijtë ose ndërprerjet e tyre, as për saktësinë e të dhënave që kthejnë.

6. LICENCAT DHE KOMPONENTËT E PALËVE TË TRETA
Softueri shpërndahet nën licencën GNU GPL v3 ose më të re (skedari LICENSE); atribuimet e detyrueshme dhe licencat e komponentëve dhe të dhënave të palëve të treta (DB-IP CC BY 4.0, Natural Earth, CustomTkinter, Pillow dhe të tjera) janë në NOTICE dhe THIRD_PARTY_NOTICES.md. Jeni të detyruar t'i respektoni, veçanërisht ndalimin e rishpërndarjes së bazave dhe listave të shkarkuara. Këto kushte u shtohen kushteve të GPL dhe nuk kufizojnë të drejtat e saj për kopjimin, modifikimin dhe rishpërndarjen e kodit; klauzolat 3 dhe 4 riprodhojnë dhe plotësojnë seksionet 15 dhe 16 të GPL v3.

7. NDRYSHIMET, LIGJI I ZBATUESHËM DHE DISPOZITAT PËRFUNDIMTARE
Këto kushte mund të përditësohen në versionet e mëvonshme të softuerit; në hapjen e parë të një versioni me kushte të reja do t'ju kërkohen përsëri. Nëse një pikë është e pavlefshme, të tjerat mbeten në fuqi. Me përjashtim të normave të detyrueshme në mbrojtjen tuaj, zbatohet ligji italian. Softueri nuk është i destinuar për të miturit as për përdorime ku një mosfunksionim mund të shkaktojë dëme ndaj personave ose sendeve.

Duke shtypur "Pranoj" konfirmoni se i keni lexuar dhe pranuar të gjitha pikat e mësipërme, se e përdorni PCSnex vetëm në pajisjet tuaja ose me autorizim, dhe se merrni përsipër çdo përgjegjësi për përdorimin që bëni.
"""

TEXTS = {"it": _IT, "en": _EN, "de": _DE, "fr": _FR, "es": _ES, "nl": _NL, "pl": _PL, "el": _EL, "sq": _SQ}

# etichette dei pulsanti, nella lingua dei termini (non passano da tr: devono seguire la lingua scelta nella finestra)
LABELS = {
    "it": ("Termini d'uso", "Accetto", "Rifiuto", "Scegli la lingua", "Leggi i termini fino in fondo: con Rifiuto il programma si chiude."),
    "en": ("Terms of use", "I accept", "I decline", "Choose your language", "Read the terms to the end: with Decline the program closes."),
    "de": ("Nutzungsbedingungen", "Ich akzeptiere", "Ich lehne ab", "Sprache wählen", "Lesen Sie die Bedingungen bis zum Ende: mit Ablehnen wird das Programm beendet."),
    "fr": ("Conditions d'utilisation", "J'accepte", "Je refuse", "Choisissez la langue", "Lisez les conditions jusqu'au bout : avec Refuser, le programme se ferme."),
    "es": ("Términos de uso", "Acepto", "Rechazo", "Elija el idioma", "Lea los términos hasta el final: con Rechazo el programa se cierra."),
    "nl": ("Gebruiksvoorwaarden", "Ik accepteer", "Ik weiger", "Kies uw taal", "Lees de voorwaarden tot het einde: met Weigeren sluit het programma af."),
    "pl": ("Warunki użytkowania", "Akceptuję", "Odrzucam", "Wybierz język", "Przeczytaj warunki do końca: po Odrzucam program się zamknie."),
    "el": ("Όροι χρήσης", "Αποδέχομαι", "Απορρίπτω", "Επιλέξτε γλώσσα", "Διαβάστε τους όρους μέχρι το τέλος: με Απορρίπτω το πρόγραμμα κλείνει."),
    "sq": ("Kushtet e përdorimit", "Pranoj", "Refuzoj", "Zgjidhni gjuhën", "Lexoni kushtet deri në fund: me Refuzoj programi mbyllet."),
}


def text(lang: str) -> str:
    """Il testo completo dei termini nella lingua (italiano se la lingua non c'e')."""
    return TEXTS.get(lang, _IT).format(v=TERMS_VERSION, d=TERMS_DATE)


def labels(lang: str) -> tuple[str, str, str, str, str]:
    """(titolo, Accetto, Rifiuto, Scegli la lingua, nota) nella lingua."""
    return LABELS.get(lang, LABELS["it"])


def markdown() -> str:
    """TERMS.md: tutte le lingue, una sezione per lingua."""
    from .i18n import LANGUAGES
    out = ["# PCSnex — Terms of use / Termini d'uso", "",
           f"Version {TERMS_VERSION} ({TERMS_DATE}). Generated from `pcsnex/terms.py` "
           "(`python -m pcsnex.terms > TERMS.md`). The program shows these terms in the chosen "
           "language on first launch and keeps the acceptance (version and date) in `config.json`; they are "
           "shown again when the version changes. Also available from the *Info e licenze* window.", ""]
    for code in ("it", "en", "de", "fr", "es", "nl", "pl", "el", "sq"):
        out += [f"## {LANGUAGES[code]} ({code})", "", "```text", text(code).rstrip(), "```", ""]
    return "\n".join(out)


if __name__ == "__main__":
    import sys
    sys.stdout.write(markdown())
