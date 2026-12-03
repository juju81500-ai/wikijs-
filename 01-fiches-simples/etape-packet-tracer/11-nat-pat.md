# Packet Tracer — NAT statique, dynamique et PAT

- **Environnement** : Cisco Packet Tracer, routeur de bordure
- **Catégorie** : réseau / NAT
- **Tags** : `packet-tracer`, `cisco`, `nat`, `pat`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<INT_INTERNE>` / `<INT_EXTERNE>` | interfaces inside / outside |
| `<RESEAU_LAN>` / `<WILDCARD>` | réseau à traduire |
| `<ACL_NAT>` | numéro ou nom d'ACL |
| `<POOL>` / `<IP_DEBUT>` / `<IP_FIN>` / `<MASQUE>` | pool d'adresses publiques (NAT dynamique) |
| `<IP_PRIVEE>` / `<IP_PUBLIQUE>` | serveur publié (NAT statique) |
| `<SAUT_SUIVANT>` | passerelle vers « Internet » |

## Étapes

### Méthode 1 — Graphique
Aucun écran NAT : câbler, régler IP en **Config**, puis CLI.

### Méthode 2 — Ligne de commande
Commun :
```
enable
configure terminal
interface <INT_INTERNE>
 ip nat inside
interface <INT_EXTERNE>
 ip nat outside
exit
access-list <ACL_NAT> permit <RESEAU_LAN> <WILDCARD>
ip route 0.0.0.0 0.0.0.0 <SAUT_SUIVANT>
```
PAT (une seule IP publique) :
```
ip nat inside source list <ACL_NAT> interface <INT_EXTERNE> overload
```
NAT dynamique (pool) :
```
ip nat pool <POOL> <IP_DEBUT> <IP_FIN> netmask <MASQUE>
ip nat inside source list <ACL_NAT> pool <POOL>
```
NAT statique (publier un serveur) :
```
ip nat inside source static <IP_PRIVEE> <IP_PUBLIQUE>
```
Terminer par `end` puis `write memory`. Choisir **une seule** des trois traductions par besoin.

### Méthode 3 — Mixte
IP en graphique, NAT en CLI, observation de l'adresse source en **Simulation**.

## Validation et retour arrière

```
show ip nat translations
show ip nat statistics
```
Retour arrière : réutiliser la commande `ip nat ...` précédée de `no`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
