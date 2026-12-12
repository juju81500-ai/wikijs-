# Atelier : écrire et vérifier un script Bash

- **Tags** : `debutant`, `linux`, `bash`, `script`, `automatisation`

[Parcours](readme.md) · [Bases Linux](01-terminal-linux.md) · [Atelier PowerShell](04-automatiser-powershell.md)

## 1. Quel problème résout-on ?

Un **script** est un fichier texte contenant des instructions exécutées dans l'ordre. Notre premier script crée un dossier `notes` et un fichier d'exemple dans `~/atelier-terminal`. Il refuse d'écraser le fichier si celui-ci existe déjà. Un second script contrôle le résultat indépendamment.

Il faut un Linux avec Bash, les utilitaires `mkdir` et `cmp`, le droit d'écrire dans son dossier personnel et un éditeur de texte. On ne touche ni aux comptes, ni aux services, ni aux fichiers système. Si `~/atelier-terminal` existe déjà et contient des données, choisir un autre nom dans **les deux scripts**.

## 2. Préparer l'atelier

```bash
mkdir -p -- "$HOME/atelier-terminal"
```
👉 Explication : crée le dossier personnel de travail s'il n'existe pas. `--` marque la fin des options ; vérifier le nom choisi avant d'exécuter.

```bash
ls -ld -- "$HOME/atelier-terminal"
```
👉 Explication : affiche le dossier créé. Si une erreur de droits apparaît, s'arrêter et la comprendre au lieu d'utiliser `sudo`.

Ouvrir un éditeur de texte, par exemple `nano "$HOME/atelier-terminal/creer.sh"` si Nano est installé. Copier le bloc suivant **dans le fichier**, enregistrer puis quitter. Dans Nano : `Ctrl+O`, `Entrée`, puis `Ctrl+X`. Les noms des variables et les valeurs sont regroupés en haut pour être faciles à adapter.

## 3. Script de création : `creer.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail
set -o noclobber

DOSSIER="$HOME/atelier-terminal"
SOUS_DOSSIER="$DOSSIER/notes"
FICHIER="$SOUS_DOSSIER/bienvenue.txt"
MESSAGE='Bonjour, ceci est mon atelier.'

mkdir -p -- "$SOUS_DOSSIER"
printf '%s\n' "$MESSAGE" > "$FICHIER"
printf 'Création réussie : %s\n' "$FICHIER"
```
👉 Explication : le shebang indique l'interpréteur pour une exécution directe. `set -euo pipefail` demande notamment l'arrêt sur plusieurs erreurs et sur variable non définie, mais ne détecte pas tous les problèmes ; `noclobber` refuse d'écraser un fichier existant avec `>`. `mkdir -p` crée le sous-dossier ; `printf` écrit le message et un saut de ligne. Si le fichier existe, le script échoue sans le remplacer.

Contrôler d'abord la syntaxe ; ce contrôle **n'exécute pas** le script :

```bash
bash -n "$HOME/atelier-terminal/creer.sh"
```
👉 Explication : aucune sortie et un code `0` indiquent une syntaxe acceptée, pas que les actions sont sûres ou réussiront.

Après lecture, lancer le script :

```bash
bash "$HOME/atelier-terminal/creer.sh"
```
👉 Explication : Bash lit et exécute le fichier sans nécessiter `chmod +x`. La ligne « Création réussie » indique que les commandes précédentes ont abouti ; vérifier ensuite indépendamment.

## 4. Script distinct de vérification : `verifier.sh`

Créer et enregistrer `~/atelier-terminal/verifier.sh` dans l'éditeur avec ce contenu :

```bash
#!/usr/bin/env bash
set -euo pipefail

DOSSIER="$HOME/atelier-terminal"
SOUS_DOSSIER="$DOSSIER/notes"
FICHIER="$SOUS_DOSSIER/bienvenue.txt"
MESSAGE_ATTENDU='Bonjour, ceci est mon atelier.'

if [[ ! -d "$SOUS_DOSSIER" ]]; then
  printf 'ERREUR : dossier absent : %s\n' "$SOUS_DOSSIER" >&2
  exit 1
fi

if [[ ! -f "$FICHIER" ]]; then
  printf 'ERREUR : fichier absent : %s\n' "$FICHIER" >&2
  exit 1
fi

if ! printf '%s\n' "$MESSAGE_ATTENDU" | cmp -s -- - "$FICHIER"; then
  printf 'ERREUR : contenu différent : %s\n' "$FICHIER" >&2
  exit 1
fi

printf 'OK : dossier, fichier et contenu vérifiés.\n'
```
👉 Explication : `-d` teste le dossier, `-f` un fichier ordinaire et `cmp` compare exactement le contenu, saut de ligne compris. `>&2` envoie l'erreur sur la sortie d'erreur ; `exit 1` signale un échec.

```bash
bash -n "$HOME/atelier-terminal/verifier.sh"
```
👉 Explication : vérifie la syntaxe du second fichier sans l'exécuter.

```bash
bash "$HOME/atelier-terminal/verifier.sh"
```
👉 Explication : le résultat attendu est `OK : dossier, fichier et contenu vérifiés.`. Si ce n'est pas le cas, lire l'erreur et ne pas supposer que la création a réussi.

## 5. Essais et compréhension

1. Relancer `creer.sh` : il doit signaler que le fichier existe et ne pas l'écraser. Relancer `verifier.sh` : le contenu doit rester correct.
2. Modifier `MESSAGE_ATTENDU` dans le fichier de vérification, puis le lancer : une erreur de contenu est attendue. Remettre ensuite le texte initial.
3. Créer un deuxième atelier en changeant `DOSSIER` dans **les deux** scripts et répéter les tests. Ne jamais viser un dossier contenant des données importantes.

Ces scripts font une opération locale simple. Les permissions, les liens symboliques, les processus simultanés et les données de production nécessitent une conception et des tests adaptés. Conserver les fichiers du laboratoire ; pour les retirer plus tard, vérifier leur contenu et leur emplacement dans le gestionnaire de fichiers avant toute suppression.

Source : [manuel Bash — commandes et options](https://www.gnu.org/software/bash/manual/bash.html).
