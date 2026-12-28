# authentik

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-authentik.md) · [Index](readme.md)

## Périmètre

Fournisseur d'identité ; préparer URL publique, stockage persistant, base et sauvegarde des secrets.

## Versions et historique

La dernière publication stable est **2026.11.1** ([source officielle](https://github.com/goauthentik/authentik/releases/tag/version/2026.11.1)), qui remplace 2026.11.0. La branche de maintenance 2026.5 est distincte ; ne pas la confondre avec la dernière branche fonctionnelle.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Docker Compose : suivre le guide officiel, renseigner les secrets et la version de l'image ; valider les exigences propres à la version avant mise à niveau.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : authentik 2024.x, Debian 12, Docker Compose](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-authentik.md) : exemple ancien, non interchangeable avec le Compose actuel.
- [Guide complet SSO partagé : Linux, conteneurs ou paquets selon produit](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sso-keycloak-authelia-authentik.md), sans version précise.
- Depuis [2025.10, Redis n'est plus utilisé](https://docs.goauthentik.io/releases/2025.10/) ; suivre la [séquence officielle de mise à niveau](https://docs.goauthentik.io/install-config/upgrade/) et sauvegarder la base. Le retour à une version antérieure n'est pas pris en charge.

## Sources officielles

- [Installation Docker Compose](https://docs.goauthentik.io/install-config/install/docker-compose/)
- [Versions publiées](https://github.com/goauthentik/authentik/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
