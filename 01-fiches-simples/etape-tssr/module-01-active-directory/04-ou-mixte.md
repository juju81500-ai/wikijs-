# TSSR — Créer une unité organisationnelle : mixte

- **Environnement** : domaine AD DS Windows Server, laboratoire
- **Catégorie** : Active Directory / organisation
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ou`, `mixte`

## Objectif et variables

Créer l'OU `Lab` dans `ad.example.com`, adaptée au laboratoire. Une OU organise les objets et peut recevoir des GPO ; elle ne remplace pas un groupe de sécurité.

## Étapes

1. **PowerShell AD** :

   ```powershell
   $DomaineDN = "DC=ad,DC=example,DC=com"
   $NomOU = "Lab"
   New-ADOrganizationalUnit -Name $NomOU -Path $DomaineDN -ProtectedFromAccidentalDeletion $true
   ```
   👉 Explication : adapter le DN et vérifier l'absence de doublon.

2. **Graphique** : dans **Utilisateurs et ordinateurs Active Directory**, développer le domaine et vérifier l'OU `Lab` et sa protection contre la suppression accidentelle.
3. Créer les comptes de test avec la [fiche utilisateurs et groupes](../module-02-services-reseau/05-comptes-groupes-mixte.md).

## Validation et retour arrière

Vérifier l'emplacement de l'OU. Avant toute suppression, contrôler son contenu et ses dépendances, puis retirer explicitement la protection si la suppression de test est prévue.

## Référence

[Microsoft — New-ADOrganizationalUnit](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2025-ps)
