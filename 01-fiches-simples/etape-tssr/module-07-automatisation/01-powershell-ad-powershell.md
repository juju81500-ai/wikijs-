# TSSR — Automatiser une mise à jour AD : PowerShell

- **Environnement** : domaine AD DS, deux comptes de test existants
- **Catégorie** : automatisation / données AD
- **Tags** : `tssr`, `windows-server`, `active-directory`, `automatisation`, `powershell`

## Objectif et variables

Modifier le service de deux comptes de test à partir d'un CSV. Créer le fichier local `C:\Lab\utilisateurs.csv` avec un éditeur, en UTF-8 :

```csv
SamAccountName,Department
test.compta1,Comptabilité
test.compta2,Comptabilité
```
👉 Explication : remplacer uniquement par des identifiants de test existants et utiliser un compte ayant les droits délégués.

## Étapes

```powershell
Import-Module ActiveDirectory
$Fichier = "C:\Lab\utilisateurs.csv"
$Lignes = @(Import-Csv -Path $Fichier -Encoding UTF8)
if ($Lignes.Count -eq 0 -or ($Lignes | Where-Object { -not $_.SamAccountName -or -not $_.Department })) {
  throw "CSV vide ou champs SamAccountName / Department manquants."
}
foreach ($Ligne in $Lignes) {
  Get-ADUser -Identity $Ligne.SamAccountName -Properties Department -ErrorAction Stop |
    Select-Object SamAccountName, Department
}
foreach ($Ligne in $Lignes) {
  Set-ADUser -Identity $Ligne.SamAccountName -Department $Ligne.Department -WhatIf
}
```
👉 Explication : relever les anciennes valeurs et examiner la simulation ; `-WhatIf` ne modifie rien. Après validation de chaque compte et valeur :

```powershell
foreach ($Ligne in $Lignes) {
  Set-ADUser -Identity $Ligne.SamAccountName -Department $Ligne.Department -ErrorAction Stop
}
```
👉 Explication : la modification est appliquée ligne par ligne ; une erreur peut laisser des lignes précédentes déjà modifiées. Ne pas utiliser un CSV non vérifié.

## Validation et retour arrière

Relancer les lectures `Get-ADUser` et comparer au CSV. Restaurer les valeurs individuelles relevées avant l'opération avec `Set-ADUser -Department` ; si une valeur était vide, utiliser `Set-ADUser -Clear department`.

## Référence

[Microsoft — Set-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2025-ps)
