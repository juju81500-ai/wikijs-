# TSSR — Mettre à jour des utilisateurs AD : graphique

- **Environnement** : domaine AD DS, deux comptes de test existants
- **Catégorie** : automatisation / données AD
- **Tags** : `tssr`, `windows-server`, `active-directory`, `automatisation`, `gui`

## Objectif et variables

Définir le service **Comptabilité** pour les comptes de test `test.compta1` et `test.compta2` dans l'OU `Lab`. Adapter les comptes et utiliser un administrateur délégué. Cette fiche effectue manuellement l'action automatisée des deux autres variantes.

## Étapes

1. Dans **Utilisateurs et ordinateurs Active Directory → Lab**, rechercher `test.compta1`.
2. Ouvrir **Propriétés → Organisation**, noter la valeur actuelle de **Service**, puis saisir `Comptabilité` et appliquer.
3. Répéter pour `test.compta2`.
4. Rouvrir les propriétés des deux comptes et vérifier le champ.

## Validation et retour arrière

Seuls les deux comptes choisis doivent avoir été modifiés. Pour revenir en arrière, restaurer leurs valeurs précédentes dans **Organisation → Service**.

## Référence

[Microsoft — Set-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2025-ps)
