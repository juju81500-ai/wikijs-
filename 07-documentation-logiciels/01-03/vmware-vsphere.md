# VMware vSphere

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-vmware-vsphere.md) · [Index](readme.md)

## Versions et historique

La documentation officielle actuelle consultée porte sur **VMware vSphere 9.0** (incluant ESX et vCenter). Le numéro de correctif le plus récent n'est pas déterminé par cette page de documentation ; vérifier les notes de version 9.0 avant une mise à jour.

- [Documentation et notes VMware vSphere 9.0](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0.html).
- [Historique, versions ou notes de l'éditeur](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0.html).
## Installation et exploitation

Installer ESXi sur matériel compatible puis déployer vCenter Server Appliance selon la version ; vérifier licence, réseau, stockage et sauvegarde.

- [Guide ou portail officiel](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0.html).

**Limites :** ESXi et vCenter sont des composants distincts ; compatibilité matérielle, accès aux médias et droits Broadcom à vérifier. Pas d'installation Docker générique.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide ESXi 8.0](../../02-fiches-completes/vmware/esxi-8/installation-deploiement/56-deploiement-vmware-esxi-8-0.md).
- [valider le matériel et le droit d'usage](../../01-fiches-simples/vmware/esxi-8/vie-du-systeme/fiches-par-theme/installation/fiche-simple-hote-vmware-esxi-8-esxi-valider-materiel-droits.md).
- [installer ESXi](../../01-fiches-simples/vmware/esxi-8/vie-du-systeme/fiches-par-theme/installation/fiche-simple-hote-vmware-esxi-8-esxi-installer-hote.md).
- [configurer les services essentiels](../../01-fiches-simples/vmware/esxi-8/vie-du-systeme/fiches-par-theme/installation/fiche-simple-hote-vmware-esxi-8-esxi-configurer-services-essentiels.md).
- [ajouter vCenter et un premier invité](../../01-fiches-simples/vmware/esxi-8/vie-du-systeme/fiches-par-theme/installation/fiche-simple-hote-vmware-esxi-8-esxi-ajouter-vcenter-premier-invite.md).
- [vérification et maintenance](../../01-fiches-simples/vmware/esxi-8/vie-du-systeme/fiches-par-theme/installation/fiche-simple-hote-vmware-esxi-8-esxi-verifier-maintenir.md).
- [créer un datastore NFS](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-datastore-nfs.md).
- [créer un vSwitch standard](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-vswitch-standard.md).
- [préparer vMotion](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-vmotion-vmkernel.md).
- [gérer les snapshots](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-snapshots.md).
- [mettre un hôte en maintenance](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-maintenance-hote.md).
- [Certificats](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-certificats.md).
- [DRS](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-drs.md).
- [HA](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-ha.md).
- [VCSA Installer](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-vcsa-installer.md).
- [VCSA Mises A Jour](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-vcsa-mises-a-jour.md).
- [VCSA Sauvegarde Restauration VAMI](../../01-fiches-simples/vmware/esxi-8/vie-du-logiciel/vsphere/fiche-simple-vm-esxi-8-vmware-vsphere-vcsa-sauvegarde-restauration-vami.md).

**Portée :** le guide complet vise **ESXi 8.0**, et les simples ESXi 8 ; il ne déploie pas automatiquement vCenter. Le [portail vSphere 8.0](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0.html) sépare installation et mise à niveau ESXi de celles de vCenter. Vérifier version exacte, matériel et chemin de migration pour les versions antérieures ou nouvelles ; Docker ne remplace pas l'hyperviseur, installations non testées.
