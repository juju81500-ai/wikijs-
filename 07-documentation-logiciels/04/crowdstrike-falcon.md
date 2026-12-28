# CrowdStrike Falcon

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-crowdstrike-falcon.md) · [Index](readme.md)

## Périmètre

Protection des terminaux pilotée par console ; les capteurs, modules et systèmes compatibles dépendent de l'abonnement.

## Versions et historique

Falcon est un service SaaS à mises à jour continues, sans numéro public unique de version applicable à la console et à tous les capteurs. Au contrôle du 27 décembre 2026, la référence publique de version du capteur est non confirmée : elle dépend de l’OS, du canal et du tenant ; consulter les notes et téléchargements authentifiés du [portail technique Falcon](https://www.crowdstrike.com/en-us/resources/tech-hub/).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Depuis la console et le portail client, obtenir le capteur et son identifiant d'organisation, puis suivre le guide propre au système. Une image Docker générique n'est pas déduite de l'existence d'un agent.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé EDR : Falcon, SentinelOne et Defender](../../02-fiches-completes/transverses/multi-os/installation-deploiement/edr-crowdstrike-sentinelone-defender.md) : Windows, Linux, macOS selon produit et capteur ; versions non fixées. Consulter la matrice du tenant pour les anciens et nouveaux systèmes.

## Sources officielles

- [Ressources techniques Falcon](https://www.crowdstrike.com/en-us/resources/tech-hub/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
