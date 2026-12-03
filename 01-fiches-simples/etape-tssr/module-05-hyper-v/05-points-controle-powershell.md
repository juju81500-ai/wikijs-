# TSSR — Gérer les points de contrôle Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire
- **Catégorie** : virtualisation / points de contrôle
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `checkpoint`, `powershell`

## Objectif et variables

Créer puis supprimer un point de contrôle de `VM-Lab` nommé `Avant-test`. Adapter les variables et vérifier que le nom est unique pour cette VM. Un point de contrôle ne remplace pas une sauvegarde.

```powershell
$VM = "VM-Lab"
$Point = "Avant-test"
```
👉 Explication : vérifier espace disque et cohérence applicative avant l'opération.

## Étapes

```powershell
Checkpoint-VM -Name $VM -SnapshotName $Point
Get-VMSnapshot -VMName $VM -Name $Point
```
👉 Explication : créer puis vérifier le point. Après le test, le supprimer sans rétablir l'état antérieur :

```powershell
Get-VMSnapshot -VMName $VM -Name $Point | Remove-VMSnapshot
```
👉 Explication : la suppression déclenche une fusion ; attendre sa fin.

## Validation et retour arrière

Vérifier les points restants, l'état de la VM et l'espace disponible. Restaurer un point est une autre opération qui peut supprimer les changements ultérieurs ; ne l'effectuer qu'après décision et sauvegarde.

## Référence

[Microsoft — Checkpoint-VM](https://learn.microsoft.com/en-us/powershell/module/hyper-v/checkpoint-vm?view=windowsserver2025-ps)
