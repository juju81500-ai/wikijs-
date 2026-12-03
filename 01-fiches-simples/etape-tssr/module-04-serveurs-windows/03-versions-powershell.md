# TSSR — Identifier une version Windows Server : PowerShell

- **Environnement** : Windows Server 2022 ou 2025
- **Catégorie** : Windows Server / versions
- **Tags** : `tssr`, `windows-server`, `versions`, `powershell`

## Objectif et variables

Identifier version, édition et rôles de l'hôte local. Les générations 2016, 2019, 2022 et 2025 ont des cycles de vie distincts ; **Standard/Datacenter** sont des éditions, **Server Core/Expérience utilisateur** des modes d'installation. Vérifier les droits de licence et fonctionnalités dans la documentation de la version.

## Étapes

```powershell
Get-ComputerInfo -Property WindowsProductName, WindowsEditionId, OsName, OsVersion, OsBuildNumber
Get-WindowsFeature | Where-Object Installed | Select-Object Name, DisplayName
```
👉 Explication : relever l'édition, la version/build et les rôles installés ; vérifier les dates et fonctionnalités sur les pages Microsoft correspondantes.

## Validation et retour arrière

Comparer la version et l'édition observées avec la documentation et le cycle de vie officiels. Les commandes sont en lecture seule.

## Références

- [Microsoft — Versions Windows Server](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info)
- [Microsoft — Comparaison Standard et Datacenter 2025](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison-windows-server-2025)
