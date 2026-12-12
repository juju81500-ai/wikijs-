# NetBox

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-netbox.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Exemples de releases identifiées : 4.7.5, 4.7.6 et 4.7.7. Le manuel stable et les archives présentent les autres branches ; aligner les dépendances Python/PostgreSQL/Redis.

Les numéros ci-dessus sont des repères sourcés, non un inventaire exhaustif ni une garantie de support actuel. Les archives et sélecteurs ci-dessous permettent de rechercher les autres versions. Vérifier version exacte, édition, architecture et cycle de vie avant intervention.

## Installation et exploitation

Linux : suivre le guide officiel d’installation et ses prérequis. Docker : un projet distinct existe ; son support et ses versions doivent être vérifiés séparément.

Pour la branche 4.7, la [documentation d'installation](https://netboxlabs.com/docs/netbox/installation/) indique Python 3.12–3.14, PostgreSQL 15+ et Redis 6.0+ ; ses commandes ont été testées par les auteurs sur Ubuntu 24.04. L'installation par paquet Python y est expérimentale et déconseillée en production. Le guide du pack vise **NetBox 4.7.4 sur Debian 13** : son existence ne constitue pas un test de ces commandes ni une validation des autres versions.

Sauvegarder PostgreSQL, médias et configuration ; tester plugins et migrations avant mise à jour.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Les fiches simples suivantes accompagnent le guide NetBox 4.7.4 sur Debian 13 ; ne pas en déduire une validation pour une autre branche.

- [Fiche complète — NetBox 4.7.4 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/73-deploiement-netbox-4-7-4-debian-13.md)
- [fiche pilote IPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-valider-ipam.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-cadrer.md)
- [PostgreSQL/Redis](../../01-fiches-simples/debian/13/vie-du-logiciel/postgresql/fiche-simple-vm-debian-13-netbox-installer-postgresql-redis.md)
- [archive NetBox](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-installer-release.md)
- [configuration et secrets](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-config-secrets.md)
- [migrations et administrateur](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-migrations-admin.md)
- [services systemd](../../01-fiches-simples/debian/13/vie-du-systeme/fiches-par-theme/systemd/fiche-simple-vm-debian-13-netbox-activer-systemd.md)
- [Nginx/TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-nginx-tls.md)
- [validation IPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-valider-ipam-pilote.md)
- [sauvegarde et mise à niveau](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-sauvegarder-mettre-a-jour.md)

## Sources officielles

- [Guide installation](https://netbox.readthedocs.io/en/stable/installation/)
- [Releases](https://github.com/netbox-community/netbox/releases)
- [Projet netbox-docker](https://github.com/netbox-community/netbox-docker)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
