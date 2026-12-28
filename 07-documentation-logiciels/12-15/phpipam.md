# phpIPAM

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-phpipam.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière release phpIPAM repérée est [1.9.5](https://github.com/phpipam/phpipam/releases/tag/1.9.5). Les références 1.9.1 à 1.9.3 sont dépassées ; consulter les archives et vérifier la compatibilité PHP/base avant installation ou migration.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la compatibilité PHP/base et le cycle de vie avant migration.

## Installation et exploitation

Serveur web/PHP et base : suivre les instructions du projet adaptées au système. Docker : méthode non vérifiée ici.

Le [guide d'installation phpIPAM](https://phpipam.net/documents/installation/) évoque des prérequis historiques et distingue notamment PHP 5.3 jusqu'à phpIPAM 1.3.1 de PHP 7.2+ à partir de 1.3.2 : ces minima anciens ne prouvent pas la compatibilité avec les versions modernes de PHP. Le guide du pack vise phpIPAM 1.8.3 sur Debian 13 ; vérifier les dépendances exactes avant déploiement.

Les [notes de version 1.9.3](https://github.com/phpipam/phpipam/releases/tag/v1.9.3) demandent de consulter le guide de mise à jour pour les installations 1.8.3 ou antérieures ; ne pas remplacer seulement l'archive sans suivre ce parcours.

Sauvegarder base et configuration ; protéger les accès administrateurs et l’inventaire réseau.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète — phpIPAM 1.8.3 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/74-deploiement-phpipam-1-8-3-debian-13.md)
- [fiche pilote IPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-valider-ipam.md)
- [cadrer le périmètre phpIPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-perimetre.md)
- [installer les paquets](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-paquets.md)
- [créer la base dédiée](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-base.md)
- [télécharger la release et configurer l'application](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-release-config.md)
- [configurer Nginx et PHP-FPM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-nginx-php.md)
- [initialiser et durcir phpIPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-initialiser-durcir.md)
- [sauvegarder et restaurer phpIPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-sauvegarder.md)

## Sources officielles

- [Documentation](https://phpipam.net/documents/)
- [Releases](https://github.com/phpipam/phpipam/releases)
- [Dépôt officiel](https://github.com/phpipam/phpipam)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
