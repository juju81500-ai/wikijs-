# Atelier : écrire et vérifier un script PowerShell

- **Tags** : `debutant`, `windows`, `powershell`, `script`, `automatisation`

[Parcours](readme.md) · [Bases PowerShell](02-terminal-powershell.md) · [Atelier Bash](03-automatiser-bash.md)

## 1. Objectif et préparation

Nous allons créer un dossier et un fichier dans le profil personnel Windows, puis vérifier leur existence et leur contenu avec un **autre script**. Les exemples ciblent Windows PowerShell 5.1 et PowerShell 7 sur Windows, avec un compte ordinaire. Ne pas utiliser de console administrateur. Choisir un autre nom dans les deux scripts si `atelier-terminal` contient déjà des données.

Dans PowerShell, créer le répertoire où enregistrer les scripts :

```powershell
New-Item -Path (Join-Path $HOME 'atelier-terminal') -ItemType Directory -Force
```
👉 Explication : `Join-Path` assemble le chemin ; `New-Item` crée le dossier. `-Force` permet de réutiliser un dossier existant : vérifier son contenu avant de continuer.

```powershell
Get-Item -LiteralPath (Join-Path $HOME 'atelier-terminal')
```
👉 Explication : affiche le dossier de travail. En cas d'erreur de droits, s'arrêter et comprendre l'erreur sans élévation.

Ouvrir le Bloc-notes, copier le bloc suivant et l'enregistrer sous `creer.ps1` dans `atelier-terminal` : choisir **Tous les fichiers** dans la boîte d'enregistrement pour éviter `creer.ps1.txt`, et l'encodage UTF-8. Les variables à adapter sont visibles au début du script.

## 2. Script de création : `creer.ps1`

```powershell
$ErrorActionPreference = 'Stop'

$Dossier = Join-Path $HOME 'atelier-terminal'
$SousDossier = Join-Path $Dossier 'notes'
$Fichier = Join-Path $SousDossier 'bienvenue.txt'
$Message = 'Bonjour, ceci est mon atelier.'

if (-not (Test-Path -LiteralPath $SousDossier -PathType Container)) {
    New-Item -Path $SousDossier -ItemType Directory -ErrorAction Stop | Out-Null
}

if (Test-Path -LiteralPath $Fichier) {
    throw "Le fichier existe deja : $Fichier. Il ne sera pas ecrase."
}

New-Item -Path $Fichier -ItemType File -Value $Message -ErrorAction Stop | Out-Null
Write-Output "Creation reussie : $Fichier"
```
👉 Explication : `$ErrorActionPreference` demande l'arrêt sur les erreurs PowerShell concernées. `Join-Path` construit les chemins. `Test-Path` vérifie les éléments ; `throw` arrête le script si le fichier existe ; `New-Item` crée le fichier sans `-Force`. `Out-Null` masque l'objet retourné par la création, pas ses erreurs.

Avant de lancer un script, lire son contenu. Depuis la fenêtre PowerShell, exécuter :

```powershell
& (Join-Path $HOME 'atelier-terminal\creer.ps1')
```
👉 Explication : `&` lance le fichier dont le chemin est entre parenthèses. Le message de réussite indique que la création s'est terminée ; une vérification séparée reste nécessaire.

Si l'exécution est bloquée, lire le message et consulter `Get-ExecutionPolicy -List` et la [documentation Microsoft sur les stratégies](https://learn.microsoft.com/fr-fr/powershell/module/microsoft.powershell.core/about/about_execution_policies). Ne pas désactiver la stratégie de sécurité de l'organisation pour contourner l'erreur ; demander l'autorisation ou utiliser un environnement de laboratoire approprié.

## 3. Script distinct de vérification : `verifier.ps1`

Dans le Bloc-notes, enregistrer ce second bloc sous `verifier.ps1` dans le même dossier. Les valeurs doivent correspondre à celles du script de création.

```powershell
$ErrorActionPreference = 'Stop'

$Dossier = Join-Path $HOME 'atelier-terminal'
$SousDossier = Join-Path $Dossier 'notes'
$Fichier = Join-Path $SousDossier 'bienvenue.txt'
$MessageAttendu = 'Bonjour, ceci est mon atelier.'

if (-not (Test-Path -LiteralPath $SousDossier -PathType Container)) {
    throw "Dossier absent : $SousDossier"
}

if (-not (Test-Path -LiteralPath $Fichier -PathType Leaf)) {
    throw "Fichier absent : $Fichier"
}

$Contenu = Get-Content -LiteralPath $Fichier -Raw -ErrorAction Stop
if ($Contenu.TrimEnd("`r", "`n") -cne $MessageAttendu) {
    throw "Contenu different : $Fichier"
}

Write-Output 'OK : dossier, fichier et contenu verifies.'
```
👉 Explication : `-PathType Container` vérifie le dossier et `Leaf` le fichier. `Get-Content -Raw` lit tout le texte ; `TrimEnd` retire les éventuelles fins de ligne et `-cne` compare en respectant les majuscules. Une erreur arrête la vérification.

```powershell
& (Join-Path $HOME 'atelier-terminal\verifier.ps1')
```
👉 Explication : le résultat attendu est `OK : dossier, fichier et contenu verifies.`. Si une erreur apparaît, lire le chemin affiché et corriger la cause avant de poursuivre.

## 4. Comprendre et s'entraîner

1. Relancer `creer.ps1` : le script doit s'arrêter avec une erreur, sans écraser le fichier existant. Relancer `verifier.ps1` pour confirmer le contenu.
2. Changer `$MessageAttendu` uniquement dans `verifier.ps1`, puis l'exécuter : l'erreur de contenu est attendue. Remettre ensuite la valeur initiale.
3. Pour un nouvel atelier, changer `'atelier-terminal'` dans les deux scripts et enregistrer les scripts dans le nouveau dossier avant de les lancer.

`Test-Path` puis création ne sont pas une protection contre tous les accès simultanés ou liens particuliers ; ces exemples sont réservés au laboratoire personnel. Les tâches d'administration réelles exigent permissions, sauvegarde, gestion d'erreur et validation adaptées.

Source : [langage de script PowerShell](https://learn.microsoft.com/fr-fr/powershell/scripting/learn/ps101/09-functions) et [exécution de scripts](https://learn.microsoft.com/fr-fr/powershell/module/microsoft.powershell.core/about/about_scripts).
