# TSSR — Paramétrer Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V installé, laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `powershell`

## Objectif et variables

Définir sur l'hôte local les chemins par défaut des disques et configurations de VM. Créer d'abord les dossiers et vérifier les droits et la capacité du volume.

```powershell
$Vhd = "D:\HyperV\VHD"
$Vm = "D:\HyperV\VM"
```
👉 Explication : adapter les chemins au stockage du laboratoire.

## Étapes

```powershell
Get-VMHost | Select-Object VirtualHardDiskPath, VirtualMachinePath
Set-VMHost -VirtualHardDiskPath $Vhd -VirtualMachinePath $Vm
```
👉 Explication : noter les anciennes valeurs avant modification ; ces chemins par défaut ne déplacent pas les VM existantes.

## Validation et retour arrière

```powershell
Get-VMHost | Select-Object VirtualHardDiskPath, VirtualMachinePath
```
👉 Explication : comparer avec les valeurs choisies. Pour revenir en arrière, réappliquer les anciens chemins avec `Set-VMHost`.

## Référence

[Microsoft — Set-VMHost](https://learn.microsoft.com/en-us/powershell/module/hyper-v/set-vmhost?view=windowsserver2025-ps)
