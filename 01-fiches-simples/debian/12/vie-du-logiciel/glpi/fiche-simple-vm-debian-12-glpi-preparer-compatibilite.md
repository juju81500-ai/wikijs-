# fiche-simple-vm-debian-12-glpi-preparer-compatibilite.md

- **Environnement** : [[Glossary:VM]] Debian dédiée pour [[Glossary:GLPI]] avec serveur Web, PHP-FPM et MariaDB
- **OS / Version** : Debian 12 ou 13; version GLPI maintenue à confirmer
- **Catégorie** : GLPI / préparation et compatibilité
- **Tags** : `debian12`, `debian13`, `glpi`, `itsm`, `compatibilite`

---

## Problème précis à résoudre

Préparer le déploiement GLPI en validant les versions supportées, le stockage, le réseau et la stratégie de reprise avant installation.

## 1. Hors-Production (Lab / Test / POC)

1. Consulter la matrice officielle de la version GLPI retenue (PHP, extensions, bases supportées). GLPI 12 exige PHP 8.3 ou plus : le PHP 8.2 par défaut de Debian 12 ne suffit pas. Choisir une source PHP maintenue ou une plateforme compatible avant d'installer PHP et ses extensions. Installer le serveur Web et la base depuis les dépôts retenus :
   ```bash
   sudo apt update
   sudo apt install --yes nginx mariadb-server
   ```
   👉 Explication : installe Nginx et MariaDB ; installer séparément PHP-FPM et ses extensions depuis la source validée.

2. Vérifier la version de PHP et les extensions :
   ```bash
   php -v
   php -m | grep -Ei 'curl|gd|intl|mbstring|mysqli|xml|zip|bz2|ldap|opcache'
   ```
   👉 Explication : vérifier aussi la version utilisée par PHP-FPM, qui peut différer du CLI, et installer les extensions exigées par la version de GLPI retenue.

3. Contrôler [[Glossary:DNS]], espace disque et préparer la sauvegarde :
   ```bash
   getent hosts glpi.example.net
   df -h /var/www
   ```
   👉 Explication : prévoir [[Glossary:TLS]], stockage des documents, fenêtre de maintenance; ne jamais exposer le répertoire de données ni la configuration au Web.

## 2. Production — Contrôles

Faire approuver versions, ressources, stockage persistant, DNS/TLS, dépendances, sauvegardes, responsabilités et fenêtre de déploiement.

## 3. Production — Sécurité

- Ne pas installer une version future ou non confirmée.
- Ne pas exposer répertoire de données ou fichiers de configuration au serveur Web.
- Ne pas publier MariaDB sur Internet.
- Ne pas commencer avant d'avoir défini la restauration conjointe de la base et des fichiers.

## Validation et retour arrière

- **Validation** : version supportée confirmée, compatibilité documentée et plan de restauration prêt.
- **Arrêt** : reporter si la version ou ses dépendances ne sont pas explicitement supportées.

## Si le problème n'est pas résolu

- [GLPI — documentation](https://glpi-install.readthedocs.io/en/latest/)
- [GLPI — prérequis](https://glpi-install.readthedocs.io/en/latest/prerequisites.html)
- [GLPI 12 — version et prérequis](https://www.glpi-project.org/en/glpi-12-release/)
- [Guide complet GLPI Debian](../../../../../02-fiches-completes/debian/12/installation-deploiement/03-helpdesk-itsm-glpi-11-12-debian-12-13.md)
