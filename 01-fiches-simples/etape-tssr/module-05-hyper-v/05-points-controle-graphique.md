# TSSR — Gérer les points de contrôle Hyper-V : graphique

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire
- **Catégorie** : virtualisation / points de contrôle
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `checkpoint`, `gui`

## Objectif et variables

Créer puis supprimer un point de contrôle de `VM-Lab` avant une modification de test. Un point de contrôle n'est pas une sauvegarde ; vérifier l'espace disque et la politique de cohérence applicative.

## Étapes

1. Dans **Gestionnaire Hyper-V**, sélectionner `VM-Lab`.
2. Dans **Actions**, cliquer sur **Point de contrôle**. Renommer le point `Avant-test` dans la liste des points de contrôle.
3. Vérifier sa présence et la réussite de l'opération.
4. Après le test et validation de la VM, clic droit sur `Avant-test` → **Supprimer le point de contrôle**. Ne pas choisir **Appliquer** si le but est de conserver l'état actuel.

## Validation et retour arrière

La suppression fusionne les données différentielles : attendre la fin de la fusion et vérifier l'état de la VM et l'espace disponible. Appliquer un point revient à un état antérieur et peut faire perdre les modifications ultérieures : décision et sauvegarde préalables indispensables.

## Référence

[Microsoft — Points de contrôle Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/manage/manage-hyper-v-checkpoints)
