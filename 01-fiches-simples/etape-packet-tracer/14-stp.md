# Packet Tracer — Spanning Tree (RSTP, PortFast, BPDU Guard, racine)

- **Environnement** : Cisco Packet Tracer, commutateurs
- **Catégorie** : réseau / commutation
- **Tags** : `packet-tracer`, `cisco`, `stp`, `rstp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<VLAN>` | VLAN concerné |
| `<PRIORITE>` | priorité (multiple de 4096, ex. 4096) |
| `<PORT_ACCES>` | ports vers les PC |

## Étapes

### Méthode 1 — Graphique
Aucun écran : observer les liens orange/verts après câblage.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
spanning-tree mode rapid-pvst
spanning-tree vlan <VLAN> priority <PRIORITE>
interface <PORT_ACCES>
 spanning-tree portfast
 spanning-tree bpduguard enable
end
write memory
```
👉 Variante : `spanning-tree vlan <VLAN> root primary`. PortFast et BPDU Guard seulement sur des ports de terminaux.

### Méthode 3 — Mixte
Câblage en graphique (créer une boucle volontairement), STP en CLI.

## Validation et retour arrière

```
show spanning-tree
show spanning-tree summary
```
Repérer `This bridge is the root` sur le commutateur choisi.
Retour arrière : `no spanning-tree vlan <VLAN> priority`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
