# Citrix Virtual Apps and Desktops

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-citrix-virtual-apps-and-desktops.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la documentation courante est publiée sous le nom Citrix DaaS Local [2611](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/current-release/current-release.html) (publication indiquée le 25 décembre 2026). Choisir séparément la branche LTSR applicable et vérifier les composants centraux et VDA ; la documentation de la version courante n’est pas une référence LTSR.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la branche, les composants et le cycle de vie pour le déploiement visé.

## Installation et exploitation

Déployer les composants et VDA sur systèmes compatibles selon la documentation Citrix, avec licences et prérequis Microsoft applicables. Docker : non vérifié.

Valider compatibilité VDA/Controller, certificats, licences et stratégie de retour arrière.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches simples ci-dessous visent Windows Server 2022 ; elles ne figent pas de version CVAD. Le [parcours Citrix 2611](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/current-release/current-release.html) distingue composants centraux et VDA : vérifier séparément leur matrice OS et la version LTSR applicable, dont le numéro n’est pas confirmé ici. Aucune compatibilité précise n'est déduite des fiches locales.

- [prérequis et limites Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-prerequis-limites.md)
- [installer Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-installer.md)
- [configurer Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-configurer.md)
- [sécuriser Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-securiser.md)
- [valider Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-valider.md)
- [sauvegarder et restaurer Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-sauvegarder-restaurer.md)
- [mettre à jour et revenir en arrière Citrix CVAD](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/citrix-virtual-apps-and-desktops/fiche-simple-windows-server-2022-citrix-cvad-mise-a-jour-retour-arriere.md)

## Sources officielles

- [Installation et configuration](https://docs.citrix.com/en-us/citrix-virtual-apps-desktops/install-configure.html)
- [Préparation](https://docs.citrix.com/en-us/citrix-virtual-apps-desktops/install-configure/install-prepare.html)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
