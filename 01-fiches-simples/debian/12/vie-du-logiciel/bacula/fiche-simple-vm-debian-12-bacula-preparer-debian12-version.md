# fiche-simple-vm-debian-12-bacula-preparer-debian12-version.md

- **Environnement** : [[Glossary:VM]] Debian 12 dédiée à Bacula (Director, Storage Daemon, File Daemon, catalogue PostgreSQL)
- **OS / Version** : Debian 12 Bookworm; Bacula Community 15.0.3 (backports)
- **Catégorie** : sauvegarde / installation
- **Tags** : `debian12`, `bacula`, `backports`, `postgresql`, `apt`, `backports`

---

## Problème précis à résoudre

Installer Bacula 15.0.3 depuis bookworm-backports sans mélanger les versions.

> **Historique :** `bookworm-backports` n'est plus maintenu depuis le 9 août 2026. Ne pas utiliser cette procédure pour une nouvelle installation en production. Étudier une migration vers Debian 13, qui fournit Bacula 15, et tester la migration et la restauration.

## 1. Hors-Production (Lab / Test / POC)

1. Mettre à jour l'index et contrôler les versions disponibles (le dépôt `bookworm-backports` doit déjà être configuré) :
   ```bash
   sudo apt update
   apt-cache policy bacula-director-pgsql bacula-sd bacula-client bacula-console
   ```
   👉 Explication : si le dépôt historique est encore disponible, vérifier la présence de `15.0.3-3~bpo12+1` dans la table des versions. Les backports ne sont normalement pas candidats par défaut; leur présence ne signifie pas qu'ils sont encore maintenus.

2. Ne pas installer les composants depuis ces backports non maintenus. Pour une installation maintenue de Bacula 15, préparer et valider une migration vers Debian 13 avant de suivre les instructions adaptées à cette version.

3. Pour une installation existante, contrôler les paquets et PostgreSQL :
   ```bash
   dpkg-query -W 'bacula*' postgresql
   systemctl --no-pager status postgresql
   ```
   👉 Explication : vérifie les versions installées et l'état de la base du catalogue.

## 2. Production — Contrôles

Figer la version par la politique de mise à jour et tester toute montée de version en laboratoire d'abord.

## 3. Production — Sécurité

- Ne pas remplacer les fichiers `.conf` par des exemples d'une autre distribution.
- Ne pas lancer de scripts de schéma d'une version différente si le catalogue n'a pas été initialisé: suivre la documentation du paquet Debian.

## Validation et retour arrière

- **Validation** : les paquets `bacula*` sont en 15.0.3 et PostgreSQL est actif.
- **Retour arrière** : `sudo apt remove bacula-director-pgsql bacula-sd bacula-client bacula-console` (sans `purge`) retire les paquets en gardant les configurations.

## Si le problème n'est pas résolu

- [Bacula — manuels 15.0.x](https://www.bacula.org/15.0.x-manuals/en/main/)
- [Debian Backports](https://backports.debian.org/Instructions/)
- [Debian 13 — paquet Bacula Director PostgreSQL](https://packages.debian.org/trixie/bacula-director-pgsql)
- [Guide complet Bacula Debian 12](../../../../../02-fiches-completes/debian/12/installation-deploiement/68-deploiement-bacula-15-debian-12-backports.md#2-preparer-debian-12-et-verifier-la-version)
