# TSSR — Paramétrer un utilisateur et un groupe : mixte

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025 avec outils graphiques
- **Catégorie** : Active Directory / comptes
- **Tags** : `tssr`, `windows-server`, `active-directory`, `utilisateur`, `groupe`, `mixte`

## Objectif et variables

Créer un groupe global de sécurité et un utilisateur de test dans l'OU existante `OU=Lab,DC=ad,DC=example,DC=com`. Adapter noms, DN et UPN ; utiliser un compte délégué autorisé.

## Étapes

1. **PowerShell** :

   ```powershell
   $OU = "OU=Lab,DC=ad,DC=example,DC=com"
   $Groupe = "GG_Compta"
   $Compte = "test.compta"
   $UPN = "test.compta@ad.example.com"
   $MotDePasse = Read-Host "Mot de passe initial" -AsSecureString
   New-ADGroup -Name $Groupe -SamAccountName $Groupe -GroupScope Global -GroupCategory Security -Path $OU
   New-ADUser -Name "Test Compta" -SamAccountName $Compte -UserPrincipalName $UPN -Path $OU -AccountPassword $MotDePasse -Enabled $true -ChangePasswordAtLogon $true
   Add-ADGroupMember -Identity $Groupe -Members $Compte
   ```
   👉 Explication : créer les objets puis ajouter le compte au groupe, sans conserver son mot de passe dans le script.

2. **Graphique** : ouvrir **Outils → Utilisateurs et ordinateurs Active Directory → Lab** ; propriétés de l'utilisateur → **Membre de**, puis propriétés du groupe → **Membres**.
3. Tester la connexion sur un poste de laboratoire. Un nouveau jeton de sécurité peut nécessiter une nouvelle session après modification de groupe.

## Validation et retour arrière

Le compte doit être actif et membre du groupe prévu. Après le test, supprimer uniquement les objets de laboratoire si aucune dépendance ne subsiste.

## Référence

[Microsoft — New-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2025-ps)
