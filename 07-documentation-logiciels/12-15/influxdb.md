# InfluxDB

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-influxdb.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : InfluxDB 3 Core est la voie documentée actuelle ; l’installateur et l’image `3-core` suivent la dernière build, mais la documentation officielle consultée ne donne pas de numéro de release courant. Référence de build précise non confirmée. OSS 1.x et OSS 2.x restent des branches documentées séparément, avec procédures de migration distinctes.

La référence de build courante n’étant pas confirmée, vérifier le tag ou le paquet exact dans la documentation officielle avant installation ou migration.

## Installation et exploitation

Linux : suivre la procédure de paquets ou binaire de la branche. Docker : la documentation 3 Core décrit aussi l’installation en conteneur. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Pour [InfluxDB 3 Core](https://docs.influxdata.com/influxdb3/core/install/), l'éditeur documente Linux, macOS et Windows, les paquets DEB/RPM Linux et l'image `influxdb:3-core` en AMD64 et ARM64. Les procédures OSS 1.x ou 2.x ne sont pas interchangeables avec ce guide 3 Core ; la fiche locale cible Debian 13. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Protéger jetons, données et configuration ; contrôler compatibilité de l’API et stratégie de migration.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Le guide complet et les fiches opérationnelles ci-dessous ciblent InfluxDB 3 Core sur Debian 13 ; les versions OSS 1 et 2 suivent des procédures distinctes.

- [guide InfluxDB 3 Core sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/125-deploiement-influxdb-3-core-debian-13.md)
- [InfluxDB](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-influxdb.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-cadrer-pilote.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-installer-depot.md)
- [restriction réseau](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-limiter-ecoute.md)
- [jeton opérateur](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-creer-jeton-operateur.md)
- [écriture de test](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-valider-ecriture.md)
- [exploitation](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-exploitation.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-sauvegarder-restaurer.md)
- [retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/influxdb3-core/fiche-simple-influxdb3-core-debian-13-retour-arriere.md)

## Sources officielles

- [Manuel OSS 1](https://docs.influxdata.com/influxdb/v1/)
- [Manuel OSS 2](https://docs.influxdata.com/influxdb/v2/)
- [Installation 3 Core](https://docs.influxdata.com/influxdb3/core/install/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/influxdb)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
