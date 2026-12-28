# OpenLDAP

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-openldap.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Le projet publie OpenLDAP 2.7.2 comme version fonctionnelle courante et 2.6.16 comme version LTS courante. La branche 2.6 demeure donc pertinente lorsqu'une branche maintenue à long terme est requise ; choisir le manuel et les paquets correspondant à la branche déployée. [Téléchargements et versions OpenLDAP](https://www.openldap.org/software/download/).

## Installation et mise en service

Le guide 2.6 présente compilation, configuration de slapd et premiers essais ; sur Linux, adapter les étapes aux paquets et au mécanisme de configuration de la distribution.

Sur Debian 13, le [paquet Debian slapd](https://packages.debian.org/trixie/slapd) est référencé en 2.6.10+dfsg-1 lors de la consultation ; sa révision peut évoluer. Ne pas assimiler ce paquet à une installation compilée depuis les sources.

## Limites et précautions

Un annuaire contient des données sensibles : chiffrer les accès, limiter les droits et sauvegarder données et configuration. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète — OpenLDAP 2.6, Debian 13 amd64](../../02-fiches-completes/debian/13/installation-deploiement/87-deploiement-openldap-2-6-debian-13.md) ; installation non testée ici, compatibilité avec d'autres versions non établie.
- [Comparatif complet OpenLDAP / FreeIPA — réplication et haute disponibilité](../../02-fiches-completes/transverses/multi-os/installation-deploiement/replication-et-haute-disponibilite-openldap-et-freeipa-comparatif.md) : document transversal, pas une matrice de support.
- [cadrer le pilote OpenLDAP](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-cadrer.md)
- [installer slapd et les utilitaires LDAP](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-installer.md)
- [vérifier la configuration OLC](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-verifier-olc.md)
- [créer les unités organisationnelles](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-creer-ou.md)
- [configurer TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-configurer-tls.md)
- [sauvegarder OpenLDAP](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-sauvegarder.md)
- [tester la restauration sur une VM isolée](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-restaurer-test.md)
- [valider LDAP, TLS et les flux](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-valider.md)
- [préparer le retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/openldap/fiche-simple-vm-debian-13-openldap-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-prerequis-limites.md)
- [Ubuntu 24-04 — installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-installer.md)
- [Ubuntu 24-04 — configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-configurer.md)
- [Ubuntu 24-04 — sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-securiser.md)
- [Ubuntu 24-04 — validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-valider.md)
- [Ubuntu 24-04 — sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openldap/fiche-simple-vm-ubuntu-24-04-openldap-mise-a-jour-retour-arriere.md)
- [OpenLDAP](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-simple-openldap.md)

## Sources officielles

- [Changements et historique](https://www.openldap.org/software/release/changes.html)
- [Téléchargements](https://www.openldap.org/software/download/)
- [Guide rapide 2.6](https://www.openldap.org/doc/admin26/quickstart.html)
