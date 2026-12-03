# TSSR — Exploiter DNS : mixte

- **Environnement** : Windows Server 2022 ou 2025, DNS sur un contrôleur de domaine de laboratoire
- **Catégorie** : services réseau / DNS
- **Tags** : `tssr`, `windows-server`, `dns`, `mixte`

## Objectif et variables

Créer la zone AD `lab.ad.example.com` et l'hôte `srv-test` en PowerShell, puis contrôler le résultat dans DNS Manager. Adapter les variables et l'adresse à une machine réelle du [laboratoire](../readme.md#laboratoire-commun).

## Étapes

1. **PowerShell administrateur DNS** :

   ```powershell
   $DnsServer = "DC01.ad.example.com"
   $Zone = "lab.ad.example.com"
   $Nom = "srv-test"
   $Adresse = "192.0.2.20"
   Add-DnsServerPrimaryZone -ComputerName $DnsServer -Name $Zone -ReplicationScope Domain -DynamicUpdate Secure
   Add-DnsServerResourceRecordA -ComputerName $DnsServer -ZoneName $Zone -Name $Nom -IPv4Address $Adresse
   ```
   👉 Explication : zone intégrée à AD et enregistrement A sans PTR.

2. **Graphique** : **Gestionnaire de serveur → Outils → DNS → serveur → Zones de recherche directe → lab.ad.example.com**. Vérifier l'hôte, son adresse et les propriétés de réplication et de mises à jour de la zone.
3. Depuis un poste utilisant le DNS AD, interroger `srv-test.lab.ad.example.com` avec `nslookup`.

## Validation et retour arrière

La réponse doit correspondre à l'adresse choisie. Après vérification des dépendances, supprimer uniquement l'hôte puis la zone de test dans la console. Ne pas supprimer la zone du domaine AD.

## Référence

[Microsoft — DNS sur Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
