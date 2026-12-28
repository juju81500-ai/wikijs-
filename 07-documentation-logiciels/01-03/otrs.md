# OTRS

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-otrs.md) · [Index](readme.md)

## Versions et historique

Dernière version publiée vérifiée : **OTRS 2026.8.6**, note de version datée du 7 décembre 2026.

- [OTRS 2026.8.6](https://otrs.com/releasenote/otrs-2026-8-6/).
- [Historique, versions ou notes de l'éditeur](https://otrs.com/otrs-software-solutions/otrs/overview-release-notes-security-advisories/release-notes/).
## Installation et exploitation

Identifier l'édition et le contrat, puis suivre les instructions propres à l'offre fournie par l'éditeur.

- [Guide ou portail officiel](https://otrs.com/).

**Limites :** Le guide lié par la fiche concerne Znuny, successeur distinct d'OTRS Community Edition : il ne constitue pas une installation d'OTRS actuel. Aucune méthode Docker ou système OTRS actuel vérifiée ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

Les liens suivants décrivent **Znuny 7.3.8 sur Debian 12**, produit distinct, et non OTRS actuel :

- [guide Znuny](../../02-fiches-completes/debian/12/installation-deploiement/42-deploiement-znuny-7-3-8-debian-12.md).
- [préparer l'installation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-preparer.md).
- [installer les paquets système](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-paquets.md).
- [préparer MariaDB](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-mariadb.md).
- [télécharger et préparer Znuny](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-telecharger.md).
- [configurer Apache et les permissions](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-apache.md).
- [exécuter l'assistant d'installation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-assistant.md).
- [activer les tâches de fond](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-scheduler.md).
- [recette et exploitation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-recette.md).

Aucune fiche complète dédiée à l'installation d'OTRS actuel identifiée ici. Ne pas déduire de ces procédures une compatibilité ou un chemin de migration OTRS ; installations non testées.
