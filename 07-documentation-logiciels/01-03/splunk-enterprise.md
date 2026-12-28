# Splunk Enterprise

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-splunk-enterprise.md) · [Index](readme.md)

## Versions et historique

Dernière version majeure annoncée : **Splunk Enterprise 10.9**, publiée le 18 décembre 2026. Les anciennes références 9.4/9.4.17 sont dépassées pour la version courante ; elles peuvent rester pertinentes pour des environnements maintenus sur cette branche.

- [Notes de version Splunk Enterprise (10.9)](https://help.splunk.com/en/splunk-enterprise/release-notes-and-updates/release-notes).
- [Historique, versions ou notes de l'éditeur](https://help.splunk.com/en/splunk-enterprise/release-notes-and-updates/release-notes/9.4).
## Installation et exploitation

Sélectionner le paquet pour le système supporté, installer selon le guide de la version, créer les identifiants et tester l'ingestion.

- [Guide ou portail officiel](https://help.splunk.com/en/splunk-enterprise/get-started/install-and-upgrade/9.4/install-splunk-enterprise-on-linux-or-macos).

**Limites :** Le pack couvre une évaluation Debian 12 ; vérifier le support éditeur et les conditions de licence. Splunk Cloud est un service distinct.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [dimensionner et préparer](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-dimensionner-preparer.md).
- [télécharger et vérifier le paquet](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-telecharger-verifier-paquet.md).
- [installer sans démarrer en root](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-installer-sans-root.md).
- [sécuriser le premier accès](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-securiser-premier-acces.md).
- [configurer l’ingestion pilote](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-ingestion-pilote.md).
- [vérifier et exploiter](../../01-fiches-simples/debian/12/vie-du-logiciel/splunk/fiche-simple-vm-debian-12-splunk-verifier-exploiter.md).
- [Guide complet Splunk Enterprise Debian 12](../../02-fiches-completes/debian/12/installation-deploiement/54-deploiement-splunk-enterprise-10-2-debian-12.md).

- [Vérifier service et ingestion — Debian 12](../../01-fiches-simples/debian/12/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-vm-debian-12-splunk-verifier-service-ingestion.md).

**Portée :** le guide complet vise **Splunk Enterprise 10.2 sur Debian 12** ; les références 9.4/9.4.17 sont d'une branche antérieure et ne prouvent pas la compatibilité du guide 10.2. La documentation d'installation 9.4 citée ci-dessus a renvoyé HTTP 403 lors du contrôle direct ; vérifier la matrice exacte auprès de Splunk avant déploiement. Enterprise autohébergé est distinct de [Splunk Cloud](cloud.md) ; installations non testées.
