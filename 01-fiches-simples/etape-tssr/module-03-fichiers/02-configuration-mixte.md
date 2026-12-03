# TSSR — Configurer un serveur de fichiers : mixte

- **Environnement** : Windows Server 2022 ou 2025, rôle Serveur de fichiers installé
- **Catégorie** : stockage / partage SMB
- **Tags** : `tssr`, `windows-server`, `fichiers`, `smb`, `mixte`

## Objectif et variables

Créer le dossier et le partage `Lab` sur `FS01`. Le groupe `AD\DL_Lab_Modification` et le volume `D:` doivent exister ; adapter les valeurs. Vérifier les autorisations NTFS héritées avant toute mise à disposition.

## Étapes

1. **PowerShell administrateur sur FS01** :

   ```powershell
   $Chemin = "D:\Partages\Lab"
   $Partage = "Lab"
   $Groupe = "AD\DL_Lab_Modification"
   if (-not (Test-Path -LiteralPath $Chemin)) { New-Item -ItemType Directory -Path $Chemin }
   New-SmbShare -Name $Partage -Path $Chemin -ChangeAccess $Groupe
   ```
   👉 Explication : le droit SMB du groupe ne remplace pas les autorisations NTFS.

2. **Graphique** : **Gestionnaire de serveur → Services de fichiers et de stockage → Partages → Lab → Propriétés**. Vérifier le chemin et les autorisations ; dans l'Explorateur, onglet **Sécurité**, contrôler les ACL NTFS.
3. Tester `\\FS01.ad.example.com\Lab` avec un compte autorisé et un autre non autorisé.

## Validation et retour arrière

Les deux couches de droits doivent correspondre au besoin. Retirer le partage de test dans la console après vérification des connexions ; le dossier et ses données sont conservés.

## Référence

[Microsoft — New-SmbShare](https://learn.microsoft.com/en-us/powershell/module/smbshare/new-smbshare?view=windowsserver2025-ps)
