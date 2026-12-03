# Packet Tracer — NAT/PAT vers « Internet »

- **Environnement** : Cisco Packet Tracer, 1 routeur, 1 LAN, 1 serveur externe, simulation
- **Catégorie** : réseau / NAT
- **Tags** : `packet-tracer`, `cisco`, `nat`, `pat`

## Objectif et variables

Faire sortir le LAN privé derrière l'adresse de l'interface externe (PAT).

| Variable | Valeur d'exemple |
|---|---|
| Interface interne | `GigabitEthernet0/0` (192.0.2.1/24) |
| Interface externe | `GigabitEthernet0/1` (203.0.113.2/30) |
| ACL de sélection | `1` |
| Serveur externe | `203.0.113.1` |

## Étapes

### Méthode 1 — Graphique

Aucune page graphique pour le NAT : câbler, régler IP et masque dans **Config**, puis passer à la CLI.

### Méthode 2 — Ligne de commande

```
enable
configure terminal
access-list 1 permit 192.0.2.0 0.0.0.255
interface GigabitEthernet0/0
 ip nat inside
interface GigabitEthernet0/1
 ip nat outside
exit
ip nat inside source list 1 interface GigabitEthernet0/1 overload
ip route 0.0.0.0 0.0.0.0 203.0.113.1
end
write memory
```
👉 `overload` active le PAT ; la route par défaut envoie le trafic vers le « fournisseur ».

### Méthode 3 — Mixte

Adresses en graphique, NAT en CLI, observation du changement d'adresse source dans **Simulation** (cliquer sur le paquet > **Outbound PDU Details**).

## Validation et retour arrière

```
show ip nat translations
show ip nat statistics
```
Attendu : après un ping d'un PC vers `203.0.113.1`, une traduction apparaît. Le serveur externe ne doit voir que `203.0.113.2`.

Retour arrière : `no ip nat inside source list 1 interface GigabitEthernet0/1 overload`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
