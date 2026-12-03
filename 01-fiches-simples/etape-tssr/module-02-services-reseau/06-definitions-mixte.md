# TSSR — Identifier DNS et l'annuaire : mixte

- **Environnement** : domaine AD DS et DNS Windows Server, laboratoire
- **Catégorie** : révision / DNS et annuaire
- **Tags** : `tssr`, `windows-server`, `dns`, `active-directory`, `mixte`

## Objectif et variables

Comparer les informations DNS et AD de `DC01.ad.example.com`, noms à adapter. DNS localise notamment adresses et services ; AD DS conserve les objets et attributs d'identité. Le DNS utilisé par AD permet de localiser les contrôleurs.

## Étapes

1. **PowerShell** :

   ```powershell
   $Domaine = "ad.example.com"
   $DNS = "DC01.ad.example.com"
   Resolve-DnsName -Server $DNS -Name $DNS -Type A
   Resolve-DnsName -Server $DNS -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
   ```
   👉 Explication : observer l'adresse et les enregistrements de localisation LDAP.

2. **Graphique** : dans **Outils → Utilisateurs et ordinateurs Active Directory → Domain Controllers**, ouvrir les propriétés de `DC01` et observer son emplacement. Dans **Outils → DNS**, comparer les enregistrements.

## Validation et retour arrière

Distinguer l'enregistrement DNS de l'objet ordinateur AD. Les requêtes sont en lecture seule ; une réponse DNS ne prouve pas seule le fonctionnement de l'authentification.

## Référence

[Microsoft — DNS dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
