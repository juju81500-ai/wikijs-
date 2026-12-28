# Bareos

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-bareos.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Bareos 26.0.0 est la version majeure annoncée le 2026-12-18 ; elle succède aux branches 20 à 25 documentées précédemment. Vérifier la compatibilité des composants et du catalogue avant mise à niveau. [Annonce officielle Bareos 26.0.0](https://www.bareos.com/bareos-26-0-0-released/).

## Installation et mise en service

Le guide d'installation couvre les familles Debian/Ubuntu, RHEL et dérivés, SUSE, FreeBSD et l'installateur Windows ; les rôles et paquets disponibles varient selon plateforme et version.

Le [manuel Bareos](https://docs.bareos.org/IntroductionAndTutorial/InstallingBareos.html) donne un exemple de dépôt communautaire « current » pour Debian 13 et de dépôt 25 sur abonnement. Les [métadonnées Debian 13 de current](https://download.bareos.org/current/Debian_13/Release) indiquaient `26.0.0~pre1810.f7376a7a1` le 11 décembre 2026 : ne pas le supposer figé en 25. Un dépôt communautaire 25 pour Debian 13 n'a pas été confirmé ici ; vérifier dépôt, version et licence avant de suivre le guide 25. Installation non testée ici ; les versions antérieures et autres OS ne sont pas validés par ce guide.

## Limites et précautions

Conserver catalogue et configuration et tester la restauration avant mise à niveau ; la présence d'un client Windows ne signifie pas que tous les rôles sont supportés sous Windows. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète — Bareos 25 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/59-deploiement-bareos-25-debian-13.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-cadrer-architecture.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-installer-paquets.md)
- [catalogue/secrets](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-catalogue-secrets.md)
- [job pilote](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-demarrer-job-pilote.md)
- [restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-valider-restauration.md)
- [exploitation/durcissement](../../01-fiches-simples/debian/13/vie-du-logiciel/bareos/fiche-simple-vm-debian-13-bareos-exploiter-durcir.md)

## Sources officielles

- [Historique et changements](https://docs.bareos.org/Appendix/ReleaseNotes.html)
- [Installation par OS](https://docs.bareos.org/IntroductionAndTutorial/InstallingBareos.html)
- [Portail documentaire](https://www.bareos.com/learn/documentation/)
