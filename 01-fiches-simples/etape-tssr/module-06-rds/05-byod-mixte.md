# TSSR — Limiter les redirections RDS en BYOD : mixte

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : accès distant / BYOD
- **Tags** : `tssr`, `windows-server`, `rds`, `byod`, `mixte`

## Objectif et variables

Désactiver les redirections de périphériques et d'imprimantes dans `Lab-BYOD`, collection limitée aux utilisateurs de test autorisés. Ce contrôle ne remplace ni MFA ni la gestion de conformité du terminal personnel.

## Étapes

1. **PowerShell** :

   ```powershell
   $Broker = "RDS01.ad.example.com"
   $Collection = "Lab-BYOD"
   Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client
   Set-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -ClientDeviceRedirectionOptions None -ClientPrinterRedirected $false
   ```
   👉 Explication : noter la configuration précédente, puis désactiver les redirections.

2. **Graphique** : dans **Services Bureau à distance → Collections → Lab-BYOD → Propriétés → Tâches → Modifier les propriétés → Paramètres du client**, vérifier les cases de redirection.
3. Tester une nouvelle session depuis un appareil autorisé : lecteurs, presse-papiers et imprimantes ne doivent pas être redirigés.

## Validation et retour arrière

Vérifier également les GPO, l'accès sécurisé et les contrôles de conformité de l'organisation. Restaurer les paramètres relevés avant modification si nécessaire.

## Référence

[Microsoft — Configuration de collection RDS](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
