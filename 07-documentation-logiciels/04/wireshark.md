# Wireshark

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-wireshark.md) · [Index](readme.md)

## Périmètre

Analyseur de captures ; limiter droits de capture et diffusion des fichiers, qui peuvent contenir des données personnelles.

## Versions et historique

Les téléchargements officiels indiquent **Wireshark 5.0.1** comme version stable et **4.6.11** comme ancienne stable ; 5.0.0 et 4.6.10 sont dépassées. Associer une version compatible de Npcap sous Windows : [téléchargements et notes officielles](https://www.wireshark.org/download.html).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Windows et macOS : installateurs officiels ; Linux : paquets de distribution ou sources selon le guide. Docker n'est pas une installation de poste documentée ici.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [Windows 11 — prérequis et limites](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-perimetre-prerequis.md)
- [Windows 11 — installer Wireshark + Npcap](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-installer.md)
- [Windows 11 — configurer et capturer](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-configurer-capture-locale.md)
- [Windows 11 — sécuriser droits et captures](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-securiser-droits-captures.md)
- [Windows 11 — valider](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-valider-recette.md)
- [Windows 11 — sauvegarder/restaurer profils et captures](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-sauvegarder-restaurer.md)
- [Windows 11 — mise à jour et retour arrière](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireshark/fiche-simple-vm-windows-11-wireshark-mise-a-jour-retour-arriere.md)
- [Debian 13 — cadrer version/périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-perimetre-version.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-installer.md)
- [privilèges de capture](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-privileges-capture.md)
- [lire un fichier hors ligne](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-fichier-hors-ligne.md)
- [capture locale](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-capture-locale.md)
- [protéger les pcap](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-proteger-captures.md)
- [valider la réception](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-analyse-reception.md)
- [valider une capture locale](../../01-fiches-simples/debian/13/vie-du-logiciel/wireshark/fiche-simple-vm-debian-13-wireshark-valider-capture-locale.md)
- [Wireshark](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-wireshark.md)

## Fiches et compatibilité

- [Fiche simple ancienne : Wireshark/TShark 4.0.x, Debian 12](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-wireshark.md), version du paquet à relever.
- [Guide complet : Wireshark/TShark Debian 13 amd64, paquet Debian](../../02-fiches-completes/debian/13/installation-deploiement/83-installation-wireshark-debian-13-analyse-capture.md). Les fiches Windows 11 ci-dessus utilisent l'installateur et Npcap : elles ne sont pas interchangeables avec les commandes Debian.

## Sources officielles

- [Téléchargements et archives](https://www.wireshark.org/download.html)
- [Guide utilisateur](https://www.wireshark.org/docs/wsug_html_chunked/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
