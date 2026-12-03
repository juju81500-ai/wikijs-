# TSSR — Créer une unité organisationnelle : PowerShell

- **Environnement** : domaine AD DS Windows Server, laboratoire
- **Catégorie** : Active Directory / organisation
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ou`, `powershell`

## Objectif et variables

Créer l'OU de test `Lab` à la racine du domaine. Une OU organise des objets et peut recevoir des GPO ; elle ne remplace pas un groupe de sécurité.

Adapter les variables dans les deux blocs avant de les copier. Exécuter sur un serveur de laboratoire avec le module ActiveDirectory et les droits de création d'OU.

## Étapes

```powershell
& {
    $DomaineDN = "DC=ad,DC=example,DC=com"
    $NomOU = "Lab"

    Import-Module ActiveDirectory -ErrorAction Stop
    New-ADOrganizationalUnit -Name $NomOU -Path $DomaineDN -ProtectedFromAccidentalDeletion $true -ErrorAction Stop
}
```
👉 Le bloc crée l'OU protégée. Si une erreur apparaît, ne pas continuer avant de l'avoir comprise ; utiliser ensuite la [fiche utilisateurs et groupes](../module-02-services-reseau/05-comptes-groupes-powershell.md).

## Validation et retour arrière

Copier séparément ce bloc de contrôle, en indiquant le **DN complet** de l'OU créée :

```powershell
& {
    $OUDN = "OU=Lab,DC=ad,DC=example,DC=com"

    Import-Module ActiveDirectory -ErrorAction Stop
    $OU = Get-ADOrganizationalUnit -Identity $OUDN -Properties ProtectedFromAccidentalDeletion -ErrorAction Stop
    $OU | Format-List Name, DistinguishedName, ProtectedFromAccidentalDeletion
    if ($OU.ProtectedFromAccidentalDeletion) {
        Write-Host "OK : OU trouvée et protection contre la suppression activée."
    } else {
        Write-Warning "OU trouvée, mais protection contre la suppression désactivée."
    }
}
```
👉 Une erreur indique notamment que l'OU n'a pas été trouvée ou que la lecture a échoué. Vérifier également l'emplacement affiché. Pour supprimer l'OU de test, examiner d'abord son contenu et ses dépendances, puis retirer explicitement la protection avant suppression.

## Référence

[Microsoft — New-ADOrganizationalUnit](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2025-ps)
