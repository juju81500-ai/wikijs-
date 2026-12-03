# TSSR — Appliquer AGDLP : mixte

- **Environnement** : domaine AD DS et serveur de fichiers Windows Server, laboratoire
- **Catégorie** : fichiers / autorisations
- **Tags** : `tssr`, `windows-server`, `active-directory`, `agdlp`, `mixte`

## Objectif et variables

Relier `test.compta` → `GG_Compta` → `DL_Lab_Modification` → dossier `D:\Partages\Lab`. L'utilisateur est déjà membre du groupe global ; l'OU et le dossier existent. Adapter le domaine et les noms.

## Étapes

1. **PowerShell AD** :

   ```powershell
   $OU = "OU=Lab,DC=ad,DC=example,DC=com"
   $Compte = "test.compta"
   $Global = "GG_Compta"
   $Local = "DL_Lab_Modification"
   New-ADGroup -Name $Local -GroupScope DomainLocal -GroupCategory Security -Path $OU
   Add-ADGroupMember -Identity $Local -Members $Global
   ```
   👉 Explication : l'utilisateur appartient au groupe global, lui-même membre du groupe de domaine local.

2. **Graphique sur FS01** : propriétés de `D:\Partages\Lab` → **Sécurité → Modifier → Ajouter** ; accorder **Modification** à `AD\DL_Lab_Modification`.
3. Vérifier également les permissions du partage SMB et les autres ACL NTFS héritées, conformément à la matrice validée.

## Validation et retour arrière

Vérifier les membres dans **Utilisateurs et ordinateurs Active Directory** ; tester avec une nouvelle session du compte autorisé et un compte non autorisé. Retirer les autorisations et objets de test après contrôle des dépendances.

## Référence

[Microsoft — Groupes Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
