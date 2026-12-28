# restic

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-restic.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La dernière version stable publiée par le projet est restic 0.20.0 (2026-11-19), après les séries 0.16 à 0.19 précédemment relevées. Choisir une version compatible avec l'architecture et le dépôt. [Publications officielles restic](https://github.com/restic/restic/releases).

## Installation et mise en service

Le guide décrit notamment les binaires et gestionnaires de paquets selon OS. Initialiser le dépôt, protéger le mot de passe puis exécuter une sauvegarde et un essai de restauration.

Les paquets consultés indiquent [Debian 12 : 0.14.0](https://packages.debian.org/bookworm/restic) et [Debian 13 amd64 : 0.18.0](https://packages.debian.org/trixie/amd64/restic), indépendamment des publications amont. Vérifier la révision disponible et la compatibilité du format de dépôt avant tout changement ; installations non testées ici.

## Limites et précautions

Un dépôt chiffré sans mot de passe récupérable est inutilisable ; vérifier intégrité, rétention et copies indépendantes. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche simple — dépôt Restic sur Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/restic/fiche-simple-vm-debian-12-sauvegarde-restic-depot.md)
- [Fiche simple — dépôt Restic sur Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/restic/fiche-simple-vm-debian-13-sauvegarde-restic-depot.md)
- [Fiche simple — dépôt Restic sur Rocky Linux 9](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/restic/fiche-simple-vm-rocky-9-sauvegarde-restic-depot.md)
- [BorgBackup](../../02-fiches-completes/debian/12/autres/19-sauvegarde-restauration-borgbackup-debian-12.md)
- [Restic](../../02-fiches-completes/ubuntu/toutes-versions/autres/29-sauvegarde-restauration-ubuntu-server-restic.md)
- [cadrer le besoin Borg](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-cadrer-besoin.md)
- [installer Borg et initialiser le dépôt](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-installer-initialiser.md)
- [créer une archive cohérente](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-creer-archive.md)
- [automatiser et appliquer la rétention](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-automatiser-retention.md)
- [restaurer en isolation](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-restaurer-isoler.md)
- [sécuriser et vérifier le dépôt](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-securiser-verifier.md)
- [dépanner et préparer le retour arrière](../../01-fiches-simples/debian/12/vie-du-logiciel/borgbackup/fiche-simple-vm-debian-12-borg-depanner-retour-arriere.md)
- [définir les données et le dépôt](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-definir-donnees-depot.md)
- [installer Restic et protéger le secret](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-installer-proteger-secret.md)
- [initialiser le dépôt](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-initialiser-depot.md)
- [effectuer une sauvegarde](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-effectuer-sauvegarde.md)
- [appliquer rétention et contrôle d'intégrité](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-retention-integrite.md)
- [restaurer sans écraser](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-restaurer-sans-ecraser.md)
- [planifier exercices et exploitation](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/restic/fiche-simple-vm-ubuntu-restic-exercices-exploitation.md)

## Sources officielles

- [Historique des versions](https://github.com/restic/restic/releases)
- [Installation](https://restic.readthedocs.io/en/stable/020_installation.html)
