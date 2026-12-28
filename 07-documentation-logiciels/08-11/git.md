# Git

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-git.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La page d’installation officielle référence [Git 2.98.0](https://git-scm.com/install/) comme dernière version ; voir aussi ses [notes de version amont](https://gitlab.com/git-scm/git/-/blob/HEAD/Documentation/RelNotes/2.98.0.adoc). Les paquets de distribution peuvent différer.

[Guide officiel d’installation ou de téléchargement](https://git-scm.com/install/) · [Historique, versions ou compatibilité](https://git-scm.com/docs).
- [Historique Git](https://github.com/git/git/releases)
- [Manuel Git et sélecteur de versions](https://git-scm.com/docs/git)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer le paquet ou l’installateur officiel adapté à Linux, macOS ou Windows ; configurer identité et authentification, puis vérifier avec git --version.

Docker : aucune installation du client en conteneur retenue ici.

**Points de vigilance.** Git est le client de gestion de versions, distinct de GitHub et GitLab. Une image Docker n’est pas nécessaire pour installer le client local.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Fiche complète : client Git du dépôt Debian 13 Trixie amd64](../../02-fiches-completes/debian/13/installation-deploiement/82-administration-git-client-debian-13.md) ; les fiches Debian 13 ci-dessous visent le client, pas un serveur Git. La version installée dépend du dépôt.
- [Git](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-git.md)
- [Git Cloner](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-cloner.md)
- [Git Commit](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-commit.md)
- [Git Identite](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-identite.md)
- [Git Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-installer.md)
- [Git Maintenance](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-maintenance.md)
- [Git Perimetre](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-perimetre.md)
- [Git Synchroniser](../../01-fiches-simples/debian/13/vie-du-logiciel/git/fiche-simple-vm-debian-13-git-synchroniser.md)
