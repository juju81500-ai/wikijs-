# TSSR — Réserver une adresse DHCP et tester : graphique

- **Environnement** : DHCP IPv4 Windows Server 2022 ou 2025, réseau de laboratoire
- **Catégorie** : DHCP / réservation
- **Tags** : `tssr`, `windows-server`, `dhcp`, `reservation`, `gui`

## Objectif et variables

Réserver `192.0.2.120` au client de test sur l'étendue `192.0.2.0/24`. Adapter les valeurs, relever l'identifiant client DHCPv4 effectivement utilisé, et vérifier que l'adresse est libre et dans l'étendue. L'identifiant peut être une adresse MAC ou un autre identifiant transmis par le client.

## Étapes

1. Depuis le client Windows de test, relever l'adresse physique avec `ipconfig /all` et contrôler son bail dans **Outils → DHCP → IPv4 → étendue → Baux d'adresses**. Vérifier l'identifiant affiché par le serveur pour ce client.
2. Dans l'étendue, clic droit sur **Réservations → Nouvelle réservation**.
3. Saisir un nom explicite, l'adresse libre choisie et l'identifiant du client. Laisser **Les deux** si le laboratoire utilise DHCP et BOOTP, sinon choisir le type approprié. Cliquer sur **Ajouter**.
4. Sur le client de test uniquement, renouveler son bail avec `ipconfig /release` puis `ipconfig /renew`. Ces commandes coupent temporairement la connectivité du client : ne pas les lancer sur le serveur administré à distance.

## Validation et retour arrière

Vérifier `ipconfig /all`, la réservation et le bail dans la console. L'adresse doit être celle réservée et les options DNS/passerelle correctes. En cas d'échec, vérifier identifiant, conflits et connectivité DHCP. Pour revenir en arrière, supprimer la réservation de test puis renouveler le bail du client.

## Référence

[Microsoft — DHCP dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top)
