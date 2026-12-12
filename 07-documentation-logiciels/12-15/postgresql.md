# PostgreSQL

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-postgresql.md) · [Index des familles 12–15](readme.md)

## Versions et historique

L’index officiel donne accès aux manuels des versions courantes et historiques, notamment 15 et 16 ; choisir le manuel correspondant au serveur.

La [politique de versions PostgreSQL](https://www.postgresql.org/support/versioning/) indique que la branche 14 a atteint sa fin de support le 12 novembre 2026 ; les branches 15 à 19 y sont listées comme maintenues. Le support communautaire d'une branche ne garantit pas celui d'une combinaison OS/application.

Les numéros ci-dessus sont des repères sourcés, non un inventaire exhaustif ni une garantie de support actuel. Les archives et sélecteurs ci-dessous permettent de rechercher les autres versions. Vérifier version exacte, édition, architecture et cycle de vie avant intervention.

## Installation et exploitation

Linux, Windows et macOS : choisir les paquets ou installateurs indiqués par le projet.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Sauvegarder et tester restauration ; une mise à niveau majeure nécessite une procédure explicite telle que pg_upgrade ou export/import.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches opérationnelles ci-dessous ciblent Debian 13 ; relever la version PostgreSQL réellement installée avant de choisir son manuel.

- [PostgreSQL](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-postgresql.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-prerequis-limites.md)
- [17](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-database-installation-postgresql-17.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-postgresql-mettre-a-jour.md)

## Sources officielles

- [Manuels et versions](https://www.postgresql.org/docs/)
- [Téléchargements par OS](https://www.postgresql.org/download/)
- [Manuel PostgreSQL 15](https://www.postgresql.org/docs/15/)
- [Manuel PostgreSQL 16](https://www.postgresql.org/docs/16/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/postgres)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
