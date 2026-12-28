# OpenVAS / Greenbone

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-openvas.md) · [Index](readme.md)

## Périmètre

OpenVAS est le scanner au sein d'un ensemble Greenbone ; distinguer scanner, gestionnaire, interface et flux de données.

## Versions et historique

Pour le composant scanner OpenVAS, la dernière publication est **23.54.2** (22 décembre 2026), qui remplace 23.53.1 ; les numéros restent propres à chaque composant GVM : [publication officielle du scanner](https://github.com/greenbone/openvas-scanner/releases/tag/v23.54.2).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux/Docker : les instructions Greenbone Community Containers sont destinées à l'évaluation, pas à la production ; les suivre avec stockage persistant, réseau d'administration et flux adaptés. La méthode source est distincte. Ne lancer aucune analyse sans autorisation.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : GVM, Debian 12, paquet Debian `gvm`](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-openvas.md), version à relever ; ce n'est pas le déploiement Greenbone Community Containers.
- [Guide complet partagé Nessus / OpenVAS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/scan-vulnerabilites-nessus-openvas.md), versions non fixées. Le scanner, le gestionnaire, les flux et les images ont des versions distinctes ; vérifier leur combinaison.

## Sources officielles

- [Greenbone Community Containers : installation](https://greenbone.github.io/docs/latest/22.4/container/)

- [Documentation Greenbone](https://docs.greenbone.net/)
- [Versions du scanner](https://github.com/greenbone/openvas-scanner/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
