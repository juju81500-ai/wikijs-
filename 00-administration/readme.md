# Administration du pack

Retrouvez ici les documents et outils pour organiser le pack, gérer Wiki.js et contrôler les fiches. Les documents restent à leurs emplacements actuels.

## Accès rapide

| Besoin | Où aller ? |
|---|---|
| Créer ou organiser une fiche | [Gouvernance et architecture](01-gouvernance-architecture/readme.md) |
| Retrouver un sujet ou suivre une nouvelle fiche | [Suivi des sujets et logiciels](04-referentiels-mapping/suivi-sujets-logiciels.md) |
| Importer le contenu ou gérer Wiki.js | [Opérations Wiki.js](02-operations-wikijs/readme.md) |
| Vérifier une fiche ou consulter les tests | [Qualité et tests](03-qualite-tests/readme.md) |
| Consulter les matrices, compatibilités et mappings | [Référentiels et mapping](04-referentiels-mapping/readme.md) |
| Retrouver un ancien document | [Archives](90-archives/readme.md) — documents remplacés ou obsolètes |

## GitHub et Wiki.js

- [Publier des changements sur GitHub](../tools/pack-master/readme.md#publier-ses-changements-sur-github) : sélection des fichiers, aperçu, contrôles et confirmation.
- [Préparer un arbre d'import Wiki.js pour Git ou copier-coller](02-operations-wikijs/integration-wikijs-git.md) : méthode avec export intermédiaire ; ne pas confondre avec la synchronisation directe du dépôt.
- [Guide d'import par SSH et Docker](02-operations-wikijs/guide-import-wikijs-2-5-317-par-ssh-docker.md).
- [Retour à l'accueil du pack](../readme.md).

## Scripts et rétrocompatibilité

Les scripts actifs sont dans les dossiers `02-` et `03-`. Des wrappers aux anciens chemins (`00-administration/prepare-wikijs-import.py`, `verify-command-import.py`, `verify-wiki.py`) délèguent aux scripts actifs : les anciennes commandes continuent de fonctionner.

```bash
python3 00-administration/03-qualite-tests/verify-wiki.py .
python3 00-administration/02-operations-wikijs/prepare-wikijs-import.py --check
python3 00-administration/02-operations-wikijs/prepare-wikijs-import.py --manual --check
python3 00-administration/03-qualite-tests/check-links.py .
```

L'outil [`pack-master.py`](../tools/pack-master/readme.md) contrôle les fiches et liens puis vérifie, sur demande, les sources publiques. Wiki.js synchronisant directement le dépôt Git, la commande `check` ne produit aucun export. `refresh` reste disponible uniquement pour générer un arbre d'import manuel optionnel.

Les arbres `export/` sont facultatifs et ne sont pas suivis dans ce flux. Après une modification documentaire, lancer `python3 tools/pack-master/pack-master.py check`.

Les contrôles `--check` nécessitent des arbres déjà générés. Pour créer l'arbre manuel et son manifeste dans un dossier vide, lancer `python3 00-administration/02-operations-wikijs/prepare-wikijs-import.py --manual` ; utiliser `--output` pour choisir un autre dossier. Le mode standard se génère de la même façon sans `--manual`. Ne pas utiliser `--refresh` sur un dossier contenant des fichiers à conserver : il supprime les pages Markdown devenues obsolètes dans cet arbre.

## Conventions de nommage

- Dossiers de ce répertoire : `NN-Nom-Par-Role`, préfixe numérique à deux chiffres, `90-` réservé aux archives.
- Documents : `Sujet_En_Snake_Case.md`, sans date ni numéro de version dans le nom ; la version vit dans le contenu. Un document remplacé est archivé, pas renommé.
- Scripts : `verbe_objet.py` en minuscules, avec une ligne de documentation en tête ; tout déplacement laisse un wrapper à l'ancien chemin.
- Mappings : fichiers CSV séparés par `;`, nommés `mapping_*` (référentiel vivant) ou `deplacements_vN_*` (historique d'un déplacement).
- Liens internes : chemins relatifs, entre chevrons `<...>` si le nom contient espaces ou parenthèses.
- Aucun secret, mot de passe ou clé dans ce dossier : ils restent sur le serveur de l'administrateur, accessibles aux seules personnes autorisées.

## Maintenance périodique

À chaque ajout ou déplacement :
1. Placer le document dans le dossier correspondant à son rôle ; mettre à jour l'index de cette rubrique.
2. Lancer les quatre contrôles de la section « Scripts » et corriger tout écart avant de valider.

Chaque trimestre :
1. Relire les documents des dossiers `01-` à `04-` ; archiver dans `90-archives/` ceux remplacés (ajouter une ligne à l'[index des archives](90-archives/readme.md) : origine, remplaçant, raison).
2. Vérifier la fraîcheur des versions d'OS dans la [compatibilité des versions](04-referentiels-mapping/compatibilite-versions-os-paquets-base.md) et la matrice de contrôle.
3. Vérifier que la racine du dossier ne contient que `readme.md` et les wrappers.
4. Relancer `python3 tools/pack-master/pack-master.py check` après tout changement documentaire ; Wiki.js récupère les sources depuis Git.
