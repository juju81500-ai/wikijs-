# TSSR — Installer un serveur de fichiers : mixte

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine
- **Catégorie** : stockage / serveur de fichiers
- **Tags** : `tssr`, `windows-server`, `fichiers`, `mixte`

## Objectif et variables

Installer ou vérifier le service de rôle sur le serveur de test `FS01.ad.example.com`, nom à adapter.

## Étapes

1. **PowerShell administrateur sur FS01** :

   ```powershell
   Install-WindowsFeature FS-FileServer -IncludeManagementTools
   ```
   👉 Explication : installer le rôle s'il n'est pas déjà présent.

2. **Graphique** : dans **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**, sélectionner FS01 et vérifier **Services de fichiers et de stockage → Services de fichiers et iSCSI → Serveur de fichiers**.
3. Dans **Services de fichiers et de stockage**, vérifier que le serveur est disponible.

## Validation et retour arrière

Vérifier l'état installé et le service **Serveur**. Aucun partage n'est créé ici ; un retrait du rôle exige une analyse préalable des dépendances.

## Référence

[Microsoft — Services de fichiers](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)
