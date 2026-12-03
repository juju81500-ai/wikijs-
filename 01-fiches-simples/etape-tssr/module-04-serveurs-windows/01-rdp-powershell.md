# TSSR — Activer RDP pour l'administration : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, laboratoire
- **Catégorie** : administration distante / RDP
- **Tags** : `tssr`, `windows-server`, `rdp`, `powershell`

## Objectif et variables

Activer RDP avec NLA sur `FS01`, en limitant le pare-feu à `192.0.2.0/24`. Adapter le réseau ; utiliser un accès console de secours et un compte déjà autorisé. Ne pas exposer RDP directement sur Internet.

## Étapes

Sur le serveur en PowerShell administrateur :

```powershell
$ReseauAdmin = "192.0.2.0/24"
Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server" -Name fDenyTSConnections -Value 0
Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name UserAuthentication -Value 1
Get-NetFirewallRule -DisplayGroup "Remote Desktop" -ErrorAction SilentlyContinue
```
👉 Explication : les deux premières commandes activent RDP et NLA. Le nom affiché du groupe de pare-feu varie selon la langue ; repérer les règles RDP existantes avant de les modifier.

Sur un système français, si le groupe affiché est bien `Bureau à distance` :

```powershell
$GroupePareFeu = "Bureau à distance"
Get-NetFirewallRule -DisplayGroup $GroupePareFeu | Set-NetFirewallRule -Enabled True -RemoteAddress $ReseauAdmin
```
👉 Explication : vérifier que le groupe existe et qu'aucune autre règle active n'autorise RDP depuis une source plus large ; une GPO peut écraser les valeurs locales.

Depuis le client autorisé :

```powershell
$Serveur = "FS01.ad.example.com"
mstsc /v:$Serveur
```
👉 Explication : utiliser les identifiants autorisés et vérifier le certificat du serveur.

## Validation et retour arrière

Contrôler la connexion et les règles avec `Get-NetFirewallRule` et `Get-NetFirewallAddressFilter`. Tester aussi un réseau non autorisé. En cas d'erreur, restaurer les valeurs et règles relevées avant modification via la console de secours.

## Référence

[Microsoft — Bureau à distance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
