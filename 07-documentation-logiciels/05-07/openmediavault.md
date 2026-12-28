# openmediavault

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/06-stockage-et-san-nas/fiche-logiciel-openmediavault.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La série stable actuelle est openmediavault 8.x (Synchrony), basée sur Debian 13 ; la version finale initialement annoncée est 8.0.1 le 2025-12-24. Les correctifs de paquets sont fournis par les dépôts et évoluent après installation ; la révision cumulative courante au 2026-12-27 n'est pas confirmée par l'historique officiel des versions consulté. [Historique officiel des versions](https://docs.openmediavault.org/en/latest/releases.html) · [Annonce OMV 8.0.1](https://www.openmediavault.org/blog/2025/12/omv8-synchrony-released/).

## Installation et mise en service

Le guide officiel présente les modes d'installation et leurs prérequis ; sélectionner le support et la version adaptés, puis configurer stockage et services depuis l'interface.

Les manuels officiels distinguent [OMV 7 sur Debian 12](https://docs.openmediavault.org/en/7.x/installation/on_debian.html) et [OMV 8 sur Debian 13](https://docs.openmediavault.org/en/8.x/installation/on_debian.html). Le second demande un Debian minimal sans bureau graphique ni serveur Web et un DNS opérationnel avec `systemd-resolved` avant installation. Ne pas transposer les dépôts d'une série à l'autre ; mise à niveau et installations non testées ici.

## Limites et précautions

Une installation peut modifier les disques : sauvegarder et identifier les périphériques avant action. Docker ne doit pas être présumé une méthode d'installation du NAS lui-même.

## Procédures du pack liées depuis la fiche

- [guide OpenMediaVault 8 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/66-deploiement-openmediavault-8-debian-13.md)
- [Fiche simple — installation OMV 8 sur Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-stockage-installation-openmediavault-8.md)
- [choisir le mode de déploiement](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-choisir-mode.md)
- [préparer Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-preparer-debian.md)
- [installer OpenMediaVault depuis le dépôt signé](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-installer-omv.md)
- [première connexion et réseau](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-premiere-connexion.md)
- [intégrer un disque de données](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-disque-donnees.md)
- [créer un partage SMB privé](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-partage-smb.md)
- [durcissement, mises à jour et sauvegarde](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-durcissement.md)
- [reprise et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/openmediavault/fiche-simple-vm-debian-13-openmediavault-reprise.md)

## Sources officielles

- [Annonce openmediavault 8.0.1](https://www.openmediavault.org/blog/2025/12/omv8-synchrony-released/)
- [Installation](https://docs.openmediavault.org/en/latest/installation/index.html)
