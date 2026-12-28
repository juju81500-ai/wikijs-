# Apache Guacamole

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-apache-guacamole.md) · [Index](readme.md)

## Périmètre

Passerelle web d'accès distant ; isoler guacd et la base, protéger les comptes et publier la console uniquement en HTTPS.

## Versions et historique

Au contrôle du 27 décembre 2026, Apache publie **Guacamole 1.6.0** comme dernière version (la 1.5.x est antérieure) : [répertoire de distribution officiel](https://downloads.apache.org/guacamole/1.6.0/) et [manuel 1.6.0](https://guacamole.apache.org/doc/1.6.0/). La version 1.6.0 déjà documentée reste actuelle.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : suivre le manuel serveur/client correspondant à la version et prévoir Tomcat et une base selon la méthode retenue. Docker : images officielles distinctes guacd et client ; configurer explicitement la base et la persistance, puis sécuriser le reverse proxy.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [Apache Guacamole 1.6.0 avec Docker Compose](../../02-fiches-completes/transverses/docker/installation-deploiement/121-deploiement-apache-guacamole-1-6-docker.md)
- [cadrer le périmètre et les prérequis](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-cadrer-prerequis.md)
- [préparer les secrets et la configuration](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-preparer-secrets-compose.md)
- [initialiser le schéma PostgreSQL](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-initialiser-schema-postgresql.md)
- [démarrer et configurer le reverse proxy](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-demarrer-reverse-proxy.md)
- [sauvegarde et restauration](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-sauvegarde-restauration.md)
- [validation et contrôle d'accès](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-valider-controle-acces.md)
- [mise à jour et retour arrière](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-mise-a-jour-retour-arriere.md)

## Autres fiches et compatibilité

- [Fiche simple Debian 13 / Docker Compose, version à préciser](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-apache-guacamole.md) ; [variante poste de travail](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-simple-apache-guacamole.md).
- [Architecture complète Guacamole 1.6.0 : MFA, SSO et HA](../../02-fiches-completes/transverses/multi-os/installation-deploiement/apache-guacamole-architecture-complete-mfa-sso-ha-cibles.md). Les extensions et le schéma de base doivent correspondre à la version retenue ; les exemples ne prouvent pas la compatibilité des autres versions.

## Sources officielles

- [Manuel 1.6.0 et Docker](https://guacamole.apache.org/doc/1.6.0/gug/guacamole-docker.html)
- [Archives Apache](https://archive.apache.org/dist/guacamole/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
