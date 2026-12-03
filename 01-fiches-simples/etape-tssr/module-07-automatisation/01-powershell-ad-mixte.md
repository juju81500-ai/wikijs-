# TSSR — Automatiser une mise à jour AD : mixte

- **Environnement** : domaine AD DS, deux comptes de test existants
- **Catégorie** : automatisation / données AD
- **Tags** : `tssr`, `windows-server`, `active-directory`, `automatisation`, `mixte`

## Objectif et variables

Attribuer le service `Comptabilité` à `test.compta1` et `test.compta2` à partir de `C:\Lab\utilisateurs.csv`. Le CSV UTF-8 contient les colonnes `SamAccountName,Department` et une ligne par compte. Adapter les identifiants et utiliser un compte délégué.

## Étapes

1. **Graphique** : dans **Utilisateurs et ordinateurs Active Directory → Lab**, vérifier les deux comptes et noter leur champ **Propriétés → Organisation → Service**.
2. **PowerShell** :

   ```powershell
   $Fichier = "C:\Lab\utilisateurs.csv"
   $Lignes = @(Import-Csv -Path $Fichier -Encoding UTF8)
   if ($Lignes.Count -eq 0 -or ($Lignes | Where-Object { -not $_.SamAccountName -or -not $_.Department })) {
     throw "CSV vide ou champs SamAccountName / Department manquants."
   }
   foreach ($Ligne in $Lignes) {
     Get-ADUser -Identity $Ligne.SamAccountName -Properties Department -ErrorAction Stop | Select-Object SamAccountName, Department
     Set-ADUser -Identity $Ligne.SamAccountName -Department $Ligne.Department -WhatIf
   }
   ```
   👉 Explication : vérifier toutes les lignes et la simulation ; aucune modification n'a encore lieu.

3. Après validation :

   ```powershell
   foreach ($Ligne in $Lignes) {
     Set-ADUser -Identity $Ligne.SamAccountName -Department $Ligne.Department -ErrorAction Stop
   }
   ```
   👉 Explication : une erreur peut laisser les lignes précédentes modifiées ; ne pas appliquer un fichier non vérifié.

## Validation et retour arrière

Rouvrir **Propriétés → Organisation** des deux comptes. Restaurer individuellement les valeurs précédentes dans la console si nécessaire.

## Référence

[Microsoft — Set-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2025-ps)
