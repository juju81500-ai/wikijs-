# rsync

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-rsync.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La dernière version publiée par le projet est rsync 3.4.4 (2026-06-08), après la série de correctifs de sécurité 3.4.1. Vérifier les correctifs de sécurité, la version locale et celle de l'hôte distant ; les anciennes archives 0.x et 1.x sont historiques. [Historique officiel rsync](https://download.samba.org/pub/unpacked/rsync/rsync-web/).

## Installation et mise en service

Installer le paquet de la distribution ou compiler une version issue des sources ; pour une copie distante, préparer accès et authentification SSH selon l'environnement.

Les paquets consultés indiquent [Debian 12](https://packages.debian.org/bookworm/rsync) et [Debian 13](https://packages.debian.org/trixie/rsync) en branche 3.5.0, avec des révisions Debian distinctes et susceptibles de changer. Vérifier la version réellement installée aux deux extrémités ; copie et restauration non testées ici.

## Limites et précautions

Tester avec --dry-run avant toute synchronisation ; --delete peut supprimer des fichiers de destination. Une copie miroir seule ne garantit ni historique ni restauration applicative. Docker non vérifié.

## Procédures du pack liées depuis la fiche

- [Fiche complète — copie et sauvegarde rsync sur Debian 13](../../02-fiches-completes/debian/13/autres/92-sauvegarde-fichiers-rsync-debian-13.md) ; les fiches opérationnelles suivantes visent également Debian 13, pas les versions antérieures.
- [cadrer](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-cadrer-besoin.md)
- [préparer](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-installer-preparer.md)
- [prévisualiser](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-previsualiser.md)
- [copier sans suppression](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-copier-sans-suppression.md)
- [gérer les suppressions](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-gerer-suppressions.md)
- [valider/restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-valider-restaurer.md)
- [retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/rsync/fiche-simple-vm-debian-13-rsync-retour-arriere.md)
- [rsync](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-simple-rsync.md)

## Sources officielles

- [Archives source](https://rsync.samba.org/ftp/rsync/src/)
- [Manuel de référence](https://download.samba.org/pub/rsync/rsync.1)
