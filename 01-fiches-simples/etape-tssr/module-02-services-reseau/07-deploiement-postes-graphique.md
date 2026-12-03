# TSSR — Contrôler le service de déploiement des postes : graphique

- **Environnement** : serveur WDS existant et réseau de laboratoire isolé
- **Catégorie** : déploiement / maintenance
- **Tags** : `tssr`, `windows-server`, `wds`, `deploiement`, `gui`

## Objectif et variables

Contrôler le service WDS existant sur `WDS01`, puis le démarrer s'il est arrêté et si l'intervention est autorisée. Cette fiche ne déploie pas de poste et n'installe pas de nouvelle infrastructure.

**Compatibilité** : Windows 11 ne prend pas en charge le déploiement WDS de bout en bout avec le `boot.wim` du média d'installation en mode WDS. Les images de démarrage personnalisées et les solutions de déploiement ont leurs propres prérequis. Vérifier la documentation avant de choisir une méthode.

## Étapes

1. Dans **Gestionnaire de serveur → Outils → Services**, rechercher **Serveur des services de déploiement Windows** et consulter son état.
2. Dans **Outils → Services de déploiement Windows**, développer `WDS01` et examiner les images de démarrage et d'installation autorisées.
3. Si le service est arrêté, analyser la cause et confirmer que son démarrage est autorisé ; dans **Services**, clic droit sur le service → **Démarrer**.
4. Consulter les journaux WDS et vérifier sur un client de test que le démarrage prévu fonctionne, sans écraser son disque.

## Validation et retour arrière

La simple présence d'images ne prouve pas qu'un déploiement complet soit compatible ou opérationnel. En cas d'échec, relever les journaux et vérifier les dépendances avant toute modification.

## Référence

[Microsoft — Compatibilité WDS et boot.wim](https://learn.microsoft.com/en-us/windows/deployment/wds-boot-support)
