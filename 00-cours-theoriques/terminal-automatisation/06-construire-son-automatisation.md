# Construire sa propre automatisation

- **Tags** : `debutant`, `automatisation`, `bash`, `powershell`, `fonctions`

[Parcours](readme.md) · [Planifier et dépanner](05-planifier-depanner-exercices.md)

Une automatisation n'est pas forcément un gros script : on peut commencer par une commande de lecture, la transformer en fonction, puis ajouter des paramètres et une vérification. Exécuter les exemples dans un terminal ouvert avec un compte ordinaire.

## 1. Passer une valeur à un script Bash

Dans un script Bash, `$1` est le premier argument, `$2` le deuxième et `$#` le nombre d'arguments. Enregistrer cet exemple sous `bonjour.sh` dans le dossier du laboratoire :

```bash
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  printf 'Utilisation : bash bonjour.sh PRENOM\n' >&2
  exit 1
fi

prenom="$1"
printf 'Bonjour %s\n' "$prenom"
```
👉 Explication : le script exige exactement une valeur avant de lire `$1` ; sinon il affiche l'utilisation et retourne le code d'échec `1`.

```bash
bash "$HOME/atelier-terminal/bonjour.sh" 'Camille'
```
👉 Explication : `Camille` est le premier argument. Résultat attendu : `Bonjour Camille`. Essayer aussi sans argument : le message d'utilisation doit apparaître.

## 2. Fonction et liste en Bash

```bash
saluer() {
  printf 'Bonjour %s\n' "$1"
}
for personne in 'Camille' 'Alex'; do
  saluer "$personne"
done
```
👉 Explication : `saluer` définit une fonction réutilisable ; la boucle lui passe chaque prénom. Dans la fonction, `$1` correspond à son propre premier argument.

## 3. Passer une valeur à un script PowerShell

Enregistrer le script suivant sous `bonjour.ps1` dans le dossier de laboratoire Windows :

```powershell
param(
    [Parameter(Mandatory = $true)]
    [string]$Prenom
)

Write-Output "Bonjour $Prenom"
```
👉 Explication : `param` doit apparaître au début du script, avant les instructions exécutables. `Mandatory` demande une valeur ; `[string]` indique le type texte.

```powershell
& (Join-Path $HOME 'atelier-terminal\bonjour.ps1') -Prenom 'Camille'
```
👉 Explication : `-Prenom` fournit le paramètre nommé. Le résultat attendu est `Bonjour Camille`. Les règles locales d'exécution des scripts s'appliquent.

## 4. Fonction et liste en PowerShell

```powershell
function Saluer-Personne {
    param([string]$Prenom)
    Write-Output "Bonjour $Prenom"
}
foreach ($Personne in @('Camille', 'Alex')) {
    Saluer-Personne -Prenom $Personne
}
```
👉 Explication : `function` définit une commande et `foreach` parcourt la liste. Une fonction définie directement dans la console reste disponible dans cette session.

## 5. Avant de traiter une liste réelle

Pour un fichier CSV, vérifier d'abord son origine, son encodage, son séparateur, ses en-têtes et un échantillon de données fictives. `Import-Csv` transforme les lignes en objets PowerShell ; une simple découpe Bash sur des virgules ne gère pas correctement toutes les valeurs CSV entre guillemets. Choisir un parseur adapté plutôt que bricoler un séparateur pour des données réelles.

Ne pas transformer un exercice en création massive de comptes, modification de droits ou suppression en boucle sans revue, simulation, autorisation, contrôle unitaire, sauvegarde et retour arrière. Vérifier chaque résultat indépendamment et arrêter sur les erreurs. Éviter les secrets en arguments, dans le code ou dans les journaux.

## 6. Comparer les deux langages

| Besoin | Bash | PowerShell |
|---|---|---|
| Variable texte | `nom='Alex'`, puis `"$nom"` | `$Nom = 'Alex'`, puis `$Nom` |
| Condition | `if ...; then ...; fi` | `if (...) { ... }` |
| Liste et boucle | `for valeur in ...; do ...; done` | `foreach ($Valeur in $Liste) { ... }` |
| Paramètre | `$1`, `$2` et contrôle de `$#` | `param(...)` avec noms et types |
| Données dans le tube | Généralement du texte ou des octets | Généralement des objets PowerShell |
| Aide | `man`, `--help` | `Get-Help`, `Get-Command` |

Ce tableau est un repère, pas une traduction automatique : les types, opérateurs, droits et conventions diffèrent. Avant de réutiliser une commande, identifier le shell et le système visés.

Sources : [paramètres Bash](https://www.gnu.org/software/bash/manual/html_node/Positional-Parameters.html), [fonctions Bash](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html), [paramètres PowerShell](https://learn.microsoft.com/fr-fr/powershell/module/microsoft.powershell.core/about/about_functions_advanced_parameters) et [Import-Csv](https://learn.microsoft.com/fr-fr/powershell/module/microsoft.powershell.utility/import-csv).
