# Dovecot

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-dovecot.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière release amont repérée est [Dovecot 2.4.5](https://github.com/dovecot/core/releases/tag/2.4.5). Les branches 2.3 et 2.4 ont des configurations distinctes ; consulter la procédure de migration ci-dessous avant de changer de branche.

La [migration officielle 2.3 vers 2.4](https://doc.dovecot.org/2.4.0/installation/upgrade/2.3-to-2.4.html) indique qu'une configuration 2.3 ne fonctionne pas telle quelle en 2.4 ; pour une mise à niveau sur place, passer d'abord à la dernière 2.3 et adapter la syntaxe et les paramètres obligatoires. Les fiches par distribution ne démontrent pas la compatibilité avec les deux branches.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, la plateforme et le cycle de vie pour le déploiement visé.

## Installation et exploitation

Linux : installer selon le guide et les paquets de la distribution ou du fournisseur. Docker : aucune méthode de production vérifiée ici.

Préserver boîtes, index, configuration et authentification ; vérifier TLS et la compatibilité des plugins avant migration.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Debian 13 — prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-prerequis-limites.md)
- [Debian 13 — installer](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-installer.md)
- [Debian 13 — configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-configurer.md)
- [Debian 13 — sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-securiser.md)
- [Debian 13 — valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-valider.md)
- [Debian 13 — sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-sauvegarder-restaurer.md)
- [Debian 13 — mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/dovecot/fiche-simple-vm-debian-13-dovecot-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-prerequis-limites.md)
- [Ubuntu 24-04 — installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-installer.md)
- [Ubuntu 24-04 — configurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-configurer.md)
- [Ubuntu 24-04 — sécuriser](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-securiser.md)
- [Ubuntu 24-04 — valider (recette)](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-valider.md)
- [Ubuntu 24-04 — sauvegarder / restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour et retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/dovecot/fiche-simple-vm-ubuntu-24-04-dovecot-mise-a-jour-retour-arriere.md)
- [Rocky 9 — prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-prerequis-limites.md)
- [Rocky 9 — installer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-installer.md)
- [Rocky 9 — configurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-configurer.md)
- [Rocky 9 — sécuriser](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-securiser.md)
- [Rocky 9 — valider (recette)](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-valider.md)
- [Rocky 9 — sauvegarder / restaurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-sauvegarder-restaurer.md)
- [Rocky 9 — mise à jour et retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/dovecot/fiche-simple-vm-rocky-9-dovecot-mise-a-jour-retour-arriere.md)
- [Dovecot](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-simple-dovecot.md)

## Sources officielles

- [Documentation et versions](https://doc.dovecot.org/)
- [Documentation 2.3](https://doc.dovecot.org/2.3/)
- [Documentation 2.4](https://doc.dovecot.org/2.4.0/)
- [Releases du projet](https://github.com/dovecot/core/releases)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
