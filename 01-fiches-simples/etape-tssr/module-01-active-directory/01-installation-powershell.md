# TSSR — Installer AD DS et créer une forêt : PowerShell

- **Environnement** : VM Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / installation PowerShell
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ad-ds`, `powershell`

## Objectif et prérequis

Installer AD DS et créer une nouvelle forêt avec DNS. Adapter le [plan du laboratoire](../readme.md#laboratoire-commun), notamment l'interface et les adresses. Ouvrir PowerShell en administrateur local et prévoir un mot de passe DSRM fort. Ne pas utiliser cette procédure pour rejoindre un domaine existant ni sur un serveur de production.

## Étapes

1. Vérifier le nom de la carte, puis renommer le serveur si nécessaire :

   ```powershell
   Get-NetAdapter
   Rename-Computer -NewName "DC01" -Restart
   ```
   👉 Explication : le renommage redémarre le serveur ; omettre la seconde commande si le nom est déjà correct.

2. Après redémarrage, examiner la configuration. Les commandes suivantes supposent que `Ethernet` ne possède pas déjà une adresse statique ou une passerelle par défaut :

   ```powershell
   Get-NetIPConfiguration
   New-NetIPAddress -InterfaceAlias "Ethernet" -IPAddress "192.0.2.10" -PrefixLength 24 -DefaultGateway "192.0.2.1"
   Set-DnsClientServerAddress -InterfaceAlias "Ethernet" -ServerAddresses "192.0.2.10"
   ```
   👉 Explication : adapter les valeurs ; le premier contrôleur utilise son adresse pour son futur service DNS. Si une configuration existe déjà, l'examiner et l'adapter au lieu de créer un doublon.

3. Installer le rôle et ses outils :

   ```powershell
   Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
   ```
   👉 Explication : le rôle est installé, mais le serveur n'est pas encore contrôleur de domaine.

4. Tester les prérequis, puis corriger toute erreur bloquante :

   ```powershell
   Import-Module ADDSDeployment
   Test-ADDSForestInstallation -DomainName "ad.example.com" -DomainNetbiosName "AD" -InstallDns
   ```
   👉 Explication : le test demande le mot de passe DSRM et vérifie si la création de forêt est possible.

5. Promouvoir le serveur :

   ```powershell
   Install-ADDSForest -DomainName "ad.example.com" -DomainNetbiosName "AD" -InstallDns
   ```
   👉 Explication : saisir le mot de passe DSRM à l'invite et confirmer. Le serveur redémarre à la fin.

## Validation et retour arrière

Après redémarrage, se connecter comme administrateur du domaine :

```powershell
Import-Module ActiveDirectory
Get-ADDomain
Get-ADForest
Get-ADDomainController -Identity "DC01"
Get-Service NTDS, DNS, Netlogon
dcdiag /test:DNS /v
```
👉 Explication : vérifier domaine, contrôleur, services et détail des tests DNS. Pour tout échec, examiner les messages et journaux ; ne pas supprimer manuellement la base AD. La rétrogradation doit être planifiée.

## Références

- [Microsoft — Installer AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
- [Microsoft — Test-ADDSForestInstallation](https://learn.microsoft.com/en-us/powershell/module/addsdeployment/test-addsforestinstallation?view=windowsserver2025-ps)
