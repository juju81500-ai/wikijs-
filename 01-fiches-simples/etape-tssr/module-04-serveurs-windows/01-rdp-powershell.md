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

Sur le serveur, copier séparément ce contrôle ; adapter le nom du groupe affiché selon la langue :

```powershell
& {
    $GroupePareFeu = "Bureau à distance"
    $ReseauAdmin = "192.0.2.0/24"

    $Rdp = Get-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server" -ErrorAction Stop
    $Nla = Get-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -ErrorAction Stop
    $Regles = @(Get-NetFirewallRule -DisplayGroup $GroupePareFeu -ErrorAction Stop)
    $Regles | Format-Table DisplayName, Enabled, Direction, Action, Profile
    $Regles | Get-NetFirewallAddressFilter -ErrorAction Stop | Format-List RemoteAddress
    if ($Rdp.fDenyTSConnections -eq 0 -and $Nla.UserAuthentication -eq 1) {
        Write-Host "OK : RDP et NLA activés localement. Vérifier les règles et adresses affichées."
    } else {
        Write-Warning "RDP ou NLA non activé localement."
    }
    Write-Host "Comparer chaque règle active au réseau attendu : $ReseauAdmin ; contrôler aussi les autres règles RDP et les GPO."
}
```

Tester la connexion depuis un réseau autorisé et un réseau non autorisé. Le contrôle local ne prouve pas que le pare-feu bloque toutes les autres règles. En cas d'erreur, restaurer les valeurs et règles relevées avant modification via la console de secours.

## Référence

[Microsoft — Bureau à distance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
