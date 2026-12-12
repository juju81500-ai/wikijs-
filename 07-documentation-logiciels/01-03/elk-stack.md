# Elastic Stack

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-elk-stack.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés pour Elasticsearch : 9.5.0 et 9.4.0, parmi les versions du [journal Elasticsearch](https://www.elastic.co/docs/release-notes/elasticsearch). Les autres composants ont leurs propres notes de version.

- [Historique, versions ou notes de l'éditeur](https://www.elastic.co/docs/release-notes/).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Installer Elasticsearch puis Kibana et les collecteurs selon les guides propres à chaque composant ; activer authentification et TLS, tester l'ingestion.

- [Guide ou portail officiel](https://www.elastic.co/docs/deploy-manage/deploy/self-managed/installing-elasticsearch).
- [Elasticsearch en conteneur](https://www.elastic.co/docs/deploy-manage/deploy/self-managed/install-elasticsearch-docker-basic).

**Limites :** Ne pas confondre numéro de chaque composant et compatibilité d'ensemble. Pour le guide 9.5 du pack, vérifier la matrice de compatibilité et le support de l'OS avant de l'appliquer.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Elastic Stack](../../02-fiches-completes/debian/13/installation-deploiement/50-deploiement-elastic-stack-9-5-debian-13.md).
- [cadrer le déploiement](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-cadrer.md).
- [ajouter le dépôt Elastic signé](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-depot-apt.md).
- [installer et démarrer Elasticsearch](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-installer-elasticsearch.md).
- [installer et enrôler Kibana](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-installer-kibana.md).
- [vérifier et définir l'ingestion](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-ingestion.md).
- [exploitation et reprise](../../01-fiches-simples/debian/13/vie-du-logiciel/elastic-stack/fiche-simple-vm-debian-13-elastic-stack-exploitation.md).

**Portée :** le guide complet décrit **Elastic Stack 9.5 sur Debian 13** ; 9.4 et 9.5 ci-dessus concernent Elasticsearch, pas automatiquement tous les composants. La [procédure Elasticsearch Docker](https://www.elastic.co/docs/deploy-manage/deploy/self-managed/install-elasticsearch-docker-basic) mono-nœud est destinée au développement ou aux essais ; elle ne valide pas le guide Debian en production. Compatibilité OS, plugins et ordre de migration des anciennes branches à vérifier ; installations non testées.
