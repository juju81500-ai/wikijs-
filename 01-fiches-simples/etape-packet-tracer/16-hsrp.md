# Packet Tracer — HSRP (passerelle redondante)

- **Environnement** : Cisco Packet Tracer, 2 routeurs ou commutateurs L3
- **Catégorie** : réseau / haute disponibilité
- **Tags** : `packet-tracer`, `cisco`, `hsrp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<INT>` | interface LAN |
| `<IP_REELLE>` / `<MASQUE>` | adresse propre à chaque routeur |
| `<GROUPE>` | numéro de groupe HSRP |
| `<IP_VIRTUELLE>` | passerelle donnée aux PC |
| `<PRIORITE>` | 110 sur le principal, 100 par défaut sur l'autre |

## Étapes

### Méthode 1 — Graphique
PC : passerelle = `<IP_VIRTUELLE>` dans **IP Configuration**. HSRP en CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
interface <INT>
 ip address <IP_REELLE> <MASQUE>
 standby version 2
 standby <GROUPE> ip <IP_VIRTUELLE>
 standby <GROUPE> priority <PRIORITE>
 standby <GROUPE> preempt
 no shutdown
end
write memory
```

### Méthode 3 — Mixte
IP des PC en graphique, HSRP en CLI, puis éteindre l'interface du principal pour tester.

## Validation et retour arrière

```
show standby brief
```
Attendu : un routeur `Active`, l'autre `Standby`. Couper le principal : le ping vers la passerelle continue.
Retour arrière : `no standby <GROUPE>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
