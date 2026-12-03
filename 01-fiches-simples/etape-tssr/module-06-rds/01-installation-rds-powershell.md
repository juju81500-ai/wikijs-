# TSSR — Installer RDS : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, domaine AD, laboratoire isolé
- **Catégorie** : bureau à distance / RDS
- **Tags** : `tssr`, `windows-server`, `rds`, `powershell`

## Objectif et variables

Créer un déploiement RDS de test basé sur les sessions sur `RDS01.ad.example.com`, membre du domaine. Prévoir DNS, droits administrateur, certificats, sauvegarde et licences/CAL adaptées ; ne pas utiliser un contrôleur de domaine.

Le groupe AD autorisé doit exister ; adapter les valeurs dans chaque bloc. L'installation peut demander un redémarrage.

## Étapes

```powershell
$Serveur = "RDS01.ad.example.com"
Import-Module RemoteDesktop -ErrorAction Stop
New-RDSessionDeployment -ConnectionBroker $Serveur -WebAccessServer $Serveur -SessionHost $Serveur -ErrorAction Stop
```
👉 Attendre la fin du déploiement et reprendre après tout redémarrage demandé. Contrôler ses rôles avant de créer la collection.

```powershell
& {
    $Serveur = "RDS01.ad.example.com"
    $Collection = "Lab-RDS"
    $Groupe = "AD\GG_RDS_Lab"

    Import-Module RemoteDesktop -ErrorAction Stop
    New-RDSessionCollection -CollectionName $Collection -SessionHost $Serveur -ConnectionBroker $Serveur -ErrorAction Stop
    Set-RDSessionCollectionConfiguration -CollectionName $Collection -ConnectionBroker $Serveur -UserGroup $Groupe -ErrorAction Stop
}
```
👉 Le groupe limite l'accès à la collection. Si la seconde commande échoue, la collection peut déjà exister. Configurer certificats, licences et accès sécurisé séparément.

## Validation et retour arrière

```powershell
& {
    $Serveur = "RDS01.ad.example.com"
    $Collection = "Lab-RDS"
    $Groupe = "AD\GG_RDS_Lab"

    Import-Module RemoteDesktop -ErrorAction Stop
    Get-RDServer -ConnectionBroker $Serveur -ErrorAction Stop | Format-Table Server, Roles
    Get-RDSessionCollection -ConnectionBroker $Serveur -CollectionName $Collection -ErrorAction Stop | Format-List
    Get-RDSessionCollectionConfiguration -CollectionName $Collection -ConnectionBroker $Serveur -UserGroup -ErrorAction Stop | Format-List
    Write-Host "Vérifier les rôles, la collection et le groupe attendu : $Groupe."
}
```
👉 Explication : vérifier rôles, collection et groupe, puis tester une session autorisée. Planifier le retrait en tenant compte des sessions et des sauvegardes.

## Référence

[Microsoft — New-RDSessionDeployment](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdsessiondeployment?view=windowsserver2025-ps)
