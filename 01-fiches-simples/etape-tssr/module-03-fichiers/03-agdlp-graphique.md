# TSSR — Appliquer AGDLP : graphique

- **Environnement** : domaine AD DS et serveur de fichiers Windows Server, laboratoire
- **Catégorie** : fichiers / autorisations
- **Tags** : `tssr`, `windows-server`, `active-directory`, `agdlp`, `gui`

## Objectif et variables

Appliquer **A → G → DL → P** : compte `test.compta` → groupe global `GG_Compta` → groupe de domaine local `DL_Lab_Modification` → permissions sur `D:\Partages\Lab`. L'utilisateur, l'OU de test, le groupe global et le dossier existent ; utiliser des administrateurs autorisés pour AD et le serveur de fichiers.

## Étapes

1. Dans **Outils → Utilisateurs et ordinateurs Active Directory → OU Lab**, vérifier que `GG_Compta` est un groupe de **sécurité** d'étendue **Globale**. Créer le groupe de sécurité `DL_Lab_Modification` d'étendue **Domaine local**.
2. Propriétés de `GG_Compta` → **Membres** : vérifier que `test.compta` est présent, sinon l'ajouter. Propriétés de `DL_Lab_Modification` → **Membres → Ajouter** : ajouter `GG_Compta`.
3. Sur `FS01`, ouvrir les propriétés de `D:\Partages\Lab` → **Sécurité → Modifier → Ajouter**. Ajouter `AD\DL_Lab_Modification` et autoriser **Modification**.
4. Examiner les autres entrées NTFS et l'héritage : les retirer uniquement selon une matrice d'accès validée, en conservant les accès d'administration et SYSTEM nécessaires. Configurer également le droit SMB approprié pour le groupe sur le partage.

## Validation et retour arrière

Vérifier l'imbrication et les deux couches de droits. Ouvrir une nouvelle session avec le compte de test, vérifier lecture/écriture et essayer avec un compte non autorisé. Pour revenir en arrière, retirer les autorisations et objets de test après contrôle des dépendances.

## Référence

[Microsoft — Groupes Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
