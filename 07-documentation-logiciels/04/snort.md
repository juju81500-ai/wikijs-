# Snort

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-snort.md) · [Index](readme.md)

## Périmètre

Moteur de détection/prévention réseau ; choisir interface, mode d'inspection et jeux de règles compatibles.

## Versions et historique

La dernière version stable de **Snort 3 est 3.13.3.0** ; elle remplace 3.12.4.0. Cette numérotation ne s’applique pas à Snort 2 : [publication officielle Snort 3](https://github.com/snort3/snort3/releases/tag/3.13.3.0).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : suivre le guide et les paquets ou sources de la branche choisie ; conserver configuration et règles. Docker : méthode officielle générique non identifiée ici.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-prerequis-limites.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-installer.md)
- [configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-configurer.md)
- [sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-securiser.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/snort/fiche-simple-vm-debian-13-snort-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-prerequis-limites.md)
- [installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-installer.md)
- [configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-configurer.md)
- [sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-securiser.md)
- [validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/snort/fiche-simple-vm-ubuntu-24-04-snort-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-prerequis-limites.md)
- [installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-installer.md)
- [configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-configurer.md)
- [sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-securiser.md)
- [validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/snort/fiche-simple-vm-rocky-9-snort-mise-a-jour-retour-arriere.md)

## Fiche complémentaire et limites

- [Sommaire simple : Snort IDS passif, Debian 13](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-snort.md), branche dépendant du paquet disponible. Les fiches ci-dessus visent également Ubuntu 24.04 et Rocky Linux 9 ; elles ne prouvent pas le support de chaque combinaison.
- Snort 2 et Snort 3 ont des configurations et règles à vérifier séparément. Aucun guide complet dédié n'a été identifié dans le pack.

## Sources officielles

- [Installation Snort 3](https://docs.snort.org/start/installation)

- [Documentation Snort](https://www.snort.org/documents)
- [Versions Snort 3](https://github.com/snort3/snort3/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
