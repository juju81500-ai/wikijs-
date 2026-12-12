# Microsoft Hyper-V

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-microsoft-hyper-v.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : le [guide d'installation Microsoft](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v) cite Windows Server 2016, 2019, 2022 et 2025. Ce sont des versions de Windows Server, pas des numéros indépendants d'Hyper-V.

- [Historique, versions ou notes de l'éditeur](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sur Windows Server compatible, vérifier virtualisation matérielle, installer le rôle Hyper-V, redémarrer puis créer réseau virtuel et VM pilote.

- [Guide ou portail officiel](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v).

**Limites :** Hyper-V est un rôle système et non une image Docker ; les éditions et fonctions diffèrent selon Windows.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Hyper-V 2022](../../02-fiches-completes/windows/server-2022/installation-deploiement/55-deploiement-hyper-v-windows-server-2022.md).
- [préparer l'hôte](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-preparer-hote.md).
- [installer le rôle Hyper-V](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-installer-role.md).
- [créer le réseau virtuel](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-reseau-virtuel.md).
- [définir les chemins et créer une VM pilote](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-chemins-vm-pilote.md).
- [recetter et exploiter](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-recette-exploitation.md).
- [durcir et prévoir le retour arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-durcissement-retour.md).

- [Créer une VM pilote — Hyper-V sur Windows Server 2022](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-hyper-v-creer-vm-pilote.md).

**Portée :** la fiche complète et les simples ciblent le rôle **Hyper-V sur Windows Server 2022**, pas une version indépendante « Hyper-V 2022 ». Le [guide Microsoft](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v) distingue rôle Windows Server et fonctionnalité Windows ; valider matériel, édition et invités avant de transposer aux versions plus anciennes ou récentes. Docker n'installe pas l'hyperviseur ; installations non testées.
