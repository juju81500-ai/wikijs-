# Cisco ISE

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-cisco-ise.md) · [Index](readme.md)

## Périmètre

Contrôle d'accès réseau : prévoir réseau d'administration, DNS, certificats et intégration annuaire.

## Versions et historique

La branche courante documentée est **Cisco ISE 3.5**, dont le **cumulative patch 6** est paru le 22 décembre 2026 ; le patch 5 est donc dépassé : [notes officielles ISE 3.5](https://www.cisco.com/c/en/us/td/docs/security/ise/3-5/release_notes/cisco-ise-release-notes-35.html). Vérifier la compatibilité avant déploiement du correctif.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Déployer l'appliance physique ou virtuelle selon la plateforme et le guide Cisco choisis ; valider compatibilité d'hyperviseur, ressources et licences. Docker : non identifié.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet Cisco ISE : cadrage appliance physique ou virtuelle](../../02-fiches-completes/transverses/multi-os/installation-deploiement/controle-acces-cisco-ise.md), version non précisée. Vérifier la plateforme et l'hyperviseur pour chaque version.

## Sources officielles

- [Support Cisco ISE](https://www.cisco.com/c/en/us/support/security/identity-services-engine/tsd-products-support-series-home.html) : page de support accessible, guides et téléchargements à vérifier selon version et droits.

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
