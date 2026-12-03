# TSSR — Appliquer AGDLP : PowerShell

- **Environnement** : domaine AD DS et serveur de fichiers Windows Server, laboratoire
- **Catégorie** : fichiers / autorisations
- **Tags** : `tssr`, `windows-server`, `active-directory`, `agdlp`, `powershell`

## Objectif et variables

Compte → groupe global → groupe domaine local → permissions. L'utilisateur de test appartient déjà au groupe global ; l'OU et le dossier existent. Exécuter les commandes AD avec des droits délégués, puis les commandes NTFS sur `FS01` comme administrateur.

Adapter les noms dans les blocs et vérifier que le groupe domaine local n'existe pas déjà. Le bloc de création exige à la fois le module AD et l'accès local au dossier sur `FS01` ; à défaut, effectuer les étapes sur les machines concernées avec les outils appropriés.

## Étapes

```powershell
& {
    $OU = "OU=Lab,DC=ad,DC=example,DC=com"
    $Global = "GG_Compta"
    $Local = "DL_Lab_Modification"
    $Principal = "AD\DL_Lab_Modification"
    $Chemin = "D:\Partages\Lab"

    Import-Module ActiveDirectory -ErrorAction Stop
    if (-not (Test-Path -LiteralPath $Chemin -PathType Container)) { throw "Dossier introuvable." }
    New-ADGroup -Name $Local -GroupScope DomainLocal -GroupCategory Security -Path $OU -ErrorAction Stop
    Add-ADGroupMember -Identity $Local -Members $Global -ErrorAction Stop
    icacls $Chemin /grant "${Principal}:(OI)(CI)M"
    if ($LASTEXITCODE -ne 0) { throw "Modification NTFS en échec : vérifier les objets créés." }
}
```
👉 Ajouter le droit NTFS **Modification** avec héritage aux enfants. Cette commande ne retire pas les autres ACL ; examiner l'héritage et les permissions SMB selon la matrice validée. Une erreur peut laisser des objets partiellement configurés : vérifier avant de recommencer.

## Validation et retour arrière

```powershell
& {
    $Compte = "test.compta"
    $Global = "GG_Compta"
    $Local = "DL_Lab_Modification"
    $Chemin = "D:\Partages\Lab"

    Import-Module ActiveDirectory -ErrorAction Stop
    $Utilisateur = Get-ADUser -Identity $Compte -ErrorAction Stop
    $GroupeGlobal = Get-ADGroup -Identity $Global -ErrorAction Stop
    $MembresGlobal = @(Get-ADGroupMember -Identity $Global -ErrorAction Stop)
    $MembresLocal = @(Get-ADGroupMember -Identity $Local -ErrorAction Stop)
    $MembresGlobal | Format-Table Name, DistinguishedName
    $MembresLocal | Format-Table Name, DistinguishedName
    icacls $Chemin
    if ($LASTEXITCODE -ne 0) { throw "Lecture des permissions NTFS en échec." }
    if ($MembresGlobal.DistinguishedName -contains $Utilisateur.DistinguishedName -and
        $MembresLocal.DistinguishedName -contains $GroupeGlobal.DistinguishedName) {
        Write-Host "OK : les deux appartenances directes sont présentes."
    } else {
        Write-Warning "Une appartenance est absente."
    }
    Write-Host "Comparer manuellement les droits NTFS et SMB, puis tester les accès avec deux comptes."
}
```
👉 Explication : vérifier chaque maillon et les autres ACL, puis tester avec une nouvelle session et un compte non autorisé. Retirer le droit et les groupes de test uniquement après contrôle des dépendances.

## Référence

[Microsoft — Groupes Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups)
