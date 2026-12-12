# Wazuh

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-wazuh.md) · [Index](readme.md)

## Périmètre

Plateforme de surveillance et agents : distinguer manager, indexer, dashboard et agents, ainsi que leurs versions compatibles.

## Versions et historique

Versions publiées : 4.14.11 et 4.14.10 ; suivre les instructions de migration de l'ensemble des composants, pas seulement celles d'un agent.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : suivre le guide des composants et les prérequis propres à la distribution. Docker : déployer la topologie officielle choisie avec volumes, certificats et ressources adaptés.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [guide Wazuh](../../02-fiches-completes/debian/12/installation-deploiement/11-siem-xdr-centralise-wazuh-4x-debian-12.md)
- [dimensionnement/prérequis](../../01-fiches-simples/debian/12/vie-du-logiciel/wazuh/fiche-simple-vm-debian-12-wazuh-dimensionner-preparer.md)
- [déploiement](../../01-fiches-simples/debian/12/vie-du-logiciel/wazuh/fiche-simple-vm-debian-12-wazuh-installer-architecture.md)
- [enrôlement](../../01-fiches-simples/debian/12/vie-du-logiciel/wazuh/fiche-simple-vm-debian-12-wazuh-enroler-agents.md)
- [contrôles opérationnels](../../01-fiches-simples/debian/12/vie-du-logiciel/wazuh/fiche-simple-vm-debian-12-wazuh-controles-operationnels.md)
- [sauvegarde/mise à jour](../../01-fiches-simples/debian/12/vie-du-logiciel/wazuh/fiche-simple-vm-debian-12-wazuh-sauvegarder-mettre-a-jour.md)

## Compatibilité de la fiche du pack

Le guide lié ci-dessus cible **Wazuh 4.x sur Debian 12** sans fixer chaque composant. La [liste actuelle des OS du serveur Wazuh](https://documentation.wazuh.com/current/installation-guide/wazuh-server/index.html#recommended-operating-systems) ne mentionne pas Debian : cela ne démontre ni l'absence de support historique ni la compatibilité actuelle du guide. Vérifier les prérequis du serveur, de l'indexeur et du tableau de bord pour la version 4.x exacte avant installation ; les OS des agents sont distincts.

## Sources officielles

- [Installation des composants Wazuh](https://documentation.wazuh.com/current/installation-guide/index.html)

- [Documentation](https://documentation.wazuh.com/current/)
- [Déploiement Docker](https://documentation.wazuh.com/current/deployment-options/docker/index.html)
- [Versions](https://github.com/wazuh/wazuh/releases)

Contrôle des sources : 12 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
