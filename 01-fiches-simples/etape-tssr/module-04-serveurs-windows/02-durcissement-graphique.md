# TSSR — Durcir Windows Server : graphique

- **Environnement** : Windows Server 2022 ou 2025, laboratoire
- **Catégorie** : sécurité / durcissement
- **Tags** : `tssr`, `windows-server`, `securite`, `durcissement`, `gui`

## Objectif et variables

Retirer la fonctionnalité SMB 1.0 de `FS01` si elle est installée et non nécessaire. Adapter le serveur. Avant modification, inventorier les dépendances, sauvegarder et prévoir un redémarrage ainsi qu'un accès de secours.

## Étapes

1. Dans **Gestionnaire de serveur → Gérer → Supprimer des rôles et fonctionnalités**, sélectionner `FS01`.
2. Dans **Fonctionnalités**, rechercher **Prise en charge du partage de fichiers SMB 1.0/CIFS**.
3. Si elle est installée et qu'aucune dépendance validée ne l'exige, décocher la fonctionnalité, poursuivre et confirmer.
4. Redémarrer à la fenêtre prévue si l'assistant le demande.

## Validation et retour arrière

Vérifier que SMB 1.0 n'est plus installé et tester les clients SMB modernes autorisés. En cas d'incompatibilité, restaurer temporairement la fonctionnalité selon la procédure approuvée, puis traiter la dépendance. Ce contrôle est une mesure parmi d'autres : appliquer aussi les correctifs, le moindre privilège, les pare-feu, l'audit et une baseline adaptée, après tests.

## Référence

[Microsoft — Détecter, activer et désactiver SMBv1](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
