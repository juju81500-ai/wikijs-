# TSSR — Joindre un poste au domaine AD : PowerShell

- **Environnement** : client Windows compatible et domaine AD DS, laboratoire
- **Catégorie** : Active Directory / postes
- **Tags** : `tssr`, `windows`, `active-directory`, `domaine`, `powershell`

## Objectif et variables

Joindre `CLIENT01` à `ad.example.com`. Prévoir une édition Windows compatible, le DNS AD, une heure synchronisée, un administrateur local et un compte autorisé à joindre le poste. La commande redémarre la machine.

```powershell
$Domaine = "ad.example.com"
```
👉 Explication : adapter le domaine au laboratoire.

## Étapes

Sur le poste, en PowerShell administrateur :

```powershell
Get-NetIPConfiguration
Resolve-DnsName -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
Add-Computer -DomainName $Domaine -Credential (Get-Credential) -Restart
```
👉 Explication : vérifier le DNS et la découverte du contrôleur avant la jonction ; saisir les identifiants autorisés à l'invite.

## Validation et retour arrière

Après redémarrage, se connecter avec un compte du domaine puis vérifier :

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Name, Domain, PartOfDomain
Test-ComputerSecureChannel
```
👉 Explication : vérifier le domaine et le canal sécurisé ; contrôler aussi l'objet ordinateur dans AD. Pour retirer un poste de test, prévoir les identifiants locaux puis utiliser `Remove-Computer` selon la documentation et redémarrer.

## Référence

[Microsoft — Add-Computer](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer?view=powershell-5.1)
