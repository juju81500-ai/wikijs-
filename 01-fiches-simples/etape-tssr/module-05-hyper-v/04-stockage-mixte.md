# TSSR — Configurer le stockage Hyper-V : mixte

- **Environnement** : Windows Server avec Hyper-V, VM de laboratoire arrêtée
- **Catégorie** : virtualisation / stockage
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `vhdx`, `mixte`

## Objectif et variables

Créer un VHDX dynamique de 20 Gio, puis l'attacher à `VM-Lab` via l'interface. Adapter `D:\HyperV\VHD\Lab-Data.vhdx` et vérifier qu'il n'existe pas.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Disque = "D:\HyperV\VHD\Lab-Data.vhdx"
   New-VHD -Path $Disque -SizeBytes 20GB -Dynamic
   ```
   👉 Explication : vérifier auparavant l'espace et les droits sur le volume.

2. **Graphique** : dans **Gestionnaire Hyper-V → VM-Lab → Paramètres → Contrôleur SCSI → Disque dur → Ajouter**, sélectionner le disque virtuel existant et son chemin, puis appliquer.
3. Démarrer la VM ; initialiser et formater le disque dans l'invité selon son système.

## Validation et retour arrière

Vérifier le chemin dans la VM et la capacité dans l'invité. Après vérification des données, arrêter la VM et détacher le disque de test ; la suppression du fichier est une action séparée.

## Référence

[Microsoft — New-VHD](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vhd?view=windowsserver2025-ps)
