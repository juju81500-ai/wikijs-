# TSSR — Configurer le réseau virtuel Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / réseau
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `reseau`, `powershell`

## Objectif et variables

Créer un commutateur interne et y connecter une VM disposant d'une seule carte virtuelle. Adapter les noms au laboratoire et noter la connexion initiale.

Un commutateur interne relie l'hôte et les VM connectées, sans accès direct au réseau physique. Adapter les variables dans les deux blocs.

## Étapes

```powershell
& {
    $Switch = "vSwitch-Lab"
    $VM = "VM-Lab"

    $Cartes = @(Get-VMNetworkAdapter -VMName $VM -ErrorAction Stop)
    if ($Cartes.Count -ne 1) { throw "La VM doit avoir exactement une carte pour cet exemple." }
    $Cartes | Format-Table Name, SwitchName | Out-Host
    if ((Read-Host "Ancienne connexion notée ? Saisir OUI") -cne "OUI") { throw "Modification annulée." }
    New-VMSwitch -Name $Switch -SwitchType Internal -ErrorAction Stop
    Connect-VMNetworkAdapter -VMName $VM -SwitchName $Switch -ErrorAction Stop
}
```
👉 Le script refuse une VM avec plusieurs cartes. La connexion est interrompue ; si le raccordement échoue, le commutateur peut déjà exister.

## Validation et retour arrière

```powershell
& {
    $Switch = "vSwitch-Lab"
    $VM = "VM-Lab"

    $Commutateur = Get-VMSwitch -Name $Switch -ErrorAction Stop
    $Cartes = @(Get-VMNetworkAdapter -VMName $VM -ErrorAction Stop)
    $Commutateur | Format-List Name, SwitchType
    $Cartes | Format-Table Name, SwitchName
    if ($Commutateur.SwitchType -eq "Internal" -and $Cartes.Count -eq 1 -and $Cartes[0].SwitchName -eq $Switch) {
        Write-Host "OK : commutateur interne et raccordement vérifiés."
    } else {
        Write-Warning "Commutateur ou raccordement inattendu."
    }
}
```
👉 Explication : configurer les adresses de test dans les systèmes et vérifier la connectivité. Reconnecter la VM à son ancien commutateur puis supprimer celui de test seulement s'il n'est plus utilisé.

## Référence

[Microsoft — New-VMSwitch](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vmswitch?view=windowsserver2025-ps)
