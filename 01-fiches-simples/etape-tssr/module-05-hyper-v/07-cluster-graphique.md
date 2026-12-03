# TSSR — Créer un cluster Hyper-V : graphique

- **Environnement** : deux hôtes Windows Server Hyper-V membres du domaine, laboratoire isolé
- **Catégorie** : virtualisation / haute disponibilité
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `cluster`, `gui`

## Objectif et variables

Créer le cluster de test `CLHV` avec `HV01` et `HV02`, adresse `192.0.2.50`, à adapter. Prévoir DNS/AD, droits de création d'objet ordinateur, réseau compatible, stockage partagé compatible si nécessaire, sauvegardes et témoin de quorum. Les tests de validation du stockage peuvent être perturbateurs : utiliser des disques de test.

## Étapes

1. Sur les deux hôtes, installer **Clustering avec basculement** via **Ajouter des rôles et fonctionnalités → Fonctionnalités** ; Hyper-V est déjà installé.
2. Dans **Gestionnaire de serveur → Outils → Gestionnaire du cluster de basculement**, choisir **Valider la configuration**. Ajouter `HV01` et `HV02`, exécuter les tests adaptés au laboratoire et lire le rapport ; résoudre les erreurs avant de continuer.
3. Choisir **Créer un cluster**, ajouter les deux nœuds, saisir `CLHV` et l'adresse disponible du cluster. Ne pas ajouter automatiquement des disques non prévus pour ce cluster.
4. Dans **Autres actions → Configurer les paramètres de quorum du cluster**, configurer le témoin adapté au laboratoire selon l'architecture choisie.

## Validation et retour arrière

Vérifier l'état des nœuds, du nom et du quorum, puis tester une VM de test hautement disponible selon une procédure dédiée. Le cluster vide ne rend pas les VM automatiquement hautement disponibles. Une suppression du cluster doit être planifiée et ne doit pas supprimer le stockage de production.

## Référence

[Microsoft — Valider un cluster de basculement](https://learn.microsoft.com/en-us/troubleshoot/windows-server/high-availability/validate-hardware-failover-cluster)
