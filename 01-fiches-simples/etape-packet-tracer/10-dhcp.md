# Packet Tracer — Serveur DHCP (routeur ou serveur) et relais

- **Environnement** : Cisco Packet Tracer
- **Catégorie** : réseau / DHCP
- **Tags** : `packet-tracer`, `cisco`, `dhcp`, `relay`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<POOL>` | nom du pool |
| `<RESEAU>` / `<MASQUE>` | réseau distribué |
| `<PASSERELLE>` / `<DNS>` | options envoyées aux clients |
| `<EXCL_DEBUT>` / `<EXCL_FIN>` | plage exclue |
| `<DOMAINE>` | suffixe DNS |
| `<IP_SERVEUR_DHCP>` | pour le relais |
| `<INT_CLIENTS>` | interface côté clients (relais) |

## Étapes

### Méthode 1 — Graphique
Serveur : **Services > DHCP** : **On**, pool, passerelle, DNS, IP de départ, masque, **Save**. PC : **Desktop > IP Configuration > DHCP**.

### Méthode 2 — Ligne de commande
Serveur DHCP sur routeur :
```
enable
configure terminal
ip dhcp excluded-address <EXCL_DEBUT> <EXCL_FIN>
ip dhcp pool <POOL>
 network <RESEAU> <MASQUE>
 default-router <PASSERELLE>
 dns-server <DNS>
 domain-name <DOMAINE>
end
```
Relais (routeur côté clients, serveur dans un autre réseau) :
```
configure terminal
interface <INT_CLIENTS>
 ip helper-address <IP_SERVEUR_DHCP>
end
write memory
```
👉 Déclarer les exclusions avant le pool.

### Méthode 3 — Mixte
Pool en CLI, clients en graphique.

## Validation et retour arrière

```
show ip dhcp binding
show ip dhcp pool
```
Sur PC : `ipconfig /all`. Retour arrière : `no ip dhcp pool <POOL>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
