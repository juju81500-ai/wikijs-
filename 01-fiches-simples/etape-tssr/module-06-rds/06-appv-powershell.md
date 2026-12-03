# TSSR — Déployer une application virtuelle App-V : PowerShell

- **Environnement** : poste Windows compatible avec client App-V, laboratoire
- **Catégorie** : applications / virtualisation
- **Tags** : `tssr`, `windows`, `app-v`, `application`, `powershell`

## Objectif et variables

Ajouter puis publier localement un paquet App-V de test pour l'utilisateur courant. Le client App-V est installé et activé ; le paquet a été séquencé et validé, et son partage est accessible. Cette méthode autonome ne crée pas d'autorisation dans un serveur App-V central. Vérifier licences et cycle de vie.

Adapter les variables à un paquet de test approuvé. App-V virtualise le paquet ; RemoteApp exécute une application dans une session RDS.

## Étapes

Dans une session PowerShell autorisée, sous l'identité de l'utilisateur de test :

```powershell
& {
    $Paquet = "\\FS01\appv\LabApp.appv"

    Get-AppvClientPackage -ErrorAction Stop | Out-Host
    $Application = Add-AppvClientPackage -Path $Paquet -ErrorAction Stop
    $Application | Publish-AppvClientPackage -ErrorAction Stop
}
```
👉 L'ajout et la publication locale sont distincts. Selon les stratégies, la publication peut exiger une élévation ou une méthode de déploiement administrée. Si la publication échoue, l'ajout peut déjà avoir eu lieu.

## Validation et retour arrière

```powershell
& {
    $NomPaquet = "LabApp"

    $Paquets = @(Get-AppvClientPackage -Name $NomPaquet -ErrorAction Stop)
    $Paquets | Select-Object Name, Version, IsPublishedToUser | Format-Table
    if (@($Paquets | Where-Object { $_.IsPublishedToUser }).Count -gt 0) {
        Write-Host "OK : paquet publié pour l'utilisateur courant."
    } else {
        Write-Warning "Aucune version publiée pour cet utilisateur."
    }
    Get-AppvClientApplication -ErrorAction Stop | Format-Table
}
```
👉 Adapter `$NomPaquet` au nom réel, qui peut différer du nom du fichier, puis lancer son raccourci. Retirer la publication et le paquet de test uniquement après identification précise de sa version et vérification des dépendances ; ne pas retirer des paquets gérés par l'entreprise.

## Référence

[Microsoft — Gestion locale des paquets App-V](https://learn.microsoft.com/en-us/microsoft-desktop-optimization-pack/app-v/appv-manage-appv-packages-running-on-a-stand-alone-computer-with-powershell)
