# TSSR — Activer RDP pour l'administration : mixte

- **Environnement** : Windows Server 2022 ou 2025 avec expérience utilisateur, laboratoire
- **Catégorie** : administration distante / RDP
- **Tags** : `tssr`, `windows-server`, `rdp`, `mixte`

## Objectif et variables

Activer RDP avec NLA sur `FS01.ad.example.com`, puis limiter les règles au réseau de gestion `192.0.2.0/24`. Adapter les valeurs ; conserver une console de secours et ne pas exposer RDP sur Internet.

## Étapes

1. **PowerShell administrateur sur le serveur** :

   ```powershell
   Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server" -Name fDenyTSConnections -Value 0
   Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name UserAuthentication -Value 1
   ```
   👉 Explication : activer RDP et NLA ; ces commandes ne configurent pas le pare-feu.

2. **Graphique** : dans **Pare-feu Windows Defender avec fonctions avancées de sécurité → Règles de trafic entrant**, activer les règles Bureau à distance appropriées et restreindre leurs sources au réseau de gestion. Vérifier qu'aucune autre règle active n'ouvre l'accès plus largement.
3. Dans **Gestionnaire de serveur → Serveur local → Bureau à distance**, vérifier NLA et les utilisateurs autorisés.
4. Depuis le client autorisé, ouvrir **Connexion Bureau à distance** vers le FQDN du serveur et vérifier son certificat.

## Validation et retour arrière

Tester une connexion autorisée et le refus depuis un réseau non autorisé. Restaurer les valeurs et règles précédentes via la console si nécessaire ; les GPO peuvent imposer les paramètres.

## Référence

[Microsoft — Bureau à distance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
