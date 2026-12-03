# TSSR — Exploiter DHCP : mixte

- **Environnement** : serveur DHCP Windows Server 2022 ou 2025, domaine AD et réseau de laboratoire
- **Catégorie** : services réseau / DHCP
- **Tags** : `tssr`, `windows-server`, `dhcp`, `mixte`

## Objectif et variables

Créer l'étendue `192.0.2.100–192.0.2.150` sur `DHCP01.ad.example.com`, la configurer puis vérifier un bail graphiquement. Le rôle doit être installé et autorisé dans AD. Adapter toutes les adresses à un laboratoire isolé sans DHCP concurrent.

## Étapes

1. **PowerShell administrateur DHCP** :

   ```powershell
   $Serveur = "DHCP01.ad.example.com"
   $Reseau = "192.0.2.0"
   $Routeur = "192.0.2.1"
   $Dns = "192.0.2.10"
   $Domaine = "ad.example.com"
   Add-DhcpServerv4Scope -ComputerName $Serveur -Name "Lab" -StartRange "192.0.2.100" -EndRange "192.0.2.150" -SubnetMask "255.255.255.0" -State Inactive
   Set-DhcpServerv4OptionValue -ComputerName $Serveur -ScopeId $Reseau -Router $Routeur -DnsServer $Dns -DnsDomain $Domaine
   Set-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau -State Active
   ```
   👉 Explication : créer d'abord une étendue inactive, appliquer les options, prévoir les exclusions puis activer. Ici la plage est supposée libre.

2. **Graphique** : **Gestionnaire de serveur → Outils → DHCP → IPv4 → Lab** ; vérifier **Pool d'adresses**, **Options d'étendue** et **Baux d'adresses**.
3. Sur un client configuré en DHCP, exécuter `ipconfig /all` et comparer serveur DHCP, adresse, DNS et passerelle.

## Validation et retour arrière

Le bail et les options doivent correspondre à la configuration. En cas d'erreur, clic droit sur l'étendue → **Désactiver**, puis corriger avant réactivation.

## Référence

[Microsoft — DHCP dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top)
