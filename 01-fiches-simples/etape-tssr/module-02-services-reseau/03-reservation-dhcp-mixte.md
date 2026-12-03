# TSSR — Réserver une adresse DHCP et tester : mixte

- **Environnement** : DHCP IPv4 Windows Server 2022 ou 2025, réseau de laboratoire
- **Catégorie** : DHCP / réservation
- **Tags** : `tssr`, `windows-server`, `dhcp`, `reservation`, `mixte`

## Objectif et variables

Réserver `192.0.2.120` au client de test de l'étendue `192.0.2.0/24`. Adapter serveur, réseau, adresse et identifiant ; vérifier que l'adresse est libre. L'identifiant DHCPv4 effectivement transmis n'est pas toujours une MAC.

## Étapes

1. **Graphique** : dans **Outils → DHCP → IPv4 → étendue → Baux d'adresses**, relever l'identifiant associé au client de test.
2. **PowerShell administrateur DHCP** :

   ```powershell
   $Serveur = "DHCP01.ad.example.com"
   $Reseau = "192.0.2.0"
   $Adresse = "192.0.2.120"
   $ClientId = "00-11-22-33-44-55"
   Add-DhcpServerv4Reservation -ComputerName $Serveur -ScopeId $Reseau -IPAddress $Adresse -ClientId $ClientId -Name "client-test"
   ```
   👉 Explication : remplacer `$ClientId` par celui observé et vérifier que l'adresse est disponible.

3. **Graphique** : vérifier l'entrée dans **Réservations**.
4. Sur le client de test seulement, lancer `ipconfig /release`, `ipconfig /renew`, puis `ipconfig /all`. Le renouvellement coupe temporairement sa connectivité.

## Validation et retour arrière

Comparer adresse, serveur DHCP et options reçues avec la réservation et le bail dans la console. Supprimer la réservation de test si nécessaire, puis renouveler le bail du client.

## Référence

[Microsoft — Add-DhcpServerv4Reservation](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4reservation?view=windowsserver2025-ps)
