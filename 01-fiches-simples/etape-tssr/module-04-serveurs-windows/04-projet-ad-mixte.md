# TSSR — Projet fil rouge AD de bout en bout : mixte

- **Environnement** : VM Windows Server et client Windows dans un réseau de laboratoire isolé
- **Catégorie** : infrastructure / projet fil rouge
- **Tags** : `tssr`, `windows-server`, `active-directory`, `projet`, `mixte`

## Objectif et variables

Construire et tester un domaine, DNS, DHCP, comptes et partage. Exemples : domaine `ad.example.com`, DNS `DC01` : `192.0.2.10`, serveur DHCP `DHCP01` : `192.0.2.11`, fichiers `FS01`, client `CLIENT01`. Adapter le plan et isoler le réseau ; prévoir droits, sauvegardes et console de secours.

## Étapes

1. **Mixte** : préparer `DC01` et suivre la [fiche d'installation AD mixte](../module-01-active-directory/01-installation-mixte.md). Configurer les membres et le client pour utiliser le DNS AD.
2. Sur chaque membre et le client, en **PowerShell administrateur local** :

   ```powershell
   $Domaine = "ad.example.com"
   Add-Computer -DomainName $Domaine -Credential (Get-Credential) -Restart
   ```
   👉 Explication : joindre le domaine avec un compte autorisé ; le serveur ou client redémarre.

3. Sur `DHCP01`, **PowerShell administrateur** :

   ```powershell
   Install-WindowsFeature DHCP -IncludeManagementTools
   ```
   👉 Explication : puis, dans le **Gestionnaire de serveur**, utiliser la notification **Terminer la configuration DHCP** pour autoriser le serveur dans AD avec un compte habilité.

4. Créer et vérifier l'étendue de test avec la [fiche DHCP mixte](../module-02-services-reseau/02-dhcp-mixte.md). Créer l'OU `Lab`, les comptes et le dossier de test ; appliquer AGDLP pour créer le groupe de domaine local, puis créer et sécuriser le partage en suivant les [fiches du parcours](../readme.md).
5. **Graphique** : dans les consoles AD, DNS et DHCP, contrôler respectivement l'ordinateur joint, les enregistrements et le bail du client.

## Validation et retour arrière

Sur le client, vérifier `ipconfig /all`, la découverte du contrôleur, une connexion utilisateur et les droits SMB/NTFS d'un compte autorisé puis non autorisé. Documenter les résultats et les sauvegardes ; ne retirer que les objets du laboratoire après contrôle des dépendances.

## Référence

[Microsoft — Installation AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
