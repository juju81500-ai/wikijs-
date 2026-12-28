# HashiCorp Vault

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-hashicorp-vault.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La page officielle d’installation de Vault Community Edition propose [2.2.3](https://developer.hashicorp.com/vault/install) ; la note de publication indique le 2026-12-21. Ne pas confondre Community Edition, Enterprise et HCP Vault Dedicated, dont les offres et cycles ne sont pas identiques.

[Guide officiel d’installation ou de téléchargement](https://developer.hashicorp.com/vault/install) · [Historique, versions ou compatibilité](https://developer.hashicorp.com/vault/docs/updates/release-notes).
- [Image officielle Vault](https://hub.docker.com/_/vault)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer le binaire ou le paquet officiel adapté à Linux, Windows ou macOS. Pour un serveur, configurer stockage persistant et TLS, initialiser puis desceller ; conserver séparément les clés de déverrouillage.

Docker : image officielle liée ci-dessous ; la persistance, TLS et l’initialisation restent à concevoir selon le guide.

**Points de vigilance.** Le mode dev est éphémère et impropre à la production. Image conteneur : consulter la documentation de déploiement officielle avant usage ; un simple conteneur ne fournit ni haute disponibilité ni sauvegarde.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète et les fiches simples ci-dessous visent Vault Raft sur Debian 13 ; édition et version du serveur restent à fixer. La version 2.2.3 est la référence courante au contrôle ; un jalon ancien comme 1.13.2 ne démontre ni prise en charge sur cet OS ni possibilité de migration directe.
- [guide Vault Raft](../../02-fiches-completes/debian/13/installation-deploiement/61-deploiement-hashicorp-vault-raft-debian-13.md)
- [cadrer l'architecture Vault Raft](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-architecture.md)
- [installer Vault](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-installer.md)
- [configurer TLS et stockage Raft](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-tls-raft.md)
- [initialiser et joindre le cluster Raft](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-initialiser.md)
- [créer les accès et activer l'audit](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-acces-audit.md)
- [vérifier et exploiter Vault](../../01-fiches-simples/debian/13/vie-du-logiciel/hashicorp-vault/fiche-simple-vm-debian-13-vault-verifier-exploiter.md)
