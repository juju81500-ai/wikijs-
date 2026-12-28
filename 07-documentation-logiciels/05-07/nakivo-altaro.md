# NAKIVO / Altaro

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-nakivo-altaro.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Ce sont deux produits distincts : NAKIVO Backup & Replication 11.3 (notes datées du 2026-11-30) et Hornetsecurity VM Backup, anciennement Altaro, version 9.22.1.0 dans le téléchargement éditeur consulté le 2026-12-27. Les numéros d'une gamme ne s'appliquent pas à l'autre. [Notes NAKIVO 11.3](https://helpcenter.nakivo.com/Release-Notes/Content/v11-Release-Notes/v11.3-Release-Notes.htm) · [Téléchargements VM Backup](https://www.hornetsecurity.com/en/services/vm-backup/vm-backup-update/).

## Installation et mise en service

NAKIVO : identifier Director et Transporter et vérifier les exigences de déploiement pour chaque hôte ; le pack propose Windows Server 2022 et Transporter Debian 13/Ubuntu 24.04. VM Backup : suivre l'installation officielle Hornetsecurity et les exigences produit.

## Limites et précautions

La matrice des machines protégées n'est pas celle des hôtes Transporter. L'article Hornetsecurity répondait HTTP 403 au contrôle direct : accès à confirmer ; historique Altaro non vérifié. Docker non vérifié.

Les [notes NAKIVO 11.2](https://helpcenter.nakivo.com/Release-Notes/Content/v11-Release-Notes/v11.2-Release-Notes.htm) annoncent le déploiement des composants sur Ubuntu 24.04.3 LTS ; elles ne valident pas toutes les versions du pack ni Debian 13. Pour Debian 13, Windows Server 2022 et chaque build, confirmer le rôle et la matrice de déploiement correspondante auprès de l'éditeur avant installation. Aucune installation n'a été testée ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète transversale — NAKIVO et Altaro/Hornetsecurity, produits et licences](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sauvegarde-nakivo-et-altaro-hornetsecurity-produits-et-licences.md) : ne remplace pas la matrice de support.

### Transporter — Debian 13

- [prérequis](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-prerequis.md)
- [installation du Transporter](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-installer.md)
- [configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-configurer.md)
- [sécurité](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-securiser.md)
- [validation/maintenance](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-valider-mettre-a-jour.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/nakivo/fiche-simple-debian-13-nakivo-transporter-mettre-a-jour-retour-arriere.md)

### Transporter — Ubuntu 24.04

- [prérequis](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-prerequis.md)
- [installation du Transporter](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-installer.md)
- [configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-configurer.md)
- [sécurité](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-securiser.md)
- [validation/maintenance](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-valider-mettre-a-jour.md)
- [sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/nakivo/fiche-simple-ubuntu-24-04-nakivo-transporter-mettre-a-jour-retour-arriere.md)

### Director et Transporter — Windows Server 2022

- [prérequis et limites NAKIVO](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-prerequis-limites.md)
- [installer NAKIVO Director et Transporter](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-installer-director-transporter.md)
- [configurer l’inventaire et le dépôt](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-configurer.md)
- [sécuriser NAKIVO](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-securiser.md)
- [créer un job de sauvegarde NAKIVO](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-job-sauvegarde.md)
- [restaurer via l'interface NAKIVO](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-restaurer-interface.md)
- [mettre à jour et revenir en arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/nakivo/fiche-simple-windows-server-2022-nakivo-mettre-a-jour-retour-arriere.md)

## Sources officielles

- [Notes NAKIVO](https://helpcenter.nakivo.com/Release-Notes/)
- [Exigences de déploiement NAKIVO](https://helpcenter.nakivo.com/User-Guide/Content/Deployment/System-Requirements/Deployment-Requirements.htm)
- [Installation VM Backup (accès à confirmer)](https://support.hornetsecurity.com/hc/en-us/articles/19687951120145-Installing-VM-Backup)
