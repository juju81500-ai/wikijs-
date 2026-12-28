# OCS Inventory

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-ocs-inventory.md) · [Index](readme.md)

## Versions et historique

Le projet annonce **OCS Inventory 3.0** comme nouvelle version majeure (documentation officielle 3.x). Le dépôt officiel des versions de **ocsreports 2.x** publie **2.12.7** ; il s'agit d'une branche/commande distincte et ce numéro ne remplace pas la référence majeure 3.0. Le numéro de correctif de la branche 3.0 n'est pas indiqué par l'annonce consultée.

- [Annonce officielle OCS Inventory 3.0](https://github.com/OCSInventory-NG/.github/blob/main/profile/README.md).
- [ocsreports 2.12.7 (branche 2.x)](https://github.com/OCSInventory-NG/OCSInventory-ocsreports/releases/tag/2.12.7).
- [Historique, versions ou notes de l'éditeur](https://github.com/OCSInventory-NG/OCSInventory-ocsreports/releases).
## Installation et exploitation

Identifier précisément génération serveur et agents, vérifier les prérequis de l'éditeur, installer serveur et base correspondants, puis enrôler un agent pilote.

- [Guide ou portail officiel](https://wiki.ocsinventory-ng.org/).
- [Image Docker documentée par OCS](https://wiki.ocsinventory-ng.org/13.Docker-documentation/Using-the-docker-image/) : image seule avec base externe ou Compose avec MySQL et proxy ; vérifier la génération et le tag avant utilisation, ainsi que la persistance et les secrets. Ce guide n'établit pas sa compatibilité avec l'architecture OCS 3 décrite par le pack.

**Limites :** Attention : le guide du pack affirme OCS 3/PostgreSQL et un dépôt spécifique ; vérifier impérativement ces éléments auprès du projet avant utilisation. Ne pas les considérer validés par ce répertoire.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide OCS Inventory](../../02-fiches-completes/debian/13/installation-deploiement/41-deploiement-ocs-inventory-3-debian-13.md).
- [cadrer l'architecture OCS](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-cadrer.md).
- [installer PostgreSQL et créer la base](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-postgresql.md).
- [ajouter le dépôt et installer OCS](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-installer-paquets.md).
- [configurer le backend](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-backend.md).
- [configurer DNS et TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-dns-tls.md).
- [créer comptes et permissions](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-comptes.md).
- [recetter l'installation OCS](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-recette.md).
- [sauvegarder et exploiter OCS](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-ocs-inventory-sauvegarde.md).

- [Installer l'agent OCS Inventory — Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/ocs-inventory/fiche-simple-vm-debian-13-installer-agent-ocs-inventory.md) : agent et non serveur.

**Portée :** le guide complet vise **OCS Inventory 3.0 sur Debian 13** ; 2.12.5/2.12.6 ci-dessus sont des versions d'ocsreports. L'[ancien guide Docker 2.x](https://wiki.ocsinventory-ng.org/13.Docker-documentation/Using-the-docker-image/) indique que l'image passe de CentOS à Ubuntu à partir de 2.9.2, et que MySQL/Nginx sont distincts en Compose. Pour 3.0 utiliser la [nouvelle documentation](https://documentation.ocsinventory-ng.org/) : ne pas déduire que les anciens tags ou chemins Docker conviennent. Compatibilité 3.0/Debian 13 et installations non testées.
