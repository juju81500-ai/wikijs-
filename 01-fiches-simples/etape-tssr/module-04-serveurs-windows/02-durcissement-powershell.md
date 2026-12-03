# TSSR — Durcir Windows Server : PowerShell

- **Environnement** : Windows Server 2022 ou 2025, laboratoire
- **Catégorie** : sécurité / durcissement
- **Tags** : `tssr`, `windows-server`, `securite`, `durcissement`, `powershell`

## Objectif et variables

Retirer la fonctionnalité `FS-SMB1` de l'hôte local. Avant modification, inventorier les dépendances, sauvegarder et prévoir un redémarrage ainsi qu'un accès de secours. Ne pas désactiver SMBv2/SMBv3.

## Étapes

```powershell
Get-WindowsFeature FS-SMB1
Uninstall-WindowsFeature -Name FS-SMB1
```
👉 Explication : retirer SMB 1.0 uniquement si aucune dépendance validée ne l'exige ; vérifier le résultat et redémarrer à la fenêtre prévue si demandé.

## Validation et retour arrière

```powershell
Get-WindowsFeature FS-SMB1
Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol, EnableSMB2Protocol
```
👉 Explication : vérifier le rôle et tester les clients SMB modernes. Si nécessaire, restaurer temporairement avec `Install-WindowsFeature FS-SMB1`, puis redémarrer selon le résultat et traiter la dépendance. Appliquer également correctifs, moindre privilège, pare-feu et audit selon une baseline testée.

## Référence

[Microsoft — Détecter, activer et désactiver SMBv1](https://learn.microsoft.com/en-us/windows-server/storage/file-server/troubleshoot/detect-enable-and-disable-smbv1-v2-v3)
