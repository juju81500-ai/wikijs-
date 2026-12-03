# TSSR — Contrôler le service de déploiement des postes : mixte

- **Environnement** : serveur WDS existant et réseau de laboratoire isolé
- **Catégorie** : déploiement / maintenance
- **Tags** : `tssr`, `windows-server`, `wds`, `deploiement`, `mixte`

## Objectif et variables

Contrôler le service WDS sur `WDS01`, puis le démarrer s'il est arrêté et si l'intervention est autorisée. Le serveur doit déjà être installé et configuré. Un déploiement Windows 11 de bout en bout avec le `boot.wim` d'installation en mode WDS n'est pas pris en charge.

## Étapes

1. **PowerShell administrateur sur WDS01** :

   ```powershell
   Get-Service -Name WDSServer
   Get-WinEvent -LogName "Microsoft-Windows-Deployment-Services-Diagnostics/Admin" -MaxEvents 20 |
     Select-Object TimeCreated, Id, LevelDisplayName, Message
   ```
   👉 Explication : examiner le service et les erreurs avant intervention.

2. **Graphique** : dans **Outils → Services**, démarrer le service seulement s'il est arrêté, après diagnostic et autorisation. Dans **Services de déploiement Windows**, examiner les images autorisées.
3. Tester le démarrage prévu avec un client de laboratoire, sans écraser son disque.

## Validation et retour arrière

Le service doit répondre sans erreur non traitée. La présence d'images ou une réponse PXE ne prouve pas qu'un déploiement complet soit compatible ; consulter la documentation avant toute utilisation.

## Référence

[Microsoft — Compatibilité WDS et boot.wim](https://learn.microsoft.com/en-us/windows/deployment/wds-boot-support)
