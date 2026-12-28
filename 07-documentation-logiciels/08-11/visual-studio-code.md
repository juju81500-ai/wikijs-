# Visual Studio Code

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-visual-studio-code.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Dernière version Stable publiée vérifiée : [Visual Studio Code 1.151.1](https://github.com/microsoft/vscode/releases/tag/1.151.1). Le canal Insiders et les extensions ont leurs versions distinctes.

[Guide officiel d’installation ou de téléchargement](https://code.visualstudio.com/docs/setup/setup-overview) · [Historique, versions ou compatibilité](https://code.visualstudio.com/updates).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer la distribution officielle pour Windows, macOS ou Linux ; démarrer VS Code puis ajouter seulement les extensions nécessaires et vérifier leur provenance.

Docker : aucune méthode retenue ici pour installer l’éditeur de bureau.

**Points de vigilance.** Les extensions ont leurs propres versions et permissions ; VS Code n’est pas Visual Studio. Les notes mensuelles permettent de retrouver les versions historiques.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète vise **VS Code Stable 1.143.1 sur Debian 13 amd64**, version antérieure à la 1.151.1 courante ; le dépôt APT Stable peut proposer une version ultérieure et la commande d'installation ne fige pas 1.143.1. Contrôler le candidat, les extensions et les [notes de version](https://code.visualstudio.com/updates) avant toute mise à niveau.
- [guide d'installation et de sécurisation des espaces de travail/extensions](../../02-fiches-completes/debian/13/installation-deploiement/80-deploiement-visual-studio-code-1-143-1-debian-13.md)
- [fiche simple de validation](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-valider-installation.md)
- [cadrer version et périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-version.md)
- [installer le dépôt APT Microsoft](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-depot-apt.md)
- [installer et vérifier VS Code](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-installer.md)
- [première ouverture et configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-premiere-ouverture.md)
- [utiliser Workspace Trust](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-workspace-trust.md)
- [installer et gérer les extensions](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-extensions.md)
- [mettre à jour, sauvegarder, revenir en arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-mise-a-jour.md)
- [recette de réception](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-recette.md)
