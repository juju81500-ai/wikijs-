# Packet Tracer — Interfaces, routes statiques et route par défaut

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / routage
- **Tags** : `packet-tracer`, `cisco`, `routage`, `statique`

## Objectif et variables

Adresser un routeur et lui indiquer comment joindre des réseaux distants.

| Variable | Rôle |
|---|---|
| `<INT>` / `<IP>` / `<MASQUE>` | interface et son adresse |
| `<RESEAU_DIST>` / `<MASQUE_DIST>` | réseau à atteindre |
| `<SAUT_SUIVANT>` | IP du routeur voisin (ou `<INT_SORTIE>`) |
| `<DISTANCE>` | distance administrative (route flottante, ex. 200) |

## Étapes

### Méthode 1 — Graphique
**Config > INTERFACE** : cocher **On**, saisir IP et masque. **Config > ROUTING > Static** : réseau, masque, saut suivant, **Add**.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
interface <INT>
 ip address <IP> <MASQUE>
 no shutdown
exit
ip route <RESEAU_DIST> <MASQUE_DIST> <SAUT_SUIVANT>
ip route 0.0.0.0 0.0.0.0 <SAUT_SUIVANT>
ip route <RESEAU_DIST> <MASQUE_DIST> <SAUT_SUIVANT_2> <DISTANCE>
end
write memory
```
👉 Ligne 1 : route statique ; ligne 2 : route par défaut ; ligne 3 : route de secours (flottante). Retirer les lignes inutiles.

### Méthode 3 — Mixte
Interfaces en graphique, routes en CLI. Les PC doivent avoir la passerelle de leur routeur.

## Validation et retour arrière

```
show ip route
show ip interface brief
ping <IP_DISTANTE>
```
Une route doit exister dans les deux sens, sinon le ping échoue au retour.
Retour arrière : `no ip route <RESEAU_DIST> <MASQUE_DIST> <SAUT_SUIVANT>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
