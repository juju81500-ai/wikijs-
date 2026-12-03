# TSSR — Configurer le stockage Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire arrêtée
- **Catégorie** : virtualisation / stockage
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `vhdx`, `powershell`

## Objectif et variables

Créer et attacher un VHDX dynamique de 20 Gio à la VM de test. Vérifier que le fichier n'existe pas, que le volume est adapté et que la VM dispose d'un contrôleur SCSI.

```powershell
$VM = "VM-Lab"
$Disque = "D:\HyperV\VHD\Lab-Data.vhdx"
```
👉 Explication : adapter le nom et le chemin au laboratoire.

## Étapes

```powershell
New-VHD -Path $Disque -SizeBytes 20GB -Dynamic
Add-VMHardDiskDrive -VMName $VM -ControllerType SCSI -Path $Disque
```
👉 Explication : le disque grandit jusqu'à sa taille maximale ; l'initialisation et le formatage se font séparément dans l'invité.

## Validation et retour arrière

```powershell
Get-VMHardDiskDrive -VMName $VM
Get-VHD -Path $Disque
```
👉 Explication : vérifier le rattachement et la taille, puis contrôler le disque dans l'invité. Avant de le détacher, arrêter la VM et vérifier les données ; ne supprimer le fichier qu'après décision explicite.

## Référence

[Microsoft — New-VHD](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vhd?view=windowsserver2025-ps)
