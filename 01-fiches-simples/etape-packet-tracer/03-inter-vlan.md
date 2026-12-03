# Packet Tracer — Routage inter-VLAN (router on a stick)

- **Environnement** : Cisco Packet Tracer, 1 routeur, 1 commutateur, simulation
- **Catégorie** : réseau / routage
- **Tags** : `packet-tracer`, `cisco`, `inter-vlan`, `dot1q`

## Objectif et variables

Faire communiquer les VLAN 10 et 20 de la [fiche VLAN](02-vlan-trunk.md) via un seul lien du routeur.

| Variable | Valeur d'exemple |
|---|---|
| Interface routeur | `GigabitEthernet0/0` |
| VLAN 10 : passerelle | `192.0.2.1/26` (réseau 192.0.2.0/26) |
| VLAN 20 : passerelle | `192.0.2.65/26` (réseau 192.0.2.64/26) |
| Port commutateur vers routeur | `GigabitEthernet0/2` en trunk |

PC1 : 192.0.2.10, passerelle 192.0.2.1 ; PC2 : 192.0.2.70, passerelle 192.0.2.65 (masque 255.255.255.192).

## Étapes

### Méthode 1 — Graphique

Sur le routeur, **Config > INTERFACE** n'offre pas les sous-interfaces : utiliser la méthode 2 pour le routeur. Sur le commutateur, mettre le port vers le routeur en **Trunk** (Config > INTERFACE). Sur chaque PC : **Desktop > IP Configuration** (adresse, masque, passerelle).

### Méthode 2 — Ligne de commande

Routeur :
```
enable
configure terminal
interface GigabitEthernet0/0
 no shutdown
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.0.2.1 255.255.255.192
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.0.2.65 255.255.255.192
end
write memory
```
Commutateur :
```
configure terminal
interface GigabitEthernet0/2
 switchport mode trunk
end
```
👉 Chaque sous-interface porte la passerelle d'un VLAN ; l'interface physique reste sans adresse.

### Méthode 3 — Mixte

Câbler et régler les adresses des PC en graphique, coller les blocs CLI sur routeur et commutateur.

## Validation et retour arrière

```
show ip interface brief
show ip route
```
Attendu : sous-interfaces `up/up`, deux routes `C` connectées. Depuis PC1 : `ping 192.0.2.70` doit réussir (le premier paquet peut être perdu : ARP).

Retour arrière : `no interface GigabitEthernet0/0.10` et `.20`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
