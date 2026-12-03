# TSSR — Créer une unité organisationnelle : graphique

- **Environnement** : domaine AD DS Windows Server, laboratoire
- **Catégorie** : Active Directory / organisation
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ou`, `gui`

## Objectif et variables

Créer l'OU de test `Lab` dans `ad.example.com`. Adapter le nom et disposer des droits délégués. Une OU organise des objets et peut recevoir des GPO ; elle ne remplace pas un groupe de sécurité.

## Étapes

1. **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**.
2. Clic droit sur le domaine `ad.example.com` → **Nouveau → Unité d'organisation**.
3. Nommer `Lab`, laisser cochée la protection contre la suppression accidentelle, puis valider.
4. Vérifier l'OU dans l'arborescence. Créer ensuite utilisateurs et groupes de test avec la [fiche dédiée](../module-02-services-reseau/05-comptes-groupes-graphique.md).

## Validation et retour arrière

Contrôler le nom, l'emplacement et la protection. Pour supprimer l'OU de test, vérifier au préalable son contenu et ses dépendances, retirer explicitement la protection si nécessaire, puis supprimer ; ne jamais supprimer une OU de production sans procédure approuvée.

## Référence

[Microsoft — New-ADOrganizationalUnit](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2025-ps)
