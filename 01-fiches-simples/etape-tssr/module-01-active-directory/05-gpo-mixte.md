# TSSR — Configurer une GPO : mixte

- **Environnement** : domaine AD DS, OU de postes de laboratoire, GPMC et module GroupPolicy
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `mixte`

## Objectif et variables

Bloquer les stockages amovibles sur les ordinateurs de l'OU de test `Postes`, sous `Lab`. Vérifier le périmètre et prévoir un accès alternatif avant application.

## Étapes

1. **PowerShell** : suivre les prérequis, adapter les variables et copier le bloc complet de la [fiche PowerShell](05-gpo-powershell.md). Vérifier la liste de tous les ordinateurs ciblés avant de confirmer. Le bloc évite de créer une GPO du même nom et interrompt l'exécution en cas d'erreur.

2. **Graphique** : dans **Gestion de stratégie de groupe**, vérifier la liaison à l'OU et le paramètre **Configuration ordinateur → Stratégies → Modèles d'administration → Système → Accès au stockage amovible → Toutes les classes de stockage amovible : refuser tout accès**.
3. Sur un poste ciblé, ouvrir une invite de commandes en administrateur, lancer `gpupdate /force` et `gpresult /r /scope computer`, puis tester un support sans données importantes après redémarrage si nécessaire.

## Validation et retour arrière

Vérifier application et refus sur les seuls postes prévus. Désactiver la liaison ou remettre le paramètre à **Non configuré**, puis actualiser et vérifier les autres GPO si un retour arrière est nécessaire.

## Référence

[Microsoft — Set-GPRegistryValue](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/set-gpregistryvalue?view=windowsserver2025-ps)
