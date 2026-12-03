# TSSR — Créer une unité organisationnelle : PowerShell

- **Environnement** : domaine AD DS Windows Server, laboratoire
- **Catégorie** : Active Directory / organisation
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ou`, `powershell`

## Objectif et variables

Créer l'OU de test `Lab` à la racine du domaine. Une OU organise des objets et peut recevoir des GPO ; elle ne remplace pas un groupe de sécurité.

```powershell
$DomaineDN = "DC=ad,DC=example,DC=com"
$NomOU = "Lab"
```
👉 Explication : adapter le DN et vérifier l'absence de doublon.

## Étapes

```powershell
Import-Module ActiveDirectory
New-ADOrganizationalUnit -Name $NomOU -Path $DomaineDN -ProtectedFromAccidentalDeletion $true
```
👉 Explication : créer l'OU protégée, puis utiliser la [fiche utilisateurs et groupes](../module-02-services-reseau/05-comptes-groupes-powershell.md) pour ses objets de test.

## Validation et retour arrière

```powershell
Get-ADOrganizationalUnit -Identity "OU=Lab,DC=ad,DC=example,DC=com" -Properties ProtectedFromAccidentalDeletion
```
👉 Explication : adapter le DN, vérifier emplacement et protection. Pour supprimer l'OU de test, examiner d'abord son contenu et ses dépendances, puis retirer explicitement la protection avant suppression.

## Référence

[Microsoft — New-ADOrganizationalUnit](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2025-ps)
