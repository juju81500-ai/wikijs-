# Keycloak

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-keycloak.md) · [Index](readme.md)

## Périmètre

Fournisseur d'identité ; préparer base, DNS, TLS, sauvegardes et protection de la console d'administration.

## Versions et historique

La dernière version stable est **26.8.4**, publiée le 21 décembre 2026 ; elle remplace 26.8.2. La branche de maintenance 26.7 existe séparément : [publication officielle Keycloak 26.8.4](https://github.com/keycloak/keycloak/releases/tag/26.8.4). Lire le guide de migration avant mise à niveau.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : distribution serveur depuis les guides officiels. Conteneur : suivre le guide officiel, externaliser base et secrets et construire une image adaptée à la production plutôt que réutiliser le mode développement.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : Keycloak 26.x, Debian 12, distribution ZIP](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-keycloak.md).
- [Guide complet SSO partagé : Linux, conteneurs ou paquets selon produit](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sso-keycloak-authelia-authentik.md), sans version précise. Java, extensions et migration doivent être vérifiés pour chaque version ; la fiche 26.x n'établit pas le fonctionnement d'une ancienne version.

## Sources officielles

- [Guides serveur](https://www.keycloak.org/guides)
- [Guide conteneur](https://www.keycloak.org/server/containers)
- [Versions](https://github.com/keycloak/keycloak/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
