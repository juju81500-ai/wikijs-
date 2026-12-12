# Znuny

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-znuny.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 7.3.8, 7.2.3 et 7.1.7 ; l'archive recense aussi OTRS Community Edition.

- [Historique, versions ou notes de l'éditeur](https://download.znuny.org/).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sous Linux, préparer dépendances et base, installer la distribution officielle, configurer le serveur web, l'assistant et les tâches de fond.

- [Guide ou portail officiel](https://doc.znuny.org/znuny/installation/index.html).

**Limites :** Znuny et OTRS actuel sont des produits distincts ; choisir une branche maintenue. Docker non vérifié ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Znuny](../../02-fiches-completes/debian/12/installation-deploiement/42-deploiement-znuny-7-3-8-debian-12.md).
- [préparer l'installation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-preparer.md).
- [installer les paquets système](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-paquets.md).
- [préparer MariaDB](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-mariadb.md).
- [télécharger et préparer Znuny](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-telecharger.md).
- [configurer Apache et les permissions](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-apache.md).
- [exécuter l'assistant d'installation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-assistant.md).
- [activer les tâches de fond](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-scheduler.md).
- [recette et exploitation](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-znuny-recette.md).

- [Vérifier le scheduler — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/znuny/fiche-simple-vm-debian-12-verifier-scheduler-znuny.md).

**Portée :** le guide complet vise **Znuny 7.3.8 sur Debian 12** ; 7.1 et 7.2 sont des branches distinctes. Le [manuel actuel](https://doc.znuny.org/znuny/installation/index.html) décrit archive source et RPM et cite notamment Debian 12 et Rocky Linux 9 dans ses essais ; vérifier les prérequis propres à la version retenue. Znuny et OTRS actuel sont distincts ; Docker non confirmé, installations non testées.
