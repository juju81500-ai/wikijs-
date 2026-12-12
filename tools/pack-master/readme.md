# pack-master — CLI « tout-en-un »

Outil en bibliothèque standard Python (3.9+), sans dépendance tierce. Il détecte la racine du pack
(dossier contenant `00-administration/03-qualite-tests/verify-wiki.py`) et **invoque** les scripts existants de
`00-administration/` par sous-processus, sans les copier ni les déplacer.

```bash
python3 tools/pack-master/pack-master.py <commande> [options]
```

| Commande | Action |
|---|---|
| `check` | Vérifie les fiches source avec `verify-wiki.py` et les liens Markdown avec `check-links.py`. Ne crée aucun export. |
| `refresh` | Génère les arbres d'import Wiki.js optionnels avec `prepare-wikijs-import.py`. Écrit dans `export/`; ne pas lancer si Wiki.js synchronise directement le dépôt GitHub. |
| `sources` | Liste les URL du manifeste ; avec `--test`, les interroge en HTTPS. |
| `all` | `check` puis test des sources publiques. Aucun export n'est généré. |
| `publish` | Après sélection et confirmation, contrôle le pack, crée un commit et le pousse sur GitHub ; les fichiers restent sur le PC. |

Options de `sources`/`all` : `--manifest FICHIER` (défaut `sources.json`), `--timeout S` (10),
`--max-bytes N` (1 048 576), `--method HEAD|GET` (HEAD), `--only ID` (répétable).
Code retour non nul si une source répond ≥ 400 ou échoue.

## Garanties de `sources`

- Uniquement HTTPS `GET`/`HEAD` ; HTTP et redirections hors HTTPS refusés ; certificat et nom d'hôte vérifiés.
- Timeout et taille bornés ; le corps (GET) est lu par blocs, compté puis jeté : **rien n'est stocké**,
  aucun texte n'est affiché, aucune ingestion ni reproduction de contenu.
- Aucune donnée privée, cookie, jeton ou secret envoyé (seul un `User-Agent` générique).
- Sortie : status, URL finale, type de contenu, longueur.
- Les URL du manifeste sont validées : HTTPS, sans identifiants, requête ni fragment.

## Utilisation directe avec GitHub

Quand Wiki.js synchronise la branche GitHub, les dossiers source (`01-fiches-simples`,
`02-fiches-completes`, etc.) sont la source de vérité. Aucun dossier `export/` n'est nécessaire.
Utiliser `check` avant de pousser ; ne lancer `refresh` que pour un besoin explicite d'import
manuel ou d'arbre intermédiaire.

## Publier ses changements sur GitHub

Cette opération est **volontaire et semi-automatique** : une seule commande effectue les contrôles,
le commit puis le push, mais elle ne surveille pas le PC en arrière-plan. Les commandes locales
existantes restent disponibles et ne publient rien automatiquement. Ne pas utiliser cette commande
si les fichiers ou commits à envoyer n'ont pas été relus.

1. Travailler dans son dépôt local sur la branche souhaitée et vérifier le dépôt `origin` avec
   `git remote -v`. Il doit pointer vers le bon dépôt GitHub ; une authentification Git avec droit
   d'écriture est nécessaire. Le script accepte une seule URL de push GitHub HTTPS ou SSH, sans
   identifiants dans l'URL.
2. Consulter `git status --short`, puis sélectionner **uniquement** les fichiers que l'on accepte de
   publier, par exemple `git add -- chemin/vers/ma-fiche.md`. Contrôler leur contenu avec
   `git diff --cached` : ne jamais sélectionner de secrets ou de données privées. Les fichiers ignorés
   ne sont pas publiés automatiquement.
3. Cette commande exige qu'il ne reste **aucun fichier non suivi non ignoré ni modification suivie
   non sélectionnée**, pour que les contrôles portent sur le même état que le commit. Traiter ces
   changements séparément, sans les supprimer ni les ajouter à l'aveugle. Un autre clone propre peut
   aussi être utilisé.
4. Afficher l'aperçu sans rien publier :

   ```bash
   python3 tools/pack-master/pack-master.py publish -m "Mise à jour de la documentation"
   ```

5. Si l'aperçu, le contenu sélectionné, la branche et le dépôt distant sont corrects :

   ```bash
   python3 tools/pack-master/pack-master.py publish -m "Mise à jour de la documentation" --confirmer
   ```

Le script exécute `check`, crée un commit à partir des fichiers déjà sélectionnés puis pousse la
branche courante vers la branche GitHub de même nom, sans forcer. Un push envoie également les
**commits locaux précédents pas encore présents sur GitHub** : les vérifier avant confirmation.
Aucune synchronisation dans l'autre sens, fusion ou suppression locale n'est effectuée. Wiki.js
ne se mettra à jour que si son stockage Git est configuré pour suivre ce dépôt et cette branche.

Si les contrôles ou le commit échouent, aucun push n'est effectué. Si le push échoue, le commit
reste sur le PC : lire l'erreur, vérifier l'authentification et l'état distant, puis pousser ce
commit après résolution. Un rejet non-fast-forward ou une branche protégée ne doit pas être
contourné par un push forcé. Le script ne détecte pas automatiquement tous les secrets et ne doit
pas être programmé sans revue humaine.

## Glossaire Wiki.js 3

```bash
python3 00-administration/02-operations-wikijs/generer-glossaire-wikijs.py
```

Cette commande régénère les fichiers JSON et CSV suivis à partir du glossaire Markdown. Elle
ne se connecte pas à Wiki.js et n'y crée aucun terme : le glossaire de Wiki.js 3 est distinct
de la page Markdown, propre à chaque site et langue. La [documentation Wiki.js](https://docs.js.wiki/guide/glossary)
décrit la création des termes dans l'interface et la syntaxe des liens. Vérifier les termes
et leurs liens sur une instance de test avant de les reproduire en production ; aucun import
automatique par ces fichiers n'est validé ici.

L'[API REST Wiki.js 3](https://docs.js.wiki/dev/api) expose la création d'un terme à la fois
sur `/_api/sites/{siteId}/glossary`. Les exports du pack ne sont **pas** des corps de requête
compatibles directement : l'API attend notamment `documentationPath` sans préfixe de langue,
`documentationLabel` et `references`, tandis que l'export contient `documentationPage`,
`linkLabel` et `externalReferences`. L'API attend aussi des UUID de termes déjà créés dans
`relatedTerms`, pas leurs noms. Voir le [schéma Wiki.js 3.7.0](https://github.com/requarks/wiki/blob/3.7.0/backend/api/schemas/glossary.ts)
et les [routes du glossaire](https://github.com/requarks/wiki/blob/3.7.0/backend/api/glossary.ts).
Il faut sélectionner le bon site et la bonne langue, vérifier les droits et gérer les conflits
de noms ; ne pas envoyer ces exports tels quels à une instance.

## Manifeste `sources.json`

```json
{"version": 1, "sources": [{"id": "zentssr", "name": "ZenTSSR", "url": "https://zentssr.com/"}]}
```

Sources d'origine (`idee-incorporer-en-attente/reorganisation-fichier`) : GitHub kipit/nivvlem-tssr,
zentssr.com, stephane-robert.info, jousseaume.online. Ce sont des références à vérifier ; toute
intégration de leur contenu doit rester manuelle et respecter leurs licences.

## Tests

```bash
python3 -m unittest discover -s tools/pack-master/tests -v
```

Les tests utilisent un serveur HTTP local (loopback, via un paramètre interne non exposé au CLI) et des mocks.
