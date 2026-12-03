# TSSR — Installer RDS : graphique

- **Environnement** : Windows Server 2022 ou 2025, domaine AD, laboratoire isolé
- **Catégorie** : bureau à distance / RDS
- **Tags** : `tssr`, `windows-server`, `rds`, `gui`

## Objectif et variables

Créer un déploiement RDS de test basé sur les sessions sur `RDS01.ad.example.com`, une collection `Lab-RDS` et l'accès pour le groupe existant `AD\GG_RDS_Lab`. Le serveur membre du domaine est joint au domaine, résolu par DNS et administrable ; utiliser un compte autorisé, prévoir certificat, sauvegarde et licences RDS/CAL adaptées. Ne pas installer ce laboratoire sur un contrôleur de domaine.

## Étapes

1. Dans **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**, choisir **Installation des services Bureau à distance**.
2. Choisir **Déploiement standard**, puis **Déploiement de bureaux basés sur une session**.
3. Sélectionner `RDS01` pour le broker, l'accès Web et l'hôte de session, confirmer les rôles et autoriser le redémarrage si nécessaire. Laisser l'assistant terminer.
4. Ouvrir **Gestionnaire de serveur → Services Bureau à distance → Vue d'ensemble** et vérifier le déploiement et les rôles installés.
5. Dans **Collections → Tâches → Créer une collection de sessions**, nommer la collection `Lab-RDS`, sélectionner `RDS01` et n'autoriser que le groupe `AD\GG_RDS_Lab`.
6. Pour la production, configurer séparément certificats, licences et éventuelle passerelle RDS selon l'architecture approuvée ; ne pas exposer directement le serveur sur Internet.

## Validation et retour arrière

Vérifier l'état de la collection de test et l'ouverture d'une session par un utilisateur autorisé. Documenter les redémarrages et licences ; pour retirer le déploiement, prévoir les connexions actives et sauvegardes avant désinstallation.

## Référence

[Microsoft — Déployer RDS](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-deploy-infrastructure)
