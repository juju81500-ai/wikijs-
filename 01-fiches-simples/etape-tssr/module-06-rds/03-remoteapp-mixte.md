# TSSR — Publier une RemoteApp : mixte

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / RemoteApp
- **Tags** : `tssr`, `windows-server`, `rds`, `remoteapp`, `mixte`

## Objectif et variables

Publier le Bloc-notes dans `Lab-RDS`. L'exécutable doit exister au même chemin sur tous les hôtes ; accès des utilisateurs et certificats doivent être configurés.

## Étapes

1. **PowerShell** :

   ```powershell
   $Broker = "RDS01.ad.example.com"
   $Collection = "Lab-RDS"
   $Alias = "blocnotes"
   $Executable = "C:\Windows\System32\notepad.exe"
   New-RDRemoteApp -ConnectionBroker $Broker -CollectionName $Collection -Alias $Alias -DisplayName "Bloc-notes" -FilePath $Executable -ShowInWebAccess $true
   ```
   👉 Explication : adapter les valeurs ; le chemin doit être local et identique sur chaque hôte.

2. **Graphique** : dans **Gestionnaire de serveur → Services Bureau à distance → Collections → Lab-RDS → Programmes RemoteApp**, vérifier la publication et ses propriétés.
3. Depuis l'accès Web RDS, vérifier le certificat et lancer l'application avec un utilisateur autorisé.

## Validation et retour arrière

Tester également le refus d'un utilisateur non autorisé. Retirer la publication dans la console si nécessaire ; cela ne désinstalle pas l'application.

## Référence

[Microsoft — New-RDRemoteApp](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdremoteapp?view=windowsserver2025-ps)
