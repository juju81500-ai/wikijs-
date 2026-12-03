# TSSR — Sauvegarder et restaurer AD DS : mixte

- **Environnement** : contrôleur de domaine de laboratoire isolé, Windows Server Backup
- **Catégorie** : Active Directory / sauvegarde
- **Tags** : `tssr`, `windows-server`, `active-directory`, `sauvegarde`, `mixte`

## Objectif et variables

Sauvegarder l'état système de `DC01` sur `E:` puis tester une restauration non autoritaire. Adapter le volume et conserver le mot de passe DSRM dans un coffre sécurisé. La restauration en production exige un plan AD/SYSVOL distinct.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Destination = "E:"
   Install-WindowsFeature Windows-Server-Backup
   wbadmin start systemstatebackup -backuptarget:$Destination
   ```
   👉 Explication : confirmer et vérifier la réussite de la sauvegarde.

2. **Graphique** : dans **Outils → Sauvegarde Windows Server → Sauvegarde locale**, vérifier la date et l'état de la sauvegarde.
3. Isoler le laboratoire et démarrer en **DSRM** ; se connecter avec le mot de passe DSRM. Dans la même console, **Récupérer** → choisir la sauvegarde → **État du système** → emplacement d'origine, puis confirmer et redémarrer selon l'assistant. Ne pas choisir une restauration autoritaire de SYSVOL sans procédure adaptée.

## Validation et retour arrière

Vérifier services, journaux et réplication attendue dans le laboratoire. Ne pas reconnecter une copie isolée restaurée au domaine réel ; conserver des sauvegardes protégées hors du serveur.

## Référence

[Microsoft — Restauration non autoritaire AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-perform-nonauthoritative-restore)
