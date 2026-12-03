# Étapes TSSR — Révisions Windows Server

Ce parcours propose, pour chaque action, trois fiches distinctes : graphique, PowerShell et mixte. Les trois premières actions du module 1 sont disponibles ; les autres seront ajoutées progressivement.

## Module 1 — Installer et configurer un domaine Active Directory

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| 1. Installer AD DS et créer une forêt | [Graphique](module-01-active-directory/01-installation-graphique.md) | [PowerShell](module-01-active-directory/01-installation-powershell.md) | [Mixte](module-01-active-directory/01-installation-mixte.md) |
| 2. Configurer un suffixe UPN | [Graphique](module-01-active-directory/02-configuration-graphique.md) | [PowerShell](module-01-active-directory/02-configuration-powershell.md) | [Mixte](module-01-active-directory/02-configuration-mixte.md) |
| 3. Identifier les objets de l'annuaire | [Graphique](module-01-active-directory/03-objets-graphique.md) | [PowerShell](module-01-active-directory/03-objets-powershell.md) | [Mixte](module-01-active-directory/03-objets-mixte.md) |

## Laboratoire commun

Les fiches visent Windows Server 2022 ou 2025 avec expérience utilisateur. Utiliser une VM de test isolée, un compte administrateur autorisé et un nom de domaine choisi pour le laboratoire. Les adresses `192.0.2.0/24` et le domaine `example.com` sont réservés à la documentation : les remplacer par les valeurs du laboratoire.

| Élément | Exemple |
|---|---|
| Serveur / interface | `DC01` / `Ethernet` |
| IPv4 / passerelle | `192.0.2.10/24` / `192.0.2.1` |
| Domaine AD / NetBIOS | `ad.example.com` / `AD` |
| Suffixe UPN supplémentaire | `identites.example.com` |

La première action crée une **nouvelle forêt**, pas un contrôleur supplémentaire pour un domaine existant. Ne pas l'exécuter sur un serveur de production. Les procédures sont à valider dans le laboratoire ; elles n'ont pas été exécutées sur un serveur Windows dans ce dépôt.
