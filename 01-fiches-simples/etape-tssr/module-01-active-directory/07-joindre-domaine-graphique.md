# TSSR — Joindre un poste au domaine AD : graphique

- **Environnement** : client Windows compatible et domaine AD DS, laboratoire
- **Catégorie** : Active Directory / postes
- **Tags** : `tssr`, `windows`, `active-directory`, `domaine`, `gui`

## Objectif et variables

Joindre `CLIENT01` au domaine `ad.example.com`. Adapter les noms. Utiliser une édition Windows permettant la jonction au domaine, le DNS AD, une heure synchronisée et un compte autorisé à joindre un poste. Prévoir un administrateur local et un redémarrage.

## Étapes

1. Sur le poste, vérifier l'adresse DNS et la résolution du domaine ; dans `ipconfig /all`, contrôler que le DNS est celui du laboratoire.
2. Ouvrir **Paramètres → Système → Informations système → Domaine ou groupe de travail** ; dans les propriétés système, cliquer sur **Modifier**.
3. Sélectionner **Domaine**, saisir `ad.example.com`, puis les identifiants du compte autorisé à joindre le poste.
4. Après le message de bienvenue, redémarrer. Sur l'écran de connexion, choisir **Autre utilisateur** et se connecter avec un compte du domaine.
5. Dans **Utilisateurs et ordinateurs Active Directory**, vérifier l'objet ordinateur ; le placer dans l'OU de postes prévue selon la politique.

## Validation et retour arrière

Vérifier la connexion, la découverte du contrôleur et les stratégies appliquées. Pour retirer un poste de test, se connecter avec un administrateur local disponible, rejoindre un groupe de travail puis redémarrer ; traiter séparément l'objet ordinateur dans AD.

## Référence

[Microsoft — Add-Computer](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer?view=powershell-5.1)
