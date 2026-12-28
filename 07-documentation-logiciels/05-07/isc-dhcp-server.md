# ISC DHCP Server

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-isc-dhcp-server.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

ISC DHCP 4.4.3-P1 est la dernière version publiée ; le projet est en fin de maintenance depuis fin 2022 et ISC n'annonce plus de correctifs. Ce logiciel est obsolète pour un nouveau déploiement : ISC recommande d'étudier la migration vers Kea. [Statut officiel ISC DHCP](https://www.isc.org/dhcp/).

## Installation et mise en service

Pour une installation historique, utiliser les paquets de la distribution ou les sources ISC correspondant à la version et suivre les procédures existantes du pack. Évaluer une migration vers Kea.

Debian publie encore le [paquet `isc-dhcp-server` 4.4.3-P1-8 pour Debian 13](https://packages.debian.org/trixie/isc-dhcp-server) lors de la consultation. Cette disponibilité ne signifie pas que la maintenance amont a repris : [ISC l'a arrêtée fin 2022](https://www.isc.org/dhcp/). Installation non testée ici ; vérifier le statut de maintenance de la distribution et privilégier une migration préparée.

## Limites et précautions

Produit abandonné par ISC : ne pas interpréter disponibilité des archives comme maintenance de sécurité. Sauvegarder configuration et baux ; aucune méthode Docker officielle vérifiée ici.

## Procédures du pack liées depuis la fiche

- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/isc-dhcp-server/fiche-simple-vm-debian-13-isc-dhcp-server-mise-a-jour-retour-arriere.md)
- [guide Kea DHCPv4](../../02-fiches-completes/debian/13/installation-deploiement/64-deploiement-kea-dhcpv4-debian-13.md)
- [fiches simples Kea](../../01-fiches-simples/debian/13/vie-du-logiciel/dhcp/fiche-simple-vm-debian-13-kea-cadrer.md)
- [ISC DHCP Server](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-simple-isc-dhcp-server.md)

## Sources officielles

- [Statut et fin de vie](https://www.isc.org/dhcp/)
- [Archives](https://downloads.isc.org/isc/dhcp/)
