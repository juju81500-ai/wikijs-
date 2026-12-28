# Fiche_Simple_-_VM_TrueNAS_SCALE_25.10_Vie_Systeme_40_Configuration_Des_Sauvegardes

- **Environnement** : Serveur de stockage TrueNAS SCALE 25.10
- **OS / Version** : TrueNAS SCALE 25.10; étape 40 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `truenasscale2510`, `vie-du-systeme`, `cycle-de-vie`, `etape-40`

---

## Problème précis à résoudre

Sauvegarder les données et la configuration.

## 1. Hors-Production (Lab / Test / POC)

1. Snapshots périodiques : [[Glossary:GUI]] Protection des données > Tâches d'instantanés > Ajouter.
   ```bash
   sudo zfs snapshot POOL/DATASET@MANUEL
   sudo zfs list -t snapshot -r POOL/DATASET
   ```
   👉 Explication : crée et liste les snapshots ; la tâche automatique applique la rétention.

2. Réplication : GUI Protection des données > Tâches de réplication > Ajouter.
   ```bash
   sudo midclt call replication.query | python3 -m json.tool | head -30
   ```
   👉 Explication : envoie les snapshots vers un autre [[Glossary:NAS]] ([[Glossary:ZFS]] send/recv).

3. Configuration : GUI Système > Général > Gérer la configuration > Télécharger le fichier ; sélectionner l'export du secret seed.
   👉 Explication : stocker la configuration chiffrée hors du NAS. L'API `config.save` produit un fichier à télécharger via `core.download`, pas par un appel `midclt` seul ([API 25.10](https://api.truenas.com/v25.10.0/api_methods_config.save.html)).

## 2. Production — Contrôles

Règle 3-2-1 : trois copies, deux supports, une hors site.

## 3. Production — Sécurité

Chiffrer les sauvegardes et protéger les clés.

## Validation et retour arrière

- **Validation** : Une copie récente existe sur un autre système.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire TrueNAS SCALE 25.10](./sommaire-vie-du-systeme-truenas-scale-25-10.md)
- [Documentation officielle](https://www.truenas.com/docs/scale/)
