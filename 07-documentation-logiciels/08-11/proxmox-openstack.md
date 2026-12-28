# Proxmox VE / OpenStack

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-proxmox-openstack.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Proxmox VE : la version courante publiée est [9.3](https://www.proxmox.com/en/about/company-details/press-releases/proxmox-virtual-environment-9-3) (2026-11-25). OpenStack : la dernière série publiée vérifiée est [2026.2 Hibiscus](https://releases.openstack.org/hibiscus/) ; 2027.1 apparaît dans le calendrier amont mais n’est pas encore une série publiée à la date du contrôle.

[Guide officiel d’installation ou de téléchargement](https://pve.proxmox.com/pve-docs/pve-admin-guide.html) · [Historique, versions ou compatibilité](https://docs.openstack.org/install/).
- [Versions Proxmox VE](https://pve.proxmox.com/wiki/Roadmap)
- [Versions OpenStack](https://releases.openstack.org/)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Proxmox VE : installer l’hyperviseur sur matériel compatible selon le guide. OpenStack : suivre le guide d’installation des composants pour la distribution choisie, avec identité, réseau, calcul et stockage.

Docker : aucune installation complète de ces plateformes retenue ici ; ne pas confondre hyperviseur et services conteneurisés.

**Points de vigilance.** Ce sont deux plateformes distinctes : le guide OpenStack ne constitue pas une installation de Proxmox et inversement. Consulter les prérequis réseau, stockage et les cycles propres à chaque projet.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Fiche complète : cluster Proxmox VE 8.x historique](../../02-fiches-completes/proxmox/ve-8/installation-deploiement/09-hyperviseur-proxmox-ve-8x-cluster-corosync.md) ; ne pas transposer les commandes à VE 9 sans suivre le [guide officiel de migration 8 vers 9](https://pve.proxmox.com/wiki/Upgrade_from_8_to_9).
- [Fiche complète : OpenStack, laboratoire multi-OS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-openstack-plateforme-de-laboratoire-et-controles.md) : release et distribution restent à sélectionner et vérifier. Les fiches Proxmox VE 8 ci-dessous ne décrivent pas une installation OpenStack.
- [choisir l’architecture Proxmox/OpenStack](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-choix-architecture.md)
- [préparer la VM de lab](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-preparer-lab.md)
- [installer DevStack sur Ubuntu 24-04 LTS](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/openstack/ubuntu-24-04-lts/fiche-simple-vm-ubuntu-24-04-openstack-devstack-installer-lab.md)
- [explorer séparément les API](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-explorer-apis.md)
- [sécuriser et valider le lab](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-securiser-valider-lab.md)
- [sauvegarder et restaurer le lab](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-sauvegarder-restaurer-lab.md)
- [mettre à jour et revenir en arrière](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-mise-a-jour-retour-arriere.md)
- [nettoyer le lab](../../01-fiches-simples/proxmox/ve-8/vie-du-logiciel/proxmox-openstack/fiche-simple-vm-proxmox-ve-8-proxmox-openstack-nettoyer-retour-arriere.md)
