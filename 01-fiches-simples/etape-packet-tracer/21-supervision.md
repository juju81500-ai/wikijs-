# Packet Tracer — NTP, Syslog, SNMP, CDP et LLDP

- **Environnement** : Cisco Packet Tracer, routeurs et commutateurs
- **Catégorie** : réseau / supervision
- **Tags** : `packet-tracer`, `cisco`, `ntp`, `syslog`, `snmp`, `cdp`, `lldp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<IP_NTP>` | serveur de temps (service NTP d'un Server) |
| `<IP_SYSLOG>` | serveur syslog |
| `<COMMUNAUTE_RO>` | communauté SNMP lecture seule |
| `<INT_SANS_CDP>` | interface où couper CDP |

## Étapes

### Méthode 1 — Graphique
Serveur : **Services > NTP / SYSLOG** : **On**. Les équipements se règlent en CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
ntp server <IP_NTP>
service timestamps log datetime msec
logging host <IP_SYSLOG>
logging trap informational
snmp-server community <COMMUNAUTE_RO> ro
lldp run
interface <INT_SANS_CDP>
 no cdp enable
end
write memory
```
👉 CDP est actif par défaut ; couper CDP sur les liens vers l'extérieur.

### Méthode 3 — Mixte
Services en graphique, équipements en CLI.

## Validation et retour arrière

```
show ntp status
show logging
show cdp neighbors detail
show lldp neighbors
```
Retour arrière : préfixer chaque commande par `no`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
