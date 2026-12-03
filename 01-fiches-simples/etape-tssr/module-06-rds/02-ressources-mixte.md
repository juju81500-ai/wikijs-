# TSSR — Configurer les ressources locales RDS : mixte

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / expérience utilisateur
- **Tags** : `tssr`, `windows-server`, `rds`, `redirection`, `mixte`

## Objectif et variables

Dans `Lab-RDS`, autoriser seulement le presse-papiers et désactiver la redirection des imprimantes et lecteurs. Adapter le broker et la collection ; noter les paramètres initiaux.

## Étapes

1. **PowerShell** :

   ```powershell
   $Broker = "RDS01.ad.example.com"
   $Collection = "Lab-RDS"
   Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client
   Set-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -ClientDeviceRedirectionOptions Clipboard -ClientPrinterRedirected $false
   ```
   👉 Explication : la liste de redirections est remplacée par `Clipboard` ; les lecteurs ne sont pas inclus.

2. **Graphique** : **Gestionnaire de serveur → Services Bureau à distance → Collections → Lab-RDS → Propriétés → Tâches → Modifier les propriétés → Paramètres du client**. Vérifier les cases presse-papiers, lecteurs et imprimantes.
3. Ouvrir une nouvelle session autorisée et tester le comportement réel.

## Validation et retour arrière

Vérifier également les restrictions du client et les GPO appliquées. Restaurer les paramètres relevés avant modification si nécessaire.

## Référence

[Microsoft — Configuration de collection RDS](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
