# iTop

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-itop.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 3.3.0 et 3.2.3-3.

- [Historique, versions ou notes de l'éditeur](https://github.com/Combodo/iTop/releases).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sur serveur compatible, préparer Apache, PHP et base, déployer l'archive et lancer l'assistant ; configurer les tâches de fond.

- [Guide ou portail officiel](https://www.itophub.io/wiki/page?id=latest:install:installing_itop).

**Limites :** Vérifier la matrice PHP/base pour chaque branche ; Docker et Windows serveur non confirmés ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide iTop](../../02-fiches-completes/transverses/multi-os/installation-deploiement/40-deploiement-itop-3-3-debian12-ubuntu2404.md).
- [dimensionner et préparer](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-dimensionner-preparer.md).
- [installer Apache, PHP et MariaDB](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-installer-apache-php-mariadb.md).
- [créer une base et un compte dédiés](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-creer-base-compte-dedie.md).
- [installer le paquet officiel](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-installer-paquet-officiel.md).
- [exécuter l'assistant initial](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-assistant-initial.md).
- [activer les tâches planifiées](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-activer-taches-planifiees.md).
- [vérifier, sauvegarder et mettre à jour](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-verifier-sauvegarder-maj.md).

- [Tâches de fond et cron — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/itop/fiche-simple-vm-debian-12-itop-cron-taches-arriere-plan.md).

**Portée :** le guide complet vise **iTop 3.3 sur Debian 12 ou Ubuntu 24.04**, les simples liées Debian 12. Le [guide officiel 3.3](https://www.itophub.io/wiki/page?id=3_3_0:install:installing_itop) décrit une installation Ubuntu avec Apache et MariaDB, sans certifier ici chaque couple de version du pack. Vérifier séparément PHP, base et extensions pour 3.2 et les branches antérieures ; Docker non confirmé, installations non testées.
