# TSSR — Configurer le stockage Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire arrêtée
- **Catégorie** : virtualisation / stockage
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `vhdx`, `powershell`

## Objectif et variables

Créer et attacher un VHDX dynamique de 20 Gio à la VM de test. Vérifier que le fichier n'existe pas, que le volume est adapté et que la VM dispose d'un contrôleur SCSI.

Adapter le nom et le chemin dans les deux blocs.

## Étapes

```powershell
& {
    $VM = "VM-Lab"
    $Disque = "D:\HyperV\VHD\Lab-Data.vhdx"
    $Taille = 20GB

    $Machine = Get-VM -Name $VM -ErrorAction Stop
    if ($Machine.State -ne "Off") { throw "Arrêter la VM de test avant de continuer." }
    if (Test-Path -LiteralPath $Disque) { throw "Le fichier existe déjà." }
    New-VHD -Path $Disque -SizeBytes $Taille -Dynamic -ErrorAction Stop
    Add-VMHardDiskDrive -VMName $VM -ControllerType SCSI -Path $Disque -ErrorAction Stop
}
```
👉 Le disque grandit jusqu'à sa taille maximale ; l'initialisation et le formatage se font séparément dans l'invité. Si l'attachement échoue, le fichier peut avoir été créé : vérifier avant de recommencer.

## Validation et retour arrière

```powershell
& {
    $VM = "VM-Lab"
    $Disque = "D:\HyperV\VHD\Lab-Data.vhdx"
    $Taille = 20GB

    $Vhd = Get-VHD -Path $Disque -ErrorAction Stop
    $Disques = @(Get-VMHardDiskDrive -VMName $VM -ErrorAction Stop)
    $Vhd | Format-List Path, Size, VhdType
    $Disques | Format-Table Path, ControllerType
    if ($Vhd.Size -eq $Taille -and $Vhd.VhdType -eq "Dynamic" -and $Disques.Path -contains $Disque) {
        Write-Host "OK : VHDX dynamique de taille attendue et attaché."
    } else {
        Write-Warning "Disque ou attachement inattendu."
    }
}
```
👉 Explication : vérifier le rattachement et la taille, puis contrôler le disque dans l'invité. Avant de le détacher, arrêter la VM et vérifier les données ; ne supprimer le fichier qu'après décision explicite.

## Référence

[Microsoft — New-VHD](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vhd?view=windowsserver2025-ps)
