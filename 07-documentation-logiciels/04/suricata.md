# Suricata

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-suricata.md) · [Index](readme.md)

## Périmètre

Moteur IDS/IPS ; dimensionner capture et stockage, protéger journaux et tester les règles avant mise en production.

## Versions et historique

Les dernières versions publiées sont **8.0.9** (branche courante) et **7.0.17** (branche précédente) ; 8.0.8 est dépassée : [publication officielle 8.0.9](https://github.com/OISF/suricata/releases/tag/suricata-8.0.9) et [notes/documentation de la série](https://docs.suricata.io/en/suricata-8.0.9/). Vérifier séparément les règles et paquets de distribution.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : installer via les instructions officielles adaptées à la distribution ou compiler la version retenue ; choisir le mode IDS/IPS et l'interface. Docker : aucune méthode officielle universelle présumée.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [cadrer la capture](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-cadrer-capture.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-installer.md)
- [identifier l’interface](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-interface.md)
- [configurer AF_PACKET passif](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-config-af-packet.md)
- [mettre à jour les règles](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-regles.md)
- [démarrer/observer](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-demarrer-observer.md)
- [exploitation et durcissement](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-ids-exploitation.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/suricata/fiche-simple-vm-debian-13-suricata-valider-capteur-ids.md)
- [prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-prerequis-limites.md)
- [installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-installer.md)
- [configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-configurer.md)
- [sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-securiser.md)
- [validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/suricata/fiche-simple-vm-ubuntu-24-04-suricata-mise-a-jour-retour-arriere.md)
- [prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-prerequis-limites.md)
- [installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-installer.md)
- [configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-configurer.md)
- [sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-securiser.md)
- [validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/suricata/fiche-simple-vm-rocky-9-suricata-mise-a-jour-retour-arriere.md)
- [Suricata](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-suricata.md)

## Fiches et compatibilité

- [Fiche simple ancienne : Debian 12, Suricata 6.0.x selon le paquet bookworm](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-suricata.md) ; disponibilité actuelle et règles à vérifier.
- [Guide complet : Debian 13, Suricata 8.0.7, backports, IDS passif](../../02-fiches-completes/debian/13/installation-deploiement/71-deploiement-suricata-8-debian-13-backports.md). Au contrôle, le [paquet Debian trixie-backports](https://packages.debian.org/trixie-backports/suricata) indique `1:8.0.8-1~bpo13+2` : la commande APT du guide ne fige pas 8.0.7. Relever la version candidate et vérifier les changements avant de continuer ou de transposer une fiche 6.x vers 8.x.

## Sources officielles

- [Installation Suricata 8.0.8](https://docs.suricata.io/en/suricata-8.0.8/install.html)

- [Guide utilisateur](https://docs.suricata.io/)
- [Versions](https://github.com/OISF/suricata/releases)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
