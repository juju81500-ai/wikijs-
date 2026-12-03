# TSSR — Paramétrer Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V installé, laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `powershell`

## Objectif et variables

Définir sur l'hôte local les chemins par défaut des disques et configurations de VM. Créer d'abord les dossiers et vérifier les droits et la capacité du volume.

Adapter les chemins dans les deux blocs au stockage du laboratoire.

## Étapes

```powershell
& {
    $Vhd = "D:\HyperV\VHD"
    $Vm = "D:\HyperV\VM"

    if (-not (Test-Path -LiteralPath $Vhd -PathType Container) -or
        -not (Test-Path -LiteralPath $Vm -PathType Container)) {
        throw "Créer et vérifier les deux dossiers avant de continuer."
    }
    Get-VMHost -ErrorAction Stop | Select-Object VirtualHardDiskPath, VirtualMachinePath | Format-List | Out-Host
    if ((Read-Host "Anciens chemins notés et nouveaux dossiers vérifiés ? Saisir OUI") -cne "OUI") { throw "Modification annulée." }
    Set-VMHost -VirtualHardDiskPath $Vhd -VirtualMachinePath $Vm -ErrorAction Stop
}
```
👉 Explication : noter les anciennes valeurs avant modification ; ces chemins par défaut ne déplacent pas les VM existantes.

## Validation et retour arrière

```powershell
& {
    $Vhd = "D:\HyperV\VHD"
    $Vm = "D:\HyperV\VM"

    $Hote = Get-VMHost -ErrorAction Stop
    $Hote | Select-Object VirtualHardDiskPath, VirtualMachinePath | Format-List
    if ($Hote.VirtualHardDiskPath -eq $Vhd -and $Hote.VirtualMachinePath -eq $Vm) {
        Write-Host "OK : chemins par défaut configurés."
    } else {
        Write-Warning "Chemins différents de ceux attendus."
    }
}
```
👉 Explication : comparer avec les valeurs choisies. Pour revenir en arrière, réappliquer les anciens chemins avec `Set-VMHost`.

## Référence

[Microsoft — Set-VMHost](https://learn.microsoft.com/en-us/powershell/module/hyper-v/set-vmhost?view=windowsserver2025-ps)
