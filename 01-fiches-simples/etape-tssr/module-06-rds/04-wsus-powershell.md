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
& {
    $Contenu = "D:\WSUS"
    New-Item -ItemType Directory -Path $Contenu -ErrorAction Stop
    $Installation = Install-WindowsFeature -Name UpdateServices -IncludeManagementTools -ErrorAction Stop
    $Installation | Format-List | Out-Host
    if (-not $Installation.Success) { throw "Installation du rôle en échec." }
    & "$env:ProgramFiles\Update Services\Tools\wsusutil.exe" postinstall "CONTENT_DIR=$Contenu"
    if ($LASTEXITCODE -ne 0) { throw "Post-installation WSUS en échec." }
}
```
👉 Explication : vérifier le succès de chaque étape et, notamment, le code de sortie de `wsusutil` avec `$LASTEXITCODE` ; ne pas poursuivre en cas d'erreur.

```powershell
& {
    $Serveur = $env:COMPUTERNAME
    $Port = 8530
    Import-Module UpdateServices -ErrorAction Stop
    Set-WsusServerSynchronization -SyncFromMU -ErrorAction Stop
    $Wsus = Get-WsusServer -Name $Serveur -PortNumber $Port -ErrorAction Stop
    $Abonnement = $Wsus.GetSubscription()
    $Abonnement.StartSynchronizationForCategoryOnly()
}
```
👉 Attendre la fin de la synchronisation initiale des catégories avec la console WSUS ou le bloc de contrôle ci-dessous. Configurer proxy si nécessaire selon la documentation.

```powershell
Get-WsusProduct | Select-Object -ExpandProperty Product | Select-Object Title
Get-WsusClassification | Select-Object -ExpandProperty Classification | Select-Object Title
```
👉 Explication : après la fin de la synchronisation initiale, relever les titres exacts affichés : ils dépendent du catalogue et de la langue.

```powershell
& {
    $TitreProduit = "TITRE EXACT DU PRODUIT"
    $TitreClassification = "TITRE EXACT DE LA CLASSIFICATION"
    $Serveur = $env:COMPUTERNAME
    $Port = 8530
    Import-Module UpdateServices -ErrorAction Stop
    $Wsus = Get-WsusServer -Name $Serveur -PortNumber $Port -ErrorAction Stop
    $Abonnement = $Wsus.GetSubscription()
    $Produit = @(Get-WsusProduct -ErrorAction Stop | Where-Object { $_.Product.Title -eq $TitreProduit })
    $Classification = @(Get-WsusClassification -ErrorAction Stop | Where-Object { $_.Classification.Title -eq $TitreClassification })
    if ($Produit.Count -ne 1 -or $Classification.Count -ne 1) {
        throw "Choisir un titre de produit et de classification correspondant chacun à un seul résultat."
    }
    $Produit | Set-WsusProduct -ErrorAction Stop
    $Classification | Set-WsusClassification -ErrorAction Stop
    $Abonnement.StartSynchronization()
}
```
👉 Explication : remplacer les deux titres avant exécution. Cette sélection active ces éléments sans désactiver ceux déjà sélectionnés ; contrôler et ajuster la sélection existante. Attendre la fin de la synchronisation.

Cette fiche CLI ne détaille pas la configuration des langues ni de la GPO client. Les configurer dans la [fiche graphique](04-wsus-graphique.md) et selon la [documentation Microsoft sur les clients](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/4-configure-group-policy-settings-for-automatic-updates) avant de tester la remontée. Sans ces étapes complémentaires, la procédure CLI est partielle.

## Validation et retour arrière

Sur le serveur WSUS, copier séparément :

```powershell
& {
    $Serveur = "WSUS01.ad.example.com"
    $Port = 8530

    Import-Module UpdateServices -ErrorAction Stop
    $Wsus = Get-WsusServer -Name $Serveur -PortNumber $Port -ErrorAction Stop
    $Abonnement = $Wsus.GetSubscription()
    Get-WindowsFeature -Name UpdateServices -ErrorAction Stop | Format-List Name, InstallState
    Get-Service -Name WsusService -ErrorAction Stop | Format-List Name, Status
    Write-Host "État actuel de synchronisation : $($Abonnement.GetSynchronizationStatus())"
    Write-Host "Lire aussi l'historique des synchronisations dans la console WSUS."
}
```

Le statut actuel ne prouve pas qu'une synchronisation précédente a réussi : vérifier son historique, les journaux et la remontée d'un client de test. Ne pas approuver toutes les mises à jour automatiquement. Retirer d'abord la GPO de test avant un retrait WSUS planifié.

## Références

- [Microsoft — Installer le rôle WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/1-install-the-wsus-server-role)
- [Microsoft — Configurer WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus)
