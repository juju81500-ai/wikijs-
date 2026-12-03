# TSSR — Configurer une GPO : graphique

- **Environnement** : domaine AD DS, OU de postes de laboratoire, GPMC
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `gui`

## Objectif et variables

Une **GPO** (stratégie de groupe) est un ensemble de paramètres Windows administrés depuis le domaine. Pour qu'elle agisse, on la **lie** notamment à une unité d'organisation (OU). Les paramètres de **configuration ordinateur** concernent les ordinateurs de l'OU et de ses sous-OU, selon le filtrage et les règles d'héritage ; ceux de **configuration utilisateur** concernent les utilisateurs.

Exemple : créer `GPO-Lab-USB` et la lier à `OU=Postes,OU=Lab,DC=ad,DC=example,DC=com`. Cette stratégie interdit tous les stockages amovibles concernés, pas seulement les clés USB. Elle peut aussi bloquer d'autres supports ou des redirections : utiliser uniquement un laboratoire isolé, sans données importantes, et prévoir un autre moyen d'accès.

Adapter le domaine `ad.example.com` à ton laboratoire. Il faut un contrôleur de domaine fonctionnel avec DNS, un compte autorisé à créer et lier une GPO, la console **Gestion de stratégie de groupe**, et un poste Windows de test déjà joint au domaine.

### Préparer le poste de test

1. Sur le serveur, ouvrir **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**.
2. Dans le domaine, créer l'OU `Lab` si nécessaire : clic droit sur le domaine → **Nouveau → Unité d'organisation**. Dans `Lab`, créer de la même façon l'OU `Postes`.
3. Retrouver l'objet ordinateur du poste de test, par exemple dans **Computers** ; clic droit → **Déplacer** → choisir **Lab → Postes**. Ne déplacer aucun poste de production.
4. Vérifier que `Postes` et ses éventuelles sous-OU ne contiennent que des ordinateurs de test. L'OU [créée dans la fiche précédente](04-ou-graphique.md) ne crée pas automatiquement la sous-OU `Postes`.

## Étapes

1. **Gestionnaire de serveur → Outils → Gestion de stratégie de groupe**. Développer forêt, domaine et OU de test **Postes**.
2. Clic droit sur l'OU → **Créer un objet GPO dans ce domaine, et le lier ici**. Nommer `GPO-Lab-USB`.
3. Clic droit sur la GPO → **Modifier**. Aller à **Configuration ordinateur → Stratégies → Modèles d'administration → Système → Accès au stockage amovible**.
4. Ouvrir **Toutes les classes de stockage amovible : refuser tout accès**, sélectionner **Activé** et appliquer.
5. Sur le **poste de test**, ouvrir une invite de commandes **en administrateur**, exécuter `gpupdate /force`, puis `gpresult /r /scope computer`. Dans les objets de stratégie appliqués, rechercher `GPO-Lab-USB`. Redémarrer si nécessaire et tester un support amovible sans données importantes.

## Validation et retour arrière

Si la GPO n'apparaît pas, vérifier l'OU de l'**ordinateur**, la liaison activée, le filtrage de sécurité, la connectivité DNS et la réplication. Vérifier aussi les autres GPO en conflit. Ne pas lier ce test à la racine du domaine.

Pour revenir en arrière : dans **Gestion de stratégie de groupe**, sélectionner l'OU `Postes`, clic droit sur la liaison `GPO-Lab-USB` → décocher **Liaison activée**. Sur le poste, exécuter `gpupdate /force`, redémarrer si nécessaire et retester le support. La désactivation de cette liaison ne supprime pas la GPO ni les autres stratégies ; une autre GPO peut maintenir le blocage.

## Référence

[Microsoft — Gestion des stratégies de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
