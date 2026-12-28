# Apache HTTP Server

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-apache.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la branche stable est Apache HTTP Server 2.4 ; la version publiée la plus récente est [2.4.72](https://downloads.apache.org/httpd/CHANGES_2.4.72) (annonce du projet). La 2.2 est en fin de vie, non maintenue.

Le [manuel Apache 2.2](https://httpd.apache.org/docs/2.2/) indique explicitement que cette branche n'est plus maintenue. Le guide du pack vise Debian 13 ; déterminer la version du paquet installé avant d'appliquer une configuration 2.2 ou 2.4.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition, la plateforme et le cycle de vie pour le déploiement visé.

## Installation et exploitation

Linux/Unix : paquets de la distribution ou compilation selon le manuel ; Windows : consulter les notes officielles.  Pour Docker, consulter aussi la fiche Docker Official Image liée ci-dessous : choisir explicitement tag, volumes et variables, sans présumer du support éditeur.

Contrôler modules, virtual hosts et syntaxe ; protéger les clés TLS et sauvegarder la configuration.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète Apache HTTP Server — Debian 13, version du paquet à relever](../../02-fiches-completes/debian/13/installation-deploiement/124-deploiement-apache-http-server-debian-13.md)
- [Fiche complète comparative Apache / Nginx / IIS — Linux et Windows](../../02-fiches-completes/transverses/multi-os/installation-deploiement/architectures-production-apache-nginx-iis-comparatif-linux-windows.md)
- [Apache](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-apache.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-cadrer-pilote.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-installer-paquet.md)
- [hôte virtuel](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-hote-virtuel.md)
- [TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-configurer-tls.md)
- [sécurité/exploitation](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-exploiter-securiser.md)
- [retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-retour-arriere.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/apache/fiche-simple-vm-debian-13-apache-mettre-a-jour.md)

## Sources officielles

- [Documentation par version](https://httpd.apache.org/docs/)
- [Manuel 2.4](https://httpd.apache.org/docs/2.4/)
- [Manuel historique 2.2](https://httpd.apache.org/docs/2.2/)
- [Docker Official Image : modalités et tags](https://hub.docker.com/_/httpd)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
