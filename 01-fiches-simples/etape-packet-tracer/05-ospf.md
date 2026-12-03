# Packet Tracer — Routage dynamique OSPF

- **Environnement** : Cisco Packet Tracer, 2 routeurs ou plus, simulation
- **Catégorie** : réseau / routage dynamique
- **Tags** : `packet-tracer`, `cisco`, `ospf`

## Objectif et variables

Remplacer les routes statiques de la [fiche précédente](04-routage-statique.md) par OSPF (zone 0).

| Variable | Valeur d'exemple |
|---|---|
| Processus | `1` |
| Router-ID R1 / R2 | `1.1.1.1` / `2.2.2.2` |
| Zone | `0` |
| Réseaux R1 | `192.0.2.0/24`, `203.0.113.0/30` |
| Réseaux R2 | `198.51.100.0/24`, `203.0.113.0/30` |

## Étapes

### Méthode 1 — Graphique

**Config > ROUTING > OSPF** : processus `1`, saisir les réseaux avec **masque inverse** (wildcard) et la zone, **Add**. Le router-ID se règle en CLI.

### Méthode 2 — Ligne de commande

R1 (retirer d'abord les routes statiques avec `no ip route ...`) :
```
enable
configure terminal
router ospf 1
 router-id 1.1.1.1
 network 192.0.2.0 0.0.0.255 area 0
 network 203.0.113.0 0.0.0.3 area 0
 passive-interface GigabitEthernet0/0
end
write memory
```
R2 : `router-id 2.2.2.2`, `network 198.51.100.0 0.0.0.255 area 0`, `network 203.0.113.0 0.0.0.3 area 0`, `passive-interface GigabitEthernet0/0`.
👉 `passive-interface` évite d'envoyer OSPF vers les PC.

### Méthode 3 — Mixte

Adresses en graphique, OSPF en CLI, puis observer les paquets OSPF dans **Simulation**.

## Validation et retour arrière

```
show ip ospf neighbor
show ip route ospf
```
Attendu : voisin en `FULL`, route `O 198.51.100.0/24`. Si le voisin reste en `INIT` ou `EXSTART`, vérifier masques et zone.

Retour arrière : `no router ospf 1`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
