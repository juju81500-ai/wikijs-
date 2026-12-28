# BlueMind

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-bluemind.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la documentation éditeur accessible identifie la branche [BlueMind 5.7](https://doc.bluemind.net/release/5.7/). Aucune branche supérieure n’a été confirmée dans le sélecteur consulté ; numéro de correctif le plus récent non confirmé.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, la plateforme et le cycle de vie pour le déploiement visé.

## Installation et exploitation

Linux : suivre les prérequis puis le guide de la branche choisie. Ne pas déduire le support d’une distribution de la seule présence d’une fiche locale. Docker : méthode non vérifiée.

Pour **BlueMind 5.7**, l'éditeur liste notamment Debian 12 et 13 et Ubuntu Server 22.04 et 24.04 en 64 bits ; Ubuntu Server 26.04 n'est pas encore pris en charge dans cette documentation. Le serveur ou la VM doit être vierge et dédié ; LXC n'est pas pris en charge. Ces indications ne valident pas les autres branches ni l'exécution des fiches locales.

Vérifier DNS, domaine, certificats, stockage et abonnement éventuel avant migration.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète comparative multi-produits : Zimbra / BlueMind / BleuKango](../../02-fiches-completes/transverses/multi-os/installation-deploiement/zimbra-bluemind-bleukango-produits-versions-choix-deploiement.md) — son incertitude sur BleuKango est dépassée : voir la fiche BleuKango ; ne pas assimiler ce SaaS à une messagerie installable.
- [Debian 13 — prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-prerequis-limites.md)
- [Debian 13 — installer](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-installer.md)
- [Debian 13 — configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-configurer.md)
- [Debian 13 — sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-securiser.md)
- [Debian 13 — valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-valider.md)
- [Debian 13 — sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-sauvegarder-restaurer.md)
- [Debian 13 — mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/bluemind/fiche-simple-vm-debian-13-bluemind-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-prerequis-limites.md)
- [Ubuntu 24-04 — installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-installer.md)
- [Ubuntu 24-04 — configurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-configurer.md)
- [Ubuntu 24-04 — sécuriser](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-securiser.md)
- [Ubuntu 24-04 — valider (recette)](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-valider.md)
- [Ubuntu 24-04 — sauvegarder / restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour et retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/bluemind/fiche-simple-vm-ubuntu-24-04-bluemind-mise-a-jour-retour-arriere.md)

## Sources officielles

- [Documentation et sélecteur](https://doc.bluemind.net/release/en/)
- [Prérequis 5.7](https://doc.bluemind.net/release/5.7/guide_d_installation/prerequis_a_l_installation)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
