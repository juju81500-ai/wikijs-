# Déployer GLPI 11 ou 12 sur Debian 12 ou 13

- **Environnement** : [[Glossary:VM]] Linux dédiée, sauvegardée
- **Composants** : Nginx ou Apache, PHP-FPM, MariaDB, [[Glossary:GLPI]]
- **Tags** : `glpi`, `itsm`, `debian12`, `debian13`, `mariadb`, `php`

## 1. Préparer et vérifier la compatibilité

Fiche simple : [préparer le déploiement et vérifier la compatibilité](../../../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-preparer-compatibilite.md).

GLPI 12 est publié ; GLPI 11 et 12 sont les deux versions majeures couvertes par le support officiel au 3 décembre 2026. Vérifier la version exacte, les extensions et les plugins sur les sources officielles avant installation. GLPI 12 exige PHP 8.3 ou plus, ainsi que MariaDB 10.11 ou MySQL 8.0 au minimum : le PHP 8.2 fourni par défaut avec Debian 12 ne convient pas. Sur Debian 12, choisir une source PHP maintenue et compatible avec la politique de l'organisation, ou utiliser une plateforme compatible ; ne pas supposer que `php-fpm` installe PHP 8.3. Sur Debian 13, vérifier les candidats et les extensions avant installation. Voir l'[annonce officielle GLPI 12](https://www.glpi-project.org/en/glpi-12-release/).

Tester la version choisie et la restauration dans un environnement séparé avant la production. Pour une mise à niveau, vérifier les plugins et les intégrations : les catégories de la base de connaissances changent et l'API v3 est proposée en parallèle des API antérieures.

Prévoir [[Glossary:DNS]], [[Glossary:TLS]], stockage des documents, compte de service, sauvegarde cohérente de la base et des fichiers, puis fenêtre de maintenance. Ne pas exposer le répertoire de données ou les fichiers de configuration au serveur Web.

Installer le serveur Web et la base depuis les dépôts retenus :

```bash
sudo apt update
sudo apt install --yes nginx mariadb-server
```

Après validation du fournisseur PHP et des candidats des paquets, installer PHP-FPM et les extensions MySQL, curl, GD, intl, mbstring, XML et ZIP avec les noms correspondant à la version retenue. Vérifier la version du CLI et celle du service FPM configuré pour le site ; elles peuvent différer.

```bash
php -v
```

Installer les extensions supplémentaires exigées par la version de GLPI effectivement retenue.

## 2. Créer une base dédiée

Fiche simple : [créer une base GLPI dédiée](../../../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-creer-base.md).

```bash
sudo mariadb-secure-installation
sudo mariadb
```

Dans la console [[Glossary:SQL]], définir un secret unique conservé hors du dépôt :

```sql
CREATE DATABASE glpi CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'glpi'@'localhost' IDENTIFIED BY 'REMPLACER_PAR_UN_SECRET_UNIQUE';
GRANT ALL PRIVILEGES ON glpi.* TO 'glpi'@'localhost';
EXIT;
```

## 3. Installer l'application

Fiche simple : [installer l'application GLPI](../../../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-installer-application.md).

Télécharger l'archive depuis la source officielle de GLPI, vérifier son empreinte ou sa signature lorsqu'elle est publiée, puis la déployer en tant que root. Utiliser un répertoire de version et un lien `current` facilite le retour arrière.

```bash
sudo install -d -o root -g www-data -m 0750 /var/www/glpi/releases
```

Extraire la version validée sous `/var/www/glpi/releases/<version>`, configurer le serveur Web avec le répertoire public recommandé par cette version, et attribuer l'écriture uniquement aux chemins GLPI qui en ont besoin. Ne pas rendre toute l'installation modifiable par `www-data`.

Créer le virtual host avec le nom DNS choisi, le socket PHP-FPM réellement installé et le refus d'accès aux fichiers cachés. Valider la configuration du serveur Web avant rechargement.

## 4. Installer et vérifier

Fiche simple : [installer et recetter GLPI](../../../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-installer-recetter.md).

Ouvrir l'URL HTTPS depuis un poste d'administration et suivre l'assistant GLPI avec le compte SQL dédié. Après installation, supprimer ou désactiver l'installateur selon la documentation officielle, remplacer le compte administrateur initial et activer les tâches planifiées recommandées.

```bash
sudo nginx -t
sudo systemctl --no-pager status nginx mariadb
sudo journalctl -u nginx --since '-15 minutes' --no-pager
```

Créer un ticket de test, vérifier les notifications, l'envoi de courriels et les tâches automatiques, puis supprimer les données de test.

## 5. Exploitation et retour arrière

Fiche simple : [maintenir et restaurer GLPI](../../../../01-fiches-simples/debian/12/vie-du-logiciel/glpi/fiche-simple-vm-debian-12-glpi-maintenir-restaurer.md).

Avant toute mise à niveau, activer le mode maintenance, sauvegarder la base et les fichiers, puis vérifier leur restauration. Conserver l'ancienne version jusqu'à validation fonctionnelle. En cas d'échec, restaurer ensemble la base et les fichiers de la même sauvegarde ; ne pas restaurer l'un sans l'autre.
