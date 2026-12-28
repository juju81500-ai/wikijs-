# Kea DHCPv4

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-kea-dhcpv4.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

ISC publie Kea 3.2.1 comme version stable courante (2026-09-30) et 3.0.5 comme autre branche stable maintenue ; 3.3.4 est la branche de développement, non destinée à la production. Les archives 0.9 à 2.0 sont historiques. [État des versions ISC](https://www.isc.org/versions.json) · [Téléchargements ISC](https://www.isc.org/download/).

## Installation et mise en service

ISC documente des paquets pour distributions Debian/Ubuntu et RPM, ainsi qu'Alpine. Choisir les dépôts adaptés et installer le composant DHCPv4, puis vérifier syntaxe, sous-réseaux et service.

Le parcours Debian 13 ci-dessous utilise les paquets ISC, distincts des paquets Debian : le paquet Debian `kea-dhcp4-server` est indiqué en version 2.2.0-6 pour [Debian 12](https://packages.debian.org/bookworm/kea-dhcp4-server) et 2.6.3-1+deb13u1 pour [Debian 13](https://packages.debian.org/trixie/kea-dhcp4-server) lors de la consultation. Ces versions peuvent évoluer ; ne pas mélanger les instructions ni déduire de ces numéros la version du dépôt ISC.

## Limites et précautions

Un serveur DHCP concurrent peut perturber le réseau : isoler le test, sauvegarder les baux et préparer un retour arrière. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète — Kea DHCPv4, dépôt ISC, Debian 13 x86-64](../../02-fiches-completes/debian/13/installation-deploiement/64-deploiement-kea-dhcpv4-debian-13.md). Installation non testée ; pour une autre version ou architecture, vérifier les paquets et instructions ISC.
- [cadrer le périmètre Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-cadrer.md)
- [installer le paquet ISC Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-installer.md)
- [écrire la configuration minimale Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-configurer.md)
- [valider puis démarrer Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-valider-demarrer.md)
- [contrôler le service sans perturber le LAN](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-controler-service.md)
- [changer une plage ou revenir en arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-modifier-plage.md)
- [durcir et exploiter Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-durcir.md)
- [connaître les limites de validation](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-limites.md)

## Sources officielles

- [Historique des versions](https://downloads.isc.org/isc/kea/)
- [Installation et sources](https://kb.isc.org/docs/installing-kea)
- [Paquets ISC par OS](https://kb.isc.org/docs/isc-kea-packages)
