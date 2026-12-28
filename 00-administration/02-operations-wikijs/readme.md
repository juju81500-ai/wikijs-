# Opérations Wiki.js

[Retour à l'administration](../readme.md)

## Importer et synchroniser

- [Guide d'import Wiki.js 2.5.317 par SSH et Docker](guide-import-wikijs-2-5-317-par-ssh-docker.md).
- [Préparer un arbre d'import pour Git ou copier-coller](integration-wikijs-git.md) : export intermédiaire optionnel, distinct de la synchronisation directe du dépôt.
- [Publier sur GitHub avec Pack Master](../../tools/pack-master/readme.md#publier-ses-changements-sur-github) : sélection et confirmation avant publication.

## Maintenir et vérifier

- [Gestion des IDs d'import des commandes](gestion-ids-import.md) : contrôle des données `command_blocks`, sans rapport avec les IDs internes des pages Wiki.js.
- [Réinitialisation Wiki.js et stockage local](reinitialiser-wikijs-docker-et-stockage-local.md) : lire les précautions et sauvegarder avant toute opération.
- [Règles d'automatisation](script-et-regles-d-automatisation-wiki.js).

## Scripts et données

- [prepare-wikijs-import.py](prepare-wikijs-import.py) : prépare et contrôle les arbres d'import.
- [verify-command-import.py](verify-command-import.py) : contrôle l'export des commandes.
- [generer-glossaire-wikijs.py](generer-glossaire-wikijs.py) : génère les données locales du glossaire, sans import dans Wiki.js.
- [Glossaire JSON](glossaire-wikijs.json) et [glossaire CSV](glossaire-wikijs.csv).
