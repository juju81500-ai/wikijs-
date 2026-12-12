# Vaultwarden

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-vaultwarden.md)

## Versions et documentation


Jalons vérifiés dans les publications officielles : [1.37.5](https://github.com/dani-garcia/vaultwarden/releases/tag/1.37.5) (2026-11-01), [1.26.0](https://github.com/dani-garcia/vaultwarden/releases/tag/1.26.0) (2022-10-14), [0.10.0](https://github.com/dani-garcia/vaultwarden/releases/tag/0.10.0) (2018-07-13).

[Guide officiel d’installation ou de téléchargement](https://github.com/dani-garcia/vaultwarden/wiki/Using-Docker-Compose) · [Historique, versions ou compatibilité](https://github.com/dani-garcia/vaultwarden/releases).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Déployer l’image communautaire avec Compose selon le wiki, un volume persistant pour les données et un accès HTTPS ; configurer explicitement le domaine public avant de connecter les clients.

Docker : suivre le guide Compose officiel du projet communautaire et conserver le volume des données.

**Points de vigilance.** Projet indépendant et non officiel : ne pas confondre avec Bitwarden Server. Protéger le panneau d’administration ; sauvegarder la base et les pièces jointes.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète et les fiches simples ci-dessous ciblent Vaultwarden sur hôte Linux avec Docker Compose, image à figer après validation. Les versions des clients Bitwarden compatibles doivent être vérifiées séparément ; ce serveur communautaire n'est pas le serveur Bitwarden officiel.
- [guide Vaultwarden Docker Compose](../../02-fiches-completes/transverses/docker/installation-deploiement/94-deploiement-vaultwarden-docker-compose.md)
- [Vaultwarden](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-simple-vaultwarden.md)
- [périmètre et distinction avec Bitwarden](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-perimetre.md)
- [préparer le jeton d'administration](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-jeton-admin.md)
- [créer le fichier Compose et démarrer](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-compose.md)
- [créer le premier compte puis fermer les inscriptions](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-premier-compte.md)
- [sauvegarder](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-sauvegarder.md)
- [restaurer (test sur hôte isolé)](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-restaurer.md)
- [validation](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-validation.md)
- [retour arrière et mise à jour](../../01-fiches-simples/transverses/docker/vaultwarden/fiche-simple-hote-docker-vaultwarden-retour-arriere.md)
