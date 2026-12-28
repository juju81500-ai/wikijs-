# Python

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-python.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La dernière publication stable proposée par python.org est [Python 3.15.3](https://www.python.org/downloads/release/python-3153/) ; les branches précédentes restent accessibles séparément dans l’historique. Choisir la version selon le cycle de support et les dépendances du projet.

[Guide officiel d’installation ou de téléchargement](https://www.python.org/downloads/) · [Historique, versions ou compatibilité](https://www.python.org/doc/versions/).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Choisir l’installateur officiel ou le paquet système adapté à Windows, macOS ou Linux ; créer un environnement virtuel par projet et vérifier python --version avant installation de dépendances.

Docker : l’[image officielle Python](https://hub.docker.com/_/python) propose plusieurs versions et variantes. Choisir une étiquette adaptée au projet et construire une image reproductible ; cela ne modifie pas l’interpréteur de l’hôte.

**Points de vigilance.** Ne pas remplacer le Python utilisé par le système sans examiner ses dépendances. Les versions historiques peuvent être en fin de support et ne doivent pas être exposées.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- La fiche complète et les fiches simples ci-dessous utilisent Python 3 fourni par Debian 13, avec `venv` et `pipx` ; elles ne garantissent pas Python 3.14 ou 3.15. Vérifier la version candidate et les dépendances avant de changer d'interpréteur.
- [guide Python 3 avec venv/pipx](../../02-fiches-completes/debian/13/installation-deploiement/81-administration-python-3-debian-13-venv-pipx.md)
- [fiche simple de validation des environnements](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-valider-venv-pipx.md)
- [choisir le mode d'installation](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-choisir-mode.md)
- [installer Python et les outils Debian](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-installer-outils.md)
- [créer un environnement isolé pour un projet](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-venv-projet.md)
- [installer un outil CLI isolé avec pipx](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-pipx-outil.md)
- [contrôler et maintenir les dépendances](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-dependances.md)
- [exécuter un script d'administration avec les droits minimaux](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-script-admin.md)
- [vérifications de réception](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-reception.md)
