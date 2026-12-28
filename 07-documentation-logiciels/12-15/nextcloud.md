# Nextcloud

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-nextcloud.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière branche serveur disponible repérée est Nextcloud [35.0.4](https://github.com/nextcloud/server/releases/tag/v35.0.4) ; les branches 34.0 et 33.0 ont respectivement 34.0.7 et 33.0.12 dans les archives consultées. Les versions de branches distinctes ne remplacent pas les étapes de mise à niveau documentées.

Les références ci-dessus sont des repères au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier le chemin de mise à niveau et le cycle de vie de la branche.

## Installation et exploitation

Linux : déployer le serveur PHP et ses dépendances selon le manuel. Docker : l'[image `nextcloud` documentée par le projet](https://github.com/nextcloud/docker/blob/master/README.md) est maintenue par des bénévoles de la communauté ; le projet distingue Nextcloud All-in-One, maintenu par Nextcloud GmbH. Vérifier leurs versions et leurs conditions respectives.

La [documentation Nextcloud 29](https://docs.nextcloud.com/server/29/admin_manual/installation/system_requirements.html) liste notamment Debian 12, Ubuntu 22.04 LTS et PHP 8.0 à 8.3 (8.0 déprécié, 8.2 recommandé) pour une installation serveur native. Ces exigences historiques ne valident pas Nextcloud 29 sur Debian 13 ni les versions récentes ; le guide Docker ci-dessous concerne une **migration** d'une installation 29 existante, pas une nouvelle installation de référence.

Configurer HTTPS, tâches de fond et stockage persistant ; sauvegarder fichiers, base et configuration ensemble avant mise à niveau.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète — migration de Nextcloud 29 existant sous Docker](../../02-fiches-completes/transverses/docker/installation-deploiement/05-cloud-prive-nextcloud-29-docker-mariadb-redis.md)
- [Fiche simple — déploiement Nextcloud sur hôte Debian / Ubuntu avec Docker Engine 24+ et Compose v2 ; versions des images à vérifier](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-conteneur-cloud-deploiement-nextcloud.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/nextcloud/fiche-simple-vm-debian-13-nextcloud-mise-a-jour-retour-arriere.md)
- [préparer la migration](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-nextcloud29-migration-preparer.md)
- [sauvegarder et tester la restauration](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-nextcloud29-migration-sauvegarder-tester-restauration.md)
- [mettre à niveau de façon contrôlée](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-nextcloud29-migration-mise-a-niveau-controlee.md)
- [contrôler après migration](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-nextcloud29-migration-controles.md)
- [revenir en arrière en cas d'échec](../../01-fiches-simples/transverses/docker/nextcloud/fiche-simple-docker-nextcloud29-migration-retour-arriere.md)
- [Nextcloud](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-simple-nextcloud.md)

## Sources officielles

- [Manuel administrateur et versions](https://docs.nextcloud.com/server/latest/admin_manual/)
- [Installation serveur](https://docs.nextcloud.com/server/latest/admin_manual/installation/)
- [Image Docker du projet](https://github.com/nextcloud/docker)
- [Archives des releases serveur](https://github.com/nextcloud/server/releases)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
