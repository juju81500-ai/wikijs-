# Exchange Server

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-exchange-server.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : pour un serveur sur site, Exchange Server Subscription Edition (SE) est la branche à utiliser ; le dernier build repéré est [SE CU1 Dec26SU, 15.02.2956.6](https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates) (10 décembre 2026). Microsoft indique que les versions antérieures, dont 2016 et 2019, ne sont plus prises en charge.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, le build et le cycle de vie avant intervention.

## Installation et exploitation

Installer sur Windows Server compatible selon la matrice Microsoft, avec Active Directory et les prérequis de la version. Exchange Online est un service différent ; Docker serveur non documenté ici.

La [matrice Microsoft](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/supportability-matrix) liste Exchange Server SE sur Windows Server 2019, 2022 et 2025 ; Exchange 2016 et 2019 sont en fin de support depuis le 14 octobre 2025. Elle liste Exchange 2016 sur Windows Server 2012, 2012 R2 et 2016, pas sur 2022 ou 2025. Les fiches ci-dessous ciblant 2022 ou 2025 ne sont donc pas des procédures Exchange 2016. Vérifier build, CU et prérequis AD/.NET ; la mise à niveau sur place de l'OS avec Exchange installé n'est pas prise en charge.

Prévoir certificats, sauvegarde et coexistence ; ne pas assimiler mise à jour cumulative et migration de version majeure.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète comparative Exchange Server / Exchange Online — serveur local et SaaS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/exchange-server-et-exchange-online-deux-chemins-deploiement.md).

Les sept premières fiches simples suivantes ciblent Windows Server 2022 ; les sept dernières ciblent Windows Server 2025 et Exchange SE. Confirmer le build exact dans chacune et dans la matrice officielle.

- [prérequis et limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-prerequis-limites.md)
- [installer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-installer.md)
- [connecteurs](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-configurer-connecteurs.md)
- [certificats](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-securiser-certificats.md)
- [DAG et sauvegarde](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-dag-sauvegarde.md)
- [recette](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-valider-recette.md)
- [mise à jour CU](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2022-exchange-server-mise-a-jour-cu.md)
- [prérequis et limites](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-prerequis-limites.md)
- [installation](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-installer.md)
- [connecteurs](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-configurer-connecteurs.md)
- [certificats](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-securiser-certificats.md)
- [DAG et sauvegarde](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-dag-sauvegarde.md)
- [recette](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-valider-recette.md)
- [mise à jour CU/SU](../../01-fiches-simples/windows/server-2025/vie-du-logiciel/exchange-server/fiche-simple-windows-server-2025-exchange-server-mise-a-jour-cu.md)

## Sources officielles

- [Documentation](https://learn.microsoft.com/en-us/exchange/exchange-server)
- [Planification et déploiement](https://learn.microsoft.com/en-us/exchange/plan-and-deploy/plan-and-deploy)
- [Builds et dates](https://learn.microsoft.com/en-us/exchange/new-features/build-numbers-and-release-dates)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
