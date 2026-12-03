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

Sur le client, contrôler `ipconfig /all`, `nltest /dsgetdc:ad.example.com`, l'ouverture de session et le partage avec un compte autorisé puis non autorisé. Vérifier également l'état DNS et le bail DHCP. Défaire uniquement les objets de laboratoire après contrôle des dépendances ; prévoir des sauvegardes restaurables.

## Référence

[Microsoft — Installation AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
