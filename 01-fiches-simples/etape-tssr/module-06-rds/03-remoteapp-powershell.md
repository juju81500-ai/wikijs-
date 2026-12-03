# TSSR — Publier une RemoteApp : PowerShell

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / RemoteApp
- **Tags** : `tssr`, `windows-server`, `rds`, `remoteapp`, `powershell`

## Objectif et variables

Publier le Bloc-notes de test dans `Lab-RDS`. L'exécutable doit être présent au même chemin sur tous les hôtes ; accès des utilisateurs et certificats doivent déjà être configurés.

```powershell
$Broker = "RDS01.ad.example.com"
$Collection = "Lab-RDS"
$Alias = "blocnotes"
$Executable = "C:\Windows\System32\notepad.exe"
```
👉 Explication : adapter les variables au déploiement ; ne pas utiliser de variables d'environnement dans le chemin de l'application.

## Étapes

```powershell
New-RDRemoteApp -ConnectionBroker $Broker -CollectionName $Collection -Alias $Alias -DisplayName "Bloc-notes" -FilePath $Executable -ShowInWebAccess $true
Get-RDRemoteApp -ConnectionBroker $Broker -CollectionName $Collection -Alias $Alias
```
👉 Explication : publier dans la collection existante et vérifier l'entrée. Le groupe de la collection et les éventuelles restrictions de l'application contrôlent l'accès.

## Validation et retour arrière

Tester depuis l'accès Web avec un utilisateur autorisé, puis un utilisateur non autorisé. Pour retirer la seule publication de test :

```powershell
Remove-RDRemoteApp -ConnectionBroker $Broker -CollectionName $Collection -Alias $Alias
```
👉 Explication : confirmer la suppression ; l'application reste installée sur l'hôte.

## Référence

[Microsoft — New-RDRemoteApp](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdremoteapp?view=windowsserver2025-ps)
