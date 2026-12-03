# fiche-simple-vm-debian-13-phpipam-perimetre.md

- **Environnement** : [[Glossary:VM]] Debian 13, phpIPAM avec MariaDB locale, PHP-FPM et Nginx
- **OS / Version** : Debian 13 Trixie x86-64; phpIPAM 1.8.3; PHP 8.4
- **Catégorie** : [[Glossary:IPAM]] / cadrage
- **Tags** : `debian13`, `phpipam`, `ipam`, `nginx`, `mariadb`, `prerequis`

> **Version à évaluer :** phpIPAM 1.9.2 est publiée ; cette fiche reste spécifique à 1.8.3. La [procédure de mise à jour](https://github.com/phpipam/phpipam/releases/tag/v1.9.2) a changé depuis 1.8.3 : tester la migration et la restauration avant production.

---

## Problème précis à résoudre

Définir ce que phpIPAM va gérer avant l'installation.

## 1. Hors-Production (Lab / Test / POC)

1. Noter la version cible : phpIPAM 1.8.3 (PHP 7.2 à 8.5; Debian 13 fournit PHP 8.4).
   👉 Explication : la procédure détaillée amont vise Ubuntu, à valider en préproduction sur Debian 13.

2. Réserver un [[Glossary:FQDN]] (exemple `ipam.example.net`, à remplacer), un certificat [[Glossary:TLS]], les administrateurs responsables et le plan d'adressage approuvé.
   👉 Explication : tout doit exister avant l'installation.

3. Exclure scans, pings automatiques, découverte d'hôtes, suppression automatique d'adresses inactives et exposition hors réseau d'administration.
   👉 Explication : le périmètre est l'inventaire IPAM saisi manuellement.

## 2. Production — Contrôles

Valider le plan d'adressage, les responsables et le réseau d'administration autorisé.

## 3. Production — Sécurité

- Ne pas exposer la console hors réseau d'administration.
- Ne pas activer de scan réseau sans autorisation.

## Validation et retour arrière

- **Validation** : périmètre, FQDN, certificat et plan d'adressage sont approuvés.
- **Retour arrière** : aucune modification à cette étape.

## Si le problème n'est pas résolu

- [phpIPAM — installation](https://phpipam.net/documents/installation/)
- [phpIPAM — releases officielles](https://github.com/phpipam/phpipam/releases)
- [Guide complet Déployer phpIPAM 1.8.3 sur Debian 13](../../../../../02-fiches-completes/debian/13/installation-deploiement/74-deploiement-phpipam-1-8-3-debian-13.md#1-perimetre-et-prerequis)
