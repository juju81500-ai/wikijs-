# TSSR — Configurer un serveur de fichiers : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, rôle Serveur de fichiers installé
- **Catégorie** : stockage / partage SMB
- **Tags** : `tssr`, `windows-server`, `fichiers`, `smb`, `powershell`

## Objectif et variables

Créer le dossier `D:\Partages\Lab` et le partage `Lab` sur le serveur. Le groupe de sécurité de test `AD\DL_Lab_Modification` doit déjà exister. Adapter volume, domaine et groupe. Vérifier les ACL NTFS héritées avant de créer le partage : les droits SMB ne remplacent pas les droits NTFS.

## Étapes

```powershell
$Chemin = "D:\Partages\Lab"
$Partage = "Lab"
$Groupe = "AD\DL_Lab_Modification"
if (-not (Test-Path -LiteralPath $Chemin)) { New-Item -ItemType Directory -Path $Chemin }
New-SmbShare -Name $Partage -Path $Chemin -ChangeAccess $Groupe
```
👉 Explication : le groupe reçoit le droit SMB de modification ; l'accès effectif dépend aussi des ACL NTFS. Le dossier peut déjà exister ; le nom de partage doit être nouveau.

## Validation et retour arrière

```powershell
Get-SmbShare -Name $Partage
Get-SmbShareAccess -Name $Partage
Get-Acl -Path $Chemin | Format-List
```
👉 Explication : vérifier les deux couches de droits, puis tester depuis un client autorisé et un autre non autorisé. Pour retirer uniquement le partage de test sans effacer le dossier :

```powershell
Remove-SmbShare -Name $Partage
```
👉 Explication : confirmer la suppression après vérification des utilisateurs connectés.

## Référence

[Microsoft — New-SmbShare](https://learn.microsoft.com/en-us/powershell/module/smbshare/new-smbshare?view=windowsserver2025-ps)
