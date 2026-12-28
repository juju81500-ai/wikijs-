# DMZ

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-dmz.md) · [Index](readme.md)

## Périmètre

Architecture réseau et non logiciel : placer les services exposés dans une zone distincte, limiter les flux et journaliser les passages.

## Versions et historique

Une DMZ est un modèle d’architecture, pas un logiciel versionné. Il n’existe donc pas de version produit à relever ; dater et versionner le schéma réseau, les règles et les configurations des équipements concernés.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Aucune installation Docker ou système d'une DMZ en tant que produit ; réaliser le cloisonnement avec les équipements et guides du pack, après validation des flux.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [guide DMZ](../../02-fiches-completes/transverses/multi-os/autres/86-conception-dmz-segmentation-flux-multi-os.md)
- [checklist de flux](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-dmz-valider-flux-zone-lab.md)

## Sources officielles

- [Guide NIST de pare-feu](https://csrc.nist.gov/pubs/sp/800/41/r1/final)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
