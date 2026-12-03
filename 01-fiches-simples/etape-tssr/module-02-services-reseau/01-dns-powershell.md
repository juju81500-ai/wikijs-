# TSSR — Exploiter DNS : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, DNS installé sur un contrôleur de domaine de laboratoire
- **Catégorie** : services réseau / DNS
- **Tags** : `tssr`, `windows-server`, `dns`, `powershell`

## Objectif et variables

Créer une zone directe intégrée à AD et un enregistrement A. Remplacer les exemples et choisir une adresse de test réelle. Un compte autorisé à administrer DNS est requis.

```powershell
$DnsServer = "DC01.ad.example.com"
$Zone = "lab.ad.example.com"
$Nom = "srv-test"
$Adresse = "192.0.2.20"
```
👉 Explication : les valeurs correspondent au [laboratoire](../readme.md#laboratoire-commun) et sont à adapter.

## Étapes

```powershell
Add-DnsServerPrimaryZone -ComputerName $DnsServer -Name $Zone -ReplicationScope Domain -DynamicUpdate Secure
Add-DnsServerResourceRecordA -ComputerName $DnsServer -ZoneName $Zone -Name $Nom -IPv4Address $Adresse
```
👉 Explication : la zone est intégrée à AD, répliquée aux serveurs DNS du domaine et accepte les mises à jour dynamiques sécurisées. Aucun PTR n'est créé.

## Validation et retour arrière

```powershell
Get-DnsServerZone -ComputerName $DnsServer -Name $Zone
Get-DnsServerResourceRecord -ComputerName $DnsServer -ZoneName $Zone -Name $Nom -RRType A
Resolve-DnsName -Server $DnsServer -Name "$Nom.$Zone" -Type A
```
👉 Explication : vérifier que les résultats correspondent à l'enregistrement et au serveur attendus.

Dans le laboratoire uniquement, après vérification des dépendances, retirer l'hôte puis la zone :

```powershell
Remove-DnsServerResourceRecord -ComputerName $DnsServer -ZoneName $Zone -RRType A -Name $Nom -RecordData $Adresse
Remove-DnsServerZone -ComputerName $DnsServer -Name $Zone
```
👉 Explication : confirmer les suppressions demandées ; ne jamais supprimer la zone du domaine AD.

## Référence

[Microsoft — Add-DnsServerPrimaryZone](https://learn.microsoft.com/en-us/powershell/module/dnsserver/add-dnsserverprimaryzone?view=windowsserver2025-ps)
