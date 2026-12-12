# Lansweeper

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-lansweeper.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : Classic 13.1.1.3 ; composants LsAgent 13.1.1.0 et LsPush 8.4.100.1.

- [Historique, versions ou notes de l'éditeur](https://docs.lansweeper.com/docs/classic-changelog).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Classic : préparer Windows et la base selon l'éditeur, installer le serveur, limiter le premier périmètre de scan et vérifier les droits.

- [Installation Classic sous Windows](https://docs.lansweeper.com/classic/docs/install-lansweeper-on-prem) : installation simple sur une machine ou avancée avec base SQL, service et console séparés ; suivre l'ordre et les prérequis de l'éditeur.
- [Archive historique Classic](https://docs.lansweeper.com/docs/classic-changelog-archive).

**Limites :** Distinguer Classic, composants de scan et plateforme cloud ; Docker non confirmé pour le serveur Classic.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Lansweeper](../../02-fiches-completes/windows/server-2022/installation-deploiement/44-deploiement-lansweeper-classic-windows-server.md).
- [choisir la variante et préparer les droits](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-choisir-variante-droits.md).
- [installer le serveur Lansweeper](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-installer-serveur.md).
- [définir un périmètre pilote](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-definir-perimetre-pilote.md).
- [configurer les méthodes de scan](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-configurer-methodes-scan.md).
- [recette Lansweeper](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-recette.md).
- [sauvegarde et maintenance](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-sauvegarde-maintenance.md).

- [Effectuer un scan pilote — Windows Server](../../01-fiches-simples/windows/toutes-versions/vie-du-logiciel/lansweeper/fiche-simple-vm-windows-server-lansweeper-scan-pilote.md).

**Portée :** le guide complet vise **Lansweeper Classic sur Windows Server** (rangé sous Server 2022), les simples Windows Server sans numéro fixé. Les [prérequis Classic actuels](https://docs.lansweeper.com/classic/docs/lansweeper-installation-requirements) listent notamment Windows Server 2016, 2019, 2022 et 2025 avec restrictions d'édition ; le serveur s'installe sur Windows même s'il inventorie d'autres OS. 13.1.1.3, LsAgent et LsPush sont des versions distinctes ; vérifier les anciennes versions et leurs prérequis. Docker non confirmé, installations non testées.
