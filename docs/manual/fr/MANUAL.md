# PCSnex — Manuel d'utilisation

PCSnex montre, en temps réel, à quels serveurs ce PC se connecte : quel programme, quel domaine, quelle IP, dans quel pays, avec combien de trafic. Les connexions sont regroupées par programme (Chrome, Edge, OneDrive, les services de Windows…). Seules les métadonnées des connexions sont lues : le contenu du trafic n'est ni capturé ni déchiffré.

Les numéros orange sur les images correspondent aux listes numérotées du texte.

## Sommaire

1. [Avant de commencer](#1-avant-de-commencer)
2. [Premier lancement : langue et conditions d'utilisation](#2-premier-lancement--langue-et-conditions-dutilisation)
3. [Réglages](#3-réglages)
4. [La fenêtre principale](#4-la-fenêtre-principale)
5. [Démarrer et arrêter la surveillance](#5-démarrer-et-arrêter-la-surveillance)
6. [Non fiables et Fiables](#6-non-fiables-et-fiables)
7. [L'échelle de dangerosité](#7-léchelle-de-dangerosité)
8. [Détails et Détail IP](#8-détails-et-détail-ip)
9. [Carte](#9-carte)
10. [Graphe](#10-graphe)
11. [Chronologie](#11-chronologie)
12. [DNS](#12-dns)
13. [Alertes](#13-alertes)
14. [Ports](#14-ports)
15. [Profil du programme](#15-profil-du-programme)
16. [Traceroute](#16-traceroute)
17. [Sessions, relecture, signets et rapports](#17-sessions-relecture-signets-et-rapports)
18. [Exporter les données et Tout effacer](#18-exporter-les-données-et-tout-effacer)
19. [Panneaux détachés](#19-panneaux-détachés)
20. [Infos et licences](#20-infos-et-licences)
21. [Problèmes fréquents](#21-problèmes-fréquents)

---

## 1. Avant de commencer

Il vous faut un PC sous Windows 10 ou 11. PCSnex n'installe rien dans le système ni aucun pilote.

PCSnex fonctionne de deux façons :

- **sans droits d'administrateur**, il voit chaque connexion TCP avec le programme qui l'a ouverte ;
- **en administrateur**, il voit aussi le **trafic de chaque connexion** (octets entrants et sortants), les **flux UDP** (QUIC, DNS, VoIP, jeux…) et les **requêtes DNS de chaque programme**. Il utilise pour cela Event Tracing for Windows, en lecture seule.

Le bouton **🛡 Redémarrer en administrateur** dans la colonne de gauche relance le programme avec les droits d'administrateur (Windows demande une confirmation). Quand PCSnex est déjà administrateur, le bouton n'apparaît pas.

## 2. Premier lancement : langue et conditions d'utilisation

Au premier lancement apparaît une fenêtre qu'on ne peut ni fermer ni mettre derrière les autres.

![Choix de la langue](01-language.png)

1. **Choisissez la langue** : italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά ou Shqip. Elle peut être changée plus tard dans l'onglet Réglages.

![Conditions d'utilisation](02-terms.png)

1. **Lisez les conditions d'utilisation** dans la langue choisie.
2. **J'accepte** ne s'active qu'après avoir fait défiler le texte jusqu'au bout. **Je refuse** ferme le programme.

L'acceptation est enregistrée : la fenêtre ne revient que si les conditions changent de version. Les conditions se relisent depuis [Infos et licences](#20-infos-et-licences).

## 3. Réglages

L'onglet **Réglages** rassemble les options et les téléchargements. Chaque téléchargement ne démarre que lorsque vous appuyez sur son bouton et peut être arrêté avec **Interrompre**.

![Réglages](18-config.png)

1. **Votre position** — le point d'où partent les lignes sur la carte et le pays utilisé par l'échelle de dangerosité. Le plus précis est **⌖ Depuis Windows (Wi-Fi/GPS)**, qui utilise le service de localisation de Windows (en général à 100 m près). Au premier lancement PCSnex la demande tout seul. Sinon : clic droit sur la carte › **Définir ma position ici**, les champs LATITUDE, LONGITUDE et NOM avec **Enregistrer la position**, ou **Détecter depuis mon IP publique** (seulement indicatif).
2. **Base des villes des IP · DB-IP City Lite** — associe chaque IP à sa ville pour la dessiner sur la carte. **Télécharger / mettre à jour**, ou **Choisir un fichier .mmdb…**.
3. **Carte vectorielle · niveau ville** — **Télécharger la carte** installe la carte détaillée (côtes, fleuves, frontières, noms des villes) ; sans elle, on voit la version de base incluse. **Carte sombre** change les couleurs.

Plus bas :

- **Organisations des IP · DB-IP ASN Lite** — l'organisation qui gère chaque IP (Google, Microsoft, un hébergeur inconnu…). C'est la base du Graphe et de la colonne Org / ASN.
- **Listes de réputation** — listes de blocage publiques de trackers, malwares, nœuds de sortie **Tor** et indications sur les fournisseurs **VPN**.
- **Détail IP · plages cloud** et **services avec clé API** — listes des plages cloud, autorisation du contact actif (certificat TLS) et clés facultatives pour VirusTotal, AbuseIPDB, Shodan et ipinfo.io. La clé VirusTotal sert aussi à la réputation des programmes (voir le [chapitre 15](#15-profil-du-programme)).

![Réglages, seconde partie](19-config-2.png)

1. **Pare-feu Windows · règles PCSnex** — la liste des règles créées avec *Bloquer dans le pare-feu*. Leurs noms commencent tous par "PCSnex - " et elles ne bloquent que le trafic sortant. Sélectionnez une règle et appuyez sur **Débloquer la sélection** pour la retirer.
2. **Tout débloquer** retire d'un coup toutes les règles créées par PCSnex.
3. **Langue · Language** — la langue de l'interface.
4. **Rechercher des mises à jour** vérifie, seulement quand vous appuyez, s'il existe une version plus récente et affiche le lien. Rien n'est téléchargé.

## 4. La fenêtre principale

![Fenêtre principale](03-main.png)

1. **▶ Start monitor** démarre la surveillance ; pendant qu'elle tourne, le même bouton devient **■ Stop monitor**. Surveillance arrêtée, **🗑 Tout effacer** apparaît dessous.
2. **🔖 Signet** (seulement pendant la surveillance) marque un moment de la session avec une note (voir le [chapitre 17](#17-sessions-relecture-signets-et-rapports)).
3. **Données :** **Exporter CSV · JSON · pcapng**, **Rapport HTML**, **Rapport PDF** et **Ouvrir le dossier d'export**.
4. **📖 Manuel** ouvre ce manuel dans la langue de l'interface. Dans la fenêtre du manuel, la zone de recherche (**Ctrl+F**) surligne toutes les occurrences : **Entrée** ou **F3** passe à la suivante, **Maj+Entrée** à la précédente, **Échap** vide la recherche.
5. **Options :** **Masquer les requêtes DNS** (retire les lignes qui ne sont que des requêtes DNS), **Adresses locales sur graphe et carte** (montre ou cache le réseau domestique et les routeurs locaux des traceroutes ; les tableaux montrent toujours tout), **DNS inverse des IP** (cherche un nom pour les IP qui n'en ont pas), **Mettre la vue en pause** (fige les listes pour les lire tranquillement).
6. **État :** les voyants PC, ADMIN, DNS, BYTES et STREAM indiquent ce que la surveillance voit : par exemple *ETW : trafic et UDP* en administrateur, *administrateur requis* sinon.
7. **Compteurs :** Connexions, Destinations, Non fiables, Fiables, Trafic par seconde.
8. **Onglets :** Réglages, Non fiables, Fiables, Carte, Graphe, Chronologie, DNS, Alertes, Ports, Sessions. Le nombre à côté du nom compte les éléments.
9. **Filtrer domaine, IP ou app** (**Ctrl+F**) et le menu **TRIER**.
10. **Détails** de la ligne sélectionnée, avec les boutons **⛔** (bloquer dans le pare-feu), **⤳ Trace** (traceroute) et **Détail IP**.
11. **Journal** avec les messages du programme et les alertes les plus importantes.

En haut à gauche figure le nom du PC ; la barre du bas affiche le message d'état, le système d'exploitation, **F5 actualiser l'état** et le lien **Infos et licences**.

## 5. Démarrer et arrêter la surveillance

1. Appuyez sur **▶ Start monitor**. Les connexions apparaissent aussitôt dans les listes, regroupées par destination, avec le programme qui les a ouvertes.
2. Utilisez le PC comme d'habitude : chaque programme qui se connecte à internet apparaît avec ses destinations.
3. Appuyez sur **■ Stop monitor** pour terminer. La session est enregistrée dans l'onglet [Sessions](#17-sessions-relecture-signets-et-rapports).

Le nom du programme est celui de l'exécutable (chrome.exe, onedrive.exe…). Les services de Windows, qui tournent tous dans *svchost.exe*, apparaissent avec le vrai nom du service : par exemple *Client DNS* ou *Windows Update*.

## 6. Non fiables et Fiables

Chaque destination (un domaine, ou une IP quand le nom est inconnu) est dans l'une des deux listes : **Non fiables** (toute nouvelle destination commence ici) et **Fiables** (celles que vous avez marquées comme fiables).

![Destinations non fiables](04-untrusted.png)

1. **✓ TRUST** dans la première colonne place la destination parmi les fiables.
2. La **couleur** de la ligne est la dangerosité (voir le [chapitre 7](#7-léchelle-de-dangerosité)) ; le point ● indique des connexions encore ouvertes.
3. **Org / ASN** — l'organisation qui gère l'IP.
4. **Rep.** — le badge des listes de réputation : *tracker*, *malware*, *tor* ou *vpn*.

Les autres colonnes : IP résolues, Ports, App, Conn (nombre de connexions), Trafic, Première et Dernière (heures). Clic sur le titre d'une colonne pour trier A-Z, un autre clic pour Z-A.

![Destinations fiables](05-trusted.png)

1. **✕ UNTRUST** remet la destination parmi les non fiables.
2. **✕ Retirer toute confiance** les remet toutes, après une confirmation. Impossible à annuler.

La liste des fiables est enregistrée et vaut aussi pour les sessions suivantes.

## 7. L'échelle de dangerosité

Dans la liste Non fiables, chaque ligne a une couleur qui indique à quel point la destination est suspecte. PCSnex additionne des points pour chaque signal :

| Signal | Points |
|---|---|
| IP seule, pas de nom | +1 |
| organisation inconnue (IP absente de la base ASN) | +1 |
| pays différent du vôtre | +1 |
| DNS chiffré (DoH/DoT) | +1 |
| port inhabituel (pas 80, 443, 53…) | +2 |
| fournisseur VPN (indicatif) | +3 |
| tracker / publicité en liste | +4 |
| nœud de sortie Tor | +4 |
| malware en liste | +5 |

La couleur est le total, jusqu'à 5 : **0 blanc · 1 jaune · 2 orange · 3 rouge · 4 fuchsia · 5 violet**. Dans le panneau Détails, la ligne *dangerosité* explique quels signaux ont contribué.

## 8. Détails et Détail IP

Sélectionnez une ligne : le panneau **Détails** indique si la destination est fiable, ses connexions (et combien sont encore ouvertes), protocoles, ports, les IP avec la source du nom, la dangerosité et les dernières connexions avec leur programme.

Le bouton **Détail IP** ouvre une fenêtre avec tout ce qu'on peut savoir sur l'IP :

![Détail IP](06-ip-detail.png)

1. Les résultats, section par section : domaines vus sur cette IP, PTR (DNS inverse), plages cloud, RDAP / WHOIS (bloc, pays, titulaire, abuse), certificat TLS (seulement si le **contact actif** est autorisé) et les services avec clé API configurés dans Réglages.
2. **Enregistrer le détail** enregistre le résultat dans un fichier JSON et un fichier texte.

PTR, domaines, plages cloud et RDAP sont passifs : aucun contact avec l'IP. Le certificat TLS est au contraire un contact actif : le PC se connecte à l'IP.

## 9. Carte

![Carte](07-map.png)

Le PC est dessiné à votre position ; de là part une ligne vers la ville de chaque destination : **verte** si fiable, colorée selon la dangerosité sinon. L'épaisseur croît avec les octets par seconde ; les points colorés qui vont vers la destination sont le trafic sortant, les blancs le trafic entrant.

1. **Légende :** combien de lignes fiables et non fiables, l'échelle de dangerosité et le trafic total.
2. **+ / −** zoom (aussi avec la **molette**). **Faites glisser** pour déplacer la carte, **double-clic** pour rapprocher.
3. **⌖** demande la position actuelle à Windows et y amène la carte. **⌂** revient au PC, **◯** montre le monde entier.
4. **◐** colore les pays selon le trafic échangé (plus clair = plus d'octets).
5. **Toutes / Fiables / Non fiables** — quelles lignes afficher.
6. **✦ Nouvelles connexions seulement** — à partir de ce moment, n'affiche que les connexions nées après ; appuyez à nouveau pour revenir à toutes.
7. **Apps sur la carte** — cochez les programmes à afficher, avec **Tout afficher** et **Tout masquer**. Double-clic sur un programme pour ouvrir son [profil](#15-profil-du-programme).

Clic sur une ligne ou un point : les détails de la destination. De loin, les destinations proches sont regroupées dans une boule avec le nombre d'IP : clic pour zoomer là. **Clic droit** › **Définir ma position ici**. **⧉** détache la carte dans une fenêtre séparée.

## 10. Graphe

![Graphe](08-graph.png)

Le graphe montre qui parle à qui : **PC → programme → organisation (ASN) → destination**.

1. En haut à gauche : combien de programmes, d'organisations et de destinations, et comment utiliser le graphe.
2. **Disposition :** **Hiérarchique** (par défaut, de haut en bas), **Organique**, **Circulaire**, **Grille** ; **Réduire les croisements** cherche la disposition avec le moins de lignes qui se croisent.
3. **⧉** détache le graphe dans une fenêtre séparée ; en dessous **+ / −**, **⌂** (ajuster à la fenêtre) et **⟳** (redisposer).

**Clic** sur un nœud pour le mettre en évidence avec ses voisins. **Double-clic** sur un programme ou une organisation pour replier ou déplier la branche ; double-clic sur un programme pour ouvrir son profil. **Faites glisser** les nœuds pour les arranger. Les impulsions du trafic parcourent les liens comme sur la carte. Quand vous lancez un [traceroute](#16-traceroute), les routeurs apparaissent comme des nœuds orange sur la ligne de la destination.

## 11. Chronologie

![Chronologie](09-timeline.png)

La chronologie montre les octets par seconde de chaque programme dans le temps : au-dessus de l'axe le trafic entrant (↓), en dessous le sortant (↑). On voit tout de suite quel programme parle en arrière-plan et lequel télécharge. Choisissez la fenêtre de temps (**2, 5, 15 ou 30 min**) ; clic sur une entrée de la légende pour la masquer ou l'afficher ; passez la souris sur le graphique pour lire les valeurs. Il faut le trafic par connexion, donc PCSnex en administrateur.

## 12. DNS

![Requêtes DNS](10-dns.png)

L'onglet **DNS** liste les requêtes DNS avec le programme qui les a faites (en administrateur).

1. **App** — le programme qui a demandé le nom.
2. **Domaine**, type (A, AAAA, HTTPS…) et **Réponses** (les IP).
3. **Résultat** — OK, ou *NXDOMAIN* quand le nom n'existe pas.

Certains programmes utilisent le **DNS chiffré** (DoH/DoT) : leurs requêtes ne passent pas par le DNS de Windows et n'apparaissent pas ici. Quand PCSnex s'en aperçoit, il lève une alerte.

## 13. Alertes

![Alertes](11-alerts.png)

L'onglet **Alertes** rassemble les événements qui méritent un coup d'œil.

1. **Type** de l'alerte :
   - nouvelle *destination* non fiable, *nouveau pays*, *port inhabituel* ;
   - *réputation* (tracker ou malware), *Tor / VPN*, *DNS chiffré* ;
   - *non signé* — un programme sans signature numérique se connecte à Internet ;
   - *signature non valide* — le fichier a été modifié ou le certificat n'est pas fiable ;
   - *programme système* — PowerShell, rundll32, mshta, certutil et semblables sortent sur le réseau ; plus grave si un document les a lancés (Word, Excel, un lecteur PDF) ;
   - *entrant* — quelqu'un sur Internet se connecte à un programme en écoute sur le PC ;
   - *connexion périodique* — un programme contacte la même destination à intervalles réguliers, comme les malwares qui « appellent la maison » (mais aussi la télémétrie et les mises à jour).
2. **Détail** — l'explication : par exemple qui a lancé le programme, sa ligne de commande, à quelle fréquence la connexion se répète.
3. **Vider** efface la liste.

## 14. Ports

![Ports](12-ports.png)

L'onglet **Ports** liste les programmes **en écoute** sur le PC, c'est-à-dire qui acceptent des connexions de l'extérieur, et les connexions entrantes.

1. **Exposition :** *toutes les interfaces* (en jaune : joignable depuis le réseau), *ce PC seulement* (127.0.0.1) ou une seule adresse.
2. **Entrantes** — combien de connexions sont arrivées sur ce port. Les ports avec des connexions depuis Internet sont en rouge.
3. **De** — les adresses qui se sont connectées.

Clic sur une ligne pour les détails (qui a lancé le programme, la ligne de commande, les adresses) ; double-clic pour le profil du programme.

## 15. Profil du programme

Double-clic sur un programme (dans la liste de la carte, dans le graphe ou dans le tableau des ports) pour ouvrir son profil : icône, nom, version, société, destinations avec leur trafic.

![Profil du programme](13-profile.png)

1. **Programme :** description, produit, société, version, PID, chemin du fichier (en jaune s'il est hors de Windows), **signature numérique** (qui l'a signé, ou *absente* ou *non valide*), le **service** pour svchost et, pour chaque processus, **qui l'a lancé** et la **ligne de commande**.
2. **VirusTotal** calcule l'empreinte SHA-256 du fichier et la cherche sur VirusTotal (seule l'empreinte est envoyée, jamais le fichier) : combien de moteurs le signalent comme malveillant. Il faut la clé dans Réglages ; sans elle, la page de VirusTotal s'ouvre dans le navigateur.
3. **⤳ Traceroute** trace le chemin vers les destinations du programme (voir le [chapitre 16](#16-traceroute)).
4. **⛔ Bloquer dans le pare-feu** crée une règle Windows qui bloque tout le trafic sortant du programme (pour svchost seulement ce service). Après une confirmation ; le bouton devient **✓ Débloquer**. La règle s'appelle "PCSnex - …" et se retire aussi depuis Réglages.

**Ouvrir le dossier** ouvre le dossier du fichier. Une destination peut aussi être bloquée : sélectionnez-la et appuyez sur **⛔** dans le panneau Détails (ses IP sont bloquées pour tous les programmes). Sans droits d'administrateur, Windows demande une confirmation pour chaque modification du pare-feu.

## 16. Traceroute

Le traceroute montre la chaîne de routeurs entre le PC et la destination. Sélectionnez un programme (nœud du graphe, profil) ou une destination et appuyez sur **⤳ Trace** : PCSnex trace jusqu'à 12 destinations du programme, environ 2 secondes chacune, sans droits d'administrateur.

![Fenêtre du traceroute](14-trace-window.png)

1. **Progression :** combien de destinations sont terminées et lesquelles sont en cours.
2. **Tableau** pour chaque destination : hop, IP, ms, opérateur (ASN), lieu et nom. **\*** = le routeur ne répond pas (fréquent) ; la destination atteinte est en vert.
3. **Retirer de la carte et du graphe** efface toutes les chaînes. **Fermer** ferme la fenêtre.

Les traces s'additionnent : une nouvelle ajoute ses destinations sans retirer les précédentes.

![Traceroute sur le graphe](15-trace-graph.png)

1. **⤳ Trace** dans le panneau Détails. Sur le graphe, les routeurs apparaissent comme des nœuds orange sur la ligne organisation → destination ; ceux communs à plusieurs destinations forment un seul nœud, on voit ainsi où les chemins se séparent. Les routeurs qui ne répondent pas ne sont pas dessinés ; les locaux seulement avec l'option *Adresses locales sur graphe et carte*.

![Traceroute sur la carte](16-trace-map.png)

1. Une fois le trace terminé, fenêtre ouverte, seuls les chemins restent sur la carte, en **cyan** : ils se dessinent un hop à la fois avec leurs numéros, une destination après l'autre. À l'arrivée apparaît *destination atteinte* (ou *la destination ne répond pas*) ; après 3 secondes, le chemin recommence. En fermant la fenêtre, la carte redevient comme avant.

Les positions des routeurs viennent de la base des villes et sont souvent imprécises pour les routeurs des grands opérateurs : la chaîne peut faire des zigzags. Les CDN font souvent finir le chemin près de chez vous.

## 17. Sessions, relecture, signets et rapports

Chaque surveillance, de Start à Stop, est enregistrée comme **session** avec tous ses événements.

![Sessions](17-sessions.png)

1. **PC et sessions** — les sessions enregistrées avec début, durée, connexions, non fiables et la colonne **Replay**. Sélectionnez-en une pour le résumé à droite.
2. **Comparer** — sélectionnez deux sessions avec **Ctrl+clic** : destinations communes, nouvelles et disparues, nouveaux programmes, nouvelles organisations et nouveaux pays.
3. **▶ Revoir** — surveillance arrêtée, toutes les vues rejouent la session comme en direct. La barre du bas a lecture et pause, les vitesses **1x, 10x, 60x**, le curseur du temps avec les signets et **■ Quitter la relecture**.
4. **Rapport** — le rapport HTML de la session, ouvert dans le navigateur.
5. **PDF** — le même rapport enregistré directement en PDF et ouvert.

**Ouvrir** charge une session depuis un fichier, **Supprimer** efface celles sélectionnées (impossible à annuler), **Ouvrir le dossier** ouvre le dossier des sessions.

**Signets :** pendant la surveillance, appuyez sur **🔖 Signet**, écrivez une note (par exemple « j'ai ouvert le programme X ») et appuyez sur **Enregistrer le signet**. Le signet est enregistré avec l'heure et une capture de l'écran du PC.

## 18. Exporter les données et Tout effacer

- **Exporter CSV · JSON · pcapng** enregistre les connexions en trois formats : CSV (tableurs), JSON et pcapng (s'ouvre dans Wireshark, métadonnées seulement). **Ouvrir le dossier d'export** ouvre le dossier.
- **Rapport HTML** crée un fichier HTML de la session (celle en cours, celle en relecture ou celle choisie dans Sessions) et l'ouvre dans le navigateur : résumé, PC, carte, destinations non fiables par dangerosité avec les raisons, fiables, trafic par programme et par pays, alertes et signets avec captures.
- **⎙ Rapport PDF** crée le même rapport directement en PDF, dans les couleurs claires d'impression, et l'ouvre. Il faut Edge ou Chrome (Windows a Edge).
- **🗑 Tout effacer** (surveillance arrêtée) efface connexions, requêtes DNS, alertes, carte, graphe et chronologie de la session courante, après une confirmation. Les sessions enregistrées et la liste des fiables restent.

## 19. Panneaux détachés

Carte, Graphe, Détails et Apps sur la carte ont en haut à droite le bouton **⧉** : le panneau se détache dans sa propre fenêtre, que vous pouvez déplacer et redimensionner, par exemple sur un second écran, et il continue de se mettre à jour. Pour le remettre en place, appuyez sur **⇲ Rattacher**, fermez la fenêtre ou appuyez sur **Rattacher** dans l'onglet vide.

## 20. Infos et licences

Clic sur **Infos et licences** dans la barre du bas : version, auteur, licence, données et composants tiers avec leurs licences et, avec **Conditions d'utilisation**, les conditions à relire. PCSnex est un logiciel libre, sans aucune garantie.

![Infos et licences](20-about.png)

## 21. Problèmes fréquents

| Message | Que faire |
|---|---|
| Sans droits d'administrateur… | Appuyez sur **🛡 Redémarrer en administrateur** pour le trafic par connexion, l'UDP et les requêtes DNS de chaque programme. |
| Le trafic reste à 0 B | PCSnex doit tourner en administrateur. |
| Base des villes absente | Réglages › Base des villes des IP › Télécharger / mettre à jour. |
| Définissez votre position | Appuyez sur **⌖** sur la carte ou Réglages › **Depuis Windows (Wi-Fi/GPS)**. Si Windows refuse la position : Paramètres › Confidentialité et sécurité › Localisation, activez les services de localisation et l'accès pour les applications de bureau. |
| Dans le traceroute presque chaque hop est « * » | Beaucoup de routeurs ne répondent pas ou limitent leurs réponses : cela dépend du réseau, pas du programme. Réessayez plus tard. |
| Le blocage dans le pare-feu ne démarre pas | Confirmez la demande de Windows (UAC) ; en administrateur elle n'est pas demandée. |
| PDF non créé | Il faut Edge ou Chrome ; sinon ouvrez le rapport HTML et utilisez *Imprimer › Enregistrer en PDF*. |
