# GLPI

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/01-gestion-de-parc-ticketing-et-inventaire/fiche-logiciel-glpi.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 12.0.3 et 11.0.14.

- [Historique, versions ou notes de l'éditeur](https://github.com/glpi-project/glpi/releases).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Serveur web/PHP et base de données : suivre les prérequis puis l'assistant ; sauvegarder fichiers et base avant mise à niveau.

- [Guide ou portail officiel](https://glpi-install.readthedocs.io/en/latest/).
- [Image et stack Docker officielles](https://help.glpi-project.org/procedures/running_glpi_on_docker) : choisir un tag, configurer base et volumes persistants, puis lancer Compose et l'assistant. Le chemin du volume des plugins diffère pour GLPI 10.

**Limites :** L'installation Windows serveur n'est pas confirmée ici ; vérifier le support de la version retenue.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide GLPI](../../02-fiches-completes/debian/12/installation-deploiement/03-helpdesk-itsm-glpi-11-12-debian-12-13.md).
- [compatibilité/préparation](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-preparer-compatibilite.md).
- [base dédiée](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-creer-base.md).
- [déploiement](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-installer-application.md).
- [installation/recette](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-installer-recetter.md).
- [exploitation/restauration](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-maintenir-restaurer.md).

- [Installation serveur GLPI 10.0.12 — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-services-installation-glpi-serveur.md) : exemple ancien, hors support actuel.
- [Installation GLPI Agent — LXC Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-lxc-debian-12-installation-glpi-agent.md) : agent, pas serveur ; version non fixée.

**Versions et prérequis :** le guide complet vise **GLPI 11 ou 12 sur Debian 12 ou 13**, les simples ci-dessus Debian 12. D'après les [prérequis GLPI 10/11](https://glpi-install.readthedocs.io/en/latest/prerequisites.html), GLPI 10 requiert au minimum PHP 7.4 et MariaDB 10.2, GLPI 11 PHP 8.2 et MariaDB 10.6. Pour [GLPI 12](https://www.glpi-project.org/en/glpi-12-release/), minimum PHP 8.3 et MariaDB 10.11 ou MySQL 8.0 ; PHP 8.2 par défaut de Debian 12 ne suffit pas. L'éditeur annonce une migration directe depuis 0.85.5 ou supérieur, sous réserve des prérequis et plugins : sauvegarder et tester avant migration. Les exemples Apache/Nginx de la documentation actuelle ne conviennent qu'à partir de 10.0.7. Autres couples non vérifiés ; installations non testées.
