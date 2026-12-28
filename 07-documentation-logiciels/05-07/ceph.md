# Ceph

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/06-stockage-et-san-nas/fiche-logiciel-ceph.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La branche stable la plus récente est Umbrella 21.2.2 ; Tentacle 20.2.6 reste une branche active. Squid 19.2.8 a atteint sa fin de vie estimée le 2026-12-02. Pour la production, retenir une branche stable encore maintenue et vérifier les notes de mise à niveau. [Versions et état des branches Ceph](https://docs.ceph.com/en/latest/releases/).

## Installation et mise en service

Ceph documente cephadm sur hôtes Linux et d'autres méthodes. Cephadm orchestre des démons conteneurisés avec Podman ou Docker ; suivre le guide et les prérequis plutôt que lancer une image isolée.

Le [manuel Tentacle de cephadm](https://docs.ceph.com/en/tentacle/cephadm/install/) exige notamment systemd, synchronisation horaire et Podman ou Docker. Ses méthodes d'installation par distribution et par téléchargement sont exclusives ; vérifier aussi la [compatibilité Podman](https://docs.ceph.com/en/tentacle/cephadm/compatibility/). Le guide du pack vise Tentacle 20.2.4 sur Ubuntu 22.04 : autres combinaisons non validées et installation non testée ici.

La [matrice Ceph Tentacle](https://docs.ceph.com/en/tentacle/start/os-recommendations/) classe Ubuntu 22.04 en A (paquets et tests complets) et Debian 12 en C (paquets uniquement) ; Ubuntu 22.04 figure aussi parmi les hôtes d'images conteneur testés. Cela ne remplace pas un test de la procédure locale.

## Limites et précautions

Prévoir réseau, disques dédiés, quorum et capacité de récupération ; ne pas déployer sur des disques contenant des données à conserver.

## Procédures du pack liées depuis la fiche

- [Fiche complète — cephadm, Ceph Tentacle 20.2.4 sur Ubuntu 22.04](../../02-fiches-completes/ubuntu/22-04/installation-deploiement/67-deploiement-ceph-tentacle-20-2-4-ubuntu-22-04.md)
- [Fiche simple — contrôle de santé Ceph, Ubuntu, version non précisée](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-verifier-sante-cluster.md)
- [cadrer le périmètre Ceph](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-cadrer-perimetre.md)
- [préparer les nœuds Ceph](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-preparer-noeuds.md)
- [installer cephadm et amorcer le cluster](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-installer-cephadm-bootstrap.md)
- [ajouter les nœuds et les Monitors](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-ajouter-noeuds-monitors.md)
- [ajouter des OSD sans consommer le mauvais disque](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-ajouter-osd.md)
- [créer un pool RBD pilote](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-pool-rbd-pilote.md)
- [contrôler et exploiter le cluster](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-controler-exploiter.md)
- [sauvegarde, mise à niveau et retrait](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-sauvegarde-upgrade-retrait.md)
- [limites de validation](../../01-fiches-simples/ubuntu/toutes-versions/vie-du-logiciel/ceph/fiche-simple-vm-ubuntu-ceph-limites-validation.md)

## Sources officielles

- [Historique des versions](https://docs.ceph.com/en/latest/releases/)
- [Choix d'installation](https://docs.ceph.com/en/latest/install/)
- [Déploiement cephadm](https://docs.ceph.com/en/latest/cephadm/install/)
