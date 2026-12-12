# BloodHound

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-bloodhound.md) · [Index](readme.md)

## Périmètre

Cartographie de relations d'identité ; réserver collecte et analyse aux environnements expressément autorisés et protéger les données collectées.

## Versions et historique

Exemple publié : 9.11.0 ; les notes de version décrivent également les versions historiques de Community Edition.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Community Edition : le guide utilise la CLI BloodHound avec Docker Compose sur Linux, Windows ou macOS ; suivre les prérequis Docker du système, isoler la console et remplacer les secrets initiaux. Les éditions et collecteurs ont des versions distinctes.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé PingCastle / BloodHound Community Edition](../../02-fiches-completes/transverses/multi-os/installation-deploiement/audit-ad-pingcastle-bloodhound.md) : serveur multiplateforme et collecteurs selon version, sans version précise. Ne pas appliquer ses étapes à une ancienne édition sans vérifier sa documentation.

## Sources officielles

- [Démarrage Community Edition par CLI et Docker Compose](https://bloodhound.specterops.io/get-started/quickstart/community-edition-quickstart)

- [Documentation officielle](https://bloodhound.specterops.io/)
- [Versions Community Edition](https://github.com/SpecterOps/BloodHound/releases)

Contrôle des sources : 12 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
