# TSSR — Diagnostiquer Hyper-V : mixte

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / diagnostic
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `diagnostic`, `mixte`

## Objectif et variables

Contrôler le service `vmms` sur `HV01`, puis le démarrer s'il est arrêté et si l'intervention est autorisée. Adapter le nom de l'hôte.

## Étapes

1. **PowerShell administrateur sur l'hôte** :

   ```powershell
   Get-Service -Name vmms
   Get-WinEvent -LogName "Microsoft-Windows-Hyper-V-VMMS-Admin" -MaxEvents 20 |
     Select-Object TimeCreated, Id, LevelDisplayName, Message
   ```
   👉 Explication : relever l'état du service et les erreurs avant intervention.

2. **Graphique** : dans **Outils → Services**, ouvrir **Gestion des machines virtuelles Hyper-V**. Si le service est arrêté, analyser la cause puis, si autorisé, choisir **Démarrer**.
3. Dans **Gestionnaire Hyper-V**, reconnecter l'hôte et vérifier la liste des VM.

## Validation et retour arrière

Le service doit être démarré et les erreurs examinées. Si le problème persiste, vérifier ressources et stockage ; ne pas supprimer les disques ou configurations des VM.

## Référence

[Microsoft — Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-overview)
