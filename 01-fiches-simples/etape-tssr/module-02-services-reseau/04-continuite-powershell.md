# TSSR — Contrôler la continuité AD, DNS et DHCP : PowerShell

- **Environnement** : deux contrôleurs de domaine et deux serveurs DHCP Windows Server, laboratoire
- **Catégorie** : services réseau / continuité
- **Tags** : `tssr`, `windows-server`, `active-directory`, `dns`, `dhcp`, `powershell`

## Objectif et variables

Contrôler une redondance existante sans couper les services. Adapter les noms au laboratoire ; le module DHCP et les droits d'administration appropriés sont requis.

```powershell
$Domaine = "ad.example.com"
$DC1 = "DC01.ad.example.com"
$DC2 = "DC02.ad.example.com"
$DHCP = "DHCP01.ad.example.com"
```
👉 Explication : les deux DC doivent héberger la zone DNS du domaine et une relation DHCP IPv4 doit déjà exister.

## Étapes

```powershell
Get-ADDomainController -Filter * | Select-Object HostName, Site, IsGlobalCatalog
repadmin /replsummary
repadmin /showrepl
dcdiag /test:DNS /v
Resolve-DnsName -Server $DC1 -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
Resolve-DnsName -Server $DC2 -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
Get-DhcpServerv4Failover -ComputerName $DHCP
```
👉 Explication : examiner les erreurs de réplication, le DNS et l'état du partenariat DHCP. Une réponse SRV ne prouve pas à elle seule qu'une authentification fonctionnera.

## Validation et retour arrière

Contrôler aussi les DNS reçus par un client et prévoir une sauvegarde restaurable. Ces contrôles ne remplacent pas un test de panne planifié en laboratoire. Aucun service n'est arrêté et aucune configuration n'est modifiée.

## Référence

[Microsoft — Basculement DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-failover)
