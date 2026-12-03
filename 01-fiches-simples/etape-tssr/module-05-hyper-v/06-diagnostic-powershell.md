# TSSR — Diagnostiquer Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / diagnostic
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `diagnostic`, `powershell`

## Objectif et variables

Examiner le service `vmms` et les événements de `HV01`, puis démarrer le service s'il est arrêté et si cette action est autorisée. Exécuter localement en administrateur.

## Étapes

```powershell
Get-Service -Name vmms
Get-WinEvent -LogName "Microsoft-Windows-Hyper-V-VMMS-Admin" -MaxEvents 20 |
  Select-Object TimeCreated, Id, LevelDisplayName, Message
```
👉 Explication : relever l'état et les erreurs récentes avant toute action. Si le service est arrêté et que son démarrage est autorisé :

```powershell
Start-Service -Name vmms
```
👉 Explication : ne pas redémarrer d'autres services ni modifier les VM sans diagnostic.

## Validation et retour arrière

```powershell
Get-Service -Name vmms
Get-VM
```
👉 Explication : vérifier le service et la capacité à interroger les VM. Si le démarrage échoue, examiner le message et traiter la cause ; ne pas supprimer les fichiers des VM.

## Référence

[Microsoft — Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-5.1)
