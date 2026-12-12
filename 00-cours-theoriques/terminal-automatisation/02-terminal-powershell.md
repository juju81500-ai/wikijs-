# Débuter dans le terminal PowerShell

- **Tags** : `debutant`, `windows`, `powershell`, `terminal`

[Parcours](readme.md) · [Leçon précédente : Linux](01-terminal-linux.md)

## 1. Ouvrir et identifier PowerShell

Dans le menu Démarrer, chercher **PowerShell** ou ouvrir un onglet PowerShell dans Terminal Windows. Un compte ordinaire suffit ici. PowerShell est à la fois un interpréteur et un langage de script ; il existe **Windows PowerShell 5.1** et **PowerShell 7** (`pwsh`), qui peuvent coexister. Les exercices de ce parcours utilisent des commandes communes aux deux sous Windows.

```powershell
$PSVersionTable
```
👉 Explication : affiche notamment `PSVersion`. Noter le numéro avant de suivre une procédure pour une version donnée.

```powershell
Get-Location
```
👉 Explication : indique le dossier courant ; il sert de point de départ aux chemins relatifs.

## 2. Cmdlets, paramètres et aide

Une **cmdlet** est généralement nommée `Verbe-Nom`, par exemple `Get-ChildItem`. Un paramètre commence par `-` et peut recevoir une valeur.

```powershell
Get-Help Get-ChildItem -Examples
```
👉 Explication : demande des exemples de la commande. Selon l'installation, l'aide détaillée locale peut être absente ; utiliser alors `Get-Help Get-ChildItem -Online` si l'accès Internet est autorisé.

```powershell
Get-Command Get-*
```
👉 Explication : recherche les commandes dont le nom commence par `Get-` ; la liste exacte varie selon les modules installés.

## 3. Dossiers, fichiers et chemins

```powershell
Set-Location -LiteralPath $HOME
```
👉 Explication : se place dans le dossier personnel. `-LiteralPath` traite le chemin comme un nom littéral plutôt que comme un motif.

```powershell
Get-ChildItem -LiteralPath $HOME -Force
```
👉 Explication : liste le contenu du dossier personnel ; `-Force` inclut des éléments cachés accessibles. Cela ne modifie aucun fichier.

Sur Windows, un chemin absolu peut ressembler à `C:\Users\Camille\Documents` ; un chemin relatif part du dossier courant. `$HOME` évite de deviner le nom du compte. Mettre un chemin avec des espaces entre guillemets.

## 4. Variables et objets

```powershell
$Prenom = 'Camille'
"Bonjour $Prenom"
```
👉 Explication : `$Prenom` stocke une valeur. Dans des guillemets doubles, PowerShell développe la variable ; dans des guillemets simples, il affiche le texte littéral.

Contrairement à un simple flux de texte, le tube PowerShell transmet en général des **objets** avec des propriétés. On peut les sélectionner ou les filtrer sans découper manuellement chaque ligne.

```powershell
Get-ChildItem -LiteralPath $HOME | Select-Object Name, Length
```
👉 Explication : liste les objets du dossier personnel puis affiche leurs propriétés `Name` et `Length`. La taille d'un dossier peut être vide.

```powershell
Get-ChildItem -LiteralPath $HOME -File | Where-Object { $_.Length -gt 1024 } | Select-Object Name, Length
```
👉 Explication : `$_` est l'objet courant ; `-gt` signifie « supérieur à ». Ici on ne garde que les fichiers de plus de 1 024 octets.

## 5. Conditions et boucles

```powershell
if (Test-Path -LiteralPath $HOME -PathType Container) {
    'Le dossier personnel existe.'
} else {
    'Dossier personnel introuvable.'
}
```
👉 Explication : `Test-Path` vérifie le chemin ; `if` choisit le bloc correspondant.

```powershell
foreach ($Jour in @('lundi', 'mardi', 'mercredi')) {
    "Jour : $Jour"
}
```
👉 Explication : `@(...)` forme une liste ; la boucle traite chaque valeur.

## 6. Erreurs et redirections

Une cmdlet peut signaler une erreur **non bloquante** et continuer ; `-ErrorAction Stop` permet de la traiter avec `try` / `catch`. Un programme externe a son propre code de sortie disponible dans `$LASTEXITCODE` après son exécution ; ne pas le confondre avec `$?`, qui reflète la réussite de la dernière opération.

Comme dans Bash, `>` peut écraser un fichier et `>>` ajouter à sa fin. Les autorisations Windows, les lecteurs et les chemins diffèrent de Linux ; ne pas transposer les exemples aveuglément.

**À retenir** : lire l'aide, observer les objets, tester le chemin et comprendre les effets avant exécution. Continuer avec [l'atelier PowerShell](04-automatiser-powershell.md).

Sources : [découverte PowerShell](https://learn.microsoft.com/fr-fr/powershell/scripting/learn/ps101/01-getting-started) et [documentation PowerShell](https://learn.microsoft.com/fr-fr/powershell/).
