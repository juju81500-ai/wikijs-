# TSSR — Publier une RemoteApp : graphique

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / RemoteApp
- **Tags** : `tssr`, `windows-server`, `rds`, `remoteapp`, `gui`

## Objectif et variables

Publier le Bloc-notes de test dans `Lab-RDS`, sur `RDS01.ad.example.com`. L'exécutable `C:\Windows\System32\notepad.exe` doit exister au même chemin sur chaque hôte de la collection ; les utilisateurs et certificats doivent déjà être configurés.

## Étapes

1. **Gestionnaire de serveur → Services Bureau à distance → Collections → Lab-RDS**.
2. Dans **Programmes RemoteApp**, choisir **Tâches → Publier des programmes RemoteApp**.
3. Sélectionner **Bloc-notes** dans la liste, ou ajouter le chemin local exact, puis cliquer sur **Publier**.
4. Depuis un client autorisé, ouvrir l'accès Web RDS configuré, vérifier le certificat et lancer le Bloc-notes publié.

## Validation et retour arrière

Vérifier que l'application apparaît uniquement pour les utilisateurs autorisés et fonctionne sur les hôtes concernés. Pour revenir en arrière, retirer uniquement la publication dans **Programmes RemoteApp** ; cela ne désinstalle pas l'application.

## Référence

[Microsoft — New-RDRemoteApp](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdremoteapp?view=windowsserver2025-ps)
