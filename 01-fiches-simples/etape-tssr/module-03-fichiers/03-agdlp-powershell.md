# TSSR — Appliquer AGDLP : PowerShell

- **Environnement** : domaine AD DS et serveur de fichiers Windows Server, laboratoire
- **Catégorie** : fichiers / autorisations
- **Tags** : `tssr`, `windows-server`, `active-directory`, `agdlp`, `powershell`

## Objectif et variables

Compte → groupe global → groupe domaine local → permissions. L'utilisateur de test appartient déjà au groupe global ; l'OU et le dossier existent. Exécuter les commandes AD avec des droits délégués, puis les commandes NTFS sur `FS01` comme administrateur.

```powershell
$OU = "OU=Lab,DC=ad,DC=example,DC=com"
$Compte = "test.compta"
$Global = "GG_Compta"
$Local = "DL_Lab_Modification"
$Principal = "AD\DL_Lab_Modification"
$Chemin = "D:\Partages\Lab"
```
👉 Explication : adapter les noms au laboratoire et vérifier que le groupe domaine local n'existe pas déjà.

## Étapes

```powershell
Import-Module ActiveDirectory
New-ADGroup -Name $Local -GroupScope DomainLocal -GroupCategory Security -Path $OU
Add-ADGroupMember -Identity $Local -Members $Global
icacls $Chemin /grant "${Principal}:(OI)(CI)M"
```
👉 Explication : ajouter le droit NTFS **Modification** avec héritage aux enfants. Cette commande ne retire pas les autres ACL ; examiner l'héritage et les permissions SMB selon la matrice validée.

## Validation et retour arrière

```powershell
Get-ADGroupMember -Identity $Global
Get-ADGroupMember -Identity $Local
icacls $Chemin
```
👉 Explication : vérifier chaque maillon et les autres ACL, puis tester avec une nouvelle session et un compte non autorisé. Retirer le droit et les groupes de test uniquement après contrôle des dépendances.

## Référence

[Microsoft — Groupes Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
