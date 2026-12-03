# TSSR — Exploiter DHCP : PowerShell

- **Environnement** : serveur DHCP Windows Server 2022 ou 2025, domaine AD et réseau de laboratoire
- **Catégorie** : services réseau / DHCP
- **Tags** : `tssr`, `windows-server`, `dhcp`, `powershell`

## Objectif et variables

Créer une étendue IPv4 sur un serveur DHCP déjà installé et autorisé dans AD. Utiliser un réseau de laboratoire isolé sans DHCP concurrent et adapter les valeurs.

```powershell
$Serveur = "DHCP01.ad.example.com"
$Debut = "192.0.2.100"
$Fin = "192.0.2.150"
$Masque = "255.255.255.0"
$Reseau = "192.0.2.0"
$Routeur = "192.0.2.1"
$Dns = "192.0.2.10"
$Domaine = "ad.example.com"
```
👉 Explication : les valeurs de documentation doivent être remplacées par celles du laboratoire.

## Étapes

```powershell
Add-DhcpServerv4Scope -ComputerName $Serveur -Name "Lab" -StartRange $Debut -EndRange $Fin -SubnetMask $Masque -State Inactive
Set-DhcpServerv4OptionValue -ComputerName $Serveur -ScopeId $Reseau -Router $Routeur -DnsServer $Dns -DnsDomain $Domaine
Set-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau -State Active
```
👉 Explication : la plage est créée inactive, configurée puis activée. Ajouter les exclusions nécessaires avant activation si la plage comprend des adresses réservées à d'autres usages.

## Validation et retour arrière

```powershell
Get-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau
Get-DhcpServerv4OptionValue -ComputerName $Serveur -ScopeId $Reseau
Get-DhcpServerv4Lease -ComputerName $Serveur -ScopeId $Reseau
```
👉 Explication : vérifier l'étendue, les options et le bail du client ; compléter avec `ipconfig /all` côté client. Désactiver l'étendue en cas d'erreur avec `Set-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau -State Inactive`, puis corriger avant réactivation.

## Référence

[Microsoft — Add-DhcpServerv4Scope](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4scope?view=windowsserver2025-ps)
