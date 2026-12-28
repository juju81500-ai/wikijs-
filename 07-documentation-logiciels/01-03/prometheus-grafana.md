# Prometheus + Grafana

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-prometheus-grafana.md) · [Index](readme.md)

## Versions et historique

Versions publiées vérifiées : **Prometheus 3.17.0** et **Grafana 13.4.1**. Leurs versions et cycles sont indépendants.

- [Prometheus 3.17.0](https://github.com/prometheus/prometheus/releases/tag/v3.17.0).
- [Grafana 13.4.1](https://github.com/grafana/grafana/releases/tag/v13.4.1).
- [Historique, versions ou notes de l'éditeur](https://github.com/prometheus/prometheus/releases).
## Installation et exploitation

Installer Prometheus puis Grafana séparément, configurer les cibles de collecte et la source de données ; contrôler rétention et sauvegarde des tableaux de bord.

- [Guide ou portail officiel](https://prometheus.io/docs/prometheus/latest/installation/).
- [Historique Grafana](https://github.com/grafana/grafana/releases).
- [Installer Grafana](https://grafana.com/docs/grafana/latest/setup-grafana/installation/).

**Limites :** Deux produits et deux historiques indépendants ; vérifier aussi la documentation Grafana ci-dessous.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Prometheus/Grafana](../../02-fiches-completes/debian/13/installation-deploiement/45-deploiement-prometheus-grafana-debian-13.md).
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-cadrer.md).
- [installation Prometheus](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-installer-prometheus.md).
- [configuration/service](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-config-service.md).
- [installation Grafana](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-installer-grafana.md).
- [datasource](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-datasource.md).
- [recette](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-recette.md).
- [sauvegarde/mise à jour](../../01-fiches-simples/debian/13/vie-du-logiciel/prometheus-grafana/fiche-simple-vm-debian-13-prometheus-grafana-sauvegarder.md).

- [Node Exporter — Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/supervision/fiche-simple-vm-debian-13-supervision-prometheus-node-exporte.md).
- [Ajouter une cible Prometheus — Debian 13](../../01-fiches-simples/debian/13/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-vm-debian-13-ajouter-cible-prometheus.md).

**Portée :** le guide complet vise **Prometheus 3.15.1 et Grafana sur Debian 13**, sans numéro Grafana fixé ; les versions des deux produits ne sont pas interchangeables. [Prometheus](https://prometheus.io/docs/prometheus/latest/installation/) documente binaires et images Docker avec persistance ; [Grafana](https://grafana.com/docs/grafana/latest/setup-grafana/installation/docker/) distingue images OSS et Enterprise. Contrôler versions, stockage et plugins pour anciennes et nouvelles branches ; installations non testées.
