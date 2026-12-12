# MySQL

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-mysql.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Les manuels officiels distinguent MySQL 5.7, 8.0 et 8.4 ; sélectionner précisément la branche et son état de support.

Les numéros ci-dessus sont des repères sourcés, non un inventaire exhaustif ni une garantie de support actuel. Les archives et sélecteurs ci-dessous permettent de rechercher les autres versions. Vérifier version exacte, édition, architecture et cycle de vie avant intervention.

## Installation et exploitation

Suivre le guide d’installation du manuel pour Linux ou Windows ; ne pas transposer les paramètres entre versions.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Les fiches opérationnelles du pack visent Debian 13, sans établir l'existence d'un paquet Oracle MySQL compatible pour toute branche. Les pages Oracle d'installation n'ont pas pu être consultées automatiquement (HTTP 403) : vérifier la matrice officielle exacte pour l'édition et la version visées avant d'ajouter un dépôt ; MariaDB n'est pas automatiquement MySQL.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Sauvegarder les données, tester les incompatibilités SQL et suivre le chemin de migration documenté.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [MySQL](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-mysql.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/mysql/fiche-simple-vm-debian-13-mysql-mettre-a-jour.md)

## Sources officielles

- [Manuel 5.7](https://dev.mysql.com/doc/refman/5.7/en/)
- [Manuel 8.0](https://dev.mysql.com/doc/refman/8.0/en/)
- [Manuel 8.4](https://dev.mysql.com/doc/refman/8.4/en/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/mysql)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
