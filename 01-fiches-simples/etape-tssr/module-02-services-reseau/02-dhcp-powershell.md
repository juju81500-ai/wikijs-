# TSSR — Exploiter DHCP : PowerShell

- **Environnement** : serveur DHCP Windows Server 2022 ou 2025, domaine AD et réseau de laboratoire
- **Catégorie** : services réseau / DHCP
- **Tags** : `tssr`, `windows-server`, `dhcp`, `powershell`

## Objectif et variables

Créer une étendue IPv4 sur un serveur DHCP déjà installé et autorisé dans AD. Utiliser un réseau de laboratoire isolé sans DHCP concurrent et adapter les valeurs.

Les valeurs de documentation doivent être remplacées dans les deux blocs. Choisir une plage entièrement libre : le bloc active l'étendue immédiatement et ne crée pas d'exclusions.

## Étapes

```powershell
& {
    $Serveur = "DHCP01.ad.example.com"
    $Debut = "192.0.2.100"
    $Fin = "192.0.2.150"
    $Masque = "255.255.255.0"
    $Reseau = "192.0.2.0"
    $Routeur = "192.0.2.1"
    $Dns = "192.0.2.10"
    $Domaine = "ad.example.com"
    $NomEtendue = "Lab"

    if ((Read-Host "Réseau isolé et plage libre vérifiés ? Saisir OUI") -cne "OUI") { throw "Création annulée." }
    Add-DhcpServerv4Scope -ComputerName $Serveur -Name $NomEtendue -StartRange $Debut -EndRange $Fin -SubnetMask $Masque -State Inactive -ErrorAction Stop
    Set-DhcpServerv4OptionValue -ComputerName $Serveur -ScopeId $Reseau -Router $Routeur -DnsServer $Dns -DnsDomain $Domaine -ErrorAction Stop
    Set-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau -State Active -ErrorAction Stop
}
```
👉 La plage est créée inactive, configurée puis activée. En cas d'erreur, une étendue partielle peut subsister : contrôler son état avant de recommencer. Si des exclusions sont nécessaires, ne pas utiliser ce bloc tel quel.

## Validation et retour arrière

```powershell
& {
    $Serveur = "DHCP01.ad.example.com"
    $Reseau = "192.0.2.0"
    $Debut = "192.0.2.100"
    $Fin = "192.0.2.150"
    $Masque = "255.255.255.0"

    $Etendue = Get-DhcpServerv4Scope -ComputerName $Serveur -ScopeId $Reseau -ErrorAction Stop
    $Etendue | Format-List Name, ScopeId, StartRange, EndRange, SubnetMask, State
    Get-DhcpServerv4OptionValue -ComputerName $Serveur -ScopeId $Reseau -ErrorAction Stop | Format-Table OptionId, Name, Value
    Get-DhcpServerv4Lease -ComputerName $Serveur -ScopeId $Reseau -ErrorAction Stop | Format-Table IPAddress, ClientId, AddressState
    if ($Etendue.State -eq "Active" -and "$($Etendue.StartRange)" -eq $Debut -and
        "$($Etendue.EndRange)" -eq $Fin -and "$($Etendue.SubnetMask)" -eq $Masque) {
        Write-Host "OK : étendue active et plage attendue. Comparer les options et tester un client."
    } else {
        Write-Warning "État ou plage inattendus ; examiner les détails."
    }
}
```
👉 Comparer manuellement les options affichées aux valeurs voulues et vérifier le bail du client avec `ipconfig /all` côté client : l'étendue active seule ne prouve pas sa distribution. En cas d'erreur, désactiver l'étendue depuis la console DHCP puis corriger avant réactivation.

## Référence

[Microsoft — Add-DhcpServerv4Scope](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/add-dhcpserverv4scope?view=windowsserver2025-ps)
