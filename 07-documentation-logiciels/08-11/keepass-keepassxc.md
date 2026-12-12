# KeePass / KeePassXC

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-keepass-keepassxc.md)

## Versions et documentation

KeePass : 1.44, 2.60 et 2.62 sont répertoriées dans les actualités ; les versions KeePassXC ci-dessous concernent le projet distinct.

Jalons vérifiés dans les publications officielles : [2.8.0](https://github.com/keepassxreboot/keepassxc/releases/tag/2.8.0) (2026-10-21), [2.5.2](https://github.com/keepassxreboot/keepassxc/releases/tag/2.5.2) (2020-01-04), [2.1.0](https://github.com/keepassxreboot/keepassxc/releases/tag/2.1.0) (2017-01-22).

[Guide officiel d’installation ou de téléchargement](https://keepass.info/download.html) · [Historique, versions ou compatibilité](https://keepass.info/news/news_all.html).
- [Téléchargements KeePassXC](https://keepassxc.org/download/)
- [Historique KeePassXC](https://github.com/keepassxreboot/keepassxc/releases)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

KeePass : télécharger l’installateur ou l’édition portable selon le système et les prérequis indiqués ; KeePassXC est un projet distinct dont les téléchargements couvrent Windows, macOS et Linux.

Docker : pas nécessaire pour ces applications locales ; aucune procédure serveur retenue.

**Points de vigilance.** Conserver une sauvegarde chiffrée du fichier KDBX et les moyens de récupération séparément. Aucun serveur Docker nécessaire pour les applications de bureau.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète et les fiches simples Debian 13 ci-dessous ciblent **KeePassXC 2.8.0 AppImage x86-64**, pas KeePass ni le paquet APT : [Debian Trixie référence `keepassxc` 2.7.10](https://packages.debian.org/trixie/keepassxc), paquet de transition vers `keepassxc-full` ou `keepassxc-minimal`. Vérifier version candidate et correctifs avant installation ; les deux méthodes ne garantissent pas la même version.
- [guide d'installation, coffre KDBX et restauration](../../02-fiches-completes/debian/13/installation-deploiement/79-deploiement-keepassxc-2-8-0-debian-13.md)
- [fiche de validation du coffre](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-valider-coffre.md)
- [vérifier version et périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-version-perimetre.md)
- [télécharger et vérifier l'AppImage](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-telecharger-verifier.md)
- [lancer l'application sans privilèges](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-lancer.md)
- [créer un coffre KDBX](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-creer-coffre.md)
- [sauvegarder et restaurer le coffre](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-sauvegarder-restaurer.md)
- [importer des données et extension navigateur](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-importer-navigateur.md)
- [vérifier et mettre à jour](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-verifier-mise-a-jour.md)
