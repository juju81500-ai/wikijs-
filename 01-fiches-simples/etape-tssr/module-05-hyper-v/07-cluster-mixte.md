# TSSR — Créer un cluster Hyper-V : mixte

- **Environnement** : deux hôtes Windows Server Hyper-V membres du domaine, laboratoire isolé
- **Catégorie** : virtualisation / haute disponibilité
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `cluster`, `mixte`

## Objectif et variables

Créer le cluster vide `CLHV` avec `HV01`, `HV02` et l'adresse `192.0.2.50`. Adapter les noms et l'adresse ; installer Hyper-V et **Clustering avec basculement** sur les deux nœuds, prévoir DNS/AD, droits, stockage de test et témoin.

## Étapes

1. **PowerShell** : valider les nœuds et lire le rapport.

   ```powershell
   $Noeuds = @("HV01.ad.example.com", "HV02.ad.example.com")
   Test-Cluster -Node $Noeuds
   ```
   👉 Explication : les tests de stockage peuvent être perturbateurs ; ne les lancer que sur des ressources de laboratoire prévues à cet effet.

2. **Graphique** : dans **Gestionnaire du cluster de basculement → Créer un cluster**, ajouter les deux nœuds, saisir `CLHV` et son adresse disponible. Ne pas ajouter les disques non prévus.
3. Configurer le témoin par **Autres actions → Configurer les paramètres de quorum du cluster**.

## Validation et retour arrière

Vérifier l'état des nœuds et du quorum. Tester une VM de laboratoire hautement disponible séparément : la création du cluster seul ne l'active pas. Toute suppression nécessite une procédure planifiée.

## Référence

[Microsoft — Valider un cluster de basculement](https://learn.microsoft.com/en-us/troubleshoot/windows-server/high-availability/validate-hardware-failover-cluster)
