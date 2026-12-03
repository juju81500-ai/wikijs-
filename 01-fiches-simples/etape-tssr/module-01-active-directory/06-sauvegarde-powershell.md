# TSSR — Sauvegarder et restaurer AD DS : PowerShell

- **Environnement** : contrôleur de domaine de laboratoire isolé, Windows Server Backup
- **Catégorie** : Active Directory / sauvegarde
- **Tags** : `tssr`, `windows-server`, `active-directory`, `sauvegarde`, `powershell`

## Objectif et variables

Sauvegarder l'état système sur le volume dédié `E:` puis tester une restauration non autoritaire en laboratoire isolé. Connaître le mot de passe DSRM ; adapter le volume. Ne jamais restaurer un contrôleur de production sans plan de reprise spécifique AD et SYSVOL.

## Étapes

1. Sur le contrôleur de test, en administrateur :

   ```powershell
   $Destination = "E:"
   Install-WindowsFeature Windows-Server-Backup -ErrorAction Stop
   wbadmin start systemstatebackup -backuptarget:$Destination
   if ($LASTEXITCODE -ne 0) { throw "Échec de wbadmin : consulter les messages." }
   ```
   👉 Explication : confirmer la sauvegarde et vérifier son résultat ; préserver une copie protégée hors du serveur.

2. Lister les sauvegardes disponibles :

   ```powershell
   $Destination = "E:"
   wbadmin get versions -backuptarget:$Destination
   if ($LASTEXITCODE -ne 0) { throw "Lecture des versions impossible : consulter les messages." }
   ```
   👉 Explication : relever l'identifiant exact de version retourné et vérifier que l'état système est présent.

3. Isoler le laboratoire, démarrer le contrôleur en DSRM et se connecter avec le mot de passe DSRM. Dans une invite administrateur :

   ```powershell
   $Destination = "E:"
   $Version = "01/01/2026-12:00"
   wbadmin start systemstaterecovery -version:$Version -backuptarget:$Destination
   if ($LASTEXITCODE -ne 0) { throw "Restauration en échec : consulter les messages." }
   ```
   👉 Explication : remplacer `$Version` par celle effectivement listée ; confirmer uniquement après vérification. Cette commande n'active pas `-authsysvol`. Suivre les indications de redémarrage.

## Validation et retour arrière

Après sauvegarde, exécuter séparément sur le contrôleur de laboratoire :

```powershell
$Destination = "E:"
wbadmin get versions -backuptarget:$Destination
if ($LASTEXITCODE -ne 0) { throw "Impossible de lire les sauvegardes : consulter les messages." }
Write-Host "Comparer la date et la présence de l'état système à la sauvegarde attendue."
```

Cette liste ne prouve pas qu'une restauration fonctionne. Après restauration, contrôler services, journaux et réplication attendue dans le laboratoire. Ne pas reconnecter une copie isolée restaurée au domaine réel ; une restauration autoritaire ou une reprise de forêt entière exige un plan distinct.

## Référence

[Microsoft — Restauration non autoritaire AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-perform-nonauthoritative-restore)
