# QGIS

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-qgis.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : QGIS [3.44.16](https://qgis.org/resources/installation-guide/) est la LTR et [4.4.1](https://github.com/qgis/QGIS/releases/tag/final-4_4_1) la dernière release courante repérée. La page d’installation consultée affiche encore 4.4.0 RC dans la ligne « Latest Release » ; ce décalage est signalé, sans traiter cette RC comme release stable. Choisir la branche et les extensions compatibles.

Le [guide officiel d'installation](https://qgis.org/resources/installation-guide/) présente 3.44.16 comme LTR et 4.4.0 comme **RC** ; ne pas confondre cette préversion avec une version stable. Le guide du pack vise la branche 3.44 LTR sous Debian 13 ; vérifier la disponibilité et les extensions avant de la reproduire.

Les références ci-dessus sont des repères au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la branche, les extensions et la disponibilité des paquets de la distribution.

## Installation et exploitation

Windows, macOS et Linux : utiliser l’installateur ou dépôt du guide officiel. Docker : méthode d’installation du poste non vérifiée.

Vérifier les extensions et les sources de données, puis sauvegarder projets et profils avant changement de version.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète — QGIS 3.44 LTR sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/75-deploiement-qgis-3-44-ltr-debian-13.md)
- [fiche projet](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-valider-projet.md)
- [choisir la version et le périmètre](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-choisir-version.md)
- [ajouter la clé et le dépôt officiels](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-depot-apt.md)
- [installer QGIS Desktop](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-installer-qgis.md)
- [préparer un projet reproductible](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-projet-reproductible.md)
- [contrôler plugins, scripts et secrets](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-plugins-secrets.md)
- [vérifier la chaîne projet, données et sortie](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-valider-chaine.md)
- [mise à jour et sauvegarde](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-maj-sauvegarde.md)

## Sources officielles

- [Guide installation](https://qgis.org/resources/installation-guide/)
- [Téléchargements](https://qgis.org/download/)
- [Archives des releases](https://github.com/qgis/QGIS/releases)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
