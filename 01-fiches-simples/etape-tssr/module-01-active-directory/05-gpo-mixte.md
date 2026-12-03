# TSSR — Configurer une GPO : mixte

- **Environnement** : domaine AD DS, OU de postes de laboratoire, GPMC et module GroupPolicy
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `mixte`

## Objectif et variables

Bloquer les stockages amovibles sur les ordinateurs de l'OU de test `Postes`, sous `Lab`. Vérifier le périmètre et prévoir un accès alternatif avant application.

## Étapes

1. **PowerShell** :

   ```powershell
   $Gpo = "GPO-Lab-USB"
   $OU = "OU=Postes,OU=Lab,DC=ad,DC=example,DC=com"
   $Cle = "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices"
   New-GPO -Name $Gpo
   Set-GPRegistryValue -Name $Gpo -Key $Cle -ValueName "Deny_All" -Type DWord -Value 1
   New-GPLink -Name $Gpo -Target $OU
   ```
   👉 Explication : adapter le DN et limiter l'OU aux ordinateurs de laboratoire.

2. **Graphique** : dans **Gestion de stratégie de groupe**, vérifier la liaison à l'OU et le paramètre **Configuration ordinateur → Stratégies → Modèles d'administration → Système → Accès au stockage amovible → Toutes les classes de stockage amovible : refuser tout accès**.
3. Sur un poste ciblé, lancer `gpupdate /force` et `gpresult /r`, puis tester un support de laboratoire après redémarrage si nécessaire.

## Validation et retour arrière

Vérifier application et refus sur les seuls postes prévus. Désactiver la liaison ou remettre le paramètre à **Non configuré**, puis actualiser et vérifier les autres GPO si un retour arrière est nécessaire.

## Référence

[Microsoft — Set-GPRegistryValue](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/set-gpregistryvalue?view=windowsserver2025-ps)
