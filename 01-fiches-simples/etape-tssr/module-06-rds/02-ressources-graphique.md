# TSSR — Configurer les ressources locales RDS : graphique

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : bureau à distance / expérience utilisateur
- **Tags** : `tssr`, `windows-server`, `rds`, `redirection`, `gui`

## Objectif et variables

Autoriser le presse-papiers dans la collection `Lab-RDS` tout en désactivant la redirection des lecteurs et imprimantes. Adapter le nom de collection ; tenir compte des GPO qui peuvent imposer une restriction supplémentaire.

## Étapes

1. Dans **Gestionnaire de serveur → Services Bureau à distance → Collections → Lab-RDS**, ouvrir **Propriétés → Tâches → Modifier les propriétés**.
2. Dans **Paramètres du client**, cocher **Presse-papiers**, décocher **Lecteurs** et **Imprimantes**, puis appliquer.
3. Depuis un client autorisé, ouvrir une nouvelle session de la collection. Tester un copier-coller et vérifier l'absence de redirection des lecteurs et imprimantes.

## Validation et retour arrière

Les paramètres du client et les GPO peuvent restreindre davantage la redirection. Si le test échoue, vérifier les deux côtés et les stratégies appliquées. Restaurer les valeurs notées avant modification si nécessaire.

## Référence

[Microsoft — Configuration de collection RDS](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
