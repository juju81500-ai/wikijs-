# Apache Guacamole

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-apache-guacamole.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : Apache Guacamole 1.6.0 est la dernière version publiée repérée dans le [manuel officiel 1.6.0](https://guacamole.apache.org/doc/1.6.0/gug/). Client Web et guacd doivent être alignés sur la même version ; le manuel 1.5.5 ci-dessous est historique.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, la plateforme et le cycle de vie pour le déploiement visé.

## Installation et exploitation

Linux : déployer guacd, application web et dépendances selon le manuel. Docker : suivre le chapitre officiel dédié et persister la configuration.

Le [manuel Docker 1.6.0](https://guacamole.apache.org/doc/1.6.0/gug/guacamole-docker.html) décrit les images du projet `guacamole/guacamole` et `guacamole/guacd` et une base séparée ; l'initialisation du schéma PostgreSQL ou MySQL est manuelle. Ne pas exposer guacd : il n'authentifie pas les connexions. Les indications du manuel 1.5.5 ne remplacent pas celles de 1.6.0.

Ne pas exposer les accès distants sans TLS, contrôle d’accès et authentification adaptés ; sauvegarder configuration et base.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche simple produit Guacamole — poste de travail et VDI](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-simple-apache-guacamole.md).
- [Fiche complète architecture Guacamole — MFA, SSO et haute disponibilité, multi-OS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/apache-guacamole-architecture-complete-mfa-sso-ha-cibles.md) — vérifier chaque extension avec la version déployée.

- [Déployer Apache Guacamole 1.6.0 avec Docker Compose](../../02-fiches-completes/transverses/docker/installation-deploiement/121-deploiement-apache-guacamole-1-6-docker.md)
- [cadrer le périmètre et les prérequis](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-cadrer-prerequis.md)
- [préparer les secrets et la configuration](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-preparer-secrets-compose.md)
- [initialiser le schéma PostgreSQL](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-initialiser-schema-postgresql.md)
- [démarrer et configurer le reverse proxy](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-demarrer-reverse-proxy.md)
- [sauvegarde et restauration](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-sauvegarde-restauration.md)
- [validation et contrôle d'accès](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-valider-controle-acces.md)
- [mise à jour et retour arrière](../../01-fiches-simples/transverses/docker/guacamole/fiche-simple-hote-docker-guacamole-mise-a-jour-retour-arriere.md)

## Sources officielles

- [Manuels et versions](https://guacamole.apache.org/doc/)
- [Manuel 1.6.0](https://guacamole.apache.org/doc/1.6.0/gug/)
- [Manuel 1.5.5](https://guacamole.apache.org/doc/1.5.5/gug/)
- [Conteneurs Docker](https://guacamole.apache.org/doc/gug/guacamole-docker.html)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
