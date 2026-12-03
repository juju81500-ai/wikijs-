# TSSR — Gérer les points de contrôle Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire
- **Catégorie** : virtualisation / points de contrôle
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `checkpoint`, `powershell`

## Objectif et variables

Créer puis supprimer un point de contrôle de `VM-Lab` nommé `Avant-test`. Adapter les variables et vérifier que le nom est unique pour cette VM. Un point de contrôle ne remplace pas une sauvegarde.

Adapter les variables dans les blocs. Vérifier espace disque et cohérence applicative avant l'opération.

## Étapes

```powershell
& {
    $VM = "VM-Lab"
    $Point = "Avant-test"

    $Existants = @(Get-VMSnapshot -VMName $VM -ErrorAction Stop | Where-Object { $_.Name -eq $Point })
    if ($Existants.Count -ne 0) { throw "Un point porte déjà ce nom ; choisir un nom unique." }
    Checkpoint-VM -Name $VM -SnapshotName $Point -ErrorAction Stop
}
```
👉 Créer le point, puis exécuter le bloc de vérification ci-dessous. Après le test seulement, le supprimer sans rétablir l'état antérieur :

```powershell
$VM = "VM-Lab"
$Point = "Avant-test"
Get-VMSnapshot -VMName $VM -Name $Point | Remove-VMSnapshot
```
👉 Explication : la suppression déclenche une fusion ; attendre sa fin.

## Validation et retour arrière

Copier séparément sur l'hôte, après la création :

```powershell
& {
    $VM = "VM-Lab"
    $Point = "Avant-test"

    $Points = @(Get-VMSnapshot -VMName $VM -ErrorAction Stop | Where-Object { $_.Name -eq $Point })
    $Points | Format-Table VMName, Name, CreationTime
    if ($Points.Count -eq 1) {
        Write-Host "OK : un point de contrôle de ce nom existe."
    } else {
        Write-Warning "Point absent ou nom non unique."
    }
}
```

Le contrôle ne démontre pas qu'une restauration fonctionnerait. Après suppression, vérifier les points restants, l'état de la VM, la fin de la fusion et l'espace disponible. Restaurer un point est une autre opération qui peut supprimer les changements ultérieurs ; ne l'effectuer qu'après décision et sauvegarde.

## Référence

[Microsoft — Checkpoint-VM](https://learn.microsoft.com/en-us/powershell/module/hyper-v/checkpoint-vm?view=windowsserver2025-ps)
