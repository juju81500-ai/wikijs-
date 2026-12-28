# BIND 9

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-bind-9.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Au 2026-12-27, ISC indique BIND 9.20.32 (publié le 2026-12-16) comme branche stable prise en charge ; 9.21.29 est la branche expérimentale de développement. Les anciennes archives 9.0 à 9.2 ne représentent pas les versions actuelles. [État des versions ISC](https://www.isc.org/versions.json) · [Annonce BIND 9.20.32 / 9.21.29](https://lists.isc.org/pipermail/bind-announce/2026-December/001308.html).

## Installation et mise en service

Le manuel ISC décrit l'installation depuis les sources et les dépendances. Sur Linux, utiliser de préférence les paquets maintenus par la distribution et sa configuration de service. ISC publie également une image Docker : choisir un tag maintenu, configurer la persistance et les ports DNS TCP et UDP conformément à sa notice.

Le [paquet Debian 13](https://packages.debian.org/trixie/bind9) indique la branche 9.20 lors de la consultation ; la révision évolue avec les mises à jour. La fiche Debian 13 ci-dessous ne valide pas les anciennes branches ni l'image Docker ; installations non testées ici.

## Limites et précautions

Distinguer DNS autoritatif et résolveur, restreindre les transferts de zone et la récursion ; sauvegarder les zones avant modification. La notice de l'image indique que BIND 9.18 est en fin de vie.

## Procédures du pack liées depuis la fiche

- [Fiche simple — serveur DNS autoritatif BIND 9 sur Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-services-installation-dns-bind9.md)
- [guide autoritatif Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/63-deploiement-bind9-autoritatif-debian-13.md)
- [cadrer le périmètre autoritatif](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-cadrer.md)
- [installer BIND 9](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-installer.md)
- [définir la politique et les zones](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-politique-zones.md)
- [valider avant activation](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-valider.md)
- [ouvrir le pare-feu et exploiter](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-pare-feu-exploitation.md)
- [sauvegarder et revenir en arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-sauvegarde-retour.md)
- [connaître les limites de validation](../../01-fiches-simples/debian/13/vie-du-logiciel/bind9/fiche-simple-vm-debian-13-bind9-autoritatif-limites.md)

## Sources officielles

- [Archives des versions](https://downloads.isc.org/isc/bind9/)
- [Manuel](https://bind9.readthedocs.io/en/latest/)
- [Installation](https://bind9.readthedocs.io/en/latest/chapter2.html)
- [Image Docker ISC et mode d'emploi](https://hub.docker.com/r/internetsystemsconsortium/bind9)
