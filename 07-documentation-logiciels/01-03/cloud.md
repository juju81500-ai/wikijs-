# Splunk Cloud

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-cloud.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : Splunk Cloud Platform 10.0.2503.

- [Historique, versions ou notes de l'éditeur](https://help.splunk.com/en/splunk-cloud-platform/process-data-at-ingest-time/release-notes/10.0.2503/splunk-cloud-platform-release-notes/whats-new).
- Le lien ci-dessus est une note de version Cloud indexée par la recherche ; le contrôle direct a renvoyé HTTP 403.

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Service hébergé : préparer le tenant et l'acheminement des données selon le guide Cloud ; vérifier les composants de collecte autorisés.

- [Démarrage Splunk Cloud Platform 10.7](https://help.splunk.com/en/splunk-cloud-platform/administer/admin-manual/10.7/get-started-managing-splunk-cloud-platform/splunk-cloud-platform-quick-start) : se connecter au tenant, créer un index de test et vérifier l'ingestion ; référence indexée par recherche, accès direct HTTP 403 lors du contrôle.

**Limites :** La fiche vise Splunk Cloud et renvoie aussi à Enterprise : la procédure locale du pack n'installe pas Cloud. Les systèmes et Docker ne concernent que les composants ou Enterprise, pas le service hébergé.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [Guide complet Splunk Cloud Platform : tenant, Universal Forwarder et HEC](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/splunk-cloud-platform-onboarding-forwarders-hec-saas.md) : service SaaS, collecteur Linux ou Windows ; versions exactes à contrôler.

La fiche produit en tête est la seule fiche simple Cloud dédiée repérée ; aucune procédure simple d'onboarding Cloud n'a été identifiée.

Les fiches suivantes concernent **Splunk Enterprise sur Debian 12**, et non l'installation de Cloud :

- [dimensionner et préparer](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-dimensionner-preparer.md).
- [télécharger et vérifier le paquet](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-telecharger-verifier-paquet.md).
- [installer sans démarrer en root](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-installer-sans-root.md).
- [sécuriser le premier accès](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-securiser-premier-acces.md).
- [configurer l’ingestion pilote](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-ingestion-pilote.md).
- [vérifier et exploiter](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-verifier-exploiter.md).
- [Fiche d’entrée Splunk Enterprise](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-splunk-enterprise.md).
- [Guide complet Splunk Enterprise Debian 12](../../02-fiches-completes/debian/12/installation-deploiement/54-deploiement-splunk-enterprise-10-2-debian-12.md).

**Portée :** le guide Enterprise vise **10.2**, pas Cloud 10.0.2503 ; contrôler séparément la version du tenant et celle du forwarder. Les références Cloud citées ci-dessus n'ont pas pu être lues directement (HTTP 403). Compatibilité et installations non testées.
