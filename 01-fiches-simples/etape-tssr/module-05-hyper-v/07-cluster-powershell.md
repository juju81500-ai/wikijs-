# TSSR — Créer un cluster Hyper-V : PowerShell

- **Environnement** : deux hôtes Windows Server Hyper-V membres du domaine, laboratoire isolé
- **Catégorie** : virtualisation / haute disponibilité
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `cluster`, `powershell`

## Objectif et variables

Créer le cluster vide `CLHV` avec `HV01` et `HV02`. Hyper-V et la fonctionnalité de clustering doivent être installés sur les deux nœuds ; prévoir DNS, AD, droits de création d'objet ordinateur, réseau et témoin de quorum. Adapter les variables.

```powershell
$Noeuds = @("HV01.ad.example.com", "HV02.ad.example.com")
$Cluster = "CLHV"
$Adresse = "192.0.2.50"
```
👉 Explication : l'adresse doit être libre et valide dans le réseau de laboratoire.

## Étapes

```powershell
$Noeuds = @("HV01.ad.example.com", "HV02.ad.example.com")
Test-Cluster -Node $Noeuds -ErrorAction Stop
```
👉 Explication : lire le rapport et corriger les erreurs avant création. Les tests de stockage peuvent perturber les disques : utiliser un environnement et des disques de test.

```powershell
$Noeuds = @("HV01.ad.example.com", "HV02.ad.example.com")
$Cluster = "CLHV"
$Adresse = "192.0.2.50"
New-Cluster -Name $Cluster -Node $Noeuds -StaticAddress $Adresse -NoStorage -ErrorAction Stop
```
👉 Explication : créer un cluster sans ajouter automatiquement de disques. Configurer ensuite un témoin adapté à l'architecture et ajouter uniquement le stockage validé.

## Validation et retour arrière

```powershell
& {
    $Cluster = "CLHV"
    $Noeuds = @("HV01", "HV02")

    $Resultat = Get-Cluster -Name $Cluster -ErrorAction Stop
    $Membres = @(Get-ClusterNode -Cluster $Cluster -ErrorAction Stop)
    $Resultat | Format-List Name
    $Membres | Format-Table Name, State
    Get-ClusterQuorum -Cluster $Cluster -ErrorAction Stop | Format-List
    $Manquants = @($Noeuds | Where-Object { $_ -notin $Membres.Name })
    if ($Manquants.Count -eq 0 -and @($Membres | Where-Object { $_.State -ne "Up" }).Count -eq 0) {
        Write-Host "OK : nœuds attendus présents et nœuds affichés actifs."
    } else {
        Write-Warning "Nœud absent ou inactif ; examiner le résultat."
    }
    Write-Host "Vérifier manuellement le témoin et tester le basculement séparément."
}
```
👉 Explication : vérifier nœuds et quorum. Une VM ne devient pas automatiquement hautement disponible ; tester sa mise en cluster séparément. Toute suppression du cluster doit être planifiée.

## Référence

[Microsoft — Test-Cluster](https://learn.microsoft.com/en-us/powershell/module/failoverclusters/test-cluster?view=windowsserver2025-ps)
