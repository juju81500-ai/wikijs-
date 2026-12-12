# 📄 VM_Debian_12_Services_Installation-GLPI-Serveur.md

- **Environnement** : [[Glossary:VM]] (Debian 12 Bookworm)
- **OS / Version** : Debian 12 - Famille Debian
- **Catégorie** : Gestion de Parc & Helpdesk / [[Glossary:GLPI]]
- **Tags** : `[debian12]`, `[glpi]`, `[apache2]`, `[mariadb]`, `[php8.2]`, `[helpdesk]`, `[hardening]`

## 🎯 Problème précis à résoudre
Installer la plateforme de gestion de parc et helpdesk GLPI sur Debian 12 avec la pile LAMP, configurer la base de données et sécuriser le répertoire d'installation web.

**Portée :** l'exemple d'archive ci-dessous concerne GLPI 10.0.12, branche ancienne hors support officiel depuis la sortie de GLPI 12. PHP 8.2 de Debian 12 ne satisfait pas le minimum PHP 8.3 de GLPI 12. Consulter les [prérequis GLPI 10/11](https://glpi-install.readthedocs.io/en/latest/prerequisites.html) et l'[annonce GLPI 12](https://www.glpi-project.org/en/glpi-12-release/) avant de choisir une version. Procédure non testée.

---

## 🧪 1. Hors-Production (Lab / Test / POC)
1. Installation rapide de la pile LAMP minimale :
   `apt-get update && apt-get install -y apache2 mariadb-server php php-mysql libapache2-mod-php wget tar`
   👉 Explication : Télécharge et installe les composants Web et base de données de base.

2. Extraction de l'archive GLPI :
   `tar -xzf glpi-10.0.12.tgz -C /var/www/html/`
   👉 Explication : Extrait le code source officiel de GLPI directement dans la racine du serveur web.

3. Attribution globale des droits à l'utilisateur web :
   `chown -R www-data:www-data /var/www/html/glpi`
   👉 Explication : Accorde la propriété de tous les fichiers à Apache pour permettre l'assistant d'installation web.

---

## ⚡ 2. Production — Façon Simplifiée
1. Installation complète de toutes les extensions PHP requises :
   `apt-get install -y apache2 mariadb-server php8.2 php8.2-curl php8.2-gd php8.2-mbstring php8.2-xml php8.2-intl php8.2-ldap php8.2-mysqli php8.2-xmlrpc php8.2-zip php8.2-bz2 php8.2-gmp`
   👉 Explication : Installe l'ensemble des modules PHP nécessaires au fonctionnement des fonctionnalités avancées.

2. Création et sécurisation de la base de données MariaDB :
   `mysql -e "CREATE DATABASE glpidb CHARACTER SET utf8mb4;"`
   👉 Explication : Prépare la base de données glpidb pour le service.

3. Créer un utilisateur SQL dédié avec les droits nécessaires sur `glpidb`, puis lancer l'installation interactive sous le compte approprié :
   `php /var/www/html/glpi/bin/console db:install --db-name=glpidb`
   👉 Explication : L'outil demande les paramètres de connexion manquants. Vérifier les droits du compte système et ne pas placer le mot de passe dans la ligne de commande. Voir la [documentation de la console](https://glpi-install.readthedocs.io/en/latest/command-line.html).

---

## 🔒 3. Production — Façon Sécurisée (Hardening & Isolation Enterprise)
1. Relocaliser les répertoires sensibles selon la [procédure officielle](https://glpi-install.readthedocs.io/en/latest/install/index.html#files-and-directories-locations), après sauvegarde. Définir séparément la configuration, les données et les journaux ; déplacer seulement `config` ne déplace ni `files` ni les journaux.

2. Configurer `inc/downstream.php` et `local_define.php` selon cette procédure et la version retenue ; ne pas modifier un `downstream.php` fourni par un paquet. Configurer également le serveur web pour servir le répertoire public recommandé.

3. Restauration des permissions système strictes sur l'arborescence :
   Attribuer au serveur web les droits nécessaires sur les répertoires de données et, pendant l'installation, de configuration ; ne pas rendre toute l'arborescence du code modifiable par le serveur web.
