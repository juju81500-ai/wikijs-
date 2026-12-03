# TSSR — Configurer un suffixe UPN de forêt : PowerShell

- **Environnement** : domaine AD DS Windows Server 2022 ou 2025, laboratoire isolé
- **Catégorie** : Active Directory / configuration PowerShell
- **Tags** : `tssr`, `windows-server`, `active-directory`, `upn`, `powershell`

## Objectif et prérequis

Ajouter `identites.example.com` à la forêt du [laboratoire](../readme.md#laboratoire-commun) avec un compte autorisé à modifier sa configuration. Remplacer les domaines d'exemple par ceux du laboratoire ; en entreprise, choisir un suffixe appartenant à l'organisation.

L'ajout ne renomme pas le domaine et ne crée pas de zone DNS. L'affectation du suffixe à un utilisateur est une action distincte.

## Étapes

Sur un serveur du laboratoire, ouvrir PowerShell en administrateur. Dans le bloc de création, adapter les deux variables, puis copier tout le bloc :

```powershell
& {
    $Foret = "ad.example.com"
    $Suffixe = "identites.example.com"

    Import-Module ActiveDirectory -ErrorAction Stop
    $Configuration = Get-ADForest -Identity $Foret -ErrorAction Stop
    if ($Configuration.UPNSuffixes -contains $Suffixe) {
        Write-Host "Ce suffixe existe déjà ; aucune modification."
    } else {
        Set-ADForest -Identity $Foret -UPNSuffixes @{Add=$Suffixe} -ErrorAction Stop
        Write-Host "Suffixe ajouté. Exécuter le bloc de vérification."
    }
}
```
👉 Le suffixe est ajouté sans remplacer les autres ; les comptes existants ne sont pas modifiés.

## Validation et retour arrière

Copier séparément ce bloc, avec les mêmes valeurs :

```powershell
& {
    $Foret = "ad.example.com"
    $Suffixe = "identites.example.com"

    Import-Module ActiveDirectory -ErrorAction Stop
    $Configuration = Get-ADForest -Identity $Foret -ErrorAction Stop
    $Configuration | Select-Object Name, UPNSuffixes | Format-List
    if ($Configuration.UPNSuffixes -contains $Suffixe) {
        Write-Host "OK : suffixe supplémentaire présent."
    } else {
        Write-Warning "Suffixe non trouvé ; vérifier la forêt et la réplication."
    }
}
```
👉 Ce contrôle vérifie la présence du suffixe, pas son affectation à un utilisateur.

Pour retirer ce suffixe après avoir vérifié qu'aucun utilisateur ou application n'en dépend :

```powershell
$Foret = "ad.example.com"
$Suffixe = "identites.example.com"
Set-ADForest -Identity $Foret -UPNSuffixes @{Remove=$Suffixe}
```
👉 Explication : seul le suffixe indiqué est retiré.

## Référence

[Microsoft — Set-ADForest](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adforest?view=windowsserver2025-ps)
