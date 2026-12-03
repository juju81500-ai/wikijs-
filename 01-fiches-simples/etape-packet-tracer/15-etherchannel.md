# Packet Tracer — EtherChannel (LACP / PAgP)

- **Environnement** : Cisco Packet Tracer, commutateurs
- **Catégorie** : réseau / agrégation
- **Tags** : `packet-tracer`, `cisco`, `etherchannel`, `lacp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<PORTS>` | liens à agréger (ex. `range GigabitEthernet0/1 - 2`) |
| `<N_GROUPE>` | numéro de groupe |
| `<MODE>` | LACP : `active` ou `passive` ; PAgP : `desirable` ou `auto` |

## Étapes

### Méthode 1 — Graphique
Aucun écran : CLI.

### Méthode 2 — Ligne de commande
LACP :
```
enable
configure terminal
interface <PORTS>
 channel-group <N_GROUPE> mode <MODE>
exit
interface port-channel <N_GROUPE>
 switchport mode trunk
end
write memory
```
👉 Les deux extrémités doivent avoir la même vitesse, le même duplex et le même mode de trunk. Si le protocole est refusé, utiliser `mode on` (statique) et comparer.

### Méthode 3 — Mixte
Câbler plusieurs liens en graphique, regrouper en CLI.

## Validation et retour arrière

```
show etherchannel summary
```
Attendu : `Po<N_GROUPE>(SU)` avec les ports `(P)`.
Retour arrière : `no interface port-channel <N_GROUPE>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
