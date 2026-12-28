# Bash / shell

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-bash-shell.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La dernière version source GNU Bash répertoriée est [5.3](https://ftp.gnu.org/gnu/bash/bash-5.3.tar.gz) ; la page d’archive conserve aussi les branches et correctifs historiques. La version installée par une distribution peut différer et inclure ses propres correctifs.

[Guide officiel d’installation ou de téléchargement](https://ftp.gnu.org/gnu/bash/) · [Historique, versions ou compatibilité](https://ftp.gnu.org/gnu/bash/).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Sur Linux, utiliser le paquet de la distribution ou les sources GNU ; macOS fournit un shell système et Windows peut utiliser WSL selon son environnement. Vérifier bash --version avant d’utiliser une fonctionnalité récente.

Docker : aucune méthode retenue ici ; un shell présent dans une image n’installe pas un système hôte.

**Points de vigilance.** Bash est un shell parmi d’autres : un script POSIX /bin/sh n’implique pas Bash. L’archive GNU contient les sources historiques, pas une garantie de support pour les systèmes actuels.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Parcours débutant : terminal Linux et automatisation Bash](../../00-cours-theoriques/terminal-automatisation/01-terminal-linux.md).
- Les fiches simples Debian 13 ci-dessous ciblent le Bash fourni par la distribution, sans version amont fixée ; les correctifs historiques GNU ne prouvent pas leur compatibilité avec cette version. Aucune fiche complète dédiée Bash identifiée dans le pack.
- [Bash / Shell](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-simple-bash-shell.md)
- [Bash Shell Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-configurer.md)
- [Bash Shell Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-installer.md)
- [Bash Shell Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-mise-a-jour-retour-arriere.md)
- [Bash Shell Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-prerequis-limites.md)
- [Bash Shell Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-sauvegarder-restaurer.md)
- [Bash Shell Securiser](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-securiser.md)
- [Bash Shell Valider](../../01-fiches-simples/debian/13/vie-du-logiciel/bash-shell/fiche-simple-vm-debian-13-bash-shell-valider.md)
