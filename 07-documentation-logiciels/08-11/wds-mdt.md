# Windows Deployment Services / Microsoft Deployment Toolkit

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-wds-mdt.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

WDS est un rôle de Windows Server, sans version indépendante du système ; la branche serveur la plus récente est Windows Server 2025 ([informations de version](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-windows-server-2025)). MDT et Windows ADK ont des versions séparées, mais leur version courante et leur statut de support n’ont pas pu être confirmés auprès d’une source officielle fiable lors de ce contrôle : références non confirmées.

[Guide officiel d’installation ou de téléchargement](https://learn.microsoft.com/en-us/windows/deployment/windows-deployment-scenarios-and-tools) · [Historique, versions ou compatibilité](https://learn.microsoft.com/en-us/windows/deployment/wds-boot-support).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Identifier le scénario : WDS fournit les services de déploiement et MDT constitue une boîte à outils séparée. Vérifier les versions Windows, ADK et WinPE compatibles, puis configurer le serveur et les images avec les guides Microsoft.

Docker : aucune méthode de déploiement documentée ici ; WDS est un rôle Windows Server.

**Points de vigilance.** Ne pas supposer que MDT prend en charge les versions récentes de Windows ou que le flux boot.wim historique reste pris en charge : lire les avertissements Microsoft. Pas de méthode Docker documentée ici.

Microsoft indique notamment que le déploiement Windows 11 de bout en bout avec le `boot.wim` du média et WDS seul est bloqué ; le rôle WDS est annoncé comme obsolète à partir de la version de Windows Server suivant Server 2025. Les images de démarrage personnalisées et les autres scénarios doivent être évalués séparément dans le tableau de support lié.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous ciblent un serveur WDS Windows Server 2022 ; la fiche historique WDS/MDT ne prouve pas la compatibilité d'un ADK, WinPE ou client Windows donné. Pour le `boot.wim` du média, le tableau [Microsoft](https://learn.microsoft.com/en-us/windows/deployment/wds-boot-support) distingue notamment le déploiement de Windows 11 bloqué de l'avertissement non bloquant pour le déploiement de Windows Server 2022. Aucune fiche complète dédiée WDS/MDT identifiée dans le pack.
- [procédure historique WDS/MDT](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-wds-mdt.md)
- [prérequis et limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-prerequis-limites.md)
- [installation](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-installer.md)
- [configuration](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-configurer.md)
- [sécurisation](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-securisation.md)
- [recette PXE](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-recette.md)
- [sauvegarde et restauration](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-sauvegarde-restauration.md)
- [maintenance et retour arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/wds-mdt/fiche-simple-windows-server-2022-wds-mdt-maintenance-retour-arriere.md)
