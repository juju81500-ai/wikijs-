# Zeek

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-zeek.md) · [Index](readme.md)

## Périmètre

Analyse réseau produisant des journaux ; définir périmètre de capture, interface et conservation des données.

## Versions et historique

La dernière version stable est **Zeek 9.0.2** ; la série 8 est distincte (8.0.12 dans les publications consultées). La référence 9.0.2 reste actuelle : [publication officielle](https://github.com/zeek/zeek/releases/tag/v9.0.2).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : utiliser les paquets officiels adaptés à la distribution ou compiler les sources ; macOS et BSD : consulter les paquets tiers indiqués par le projet. Docker : images officielles `zeek/zeek`, avec étiquettes par version ; définir la capture et la persistance des journaux selon l’environnement.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [cadrer le périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-cadrer.md)
- [installer depuis le dépôt](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-depot-installer.md)
- [compte de service](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-compte-service.md)
- [configurer standalone](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-noeud-standalone.md)
- [déployer ZeekControl](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-deployer.md)
- [valider les logs](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-valider-logs.md)
- [valider le capteur](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-valider-capteur.md)
- [exploiter/durcir](../../01-fiches-simples/debian/13/vie-du-logiciel/zeek/fiche-simple-vm-debian-13-zeek-exploiter.md)
- [prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-prerequis-limites.md)
- [installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-installer.md)
- [configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-configurer.md)
- [sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-securiser.md)
- [validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zeek/fiche-simple-vm-ubuntu-24-04-zeek-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-prerequis-limites.md)
- [installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-installer.md)
- [configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-configurer.md)
- [sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-securiser.md)
- [validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zeek/fiche-simple-vm-rocky-9-zeek-mise-a-jour-retour-arriere.md)
- [Zeek](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-zeek.md)

## Fiches et compatibilité

- [Fiche simple : Zeek 8.0 LTS sur Debian 12, dépôt OBS](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-zeek.md) : présence du paquet `zeek-8.0` pour bookworm à confirmer.
- [Guide complet : Zeek 8.0 LTS, Debian 13, dépôt OBS](../../02-fiches-completes/debian/13/installation-deploiement/72-deploiement-zeek-8-lts-debian-13.md). Les fiches ci-dessus mentionnent aussi Ubuntu 24.04 et Rocky Linux 9 via Podman ; vérifier chaque dépôt et architecture.
- La [documentation Zeek 8.0.11](https://docs.zeek.org/en/v8.0.11/install.html) distingue paquets OBS et images Docker officielles ; disponibilité et tags restent à vérifier, sans présumer une compatibilité de chaque hôte.

## Sources officielles

- [Installation](https://docs.zeek.org/en/current/install.html)
- [Versions](https://github.com/zeek/zeek/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
