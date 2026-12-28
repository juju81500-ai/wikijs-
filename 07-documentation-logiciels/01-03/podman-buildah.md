# Podman / Buildah

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-podman-buildah.md) · [Index](readme.md)

## Versions et historique

Versions publiées vérifiées : **Podman 6.2.1** (et branche de maintenance 5.x : **5.8.11**) ; **Buildah 1.46.1** (branche 1.43 : **1.43.6**). Les deux projets ont des versions et cycles distincts.

- [Podman 6.2.1](https://github.com/podman-container-tools/podman/releases/tag/v6.2.1).
- [Buildah 1.46.1](https://github.com/podman-container-tools/buildah/releases/tag/v1.46.1).
- [Historique, versions ou notes de l'éditeur](https://github.com/containers/podman/releases).
## Installation et exploitation

Installer Podman et Buildah selon la distribution, configurer le mode rootless, construire une image et vérifier son lancement avec un compte non privilégié.

- [Guide ou portail officiel](https://podman.io/docs/installation).
- [Historique Buildah](https://github.com/containers/buildah/releases).
- [Installer Buildah](https://github.com/containers/buildah/blob/main/install.md).

**Limites :** Podman et Buildah ont des versions distinctes ; vérifier la disponibilité et les écarts des paquets de chaque distribution.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [Guide complet Podman Quadlet rootless — Rocky Linux 9](../../02-fiches-completes/rocky-linux/9/installation-deploiement/57-deploiement-podman-quadlet-rocky-linux-9.md).
- [Guide complet Buildah — Rocky Linux 9](../../02-fiches-completes/rocky-linux/9/installation-deploiement/87-construction-images-oci-buildah-rocky-linux-9.md).
- [Podman / Buildah](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-simple-podman-buildah.md).
- [Buildah Construire Image](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-construire-image.md).
- [Buildah Exploitation Nettoyage](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-exploitation-nettoyage.md).
- [Buildah Installer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-installer.md).
- [Buildah Prerequis Limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-prerequis-limites.md).
- [Buildah Publier Retour Arriere](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-publier-retour-arriere.md).
- [Buildah Sauvegarder Etat Initial](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-sauvegarder-etat-initial.md).
- [Buildah Valider Image](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/buildah/fiche-simple-vm-rocky-9-buildah-valider-image.md).
- [Conteneurs Podman Rootless Quadlet](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-conteneurs-podman-rootless-quadlet.md).
- [Podman Quadlet Declarer Service](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-podman-quadlet-declarer-service.md).
- [Podman Quadlet Mise A Jour Reprise](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-podman-quadlet-mise-a-jour-reprise.md).
- [Podman Quadlet Preparer Compte Hote](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-podman-quadlet-preparer-compte-hote.md).
- [Podman Quadlet Valider Image](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-podman-quadlet-valider-image.md).
- [Podman Quadlet Verifier Exposer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/podman/fiche-simple-vm-rocky-9-podman-quadlet-verifier-exposer.md).
- [Ubuntu 24-04 Podman Buildah Configurer Rootless](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-configurer-rootless.md).
- [Ubuntu 24-04 Podman Buildah Construire Image Buildah](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-construire-image-buildah.md).
- [Ubuntu 24-04 Podman Buildah Installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-installer.md).
- [Ubuntu 24-04 Podman Buildah Mise A Jour Retour Arriere](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-mise-a-jour-retour-arriere.md).
- [Ubuntu 24-04 Podman Buildah Prerequis Limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-prerequis-limites.md).
- [Ubuntu 24-04 Podman Buildah Sauvegarder Restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-sauvegarder-restaurer.md).
- [Ubuntu 24-04 Podman Buildah Securiser](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-securiser.md).
- [Ubuntu 24-04 Podman Buildah Valider](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/podman-buildah/fiche-simple-vm-ubuntu-24-04-podman-buildah-valider.md).
- [Debian 13 Podman Buildah Configurer Rootless](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-configurer-rootless.md).
- [Debian 13 Podman Buildah Construire Image Buildah](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-construire-image-buildah.md).
- [Debian 13 Podman Buildah Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-installer.md).
- [Debian 13 Podman Buildah Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-mise-a-jour-retour-arriere.md).
- [Debian 13 Podman Buildah Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-prerequis-limites.md).
- [Debian 13 Podman Buildah Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-sauvegarder-restaurer.md).
- [Debian 13 Podman Buildah Securiser](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-securiser.md).
- [Debian 13 Podman Buildah Valider](../../01-fiches-simples/debian/13/vie-du-logiciel/podman-buildah/fiche-simple-vm-debian-13-podman-buildah-valider.md).

**Portée :** les guides complets visent Rocky Linux 9 et ses paquets, sans version amont fixée ; les simples couvrent aussi Debian 13 et Ubuntu 24.04. Quadlet exige de vérifier la version réellement fournie. Sous Windows et macOS, [Podman utilise une machine Linux](https://podman.io/docs/installation) ; ce n'est pas Docker Engine. Versions anciennes, disponibilité des paquets et compatibilité rootless à vérifier pour chaque OS ; installations non testées.
