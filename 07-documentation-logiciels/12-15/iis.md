# Internet Information Services (IIS)

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-iis.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : IIS n’a pas de cycle de publication autonome ; la version actuelle de la fonctionnalité serveur est [IIS 10.0](https://learn.microsoft.com/en-us/iis/get-started/whats-new-in-iis-10/new-features-introduced-in-iis-10), incluse dans Windows Server (notamment 2025, 2022, 2019 et 2016). Il faut donc relever le build du système hôte.

Pour l'ancien système Windows Server 2012 R2, Microsoft documente [l'installation du rôle IIS 8.5](https://learn.microsoft.com/en-us/iis/install/installing-iis-85/installing-iis-85-on-windows-server-2012-r2) ; ce n'est pas le même périmètre que les fiches Windows Server 2022 ci-dessous. Vérifier le cycle de vie de l'OS.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, le build Windows Server et son cycle de vie.

## Installation et exploitation

Activer le rôle Web Server (IIS) et les services de rôle nécessaires via les outils Windows ; pour conteneurs, suivre exclusivement la documentation Microsoft correspondante à l’image Windows.

Sauvegarder sites, certificats et configuration ; appliquer le principe du moindre privilège aux pools.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche simple produit IIS](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-iis.md)
- [Fiche simple installation IIS et site web — Windows Server 2022](../../01-fiches-simples/windows/server-2022/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-vm-windows-server-2022-installation-iis-site-web.md)
- [Fiche complète comparative Apache / Nginx / IIS — Linux et Windows](../../02-fiches-completes/transverses/multi-os/installation-deploiement/architectures-production-apache-nginx-iis-comparatif-linux-windows.md)

- [Installer et préparer IIS sur Windows Server 2022](../../02-fiches-completes/windows/server-2022/installation-deploiement/122-installation-iis-windows-server-2022.md)
- [vérifier périmètre et prérequis](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-perimetre-prerequis.md)
- [installer le rôle Web Server](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-installer-role-web-server.md)
- [préparer un site pilote minimal](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-site-pilote-minimal.md)
- [vérifier le service et le site](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-verifier-service-site.md)
- [sécuriser, sauvegarder et maintenir](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-securite-sauvegarde-maintenance.md)
- [revenir en arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/iis/fiche-simple-vm-windows-server-2022-iis-retour-arriere.md)

## Sources officielles

- [Documentation IIS](https://learn.microsoft.com/en-us/iis/)
- [Installation du rôle Web Server](https://learn.microsoft.com/en-us/windows-server/networking/core-network-guide/cncg/server-certs/install-the-web-server-web1)
- [Installation historique IIS 8.5 sur Windows Server 2012 R2](https://learn.microsoft.com/en-us/iis/install/installing-iis-85/installing-iis-85-on-windows-server-2012-r2)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
