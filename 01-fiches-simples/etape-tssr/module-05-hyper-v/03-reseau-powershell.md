# TSSR — Configurer le réseau virtuel Hyper-V : PowerShell

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / réseau
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `reseau`, `powershell`

## Objectif et variables

Créer un commutateur interne et y connecter une VM disposant d'une seule carte virtuelle. Adapter les noms au laboratoire et noter la connexion initiale.

```powershell
$Switch = "vSwitch-Lab"
$VM = "VM-Lab"
```
👉 Explication : un commutateur interne relie l'hôte et les VM connectées, sans accès direct au réseau physique.

## Étapes

```powershell
Get-VMNetworkAdapter -VMName $VM
New-VMSwitch -Name $Switch -SwitchType Internal
Connect-VMNetworkAdapter -VMName $VM -SwitchName $Switch
```
👉 Explication : noter l'ancien commutateur avant de changer la connexion. Si la VM possède plusieurs cartes, utiliser `-Name` pour sélectionner la bonne.

## Validation et retour arrière

```powershell
Get-VMSwitch -Name $Switch
Get-VMNetworkAdapter -VMName $VM
```
👉 Explication : configurer les adresses de test dans les systèmes et vérifier la connectivité. Reconnecter la VM à son ancien commutateur puis supprimer celui de test seulement s'il n'est plus utilisé.

## Référence

[Microsoft — New-VMSwitch](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vmswitch?view=windowsserver2025-ps)
