# Zabbix

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-zabbix.md) · [Index](readme.md)

## Versions et historique

La documentation officielle actuelle est celle de la branche **Zabbix 8.0**, qui succède à la branche 7.0 citée précédemment. Cette page de nouveautés confirme la branche ; le dernier numéro de correctif de maintenance n'est pas confirmé ici.

- [Nouveautés de Zabbix 8.0](https://www.zabbix.com/documentation/current/en/manual/whatsnew).
- [Historique, versions ou notes de l'éditeur](https://www.zabbix.com/documentation/).
## Installation et exploitation

Choisir version, OS, base et serveur web sur la page de téléchargement ; installer serveur, interface et agent suivant les instructions générées.

- [Guide ou portail officiel](https://www.zabbix.com/download).
- [Installation en conteneurs](https://www.zabbix.com/documentation/current/en/manual/installation/containers).
- [Mise à niveau vers 7.0](https://www.zabbix.com/documentation/7.0/en/manual/installation/upgrade).

**Limites :** Ne pas utiliser les instructions d'une autre branche sans vérifier la matrice de compatibilité ; sauvegarder base et configuration avant migration.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Zabbix](../../02-fiches-completes/debian/12/installation-deploiement/04-supervision-centralisee-zabbix-70-lts-debian-12.md).
- [conception/prérequis](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-zabbix-concevoir-preparer.md).
- [base de données](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-zabbix-preparer-base.md).
- [serveur/frontend](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-zabbix-installer-configurer.md).
- [recette](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-zabbix-valider-installation.md).
- [sauvegarde/mise à jour](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-zabbix-sauvegarder-mettre-a-jour.md).

- [Serveur Zabbix — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-supervision-installation-zabbix-ser.md).
- Agents : [Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/zabbix/fiche-simple-vm-debian-12-supervision-installation-zabbix-age.md), [Debian 13 Agent 2](../../01-fiches-simples/debian/13/vie-du-logiciel/zabbix/fiche-simple-vm-debian-13-supervision-zabbix-agent2.md), [Ubuntu 24.04 Agent 2](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/zabbix/fiche-simple-vm-ubuntu-24-04-supervision-zabbix-agent2.md), [Ubuntu 26.04 Agent 2](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/zabbix/fiche-simple-vm-ubuntu-26-04-supervision-zabbix-agent2.md), [Rocky Linux 9 Agent 2](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/zabbix/fiche-simple-vm-rocky-9-supervision-zabbix-agent2.md), [Alpine 3.19 agent](../../01-fiches-simples/alpine/3-19/vie-du-logiciel/zabbix/fiche-simple-lxc-alpine-3-19-supervision-zabbix-agent.md).

**Portée :** le guide complet vise **Zabbix Server 7.0 LTS sur Debian 12**, les fiches agent ci-dessus ne sont pas des guides serveur. Les [prérequis 7.0](https://www.zabbix.com/documentation/7.0/en/manual/installation/requirements) distinguent serveur, agent et agent 2 : sous Windows ils listent les agents mais pas le serveur. Le [guide conteneurs 7.0](https://www.zabbix.com/documentation/7.0/en/manual/installation/containers) distingue images des composants et Compose. Vérifier la disponibilité des paquets et la compatibilité des versions agent/serveur ; installations non testées.
