# TSSR — Projet fil rouge AD de bout en bout : PowerShell

- **Environnement** : VM Windows Server et client Windows dans un réseau de laboratoire isolé
- **Catégorie** : infrastructure / projet fil rouge
- **Tags** : `tssr`, `windows-server`, `active-directory`, `projet`, `powershell`

## Objectif et variables

Construire puis tester un domaine, DNS, DHCP, comptes et partage. Adapter les noms/adresses ci-dessous ; utiliser un réseau isolé sans DHCP concurrent, des comptes autorisés et des sauvegardes.

```powershell
$Domaine = "ad.example.com"
$DC = "DC01.ad.example.com"
$DHCP = "DHCP01.ad.example.com"
$IpDHCP = "192.0.2.11"
$OU = "OU=Lab,DC=ad,DC=example,DC=com"
```
👉 Explication : les adresses de documentation doivent être remplacées par le plan réel du laboratoire.

## Étapes

1. Préparer les VM et installer AD sur `DC01` avec la [fiche d'installation PowerShell](../module-01-active-directory/01-installation-powershell.md). Configurer les membres et le client pour utiliser le DNS AD.
2. Sur chaque serveur membre puis sur le client, en administrateur local :

   ```powershell
   $Domaine = "ad.example.com"
   Add-Computer -DomainName $Domaine -Credential (Get-Credential) -Restart
   ```
   👉 Explication : joindre avec un compte autorisé et prévoir le redémarrage. Adapter le domaine.

3. Sur `DHCP01`, installer le rôle, puis autoriser le serveur depuis un compte habilité à autoriser DHCP dans AD :

   ```powershell
   $DHCP = "DHCP01.ad.example.com"
   $IpDHCP = "192.0.2.11"
   Install-WindowsFeature DHCP -IncludeManagementTools
   Add-DhcpServerInDC -DnsName $DHCP -IPAddress $IpDHCP
   ```
   👉 Explication : vérifier le rôle et l'autorisation avant de créer l'étendue avec la [fiche DHCP PowerShell](../module-02-services-reseau/02-dhcp-powershell.md).

4. Sur une machine avec les outils AD, créer l'OU de test :

   ```powershell
   New-ADOrganizationalUnit -Name "Lab" -Path "DC=ad,DC=example,DC=com"
   ```
   👉 Explication : adapter le DN et vérifier l'absence de doublon. Créer les comptes avec la [fiche comptes](../module-02-services-reseau/05-comptes-groupes-powershell.md).

5. Sur `FS01`, installer le rôle et créer le dossier de test. Appliquer AGDLP pour créer le groupe de domaine local, puis créer et sécuriser le partage à l'aide des [fiches serveur de fichiers](../readme.md#serveur-de-fichiers), en contrôlant les droits SMB et NTFS.

## Validation et retour arrière

Sur le **client**, copier séparément ce contrôle après adaptation :

```powershell
& {
    $Domaine = "ad.example.com"
    $Partage = "\\FS01.ad.example.com\Lab"

    $Ordinateur = Get-CimInstance Win32_ComputerSystem -ErrorAction Stop
    $Ordinateur | Select-Object Name, Domain, PartOfDomain | Format-List
    Resolve-DnsName -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV -ErrorAction Stop | Format-Table
    ipconfig /all
    nltest "/dsgetdc:$Domaine"
    if ($LASTEXITCODE -ne 0) { throw "Découverte du contrôleur en échec." }
    if ($Ordinateur.PartOfDomain -and $Ordinateur.Domain -eq $Domaine -and (Test-Path -LiteralPath $Partage)) {
        Write-Host "OK : domaine attendu, découverte AD et accès au partage avec ce compte."
    } else {
        Write-Warning "Domaine ou accès au partage inattendu avec ce compte."
    }
}
```

Comparer l'adresse et les options DHCP affichées au plan de laboratoire. Tester également une ouverture de session et l'accès au partage avec un compte autorisé puis non autorisé : un seul test d'accès ne prouve pas la sécurité. Défaire uniquement les objets de laboratoire après contrôle des dépendances ; prévoir des sauvegardes restaurables.

## Référence

[Microsoft — Installation AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
