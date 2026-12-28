# Postfix

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-postfix.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la dernière stable amont est [Postfix 3.11.8](https://www.postfix.org/announcements/postfix-3.11.8.html) (22 novembre 2026) ; l’annonce donne aussi les correctifs des branches historiques. Ne pas confondre la version amont et celle des paquets Debian 13, Ubuntu 24.04 ou Rocky Linux 9.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la version de paquet et le cycle de vie de la distribution.

## Installation et exploitation

Linux et Unix : utiliser les paquets système ou les sources selon le guide officiel. Docker : méthode non vérifiée.

Préserver files d’attente, configuration et certificats ; empêcher le relais ouvert et tester l’envoi et la réception.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Debian 13 — prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-prerequis-limites.md)
- [Debian 13 — installer](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-installer.md)
- [Debian 13 — configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-configurer.md)
- [Debian 13 — sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-securiser.md)
- [Debian 13 — valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-valider.md)
- [Debian 13 — sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-sauvegarder-restaurer.md)
- [Debian 13 — mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/postfix/fiche-simple-vm-debian-13-postfix-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-prerequis-limites.md)
- [Ubuntu 24-04 — installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-installer.md)
- [Ubuntu 24-04 — configurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-configurer.md)
- [Ubuntu 24-04 — sécuriser](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-securiser.md)
- [Ubuntu 24-04 — valider (recette)](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-valider.md)
- [Ubuntu 24-04 — sauvegarder / restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour et retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/postfix/fiche-simple-vm-ubuntu-24-04-postfix-mise-a-jour-retour-arriere.md)
- [Rocky 9 — prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-prerequis-limites.md)
- [Rocky 9 — installer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-installer.md)
- [Rocky 9 — configurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-configurer.md)
- [Rocky 9 — sécuriser](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-securiser.md)
- [Rocky 9 — valider (recette)](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-valider.md)
- [Rocky 9 — sauvegarder / restaurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-sauvegarder-restaurer.md)
- [Rocky 9 — mise à jour et retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/postfix/fiche-simple-vm-rocky-9-postfix-mise-a-jour-retour-arriere.md)
- [Postfix](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-simple-postfix.md)

## Sources officielles

- [Documentation officielle](https://www.postfix.org/documentation.html)
- [Archives des versions](https://www.postfix.org/announcements.html)
- [Installation depuis les sources](https://www.postfix.org/INSTALL.html)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
