# TSSR — Installer RDS : mixte

- **Environnement** : Windows Server 2022 ou 2025, domaine AD, laboratoire isolé
- **Catégorie** : bureau à distance / RDS
- **Tags** : `tssr`, `windows-server`, `rds`, `mixte`

## Objectif et variables

Créer un déploiement de sessions sur `RDS01.ad.example.com`. Serveur membre du domaine, DNS, droits administrateur et groupe `AD\GG_RDS_Lab` requis ; prévoir certificats et licences/CAL adaptées. Ne pas utiliser un contrôleur de domaine.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Serveur = "RDS01.ad.example.com"
   $Collection = "Lab-RDS"
   $Groupe = "AD\GG_RDS_Lab"
   Import-Module RemoteDesktop
   New-RDSessionDeployment -ConnectionBroker $Serveur -WebAccessServer $Serveur -SessionHost $Serveur
   New-RDSessionCollection -CollectionName $Collection -SessionHost $Serveur -ConnectionBroker $Serveur
   Set-RDSessionCollectionConfiguration -CollectionName $Collection -ConnectionBroker $Serveur -UserGroup $Groupe
   ```
   👉 Explication : reprendre après tout redémarrage demandé ; la collection est limitée au groupe de test.

2. **Graphique** : dans **Gestionnaire de serveur → Services Bureau à distance → Vue d'ensemble**, vérifier les rôles. Dans **Collections → Lab-RDS**, contrôler le groupe autorisé.
3. Configurer certificats, licences et accès sécurisé avant tout usage réel ; ne pas exposer RDS directement sur Internet.

## Validation et retour arrière

Tester une session avec le groupe autorisé. Documenter les redémarrages et licences ; planifier le retrait en tenant compte des sessions et des sauvegardes.

## Référence

[Microsoft — New-RDSessionDeployment](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/new-rdsessiondeployment?view=windowsserver2025-ps)
