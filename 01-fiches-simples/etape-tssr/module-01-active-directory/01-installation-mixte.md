# TSSR — Installer AD DS et créer une forêt : mixte

- **Environnement** : VM Windows Server 2022 ou 2025 avec expérience utilisateur, laboratoire isolé
- **Catégorie** : Active Directory / installation hybride
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ad-ds`, `mixte`

## Objectif et prérequis

Installer le rôle en PowerShell et promouvoir le premier contrôleur avec l'assistant graphique. Adapter le [plan du laboratoire](../readme.md#laboratoire-commun) et prévoir un mot de passe DSRM fort. Cette procédure crée une nouvelle forêt : ne pas l'utiliser pour ajouter un contrôleur à un domaine existant ni en production.

## Étapes

1. **Graphique** : dans **Gestionnaire de serveur → Serveur local**, vérifier le nom `DC01` et redémarrer après toute modification. Dans les propriétés IPv4 de la carte réseau, configurer une adresse fixe, la passerelle et l'adresse du serveur comme DNS préféré.
2. **PowerShell administrateur** : installer le rôle et les outils.

   ```powershell
   Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
   ```
   👉 Explication : cette commande ne promeut pas encore le serveur.

3. **Graphique** : dans le Gestionnaire de serveur, ouvrir le drapeau de notification → **Promouvoir ce serveur en contrôleur de domaine**.
4. Choisir **Ajouter une nouvelle forêt**, saisir `ad.example.com`, conserver **Serveur DNS**, choisir les niveaux fonctionnels adaptés et saisir le mot de passe DSRM.
5. Vérifier le nom NetBIOS et les chemins ; lire les avertissements DNS, corriger les erreurs bloquantes des prérequis et choisir **Installer**. Le serveur redémarre.
6. Se connecter au domaine. Dans **Outils → Utilisateurs et ordinateurs Active Directory**, vérifier `DC01` dans **Domain Controllers** ; dans **Outils → DNS**, vérifier la zone et les enregistrements du contrôleur.

## Validation et retour arrière

```powershell
Get-ADDomainController -Identity "DC01"
dcdiag /test:DNS /v
```
👉 Explication : vérifier l'identité du contrôleur et lire le détail du diagnostic DNS. Si la promotion échoue, consulter les journaux ; toute rétrogradation nécessite une procédure planifiée.

## Référence

[Microsoft — Installation d'AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
