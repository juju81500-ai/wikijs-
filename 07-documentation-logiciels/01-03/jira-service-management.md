# Jira Service Management

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-jira-service-management.md) · [Index](readme.md)

## Versions et historique

Pour **Jira Service Management Data Center**, la branche de notes la plus récente est **11.3.x**. Les anciennes branches 5.12 et 4.20 citées précédemment ne représentent plus la version courante ; le numéro de correctif le plus récent n'est pas confirmé par la page de synthèse consultée. Jira Service Management Cloud suit des déploiements continus et n'a pas de version client fixe.

- [Notes Data Center 11.3.x](https://confluence.atlassian.com/servicemanagement/jira-service-management-11-3-x-release-notes-1689288960.html).
- [Historique, versions ou notes de l'éditeur](https://confluence.atlassian.com/servicemanagement/jira-service-management-release-notes-780083086.html).
## Installation et exploitation

Cloud : créer le site et l'espace de service, configurer accès, canaux et files, puis tester avec un client pilote.

- [Guide ou portail officiel](https://support.atlassian.com/jira-service-management-cloud/docs/get-started-with-jira-service-management/).

**Limites :** Cloud est un service hébergé sans installation du serveur ; les notes Data Center ne décrivent pas une version du service Cloud.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide JSM](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/43-deploiement-jira-service-management-cloud-itsm.md).
- [préparer le tenant et la gouvernance](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-preparer-tenant-gouvernance.md).
- [créer le service space](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-creer-service-space.md).
- [structurer demandes et files](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-structurer-demandes-files.md).
- [contrôler l'accès clients](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-controler-acces-clients.md).
- [configurer les canaux et intégrations](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-configurer-canaux-integrations.md).
- [recette avant ouverture](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-recette-ouverture.md).
- [exploitation et réversibilité](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-deploiement-exploitation-reversibilite.md).

- [Créer un portail ITSM — Jira Service Management Cloud](../../01-fiches-simples/transverses/cloud-saas/jira-service-management/fiche-simple-jira-service-management-creer-portail-itsm.md).

**Portée :** les fiches simples et complète visent **Cloud**, sans installation serveur, comme le précise le [démarrage officiel Cloud](https://support.atlassian.com/jira-service-management-cloud/docs/get-started-with-jira-service-management/). Les versions 4.20 et 5.12 ci-dessus correspondent à Server/Data Center et ne désignent pas une version du tenant Cloud. Compatibilité système ou Docker de ces branches non vérifiée ; installations non testées.
