# Packet Tracer — VTP (diffusion des VLAN)

- **Environnement** : Cisco Packet Tracer, commutateurs
- **Catégorie** : réseau / commutation
- **Tags** : `packet-tracer`, `cisco`, `vtp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<DOMAINE_VTP>` | nom de domaine VTP |
| `<MDP_VTP>` | mot de passe |
| `<MODE>` | `server`, `client` ou `transparent` |

## Étapes

### Méthode 1 — Graphique
**Config > VLAN Database** sur le serveur. Les clients reçoivent les VLAN après les trunks.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
vtp mode <MODE>
vtp domain <DOMAINE_VTP>
vtp password <MDP_VTP>
vtp version 2
end
```
👉 Un commutateur avec un numéro de révision plus élevé écrase les VLAN du domaine : remettre à zéro un équipement neuf en mode `transparent` avant de le brancher.

### Méthode 3 — Mixte
Trunks et câblage en graphique, VTP en CLI.

## Validation et retour arrière

```
show vtp status
show vlan brief
```
Retour arrière : `vtp mode transparent`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
