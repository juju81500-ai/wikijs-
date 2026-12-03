# TSSR — Configurer un suffixe UPN de forêt : PowerShell

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / configuration PowerShell
- **Tags** : `tssr`, `windows-server`, `active-directory`, `upn`, `powershell`

## Objectif et prérequis

Ajouter `identites.example.com` à la forêt du [laboratoire](../readme.md#laboratoire-commun) avec un compte autorisé à modifier sa configuration. Remplacer les domaines d'exemple par ceux du laboratoire ; en entreprise, choisir un suffixe appartenant à l'organisation.

L'ajout ne renomme pas le domaine et ne crée pas de zone DNS. L'affectation du suffixe à un utilisateur est une action distincte.

## Étapes

1. Voir les suffixes existants :

   ```powershell
   Import-Module ActiveDirectory
   (Get-ADForest -Identity "ad.example.com").UPNSuffixes
   ```
   👉 Explication : une liste vide signifie qu'aucun suffixe supplémentaire n'est configuré.

2. Ajouter le suffixe sans remplacer les autres :

   ```powershell
   Set-ADForest -Identity "ad.example.com" -UPNSuffixes @{Add="identites.example.com"}
   ```
   👉 Explication : l'opération modifie la configuration de la forêt, pas les comptes existants.

## Validation et retour arrière

```powershell
Get-ADForest -Identity "ad.example.com" | Select-Object Name, UPNSuffixes
```
👉 Explication : vérifier que le suffixe apparaît dans la liste.

Pour retirer ce suffixe après avoir vérifié qu'aucun utilisateur ou application n'en dépend :

```powershell
Set-ADForest -Identity "ad.example.com" -UPNSuffixes @{Remove="identites.example.com"}
```
👉 Explication : seul le suffixe indiqué est retiré.

## Référence

[Microsoft — Set-ADForest](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adforest?view=windowsserver2025-ps)
