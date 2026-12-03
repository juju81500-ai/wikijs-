# TSSR — Identifier les objets Active Directory : PowerShell

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025 avec module ActiveDirectory
- **Catégorie** : Active Directory / identification PowerShell
- **Tags** : `tssr`, `windows-server`, `active-directory`, `objets`, `powershell`

## Objectif et prérequis

Identifier `DC01`, puis rechercher des objets du [laboratoire](../readme.md#laboratoire-commun). Utiliser un compte autorisé à lire l'annuaire et adapter le nom du serveur et les DN.

`objectClass` indique le type d'objet ; `distinguishedName` (DN) son emplacement ; `objectGUID` son identifiant ; `objectSid` l'identifiant de sécurité des objets concernés. Le DN change après déplacement ou renommage, mais le GUID de l'objet reste identique.

## Étapes

1. Lire les attributs de l'ordinateur :

   ```powershell
   Import-Module ActiveDirectory
   Get-ADComputer -Identity "DC01" -Properties objectSid, whenCreated, dNSHostName |
     Select-Object Name, ObjectClass, DistinguishedName, ObjectGUID, objectSid, dNSHostName, whenCreated |
     Format-List
   ```
   👉 Explication : `-Properties` demande des attributs supplémentaires ; `Format-List` facilite leur lecture.

2. Rechercher le même objet par son DN :

   ```powershell
   Get-ADObject -Identity "CN=DC01,OU=Domain Controllers,DC=ad,DC=example,DC=com" -Properties objectSid, whenCreated |
     Format-List Name, ObjectClass, DistinguishedName, ObjectGUID, objectSid, whenCreated
   ```
   👉 Explication : le DN identifie le chemin de l'objet dans l'annuaire.

3. Compter les classes d'objets dans la partition du domaine :

   ```powershell
   Get-ADObject -Filter * -SearchBase "DC=ad,DC=example,DC=com" -SearchScope Subtree |
     Group-Object ObjectClass |
     Sort-Object Count -Descending |
     Select-Object Name, Count
   ```
   👉 Explication : sur un grand annuaire, limiter `-SearchBase` à une OU pertinente pour réduire la recherche.

## Validation et retour arrière

Comparer le nom, le DN et le GUID des deux premières requêtes : ils doivent désigner le même objet. Les commandes sont en lecture seule ; aucun retour arrière n'est nécessaire.

## Référence

[Microsoft — Get-ADObject](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adobject?view=windowsserver2025-ps)
