# FreeIPA

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-freeipa.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La dernière version amont confirmée est FreeIPA 4.13.7 (étiquette publiée le 2026-12-01), plus récente que 4.12.5 et les premières versions 4.13 précédemment relevées. Choisir un paquet compatible avec la distribution et la version de serveur. [Étiquettes officielles du projet](https://github.com/freeipa/freeipa/tags) · [Notes FreeIPA 4.13.7](https://www.freeipa.org/release-notes/4-13-7.html).

## Installation et mise en service

Le guide de démarrage présente l'installation et la configuration serveur. Le projet documente aussi un conteneur serveur : lire ses contraintes de nom DNS, de persistance et d'initialisation avant usage.

## Limites et précautions

DNS, synchronisation horaire et nom d'hôte sont déterminants ; ne pas exposer un annuaire de test en production. Compatibilité OS et moteur de conteneurs à vérifier pour la version choisie.

## Procédures du pack liées depuis la fiche

- [Fiche complète — serveur FreeIPA, Rocky Linux 9 x86_64](../../02-fiches-completes/rocky-linux/9/installation-deploiement/88-deploiement-freeipa-rocky-linux-9.md) : paquets de distribution non figés ; support éditeur et compatibilité d'autres versions à vérifier, installation non testée.
- [Comparatif complet OpenLDAP / FreeIPA — réplication et haute disponibilité](../../02-fiches-completes/transverses/multi-os/installation-deploiement/replication-et-haute-disponibilite-openldap-et-freeipa-comparatif.md) : comparaison transversale, pas une matrice de support.
- [cadrer le périmètre FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-cadrer-perimetre.md)
- [valider les prérequis FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-prerequis.md)
- [installer FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-installer.md)
- [premières actions FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-premieres-actions.md)
- [sauvegarder FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-sauvegarder.md)
- [restaurer FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-restaurer.md)
- [valider FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-valider.md)
- [retour arrière FreeIPA](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/freeipa/fiche-simple-vm-rocky-9-freeipa-retour-arriere.md)
- [Debian 13 client — prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-prerequis-limites.md)
- [Debian 13 client — installation](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-installer.md)
- [Debian 13 client — configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-configurer.md)
- [Debian 13 client — sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-securiser.md)
- [Debian 13 client — validation](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-valider.md)
- [Debian 13 client — sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-sauvegarder-restaurer.md)
- [Debian 13 client — mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/freeipa/fiche-simple-vm-debian-13-freeipa-client-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 client — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-prerequis-limites.md)
- [Ubuntu 24-04 client — installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-installer.md)
- [Ubuntu 24-04 client — configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-configurer.md)
- [Ubuntu 24-04 client — sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-securiser.md)
- [Ubuntu 24-04 client — validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-valider.md)
- [Ubuntu 24-04 client — sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-sauvegarder-restaurer.md)
- [Ubuntu 24-04 client — mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/freeipa/fiche-simple-vm-ubuntu-24-04-freeipa-client-mise-a-jour-retour-arriere.md)
- [FreeIPA](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-simple-freeipa.md)

## Sources officielles

- [Étiquettes des versions](https://github.com/freeipa/freeipa/tags)
- [Notes FreeIPA 4.12.0](https://www.freeipa.org/release-notes/4-12-0.html)
- [Guide rapide](https://www.freeipa.org/page/Quick_Start_Guide)
- [Conteneur](https://www.freeipa.org/page/Docker)
- [Image serveur](https://hub.docker.com/r/freeipa/freeipa-server)
