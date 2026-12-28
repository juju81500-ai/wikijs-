# Wiki.js : versions et installations

- **Tags** : `wikijs`, `versions`, `installation`, `docker`, `migration`
- **Suivi des versions** : 2026-12

Wiki.js est un logiciel de documentation Web. Cette fiche oriente vers les procédures par branche ; elle ne suppose pas que les configurations 2.x et 3.x sont interchangeables.

## Versions et documentation

Dernières références vérifiées dans les sources officielles en décembre 2026 :

| Branche | Version de référence | Source officielle |
|---|---|---|
| 2.x | v2.5.317 (publication du 23 octobre 2026) | [Publication v2.5.317](https://github.com/requarks/wiki-v2/releases/tag/v2.5.317) |
| 3.x | 3.12.0 (tag vérifié le 24 décembre 2026) | [Tags du dépôt officiel](https://github.com/Requarks/wiki/tags) |

| Branche | Installations et sources | Couverture dans le pack |
|---|---|---|
| 1.x et versions historiques | [Historique officiel des publications](https://github.com/requarks/wiki/releases) ; rechercher la version et ses prérequis. | Pas de procédure d'installation locale vérifiée. Ne pas déployer une ancienne version sans vérifier son support et ses avis de sécurité. |
| 2.x | [Installation officielle 2.x](https://docs.requarks.io/install), [Docker](https://docs.requarks.io/install/docker), [Linux](https://docs.requarks.io/install/linux), [Windows](https://docs.requarks.io/install/windows), [macOS](https://docs.requarks.io/install/macos). | [Installation Docker, PostgreSQL et Traefik](../02-fiches-completes/transverses/docker/installation-deploiement/28-installation-wikijs-docker-postgresql-traefik.md), ciblant 2.x ; [fiches simples Docker](../01-fiches-simples/transverses/docker/wikijs/fiche-simple-docker-wikijs-preparer-hote-dns.md). |
| 3.x | [Installation officielle 3.x](https://docs.js.wiki/setup/installation) : conteneurs, Linux, Windows, macOS et Kubernetes ; [prérequis](https://docs.js.wiki/setup/requirements). | Pas encore de procédure locale complète ni de test de déploiement 3.x dans cette catégorie. |

L'historique officiel sert à retrouver les versions publiées ; il ne garantit pas qu'une version ancienne soit encore maintenue. Sélectionner la documentation correspondant à la version et à la plateforme exactes.

## Correspondance des fiches et versions

| Fiche | Périmètre indiqué | Limite de compatibilité |
|---|---|---|
| [Fiche simple : stack Compose](../01-fiches-simples/transverses/docker/wikijs/fiche-simple-docker-wikijs-definir-stack-compose.md) et [guide complet](../02-fiches-completes/transverses/docker/installation-deploiement/28-installation-wikijs-docker-postgresql-traefik.md) | Linux, Docker Compose, Wiki.js 2.x et PostgreSQL 17. | Ces exemples ciblent 2.x : ils ne constituent pas une procédure 3.x et n'ont pas été exécutés à l'occasion de cette revue. |
| [Installation officielle 3.x](https://docs.js.wiki/setup/installation) et [prérequis 3.x](https://docs.js.wiki/setup/requirements) | Conteneur ou installation sur système selon le guide officiel. | Choisir le mode et les dépendances correspondant à la version exacte ; aucune fiche simple ou complète locale 3.x n'est validée ici. |

La [documentation des prérequis 2.x](https://docs.requarks.io/install/requirements) indique notamment PostgreSQL 9.5 ou supérieur et recommande PostgreSQL ; celle de 3.x indique PostgreSQL 17 ou 18 au moment de cette revue. Ces indications ne valident pas automatiquement tous les couples de versions ni le maintien de leurs correctifs de sécurité. Vérifier les notes du couple retenu et tester en laboratoire.

## Docker et installation sur système

- **2.x avec Docker** : suivre le guide du pack lié ci-dessus, avec Docker Compose, PostgreSQL, Traefik, sauvegarde et recette. Il ne faut pas simplement remplacer son image 2.x par une image 3.x.
- **3.x avec Docker ou Kubernetes** : suivre la section conteneurs de la documentation 3.x. L'image officielle `ghcr.io/requarks/wiki:3` suit la branche majeure ; choisir une version précise ou un digest validé pour un déploiement reproductible. Éviter `latest`. Fournir une base compatible, un compte administrateur initial protégé, un stockage persistant et HTTPS. Ne pas conserver les identifiants par défaut.
- **Sur Linux, Windows ou macOS** : utiliser la procédure officielle de la branche correspondante. Installer séparément les dépendances demandées, notamment Node.js et la base de données ; ne pas supposer que les prérequis 2.x s'appliquent à 3.x.

Pour 3.x, les prérequis officiels consultés indiquent PostgreSQL 17 ou 18 avec les extensions `ltree` et `pg_trgm`, et Node.js 26 pour une installation directe. L'image Docker inclut Node.js mais pas la base de données. Ces exigences peuvent évoluer : contrôler la documentation de la version retenue.

## Migration de 2.x vers 3.x

Une mise à niveau sur place n'est pas possible selon la [procédure officielle de migration](https://docs.js.wiki/setup/upgrade#upgrade-from-2x). Ne pas réutiliser directement la base 2.x avec une image 3.x.

1. Sauvegarder la base, les fichiers et la configuration de l'instance 2.x ; tester la restauration.
2. Mettre à niveau la 2.x vers la version demandée par la procédure officielle, puis créer et télécharger le paquet d'export prévu pour 3.x.
3. Installer une nouvelle instance 3.x distincte et importer le paquet avec l'utilitaire officiel.
4. Reconfigurer notamment stockage, authentification, sécurité et messagerie, qui ne sont pas tous importés. Tester pages, pièces jointes, droits et connexions avant bascule.
5. Conserver l'instance et les sauvegardes 2.x jusqu'à validation. Un retour arrière exige un plan cohérent tenant compte des modifications intervenues après bascule.

Une mise à jour au sein de 3.x exige également une sauvegarde : restaurer seulement l'image précédente ne suffit pas après migration du schéma de base.

## Voir aussi

- [Catalogue des logiciels](catalogue.md)
- [Index de la catégorie](readme.md)
- [Guide d'exploitation Wiki.js Docker : sauvegarde et restauration](../01-fiches-simples/transverses/docker/wikijs/fiche-simple-docker-wikijs-sauvegarder-restaurer.md)
