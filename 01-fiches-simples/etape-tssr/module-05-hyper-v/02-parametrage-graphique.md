# TSSR — Paramétrer Hyper-V : graphique

- **Environnement** : Windows Server avec Hyper-V installé, laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `gui`

## Objectif et variables

Configurer les chemins par défaut des disques et configurations de VM sur `HV01`. Exemple : `D:\HyperV\VHD` et `D:\HyperV\VM`. Créer les dossiers sur un volume de laboratoire avec capacité et droits adaptés.

## Étapes

1. Ouvrir **Gestionnaire Hyper-V**, sélectionner `HV01`, puis **Actions → Paramètres Hyper-V**.
2. Dans **Disques durs virtuels**, saisir `D:\HyperV\VHD`.
3. Dans **Machines virtuelles**, saisir `D:\HyperV\VM`. Cliquer sur **Appliquer**, puis **OK**.
4. Rouvrir les paramètres pour vérifier les chemins.

## Validation et retour arrière

Créer ultérieurement une VM de test et vérifier ses chemins effectifs ; modifier les valeurs par défaut ne déplace pas les VM existantes. Revenir aux anciens chemins notés avant modification si nécessaire.

## Référence

[Microsoft — Set-VMHost](https://learn.microsoft.com/en-us/powershell/module/hyper-v/set-vmhost?view=windowsserver2025-ps)
