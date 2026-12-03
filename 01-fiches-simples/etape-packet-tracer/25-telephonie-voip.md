# Packet Tracer — Téléphonie IP (Call Manager Express)

- **Environnement** : Cisco Packet Tracer, routeur 2811/2901, téléphones IP, commutateur PoE
- **Catégorie** : réseau / voix
- **Tags** : `packet-tracer`, `cisco`, `voip`, `cme`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<VLAN_DATA>` / `<VLAN_VOIX>` | VLAN données et voix |
| `<PORT_TEL>` | port du téléphone |
| `<IP_ROUTEUR_VOIX>` | IP du routeur dans le VLAN voix |
| `<POOL_VOIX>` / `<RESEAU_VOIX>` / `<MASQUE>` | DHCP voix |
| `<N_TEL>` / `<NUM>` | numéro d'ordre et numéro d'appel |
| `<MAX_TEL>` | nombre de téléphones |

## Étapes

### Méthode 1 — Graphique
Brancher les téléphones sur le commutateur (alimentation PoE), puis les tester avec **Desktop**.

### Méthode 2 — Ligne de commande
Commutateur :
```
configure terminal
interface <PORT_TEL>
 switchport mode access
 switchport access vlan <VLAN_DATA>
 switchport voice vlan <VLAN_VOIX>
```
Routeur :
```
configure terminal
ip dhcp pool <POOL_VOIX>
 network <RESEAU_VOIX> <MASQUE>
 default-router <IP_ROUTEUR_VOIX>
 option 150 ip <IP_ROUTEUR_VOIX>
exit
telephony-service
 max-ephones <MAX_TEL>
 max-dn <MAX_TEL>
 ip source-address <IP_ROUTEUR_VOIX> port 2000
 auto assign 1 to <MAX_TEL>
exit
ephone-dn <N_TEL>
 number <NUM>
end
write memory
```

### Méthode 3 — Mixte
Câblage et téléphones en graphique, services en CLI.

## Validation et retour arrière

```
show ephone registered
show telephony-service ephone-dn
```
Appeler `<NUM>` depuis un autre téléphone. Retour arrière : `no telephony-service`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
