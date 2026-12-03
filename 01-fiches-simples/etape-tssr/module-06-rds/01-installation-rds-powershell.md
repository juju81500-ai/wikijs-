# TSSR — Installer RDS : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, domaine AD, laboratoire isolé
- **Catégorie** : bureau à distance / RDS
- **Tags** : `tssr`, `windows-server`, `rds`, `powershell`

## Objectif et variables

Créer un déploiement RDS de test basé sur les sessions sur `RDS01.ad.example.com`, membre du domaine. Prévoir DNS, droits administrateur, certificats, sauvegarde et licences/CAL adaptées ; ne pas utiliser un contrôleur de domaine.

```powershell
$Serveur = "RDS01.ad.example.com"
$Collection = "Lab-RDS"
$Groupe = "AD\GG_RDS_Lab"
```
👉 Explication : le groupe AD autorisé doit exister ; adapter les valeurs. L'installation peut demander un redémarrage.

## Étapes

```powershell
Import-Module RemoteDesktop
New-RDSessionDeployment -ConnectionBroker $Serveur -WebAccessServer $Serveur -SessionHost $Serveur
New-RDSessionCollection -CollectionName $Collection -SessionHost $Serveur -ConnectionBroker $Serveur
Set-RDSessionCollectionConfiguration -CollectionName $Collection -ConnectionBroker $Serveur -UserGroup $Groupe
```
👉 Explication : reprendre après tout redémarrage demandé par le déploiement ; créer ensuite la collection et limiter ses utilisateurs au groupe de test. Configurer certificats, licences et accès sécurisé séparément.

## Validation et retour arrière

```powershell
Get-RDServer -ConnectionBroker $Serveur
Get-RDSessionCollection -ConnectionBroker $Serveur
Get-RDSessionCollectionConfiguration -CollectionName $Collection -ConnectionBroker $Serveur -UserGroup
```
👉 Explication : vérifier rôles, collection et groupe, puis tester une session autorisée. Planifier le retrait en tenant compte des sessions et des sauvegardes.

## Référence

[Microsoft — New-RDSessionDeployment](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdsessiondeployment?view=windowsserver2025-ps)
