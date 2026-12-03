# TSSR — Configurer le stockage Hyper-V : graphique

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire arrêtée
- **Catégorie** : virtualisation / stockage
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `vhdx`, `gui`

## Objectif et variables

Créer et attacher un disque dynamique de 20 Gio à `VM-Lab`, dans `D:\HyperV\VHD\Lab-Data.vhdx`. Adapter noms et chemin ; vérifier que le fichier n'existe pas et que le volume dispose d'espace.

## Étapes

1. Dans **Gestionnaire Hyper-V → VM-Lab → Paramètres**, sélectionner **Contrôleur SCSI → Disque dur → Ajouter**.
2. Choisir **Nouveau**, format **VHDX**, type **À taille dynamique**, puis le nom et le chemin prévus.
3. Choisir une taille maximale de 20 Gio, terminer l'assistant et vérifier que le nouveau disque est sélectionné. Cliquer sur **Appliquer**.
4. Démarrer la VM et, dans son système invité, utiliser l'outil de gestion des disques approprié pour initialiser et formater le nouveau disque de test.

## Validation et retour arrière

Vérifier le chemin dans les paramètres de la VM et la capacité dans l'invité. Après sauvegarde et vérification qu'aucune donnée utile ne s'y trouve, arrêter la VM et détacher le disque de test ; supprimer le fichier uniquement si sa suppression est explicitement voulue.

## Référence

[Microsoft — New-VHD](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vhd?view=windowsserver2025-ps)
