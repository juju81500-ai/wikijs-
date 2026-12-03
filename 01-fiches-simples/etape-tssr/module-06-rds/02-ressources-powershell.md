# TSSR — Configurer les ressources locales RDS : PowerShell

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / expérience utilisateur
- **Tags** : `tssr`, `windows-server`, `rds`, `redirection`, `powershell`

## Objectif et variables

Autoriser uniquement la redirection du presse-papiers et désactiver les imprimantes sur la collection `Lab-RDS`. Adapter le broker et le nom de collection ; noter la configuration avant modification.

```powershell
$Broker = "RDS01.ad.example.com"
$Collection = "Lab-RDS"
```
👉 Explication : la modification de la liste de redirections remplace les options actuellement autorisées de ce paramètre.

## Étapes

```powershell
Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client
Set-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -ClientDeviceRedirectionOptions Clipboard -ClientPrinterRedirected $false
```
👉 Explication : seul `Clipboard` est autorisé dans les options de périphériques ; les lecteurs ne sont donc pas inclus. Les GPO et le client peuvent restreindre davantage.

## Validation et retour arrière

```powershell
Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client
```
👉 Explication : vérifier la configuration et tester une nouvelle session autorisée. Réappliquer les options précédemment relevées en cas de retour arrière.

## Référence

[Microsoft — Set-RDSessionCollectionConfiguration](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
