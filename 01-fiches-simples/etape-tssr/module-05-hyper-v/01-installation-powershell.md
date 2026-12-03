# TSSR — Installer Hyper-V : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, hôte de laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `powershell`

## Objectif et variables

Installer Hyper-V sur l'hôte local `HV01`. Vérifier CPU, firmware, capacité mémoire et stockage ; si `HV01` est une VM, la virtualisation imbriquée doit être prise en charge et activée par l'hyperviseur parent. Le redémarrage est planifié.

## Étapes

```powershell
Get-WindowsFeature Hyper-V
Install-WindowsFeature -Name Hyper-V -IncludeManagementTools
Restart-Computer
```
👉 Explication : installer le rôle et ses outils puis redémarrer l'hôte de test ; vérifier le succès de l'installation avant le redémarrage.

## Validation et retour arrière

```powershell
Get-WindowsFeature Hyper-V
Get-Service vmms
Get-VMHost
```
👉 Explication : vérifier le rôle, le service de gestion et l'hôte. Avant tout retrait, déplacer ou arrêter les VM et planifier la désinstallation.

## Référence

[Microsoft — Installer Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v)
