# Packet Tracer — Routage dynamique EIGRP

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / routage dynamique
- **Tags** : `packet-tracer`, `cisco`, `eigrp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<AS>` | numéro de système autonome (identique sur tous les routeurs) |
| `<RESEAU>` / `<WILDCARD>` | réseau et masque inverse |
| `<INT_LAN>` | interface passive |
| `<ROUTER_ID>` | identifiant du routeur |

## Étapes

### Méthode 1 — Graphique
**Config > ROUTING > EIGRP** : AS, réseau + wildcard, **Add**.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
router eigrp <AS>
 eigrp router-id <ROUTER_ID>
 network <RESEAU> <WILDCARD>
 passive-interface <INT_LAN>
 no auto-summary
end
write memory
```

### Méthode 3 — Mixte
IP en graphique, EIGRP en CLI.

## Validation et retour arrière

```
show ip eigrp neighbors
show ip route eigrp
```
Attendu : voisins listés, routes `D`. Si aucun voisin : AS ou masques différents.
Retour arrière : `no router eigrp <AS>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
