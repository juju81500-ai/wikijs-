# TSSR — Limiter les redirections RDS en BYOD : graphique

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : accès distant / BYOD
- **Tags** : `tssr`, `windows-server`, `rds`, `byod`, `gui`

## Objectif et variables

Pour la collection de test `Lab-BYOD`, désactiver les redirections de périphériques et d'imprimantes. BYOD signifie utilisation d'un appareil personnel ; cette fiche traite seulement un contrôle RDS, pas la gestion complète de conformité du terminal.

## Étapes

1. Vérifier que la collection `Lab-BYOD` existe et que seul le groupe de test autorisé y a accès.
2. Dans **Gestionnaire de serveur → Services Bureau à distance → Collections → Lab-BYOD**, ouvrir **Propriétés → Tâches → Modifier les propriétés → Paramètres du client**.
3. Noter les valeurs actuelles ; décocher les redirections de périphériques, notamment lecteurs, presse-papiers et imprimantes, puis appliquer.
4. Depuis un poste personnel de test autorisé, ouvrir une nouvelle session et vérifier que ces ressources locales ne sont pas redirigées.

## Validation et retour arrière

Contrôler aussi les GPO applicables, l'accès avec MFA/passerelle selon l'architecture et la conformité de l'appareil via les outils de l'organisation. Restaurer les valeurs notées si le changement est refusé. Ne jamais exposer directement RDP sur Internet.

## Référence

[Microsoft — Configuration de collection RDS](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
