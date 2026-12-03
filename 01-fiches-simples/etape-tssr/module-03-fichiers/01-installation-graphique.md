# TSSR — Installer un serveur de fichiers : graphique

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine
- **Catégorie** : stockage / serveur de fichiers
- **Tags** : `tssr`, `windows-server`, `fichiers`, `gui`

## Objectif et variables

Installer ou vérifier le service de rôle **Serveur de fichiers** sur `FS01.ad.example.com`. Adapter le nom au laboratoire et utiliser un administrateur du serveur.

## Étapes

1. Dans **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**, choisir l'installation basée sur un rôle.
2. Sélectionner `FS01`, puis développer **Services de fichiers et de stockage → Services de fichiers et iSCSI**.
3. Cocher **Serveur de fichiers** s'il ne l'est pas déjà, puis terminer l'assistant avec **Installer**.
4. Dans **Gestionnaire de serveur → Services de fichiers et de stockage**, vérifier que le serveur est disponible.

## Validation et retour arrière

Dans l'assistant des rôles, vérifier que **Serveur de fichiers** est installé. Cette action ne crée aucun partage. Ne retirer le rôle qu'après avoir vérifié l'absence de partages et de dépendances et planifié le changement.

## Référence

[Microsoft — Services de fichiers](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
