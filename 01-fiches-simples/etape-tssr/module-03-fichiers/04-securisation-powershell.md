# TSSR — Sécuriser un partage SMB : PowerShell

- **Environnement** : serveur de fichiers Windows Server, laboratoire isolé
- **Catégorie** : fichiers / sécurité
- **Tags** : `tssr`, `windows-server`, `smb`, `ntfs`, `powershell`

## Objectif et variables

Auditer un partage puis accorder l'accès au groupe de test. Adapter les variables et sauvegarder les ACL avant modification. Cette fiche ajoute des droits : elle ne supprime pas automatiquement les autorisations trop larges.

```powershell
$Partage = "Lab"
$Chemin = "D:\Partages\Lab"
$Groupe = "AD\DL_Lab_Modification"
```
👉 Explication : le partage, le dossier et le groupe doivent exister sur le serveur de test.

## Étapes

```powershell
Get-SmbShareAccess -Name $Partage
Get-Acl -Path $Chemin | Format-List
Grant-SmbShareAccess -Name $Partage -AccountName $Groupe -AccessRight Change
icacls $Chemin /grant "${Groupe}:(OI)(CI)M"
```
👉 Explication : confirmer l'ajout SMB ; accorder ensuite Modification sur NTFS. Examiner séparément les droits hérités, les autres groupes et les accès administrateur avant tout retrait.

## Validation et retour arrière

```powershell
Get-SmbShareAccess -Name $Partage
icacls $Chemin
```
👉 Explication : vérifier les deux couches et tester les accès autorisé/non autorisé dans de nouvelles sessions. Retirer les autorisations trop larges selon la matrice validée ; ces commandes seules ne garantissent pas la confidentialité. Restaurer les ACL sauvegardées en cas d'erreur.

## Référence

[Microsoft — Grant-SmbShareAccess](https://learn.microsoft.com/en-us/powershell/module/smbshare/grant-smbshareaccess?view=windowsserver2025-ps)
