# TSSR — Réserver une adresse DHCP et tester : PowerShell

- **Environnement** : DHCP IPv4 Windows Server 2022 ou 2025, réseau de laboratoire
- **Catégorie** : DHCP / réservation
- **Tags** : `tssr`, `windows-server`, `dhcp`, `reservation`, `powershell`

## Objectif et variables

Réserver une adresse libre de l'étendue à un client identifié. Adapter ces variables :

```powershell
$Serveur = "DHCP01.ad.example.com"
$Reseau = "192.0.2.0"
$Adresse = "192.0.2.120"
$ClientId = "00-11-22-33-44-55"
$Nom = "client-test"
```
👉 Explication : utiliser l'identifiant DHCPv4 effectivement transmis par le client ; il n'est pas toujours sa MAC. Vérifier que l'adresse est libre et appartient à l'étendue.

## Étapes

```powershell
Get-DhcpServerv4Lease -ComputerName $Serveur -ScopeId $Reseau
Add-DhcpServerv4Reservation -ComputerName $Serveur -ScopeId $Reseau -IPAddress $Adresse -ClientId $ClientId -Name $Nom
Get-DhcpServerv4Reservation -ComputerName $Serveur -ScopeId $Reseau -IPAddress $Adresse
```
👉 Explication : relever le `ClientId` réellement observé, créer la réservation et la contrôler.

Sur le **client de test uniquement** :

```cmd
ipconfig /release
ipconfig /renew
ipconfig /all
```
👉 Explication : le renouvellement coupe temporairement la connectivité ; ne pas l'exécuter sur un serveur administré à distance.

## Validation et retour arrière

L'adresse, le serveur DHCP et les options reçues doivent être corrects. Pour supprimer la réservation de test après contrôle :

```powershell
Remove-DhcpServerv4Reservation -ComputerName $Serveur -ScopeId $Reseau -IPAddress $Adresse
```
👉 Explication : confirmer la suppression puis renouveler le bail du client.

## Référence

[Microsoft — Add-DhcpServerv4Reservation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4reservation?view=windowsserver2025-ps)
