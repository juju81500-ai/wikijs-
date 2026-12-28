# Segmentation des zones

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-segmentation-des-zones.md) · [Index](readme.md)

## Périmètre

Principe d'architecture, pas produit : inventorier les zones, propriétaires, flux nécessaires et points de filtrage.

## Versions et historique

La segmentation des zones est une méthode d’architecture, sans version logicielle unique. Versionner et dater les matrices de flux, règles, schémas et changements propres aux équipements utilisés.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Pas d'installation système ou Docker du concept : appliquer les règles sur les équipements effectivement déployés et contrôler les flux autorisés et refusés.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [guide DMZ](../../02-fiches-completes/transverses/multi-os/autres/86-conception-dmz-segmentation-flux-multi-os.md)
- [checklist de flux](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-dmz-valider-flux-zone-lab.md)

## Sources officielles

- [Guide NIST de pare-feu](https://csrc.nist.gov/pubs/sp/800/41/r1/final)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
