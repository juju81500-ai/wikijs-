# TSSR — Exploiter DNS : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, DNS installé sur un contrôleur de domaine de laboratoire
- **Catégorie** : services réseau / DNS
- **Tags** : `tssr`, `windows-server`, `dns`, `powershell`

## Objectif et variables

Créer une zone directe intégrée à AD et un enregistrement A. Remplacer les exemples et choisir une adresse de test réelle. Un compte autorisé à administrer DNS est requis.

Les valeurs correspondent au [laboratoire](../readme.md#laboratoire-commun) et doivent être adaptées dans les deux blocs.

## Étapes

```powershell
& {
    $DnsServer = "DC01.ad.example.com"
    $Zone = "lab.ad.example.com"
    $Nom = "srv-test"
    $Adresse = "192.0.2.20"

    Add-DnsServerPrimaryZone -ComputerName $DnsServer -Name $Zone -ReplicationScope Domain -DynamicUpdate Secure -ErrorAction Stop
    Add-DnsServerResourceRecordA -ComputerName $DnsServer -ZoneName $Zone -Name $Nom -IPv4Address $Adresse -ErrorAction Stop
}
```
👉 La zone est intégrée à AD et accepte les mises à jour dynamiques sécurisées. Aucun PTR n'est créé. Si la seconde commande échoue, la zone peut déjà exister : la contrôler avant de recommencer.

## Validation et retour arrière

```powershell
& {
    $DnsServer = "DC01.ad.example.com"
    $Zone = "lab.ad.example.com"
    $Nom = "srv-test"
    $Adresse = "192.0.2.20"

    $ZoneTrouvee = Get-DnsServerZone -ComputerName $DnsServer -Name $Zone -ErrorAction Stop
    $Enregistrements = @(Get-DnsServerResourceRecord -ComputerName $DnsServer -ZoneName $Zone -Name $Nom -RRType A -ErrorAction Stop)
    $Reponses = @(Resolve-DnsName -Server $DnsServer -Name "$Nom.$Zone" -Type A -ErrorAction Stop)
    $ZoneTrouvee | Format-List ZoneName, IsDsIntegrated, DynamicUpdate
    $Enregistrements | Format-Table HostName, RecordType, RecordData
    $Reponses | Format-Table Name, Type, IPAddress
    if ($ZoneTrouvee.IsDsIntegrated -and $ZoneTrouvee.DynamicUpdate -eq "Secure" -and
        ($Enregistrements.RecordData.IPv4Address.IPAddressToString -contains $Adresse) -and
        ($Reponses.IPAddress -contains $Adresse)) {
        Write-Host "OK : zone AD, enregistrement et résolution correspondent."
    } else {
        Write-Warning "Un résultat diffère des valeurs attendues ; examiner les détails."
    }
}
```
👉 Explication : vérifier que les résultats correspondent à l'enregistrement et au serveur attendus.

Dans le laboratoire uniquement, après vérification des dépendances, retirer l'hôte puis la zone :

```powershell
$DnsServer = "DC01.ad.example.com"
$Zone = "lab.ad.example.com"
$Nom = "srv-test"
$Adresse = "192.0.2.20"
Remove-DnsServerResourceRecord -ComputerName $DnsServer -ZoneName $Zone -RRType A -Name $Nom -RecordData $Adresse
Remove-DnsServerZone -ComputerName $DnsServer -Name $Zone
```
👉 Explication : confirmer les suppressions demandées ; ne jamais supprimer la zone du domaine AD.

## Référence

[Microsoft — Add-DnsServerPrimaryZone](https://learn.microsoft.com/en-us/powershell/module/dnsserver/add-dnsserverprimaryzone?view=windowsserver2025-ps)
