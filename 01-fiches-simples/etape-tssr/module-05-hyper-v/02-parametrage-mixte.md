# TSSR — Paramétrer Hyper-V : mixte

- **Environnement** : Windows Server avec Hyper-V installé, laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `mixte`

## Objectif et variables

Configurer les chemins par défaut sur `HV01` : `D:\HyperV\VHD` pour les disques et `D:\HyperV\VM` pour les configurations. Créer les dossiers et vérifier capacité et droits ; adapter les chemins.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Vhd = "D:\HyperV\VHD"
   $Vm = "D:\HyperV\VM"
   Get-VMHost | Select-Object VirtualHardDiskPath, VirtualMachinePath
   Set-VMHost -VirtualHardDiskPath $Vhd -VirtualMachinePath $Vm
   ```
   👉 Explication : noter d'abord les anciennes valeurs.

2. **Graphique** : dans **Gestionnaire Hyper-V → HV01 → Paramètres Hyper-V**, contrôler **Disques durs virtuels** et **Machines virtuelles**.

## Validation et retour arrière

Les nouveaux chemins s'appliquent par défaut aux créations futures, sans déplacer les VM existantes. Réappliquer les anciennes valeurs si nécessaire.

## Référence

[Microsoft — Set-VMHost](https://learn.microsoft.com/en-us/powershell/module/hyper-v/set-vmhost?view=windowsserver2025-ps)
