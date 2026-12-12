# Caddy

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-caddy.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Exemples de releases Caddy 2 identifiées : 2.11.7, 2.11.8 et 2.11.9. Consulter les archives et vérifier les modules du binaire.

Les numéros ci-dessus sont des repères sourcés, non un inventaire exhaustif ni une garantie de support actuel. Les archives et sélecteurs ci-dessous permettent de rechercher les autres versions. Vérifier version exacte, édition, architecture et cycle de vie avant intervention.

## Installation et exploitation

Le guide décrit paquets et binaires selon OS ; suivre ses instructions de service et le volet Docker le cas échéant. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Selon le [guide officiel](https://caddyserver.com/docs/install), les paquets Debian/Ubuntu et l'image Docker sont des méthodes officielles ; les paquets ne contiennent que les modules standard. Les dépôts stable et testing sont distincts : testing inclut les versions bêta et RC. La fiche du pack vise Debian 13 sans figer une version de Caddy. Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Préserver configuration et stockage des certificats ; autoriser les ports nécessaires au challenge ACME.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

Le guide complet et les fiches opérationnelles ci-dessous ciblent Debian 13 ; la version exacte du paquet Caddy est à relever.

- [guide Caddy sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/91-deploiement-caddy-debian-13.md)
- [Caddy](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-caddy.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-cadrer-pilote.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-installer.md)
- [reverse proxy](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-configurer-proxy.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-valider-service.md)
- [certificats et maintenance](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-maintenance.md)
- [retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/caddy/fiche-simple-vm-debian-13-caddy-retour-arriere.md)

## Sources officielles

- [Installation](https://caddyserver.com/docs/install)
- [Releases](https://github.com/caddyserver/caddy/releases)
- [Exécution comme service](https://caddyserver.com/docs/running)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/caddy)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
