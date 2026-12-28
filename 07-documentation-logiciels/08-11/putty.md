# PuTTY

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-putty.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La dernière version stable publiée vérifiée est [PuTTY 0.85](https://www.chiark.greenend.org.uk/~sgtatham/putty/releases/0.85.html) (2026-08-16). La page de changements distingue cette version des snapshots de développement.

[Guide officiel d’installation ou de téléchargement](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html) · [Historique, versions ou compatibilité](https://www.chiark.greenend.org.uk/~sgtatham/putty/changes.html).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Télécharger une distribution officielle adaptée, installer les outils nécessaires puis configurer la session SSH et vérifier l’empreinte de clé du serveur.

Docker : aucune méthode retenue ici pour le client.

**Points de vigilance.** Ne pas partager les clés privées ; PuTTY et PuTTYgen sont des composants distincts. Les paquets proposés dépendent du système et de l’architecture.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Fiche complète : PuTTY 0.85 MSI sur Windows 11 x64](../../02-fiches-completes/windows/client-11/installation-deploiement/84-deploiement-putty-0-85-windows-11.md) ; les liens de téléchargement sont ceux de la [publication 0.85](https://www.chiark.greenend.org.uk/~sgtatham/putty/releases/0.85.html), et non du répertoire `latest` mobile. Les autres fiches concernent Debian 13 et Windows 10 ou 11 selon leur chemin ; elles ne certifient pas les autres couples version/OS.
- [différences et limite de support de l’OS](../../01-fiches-simples/windows/client-10/vie-du-logiciel/putty/fiche-simple-vm-windows-10-putty-differences.md)
- [PuTTY](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-simple-putty.md)
- [Authentification](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-authentification.md)
- [Installer](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-installer.md)
- [Journalisation Transferts](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-journalisation-transferts.md)
- [Mise A Jour Reception](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-mise-a-jour-reception.md)
- [Session SSH Sure](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-session-ssh-sure.md)
- [Telecharger Verifier](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-telecharger-verifier.md)
- [Valider SSH HostKey](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-valider-ssh-hostkey.md)
- [Version Perimetre](../../01-fiches-simples/windows/client-11/vie-du-logiciel/putty/fiche-simple-vm-windows-11-putty-version-perimetre.md)
- [Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-configurer.md)
- [Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-installer.md)
- [Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-mise-a-jour-retour-arriere.md)
- [Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-prerequis-limites.md)
- [Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-sauvegarder-restaurer.md)
- [Securiser](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-securiser.md)
- [Valider](../../01-fiches-simples/debian/13/vie-du-logiciel/putty/fiche-simple-vm-debian-13-putty-valider.md)
