# TSSR — Contrôler le service de déploiement des postes : PowerShell

- **Environnement** : serveur WDS existant et réseau de laboratoire isolé
- **Catégorie** : déploiement / maintenance
- **Tags** : `tssr`, `windows-server`, `wds`, `deploiement`, `powershell`

## Objectif et variables

Contrôler puis, si autorisé, démarrer le service WDS `WDSServer` sur l'hôte local. WDS doit déjà être installé et configuré. Windows 11 ne prend pas en charge un déploiement de bout en bout en mode WDS utilisant le `boot.wim` du média ; vérifier les possibilités d'images personnalisées dans la documentation.

## Étapes

```powershell
Get-Service -Name WDSServer
Get-WinEvent -LogName "Microsoft-Windows-Deployment-Services-Diagnostics/Admin" -MaxEvents 20 |
  Select-Object TimeCreated, Id, LevelDisplayName, Message
```
👉 Explication : relever l'état et les erreurs avant d'agir. Si le service est arrêté, après diagnostic et autorisation :

```powershell
Start-Service -Name WDSServer
Get-Service -Name WDSServer
```
👉 Explication : vérifier le démarrage ; ne pas modifier les images ni redémarrer d'autres services sans diagnostic.

## Validation et retour arrière

Tester le démarrage prévu avec un client de laboratoire sans écraser son disque. Une réponse PXE ou un service actif ne prouve pas la compatibilité d'un déploiement complet.

## Référence

[Microsoft — Compatibilité WDS et boot.wim](https://learn.microsoft.com/en-us/windows/deployment/wds-boot-support)
