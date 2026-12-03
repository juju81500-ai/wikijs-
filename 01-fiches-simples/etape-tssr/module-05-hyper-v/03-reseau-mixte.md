# TSSR — Configurer le réseau virtuel Hyper-V : mixte

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / réseau
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `reseau`, `mixte`

## Objectif et variables

Créer le commutateur interne `vSwitch-Lab` et connecter `VM-Lab`. Adapter les noms. Ce type relie l'hôte et les VM concernées sans connexion directe au réseau physique.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Switch = "vSwitch-Lab"
   New-VMSwitch -Name $Switch -SwitchType Internal
   ```
   👉 Explication : créer un commutateur de laboratoire sans modifier la carte réseau physique.

2. **Graphique** : dans **Gestionnaire Hyper-V → VM-Lab → Paramètres → Carte réseau**, noter l'ancien commutateur, choisir `vSwitch-Lab`, puis valider.
3. Configurer les adresses de test dans les systèmes et vérifier la connectivité entre l'hôte et la VM.

## Validation et retour arrière

La carte doit afficher le commutateur interne choisi. Reconnecter la VM au commutateur initial avant de supprimer celui de test s'il n'est plus utilisé.

## Référence

[Microsoft — New-VMSwitch](https://learn.microsoft.com/en-us/powershell/module/hyper-v/new-vmswitch?view=windowsserver2025-ps)
