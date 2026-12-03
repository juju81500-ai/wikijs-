# TSSR — Configurer une GPO : PowerShell

- **Environnement** : domaine AD DS, OU de postes de laboratoire, module GroupPolicy
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `powershell`

## Objectif et variables

Créer une GPO qui bloque les stockages amovibles sur les seuls postes de l'OU de test. Prévoir un moyen d'accès alternatif et vérifier le périmètre avant application.

```powershell
$Gpo = "GPO-Lab-USB"
$OU = "OU=Postes,OU=Lab,DC=ad,DC=example,DC=com"
$Cle = "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices"
```
👉 Explication : adapter le DN et vérifier que l'OU contient uniquement les ordinateurs de test.

## Étapes

```powershell
Import-Module GroupPolicy
New-GPO -Name $Gpo
Set-GPRegistryValue -Name $Gpo -Key $Cle -ValueName "Deny_All" -Type DWord -Value 1
New-GPLink -Name $Gpo -Target $OU
```
👉 Explication : créer la stratégie, définir le paramètre ordinateur puis la lier à l'OU. Sur un poste de test, lancer `gpupdate /force` puis `gpresult /r`.

## Validation et retour arrière

```powershell
Get-GPOReport -Name $Gpo -ReportType Html -Path "C:\Lab\gpo.html"
Get-GPInheritance -Target $OU
```
👉 Explication : le dossier `C:\Lab` doit exister ; examiner le rapport et tester le refus sur le poste, après redémarrage si nécessaire. Pour annuler, désactiver la liaison ou retirer le paramètre puis actualiser la stratégie ; vérifier les autres GPO.

## Référence

[Microsoft — Set-GPRegistryValue](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/set-gpregistryvalue?view=windowsserver2025-ps)
