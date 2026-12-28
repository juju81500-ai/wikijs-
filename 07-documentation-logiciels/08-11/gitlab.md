# GitLab

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-gitlab.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La dernière version mensuelle publiée vérifiée est GitLab [19.7](https://docs.gitlab.com/releases/19/gitlab-19-7-released/) ; la 19.8 est indiquée comme publication à venir et n’est donc pas présentée comme disponible. L’index des correctifs répertorie notamment [19.6.4](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-4-released/) (2026-12-15) pour une branche antérieure. GitLab.com applique ses mises à jour séparément de l’auto-hébergement.

[Guide officiel d’installation ou de téléchargement](https://docs.gitlab.com/install/docker/installation/) · [Historique, versions ou compatibilité](https://docs.gitlab.com/update/upgrade_paths/).
- [Installation par paquets Linux](https://docs.gitlab.com/install/package/)
- [Notes GitLab 19 (série courante)](https://docs.gitlab.com/releases/19/)
- [Notes GitLab 18 (historique)](https://docs.gitlab.com/releases/18/)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Pour l’auto-hébergement, suivre le guide Docker officiel ou celui des paquets Linux, préparer DNS, stockage et certificats puis réaliser la configuration initiale.

Docker : guide officiel dédié ; ne pas oublier les volumes de configuration, journaux et données.

Selon la [matrice officielle des paquets Linux](https://docs.gitlab.com/install/package/), Debian 12 commence à GitLab CE/EE 16.1.0 et Debian 13 à 18.5.0 ; Ubuntu 24.04 commence à 17.1.0. Ces seuils concernent les paquets GitLab, pas la compatibilité des images Docker ni une garantie pour toutes les versions futures.

**Points de vigilance.** Les chemins de mise à jour imposent parfois des versions intermédiaires : planifier et tester la restauration de la sauvegarde ; distinguer GitLab.com et GitLab Self-Managed.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous visent GitLab CE par paquet officiel sur Debian 13 ; `19.X.Y` est un exemple à remplacer par une version disponible et compatible (19.7 est la dernière série mensuelle publiée au contrôle). Le seuil 18.5.0 de la matrice concerne la compatibilité minimale Debian 13, pas la version courante. Aucune fiche complète dédiée GitLab identifiée dans le pack.
- [GitLab](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-gitlab.md)
- [GitLab CE Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-configurer.md)
- [GitLab CE Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-installer.md)
- [GitLab CE Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-mise-a-jour-retour-arriere.md)
- [GitLab CE Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-prerequis-limites.md)
- [GitLab CE Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-sauvegarder-restaurer.md)
- [GitLab CE Securiser TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-securiser-tls.md)
- [GitLab CE Valider Recette](../../01-fiches-simples/debian/13/vie-du-logiciel/gitlab/fiche-simple-vm-debian-13-gitlab-ce-valider-recette.md)
