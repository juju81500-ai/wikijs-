# tcpdump

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-tcpdump.md) · [Index](readme.md)

## Périmètre

Capture réseau en ligne de commande ; limiter interface, durée et accès aux fichiers pouvant contenir des données sensibles.

## Versions et historique

Au 27 décembre 2026, la version stable est **tcpdump 4.99.7** (21 septembre) ; **libpcap 1.11.1** (24 novembre) est une dépendance distincte et sa seule série maintenue. La série libpcap 1.10.x n’est plus maintenue : [versions et téléchargements officiels](https://www.tcpdump.org/).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux et systèmes Unix : installer le paquet de la distribution ou construire depuis les sources officielles ; appliquer les permissions de capture minimales. Docker n'est pas nécessaire pour installer l'outil hôte.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-prerequis-limites.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-installer.md)
- [configuration/capture bornée](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-configurer.md)
- [sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-securiser.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/tcpdump/fiche-simple-vm-debian-13-tcpdump-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-prerequis-limites.md)
- [installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-installer.md)
- [configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-configurer.md)
- [sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-securiser.md)
- [validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/tcpdump/fiche-simple-vm-ubuntu-24-04-tcpdump-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-prerequis-limites.md)
- [installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-installer.md)
- [configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-configurer.md)
- [sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-securiser.md)
- [validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/tcpdump/fiche-simple-vm-rocky-9-tcpdump-mise-a-jour-retour-arriere.md)
- [tcpdump](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-tcpdump.md)

## Fiche complémentaire et limites

- [Sommaire simple : tcpdump sur Debian 13](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-tcpdump.md), version du paquet à relever ; les procédures ci-dessus couvrent aussi Ubuntu 24.04 et Rocky Linux 9 selon leur libellé.
- Vérifier séparément les versions de tcpdump et libpcap. Aucun guide complet dédié n'a été identifié dans le pack.

## Sources officielles

- [Projet et téléchargements](https://www.tcpdump.org/)
- [Archives officielles](https://www.tcpdump.org/release/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
