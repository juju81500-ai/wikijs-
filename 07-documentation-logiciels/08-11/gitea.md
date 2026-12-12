# Gitea

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-gitea.md)

## Versions et documentation


Jalons vérifiés dans les publications officielles : [v28.4.0](https://github.com/go-gitea/gitea/releases/tag/v28.4.0) (2026-11-15), [v1.22.2](https://github.com/go-gitea/gitea/releases/tag/v1.22.2) (2024-09-05), [v1.16.6](https://github.com/go-gitea/gitea/releases/tag/v1.16.6) (2022-04-20).

[Guide officiel d’installation ou de téléchargement](https://docs.gitea.com/installation/install-with-docker) · [Historique, versions ou compatibilité](https://github.com/go-gitea/gitea/releases).
- [Installation par binaire](https://docs.gitea.com/installation/install-from-binary)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Avec Docker ou Compose, préparer les volumes et la base, publier les ports nécessaires, puis réaliser l’assistant initial. Le guide officiel propose également une installation par binaire.

Docker : guide officiel dédié et option binaire autonome liés ci-dessous.

**Points de vigilance.** Sauvegarder base, dépôts et configuration ensemble ; sélectionner dans la documentation la version correspondant au serveur, et lire les étapes intermédiaires de mise à niveau.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples Debian 13 ci-dessous concernent le serveur et non une version figée. Pour un déploiement historique 1.22, consulter son [guide Docker 1.22](https://docs.gitea.com/1.22/installation/install-with-docker/) plutôt que la documentation courante ; la compatibilité des autres combinaisons version/OS reste à vérifier. Aucune fiche complète dédiée Gitea identifiée dans le pack.
- [Gitea](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-gitea.md)
- [Gitea Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-configurer.md)
- [Gitea Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-installer.md)
- [Gitea Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-mise-a-jour-retour-arriere.md)
- [Gitea Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-prerequis-limites.md)
- [Gitea Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-sauvegarder-restaurer.md)
- [Gitea Securiser TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-securiser-tls.md)
- [Gitea Valider Recette](../../01-fiches-simples/debian/13/vie-du-logiciel/gitea/fiche-simple-vm-debian-13-gitea-valider-recette.md)
