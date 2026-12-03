# Packet Tracer — VLAN, ports d'accès et trunk

- **Environnement** : Cisco Packet Tracer, commutateurs
- **Catégorie** : réseau / commutation
- **Tags** : `packet-tracer`, `cisco`, `vlan`, `trunk`, `802.1q`

## Objectif et variables

Séparer des services en VLAN et les transporter entre commutateurs.

| Variable | Rôle |
|---|---|
| `<VLAN_A>` / `<NOM_A>` | numéro et nom du 1er VLAN |
| `<VLAN_B>` / `<NOM_B>` | numéro et nom du 2e VLAN |
| `<PORT_A>` / `<PORT_B>` | ports d'accès (ex. `FastEthernet0/1`, ou plage `range FastEthernet0/1 - 10`) |
| `<PORT_TRUNK>` | port vers l'autre commutateur |
| `<VLAN_NATIF>` | VLAN natif inutilisé (ex. 999) |
| `<VLAN_GESTION>` | VLAN d'administration |

## Étapes

### Méthode 1 — Graphique
**Config > VLAN Database** : numéro, nom, **Add**. **INTERFACE > port** : choisir le VLAN (mode accès) ou **Trunk**.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
vlan <VLAN_A>
 name <NOM_A>
vlan <VLAN_B>
 name <NOM_B>
vlan <VLAN_NATIF>
 name NATIF
exit
interface <PORT_A>
 switchport mode access
 switchport access vlan <VLAN_A>
interface <PORT_B>
 switchport mode access
 switchport access vlan <VLAN_B>
interface <PORT_TRUNK>
 switchport mode trunk
 switchport trunk native vlan <VLAN_NATIF>
 switchport trunk allowed vlan <VLAN_A>,<VLAN_B>,<VLAN_GESTION>
end
write memory
```
👉 Si le commutateur exige l'encapsulation (modèles 3560), ajouter avant `mode trunk` : `switchport trunk encapsulation dot1q`.

### Méthode 3 — Mixte
Câblage et VLAN en graphique, trunks en CLI.

## Validation et retour arrière

```
show vlan brief
show interfaces trunk
```
Deux PC du même VLAN se pinguent ; des VLAN différents ne se pinguent pas sans routeur ([inter-VLAN](03-inter-vlan.md)).
Retour arrière : `no vlan <VLAN_A>` et remettre les ports en `switchport access vlan 1`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
