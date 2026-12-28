# Sysinternals

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-sysinternals.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Sysinternals est une suite d’outils aux versions indépendantes, sans numéro global. Pour Sysmon sur Windows, la page Microsoft indique [v15.31](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) ; vérifier séparément l’édition Linux et les versions de chaque autre utilitaire.

[Guide officiel d’installation ou de téléchargement](https://learn.microsoft.com/en-us/sysinternals/downloads/) · [Historique, versions ou compatibilité](https://learn.microsoft.com/en-us/sysinternals/).
- [Sysmon, produit individuel et édition Linux](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Télécharger l’outil individuel ou la suite depuis Microsoft, vérifier les conditions et lancer l’exécutable sur une machine compatible avec les droits nécessaires.

Docker : aucune méthode générique pour la suite documentée ici ; vérifier chaque utilitaire.

**Points de vigilance.** La suite est un ensemble d’utilitaires aux versions indépendantes, pas une version monolithique. Certains outils exigent des privilèges élevés ; éviter les téléchargements tiers.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Fiche simple générale Sysinternals](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-simple-sysinternals.md).
- [Fiche complète : Sysmon, Autoruns et Sigcheck en environnement Windows géré](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sysinternals-usages-defensifs-controles-sysmon-autoruns-windows.md), complément du diagnostic Windows 11 ci-dessous. Vérifier la version et les prérequis de chaque outil ; cette fiche ne décrit pas Sysmon pour Linux.
- [Utiliser Microsoft Sysinternals pour le diagnostic sur Windows 11](../../02-fiches-completes/windows/client-11/installation-deploiement/123-administration-microsoft-sysinternals-windows-11.md)
- [périmètre et précautions Sysinternals](../../01-fiches-simples/windows/client-11/vie-du-logiciel/sysinternals/fiche-simple-vm-windows-11-sysinternals-perimetre-precautions.md)
- [télécharger et vérifier la suite Sysinternals](../../01-fiches-simples/windows/client-11/vie-du-logiciel/sysinternals/fiche-simple-vm-windows-11-sysinternals-telecharger-verifier.md)
- [diagnostic en lecture seule avec Sysinternals](../../01-fiches-simples/windows/client-11/vie-du-logiciel/sysinternals/fiche-simple-vm-windows-11-sysinternals-diagnostic-lecture-seule.md)
- [collecte et validation Sysinternals](../../01-fiches-simples/windows/client-11/vie-du-logiciel/sysinternals/fiche-simple-vm-windows-11-sysinternals-collecte-validation.md)
- [retour arrière et limites de Sysinternals](../../01-fiches-simples/windows/client-11/vie-du-logiciel/sysinternals/fiche-simple-vm-windows-11-sysinternals-retour-arriere-limites.md)
