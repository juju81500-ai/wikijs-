# TSSR — Identifier les objets Active Directory : mixte

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025 avec outils graphiques et module ActiveDirectory
- **Catégorie** : Active Directory / identification hybride
- **Tags** : `tssr`, `windows-server`, `active-directory`, `objets`, `mixte`

## Objectif et prérequis

Comparer les attributs de `DC01` dans la console graphique et en PowerShell. Utiliser un compte autorisé à lire l'annuaire et adapter les valeurs du [laboratoire](../readme.md#laboratoire-commun).

Le DN décrit l'emplacement de l'objet et change après déplacement ou renommage. `objectGUID` identifie cet objet ; `objectSid` est l'identifiant de sécurité des objets concernés.

## Étapes

1. **Graphique** : ouvrir **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**.
2. Activer **Affichage → Fonctionnalités avancées**, puis ouvrir **Domain Controllers → DC01 → Propriétés → Éditeur d'attributs**.
3. Relever `distinguishedName` et `objectGUID`, puis fermer avec **Annuler**.
4. **PowerShell** : interroger le même objet.

   ```powershell
   Import-Module ActiveDirectory
   Get-ADComputer -Identity "DC01" -Properties objectSid |
     Format-List Name, DistinguishedName, ObjectGUID, objectSid
   ```
   👉 Explication : la commande affiche le chemin, le GUID et le SID du compte ordinateur.

## Validation et retour arrière

Vérifier que le DN et le GUID correspondent à ceux de la console. L'observation est en lecture seule : ne modifier aucun attribut dans l'éditeur.

## Référence

[Microsoft — Get-ADObject](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adobject?view=windowsserver2025-ps)
