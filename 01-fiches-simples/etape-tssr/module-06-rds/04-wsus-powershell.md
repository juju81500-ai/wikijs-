# TSSR — Installer et configurer WSUS : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine, laboratoire
- **Catégorie** : mises à jour / WSUS
- **Tags** : `tssr`, `windows-server`, `wsus`, `powershell`

## Objectif et variables

Installer WSUS avec WID sur `WSUS01` et synchroniser le catalogue depuis Microsoft Update. Adapter le volume, les produits et le réseau. WSUS est déprécié : vérifier sa prise en charge et les alternatives pour un nouveau projet.

```powershell
$Contenu = "D:\WSUS"
```
👉 Explication : le volume doit exister et disposer d'espace suffisant ; exécuter localement en administrateur.

## Étapes

```powershell
New-Item -ItemType Directory -Path $Contenu
Install-WindowsFeature -Name UpdateServices -IncludeManagementTools
& "$env:ProgramFiles\Update Services\Tools\wsusutil.exe" postinstall "CONTENT_DIR=$Contenu"
```
👉 Explication : vérifier le succès de chaque étape et, notamment, le code de sortie de `wsusutil` avec `$LASTEXITCODE` ; ne pas poursuivre en cas d'erreur.

```powershell
Import-Module UpdateServices
Set-WsusServerSynchronization -SyncFromMU
$Wsus = Get-WsusServer -Name $env:COMPUTERNAME -PortNumber 8530
$Abonnement = $Wsus.GetSubscription()
$Abonnement.StartSynchronizationForCategoryOnly()
```
👉 Explication : attendre la fin de la synchronisation initiale des catégories en contrôlant `$Abonnement.GetSynchronizationStatus()`. Configurer proxy si nécessaire selon la documentation.

```powershell
Get-WsusProduct | Select-Object -ExpandProperty Product | Select-Object Title
Get-WsusClassification | Select-Object -ExpandProperty Classification | Select-Object Title
```
👉 Explication : après la fin de la synchronisation initiale, relever les titres exacts affichés : ils dépendent du catalogue et de la langue.

```powershell
$TitreProduit = "TITRE EXACT DU PRODUIT"
$TitreClassification = "TITRE EXACT DE LA CLASSIFICATION"
$Produit = @(Get-WsusProduct | Where-Object { $_.Product.Title -eq $TitreProduit })
$Classification = @(Get-WsusClassification | Where-Object { $_.Classification.Title -eq $TitreClassification })
if ($Produit.Count -ne 1 -or $Classification.Count -ne 1) {
    throw "Choisir un titre de produit et de classification correspondant chacun à un seul résultat."
}
$Produit | Set-WsusProduct
$Classification | Set-WsusClassification
$Abonnement.StartSynchronization()
```
👉 Explication : remplacer les deux titres avant exécution. Cette sélection active ces éléments sans désactiver ceux déjà sélectionnés ; contrôler et ajuster la sélection existante. Attendre la fin de la synchronisation.

Cette fiche CLI ne détaille pas la configuration des langues ni de la GPO client. Les configurer dans la [fiche graphique](04-wsus-graphique.md) et selon la [documentation Microsoft sur les clients](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/4-configure-group-policy-settings-for-automatic-updates) avant de tester la remontée. Sans ces étapes complémentaires, la procédure CLI est partielle.

## Validation et retour arrière

Vérifier `$Abonnement.GetSynchronizationStatus()`, les journaux et la remontée d'un client de test. Ne pas approuver toutes les mises à jour automatiquement. Retirer d'abord la GPO de test avant un retrait WSUS planifié.

## Références

- [Microsoft — Installer le rôle WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/1-install-the-wsus-server-role)
- [Microsoft — Configurer WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus)
