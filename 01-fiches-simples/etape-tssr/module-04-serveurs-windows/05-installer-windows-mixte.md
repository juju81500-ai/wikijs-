# TSSR — Installer et configurer Windows Server : mixte

- **Environnement** : VM vierge, ISO Windows Server 2022 ou 2025 avec expérience utilisateur
- **Catégorie** : Windows Server / installation
- **Tags** : `tssr`, `windows-server`, `installation`, `mixte`

## Objectif et variables

Installer un serveur `FS01` et configurer son réseau. Exemple : `192.0.2.12/24`, passerelle `192.0.2.1`, DNS `192.0.2.10`, interface `Ethernet`. Adapter les valeurs, vérifier l'ISO et la licence, utiliser une VM vierge : l'installation peut effacer le disque choisi.

## Étapes

1. **Graphique** : démarrer sur l'ISO, choisir langue, édition avec **Expérience utilisateur**, accepter la licence et choisir **Installation personnalisée**. Sélectionner uniquement le disque de test puis installer.
2. Après redémarrage, définir un mot de passe administrateur fort et ouvrir PowerShell en administrateur.
3. **PowerShell** :

   ```powershell
   Rename-Computer -NewName "FS01" -Restart
   ```
   👉 Explication : le serveur redémarre. Après connexion, vérifier l'interface et son état.

   ```powershell
   Get-NetIPConfiguration
   New-NetIPAddress -InterfaceAlias "Ethernet" -IPAddress "192.0.2.12" -PrefixLength 24 -DefaultGateway "192.0.2.1"
   Set-DnsClientServerAddress -InterfaceAlias "Ethernet" -ServerAddresses "192.0.2.10"
   ```
   👉 Explication : adapter les valeurs ; l'exemple suppose qu'aucune adresse statique ni passerelle par défaut n'est déjà configurée.

4. **Graphique** : dans **Gestionnaire de serveur → Serveur local**, vérifier nom, adresse et DNS ; configurer mises à jour et activation selon la politique du laboratoire.

## Validation et retour arrière

Tester la résolution du domaine et vérifier l'édition installée. Une réinstallation est destructive ; conserver les sauvegardes et ne pas modifier un disque de production.

## Référence

[Microsoft — Installation de Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/install-windows-server)
