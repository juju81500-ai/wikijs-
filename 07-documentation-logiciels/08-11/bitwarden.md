# Bitwarden

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-bitwarden.md)

## Versions et documentation

Les versions ci-dessous concernent le serveur, et non chaque client Bitwarden.

Jalons vérifiés dans les publications officielles : [v2026.11.3](https://github.com/bitwarden/server/releases/tag/v2026.11.3) (2026-12-09), [v2025.5.2](https://github.com/bitwarden/server/releases/tag/v2025.5.2) (2025-05-28), [v2024.1.0](https://github.com/bitwarden/server/releases/tag/v2024.1.0) (2024-01-09).

[Guide officiel d’installation ou de téléchargement](https://bitwarden.com/help/install-on-premise-linux/) · [Historique, versions ou compatibilité](https://bitwarden.com/help/releasenotes/).
- [Auto-hébergement Windows](https://bitwarden.com/help/install-on-premise-windows/)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Serveur auto-hébergé : préparer un hôte Linux et Docker/Compose selon les prérequis officiels, obtenir un identifiant et une clé d’installation Bitwarden, puis suivre le script et la configuration HTTPS de l’éditeur. Les clients sont distribués séparément.

Docker/Compose : les guides Linux et Windows ci-dessus documentent l’auto-hébergement officiel ; suivre les prérequis propres à l’hôte.

**Points de vigilance.** Sauvegarder les données, certificats et secrets ; le service hébergé et le serveur auto-hébergé ne sont pas la même installation. Voir aussi les procédures du pack pour Windows et Docker.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- **Serveur Linux x86-64, Docker Engine 26+ et Compose, version serveur à choisir** : [fiche complète Bitwarden self-hosted](../../02-fiches-completes/transverses/docker/installation-deploiement/62-deploiement-bitwarden-self-hosted-linux-docker.md). Les fiches Docker ci-dessous concernent le serveur ; les fiches Windows 11 concernent le client. Aucune compatibilité entre une version précise de serveur et une version de client n'est établie ici.
- [Bitwarden](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-simple-bitwarden.md)
- [Bitwarden Configurer](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-configurer.md)
- [Bitwarden Installer](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-installer.md)
- [Bitwarden Mise A Jour Retour Arriere](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-mise-a-jour-retour-arriere.md)
- [Bitwarden Prerequis Limites](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-prerequis-limites.md)
- [Bitwarden Sauvegarder Restaurer](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-sauvegarder-restaurer.md)
- [Bitwarden Securiser](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-securiser.md)
- [Bitwarden Valider](../../01-fiches-simples/windows/client-11/vie-du-logiciel/bitwarden/fiche-simple-vm-windows-11-bitwarden-valider.md)
- [Deploiement Cadrer Auto Hebergement](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-cadrer-auto-hebergement.md)
- [Deploiement Configurer Messagerie Organisation](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-configurer-messagerie-organisation.md)
- [Deploiement Demarrer Verifier](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-demarrer-verifier.md)
- [Deploiement Preparer Linux Docker](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-preparer-linux-docker.md)
- [Deploiement Sauvegardes Mises A Jour Reprise](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-sauvegardes-mises-a-jour-reprise.md)
- [Deploiement Telecharger Installer](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-deploiement-telecharger-installer.md)
- [Verifier Backup Restauration](../../01-fiches-simples/transverses/docker/bitwarden/fiche-simple-bitwarden-self-hosted-verifier-backup-restauration.md)
