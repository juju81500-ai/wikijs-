# TSSR — Sécuriser un partage SMB : PowerShell

- **Environnement** : serveur de fichiers Windows Server, laboratoire isolé
- **Catégorie** : fichiers / sécurité
- **Tags** : `tssr`, `windows-server`, `smb`, `ntfs`, `powershell`

## Objectif et variables

Auditer un partage puis accorder l'accès au groupe de test. Adapter les variables et sauvegarder les ACL avant modification. Cette fiche ajoute des droits : elle ne supprime pas automatiquement les autorisations trop larges.

Le partage, le dossier et le groupe doivent exister sur le serveur de test. Adapter les variables dans les deux blocs.

## Étapes

```powershell
& {
    $Partage = "Lab"
    $Chemin = "D:\Partages\Lab"
    $Groupe = "AD\DL_Lab_Modification"

    Get-SmbShareAccess -Name $Partage -ErrorAction Stop | Format-Table | Out-Host
    Get-Acl -Path $Chemin -ErrorAction Stop | Format-List | Out-Host
    if ((Read-Host "ACL sauvegardées et modification autorisée ? Saisir OUI") -cne "OUI") { throw "Modification annulée." }
    Grant-SmbShareAccess -Name $Partage -AccountName $Groupe -AccessRight Change -Force -ErrorAction Stop
    icacls $Chemin /grant "${Groupe}:(OI)(CI)M"
    if ($LASTEXITCODE -ne 0) { throw "Modification NTFS en échec ; vérifier l'autorisation SMB déjà ajoutée." }
}
```
👉 Le bloc demande confirmation avant l'ajout SMB, puis accorde Modification sur NTFS. Examiner séparément les droits hérités, les autres groupes et les accès administrateur avant tout retrait.

## Validation et retour arrière

```powershell
& {
    $Partage = "Lab"
    $Chemin = "D:\Partages\Lab"
    $Groupe = "AD\DL_Lab_Modification"

    $Droits = @(Get-SmbShareAccess -Name $Partage -ErrorAction Stop)
    $Droits | Format-Table AccountName, AccessControlType, AccessRight
    icacls $Chemin
    if ($LASTEXITCODE -ne 0) { throw "Lecture des permissions NTFS en échec." }
    if (@($Droits | Where-Object {
        $_.AccountName -eq $Groupe -and $_.AccessControlType -eq "Allow" -and $_.AccessRight -eq "Change"
    }).Count -gt 0) {
        Write-Host "OK : autorisation SMB de modification trouvée."
    } else {
        Write-Warning "Autorisation SMB attendue non trouvée."
    }
    Write-Host "Contrôler manuellement les droits NTFS, les autres ACL et les accès effectifs."
}
```
👉 Explication : vérifier les deux couches et tester les accès autorisé/non autorisé dans de nouvelles sessions. Retirer les autorisations trop larges selon la matrice validée ; ces commandes seules ne garantissent pas la confidentialité. Restaurer les ACL sauvegardées en cas d'erreur.

## Référence

[Microsoft — Grant-SmbShareAccess](https://learn.microsoft.com/en-us/powershell/module/smbshare/grant-smbshareaccess?view=windowsserver2025-ps)
