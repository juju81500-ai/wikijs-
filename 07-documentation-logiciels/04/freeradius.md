# FreeRADIUS

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-freeradius.md) · [Index](readme.md)

## Périmètre

Serveur RADIUS ; préparer clients, secrets partagés, certificats et annuaire ou base, puis restreindre le réseau d'administration.

## Versions et historique

La dernière version publiée de la branche actuelle est **FreeRADIUS 3.2.11** ([publication officielle](https://github.com/FreeRADIUS/freeradius-server/releases/tag/release_3_2_11)). Elle remplace 3.2.10 ; le projet indique que les versions antérieures de la branche 3.2 sont dépréciées. La référence 3.0.29 est une ancienne branche, pas la version courante.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : suivre les instructions de la documentation et les paquets adaptés à la distribution et à la branche ; tester sur un client de laboratoire avant production. Docker : méthode officielle non établie ici.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : FreeRADIUS 3.2.x, Debian 13, paquet Debian](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-freeradius.md). Le [paquet trixie](https://packages.debian.org/trixie/freeradius) indique `3.2.7+dfsg-1+deb13u3` au contrôle ; le candidat peut évoluer.
- [Guide complet FreeRADIUS : Linux, 3.2.x ou version de la distribution](../../02-fiches-completes/transverses/multi-os/installation-deploiement/authentification-freeradius.md). Les commandes et la configuration de la branche 3 ne valent pas preuve pour une autre branche ; contrôler le paquet disponible.

## Sources officielles

- [Paquets FreeRADIUS 3.2.11](https://www.freeradius.org/documentation/freeradius-server/3.2.11/installation/packages.html)

- [Documentation officielle](https://www.freeradius.org/documentation/)
- [Versions](https://github.com/FreeRADIUS/freeradius-server/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
