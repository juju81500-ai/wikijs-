# Packet Tracer — Créer des VLAN et un trunk

- **Environnement** : Cisco Packet Tracer, 2 commutateurs, simulation
- **Catégorie** : réseau / commutation
- **Tags** : `packet-tracer`, `cisco`, `vlan`, `trunk`, `802.1q`

## Objectif et variables

Séparer deux services en VLAN et les transporter entre deux commutateurs par un trunk.

| Variable | Valeur d'exemple |
|---|---|
| VLAN 10 | `COMPTA` |
| VLAN 20 | `TECH` |
| Ports d'accès VLAN 10 | `FastEthernet0/1` |
| Ports d'accès VLAN 20 | `FastEthernet0/2` |
| Port trunk | `GigabitEthernet0/1` |

Topologie : PC1 (192.0.2.11/24, VLAN 10) et PC2 (192.0.2.12/24, VLAN 20) sur SW1 ; SW2 identique ; SW1 et SW2 reliés par le port trunk. Les noms de ports varient selon le modèle : adapter.

## Étapes

### Méthode 1 — Graphique

1. Cliquer sur le commutateur > **Config > VLAN Database** : numéro `10`, nom `COMPTA`, **Add** ; idem `20` / `TECH`.
2. **INTERFACE > FastEthernet0/1** : **Trunk** reste décoché, choisir le VLAN d'accès `10` ; idem `0/2` avec `20`.
3. **INTERFACE > GigabitEthernet0/1** : passer **VLAN** sur **Trunk**.
4. Répéter sur SW2.
👉 Le menu déroulant propose accès ou trunk selon le port.

### Méthode 2 — Ligne de commande

```
enable
configure terminal
vlan 10
 name COMPTA
vlan 20
 name TECH
exit
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
end
write memory
```
👉 `allowed vlan` limite les VLAN transportés. Sur un commutateur 2960 de Packet Tracer, `switchport trunk encapsulation` n'est pas nécessaire.

### Méthode 3 — Mixte

Créer la topologie et câbler à la souris, coller le bloc CLI sur chaque commutateur, puis contrôler les ports dans **Config** (couleur verte = actif).

## Validation et retour arrière

```
show vlan brief
show interfaces trunk
```
Attendu : VLAN 10 et 20 avec leurs ports, trunk `Gig0/1` actif. Deux PC du même VLAN (ex. deux PC en VLAN 10) se pinguent ; deux PC de VLAN différents **ne** se pinguent **pas** (il faut un routeur : [inter-VLAN](03-inter-vlan.md)).

Retour arrière : `no vlan 10`, `no vlan 20`, puis remettre les ports en `switchport access vlan 1`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
