# Proxmox VE

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-proxmox-ve.md) · [Index](readme.md)

## Versions et historique

Dernière version publiée vérifiée : **Proxmox VE 9.3** (25 novembre 2026). La branche 9.0 citée précédemment n'est plus le repère courant.

- [Annonce Proxmox VE 9.3](https://www.proxmox.com/en/about/company-details/press-releases/proxmox-virtual-environment-9-3).
- [Historique, versions ou notes de l'éditeur](https://pve.proxmox.com/wiki/Roadmap).
## Installation et exploitation

Installer l'hyperviseur par ISO ou selon la méthode Debian documentée pour la version, configurer réseau et stockage puis vérifier sauvegarde avant cluster.

- [Guide ou portail officiel](https://pve.proxmox.com/pve-docs/pve-admin-guide.html).

**Limites :** Hyperviseur et non application Docker ; vérifier matériel et version Debian associée avant toute mise à niveau.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Proxmox VE](../../02-fiches-completes/proxmox/ve-8/installation-deploiement/09-hyperviseur-proxmox-ve-8x-cluster-corosync.md).
- [Cycle de vie complet — Proxmox VE 8](../../02-fiches-completes/proxmox/ve-8/cycle-de-vie-50-etapes.md).
- [Sommaire des fiches simples système — Proxmox VE 8](../../01-fiches-simples/proxmox/ve-8/vie-du-systeme/sommaire-vie-du-systeme-proxmox-ve-8.md).
- [Sommaire des fiches simples logiciels — Proxmox VE 8](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/sommaire-vie-du-logiciel-proxmox-ve-8.md).
- [préparer les nœuds](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/cluster-corosync/fiche-simple-hote-proxmox-ve-8-cluster-preparer.md).
- [créer le cluster](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/cluster-corosync/fiche-simple-hote-proxmox-ve-8-cluster-creer.md).
- [valider quorum et stockage](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/cluster-corosync/fiche-simple-hote-proxmox-ve-8-cluster-valider.md).
- [sécuriser l'administration](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/cluster-corosync/fiche-simple-hote-proxmox-ve-8-cluster-securiser.md).
- [maintenance et incidents](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/cluster-corosync/fiche-simple-hote-proxmox-ve-8-cluster-maintenance.md).

**Portée :** le guide complet et les simples ciblent **Proxmox VE 8.x**, alors que les repères 9.0 et 9.3 sont de la branche 9. Les procédures de cluster 8.x ne constituent pas une procédure de mise à niveau 8 vers 9 : consulter la [documentation Proxmox](https://pve.proxmox.com/pve-docs/) correspondant à la branche et aux prérequis de migration. Autres couples matériels/versions non vérifiés ; installations non testées.
