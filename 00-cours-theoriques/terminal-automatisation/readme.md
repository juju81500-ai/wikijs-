# Terminal et automatisation pour débuter

- **Tags** : `debutant`, `linux`, `bash`, `powershell`, `automatisation`

Ce parcours part de zéro. Son but est de comprendre ce qu'on tape, puis d'écrire, vérifier et lancer soi-même de petits scripts. Pas besoin d'être administrateur pour les ateliers.

## Ordre conseillé

1. [Comprendre le terminal Linux et Bash](01-terminal-linux.md) : se repérer, lire des fichiers et comprendre les commandes.
2. [Comprendre PowerShell](02-terminal-powershell.md) : commandes, objets, aide et chemins.
3. [Automatiser avec Bash](03-automatiser-bash.md) : construire un script, le lire et le vérifier.
4. [Automatiser avec PowerShell](04-automatiser-powershell.md) : créer un script avec variables visibles et vérification séparée.
5. [Planifier, dépanner et progresser](05-planifier-depanner-exercices.md) : exécution programmée, erreurs courantes et exercices corrigés.
6. [Construire sa propre automatisation](06-construire-son-automatisation.md) : paramètres, fonctions, listes et comparaison des deux langages.

Les leçons 1 et 3 nécessitent Linux avec Bash ; les leçons 2 et 4 utilisent Windows PowerShell 5.1 ou PowerShell 7 sur Windows. PowerShell 7 fonctionne aussi sur Linux, mais les chemins et certains outils Windows diffèrent. Sous Windows, ouvrir **PowerShell** ou **Terminal Windows**, pas l'invite `cmd`. Sous Linux, ouvrir l'application **Terminal**.

## Avant de commencer

- Utiliser si possible une machine virtuelle de laboratoire et un compte ordinaire. Ne pas utiliser `sudo` ou une console administrateur pour les exercices.
- Les exemples créent un dossier personnel nommé `atelier-terminal`. Choisir un autre nom si ce dossier existe déjà et contient des données ; les ateliers de création refusent d'écraser leur fichier d'exemple.
- Lire une commande avant de l'exécuter ; les symboles `$` ou `PS>` qui indiquent parfois l'invite ne sont pas à recopier. Dans les blocs du parcours, `$variable` fait partie de la commande et doit être conservé.
- `Entrée` lance la commande. `Ctrl+C` demande son interruption ; cela ne revient pas forcément en arrière.
- Une commande qui modifie un système réel nécessite autorisation, sauvegarde vérifiée et plan de retour arrière. Ne jamais coller un mot de passe dans un script ou un journal.

## Autres ressources

- [Comprendre un script Bash](../../04-questions-reponses/fiche-qa-bash-lecture-et-analyse-script.md)
- [Documentation Bash du pack](../../07-documentation-logiciels/08-11/bash-shell.md) et [documentation PowerShell](../../07-documentation-logiciels/08-11/powershell.md)
- [Automatisation et Ansible](../tout-en-un/04-automatisation-et-scripting/readme.md)

Les sorties varient selon le système, la version, la langue et le compte. Ces exercices sont des points de départ, pas une autorisation d'intervenir en production.
