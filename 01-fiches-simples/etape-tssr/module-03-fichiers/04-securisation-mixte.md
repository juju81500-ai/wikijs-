# TSSR — Sécuriser un partage SMB : mixte

- **Environnement** : serveur de fichiers Windows Server, laboratoire isolé
- **Catégorie** : fichiers / sécurité
- **Tags** : `tssr`, `windows-server`, `smb`, `ntfs`, `mixte`

## Objectif et variables

Configurer le partage `Lab` et le dossier `D:\Partages\Lab` pour le groupe existant `AD\DL_Lab_Modification`. Sauvegarder les ACL et vérifier la matrice d'accès avant tout retrait.

## Étapes

1. **PowerShell administrateur sur le serveur** :

   ```powershell
   $Partage = "Lab"
   $Chemin = "D:\Partages\Lab"
   $Groupe = "AD\DL_Lab_Modification"
   Grant-SmbShareAccess -Name $Partage -AccountName $Groupe -AccessRight Change
   icacls $Chemin /grant "${Groupe}:(OI)(CI)M"
   ```
   👉 Explication : confirmer l'ajout SMB ; le groupe reçoit aussi Modification sur NTFS.

2. **Graphique** : dans **Services de fichiers et de stockage → Partages → Lab → Propriétés**, examiner les autorisations SMB. Dans les propriétés du dossier → **Sécurité → Avancé**, examiner l'héritage et les ACL NTFS.
3. Retirer les accès trop larges uniquement selon la matrice validée, en conservant SYSTEM et les administrateurs nécessaires.

## Validation et retour arrière

Tester depuis un compte membre et un compte non membre avec de nouvelles sessions ; l'accès effectif combine SMB et NTFS. Si le résultat est incorrect, restaurer les ACL sauvegardées.

## Référence

[Microsoft — Grant-SmbShareAccess](https://learn.microsoft.com/en-us/powershell/module/smbshare/grant-smbshareaccess?view=windowsserver2025-ps)
