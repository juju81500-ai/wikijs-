# Packet Tracer — Routage inter-VLAN (router on a stick)

- **Environnement** : Cisco Packet Tracer, routeur + commutateur
- **Catégorie** : réseau / routage
- **Tags** : `packet-tracer`, `cisco`, `inter-vlan`, `dot1q`

## Objectif et variables

Faire communiquer des VLAN ([fiche VLAN](02-vlan-trunk.md)) avec un seul lien routeur.

| Variable | Rôle |
|---|---|
| `<INT_ROUTEUR>` | interface physique (ex. `GigabitEthernet0/0`) |
| `<VLAN_A>` / `<VLAN_B>` | numéros de VLAN |
| `<IP_GW_A>` / `<IP_GW_B>` | passerelles (adresse du routeur dans chaque VLAN) |
| `<MASQUE_A>` / `<MASQUE_B>` | masques |
| `<PORT_VERS_ROUTEUR>` | port du commutateur, en trunk |

## Étapes

### Méthode 1 — Graphique
Commutateur : port vers le routeur en **Trunk**. PC : **Desktop > IP Configuration** (adresse, masque, passerelle = `<IP_GW_x>`). Les sous-interfaces se font en CLI.

### Méthode 2 — Ligne de commande
Routeur :
```
enable
configure terminal
interface <INT_ROUTEUR>
 no shutdown
interface <INT_ROUTEUR>.<VLAN_A>
 encapsulation dot1Q <VLAN_A>
 ip address <IP_GW_A> <MASQUE_A>
interface <INT_ROUTEUR>.<VLAN_B>
 encapsulation dot1Q <VLAN_B>
 ip address <IP_GW_B> <MASQUE_B>
end
write memory
```
Commutateur :
```
configure terminal
interface <PORT_VERS_ROUTEUR>
 switchport mode trunk
end
```

### Méthode 3 — Mixte
Adresses des PC en graphique, routeur et commutateur en CLI.

## Validation et retour arrière

```
show ip interface brief
show ip route
```
Attendu : sous-interfaces `up/up`, routes `C`. Ping entre PC de VLAN différents.
Retour arrière : `no interface <INT_ROUTEUR>.<VLAN_A>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
