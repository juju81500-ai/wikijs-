# TSSR — Contrôler la continuité AD, DNS et DHCP : mixte

- **Environnement** : deux contrôleurs de domaine et deux serveurs DHCP Windows Server, laboratoire
- **Catégorie** : services réseau / continuité
- **Tags** : `tssr`, `windows-server`, `active-directory`, `dns`, `dhcp`, `mixte`

## Objectif et variables

Contrôler une redondance déjà configurée : `DC01.ad.example.com`, `DC02.ad.example.com` et `DHCP01.ad.example.com`. Adapter les noms et disposer des droits de lecture nécessaires. Les deux DC doivent héberger les zones utiles et une relation DHCP doit exister.

## Étapes

1. **PowerShell** :

   ```powershell
   $DC1 = "DC01.ad.example.com"
   $DC2 = "DC02.ad.example.com"
   $DHCP = "DHCP01.ad.example.com"
   $Domaine = "ad.example.com"
   repadmin /replsummary
   Resolve-DnsName -Server $DC1 -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
   Resolve-DnsName -Server $DC2 -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
   Get-DhcpServerv4Failover -ComputerName $DHCP
   ```
   👉 Explication : relever les erreurs de réplication, les réponses DNS et l'état du partenariat.

2. **Graphique** : dans **Outils → DNS**, comparer la zone du domaine sur les deux serveurs. Dans **Outils → DHCP → IPv4 → étendue → Propriétés → Basculement**, contrôler le partenaire et la relation.
3. Vérifier sur un client ses DNS internes et les options DHCP reçues.

## Validation et retour arrière

La consultation ne prouve pas le basculement réel : planifier un test de panne isolé et vérifier les sauvegardes. Aucun service n'est arrêté ni modifié par cette fiche.

## Référence

[Microsoft — Basculement DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-failover)
