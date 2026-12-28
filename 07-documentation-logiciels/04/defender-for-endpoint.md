# Microsoft Defender for Endpoint

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-defender-for-endpoint.md) · [Index](readme.md)

## Périmètre

Service de protection des terminaux ; distinguer service cloud, capteur intégré Windows et agents des autres systèmes.

## Versions et historique

Defender for Endpoint est un service à mises à jour continues : il n’existe pas de numéro de version serveur unique. Les versions de plateforme et d’agent sont distinctes selon OS et canal ; la référence globale de version est non confirmée au 27 décembre 2026. Contrôler les références de plateforme et d’agent dans la [documentation Microsoft](https://learn.microsoft.com/en-us/defender-endpoint/) avant le déploiement.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Windows, Linux et macOS : choisir le parcours d'intégration et la méthode de gestion correspondants ; contrôler licences, connectivité et compatibilité système. Ne pas traiter Docker comme substitut universel à l'agent.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé EDR : Falcon, SentinelOne et Defender](../../02-fiches-completes/transverses/multi-os/installation-deploiement/edr-crowdstrike-sentinelone-defender.md) : Windows, Linux et macOS selon agent, versions non fixées ; les conditions diffèrent selon le système.

## Sources officielles

- [Documentation du service](https://learn.microsoft.com/en-us/defender-endpoint/)
- [Intégration Linux](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-endpoint-linux)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
