# Microsoft Remote Desktop Services

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-microsoft-rds.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : Remote Desktop Services est un rôle intégré à Windows Server, sans numéro de version RDS autonome. La version pertinente est celle de l’OS hôte et de ses mises à jour ; Windows Server 2025 est la génération actuelle de Windows Server. Consulter la [vue d’ensemble Microsoft](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/overview).

La version RDS dépend de l’OS hôte ; vérifier le build Windows Server, les rôles et leur cycle de vie avant intervention.

## Installation et exploitation

Windows Server : installer les rôles et services de rôle selon le scénario Microsoft, puis configurer licences et accès. Docker : non applicable à ce rôle dans ce guide.

Vérifier CAL RDS, certificats, passerelle, accès réseau et compatibilité des hôtes.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches ci-dessous ciblent Windows Server 2022 ou Windows Server 2025 comme indiqué dans leurs chemins ; elles ne démontrent pas la compatibilité des rôles entre versions ou des licences CAL.

- [Fiche simple historique — installation RDS graphique, version Windows à confirmer](../../01-fiches-simples/etape-tssr/module-06-rds/01-installation-rds-graphique.md)
- [Fiche simple historique — installation RDS PowerShell, version Windows à confirmer](../../01-fiches-simples/etape-tssr/module-06-rds/01-installation-rds-powershell.md)
- [Fiche simple historique — installation RDS mixte, version Windows à confirmer](../../01-fiches-simples/etape-tssr/module-06-rds/01-installation-rds-mixte.md)

- [prérequis et limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-prerequis-limites.md)
- [installer et configurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-installer-configurer.md)
- [sécuriser les accès](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-securiser-acces.md)
- [valider la recette](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-valider-recette.md)
- [sauvegarder et restaurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-sauvegarder-restaurer.md)
- [mettre à jour et revenir en arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2022-rds-mise-a-jour-retour-arriere.md)
- [prérequis et licences CAL](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-prerequis-licences-cal.md)
- [installer et configurer](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-installer-configurer.md)
- [sécuriser TLS, comptes et pare-feu](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-securiser-tls-comptes-pare-feu.md)
- [valider la recette](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-valider-recette.md)
- [sauvegarder et restaurer](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-sauvegarder-restaurer.md)
- [mettre à jour et revenir en arrière](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/remote-desktop-services/fiche-simple-windows-server-2025-rds-mise-a-jour-retour-arriere.md)
- [Microsoft RDS](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-simple-microsoft-rds.md)

## Sources officielles

- [Documentation RDS](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds)
- [Déployer RDS](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-deploy-infrastructure)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
