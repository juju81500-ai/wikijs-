# Snipe-IT

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-snipe-it.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 8.8.6 et 8.8.5.

- [Historique, versions ou notes de l'éditeur](https://github.com/snipe/snipe-it/releases).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Choisir installation manuelle ou Docker dans la documentation, configurer base, clé d'application et stockage persistant ; initialiser et tester la restauration.

- [Guide ou portail officiel](https://snipe-it.readme.io/docs/installation).
- [Installation Docker officielle](https://snipe-it.readme.io/docs/docker).

**Limites :** L'image et ses dépendances doivent correspondre à la version et à la méthode retenues ; ne pas exposer les secrets.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Snipe-IT](../../02-fiches-completes/transverses/docker/installation-deploiement/39-deploiement-snipe-it-8-docker-mariadb-traefik.md).
- [préparer l'architecture Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-preparer-architecture.md).
- [récupérer les fichiers officiels Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-recuperer-fichiers-officiels.md).
- [configurer l'image, les secrets et Traefik pour Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-configurer-image-secrets-traefik.md).
- [valider et démarrer Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-valider-demarrer.md).
- [recette Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-recette.md).
- [sauvegarde et restauration Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-sauvegarde-restauration.md).
- [mise à jour et retour arrière Snipe-IT](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-mise-a-jour-retour.md).

- [Importer des actifs CSV — Docker](../../01-fiches-simples/transverses/docker/snipe-it/fiche-simple-docker-snipe-it-importer-actifs-csv.md).

**Portée :** le guide complet vise **Snipe-IT 8.8.3 avec Docker, MariaDB et Traefik**, alors que 8.8.5/8.8.6 sont d'autres releases. Le [guide Docker officiel](https://snipe-it.readme.io/docs/docker) ne prend en charge que l'image `snipe/snipe-it` ; vérifier le tag, la base, les volumes et les secrets avant toute transposition ou mise à niveau. Autres couples non vérifiés ; installations non testées.
