# Passbolt

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-passbolt.md)

## Versions et documentation

Les versions ci-dessous concernent passbolt_api ; les extensions clients ont leurs propres versions.

Jalons vérifiés dans les publications officielles : [v5.19.0](https://github.com/passbolt/passbolt_api/releases/tag/v5.19.0) (2026-12-10), [v4.7.0](https://github.com/passbolt/passbolt_api/releases/tag/v4.7.0) (2024-04-30), [v3.0.1](https://github.com/passbolt/passbolt_api/releases/tag/v3.0.1) (2021-02-24).

[Guide officiel d’installation ou de téléchargement](https://www.passbolt.com/docs/hosting/install/) · [Historique, versions ou compatibilité](https://github.com/passbolt/passbolt_api/releases).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Choisir dans le guide officiel le système et la méthode proposés (paquets ou conteneurs), préparer le DNS et TLS, puis exécuter l’assistant serveur et installer l’extension navigateur.

Docker : sélectionner « Docker » et l’édition CE ou Pro dans le guide d’installation officiel ; les exigences varient selon édition et version.

Le [guide CE Debian 13](https://www.passbolt.com/docs/hosting/install/ce/debian/) installe `passbolt-ce-server` sur un serveur minimal dédié ; le [guide CE Docker](https://www.passbolt.com/docs/hosting/install/ce/docker/) est une méthode distincte. Ne pas déduire la prise en charge d'une ancienne version de ces guides actuels.

**Points de vigilance.** Le serveur dépend de la messagerie et de clés cryptographiques : sauvegarder la base, les clés et la configuration ; lire la procédure de mise à niveau de son édition.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous visent Passbolt CE sur Debian 13 par paquet, sans version du serveur figée ; elles ne sont pas un guide Docker ni une preuve de compatibilité des versions 3.x ou 4.x avec Debian 13. Aucune fiche complète dédiée Passbolt identifiée dans le pack.
- [Passbolt](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-simple-passbolt.md)
- [Passbolt Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-configurer.md)
- [Passbolt Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-installer.md)
- [Passbolt Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-mise-a-jour-retour-arriere.md)
- [Passbolt Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-prerequis-limites.md)
- [Passbolt Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-sauvegarder-restaurer.md)
- [Passbolt Securiser TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-securiser-tls.md)
- [Passbolt Valider Recette](../../01-fiches-simples/debian/13/vie-du-logiciel/passbolt/fiche-simple-vm-debian-13-passbolt-valider-recette.md)
