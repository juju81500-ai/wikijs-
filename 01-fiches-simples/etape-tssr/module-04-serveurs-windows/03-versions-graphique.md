# TSSR — Identifier une version Windows Server : graphique

- **Environnement** : Windows Server avec expérience utilisateur
- **Catégorie** : Windows Server / versions
- **Tags** : `tssr`, `windows-server`, `versions`, `gui`

## Objectif et variables

Identifier la version, l'édition et les rôles installés sur `FS01`. Adapter le nom au serveur de laboratoire.

Repères : Windows Server 2016, 2019, 2022 et 2025 sont des générations différentes. **Standard** et **Datacenter** sont des éditions avec des droits et fonctionnalités qui diffèrent ; **Server Core** et **Expérience utilisateur** sont des modes d'installation, pas des éditions. Vérifier la matrice et les licences Microsoft pour la version et la fonctionnalité choisies.

## Étapes

1. Sur `FS01`, ouvrir **Paramètres → Système → Informations système** et relever le nom du produit et la version.
2. Ouvrir **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**, sélectionner `FS01` et parcourir les rôles et fonctionnalités déjà installés, sans modifier la sélection.
3. Comparer les résultats avec les pages officielles de cycle de vie et de comparaison des éditions avant de choisir une migration ou une fonctionnalité.

## Validation et retour arrière

Noter version, édition, rôles et date de fin de support applicable. Aucune modification n'est effectuée. La présence d'un rôle dans l'assistant ne signifie pas qu'il est déjà installé.

## Références

- [Microsoft — Versions Windows Server](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info)
- [Microsoft — Comparaison Standard et Datacenter 2025](https://learn.microsoft.com/en-us/windows-server/get-started/editions-comparison-windows-server-2025)
