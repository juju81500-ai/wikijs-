# TSSR — Réserver une adresse DHCP et tester : PowerShell

- **Environnement** : DHCP IPv4 Windows Server 2022 ou 2025, réseau de laboratoire
- **Catégorie** : DHCP / réservation
- **Tags** : `tssr`, `windows-server`, `dhcp`, `reservation`, `powershell`

## Objectif et variables

Réserver une adresse libre de l'étendue à un client identifié. Adapter ces variables :

Utiliser l'identifiant DHCPv4 effectivement transmis par le client ; il n'est pas toujours sa MAC. Vérifier que l'adresse est libre et appartient à l'étendue. Adapter les variables dans les deux blocs.

## Étapes

```powershell
& {
    $Serveur = "DHCP01.ad.example.com"
    $Reseau = "192.0.2.0"
    $Adresse = "192.0.2.120"
    $ClientId = "00-11-22-33-44-55"
    $Nom = "client-test"

    Get-DhcpServerv4Lease -ComputerName $Serveur -ScopeId $Reseau -ErrorAction Stop | Format-Table IPAddress, ClientId, AddressState | Out-Host
    if ((Read-Host "Adresse libre et identifiant client vérifiés ? Saisir OUI") -cne "OUI") { throw "Réservation annulée." }
    Add-DhcpServerv4Reservation -ComputerName $Serveur -ScopeId $Reseau -IPAddress $Adresse -ClientId $ClientId -Name $Nom -ErrorAction Stop
}
```
👉 Le bloc affiche les baux et demande confirmation. Consulter aussi les réservations existantes et vérifier les adresses utilisées hors DHCP avant de confirmer.

## Validation et retour arrière

Sur le **serveur DHCP**, copier séparément :

```powershell
& {
    $Serveur = "DHCP01.ad.example.com"
    $Adresse = "192.0.2.120"
    $ClientId = "00-11-22-33-44-55"

    $Reservation = Get-DhcpServerv4Reservation -ComputerName $Serveur -IPAddress $Adresse -ErrorAction Stop
    $Reservation | Format-List IPAddress, ClientId, Name
    if ("$($Reservation.IPAddress)" -eq $Adresse -and $Reservation.ClientId -eq $ClientId) {
        Write-Host "OK : réservation et identifiant trouvés. Tester ensuite le client."
    } else {
        Write-Warning "Réservation inattendue : examiner les détails."
    }
}
```

Sur le **client de test uniquement** :

```cmd
ipconfig /release
ipconfig /renew
ipconfig /all
```
👉 Explication : le renouvellement coupe temporairement la connectivité ; ne pas l'exécuter sur un serveur administré à distance.

L'adresse, le serveur DHCP et les options reçues doivent être corrects. Pour supprimer la réservation de test après contrôle :

```powershell
$Serveur = "DHCP01.ad.example.com"
$Adresse = "192.0.2.120"
Remove-DhcpServerv4Reservation -ComputerName $Serveur -IPAddress $Adresse
```
👉 Explication : confirmer la suppression puis renouveler le bail du client.

## Référence

[Microsoft — Add-DhcpServerv4Reservation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4reservation?view=windowsserver2025-ps)

[Microsoft — Get-DhcpServerv4Reservation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/get-dhcpserverv4reservation?view=windowsserver2025-ps)

[Microsoft — Remove-DhcpServerv4Reservation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/remove-dhcpserverv4reservation?view=windowsserver2025-ps)
