# TSSR — Limiter les redirections RDS en BYOD : PowerShell

- **Environnement** : déploiement RDS et collection de sessions existants, laboratoire
- **Catégorie** : accès distant / BYOD
- **Tags** : `tssr`, `windows-server`, `rds`, `byod`, `powershell`

## Objectif et variables

Désactiver les redirections de périphériques et d'imprimantes dans la collection de test `Lab-BYOD`. L'accès doit déjà être limité au groupe autorisé. BYOD signifie utilisation d'un appareil personnel ; cette mesure ne remplace pas la conformité du terminal.

Adapter les noms dans les deux blocs et relever les valeurs avant toute modification.

## Étapes

```powershell
& {
    $Broker = "RDS01.ad.example.com"
    $Collection = "Lab-BYOD"

    Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client -ErrorAction Stop | Format-List | Out-Host
    if ((Read-Host "Valeurs précédentes notées ? Saisir OUI") -cne "OUI") { throw "Modification annulée." }
    Set-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -ClientDeviceRedirectionOptions None -ClientPrinterRedirected $false -ErrorAction Stop
}
```
👉 Explication : `None` désactive les options de redirection de périphériques de la collection ; les GPO et le client peuvent appliquer d'autres restrictions.

## Validation et retour arrière

Copier séparément le bloc de contrôle avec les mêmes variables :

```powershell
& {
    $Broker = "RDS01.ad.example.com"
    $Collection = "Lab-BYOD"

    Get-RDSessionCollectionConfiguration -ConnectionBroker $Broker -CollectionName $Collection -Client -ErrorAction Stop | Format-List
    Write-Host "Comparer les redirections affichées : aucune option de périphérique et imprimantes désactivées."
}
```

Le résultat est à comparer manuellement. Tester une nouvelle session depuis un appareil autorisé : lecteurs, presse-papiers et imprimantes ne doivent pas être redirigés. Restaurer les valeurs initiales relevées si nécessaire. Prévoir séparément MFA, accès sécurisé et contrôle de conformité de l'appareil.

## Référence

[Microsoft — Configuration de collection RDS](https://learn.microsoft.com/en-us/powershell/module/remotedesktop/set-rdsessioncollectionconfiguration?view=windowsserver2025-ps)
