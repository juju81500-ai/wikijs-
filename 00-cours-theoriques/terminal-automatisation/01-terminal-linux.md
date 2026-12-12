# Débuter dans le terminal Linux avec Bash

- **Tags** : `debutant`, `linux`, `terminal`, `bash`

[Parcours](readme.md) · [Leçon suivante : PowerShell](02-terminal-powershell.md)

## 1. Comprendre ce que l'on utilise

Le **terminal** est une fenêtre de dialogue. Le **shell** lit la commande et la fait exécuter. Ici nous utilisons **Bash** ; Linux fournit aussi d'autres shells. Une commande a souvent la forme `programme option argument` : l'option modifie le comportement et l'argument désigne l'objet de l'action.

```bash
bash --version
```
👉 Explication : affiche la version de Bash. Les détails affichés dépendent du système.

```bash
whoami
```
👉 Explication : affiche le compte effectif qui exécute la commande. Ne pas confondre son compte avec l'administrateur `root`.

## 2. Se repérer dans les dossiers

Un chemin **absolu** part de `/` ; un chemin **relatif** part du dossier courant. `~` représente le dossier personnel, `.` le dossier courant et `..` son parent. Les noms Linux distinguent généralement les majuscules des minuscules.

```bash
pwd
```
👉 Explication : affiche le chemin du dossier courant ; noter son résultat avant de changer de dossier.

```bash
ls -la
```
👉 Explication : liste les entrées, y compris les noms commençant par un point. `-l` affiche des détails et `-a` inclut les entrées cachées.

```bash
cd ~
```
👉 Explication : retourne dans le dossier personnel. `cd` ne crée ni ne supprime de dossier.

Un chemin avec des espaces doit être entouré de guillemets : `cd "$HOME/Mon dossier"`. La touche `Tab` peut compléter un nom ; les flèches rappellent des commandes précédentes. Relire avant de valider.

## 3. Lire sans modifier

```bash
printf '%s\n' "Bonjour $USER"
```
👉 Explication : affiche un texte ; `$USER` est une variable d'environnement habituellement renseignée. Les guillemets doubles conservent les espaces tout en permettant son remplacement.

```bash
cat /etc/os-release
```
👉 Explication : lit les informations de distribution. `cat` affiche le contenu, sans le modifier.

```bash
man ls
```
👉 Explication : ouvre le manuel de `ls` s'il est installé ; `q` quitte le lecteur. À défaut, essayer `ls --help`.

## 4. Fichiers et flux

Une commande produit généralement une sortie normale et peut produire une sortie d'erreur. Le tube `|` transmet la sortie de gauche à l'entrée de droite ; ce n'est pas une sauvegarde.

```bash
printf '%s\n' 'pomme' 'poire' | grep 'po'
```
👉 Explication : `printf` produit deux lignes ; `grep` affiche celles qui contiennent `po`.

`>` écrit dans un fichier **en écrasant son contenu** ; `>>` ajoute à la fin. Vérifier le chemin avant de les utiliser. `2>` redirige les erreurs ; `2>&1` les dirige vers la même destination que la sortie normale.

## 5. Variables, conditions et boucles

```bash
prenom='Camille'
printf 'Bonjour %s\n' "$prenom"
```
👉 Explication : l'affectation ne contient pas d'espace autour de `=`. `$prenom` lit la valeur ; les guillemets protègent notamment les espaces.

```bash
if [ -d "$HOME" ]; then
  printf '%s\n' 'Le dossier personnel existe.'
else
  printf '%s\n' 'Dossier personnel introuvable.'
fi
```
👉 Explication : `if` choisit une branche ; `-d` teste un dossier, les espaces autour de `[` et `]` sont nécessaires.

```bash
for nom in lundi mardi mercredi; do
  printf 'Jour : %s\n' "$nom"
done
```
👉 Explication : la boucle répète l'affichage pour chaque mot. `do` commence le bloc et `done` le termine.

Une commande retourne un **code de sortie** : en général `0` signifie succès, un autre nombre indique une erreur. `echo "$?"` montre celui de la dernière commande exécutée ; le lire immédiatement.

## 6. Droits et précautions

`ls -l` affiche notamment les droits `r` lecture, `w` écriture et `x` exécution ou traversée d'un dossier. `sudo` exécute une commande avec des droits élevés après autorisation : il n'est pas nécessaire pour les exercices. Ne pas lancer une commande destructive ou un script téléchargé sans comprendre ses effets et sa cible.

**À retenir** : identifier le dossier courant, citer les chemins avec espaces, lire l'aide et vérifier le résultat. Pour écrire un vrai script, passer à [l'atelier Bash](03-automatiser-bash.md).

Source : [manuel officiel GNU Bash](https://www.gnu.org/software/bash/manual/bash.html).
