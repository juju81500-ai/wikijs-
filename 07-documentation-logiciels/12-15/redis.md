# Redis

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-redis.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière release officielle repérée est [Redis 8.12.2](https://github.com/redis/redis/releases/tag/8.12.2). Les références 8.8.6 et 8.10.5 sont dépassées ; contrôler la version et l’offre Redis réellement déployées avant de suivre les instructions.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’offre, l’édition et le cycle de vie du serveur déployé.

## Installation et exploitation

Linux : choisir paquets ou compilation selon documentation. Docker : voir la méthode du guide officiel. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Le [guide Redis Open Source](https://redis.io/docs/latest/operate/oss_and_stack/install/) distingue Linux, macOS et Windows via Docker uniquement. La fiche locale vise Debian 13 ; la version réellement fournie par le dépôt choisi et sa compatibilité applicative restent à vérifier. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Ne pas exposer le port publiquement ; définir authentification, persistance, sauvegarde et politique mémoire.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches opérationnelles ci-dessous ciblent Debian 13 ; la version du paquet Redis dépend du dépôt sélectionné.

- [Redis](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-redis.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/redis/fiche-simple-vm-debian-13-redis-mettre-a-jour.md)

## Sources officielles

- [Documentation Redis](https://redis.io/docs/latest/)
- [Installation](https://redis.io/docs/latest/operate/oss_and_stack/install/)
- [Archives des releases](https://github.com/redis/redis/releases)
- [Installation Redis Open Source](https://redis.io/docs/latest/operate/oss_and_stack/install/install-stack/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/redis)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
