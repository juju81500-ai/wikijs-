# TSSR — Installer Hyper-V : mixte

- **Environnement** : Windows Server 2022 ou 2025 avec expérience utilisateur, laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `mixte`

## Objectif et variables

Installer Hyper-V sur `HV01`, à adapter. Vérifier virtualisation matérielle, ressources et, pour une VM hôte, virtualisation imbriquée prise en charge. Prévoir le redémarrage.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   Install-WindowsFeature -Name Hyper-V -IncludeManagementTools
   ```
   👉 Explication : vérifier le succès puis redémarrer l'hôte à la fenêtre prévue.

2. **Graphique** : ouvrir **Gestionnaire de serveur → Outils → Gestionnaire Hyper-V**, sélectionner `HV01` et vérifier que l'hôte répond.
3. Dans le Gestionnaire de serveur, vérifier que le rôle Hyper-V est installé.

## Validation et retour arrière

Vérifier le service **Gestion des machines virtuelles Hyper-V**. Un retrait du rôle exige l'arrêt ou la migration des VM et une procédure planifiée.

## Référence

[Microsoft — Installer Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v)
