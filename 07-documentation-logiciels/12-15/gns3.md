# GNS3

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-gns3.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : les releases stables du client et du serveur sont toutes deux [GNS3 2.2.64](https://github.com/GNS3/gns3-gui/releases/tag/v2.2.64) et [2.2.64](https://github.com/GNS3/gns3-server/releases/tag/v2.2.64), publiées le 26 décembre 2026. Les anciennes 2.2.62/2.2.63 sont dépassées ; toute version 3.x alpha reste une préversion, à ne pas confondre avec la stable.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’alignement client/serveur et les exigences des appliances utilisées.

## Installation et exploitation

Windows/macOS/Linux : suivre le guide correspondant ; GNS3 VM est distincte du client et nécessaire selon les scénarios. Des conteneurs peuvent être utilisés dans les laboratoires sans constituer la méthode d’installation du serveur.

Vérifier virtualisation imbriquée, images et droits d’utilisation des appliances de laboratoire.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Le guide complet vise GNS3 2.2.61 sur Debian 13 ; les fiches simples associées concernent cette plateforme. La préversion 3.1.0a8 n'est pas une mise à niveau stable à présumer interchangeable ; vérifier l'association client / serveur / VM.

- [Fiche complète — GNS3 2.2.61 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/77-deploiement-gns3-2-2-61-debian-13.md)
- [fiche de contrôle](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-valider-lab-isole.md)
- [cadrer version et périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-version-perimetre.md)
- [installer les dépendances Debian](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-dependances.md)
- [installer l'interface et le serveur](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-installer-gui-serveur.md)
- [accorder les accès minimaux](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-acces-minimaux.md)
- [configurer le serveur local et un projet isolé](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-projet-isole.md)
- [vérifier projets et périmètre réseau](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-verifier-perimetre.md)
- [sauvegarder, mettre à jour et nettoyer](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-deploiement-sauvegarde-maj.md)

## Sources officielles

- [Releases serveur](https://github.com/GNS3/gns3-server/releases)
- [Releases client](https://github.com/GNS3/gns3-gui/releases)
- [Documentation GNS3 et installation](https://docs.gns3.com/docs)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
