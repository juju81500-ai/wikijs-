# Microsoft SQL Server

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-sql-server.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : SQL Server 2025 (17.x) est la branche courante. Microsoft indique [CU11 build 17.0.5065.9](https://learn.microsoft.com/en-us/troubleshoot/sql/releases/sqlserver-2025/build-versions) (12 novembre 2026) et son correctif GDR de décembre, build 17.0.5075.4 (8 décembre 2026). Les générations 2016 à 2022 sont antérieures ; comparer CU/GDR et canal de maintenance avant déploiement.

La référence de branche ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, le build et le cycle de vie avant maintenance.

## Installation et exploitation

Windows ou Linux : choisir la version et le guide Microsoft correspondant ; Docker : suivre le guide Linux containers officiel.

Le [guide Microsoft SQL Server sur Linux](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-setup?view=sql-server-ver16) distingue les matrices par version : SQL Server 2019 liste notamment Ubuntu 18.04 et 20.04, tandis que SQL Server 2022 liste Ubuntu 20.04 et 22.04. Les images Linux sont prises en charge sur hôtes Linux x86-64, pas par émulation ou traduction. La fiche locale cible Windows Server 2022 ; elle ne valide pas les déploiements Linux.

Vérifier édition, compatibilité, sauvegarde/restauration et chemin de mise à niveau.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches opérationnelles ci-dessous ciblent Windows Server 2022 ; déterminer l'édition et la version de SQL Server avant application.

- [SQL Server](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-sql-server.md)
- [prérequis et limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-prerequis-limites.md)
- [installer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-installer.md)
- [configurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-configurer.md)
- [sécuriser](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-securiser.md)
- [valider (recette)](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/sql-server/fiche-simple-windows-server-2022-sql-server-mettre-a-jour.md)

## Sources officielles

- [Documentation et versions](https://learn.microsoft.com/en-us/sql/sql-server/)
- [Installation Linux](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-setup)
- [Conteneurs](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-docker-container-deployment)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
