# TSSR — Diagnostiquer Hyper-V : graphique

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / diagnostic
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `diagnostic`, `gui`

## Objectif et variables

Diagnostiquer un Gestionnaire Hyper-V qui ne peut pas gérer les VM sur `HV01`, puis démarrer le service de gestion s'il est arrêté et si cette action est autorisée. Adapter le nom de l'hôte.

## Étapes

1. Sur `HV01`, ouvrir **Gestionnaire de serveur → Outils → Services**. Rechercher **Gestion des machines virtuelles Hyper-V** et consulter son état.
2. Ouvrir **Observateur d'événements → Journaux des applications et des services → Microsoft → Windows → Hyper-V-VMMS → Admin**. Relever les erreurs récentes et leur contexte.
3. Si le service est arrêté, analyser la cause et confirmer que son démarrage est autorisé. Dans **Services**, clic droit sur le service → **Démarrer**.
4. Dans **Gestionnaire Hyper-V**, reconnecter l'hôte et vérifier l'affichage des VM.

## Validation et retour arrière

Le service doit être démarré et les erreurs examinées. Si le démarrage échoue, relever le message, vérifier stockage et ressources et traiter la cause ; ne pas supprimer les disques ou configurations des VM. Aucun arrêt de service de production n'est demandé.

## Référence

[Microsoft — Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-overview)
