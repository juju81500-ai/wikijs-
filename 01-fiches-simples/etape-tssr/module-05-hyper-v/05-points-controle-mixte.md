# TSSR — Gérer les points de contrôle Hyper-V : mixte

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire
- **Catégorie** : virtualisation / points de contrôle
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `checkpoint`, `mixte`

## Objectif et variables

Créer puis supprimer `Avant-test` sur `VM-Lab`. Adapter les noms, vérifier l'espace et la cohérence applicative. Un point de contrôle n'est pas une sauvegarde.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $VM = "VM-Lab"
   $Point = "Avant-test"
   Checkpoint-VM -Name $VM -SnapshotName $Point
   Get-VMSnapshot -VMName $VM -Name $Point
   ```
   👉 Explication : vérifier que le nom du point est unique et que la création réussit.

2. **Graphique** : dans **Gestionnaire Hyper-V → VM-Lab → Points de contrôle**, vérifier `Avant-test`. Après le test, clic droit sur ce point → **Supprimer le point de contrôle**, sans choisir **Appliquer**.

## Validation et retour arrière

Attendre la fusion, vérifier la VM et l'espace disque. Appliquer un point restaure un état antérieur et peut perdre les modifications ultérieures ; le décider séparément après sauvegarde.

## Référence

[Microsoft — Points de contrôle Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/manage/manage-hyper-v-checkpoints)
