# TSSR — Installer un serveur de fichiers : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine
- **Catégorie** : stockage / serveur de fichiers
- **Tags** : `tssr`, `windows-server`, `fichiers`, `powershell`

## Objectif et variables

Installer ou vérifier le rôle sur `FS01.ad.example.com`. Exécuter sur le serveur avec des droits administrateur ; adapter le nom si l'administration est distante.

## Étapes

```powershell
& {
    $Role = "FS-FileServer"

    Get-WindowsFeature -Name $Role -ErrorAction Stop | Out-Host
    Install-WindowsFeature -Name $Role -IncludeManagementTools -ErrorAction Stop
}
```
👉 Explication : le rôle peut déjà être installé ; aucune création de partage n'est effectuée.

## Validation et retour arrière

```powershell
& {
    $Role = "FS-FileServer"
    $Service = "LanmanServer"

    $Fonctionnalite = Get-WindowsFeature -Name $Role -ErrorAction Stop
    $EtatService = Get-Service -Name $Service -ErrorAction Stop
    $Fonctionnalite | Format-Table Name, InstallState
    $EtatService | Format-Table Name, Status
    if ($Fonctionnalite.Installed -and $EtatService.Status -eq "Running") {
        Write-Host "OK : rôle installé et service en cours d'exécution."
    } else {
        Write-Warning "Rôle absent ou service arrêté ; examiner les résultats."
    }
}
```
👉 Ce contrôle ne teste pas l'accès à un partage. Ne retirer le rôle qu'après contrôle des dépendances et planification ; cette fiche ne supprime pas de données.

## Référence

[Microsoft — Services de fichiers](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
