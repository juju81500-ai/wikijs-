# MariaDB Server

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-mariadb.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : les notes officielles identifient [MariaDB 12.3](https://mariadb.com/docs/release-notes/community-server/12.3) comme série LTS, [13.1](https://mariadb.com/docs/release-notes/community-server/13.1) comme rolling et [13.2](https://mariadb.com/docs/release-notes/community-server/13.2) comme développement. Le numéro de correctif courant n’est pas confirmé dans la page d’index ; vérifier le paquet exact et son support avant mise à niveau. La procédure MariaDB 11 du pack n’est pas une consigne pour les branches plus récentes.

La référence de branche ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier le numéro de correctif, l’édition et le cycle de maintenance avant intervention.

## Installation et exploitation

Linux et Windows : choisir l’installation et la distribution appropriées dans le guide.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Sauvegarder et tester la restauration ; contrôler le chemin de mise à niveau et la compatibilité des applications.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète pile LEMP — Ubuntu Server 24.04, Nginx / PHP 8.3 / MariaDB](../../02-fiches-completes/ubuntu/24-04/installation-deploiement/20-pile-lemp-ubuntu-server-24-04-nginx-php83-mariadb.md)
- [Fiche complète pile web — Rocky Linux 9, Nginx / PHP / MariaDB](../../02-fiches-completes/rocky-linux/9/installation-deploiement/23-pile-web-rocky-linux-9-nginx-php-mariadb.md)

Les autres fiches opérationnelles ci-dessous ciblent Debian 13 ; identifier la version MariaDB installée.

- [guide LEMP Debian 13 (MariaDB)](../../02-fiches-completes/debian/13/installation-deploiement/02-pile-lemp-debian-13-nginx-php-mariadb.md)
- [MariaDB](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-mariadb.md)
- [sécuriser MariaDB et créer la base](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-lemp-securiser-mariadb.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-prerequis-limites.md)
- [11](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-database-installation-mariadb-11.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/mariadb/fiche-simple-vm-debian-13-mariadb-mettre-a-jour.md)

## Sources officielles

- [Installation](https://mariadb.com/docs/server/server-management/install-and-upgrade-mariadb/installing-mariadb)
- [Notes des versions](https://mariadb.com/docs/release-notes/community-server/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/mariadb)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
