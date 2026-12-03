# TSSR — Configurer un suffixe UPN de forêt : mixte

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025 avec outils graphiques, laboratoire isolé
- **Catégorie** : Active Directory / configuration hybride
- **Tags** : `tssr`, `windows-server`, `active-directory`, `upn`, `mixte`

## Objectif et prérequis

Ajouter `identites.example.com` en PowerShell, puis vérifier sa disponibilité graphiquement. Utiliser un compte autorisé à modifier la forêt et adapter les valeurs au [laboratoire](../readme.md#laboratoire-commun). Le suffixe UPN ne renomme pas le domaine et ne crée pas de zone DNS.

## Étapes

1. **PowerShell** : vérifier les suffixes existants, puis ajouter le nouveau sans remplacer les autres.

   ```powershell
   Import-Module ActiveDirectory
   (Get-ADForest -Identity "ad.example.com").UPNSuffixes
   Set-ADForest -Identity "ad.example.com" -UPNSuffixes @{Add="identites.example.com"}
   ```
   👉 Explication : l'ajout ne modifie pas les comptes utilisateur existants.

2. **Graphique** : ouvrir **Gestionnaire de serveur → Outils → Domaines et approbations Active Directory**.
3. Clic droit sur **Domaines et approbations Active Directory** à la racine → **Propriétés**. Vérifier la présence du suffixe.
4. Dans **Utilisateurs et ordinateurs Active Directory**, ouvrir les propriétés d'un utilisateur de test existant → onglet **Compte**. Vérifier que le suffixe est proposé, puis cliquer sur **Annuler**.

## Validation et retour arrière

Le suffixe doit apparaître à la fois dans les propriétés de la forêt et dans la liste proposée pour un compte. Pour l'enlever, utiliser les propriétés de la forêt après avoir vérifié qu'aucun utilisateur ou application n'en dépend.

## Référence

[Microsoft — Set-ADForest](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adforest?view=windowsserver2025-ps)
