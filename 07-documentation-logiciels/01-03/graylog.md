# Graylog

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-graylog.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : Graylog 7.2.

- [Historique, versions ou notes de l'éditeur](https://go2docs.graylog.org/current/changelogs/changelog.html).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Choisir installation par paquets ou Docker, puis suivre les prérequis exacts du serveur, de MongoDB et du moteur d'index ; protéger les secrets et vérifier l'entrée des journaux.

- [Guide ou portail officiel](https://go2docs.graylog.org/current/downloading_and_installing_graylog/docker_installation.htm).

**Limites :** Les versions de MongoDB et du moteur d'index ne sont pas interchangeables ; vérifier la matrice associée à la version Graylog.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Graylog](../../02-fiches-completes/ubuntu/24-04/installation-deploiement/49-deploiement-graylog-7-2-ubuntu-24-04.md).
- [cadrer et vérifier les prérequis](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-cadrer-prerequis.md).
- [réseau et secrets](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-reseau-secrets.md).
- [installer MongoDB sur le nœud Graylog](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-installer-mongodb.md).
- [installer Data Node](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-installer-data-node.md).
- [installer Graylog Server](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-installer-server.md).
- [terminer le preflight et activer les entrées](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-preflight-entrees.md).
- [vérifications, exploitation et sauvegardes](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-verifier-exploiter-sauvegarder.md).

- [Valider un input syslog pilote — Ubuntu Server 24.04](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/graylog/fiche-simple-vm-ubuntu-24-04-graylog-valider-input-syslog-pilote.md).

**Portée :** le guide complet vise **Graylog 7.2 sur Ubuntu Server 24.04**. L'[exemple Docker Compose actuel](https://go2docs.graylog.org/current/downloading_and_installing_graylog/docker_installation.htm) utilise MongoDB et Graylog Data Node ; vérifier leurs versions et exigences pour chaque branche plutôt que réutiliser la stack actuelle pour une ancienne version. Autres couples non vérifiés ; installations non testées.
