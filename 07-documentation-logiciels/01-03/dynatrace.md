# Dynatrace

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-dynatrace.md) · [Index](readme.md)

## Versions et historique

La dernière référence publiée pour **Dynatrace OneAgent** est **1.351** (déploiement commencé le 1er décembre 2026). Les déploiements sont progressifs selon les environnements.

- [OneAgent 1.351 et historique de déploiement](https://docs.dynatrace.com/classic/news/oneagent).
- [Historique, versions ou notes de l'éditeur](https://docs.dynatrace.com/docs/whats-new/oneagent).
## Installation et exploitation

Depuis le tenant, générer l'installateur OneAgent adapté, déployer sur un hôte pilote et vérifier la remontée.

- [Guide ou portail officiel](https://docs.dynatrace.com/docs/ingest-from/dynatrace-oneagent).
- [OneAgent sur Linux, Windows ou AIX](https://docs.dynatrace.com/docs/ingest-from/dynatrace-oneagent/installation-and-operation) : choisir la plateforme dans le tenant puis utiliser l'installateur généré.
- [Déploiement OneAgent au moyen d'un conteneur Docker](https://docs.dynatrace.com/latest/ingest/setup-on-container-platforms/docker/set-up-dynatrace-oneagent-as-docker-container) : hôtes Linux uniquement ; le conteneur déploie OneAgent sur l'hôte, avec accès et privilèges à examiner avant emploi.

**Limites :** Distinguer version OneAgent et service SaaS ; ne pas traiter le backend SaaS comme une image Docker locale.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide OneAgent](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/53-deploiement-dynatrace-oneagent-linux-saas.md).
- [préparer l'hôte et le tenant Dynatrace](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-preparer-hote-tenant.md).
- [générer l'installateur officiel OneAgent](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-generer-installateur.md).
- [installer un pilote OneAgent](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-installer-pilote.md).
- [généraliser et exploiter OneAgent](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-generaliser-exploiter.md).
- [sécurité, mise à jour et retour arrière OneAgent](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-securite-maj-retour.md).

- [Installer OneAgent sur un Linux pilote](../../01-fiches-simples/transverses/cloud-saas/dynatrace/fiche-simple-cloud-dynatrace-oneagent-installer-pilote-linux.md).

**Portée :** le guide complet cible OneAgent sur Linux avec SaaS ; les numéros 1.347/1.349 sont ceux de l'agent. Le [guide serveur](https://docs.dynatrace.com/latest/ingest/servers) distingue Linux, Windows et AIX ; l'installation en conteneur suit un autre guide. Vérifier OS, architecture et mode pour chaque version, notamment ancienne ; installations non testées.
