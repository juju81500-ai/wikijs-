# TSSR — Sécuriser un partage SMB : graphique

- **Environnement** : serveur de fichiers Windows Server, laboratoire isolé
- **Catégorie** : fichiers / sécurité
- **Tags** : `tssr`, `windows-server`, `smb`, `ntfs`, `gui`

## Objectif et variables

Limiter le partage de test `Lab` et son dossier `D:\Partages\Lab` au groupe `AD\DL_Lab_Modification`, sans perdre les accès SYSTEM et administrateur nécessaires. Le partage et le groupe existent. Réaliser cette opération uniquement sur un dossier de laboratoire dédié, après sauvegarde de ses ACL.

## Étapes

1. Dans **Gestionnaire de serveur → Services de fichiers et de stockage → Partages**, clic droit sur `Lab` → **Propriétés → Autorisations**. Ouvrir la personnalisation des autorisations de partage.
2. Retirer les accès SMB trop larges prévus dans la matrice et accorder au groupe de domaine local le droit **Modifier**. Conserver les accès d'administration requis.
3. Dans l'Explorateur, propriétés du dossier → **Sécurité → Avancé**. Examiner l'héritage, puis adapter les ACL pour autoriser le groupe en **Modification**, tout en préservant SYSTEM et les administrateurs. Ne désactiver l'héritage qu'après analyse des conséquences et sauvegarde des ACL.
4. Depuis un client, tester la lecture et l'écriture avec un membre du groupe, puis le refus avec un compte non membre.

## Validation et retour arrière

L'accès effectif dépend des droits SMB **et** NTFS. Vérifier aussi les connexions existantes et les accès indirects par d'autres groupes. Restaurer les ACL sauvegardées si le résultat n'est pas conforme ; ne pas effacer de données pour résoudre une erreur de droits.

## Référence

[Microsoft — Services SMB](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
