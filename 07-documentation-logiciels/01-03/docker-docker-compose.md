# Docker / Docker Compose

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-docker-docker-compose.md) · [Index](readme.md)

## Versions et historique

Repères courants distincts : **Docker Engine 29.10.2** (10 décembre 2026) et **Docker Compose 5.8.1** (27 novembre 2026). Compose est versionné indépendamment de l'Engine.

- [Docker Engine 29.10.2](https://docs.docker.com/engine/release-notes/29/).
- [Docker Compose 5.8.1](https://github.com/docker/compose/releases/tag/v5.8.1).
- [Historique, versions ou notes de l'éditeur](https://docs.docker.com/engine/release-notes/).
## Installation et exploitation

Sur Linux choisir la distribution et installer Engine puis le plugin Compose selon les guides ; sur Windows/macOS suivre Docker Desktop et ses conditions propres.

- [Guide ou portail officiel](https://docs.docker.com/engine/install/).
- [Docker Desktop pour Windows et macOS](https://docs.docker.com/get-docker/desktop/) : vérifier prérequis, droits et conditions d'utilisation avant de lancer l'installateur.
- [Historique Engine 28](https://docs.docker.com/engine/release-notes/28/).
- [Historique Compose](https://docs.docker.com/compose/releases/release-notes/).
- [Installer Compose](https://docs.docker.com/compose/install/).

**Limites :** Docker Engine et Compose ont des numéros indépendants ; Docker Desktop ne doit pas être assimilé à une installation Engine native sur chaque système.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide de durcissement Docker](../../02-fiches-completes/transverses/docker/autres/32-hardening-hote-docker-production.md).
- [guide de sauvegarde Compose](../../02-fiches-completes/transverses/docker/autres/37-sauvegarde-restauration-stacks-docker.md).
- [inventorier et protéger le plan de contrôle](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-inventaire-plan-controle.md).
- [réduire les privilèges des conteneurs](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-reduire-privileges.md).
- [maîtriser les images et les mises à jour](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-images-mises-a-jour.md).
- [segmenter les réseaux et protéger les données](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-segmentation-donnees.md).
- [limiter les ressources et les journaux](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-ressources-journaux.md).
- [vérifier et exploiter](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-verifier-exploiter.md).
- [répondre à un incident](../../01-fiches-simples/transverses/docker/securite/fiche-simple-hote-docker-securite-hardening-reponse-incident.md).
- [inventorier la stack](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-inventorier.md).
- [définir la méthode de cohérence](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-coherence.md).
- [sauvegarder une base PostgreSQL](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-dump-postgresql.md).
- [sauvegarder volumes et configuration](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-volumes-config.md).
- [vérifier la sauvegarde](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-verifier-sauvegarde.md).
- [restaurer sur un environnement isolé](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-restaurer.md).
- [reprise et prévention des pertes](../../01-fiches-simples/transverses/docker/sauvegarde-restauration/fiche-simple-hote-docker-stack-reprise.md).

- [Installer Engine et Compose sur un hôte Docker](../../01-fiches-simples/transverses/docker/installation-systeme/fiche-simple-hote-docker-installation-engine-et-compose.md).

**Portée et versions :** les guides complets couvrent durcissement et sauvegarde Compose, sans fixer Engine/Compose. La documentation actuelle d'installation Engine liste [Debian 12 et 13](https://docs.docker.com/engine/install/debian/) et [Ubuntu 22.04, 24.04, 26.04 et 26.10](https://docs.docker.com/engine/install/ubuntu/) ; cela ne valide pas les anciennes branches Engine 28/29 sur tous ces OS. Compose est un composant versionné séparément ; le dépôt officiel installe le plugin `docker-compose-plugin`. Le script de commodité n'est pas recommandé pour la production. Autres couples non vérifiés ; installations non testées.
