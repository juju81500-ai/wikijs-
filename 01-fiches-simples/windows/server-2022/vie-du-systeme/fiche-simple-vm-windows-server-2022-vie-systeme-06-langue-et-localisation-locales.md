# Fiche_Simple_-_VM_Windows_Server_2022_Vie_Systeme_06_Langue_Et_Localisation_Locales

- **Environnement** : Serveur Windows Server 2022
- **OS / Version** : Windows Server 2022; étape 06 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `windowsserver2022`, `vie-du-systeme`, `cycle-de-vie`, `etape-06`

---

## Problème précis à résoudre

Choisir la langue d'installation et les paramètres régionaux.

## 1. Hors-Production (Lab / Test / POC)

1. Pendant l'installation, choisir **Langue à installer : Français (France)**, **Format de l'heure et de la devise : Français (France)**. Après installation : **Paramètres > Heure et langue > Langue et région**.
   ```powershell
   Get-WinSystemLocale
   Get-WinUILanguageOverride
   Get-Culture
   ```
   👉 Explication : affiche les paramètres actuels.

2. Appliquer la culture et l'emplacement géographique français :
   ```powershell
   Set-Culture fr-FR
   Set-WinSystemLocale fr-FR
   Set-WinHomeLocation -GeoId 84
   Set-WinUserLanguageList fr-FR -Force
   ```
   👉 Explication : `GeoId 84` correspond à la France; la langue système prend effet après redémarrage.

3. Copier les paramètres vers l'écran d'accueil et les nouveaux comptes (**Paramètres de langue administratifs > Copier les paramètres**). Si la cmdlet est disponible sur le serveur, en PowerShell administrateur :
   ```powershell
   if (Get-Command Copy-UserInternationalSettingsToSystem -ErrorAction SilentlyContinue) {
       Copy-UserInternationalSettingsToSystem -WelcomeScreen $true -NewUser $true
   } else { Write-Warning 'Utiliser Copier les paramètres dans les paramètres de langue administratifs.' }
   ```
   👉 Explication : les futurs comptes héritent des mêmes réglages.

## 2. Production — Contrôles

Choisir une langue unique pour tout le parc afin de faciliter le support et les journaux.

## 3. Production — Sécurité

Installer les packs de langue uniquement depuis Windows Update ou une source approuvée.

## Validation et retour arrière

- **Validation** : `Get-Culture` renvoie `fr-FR` et l'interface s'affiche en français après reconnexion.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire Windows Server 2022](./sommaire-vie-du-systeme-windows-server-2022.md)
- [Documentation officielle](https://learn.microsoft.com/fr-fr/windows-server/)
- [Microsoft Learn — Copy-UserInternationalSettingsToSystem](https://learn.microsoft.com/en-us/powershell/module/international/copy-userinternationalsettingstosystem?view=windowsserver2022-ps)
