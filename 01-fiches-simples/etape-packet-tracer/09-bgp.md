# Packet Tracer — BGP de base (eBGP)

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / routage externe
- **Tags** : `packet-tracer`, `cisco`, `bgp`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<AS_LOCAL>` / `<AS_VOISIN>` | numéros d'AS (privés : 64512-65534) |
| `<IP_VOISIN>` | adresse du voisin |
| `<RESEAU>` / `<MASQUE>` | réseau à annoncer (doit exister dans la table de routage) |

## Étapes

### Méthode 1 — Graphique
**Config > ROUTING > BGP** : AS local, voisin et son AS, réseau.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
router bgp <AS_LOCAL>
 neighbor <IP_VOISIN> remote-as <AS_VOISIN>
 network <RESEAU> mask <MASQUE>
end
write memory
```
👉 BGP n'annonce un réseau que s'il est présent à l'identique dans la table de routage.

### Méthode 3 — Mixte
IP en graphique, BGP en CLI.

## Validation et retour arrière

```
show ip bgp summary
show ip bgp
```
Attendu : voisin en état numérique (nombre de préfixes), pas `Active`/`Idle`.
Retour arrière : `no router bgp <AS_LOCAL>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
