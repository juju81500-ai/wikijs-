# Proxmox Backup Server

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-proxmox-backup-server.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Proxmox Backup Server 4.2 est la version majeure courante ; l'ISO officielle proposée est 4.2-1 (mise à jour le 2026-04-29). La version ponctuelle des paquets installés évolue indépendamment de l'ISO et n'est pas confirmée par cette page de téléchargement. Vérifier la compatibilité client, serveur et dépôt avant mise à niveau. [Téléchargements officiels PBS](https://www.proxmox.com/en/downloads/proxmox-backup-server).

## Installation et mise en service

Le guide présente installation par ISO et installation sur Debian compatible. Préparer les disques de stockage et vérifier le réseau avant création du datastore.

La fiche complète ci-dessous vise PBS 3.x ; les procédures communes non versionnées ne démontrent pas leur compatibilité avec PBS 4 ou une autre branche. Sélectionner la documentation et le Debian propres à la version ; installations non testées ici.

## Limites et précautions

Un datastore n'est pas une sauvegarde indépendante à lui seul : planifier copie hors site, vérification et restauration. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète — Proxmox Backup Server 3.x](../../02-fiches-completes/proxmox/toutes-versions/autres/12-proxmox-backup-server-3x-pbs-deduplication.md)
- [sauvegarde et restauration d'un LXC Alpine](../../02-fiches-completes/alpine/toutes-versions/autres/18-alpine-lxc-sauvegarde-restauration-production.md)
- [préparer l'infrastructure PBS](../../01-fiches-simples/proxmox/toutes-versions/vie-du-logiciel/proxmox-backup-server/fiche-simple-hote-proxmox-backup-server-preparer-infrastructure.md)
- [installer PBS et créer le datastore](../../01-fiches-simples/proxmox/toutes-versions/vie-du-logiciel/proxmox-backup-server/fiche-simple-hote-proxmox-backup-server-installer-datastore.md)
- [relier Proxmox VE à PBS](../../01-fiches-simples/proxmox/toutes-versions/vie-du-logiciel/proxmox-backup-server/fiche-simple-hote-proxmox-backup-server-relier-pve-pbs.md)
- [tester la restauration](../../01-fiches-simples/proxmox/toutes-versions/vie-du-logiciel/proxmox-backup-server/fiche-simple-hote-proxmox-backup-server-tester-restauration.md)
- [exploitation et incident](../../01-fiches-simples/proxmox/toutes-versions/vie-du-logiciel/proxmox-backup-server/fiche-simple-hote-proxmox-backup-server-exploitation-incident.md)
- [cadrer la protection](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-cadrer-protection.md)
- [configurer PBS pour le CT](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-configurer-pbs.md)
- [vérifier le résultat de sauvegarde](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-verifier-resultat.md)
- [restaurer le CT en isolation](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-restaurer-isoler.md)
- [reprendre le service en production](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-reprise-production.md)
- [gérer le retour arrière et la conservation](../../01-fiches-simples/alpine/toutes-versions/vie-du-systeme/fiches-par-theme/sauvegarde-restauration/fiche-simple-lxc-alpine-sauvegarde-retour-arriere-conservation.md)

## Sources officielles

- [Historique](https://pbs.proxmox.com/wiki/index.php/Roadmap)
- [Installation](https://pbs.proxmox.com/docs/installation.html)
