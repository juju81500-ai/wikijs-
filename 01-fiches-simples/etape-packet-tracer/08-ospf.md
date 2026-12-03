# Packet Tracer — Routage dynamique OSPF

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / routage dynamique
- **Tags** : `packet-tracer`, `cisco`, `ospf`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<PROCESS>` | numéro de processus (local) |
| `<ROUTER_ID>` | identifiant unique, format IPv4 |
| `<RESEAU>` / `<WILDCARD>` | réseau et masque inverse |
| `<ZONE>` | zone (0 = backbone) |
| `<INT_LAN>` | interface passive |
| `<COUT_REF>` | bande passante de référence en Mb/s (ex. 10000) |
| `<MDP_OSPF>` | clé d'authentification (facultatif) |

## Étapes

### Méthode 1 — Graphique
**Config > ROUTING > OSPF** : processus, réseau + wildcard, zone, **Add**.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
router ospf <PROCESS>
 router-id <ROUTER_ID>
 auto-cost reference-bandwidth <COUT_REF>
 network <RESEAU> <WILDCARD> area <ZONE>
 passive-interface <INT_LAN>
 default-information originate
exit
interface <INT>
 ip ospf message-digest-key 1 md5 <MDP_OSPF>
 ip ospf authentication message-digest
end
write memory
```
👉 `default-information originate` : seulement sur le routeur qui porte la route par défaut. L'authentification est facultative et doit être identique des deux côtés.

### Méthode 3 — Mixte
Adresses en graphique, OSPF en CLI, observation en mode **Simulation**.

## Validation et retour arrière

```
show ip ospf neighbor
show ip route ospf
show ip ospf interface brief
```
Attendu : voisin `FULL`. Bloqué en `INIT`/`EXSTART` : vérifier masques, zone, MTU.
Retour arrière : `no router ospf <PROCESS>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
