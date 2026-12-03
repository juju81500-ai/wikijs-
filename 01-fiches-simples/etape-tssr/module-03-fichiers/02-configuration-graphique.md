# TSSR — Configurer un serveur de fichiers : graphique

- **Environnement** : Windows Server 2022 ou 2025, rôle Serveur de fichiers installé
- **Catégorie** : stockage / partage SMB
- **Tags** : `tssr`, `windows-server`, `fichiers`, `smb`, `gui`

## Objectif et variables

Créer le dossier `D:\Partages\Lab` et le partage `Lab` sur `FS01`. Utiliser un volume de laboratoire existant, un compte administrateur et le groupe existant `AD\DL_Lab_Modification`. Les autorisations doivent être spécifiées et testées avant toute utilisation réelle.

## Étapes

1. Dans l'Explorateur de fichiers de `FS01`, créer `D:\Partages\Lab` sur le volume prévu.
2. Dans **Gestionnaire de serveur → Services de fichiers et de stockage → Partages**, choisir **Tâches → Nouveau partage**.
3. Choisir **Partage SMB – Rapide**, sélectionner le serveur et **Emplacement personnalisé**, puis saisir le chemin du dossier.
4. Nommer le partage `Lab`. Dans les autorisations de partage personnalisées, ajouter `AD\DL_Lab_Modification` avec le droit **Modifier**. Examiner les autres droits proposés et ne pas accorder un accès large non souhaité. Terminer l'assistant.
5. Depuis un client de test, ouvrir `\\FS01.ad.example.com\Lab` avec un compte explicitement autorisé.

## Validation et retour arrière

Vérifier le chemin, les autorisations SMB et NTFS et l'accès effectif avec un compte autorisé et un compte non autorisé. La sécurisation détaillée et AGDLP sont traitées dans les fiches suivantes. Pour revenir en arrière, supprimer le partage de test sans supprimer le dossier ou ses données.

## Référence

[Microsoft — Services de fichiers](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
