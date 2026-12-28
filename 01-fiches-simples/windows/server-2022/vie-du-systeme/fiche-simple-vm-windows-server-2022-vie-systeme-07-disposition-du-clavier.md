# Fiche_Simple_-_VM_Windows_Server_2022_Vie_Systeme_07_Disposition_Du_Clavier

- **Environnement** : Serveur Windows Server 2022
- **OS / Version** : Windows Server 2022; étape 07 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `windowsserver2022`, `vie-du-systeme`, `cycle-de-vie`, `etape-07`

---

## Problème précis à résoudre

Configurer la disposition de clavier correcte, y compris à l'écran de connexion.

## 1. Hors-Production (Lab / Test / POC)

1. Ouvrir **Paramètres > Heure et langue > Langue et région > Français (France) > Options > Claviers** et choisir **Français (AZERTY)**.
   ```powershell
   Get-WinUserLanguageList
   ```
   👉 Explication : affiche la liste de langues et la disposition active.

2. Fixer le clavier français par commande :
   ```powershell
   $l = New-WinUserLanguageList fr-FR
   Set-WinUserLanguageList $l -Force
   ```
   👉 Explication : supprime les dispositions parasites (QWERTY) de la liste.

3. Appliquer à l'écran de connexion (**Paramètres de langue administratifs > Copier les paramètres**). Si la cmdlet est disponible sur le serveur, en PowerShell administrateur :
   ```powershell
   if (Get-Command Copy-UserInternationalSettingsToSystem -ErrorAction SilentlyContinue) {
       Copy-UserInternationalSettingsToSystem -WelcomeScreen $true -NewUser $true
   } else { Write-Warning 'Utiliser Copier les paramètres dans les paramètres de langue administratifs.' }
   ```
   👉 Explication : le mot de passe se saisit alors avec le même clavier avant et après ouverture de session.

## 2. Production — Contrôles

Sur une console de [[Glossary:VM]], vérifier le clavier du client ([[Glossary:RDP]], console Hyper-V) en plus du serveur.

## 3. Production — Sécurité

Un clavier incorrect fausse la saisie des mots de passe : tester avec un mot de passe temporaire avant le déploiement.

## Validation et retour arrière

- **Validation** : Les caractères `@`, `é` et `\` s'obtiennent avec les touches attendues.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire Windows Server 2022](./sommaire-vie-du-systeme-windows-server-2022.md)
- [Documentation officielle](https://learn.microsoft.com/fr-fr/windows-server/)
- [Microsoft Learn — Copy-UserInternationalSettingsToSystem](https://learn.microsoft.com/en-us/powershell/module/international/copy-userinternationalsettingstosystem?view=windowsserver2022-ps)
