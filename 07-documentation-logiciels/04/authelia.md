# Authelia

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-authelia.md) · [Index](readme.md)

## Périmètre

Portail d'authentification placé devant des applications via un proxy compatible ; préparer l'annuaire, le stockage et les secrets.

## Versions et historique

La dernière version stable relevée est **4.39.28** ; elle remplace 4.39.27, également citée auparavant : [publication officielle 4.39.28](https://github.com/authelia/authelia/releases/tag/v4.39.28).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Docker : suivre l'intégration officielle, fournir les secrets par fichiers et adapter proxy, stockage et domaine. Une installation binaire est également documentée ; ne pas exposer une configuration d'exemple telle quelle.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : Authelia 4.38.x, Debian 12, binaire](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-authelia.md) : exemple ancien, pas une procédure validée pour 4.39.
- [Guide complet SSO partagé : Linux, conteneurs ou paquets selon produit](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sso-keycloak-authelia-authentik.md), sans version précise.
- Le [guide officiel de migration de configuration](https://www.authelia.com/configuration/prologue/migration/) et les [migrations de stockage](https://www.authelia.com/configuration/storage/migrations/) sont à consulter avant changement de branche ; ne pas supposer qu'un ancien fichier fonctionne sans adaptation.

## Sources officielles

- [Installation système (paquet Debian, binaire)](https://www.authelia.com/integration/deployment/bare-metal/)

- [Intégration Docker](https://www.authelia.com/integration/deployment/docker/)
- [Notes de version](https://github.com/authelia/authelia/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
