# TSSR — Sauvegarder et restaurer AD DS : graphique

- **Environnement** : contrôleur de domaine de laboratoire isolé, Windows Server Backup
- **Catégorie** : Active Directory / sauvegarde
- **Tags** : `tssr`, `windows-server`, `active-directory`, `sauvegarde`, `gui`

## Objectif et variables

Sauvegarder l'état du système de `DC01` sur le volume de sauvegarde dédié `E:` puis tester une restauration **non autoritaire** en laboratoire. Adapter le volume, s'assurer que la sauvegarde est disponible et que le mot de passe DSRM est connu. Une restauration réelle dépend de la topologie, de SYSVOL et de la situation de la forêt : suivre le plan de reprise approuvé.

## Étapes

1. Installer la fonctionnalité **Sauvegarde Windows Server** via **Gestionnaire de serveur → Ajouter des rôles et fonctionnalités → Fonctionnalités**.
2. Ouvrir **Outils → Sauvegarde Windows Server → Sauvegarde locale → Sauvegarde unique**. Choisir **Personnalisé**, ajouter **État du système**, puis le volume de destination dédié et lancer la sauvegarde.
3. Vérifier son succès et la date dans la console ; conserver une copie protégée hors du serveur.
4. Pour l'essai de restauration, isoler le laboratoire de tout domaine réel et démarrer le contrôleur en **mode de restauration des services d'annuaire (DSRM)**. Se connecter avec le mot de passe DSRM.
5. Dans **Sauvegarde Windows Server → Sauvegarde locale → Récupérer**, sélectionner l'emplacement, la date et **État du système**, puis choisir la restauration à l'emplacement d'origine. Ne pas sélectionner une restauration autoritaire de SYSVOL sans procédure adaptée. Confirmer et redémarrer selon l'assistant.

## Validation et retour arrière

Vérifier services AD/DNS, journaux et réplication prévue dans le laboratoire après redémarrage. Ne pas reconnecter une copie restaurée isolée au domaine réel. Les sauvegardes et la restauration doivent être testées régulièrement ; la reprise complète d'une forêt suit une procédure distincte.

## Référence

[Microsoft — Restauration non autoritaire AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-perform-nonauthoritative-restore)
