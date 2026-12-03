# TSSR — Configurer le réseau virtuel Hyper-V : graphique

- **Environnement** : Windows Server avec Hyper-V, laboratoire
- **Catégorie** : virtualisation / réseau
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `reseau`, `gui`

## Objectif et variables

Créer un commutateur **interne** `vSwitch-Lab`, puis y connecter la VM de test `VM-Lab`. Un commutateur interne relie l'hôte et les VM qui y sont connectées, sans accès direct au réseau physique.

## Étapes

1. Dans **Gestionnaire Hyper-V**, sélectionner l'hôte → **Gestionnaire de commutateur virtuel**.
2. Choisir **Interne → Créer le commutateur virtuel**, nommer `vSwitch-Lab`, puis **Appliquer**.
3. Clic droit sur `VM-Lab` → **Paramètres → Carte réseau** ; sélectionner `vSwitch-Lab` et valider.
4. Configurer les adresses de test dans les systèmes concernés et tester la connectivité entre hôte et VM selon le plan du laboratoire.

## Validation et retour arrière

Vérifier le type du commutateur et la connexion de la carte. Pour revenir en arrière, reconnecter la VM à son commutateur initial puis supprimer le commutateur de test s'il n'est plus utilisé. Un commutateur externe utilise une carte physique et peut interrompre l'accès à l'hôte : le planifier séparément.

## Référence

[Microsoft — Créer un commutateur virtuel](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/create-a-virtual-switch-for-hyper-v-virtual-machines)
