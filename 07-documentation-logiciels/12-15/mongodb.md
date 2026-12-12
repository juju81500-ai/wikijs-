# MongoDB

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-mongodb.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Le manuel officiel est versionné ; choisir édition Community ou Enterprise et version, notamment avant une mise à niveau majeure.

Les numéros ci-dessus sont des repères sourcés, non un inventaire exhaustif ni une garantie de support actuel. Les archives et sélecteurs ci-dessous permettent de rechercher les autres versions. Vérifier version exacte, édition, architecture et cycle de vie avant intervention.

## Installation et exploitation

Installer Community selon le tutoriel du système choisi ; les images et déploiements en conteneurs ont leurs propres limites à vérifier. Docker : méthode non vérifiée ici.

La [procédure MongoDB Community 8.0 pour Debian](https://www.mongodb.com/docs/v8.0/tutorial/install-mongodb-on-debian/) indique Debian 12 Bookworm en x86-64, et non Debian 13. Les fiches Debian 13 ci-dessous ne prouvent donc pas que 8.0 y soit supporté ; ne pas substituer le dépôt Bookworm sur Trixie sans validation explicite de l'éditeur. Consulter la matrice de la version choisie ou utiliser une combinaison officiellement documentée.

Activer authentification et contrôle réseau, sauvegarder et vérifier les étapes de mise à niveau.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches opérationnelles suivantes ciblent Debian 13, version de MongoDB à préciser ; leur présence ne prouve pas sa prise en charge.

- [MongoDB](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-mongodb.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/mongodb/fiche-simple-vm-debian-13-mongodb-mettre-a-jour.md)

## Sources officielles

- [Manuel et versions](https://www.mongodb.com/docs/manual/)
- [Installation Community](https://www.mongodb.com/docs/manual/administration/install-community/)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
