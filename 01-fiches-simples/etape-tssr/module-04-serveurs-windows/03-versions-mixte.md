# TSSR — Identifier une version Windows Server : mixte

- **Environnement** : Windows Server avec expérience utilisateur
- **Catégorie** : Windows Server / versions
- **Tags** : `tssr`, `windows-server`, `versions`, `mixte`

## Objectif et variables

Identifier la version, l'édition et les rôles de `FS01`. Adapter le serveur. Les générations 2016, 2019, 2022 et 2025 ont des cycles de vie différents ; Standard et Datacenter sont des éditions, Server Core et Expérience utilisateur des modes d'installation.

## Étapes

1. **PowerShell sur FS01** :

   ```powershell
   Get-ComputerInfo -Property WindowsProductName, WindowsEditionId, OsName, OsVersion, OsBuildNumber
   Get-WindowsFeature | Where-Object Installed | Select-Object Name, DisplayName
   ```
   👉 Explication : noter édition, build et rôles installés.

2. **Graphique** : dans **Paramètres → Système → Informations système**, comparer le produit ; dans **Gestionnaire de serveur → Ajouter des rôles et fonctionnalités**, examiner les rôles installés sans modifier l'assistant.
3. Vérifier auprès de Microsoft les fonctionnalités, le cycle de vie et les droits de licence correspondant à l'édition.

## Validation et retour arrière

Les informations des deux méthodes doivent correspondre ; aucune modification n'a été effectuée.

## Références

- [Microsoft — Versions Windows Server](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info)
- [Microsoft — Comparaison Standard et Datacenter 2025](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison-windows-server-2025)
