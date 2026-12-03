# Packet Tracer — Routage statique entre deux routeurs

- **Environnement** : Cisco Packet Tracer, 2 routeurs, simulation
- **Catégorie** : réseau / routage
- **Tags** : `packet-tracer`, `cisco`, `routage`, `statique`

## Objectif et variables

Relier deux LAN par un lien série ou Ethernet entre R1 et R2 avec des routes statiques.

| Variable | Valeur d'exemple |
|---|---|
| LAN de R1 | `192.0.2.0/24`, R1 = `192.0.2.1` |
| LAN de R2 | `198.51.100.0/24`, R2 = `198.51.100.1` |
| Lien R1–R2 | `203.0.113.0/30` : R1 `.1`, R2 `.2` |
| Interfaces | LAN `Gi0/0`, lien `Gi0/1` |

## Étapes

### Méthode 1 — Graphique

Sur chaque routeur : **Config > INTERFACE** : cocher **On**, saisir IP et masque. **Config > ROUTING > Static** : réseau distant, masque, saut suivant (voir méthode 2).

### Méthode 2 — Ligne de commande

R1 :
```
enable
configure terminal
interface GigabitEthernet0/0
 ip address 192.0.2.1 255.255.255.0
 no shutdown
interface GigabitEthernet0/1
 ip address 203.0.113.1 255.255.255.252
 no shutdown
exit
ip route 198.51.100.0 255.255.255.0 203.0.113.2
end
write memory
```
R2 : mêmes commandes avec ses adresses (`198.51.100.1`, `203.0.113.2`) et `ip route 192.0.2.0 255.255.255.0 203.0.113.1`.

### Méthode 3 — Mixte

Interfaces et IP en graphique (Config), route statique en CLI ou dans **ROUTING > Static**.

## Validation et retour arrière

```
show ip route
ping 198.51.100.1
```
Attendu : une ligne `S 198.51.100.0/24`. Les PC doivent avoir la passerelle de leur routeur. Une route statique doit exister dans les deux sens, sinon le ping échoue au retour.

Retour arrière : `no ip route 198.51.100.0 255.255.255.0 203.0.113.2`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
