# LibreNMS

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-librenms.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 26.11.0 et 26.10.2.

- [Historique, versions ou notes de l'éditeur](https://github.com/librenms/librenms/releases).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sur Linux, préparer le serveur web, PHP, la base et le compte de service, installer le code puis valider le collecteur et les tâches planifiées.

- [Guide ou portail officiel](https://docs.librenms.org/Installation/Install-LibreNMS/).

**Limites :** Docker et Windows serveur non confirmés ici ; contrôler les prérequis de la version choisie.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide LibreNMS](../../02-fiches-completes/ubuntu/26-04/installation-deploiement/46-deploiement-librenms-26-10-2-ubuntu-26-04.md).
- [préparer le serveur LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-preparer-serveur.md).
- [installer les paquets requis LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-installer-paquets.md).
- [créer le compte de service et installer le code LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-compte-service-code.md).
- [configurer MariaDB pour LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-configurer-mariadb.md).
- [configurer PHP-FPM et Nginx pour LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-configurer-php-fpm-nginx.md).
- [programmer les tâches et le journal LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-taches-journal.md).
- [assistant, SNMP et recette LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-assistant-snmp-recette.md).
- [sauvegarde et mises à jour LibreNMS](../../01-fiches-simples/ubuntu/26-04/vie-du-logiciel/librenms/fiche-simple-vm-ubuntu-26-04-librenms-sauvegarde-mises-a-jour.md).

**Portée :** le guide complet et les simples visent **LibreNMS 26.10.2 sur Ubuntu Server 26.04**, avec PHP 8.5 dans le guide complet. Le [guide officiel actuel](https://docs.librenms.org/Installation/Install-LibreNMS/) indique PHP 8.4 minimum, 8.5 recommandé, et distingue Ubuntu 24.04/26.04 et Debian 12/13 ; ne pas supposer que le PHP fourni par chaque ancien OS suffit. Vérifier les prérequis de la version de LibreNMS choisie ; installations non testées.
