# TSSR — Installer GLPI sur Windows : graphique

- **Environnement** : VM Windows Server, IIS et GLPI 11, laboratoire isolé
- **Catégorie** : gestion de parc / GLPI
- **Tags** : `tssr`, `windows-server`, `glpi`, `iis`, `gui`

## Objectif et variables

Installer GLPI dans `D:\glpi` avec une base vide `glpi_lab` et un compte SQL dédié `glpi_user`. Prérequis déjà préparés : IIS avec PHP/FastCGI et URL Rewrite, extensions PHP compatibles avec la version de GLPI, MySQL ou MariaDB compatible, compte SQL autorisé sur la seule base de test, archive officielle vérifiée et décompressée dans `D:\glpi`. Adapter les chemins et versions avec la documentation officielle. Le laboratoire reste accessible localement seulement.

## Étapes

1. Dans **Gestionnaire IIS → Sites → Ajouter un site Web**, nommer le site `GLPI-Lab`, sélectionner `D:\glpi\public` comme chemin physique, l'adresse `127.0.0.1` et le port `8088`.
2. Vérifier le traitement PHP/FastCGI et configurer la réécriture IIS dans le dossier `public` selon la documentation GLPI. Le répertoire parent et les fichiers sensibles ne doivent pas être exposés par le serveur Web.
3. Vérifier les droits nécessaires à l'identité du pool IIS sur les dossiers modifiables de GLPI ; ne pas accorder l'écriture à tous les utilisateurs.
4. Depuis la VM, ouvrir `http://127.0.0.1:8088/`. Suivre l'assistant d'installation, corriger tous les prérequis bloquants, renseigner l'hôte SQL, `glpi_user` et son mot de passe, puis sélectionner la base vide `glpi_lab`.
5. Terminer l'installation et remplacer immédiatement les identifiants par défaut selon les consignes affichées. Ne pas publier ce site HTTP sur le réseau.

## Validation et retour arrière

Vérifier la connexion, les avertissements GLPI, les droits et journaux IIS. Pour une utilisation réseau, configurer HTTPS, filtrage, sauvegardes et tâches automatiques avant ouverture. Pour retirer le laboratoire, désactiver le site et conserver les données jusqu'à validation d'une procédure de suppression.

## Références

- [GLPI — Prérequis et configuration IIS](https://glpi-install.readthedocs.io/en/latest/prerequisites.html)
- [GLPI — Installation](https://glpi-install.readthedocs.io/en/latest/install/index.html)
