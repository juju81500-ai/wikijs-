# PRTG Network Monitor

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-prtg-network-monitor.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : PRTG stable 26.3.124 et 26.2.120.

- [Historique, versions ou notes de l'éditeur](https://www.paessler.com/prtg/history/stable).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Installer le serveur PRTG sur Windows compatible, puis ajouter une sonde et des capteurs pilotes ; vérifier sauvegardes et accès.

- [Guide ou portail officiel](https://www.paessler.com/manuals/prtg/install_a_prtg_core_server).

**Limites :** Le serveur PRTG local est distinct de PRTG hébergé ; Docker/Linux serveur non confirmés ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide PRTG](../../02-fiches-completes/windows/server-2022/installation-deploiement/47-deploiement-prtg-network-monitor-windows-server.md).
- [dimensionner et préparer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-dimensionner.md).
- [télécharger et installer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-installer.md).
- [définir le modèle d'accès](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-acces.md).
- [ajouter un périmètre pilote](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-pilote.md).
- [recette](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-recette.md).
- [exploitation et restauration](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-exploitation.md).

- [Ajouter un appareil pilote — Windows Server 2022](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/prtg/fiche-simple-vm-windows-server-2022-prtg-ajouter-appareil-pilote.md).

**Portée :** le guide complet est rangé sous Windows Server 2022 et décrit PRTG sur Windows Server ; les simples ciblent **Windows Server 2022** sans version PRTG fixée. Le [manuel Paessler](https://www.paessler.com/manuals/prtg/system_requirements) distingue serveur central et sondes ; ne pas généraliser leurs OS. Vérifier la matrice pour les anciennes versions et les versions 26.2/26.3 citées ; Docker non confirmé, installations non testées.
