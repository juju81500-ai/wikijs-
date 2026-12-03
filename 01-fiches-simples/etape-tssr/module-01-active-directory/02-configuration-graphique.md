# TSSR — Configurer un suffixe UPN de forêt : graphique

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / configuration graphique
- **Tags** : `tssr`, `windows-server`, `active-directory`, `upn`, `gui`

## Objectif et prérequis

Ajouter le suffixe UPN `identites.example.com` à la forêt créée dans le [laboratoire](../readme.md#laboratoire-commun). Utiliser un compte autorisé à modifier la configuration de la forêt, par exemple membre des Administrateurs de l'entreprise.

Un suffixe UPN peut être proposé pour le nom d'ouverture de session, par exemple `prenom.nom@identites.example.com`. L'ajout ne renomme pas le domaine AD, ne crée pas de zone DNS et ne change aucun compte existant. En entreprise, utiliser un suffixe appartenant à l'organisation.

## Étapes

1. Ouvrir **Gestionnaire de serveur → Outils → Domaines et approbations Active Directory**.
2. Dans le volet gauche, clic droit sur **Domaines et approbations Active Directory**, à la racine de la console → **Propriétés**.
3. Dans **Suffixes UPN supplémentaires**, saisir `identites.example.com`, adapté au laboratoire.
4. Cliquer sur **Ajouter**, puis **OK**.
5. Rouvrir les propriétés et vérifier que le suffixe figure dans la liste.

## Validation et retour arrière

Dans **Utilisateurs et ordinateurs Active Directory**, ouvrir les propriétés d'un utilisateur de test existant, onglet **Compte** ; vérifier que le suffixe est proposé dans la liste du nom d'ouverture de session. Cliquer sur **Annuler** sans modifier le compte.

Pour revenir en arrière, supprimer le suffixe dans les propriétés de **Domaines et approbations Active Directory** après avoir vérifié qu'aucun utilisateur ou application n'en dépend.

## Référence

[Microsoft — Set-ADForest](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adforest?view=windowsserver2025-ps)
