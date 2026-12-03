# TSSR — Installer AD DS et créer une forêt : PowerShell

- **Environnement** : VM Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / installation PowerShell
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ad-ds`, `powershell`

## Objectif et prérequis

Installer AD DS et créer une nouvelle forêt avec DNS. Adapter le [plan du laboratoire](../readme.md#laboratoire-commun), notamment l'interface et les adresses. Ouvrir PowerShell en administrateur local et prévoir un mot de passe DSRM fort. Ne pas utiliser cette procédure pour rejoindre un domaine existant ni sur un serveur de production.

## Étapes

1. Vérifier le nom de la carte, puis renommer le serveur si nécessaire :

   ```powershell
   $NomServeur = "DC01"
   Get-NetAdapter
   Rename-Computer -NewName $NomServeur -Restart
   ```
   👉 Explication : le renommage redémarre le serveur ; omettre la seconde commande si le nom est déjà correct.

2. Après redémarrage, examiner la configuration. Les commandes suivantes supposent que `Ethernet` ne possède pas déjà une adresse statique ou une passerelle par défaut :

   ```powershell
   & {
       $Interface = "Ethernet"
       $Adresse = "192.0.2.10"
       $Prefixe = 24
       $Passerelle = "192.0.2.1"
       Get-NetIPConfiguration | Out-Host
       if ((Read-Host "Interface et absence de configuration en conflit vérifiées ? Saisir OUI") -cne "OUI") { throw "Configuration annulée." }
       New-NetIPAddress -InterfaceAlias $Interface -IPAddress $Adresse -PrefixLength $Prefixe -DefaultGateway $Passerelle -ErrorAction Stop
       Set-DnsClientServerAddress -InterfaceAlias $Interface -ServerAddresses $Adresse -ErrorAction Stop
   }
   ```
   👉 Explication : adapter les valeurs ; le premier contrôleur utilise son adresse pour son futur service DNS. Si une configuration existe déjà, l'examiner et l'adapter au lieu de créer un doublon.

3. Installer le rôle et ses outils :

   ```powershell
   Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
   ```
   👉 Explication : le rôle est installé, mais le serveur n'est pas encore contrôleur de domaine.

4. Tester les prérequis, puis corriger toute erreur bloquante :

   ```powershell
   $Domaine = "ad.example.com"
   $Netbios = "AD"
   Import-Module ADDSDeployment -ErrorAction Stop
   Test-ADDSForestInstallation -DomainName $Domaine -DomainNetbiosName $Netbios -InstallDns -ErrorAction Stop
   ```
   👉 Explication : le test demande le mot de passe DSRM et vérifie si la création de forêt est possible.

5. Promouvoir le serveur :

   ```powershell
   $Domaine = "ad.example.com"
   $Netbios = "AD"
   Import-Module ADDSDeployment -ErrorAction Stop
   Install-ADDSForest -DomainName $Domaine -DomainNetbiosName $Netbios -InstallDns -ErrorAction Stop
   ```
   👉 Explication : saisir le mot de passe DSRM à l'invite et confirmer. Le serveur redémarre à la fin.

## Validation et retour arrière

Après redémarrage, se connecter comme administrateur du domaine :

```powershell
& {
    $Domaine = "ad.example.com"
    $Controleur = "DC01"

    Import-Module ActiveDirectory -ErrorAction Stop
    $DomaineTrouve = Get-ADDomain -Identity $Domaine -ErrorAction Stop
    $Foret = Get-ADForest -Identity $Domaine -ErrorAction Stop
    $DC = Get-ADDomainController -Identity $Controleur -ErrorAction Stop
    $Services = @(Get-Service NTDS, DNS, Netlogon -ErrorAction Stop)
    $DomaineTrouve | Format-List DNSRoot
    $Foret | Format-List Name
    $DC | Format-List HostName, Domain
    $Services | Format-Table Name, Status
    if ($DomaineTrouve.DNSRoot -eq $Domaine -and $DC.Domain -eq $Domaine -and
        @($Services | Where-Object { $_.Status -ne "Running" }).Count -eq 0) {
        Write-Host "OK : domaine, contrôleur et services trouvés. Examiner le diagnostic DNS."
    } else {
        Write-Warning "Domaine, contrôleur ou services inattendus."
    }
    dcdiag /test:DNS /v
    Write-Host "Code de sortie dcdiag : $LASTEXITCODE. Lire les résultats détaillés."
}
```
👉 Explication : vérifier domaine, contrôleur, services et détail des tests DNS. Pour tout échec, examiner les messages et journaux ; ne pas supprimer manuellement la base AD. La rétrogradation doit être planifiée.

## Références

- [Microsoft — Installer AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
- [Microsoft — Test-ADDSForestInstallation](https://learn.microsoft.com/en-us/powershell/module/addsdeployment/test-addsforestinstallation?view=windowsserver2025-ps)
