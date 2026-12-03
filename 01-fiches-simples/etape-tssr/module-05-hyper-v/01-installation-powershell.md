# TSSR — Installer Hyper-V : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, hôte de laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `powershell`

## Objectif et variables

Installer Hyper-V sur l'hôte local `HV01`. Vérifier CPU, firmware, capacité mémoire et stockage ; si `HV01` est une VM, la virtualisation imbriquée doit être prise en charge et activée par l'hyperviseur parent. Le redémarrage est planifié.

## Étapes

```powershell
& {
    $Role = "Hyper-V"

    Get-WindowsFeature -Name $Role -ErrorAction Stop | Out-Host
    $Resultat = Install-WindowsFeature -Name $Role -IncludeManagementTools -ErrorAction Stop
    $Resultat | Format-List | Out-Host
    if (-not $Resultat.Success) { throw "Installation non réussie : lire le résultat." }
    Write-Host "Installation réussie. Redémarrer manuellement avant le contrôle."
}
```
👉 Le bloc installe le rôle et ses outils sans redémarrage automatique. Redémarrer l'hôte de test après contrôle du résultat et sauvegarde des travaux ouverts.

## Validation et retour arrière

```powershell
& {
    $Role = "Hyper-V"
    $Service = "vmms"

    $Fonctionnalite = Get-WindowsFeature -Name $Role -ErrorAction Stop
    $EtatService = Get-Service -Name $Service -ErrorAction Stop
    Get-VMHost -ErrorAction Stop | Format-List ComputerName, VirtualMachinePath, VirtualHardDiskPath
    if ($Fonctionnalite.Installed -and $EtatService.Status -eq "Running") {
        Write-Host "OK : rôle installé, service actif et hôte interrogeable."
    } else {
        Write-Warning "Rôle absent ou service arrêté ; examiner l'hôte."
    }
}
```
👉 Ce contrôle ne teste pas le démarrage d'une VM. Avant tout retrait, déplacer ou arrêter les VM et planifier la désinstallation.

## Référence

[Microsoft — Installer Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v)
