# TSSR — Durcir Windows Server : mixte

- **Environnement** : Windows Server 2022 ou 2025, laboratoire
- **Catégorie** : sécurité / durcissement
- **Tags** : `tssr`, `windows-server`, `securite`, `durcissement`, `mixte`

## Objectif et variables

Retirer `FS-SMB1` du serveur de test `FS01`. Avant modification, inventorier les dépendances, sauvegarder et prévoir un redémarrage ainsi qu'un accès de secours.

## Étapes

1. **PowerShell administrateur sur FS01** :

   ```powershell
   Get-WindowsFeature FS-SMB1
   Uninstall-WindowsFeature -Name FS-SMB1
   ```
   👉 Explication : ne retirer la fonctionnalité qu'après vérification de ses dépendances et redémarrer à la fenêtre prévue si demandé.

2. **Graphique** : dans **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités → Fonctionnalités**, vérifier que **Prise en charge du partage de fichiers SMB 1.0/CIFS** n'est plus installée.
3. Tester un client SMB moderne autorisé.

## Validation et retour arrière

Si une incompatibilité est constatée, restaurer temporairement la fonctionnalité selon la procédure approuvée et traiter la dépendance. Cette mesure ne remplace pas les correctifs, le moindre privilège, les pare-feu, l'audit et une baseline testée.

## Référence

[Microsoft — Détecter, activer et désactiver SMBv1](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
