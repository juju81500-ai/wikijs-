# HashiCorp Packer

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-packer.md)

## Versions et documentation


Jalons vérifiés dans les publications officielles : [v1.16.3](https://github.com/hashicorp/packer/releases/tag/v1.16.3) (2026-11-25), [v1.8.4](https://github.com/hashicorp/packer/releases/tag/v1.8.4) (2022-10-28), [v1.4.3](https://github.com/hashicorp/packer/releases/tag/v1.4.3) (2019-08-15).

[Guide officiel d’installation ou de téléchargement](https://developer.hashicorp.com/packer/install) · [Historique, versions ou compatibilité](https://github.com/hashicorp/packer/releases).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer le binaire ou le paquet officiel sur le poste de construction pris en charge ; initialiser les plugins nécessaires, valider le modèle HCL, puis construire une image sur le fournisseur choisi.

Docker : HashiCorp publie une [image Packer](https://hub.docker.com/r/hashicorp/packer), avec des variantes et plugins distincts. Monter les modèles nécessaires et fournir les accès au constructeur ciblé selon le guide ; cela ne fournit pas automatiquement un hyperviseur.

**Points de vigilance.** Le plugin, l’hyperviseur et l’image source ont leurs propres compatibilités. Garder les identifiants hors du modèle et vérifier l’intégrité des binaires.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Fiche simple générale Packer](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-packer.md).
- [Fiche complète complémentaire : builders VM et cloud, multi-OS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/packer-builders-vm-et-cloud-et-publication-dimages.md), distincte du pilote Debian 13 avec builder Docker ci-dessous. La version de Packer, des plugins et du builder doit être fixée et vérifiée pour chaque environnement.
- Le pilote HCL2 utilise `required_plugins` et `packer init` ; une contrainte minimale ne fige pas les versions. Consulter la [documentation officielle](https://developer.hashicorp.com/packer/docs/commands/init), sans supposer la création d'un fichier `.packer.lock.hcl`.
- [Administrer HashiCorp Packer sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/126-administration-packer-debian-13.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-cadrer-pilote.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-installer.md)
- [template](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-preparer-template.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-valider-template.md)
- [build local](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-build-local.md)
- [inspection](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-inspecter-artefact.md)
- [nettoyage et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/packer/fiche-simple-packer-debian-13-nettoyer-retour-arriere.md)
