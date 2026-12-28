# Microsoft Configuration Manager (MECM / SCCM)

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-microsoft-mecm-sccm.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Pour Configuration Manager (current branch), la dernière version indiquée comme disponible et prise en charge est [2609](https://learn.microsoft.com/en-us/intune/configmgr/core/servers/manage/updates) (5.00.9152.1000, disponibilité 2026-09-28). Microsoft répertorie aussi 2603 et 2509 comme versions prises en charge ; 2303 et 2403 ne sont plus les références courantes.

[Guide officiel d’installation ou de téléchargement](https://learn.microsoft.com/en-us/intune/configmgr/core/servers/deploy/install/installing-sites) · [Historique, versions ou compatibilité](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/changes/whats-new-incremental-versions).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Préparer Windows Server, Active Directory, SQL Server et les comptes suivant les prérequis Microsoft ; lancer l’installation du site, puis déployer les clients.

Docker : aucune méthode officielle de serveur documentée ici.

**Points de vigilance.** Les versions et les builds de branche actuelle sont conditionnés par leur support ; vérifier les dépendances SQL et Windows. Pas de déploiement Docker du site documenté ici.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous cadrent un serveur de site Windows Server 2022 ; elles ne démontrent pas que chaque version Configuration Manager citée prend en charge cet OS ou les clients ciblés. Consulter les [systèmes pris en charge par version](https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/configs/supported-operating-systems-for-site-system-servers). Aucune fiche complète dédiée identifiée dans le pack.
- [prérequis](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-prerequis.md)
- [installation](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-installation.md)
- [configuration](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-configuration.md)
- [sécurisation](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-securisation.md)
- [recette](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-recette.md)
- [sauvegarde et restauration](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-sauvegarde-restauration.md)
- [mise à jour et retour arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/mecm-sccm/fiche-simple-windows-server-2022-mecm-mise-a-jour-retour-arriere.md)
