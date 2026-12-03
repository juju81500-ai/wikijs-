# Packet Tracer — Routage dynamique RIPv2

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / routage dynamique
- **Tags** : `packet-tracer`, `cisco`, `rip`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<RESEAU_1>`, `<RESEAU_2>` | réseaux directement connectés (adresse de réseau classful) |
| `<INT_LAN>` | interface vers les PC (passive) |

## Étapes

### Méthode 1 — Graphique
**Config > ROUTING > RIP** : saisir chaque `<RESEAU_x>`, **Add**. La version 2 se règle en CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
router rip
 version 2
 no auto-summary
 network <RESEAU_1>
 network <RESEAU_2>
 passive-interface <INT_LAN>
end
write memory
```
👉 RIP déclare des réseaux classful (ex. `192.168.1.0`), sans masque.

### Méthode 3 — Mixte
IP en graphique, RIP en CLI.

## Validation et retour arrière

```
show ip protocols
show ip route rip
```
Attendu : routes `R`. Retour arrière : `no router rip`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
