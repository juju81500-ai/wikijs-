# TSSR — Paramétrer un utilisateur et un groupe : graphique

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / comptes
- **Tags** : `tssr`, `windows-server`, `active-directory`, `utilisateur`, `groupe`, `gui`

## Objectif et variables

Créer un groupe global de sécurité `GG_Compta` et un utilisateur `test.compta`, puis ajouter ce compte au groupe. Utiliser une OU de test existante `OU=Lab,DC=ad,DC=example,DC=com` et un administrateur délégué ; adapter les noms au laboratoire.

## Étapes

1. **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**. Ouvrir le domaine puis l'OU **Lab**.
2. Clic droit sur l'OU → **Nouveau → Groupe**. Nom `GG_Compta`, étendue **Globale**, type **Sécurité** ; valider.
3. Clic droit sur l'OU → **Nouveau → Utilisateur**. Saisir le nom et le nom de connexion `test.compta`, choisir le suffixe voulu.
4. Saisir un mot de passe initial fort sans le consigner dans la fiche ; cocher **L'utilisateur doit changer le mot de passe à la prochaine ouverture de session**. Terminer l'assistant.
5. Ouvrir les propriétés de l'utilisateur → **Membre de → Ajouter**, rechercher `GG_Compta`, vérifier le nom et valider.

## Validation et retour arrière

Contrôler les propriétés du compte et les membres du groupe. Tester la connexion sur un poste de laboratoire, avec renouvellement du jeton de sécurité après changement de groupe. Pour revenir en arrière, supprimer les objets de test après contrôle de leurs dépendances ; ne pas supprimer un compte réel.

## Référence

[Microsoft — New-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2025-ps)
