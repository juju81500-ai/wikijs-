# TSSR — Déployer une application virtuelle App-V : PowerShell

- **Environnement** : poste Windows compatible avec client App-V, laboratoire
- **Catégorie** : applications / virtualisation
- **Tags** : `tssr`, `windows`, `app-v`, `application`, `powershell`

## Objectif et variables

Ajouter puis publier localement un paquet App-V de test pour l'utilisateur courant. Le client App-V est installé et activé ; le paquet a été séquencé et validé, et son partage est accessible. Cette méthode autonome ne crée pas d'autorisation dans un serveur App-V central. Vérifier licences et cycle de vie.

```powershell
$Paquet = "\\FS01\appv\LabApp.appv"
```
👉 Explication : adapter le chemin à un paquet de test approuvé. App-V virtualise le paquet ; RemoteApp exécute une application dans une session RDS.

## Étapes

Dans une session PowerShell autorisée, sous l'identité de l'utilisateur de test :

```powershell
Get-AppvClientPackage
$Application = Add-AppvClientPackage -Path $Paquet
$Application | Publish-AppvClientPackage
```
👉 Explication : l'ajout et la publication locale sont distincts. Selon les stratégies, la publication peut exiger une élévation ou une méthode de déploiement administrée.

## Validation et retour arrière

```powershell
Get-AppvClientPackage | Select-Object Name, Version, IsPublishedToUser
Get-AppvClientApplication
```
👉 Explication : vérifier le paquet puis lancer son raccourci. Retirer la publication et le paquet de test uniquement après identification précise de sa version et vérification des dépendances ; ne pas retirer des paquets gérés par l'entreprise.

## Référence

[Microsoft — Gestion locale des paquets App-V](https://learn.microsoft.com/en-us/microsoft-desktop-optimization-pack/app-v/appv-manage-appv-packages-running-on-a-stand-alone-computer-with-powershell)
