# TSSR — Installer Hyper-V : graphique

- **Environnement** : Windows Server 2022 ou 2025 avec expérience utilisateur, hôte de laboratoire
- **Catégorie** : virtualisation / Hyper-V
- **Tags** : `tssr`, `windows-server`, `hyper-v`, `gui`

## Objectif et variables

Installer Hyper-V sur `HV01`, à adapter. Vérifier la virtualisation matérielle activée dans le firmware, la compatibilité CPU et les ressources ; si l'hôte est une VM, vérifier la prise en charge et l'activation de la virtualisation imbriquée par l'hyperviseur parent. Prévoir un redémarrage.

## Étapes

1. **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**. Choisir l'installation basée sur un rôle, puis `HV01`.
2. Cocher **Hyper-V** et accepter les outils proposés.
3. Dans les pages Hyper-V, ne pas sélectionner de carte réseau pour un commutateur externe avant validation du plan réseau. Conserver les emplacements de stockage adaptés au laboratoire.
4. Installer le rôle et redémarrer si demandé.

## Validation et retour arrière

Ouvrir **Gestionnaire de serveur → Outils → Gestionnaire Hyper-V** et vérifier la connexion à `HV01`. Consulter les erreurs si le service ne démarre pas. Pour retirer le rôle, déplacer ou arrêter les VM et planifier le changement avant désinstallation.

## Référence

[Microsoft — Installer Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/install-hyper-v)
