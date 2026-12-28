# nginx

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-nginx.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : NGINX [1.30.9](https://nginx.org/download/nginx-1.30.9.tar.gz) est la branche stable, et [1.31.11](https://nginx.org/download/nginx-1.31.11.tar.gz) la branche mainline (9 décembre 2026). Ne pas confondre les versions mainline avec les paquets stable.

Les références ci-dessus sont des repères au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la branche et le canal des paquets avant intervention.

## Installation et exploitation

Linux : utiliser les paquets de la distribution ou le dépôt nginx.org selon le guide.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Le [dépôt nginx.org](https://nginx.org/en/linux_packages.html) liste Debian 12 et 13 ainsi qu'Ubuntu 22.04, 24.04 et 26.04, en x86-64 et ARM64. Il distingue dépôts stable et mainline ; ses paquets ne sont pas ceux de la distribution. Les fiches Debian 13 doivent être vérifiées selon leur origine et version effective.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Tester la syntaxe avant rechargement ; sauvegarder configuration et clés TLS.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche simple reverse proxy Nginx — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/nginx/fiche-simple-vm-debian-12-reverseproxy-installation-nginx-pro.md)
- [Fiche complète comparative Apache / Nginx / IIS — Linux et Windows](../../02-fiches-completes/transverses/multi-os/installation-deploiement/architectures-production-apache-nginx-iis-comparatif-linux-windows.md)
- [Fiche complète pile LEMP — Ubuntu Server 24.04, Nginx / PHP 8.3 / MariaDB](../../02-fiches-completes/ubuntu/24-04/installation-deploiement/20-pile-lemp-ubuntu-server-24-04-nginx-php83-mariadb.md)

- [guide LEMP Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/02-pile-lemp-debian-13-nginx-php-mariadb.md)
- [Nginx](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-nginx.md)
- [préparation](../../01-fiches-simples/debian/13/vie-du-logiciel/lemp/fiche-simple-vm-debian-13-lemp-preparer.md)
- [déploiement Nginx/PHP-FPM](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-lemp-deployer-nginx-php.md)
- [recette](../../01-fiches-simples/debian/13/vie-du-logiciel/lemp/fiche-simple-vm-debian-13-lemp-recetter-services.md)
- [TLS/filtrage](../../01-fiches-simples/debian/13/vie-du-logiciel/lemp/fiche-simple-vm-debian-13-lemp-configurer-tls-filtrage.md)
- [sauvegarde/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/lemp/fiche-simple-vm-debian-13-lemp-sauvegarder-retour-arriere.md)
- [dépannage](../../01-fiches-simples/debian/13/vie-du-logiciel/lemp/fiche-simple-vm-debian-13-lemp-depanner.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-prerequis-limites.md)
- [fpm](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-web-installation-nginx-php8-4-fpm.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/nginx/fiche-simple-vm-debian-13-nginx-mettre-a-jour.md)

## Sources officielles

- [Paquets Linux officiels](https://nginx.org/en/linux_packages.html)
- [Historique des changements](https://nginx.org/en/CHANGES)
- [Documentation](https://nginx.org/en/docs/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/nginx)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
