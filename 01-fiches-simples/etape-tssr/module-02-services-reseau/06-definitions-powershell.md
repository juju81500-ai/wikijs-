# TSSR — Identifier DNS et l'annuaire : PowerShell

- **Environnement** : domaine AD DS et DNS Windows Server, laboratoire
- **Catégorie** : révision / DNS et annuaire
- **Tags** : `tssr`, `windows-server`, `dns`, `active-directory`, `powershell`

## Objectif et variables

Observer le domaine `ad.example.com` et le contrôleur `DC01`. Adapter les noms au laboratoire. DNS fournit notamment des enregistrements d'adresse et de service ; AD DS stocke des objets et attributs pour les identités, groupes et ordinateurs. AD utilise DNS pour localiser ses contrôleurs.

```powershell
$Domaine = "ad.example.com"
$DNS = "DC01.ad.example.com"
$DC = "DC01"
```
👉 Explication : le DNS interrogé doit héberger ou résoudre les enregistrements du domaine.

## Étapes

```powershell
Resolve-DnsName -Server $DNS -Name $DNS -Type A
Resolve-DnsName -Server $DNS -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
Get-ADComputer -Identity $DC | Select-Object Name, DistinguishedName, ObjectGUID
```
👉 Explication : comparer adresse DNS, localisation LDAP par SRV et objet ordinateur dans l'annuaire.

## Validation et retour arrière

Les réponses doivent correspondre à l'environnement. Les requêtes sont en lecture seule ; aucune modification à annuler. Un résultat DNS ne prouve pas à lui seul que l'authentification AD fonctionne.

## Référence

[Microsoft — DNS dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
