# TSSR — Joindre un poste au domaine AD : PowerShell

- **Environnement** : client Windows compatible et domaine AD DS, laboratoire
- **Catégorie** : Active Directory / postes
- **Tags** : `tssr`, `windows`, `active-directory`, `domaine`, `powershell`

## Objectif et variables

Joindre `CLIENT01` à `ad.example.com`. Prévoir une édition Windows compatible, le DNS AD, une heure synchronisée, un administrateur local et un compte autorisé à joindre le poste. La commande redémarre la machine.

Adapter le nom du domaine dans les deux blocs. Les identifiants sont saisis à l'invite, jamais enregistrés dans le script.

## Étapes

Sur le poste, en PowerShell administrateur :

```powershell
& {
    $Domaine = "ad.example.com"

    Get-NetIPConfiguration | Out-Host
    Resolve-DnsName -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV -ErrorAction Stop | Out-Host
    Write-Host "Vérifier ci-dessus la configuration réseau et le contrôleur trouvé."
    if ((Read-Host "Joindre ce poste et le redémarrer ? Saisir OUI") -cne "OUI") {
        throw "Jonction annulée."
    }
    Add-Computer -DomainName $Domaine -Credential (Get-Credential) -Restart -ErrorAction Stop
}
```
👉 Explication : vérifier le DNS et la découverte du contrôleur avant la jonction ; saisir les identifiants autorisés à l'invite.

## Validation et retour arrière

Après redémarrage, se connecter avec un compte du domaine puis vérifier :

```powershell
& {
    $Domaine = "ad.example.com"

    $Ordinateur = Get-CimInstance Win32_ComputerSystem -ErrorAction Stop
    $Ordinateur | Select-Object Name, Domain, PartOfDomain | Format-List
    if (-not $Ordinateur.PartOfDomain -or $Ordinateur.Domain -ne $Domaine) {
        throw "Le poste n'est pas joint au domaine attendu."
    }
    if (Test-ComputerSecureChannel -ErrorAction Stop) {
        Write-Host "OK : domaine attendu et canal sécurisé fonctionnel."
    } else {
        Write-Warning "Domaine trouvé mais canal sécurisé en échec."
    }
}
```
👉 Explication : vérifier le domaine et le canal sécurisé ; contrôler aussi l'objet ordinateur dans AD. Pour retirer un poste de test, prévoir les identifiants locaux puis utiliser `Remove-Computer` selon la documentation et redémarrer.

## Référence

[Microsoft — Add-Computer](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer?view=powershell-5.1)
