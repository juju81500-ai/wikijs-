# TSSR — Installer un serveur de fichiers : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine
- **Catégorie** : stockage / serveur de fichiers
- **Tags** : `tssr`, `windows-server`, `fichiers`, `powershell`

## Objectif et variables

Installer ou vérifier le rôle sur `FS01.ad.example.com`. Exécuter sur le serveur avec des droits administrateur ; adapter le nom si l'administration est distante.

## Étapes

```powershell
Get-WindowsFeature FS-FileServer
Install-WindowsFeature FS-FileServer -IncludeManagementTools
```
👉 Explication : le rôle peut déjà être installé ; aucune création de partage n'est effectuée.

## Validation et retour arrière

```powershell
Get-WindowsFeature FS-FileServer
Get-Service LanmanServer
```
👉 Explication : vérifier le rôle et le service serveur. Ne retirer le rôle qu'après contrôle des dépendances et planification ; cette fiche ne supprime pas de données.

## Référence

[Microsoft — Services de fichiers](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
