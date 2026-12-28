# BorgBackup

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-borgbackup.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La dernière version stable confirmée est Borg 1.4.5 ; 1.4.6rc1 (2026-11-16) est une préversion, et 2.0.0b25 (2026-09-27) une bêta incompatible à traiter comme non-production. Vérifier la compatibilité entre clients et dépôts avant mise à jour. [Publications officielles du projet](https://github.com/borgbackup/borg/releases).

## Installation et mise en service

Le guide officiel décrit installation par gestionnaire de paquets, binaire ou autres méthodes selon OS. Initialiser un dépôt dédié et conserver sa phrase secrète hors du dépôt.

Les paquets Debian consultés distinguent [Debian 12 : 1.2.4-1](https://packages.debian.org/bookworm/borgbackup) et [Debian 13 : 1.4.0-5](https://packages.debian.org/trixie/admin/borgbackup). Ce sont des versions de paquets, susceptibles d'évoluer ; vérifier client, serveur et format du dépôt avant migration. Les installations ne sont pas testées ici.

## Limites et précautions

Tester régulièrement une restauration et conserver une copie indépendante ; une clé perdue peut rendre une archive chiffrée inexploitable. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche simple — installation et configuration BorgBackup sur Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-sauvegarde-configuration-borgbackup.md)
- [BorgBackup](../../02-fiches-completes/debian/12/autres/19-sauvegarde-restauration-borgbackup-debian-12.md)
- [Restic](../../02-fiches-completes/ubuntu/toutes-versions/autres/29-sauvegarde-restauration-ubuntu-server-restic.md)
- [cadrage](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-cadrer-besoin.md)
- [installation/dépôt](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-installer-initialiser.md)
- [archive](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-creer-archive.md)
- [automatisation/rétention](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-automatiser-retention.md)
- [restauration](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-restaurer-isoler.md)
- [sécurité/vérification](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-securiser-verifier.md)
- [dépannage/retour arrière](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-depanner-retour-arriere.md)

## Sources officielles

- [Historique des versions](https://github.com/borgbackup/borg/releases)
- [Installation](https://borgbackup.readthedocs.io/en/stable/installation.html)
