# TSSR — Paramétrer un utilisateur et un groupe : PowerShell

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / comptes
- **Tags** : `tssr`, `windows-server`, `active-directory`, `utilisateur`, `groupe`, `powershell`

## Objectif et variables

Créer un compte et un groupe dans une OU `Lab` déjà présente, puis ajouter l'utilisateur au groupe. Adapter les noms et le DN au laboratoire ; utiliser un compte autorisé.

Vérifier que l'OU existe et que les identifiants sont libres. Adapter les variables dans les deux blocs.

## Étapes

```powershell
& {
    $OU = "OU=Lab,DC=ad,DC=example,DC=com"
    $Groupe = "GG_Compta"
    $Compte = "test.compta"
    $NomComplet = "Test Compta"
    $UPN = "test.compta@ad.example.com"

    Import-Module ActiveDirectory -ErrorAction Stop
    $MotDePasse = Read-Host "Mot de passe initial" -AsSecureString
    New-ADGroup -Name $Groupe -SamAccountName $Groupe -GroupScope Global -GroupCategory Security -Path $OU -ErrorAction Stop
    New-ADUser -Name $NomComplet -SamAccountName $Compte -UserPrincipalName $UPN -Path $OU -AccountPassword $MotDePasse -Enabled $true -ChangePasswordAtLogon $true -ErrorAction Stop
    Add-ADGroupMember -Identity $Groupe -Members $Compte -ErrorAction Stop
}
```
👉 Le mot de passe est saisi sans affichage et n'est pas écrit dans le script ; le compte doit le changer à la première connexion. Une erreur peut laisser un groupe ou compte partiellement créé : vérifier avant de recommencer.

## Validation et retour arrière

```powershell
& {
    $Groupe = "GG_Compta"
    $Compte = "test.compta"
    $UPN = "test.compta@ad.example.com"

    Import-Module ActiveDirectory -ErrorAction Stop
    $Utilisateur = Get-ADUser -Identity $Compte -Properties Enabled, UserPrincipalName -ErrorAction Stop
    $Membres = @(Get-ADGroupMember -Identity $Groupe -ErrorAction Stop)
    $Utilisateur | Format-List Name, SamAccountName, UserPrincipalName, Enabled, DistinguishedName
    $Membres | Format-Table Name, SamAccountName
    if ($Utilisateur.Enabled -and $Utilisateur.UserPrincipalName -eq $UPN -and
        $Membres.DistinguishedName -contains $Utilisateur.DistinguishedName) {
        Write-Host "OK : compte activé, UPN et appartenance directs vérifiés."
    } else {
        Write-Warning "Compte ou appartenance inattendu : examiner les détails."
    }
}
```
👉 Explication : vérifier le compte et l'appartenance. Tester l'ouverture de session sur un poste de laboratoire. Pour un retour arrière, supprimer uniquement les objets de test après contrôle de leurs dépendances.

## Référence

[Microsoft — New-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2025-ps)
