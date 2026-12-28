# ownCloud

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-owncloud.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : distinguer ownCloud Classic [10.16.8](https://github.com/owncloud/core/releases/tag/v10.16.8) et ownCloud Infinite Scale (oCIS) [8.0.12](https://github.com/owncloud/ocis/releases/tag/v8.0.12), dernière release repérée pour chaque produit. Leurs versions et procédures ne sont pas interchangeables.

Les références ci-dessus sont des repères au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier le produit, l’édition et le cycle de vie avant intervention.

## Installation et exploitation

Classic : la méthode dépend de la version. Depuis **Classic 11**, [l'éditeur ne prend en charge que Docker](https://doc.owncloud.com/server/11.1/admin_manual/installation/system_requirements.html), avec Docker Engine 20.10+, Compose v2 et hôte x86-64. Ne pas appliquer sans vérification une procédure native Apache/PHP d'une ancienne version à Classic 11. Pour Infinite Scale, suivre son guide séparé.

Conserver données, base et configuration ; contrôler compatibilité et chemin de migration avant changement de produit.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches Debian 13, Ubuntu 24.04 et Rocky Linux 9 ci-dessous visent ownCloud Infinite Scale (oCIS) en installation native, non Classic 11. Leur existence ne démontre pas un support officiel de ces OS pour la version d'oCIS choisie.

- [Debian 13 — prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-prerequis-limites.md)
- [Debian 13 — installer](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-installer.md)
- [Debian 13 — configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-configurer.md)
- [Debian 13 — sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-securiser.md)
- [Debian 13 — valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-valider.md)
- [Debian 13 — sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-sauvegarder-restaurer.md)
- [Debian 13 — mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/owncloud/fiche-simple-vm-debian-13-owncloud-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-prerequis-limites.md)
- [Ubuntu 24-04 — installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-installer.md)
- [Ubuntu 24-04 — configurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-configurer.md)
- [Ubuntu 24-04 — sécuriser](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-securiser.md)
- [Ubuntu 24-04 — valider (recette)](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-valider.md)
- [Ubuntu 24-04 — sauvegarder / restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour et retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/owncloud/fiche-simple-vm-ubuntu-24-04-owncloud-mise-a-jour-retour-arriere.md)
- [Rocky Linux 9 — prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-prerequis-limites.md)
- [Rocky Linux 9 — installer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-installer.md)
- [Rocky Linux 9 — configurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-configurer.md)
- [Rocky Linux 9 — sécuriser](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-securiser.md)
- [Rocky Linux 9 — valider (recette)](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-valider.md)
- [Rocky Linux 9 — sauvegarder / restaurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-sauvegarder-restaurer.md)
- [Rocky Linux 9 — mise à jour et retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/owncloud/fiche-simple-vm-rocky-9-owncloud-mise-a-jour-retour-arriere.md)
- [ownCloud](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-simple-owncloud.md)

## Sources officielles

- [Portail et versions](https://doc.owncloud.com/)
- [Administration Classic](https://doc.owncloud.com/server/next/admin_manual/)
- [Infinite Scale](https://doc.owncloud.com/ocis/)
- [Releases Classic](https://github.com/owncloud/core/releases)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
