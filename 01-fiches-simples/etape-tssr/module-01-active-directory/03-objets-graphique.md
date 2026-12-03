# TSSR — Identifier les objets Active Directory : graphique

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025 avec outils graphiques
- **Catégorie** : Active Directory / identification des objets
- **Tags** : `tssr`, `windows-server`, `active-directory`, `objets`, `gui`

## Objectif et prérequis

Identifier le contrôleur `DC01` et ses attributs dans le [laboratoire](../readme.md#laboratoire-commun). Utiliser un compte autorisé à lire l'annuaire.

Un objet AD peut représenter un utilisateur, un ordinateur, un groupe ou une unité organisationnelle. `objectClass` indique son type ; `distinguishedName` (DN) son chemin ; `objectGUID` son identifiant ; `objectSid` l'identifiant de sécurité des objets concernés. Le DN change lors d'un déplacement ou d'un renommage, contrairement au GUID de cet objet.

Exemple : `CN=DC01,OU=Domain Controllers,DC=ad,DC=example,DC=com`. `CN` est le nom commun, `OU` l'unité organisationnelle et `DC` un composant du domaine.

## Étapes

1. Ouvrir **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**.
2. Dans **Affichage**, cocher **Fonctionnalités avancées**.
3. Développer `ad.example.com`, puis sélectionner **Domain Controllers**.
4. Clic droit sur `DC01` → **Propriétés → Éditeur d'attributs**.
5. Repérer `distinguishedName`, `objectClass`, `objectGUID`, `objectSid` et `dNSHostName`.
6. Fermer avec **Annuler** sans modifier les attributs.
7. Explorer les conteneurs et OU du domaine ; comparer les propriétés d'un utilisateur, d'un groupe et d'un ordinateur.

## Validation et retour arrière

Vérifier que le DN de `DC01` indique bien son emplacement et le domaine attendu. Cette fiche est en lecture seule : ne pas modifier directement un attribut sans connaître ses effets.

## Référence

[Microsoft — Get-ADObject et propriétés des objets](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adobject?view=windowsserver2025-ps)
