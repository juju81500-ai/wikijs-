# Packet Tracer — Commutateur de niveau 3 (SVI) et gestion

- **Environnement** : Cisco Packet Tracer, commutateur 3560 / 3650
- **Catégorie** : réseau / commutation L3
- **Tags** : `packet-tracer`, `cisco`, `svi`, `switch-l3`

## Objectif et variables

Router entre VLAN directement sur le commutateur, ou lui donner une IP de gestion.

| Variable | Rôle |
|---|---|
| `<VLAN_A>` / `<VLAN_B>` | VLAN existants |
| `<IP_SVI_A>` / `<IP_SVI_B>` | passerelles |
| `<MASQUE_A>` / `<MASQUE_B>` | masques |
| `<PORT_ROUTE>` / `<IP_PORT>` / `<MASQUE_P>` | port routé vers un routeur |
| `<IP_GESTION>` / `<MASQUE_G>` / `<GW_GESTION>` | gestion d'un commutateur L2 |

## Étapes

### Méthode 1 — Graphique
Pas d'écran pour les SVI : créer les VLAN dans **Config > VLAN Database**, le reste en CLI.

### Méthode 2 — Ligne de commande
Commutateur L3 :
```
enable
configure terminal
ip routing
interface vlan <VLAN_A>
 ip address <IP_SVI_A> <MASQUE_A>
 no shutdown
interface vlan <VLAN_B>
 ip address <IP_SVI_B> <MASQUE_B>
 no shutdown
interface <PORT_ROUTE>
 no switchport
 ip address <IP_PORT> <MASQUE_P>
end
write memory
```
Commutateur L2 (gestion) :
```
configure terminal
interface vlan <VLAN_GESTION>
 ip address <IP_GESTION> <MASQUE_G>
 no shutdown
ip default-gateway <GW_GESTION>
end
```
👉 Un SVI ne passe `up` que si le VLAN existe et qu'un port actif y appartient.

### Méthode 3 — Mixte
VLAN et câblage en graphique, SVI en CLI.

## Validation et retour arrière

```
show ip interface brief
show ip route
```
Retour arrière : `no interface vlan <VLAN_A>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
