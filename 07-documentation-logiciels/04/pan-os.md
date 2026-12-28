# PAN-OS

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-pan-os.md) · [Index](readme.md)

## Périmètre

Système des pare-feu Palo Alto Networks ; distinguer matériel, VM-Series et gestion centralisée Panorama.

## Versions et historique

La branche courante est **PAN-OS 12.2**, dont les notes recensent la révision **12.2.5** ; 9.1 et 11.0 sont en fin de vie, contrairement à une branche courante. Vérifier disponibilité par modèle et chemin de mise à niveau dans les [notes officielles 12.2](https://docs.paloaltonetworks.com/ngfw/release-notes/12-2).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Appliquer le guide de déploiement du modèle ou de la plateforme virtuelle, après sauvegarde et validation de licence. Docker : aucune installation générique affirmée.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé de durcissement des pare-feu](../../02-fiches-completes/transverses/multi-os/installation-deploiement/appliances-pare-feu-forti-pan-cisco-stormshield.md) : PAN-OS physique ou virtuel, version et modèle non fixés. Une procédure pour une branche ne garantit pas les autres.

## Sources officielles

- [Documentation PAN-OS](https://docs.paloaltonetworks.com/pan-os)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
