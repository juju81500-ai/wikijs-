# Packet Tracer — Mode simulation, PDU et dépannage

- **Environnement** : Cisco Packet Tracer
- **Catégorie** : outils / dépannage
- **Tags** : `packet-tracer`, `simulation`, `depannage`, `pdu`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<SOURCE>` / `<DESTINATION>` | équipements du test |
| `<IP_DEST>` | adresse testée |
| `<PROTOCOLES>` | filtres d'événements (Edit Filters) |

## Étapes

### Méthode 1 — Graphique
1. Passer en **Simulation** (bas droite).
2. **Add Simple PDU** (enveloppe fermée) puis cliquer `<SOURCE>` et `<DESTINATION>`. **Add Complex PDU** permet de choisir protocole, port, taille.
3. **Edit Filters** : cocher `<PROTOCOLES>`.
4. **Capture / Forward** pour avancer pas à pas ; cliquer sur l'enveloppe : onglets **OSI Model**, **Inbound/Outbound PDU Details**.
5. **Realtime** pour revenir au mode normal.

### Méthode 2 — Ligne de commande
Méthode par couches, en partant du bas :
```
show ip interface brief
show interfaces <INT>
show vlan brief
show ip route
show running-config
ping <IP_DEST>
traceroute <IP_DEST>
debug ip packet
undebug all
```
👉 Côté PC : `ipconfig`, `arp -a`, `tracert <IP_DEST>`. `debug` est lourd : toujours finir par `undebug all`.

### Méthode 3 — Mixte
Repérer en simulation l'équipement où le paquet est rejeté, puis analyser celui-ci en CLI.

## Validation et retour arrière

Une liaison est saine quand les voyants sont verts et le ping réussit. Causes fréquentes : interface en `shutdown`, mauvais masque ou VLAN, route de retour absente, ACL.
Retour arrière : bouton **Reset Simulation**.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
