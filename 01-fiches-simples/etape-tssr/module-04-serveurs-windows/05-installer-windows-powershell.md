# TSSR — Installer et configurer Windows Server : ligne de commande

- **Environnement** : VM vierge, ISO Windows Server 2022 ou 2025 et fichier de réponses validé
- **Catégorie** : Windows Server / installation
- **Tags** : `tssr`, `windows-server`, `installation`, `powershell`

## Objectif et variables

Installer un serveur de laboratoire `FS01` à l'aide de Windows Setup et d'un fichier de réponses. Prérequis : fichier `E:\lab.xml` créé et validé pour **l'ISO exacte** avec Windows System Image Manager, contenant l'édition et le partitionnement du disque de test ; support officiel monté en `D:`. Adapter les lettres après vérification. La configuration du disque dans le fichier de réponses peut effacer les données : utiliser uniquement une VM vierge.

Le fichier de réponses est spécifique à l'environnement et n'est pas fourni ici ; la [documentation Microsoft sur l'automatisation](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-setup-automation-overview) explique sa préparation. Ne pas y conserver de secrets en clair : les fichiers de réponses peuvent être mis en cache par Windows Setup.

## Étapes

1. Démarrer sur le support, ouvrir l'invite de commandes du programme d'installation avec **Maj+F10**, puis vérifier les lettres :

   ```cmd
   dir D:\setup.exe
   dir E:\lab.xml
   ```
   👉 Explication : les lettres peuvent différer en environnement de préinstallation ; ne poursuivre qu'après identification des supports.

2. Lancer l'installation avec le fichier validé :

   ```cmd
   D:\setup.exe /unattend:E:\lab.xml
   ```
   👉 Explication : ne pas ajouter `/Auto` avec `/Unattend`. Selon le contenu du fichier, certaines invites peuvent subsister ; définir le mot de passe administrateur de manière sécurisée.

3. Après installation et connexion administrateur, dans PowerShell :

   ```powershell
   Rename-Computer -NewName "FS01" -Restart
   ```
   👉 Explication : redémarrer, puis vérifier l'interface et sa configuration avant d'appliquer les valeurs réseau.

   ```powershell
   Get-NetIPConfiguration
   New-NetIPAddress -InterfaceAlias "Ethernet" -IPAddress "192.0.2.12" -PrefixLength 24 -DefaultGateway "192.0.2.1"
   Set-DnsClientServerAddress -InterfaceAlias "Ethernet" -ServerAddresses "192.0.2.10"
   ```
   👉 Explication : adapter le nom d'interface et les adresses. L'exemple suppose qu'aucune adresse statique ni passerelle par défaut n'est déjà configurée.

## Validation et retour arrière

Après installation et redémarrage, copier séparément sur le serveur :

```powershell
& {
    $NomAttendu = "FS01"
    $DomaineDns = "ad.example.com"

    Get-ComputerInfo -Property WindowsProductName, WindowsVersion, OsArchitecture -ErrorAction Stop | Format-List
    Get-NetIPConfiguration -ErrorAction Stop | Format-List
    Resolve-DnsName -Name $DomaineDns -ErrorAction Stop | Format-Table
    if ($env:COMPUTERNAME -eq $NomAttendu) {
        Write-Host "OK : nom du serveur conforme. Comparer les paramètres réseau affichés au plan."
    } else {
        Write-Warning "Nom du serveur différent de celui attendu."
    }
}
```

Vérifier manuellement l'édition et les adresses affichées. Traiter les fichiers de réponses mis en cache selon la documentation et la politique de sécurité. Une réinstallation est destructive ; ne pas utiliser cette procédure sur des données de production.

## Référence

[Microsoft — Options de Windows Setup](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-setup-command-line-options?view=windows-11)
