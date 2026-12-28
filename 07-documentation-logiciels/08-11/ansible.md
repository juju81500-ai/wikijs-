# Ansible

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-ansible.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Les versions ci-dessous concernent le dépôt ansible-core, et non le paquet communautaire Ansible complet. La publication la plus récente vérifiée est [v2.22.1](https://github.com/ansible/ansible/releases/tag/v2.22.1) (2026-11-30). La branche 2.16 est en fin de vie depuis juillet 2025 ; ne pas prendre ses dernières versions de maintenance pour des versions actuelles.

La [matrice amont](https://docs.ansible.com/projects/ansible/latest/reference_appendices/release_and_maintenance.html#ansible-core-support-matrix) indique pour core 2.16 Python 3.10–3.12 sur le contrôle et Python 2.7 ou 3.6–3.12 sur la cible ; la branche est en fin de vie depuis juillet 2025, malgré des publications ultérieures. Core 2.22 requiert Python 3.13–3.15 sur le contrôle et accepte Python 3.9–3.15 sur la cible. La [fiche Debian 13](https://packages.debian.org/trixie/ansible-core) décrit son paquet de distribution, dont les correctifs et le cycle sont distincts.

[Guide officiel d’installation ou de téléchargement](https://docs.ansible.com/projects/ansible/latest/installation_guide/intro_installation.html) · [Historique, versions ou compatibilité](https://docs.ansible.com/projects/ansible/latest/reference_appendices/release_and_maintenance.html).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Sur le nœud de contrôle compatible, choisir la version de Python et installer ansible ou ansible-core conformément au guide ; créer un inventaire et tester la connexion aux machines gérées.

Conteneur : le guide des [Execution Environments](https://docs.ansible.com/projects/ansible/latest/getting_started_ee/index.html) décrit la construction et le test d’une image contenant le nœud de contrôle et ses dépendances. Les machines cibles restent distinctes.

**Points de vigilance.** Ansible et ansible-core ont des numéros et cycles différents ; Windows peut être cible, pas un nœud de contrôle natif pris en charge. Consulter les versions de Python et de plateformes supportées.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches ci-dessous ciblent **ansible-core sur Debian 13**, nœud de contrôle, avec version APT non figée ; elles ne valident pas les jalons amont sur Debian 13. Vérifier les versions Python des nœuds de contrôle et gérés dans la [matrice officielle](https://docs.ansible.com/projects/ansible/latest/reference_appendices/release_and_maintenance.html).
- [Ansible](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-simple-ansible.md)
- [Ansible Core](../../02-fiches-completes/debian/13/installation-deploiement/90-administration-ansible-core-debian-13.md)
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-cadrer-pilote.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-installer-core.md)
- [inventaire](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-preparer-inventaire.md)
- [connexion](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-valider-connexion.md)
- [playbook](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-valider-playbook.md)
- [secrets/collections](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-secrets-collections.md)
- [validation/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/ansible/fiche-simple-vm-debian-13-ansible-production-retour-arriere.md)
