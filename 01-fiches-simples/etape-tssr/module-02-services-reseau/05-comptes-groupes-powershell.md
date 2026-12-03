# TSSR — Paramétrer un utilisateur et un groupe : PowerShell

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / comptes
- **Tags** : `tssr`, `windows-server`, `active-directory`, `utilisateur`, `groupe`, `powershell`

## Objectif et variables

Créer un compte et un groupe dans une OU `Lab` déjà présente, puis ajouter l'utilisateur au groupe. Adapter les noms et le DN au laboratoire ; utiliser un compte autorisé.

```powershell
$OU = "OU=Lab,DC=ad,DC=example,DC=com"
$Groupe = "GG_Compta"
$Compte = "test.compta"
$UPN = "test.compta@ad.example.com"
```
👉 Explication : vérifier que l'OU existe et que les identifiants sont libres.

## Étapes

```powershell
Import-Module ActiveDirectory
$MotDePasse = Read-Host "Mot de passe initial" -AsSecureString
New-ADGroup -Name $Groupe -SamAccountName $Groupe -GroupScope Global -GroupCategory Security -Path $OU
New-ADUser -Name "Test Compta" -SamAccountName $Compte -UserPrincipalName $UPN -Path $OU -AccountPassword $MotDePasse -Enabled $true -ChangePasswordAtLogon $true
Add-ADGroupMember -Identity $Groupe -Members $Compte
```
👉 Explication : le mot de passe est saisi sans affichage et n'est pas écrit dans le script ; le compte doit le changer à la première connexion.

## Validation et retour arrière

```powershell
Get-ADUser -Identity $Compte -Properties Enabled, MemberOf | Format-List Name, Enabled, MemberOf
Get-ADGroupMember -Identity $Groupe | Select-Object Name, SamAccountName
```
👉 Explication : vérifier le compte et l'appartenance. Tester l'ouverture de session sur un poste de laboratoire. Pour un retour arrière, supprimer uniquement les objets de test après contrôle de leurs dépendances.

## Référence

[Microsoft — New-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2025-ps)
