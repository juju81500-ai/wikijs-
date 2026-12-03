# TSSR — Configurer une GPO : graphique

- **Environnement** : domaine AD DS, OU de postes de laboratoire, GPMC
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `gui`

## Objectif et variables

Créer `GPO-Lab-USB` et la lier à `OU=Postes,OU=Lab,DC=ad,DC=example,DC=com`, qui contient uniquement des ordinateurs de test. La stratégie bloque les stockages amovibles sur ces postes : prévoir un moyen d'accès alternatif et vérifier le périmètre avant application.

## Étapes

1. **Gestionnaire de serveur → Outils → Gestion de stratégie de groupe**. Développer forêt, domaine et OU de test **Postes**.
2. Clic droit sur l'OU → **Créer un objet GPO dans ce domaine, et le lier ici**. Nommer `GPO-Lab-USB`.
3. Clic droit sur la GPO → **Modifier**. Aller à **Configuration ordinateur → Stratégies → Modèles d'administration → Système → Accès au stockage amovible**.
4. Ouvrir **Toutes les classes de stockage amovible : refuser tout accès**, sélectionner **Activé** et appliquer.
5. Sur un poste de test dans l'OU, lancer `gpupdate /force` puis `gpresult /r` ; redémarrer si nécessaire et tester un support amovible de test.

## Validation et retour arrière

Vérifier que la GPO ordinateur est appliquée et que l'accès est refusé uniquement sur les postes prévus. Désactiver la liaison ou remettre le paramètre à **Non configuré**, puis actualiser la stratégie ; vérifier les autres GPO en conflit. Ne pas lier ce test à la racine du domaine.

## Référence

[Microsoft — Gestion des stratégies de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
