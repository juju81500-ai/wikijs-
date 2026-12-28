# FOG Project

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-fog-project.md)

## Versions et documentation

Attention : le guide d’installation lié décrit la branche 1.6. Pour 1.5, ouvrir le guide historique dédié ; pour une autre branche, sélectionner la documentation correspondante.

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Dernière publication officielle vérifiée : [1.8.1.30](https://github.com/FOGProject/fogproject/releases/tag/1.8.1.30) (2026-12-18). Elle remplace les références 1.7.1 et antérieures comme version courante ; [1.5.10.1734](https://github.com/FOGProject/fogproject/releases/tag/1.5.10.1734) reste un jalon de la branche historique 1.5.

[Guide officiel d’installation ou de téléchargement](https://docs.fogproject.org/en/latest/1.6/installation/server/install-fog-server/) · [Historique, versions ou compatibilité](https://github.com/FOGProject/fogproject/releases).
- [Installation historique 1.5](https://docs.fogproject.org/en/latest/1.5/installation/server/install-fog-server/)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Installer le serveur sur une distribution Linux prévue par le guide, récupérer le code de la version choisie puis exécuter l’installateur serveur. Préparer stockage des images, DHCP/PXE et réseau avant capture ou déploiement.

Docker : aucune méthode de serveur retenue ici ; les guides cités ciblent une installation Linux.

**Points de vigilance.** Le service DHCP existant ne doit pas entrer en conflit. Sauvegarder la base et les images ; vérifier le chemin de migration de 1.5 vers 1.6 avant modification.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples Debian 13 ci-dessous ne fixent pas une combinaison FOG/OS officiellement vérifiée. Le guide 1.6 ne valide pas les branches 1.5 ou 1.8 sur Debian 13 ; consulter la documentation de la branche et valider avant déploiement. Aucune fiche complète dédiée FOG identifiée dans le pack.
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-prerequis-limites.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-installer.md)
- [configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-configurer.md)
- [sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-securiser.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-valider.md)
- [sauvegarde et restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/fog-project/fiche-simple-vm-debian-13-fog-project-mise-a-jour-retour-arriere.md)
- [FOG Project](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-fog-project.md)
