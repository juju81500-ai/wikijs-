# Traefik Proxy

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-traefik.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière release stable repérée est [Traefik Proxy 3.8.3](https://github.com/traefik/traefik/releases/tag/v3.8.3). Les branches 2.11 et 3.0 ci-dessous documentent des références historiques ; vérifier les changements de configuration avant migration.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la branche et les changements requis avant migration.

## Installation et exploitation

Binaire ou conteneur : suivre le guide de démarrage de la branche visée ; Docker est un fournisseur de configuration documenté.

Le [guide officiel de migration v2 vers v3](https://doc.traefik.io/traefik/v3.0/migration/v2-to-v3/) distingue les changements de configuration statique de la transition progressive des règles dynamiques. La fiche complète ci-dessous porte sur Traefik **v3.1 avec Docker** ; elle ne valide pas directement une configuration 2.11.

Sécuriser le tableau de bord et l’accès à l’API Docker ; persister les certificats et tester les routes.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche simple Traefik Docker — préparation DNS, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-traefik-preparer-dns.md)
- [Fiche simple Traefik Docker — configuration statique, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-traefik-configuration-statique.md)
- [Fiche simple Traefik Docker — premier service, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-traefik-premier-service.md)
- [Fiche simple Traefik Docker — vérification et exploitation, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-traefik-verifier-exploiter.md)
- [Fiche simple Traefik Docker — mise à jour et retour arrière, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-traefik-mise-a-jour-retour.md)
- [Fiche simple Traefik Docker — déploiement du reverse proxy, version à préciser](../../01-fiches-simples/transverses/docker/traefik/fiche-simple-docker-conteneur-gestion-deploiement-traefik-rev.md)

- [guide Traefik v3.1 et Let's Encrypt sous Docker](../../02-fiches-completes/transverses/docker/installation-deploiement/06-reverse-proxy-traefik-v31-letsencrypt-docker.md)
- [Traefik](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-traefik.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/traefik/fiche-simple-vm-debian-13-traefik-mettre-a-jour.md)

## Sources officielles

- [Documentation 2.11](https://doc.traefik.io/traefik/v2.11/)
- [Documentation 3.0](https://doc.traefik.io/traefik/v3.0/)
- [Démarrage actuel](https://doc.traefik.io/traefik/getting-started/quick-start/)
- [Archives des releases](https://github.com/traefik/traefik/releases)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
