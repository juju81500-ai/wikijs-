# Datadog

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-datadog.md) · [Index](readme.md)

## Versions et historique

Le service **Datadog SaaS** est mis à jour en continu et n'expose pas de numéro de version unique publiquement. Pour l'agent installable, la dernière version publiée consultée est **Datadog Agent 7.87.0**.

- [Datadog Agent 7.87.0](https://github.com/DataDog/datadog-agent/releases/tag/7.87.0).
- [Historique, versions ou notes de l'éditeur](https://github.com/DataDog/datadog-agent/releases).
## Installation et exploitation

Créer le tenant, obtenir une clé d'API à droits adaptés et installer l'Agent sur un hôte pilote ; contrôler télémétrie et étiquettes.

- [Guide ou portail officiel](https://docs.datadoghq.com/agent/).
- [Agent Docker](https://docs.datadoghq.com/containers/docker/?tab=linux) : suivre les variantes Linux ou Windows documentées par l'éditeur, protéger la clé d'API et examiner les accès au runtime et à l'hôte.

**Limites :** Le backend est SaaS ; les versions concernent les agents, pas une version installable du SaaS. Les méthodes Agent dépendent de la plateforme.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Datadog Agent](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/52-deploiement-datadog-agent-linux-saas.md).
- [préparer l'enrôlement](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-preparer-enrolement.md).
- [déployer l'Agent sur un hôte pilote](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-deployer-hote-pilote.md).
- [configurer les tags et les intégrations](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-configurer-tags-integrations.md).
- [contrôler et généraliser](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-controler-generaliser.md).
- [sécuriser et maintenir l'Agent](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-securite-maintenance.md).
- [revenir en arrière et retirer l'Agent](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-retour-arriere.md).

- [Installer l'Agent sur un Linux pilote](../../01-fiches-simples/transverses/cloud-saas/datadog/fiche-simple-cloud-datadog-installer-agent-linux-pilote.md).

**Portée :** le guide complet concerne l'Agent Linux avec Fleet Automation, non l'installation locale du SaaS. Les repères 7.85.5 et 7.86.1 désignent l'Agent, pas la plateforme. L'[Agent Docker](https://docs.datadoghq.com/containers/docker/) possède des instructions distinctes pour Linux et Windows Server 2019/2022 LTSC ; vérifier la matrice pour la version et le runtime choisis. Autres couples non vérifiés ; installations non testées.
