# Automatisation : planifier, dépanner et s'exercer

- **Tags** : `debutant`, `automatisation`, `bash`, `powershell`, `depannage`

[Parcours](readme.md) · [Atelier Bash](03-automatiser-bash.md) · [Atelier PowerShell](04-automatiser-powershell.md)

## 1. Une méthode avant toute automatisation

1. **But** : décrire le résultat observable et le périmètre, par exemple « créer un fichier de test dans mon dossier personnel ».
2. **Entrées** : lister chemins, valeurs, version de l'outil et droits nécessaires. Ne jamais écrire un secret en clair dans le script.
3. **Prévisualisation** : lire les commandes, les cibles et les changements attendus. `-WhatIf`, lorsque la cmdlet PowerShell le prend en charge, montre l'action prévue mais ne garantit pas la réussite réelle.
4. **Essai isolé** : utiliser une VM ou des données fictives ; tester les cas « déjà présent », « absent » et « accès refusé ».
5. **Exécution** : garder un journal utile sans données sensibles, relever le résultat et les erreurs.
6. **Vérification indépendante** : contrôler le résultat réel, pas seulement le message de succès. Prévoir sauvegarde et retour arrière avant un changement réel.

Un script **idempotent** peut être relancé sans provoquer de changement supplémentaire indésirable. Nos scripts de création refusent l'écrasement et échouent à la deuxième exécution : ils sont prudents mais ne sont pas conçus pour réussir à chaque relance.

## 2. Planifier sous Linux

`cron` peut lancer une tâche à heure fixe si le service et la configuration existent sur la distribution. `crontab -l` affiche les tâches du compte courant ; un message indiquant qu'il n'y en a pas peut être normal. `crontab -e` les modifie : ne rien enregistrer avant d'avoir compris la syntaxe et obtenu l'autorisation.

Une ligne de crontab utilisateur suit généralement `minute heure jour-du-mois mois jour-de-semaine commande` ; consulter `man 5 crontab` sur la machine. L'environnement d'une tâche est plus réduit que celui du terminal interactif : utiliser des chemins absolus, choisir l'utilisateur et les droits, prévoir les journaux et tester l'exécution manuelle. Éviter les scripts interactifs qui attendent un mot de passe. Certains systèmes utilisent plutôt des minuteries systemd : vérifier ce qui est disponible et la documentation locale.

Avant de planifier l'atelier, noter que le script de création refuse un deuxième passage ; pour une tâche répétée, concevoir explicitement le comportement attendu et tester les échecs. Ne pas programmer un script non compris.

## 3. Planifier sous Windows

Le **Planificateur de tâches** permet de choisir déclencheur, compte et action. En laboratoire : tester le script manuellement avec le même compte ; dans l'interface, créer une tâche de test, choisir le déclencheur et l'exécutable PowerShell réellement installé (`powershell.exe` pour Windows PowerShell ou le chemin de `pwsh.exe` pour PowerShell 7). Passer en argument `-File` suivi du chemin absolu du script entre guillemets. Vérifier le dossier de démarrage, les droits minimaux, la stratégie applicable, le résultat et l'historique de la tâche ; désactiver la tâche de test une fois les essais terminés.

Ne pas ajouter d'option de contournement de la stratégie d'exécution. Un script peut fonctionner dans une console mais échouer dans la tâche à cause du compte, des lecteurs réseau, de l'environnement ou des droits.

## 4. Dépannage : quoi regarder ?

| Symptôme | Vérification |
|---|---|
| « commande introuvable » / « terme non reconnu » | Vérifier orthographe, outil installé, shell actif et chemin ; consulter `command -v nom` sous Bash ou `Get-Command nom` sous PowerShell. |
| Fichier introuvable | Vérifier dossier courant, extension, casse sous Linux, guillemets et chemin absolu. Un fichier `creer.ps1.txt` n'est pas `creer.ps1`. |
| Accès refusé | Vérifier le compte et les droits sur la cible. Ne pas ajouter automatiquement `sudo` ou les droits administrateur. |
| Script PowerShell bloqué | Lire le message et la stratégie applicable ; consulter la documentation et les règles locales, sans les contourner. |
| Création refusée au second essai | Dans nos ateliers, le fichier existe déjà : c'est volontaire. Exécuter le script de vérification et préserver le fichier. |
| Une tâche planifiée échoue | Comparer compte, chemins absolus, variables d'environnement, droits et journaux avec l'exécution manuelle. |

Sous Bash, `bash -n script.sh` contrôle la syntaxe sans exécution ; `bash -x script.sh` **exécute** le script et peut afficher des secrets : réserver ce dernier au laboratoire avec données fictives. Sous PowerShell, lire les détails de l'erreur ; `try` / `catch` ne remplace pas l'examen du code de sortie d'un programme externe.

## 5. Exercices et corrigés

**Exercice 1.** Pourquoi `cd` seul ne crée-t-il aucun dossier ?  
**Réponse :** il change le dossier courant. `mkdir` sous Linux ou `New-Item -ItemType Directory` sous PowerShell crée un dossier.

**Exercice 2.** Quelle différence entre `>` et `>>` ?  
**Réponse :** `>` écrit en remplaçant normalement le contenu existant ; `>>` ajoute à la fin. L'option Bash `noclobber` des ateliers interdit l'écrasement avec `>`.

**Exercice 3.** Que faire si la vérification indique que le contenu diffère ?  
**Réponse :** lire le chemin, comparer la valeur attendue avec le contenu réel, puis corriger dans le laboratoire. Ne pas conclure à une réussite simplement parce que la création a affiché un message.

**Exercice 4.** Adapter le nom de l'atelier et le message dans les deux scripts ; créer, vérifier, puis relancer la création.  
**Réponse attendue :** la première création et la vérification réussissent ; la deuxième création refuse l'écrasement, et la vérification réussit toujours.

**Exercice 5.** Pourquoi ne pas utiliser une ancienne fiche de version sur une nouvelle machine sans vérifier ?  
**Réponse :** commandes, modules, chemins, dépendances et support changent. Identifier l'OS et la version, consulter la source officielle et tester avant application.

## 6. Pour aller plus loin

- [Manuel GNU Bash](https://www.gnu.org/software/bash/manual/bash.html)
- [Documentation Microsoft PowerShell](https://learn.microsoft.com/fr-fr/powershell/)
- [Planificateur de tâches Windows](https://learn.microsoft.com/fr-fr/windows/win32/taskschd/task-scheduler-start-page)
- [Analyser un script Bash](../../04-questions-reponses/fiche-qa-bash-lecture-et-analyse-script.md)
