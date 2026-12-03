# TSSR — Déployer une application virtuelle App-V : mixte

- **Environnement** : poste Windows compatible avec client App-V, laboratoire
- **Catégorie** : applications / virtualisation
- **Tags** : `tssr`, `windows`, `app-v`, `application`, `mixte`

## Objectif et variables

Ajouter et publier localement `\\FS01\appv\LabApp.appv` pour l'utilisateur de test, puis lancer l'application graphiquement. Client App-V actif, paquet approuvé et partage accessible requis. Vérifier les licences et le cycle de vie. Cette méthode ne configure pas le serveur App-V central.

## Étapes

1. **PowerShell sous l'identité de test** :

   ```powershell
   $Paquet = "\\FS01\appv\LabApp.appv"
   $Application = Add-AppvClientPackage -Path $Paquet
   $Application | Publish-AppvClientPackage
   Get-AppvClientPackage | Select-Object Name, Version, IsPublishedToUser
   ```
   👉 Explication : adapter le chemin ; la publication peut être soumise à une stratégie exigeant un administrateur.

2. **Graphique** : dans le menu Démarrer du poste, rechercher puis lancer le raccourci de l'application de test. Vérifier son fonctionnement.

## Validation et retour arrière

Contrôler le paquet et la session utilisateur. En cas d'échec, examiner les droits du partage, les stratégies et les journaux App-V. Retirer uniquement le paquet de test après contrôle de sa version et de ses dépendances.

## Référence

[Microsoft — Gestion locale des paquets App-V](https://learn.microsoft.com/en-us/microsoft-desktop-optimization-pack/app-v/appv-manage-appv-packages-running-on-a-stand-alone-computer-with-powershell)
