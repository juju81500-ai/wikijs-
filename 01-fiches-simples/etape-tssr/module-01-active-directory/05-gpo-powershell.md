# TSSR — Configurer une GPO : PowerShell

- **Environnement** : domaine AD DS, OU de postes de laboratoire, module GroupPolicy
- **Catégorie** : Active Directory / stratégies
- **Tags** : `tssr`, `windows-server`, `active-directory`, `gpo`, `powershell`

## Objectif et variables

Une **GPO** est un ensemble de paramètres Windows. Ici, on crée une stratégie de **configuration ordinateur** et on la lie à une OU : les ordinateurs de cette OU et de ses sous-OU peuvent la recevoir, selon le filtrage et l'héritage. Voir d'abord la [fiche graphique pour débuter](05-gpo-graphique.md).

**Attention :** ce réglage bloque tous les stockages amovibles concernés, pas seulement les clés USB. Utiliser uniquement un laboratoire isolé, un support sans données importantes et un accès alternatif. Ne pas viser la racine du domaine ni une OU de production.

Prérequis : un domaine et un DNS opérationnels, les OU `Lab` et `Postes`, un poste de test joint au domaine et placé dans `Postes`, les modules PowerShell **ActiveDirectory** et **GroupPolicy**, ainsi qu'un compte autorisé à créer et lier des GPO. Voir la préparation pas à pas dans la [fiche graphique](05-gpo-graphique.md). Sur un serveur de laboratoire, installer si nécessaire la fonctionnalité GPMC via **Gestionnaire de serveur → Ajouter des rôles et fonctionnalités → Fonctionnalités → Gestion de stratégie de groupe**.

## Étapes

Sur le **serveur de laboratoire**, copier le bloc ci-dessous dans le Bloc-notes et modifier d'abord les trois valeurs indiquées. Ouvrir ensuite Windows PowerShell **en administrateur**, y coller le bloc modifié et l'exécuter. Ne pas saisir de mot de passe dans le bloc.

```powershell
& {
    $Domaine = "ad.example.com"                       # Nom DNS du domaine de test
    $Serveur = "DC01.ad.example.com"                  # Contrôleur de domaine de test
    $OU = "OU=Postes,OU=Lab,DC=ad,DC=example,DC=com" # DN de l'OU de test
    $Gpo = "GPO-Lab-USB"
    $Cle = "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices"

    Import-Module ActiveDirectory -ErrorAction Stop
    Import-Module GroupPolicy -ErrorAction Stop
    Get-ADOrganizationalUnit -Identity $OU -Server $Serveur -ErrorAction Stop | Format-Table Name, DistinguishedName | Out-Host
    $Postes = @(Get-ADComputer -Filter * -SearchBase $OU -SearchScope Subtree -Server $Serveur -ErrorAction Stop)
    if ($Postes.Count -eq 0) { throw "Aucun ordinateur trouvé dans cette OU ou ses sous-OU." }
    $Postes | Format-Table Name, DistinguishedName | Out-Host

    $Existantes = @(Get-GPO -All -Domain $Domaine -Server $Serveur -ErrorAction Stop |
        Where-Object { $_.DisplayName -eq $Gpo })
    if ($Existantes.Count -ne 0) { throw "Une GPO de ce nom existe déjà : vérifier avant de continuer." }
    Write-Host "Vérifie que TOUS les ordinateurs affichés sont des postes de test."
    $Confirmation = Read-Host "Pour créer et lier la GPO à $OU, saisis OUI"
    if ($Confirmation -cne "OUI") { throw "Opération annulée : aucune GPO créée." }

    New-GPO -Name $Gpo -Domain $Domaine -Server $Serveur -ErrorAction Stop | Out-Null
    Set-GPRegistryValue -Name $Gpo -Domain $Domaine -Server $Serveur -Key $Cle -ValueName "Deny_All" -Type DWord -Value 1 -ErrorAction Stop | Out-Null
    New-GPLink -Name $Gpo -Domain $Domaine -Server $Serveur -Target $OU -ErrorAction Stop | Out-Null
    Write-Host "GPO créée et liée. Vérifie ensuite son application sur le poste de test."
}
```
👉 `$Domaine` est le nom DNS du domaine ; `$Serveur` est le contrôleur contacté ; `$OU` est le chemin LDAP complet de l'OU. Le script affiche les ordinateurs ciblés, demande confirmation, crée la GPO puis sa liaison. Il refuse un nom de GPO déjà existant. Si une étape échoue **après** la création, la GPO peut rester créée ou partiellement configurée : vérifier dans la console avant de recommencer.

## Validation et retour arrière

Sur le **serveur de laboratoire**, copier séparément ce contrôle après avoir adapté les trois mêmes variables :

```powershell
& {
    $Domaine = "ad.example.com"
    $Serveur = "DC01.ad.example.com"
    $OU = "OU=Postes,OU=Lab,DC=ad,DC=example,DC=com"
    $Gpo = "GPO-Lab-USB"
    $Cle = "HKLM\Software\Policies\Microsoft\Windows\RemovableStorageDevices"

    Import-Module GroupPolicy -ErrorAction Stop
    $Reglage = Get-GPRegistryValue -Name $Gpo -Domain $Domaine -Server $Serveur -Key $Cle -ValueName "Deny_All" -ErrorAction Stop
    $Liaisons = (Get-GPInheritance -Target $OU -Domain $Domaine -Server $Serveur -ErrorAction Stop).GpoLinks
    $Liaison = @($Liaisons | Where-Object { $_.DisplayName -eq $Gpo -and $_.Enabled -eq $true })
    if ($Reglage.Value -eq 1 -and $Liaison.Count -eq 1) {
        Write-Host "OK : réglage présent et liaison activée sur cette OU."
    } else {
        Write-Warning "Réglage ou liaison inattendu : examiner la console GPMC."
    }
}
```

Ce contrôle ne prouve pas que le poste reçoit la GPO : la vérification suivante est nécessaire.

Sur le **poste de test**, ouvrir une invite de commandes en administrateur :

```cmd
gpupdate /force
gpresult /r /scope computer
```

Chercher `GPO-Lab-USB` dans les stratégies ordinateur appliquées ; redémarrer si nécessaire et tester le support. Si elle n'apparaît pas, vérifier notamment l'OU du poste, la liaison, le filtrage, DNS et la réplication.

Pour annuler, dans la console **Gestion de stratégie de groupe**, désactiver la liaison sur l'OU comme expliqué dans la [fiche graphique](05-gpo-graphique.md). Relancer `gpupdate /force` sur le poste, redémarrer si nécessaire et retester. Une autre GPO peut toujours imposer le blocage.

## Référence

[Microsoft — Set-GPRegistryValue](https://learn.microsoft.com/en-us/powershell/module/grouppolicy/set-gpregistryvalue?view=windowsserver2025-ps)
