# TSSR — Joindre un poste au domaine AD : mixte

- **Environnement** : client Windows compatible et domaine AD DS, laboratoire
- **Catégorie** : Active Directory / postes
- **Tags** : `tssr`, `windows`, `active-directory`, `domaine`, `mixte`

## Objectif et variables

Joindre `CLIENT01` au domaine `ad.example.com`. Adapter les noms ; prévoir une édition compatible, DNS AD, synchronisation horaire, compte autorisé, administrateur local et redémarrage.

## Étapes

1. **PowerShell sur le client** :

   ```powershell
   $Domaine = "ad.example.com"
   Get-NetIPConfiguration
   Resolve-DnsName -Name "_ldap._tcp.dc._msdcs.$Domaine" -Type SRV
   Add-Computer -DomainName $Domaine -Credential (Get-Credential) -Restart
   ```
   👉 Explication : vérifier la découverte DNS avant la jonction et saisir les identifiants autorisés.

2. **Graphique après redémarrage** : se connecter avec un compte du domaine ; vérifier le domaine dans **Paramètres → Système → Informations système**.
3. Dans **Utilisateurs et ordinateurs Active Directory**, vérifier l'objet ordinateur et son OU.

## Validation et retour arrière

Tester la connexion, les stratégies et le canal sécurisé. Pour retirer le poste du laboratoire, vérifier l'accès administrateur local, rejoindre un groupe de travail puis redémarrer ; gérer séparément l'objet AD.

## Référence

[Microsoft — Add-Computer](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/add-computer?view=powershell-5.1)
