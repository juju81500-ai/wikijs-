# curl

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-curl.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Dernière version publiée vérifiée : [curl 8.24.0](https://github.com/curl/curl/releases/tag/curl-8_24_0) (2026-12-09). Les paquets des systèmes d’exploitation peuvent suivre un calendrier et un niveau de correctifs différents.

[Guide officiel d’installation ou de téléchargement](https://curl.se/download.html) · [Historique, versions ou compatibilité](https://curl.se/changes.html).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer le paquet de la distribution ou télécharger la compilation adaptée. Vérifier curl --version, notamment les protocoles et la bibliothèque TLS activés, puis tester une URL de confiance.

Docker : l’[image officielle curl](https://hub.docker.com/r/curlimages/curl) permet d’exécuter le client en conteneur. Choisir une étiquette de version appropriée ; l’image ne met pas à jour le binaire de l’hôte.

**Points de vigilance.** La version de curl et celle de libcurl peuvent différer selon la construction ; ne pas désactiver la validation TLS pour contourner un certificat invalide.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples Debian 13 ci-dessous visent le paquet de la distribution, pas nécessairement les versions amont citées ci-dessus. Vérifier `curl --version` et l'origine du paquet ; aucune fiche complète dédiée curl identifiée dans le pack.
- [cURL](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-simple-curl.md)
- [cURL Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-configurer.md)
- [cURL Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-installer.md)
- [cURL Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-mise-a-jour-retour-arriere.md)
- [cURL Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-prerequis-limites.md)
- [cURL Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-sauvegarder-restaurer.md)
- [cURL Securiser](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-securiser.md)
- [cURL Valider](../../01-fiches-simples/debian/13/vie-du-logiciel/curl/fiche-simple-vm-debian-13-curl-valider.md)
