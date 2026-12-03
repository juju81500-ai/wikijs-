# Packet Tracer — Port security et durcissement de ports

- **Environnement** : Cisco Packet Tracer, commutateur
- **Catégorie** : réseau / sécurité niveau 2
- **Tags** : `packet-tracer`, `cisco`, `port-security`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<PORT>` | port ou plage (`range FastEthernet0/1 - 20`) |
| `<NB_MAC>` | nombre maximal de MAC |
| `<ACTION>` | `shutdown`, `restrict` ou `protect` |
| `<PORTS_INUTILISES>` | ports à éteindre |
| `<VLAN_POUBELLE>` | VLAN sans usage pour les ports inutilisés |

## Étapes

### Méthode 1 — Graphique
**Config > INTERFACE** : décocher **On** pour éteindre un port. Le reste en CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
interface <PORT>
 switchport mode access
 switchport port-security
 switchport port-security maximum <NB_MAC>
 switchport port-security mac-address sticky
 switchport port-security violation <ACTION>
exit
interface <PORTS_INUTILISES>
 switchport access vlan <VLAN_POUBELLE>
 shutdown
end
write memory
```

### Méthode 3 — Mixte
Brancher les PC en graphique, coller la CLI, puis brancher un intrus pour tester.

## Validation et retour arrière

```
show port-security interface <PORT>
show port-security address
```
Réactiver un port en erreur : `shutdown` puis `no shutdown`. Retour arrière : `no switchport port-security`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
