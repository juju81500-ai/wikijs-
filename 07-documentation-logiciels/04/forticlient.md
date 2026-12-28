# FortiClient

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-forticlient.md) · [Index](readme.md)

## Périmètre

Client de sécurité et VPN Fortinet ; choisir les modules et la gestion EMS selon l'édition.

## Versions et historique

La documentation Fortinet identifie **FortiClient 8.0.1** comme dernière version de la branche 8.0 consultée ; 8.0.0 est dépassée. Les notes varient selon OS et édition : [documentation/version 8.0.1](https://docs.fortinet.com/document/forticlient/8.0.1/administration-guide) et [notes de publication](https://docs.fortinet.com/product/forticlient). Faire correspondre le client à FortiOS et EMS.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Installer le paquet officiel adapté au système depuis le portail éditeur ou le déployer par EMS selon le guide de la version. Docker : méthode de poste non identifiée.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé des clients VPN](../../02-fiches-completes/transverses/multi-os/installation-deploiement/clients-vpn-anyconnect-forticlient-globalprotect.md) : systèmes et versions variables selon produit ; vérifier la combinaison client, passerelle et EMS avant migration.

## Sources officielles

- [Guide d’administration FortiClient 8.0.1](https://docs.fortinet.com/document/forticlient/8.0.1/administration-guide)

- [Documentation par version](https://docs.fortinet.com/product/forticlient)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
