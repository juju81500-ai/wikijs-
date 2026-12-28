# Terraform / OpenTofu

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-terraform-opentofu.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Terraform : dernière version référencée dans les archives officielles, [1.17.3](https://releases.hashicorp.com/terraform/1.17.3/). OpenTofu : dernière publication vérifiée, [v1.13.13](https://github.com/opentofu/opentofu/releases/tag/v1.13.13) (2026-12-22). Ces deux outils ont des cycles de versions distincts.

[Guide officiel d’installation ou de téléchargement](https://developer.hashicorp.com/terraform/install) · [Historique, versions ou compatibilité](https://opentofu.org/docs/intro/install/).
- [Versions Terraform](https://github.com/hashicorp/terraform/releases)
- [Versions OpenTofu](https://github.com/opentofu/opentofu/releases)
- [Archives binaires Terraform](https://releases.hashicorp.com/terraform/)
- [OpenTofu en conteneur OCI](https://opentofu.org/docs/intro/install/docker/)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer Terraform ou OpenTofu séparément selon leurs guides, choisir et verrouiller la version, puis initialiser le projet et examiner le plan avant application.

Docker : OpenTofu fournit une image OCI et un guide dédié ; HashiCorp publie également une [image Terraform](https://hub.docker.com/r/hashicorp/terraform). Monter le répertoire du projet et gérer séparément les identifiants et l’état selon le guide choisi ; les deux projets et leurs versions sont distincts.

**Points de vigilance.** Deux projets distincts : vérifier compatibilité des configurations, fournisseurs et état avant migration. Le fichier d’état contient potentiellement des secrets.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète vise **OpenTofu 1.13.2 sur Debian 13 amd64**, antérieure à la 1.13.13 courante ; son installation APT ne fixe pas automatiquement cette version. Contrôler et épingler la version retenue selon le [guide OpenTofu 1.13 pour Debian](https://opentofu.org/docs/v1.13/intro/install/deb/). Les fiches Terraform ci-dessous concernent l'autre produit.
- [Terraform / OpenTofu](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-terraform-opentofu.md)
- [OpenTofu 1.13 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/120-deploiement-opentofu-1-13-debian-13.md)
- [OpenTofu Cadrer Version](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-cadrer-version.md)
- [OpenTofu Droits Minimaux](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-droits-minimaux.md)
- [OpenTofu Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-installer.md)
- [OpenTofu Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-limites.md)
- [OpenTofu Mise A Jour Rollback](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-mise-a-jour-rollback.md)
- [OpenTofu Projet Pilote](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-projet-pilote.md)
- [OpenTofu Proteger Etat](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-proteger-etat.md)
- [OpenTofu Verifier](../../01-fiches-simples/debian/13/vie-du-logiciel/opentofu/fiche-simple-vm-debian-13-opentofu-verifier.md)
- [Terraform Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-configurer.md)
- [Terraform Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-installer.md)
- [Terraform Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-mise-a-jour-retour-arriere.md)
- [Terraform Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-prerequis-limites.md)
- [Terraform Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-sauvegarder-restaurer.md)
- [Terraform Securiser Etat](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-securiser-etat.md)
- [Terraform Valider Recette](../../01-fiches-simples/debian/13/vie-du-logiciel/terraform/fiche-simple-vm-debian-13-terraform-valider-recette.md)
