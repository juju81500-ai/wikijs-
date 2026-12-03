# Packet Tracer — Tunnels GRE et VPN IPsec site à site

- **Environnement** : Cisco Packet Tracer, 2 routeurs (image avec chiffrement)
- **Catégorie** : réseau / VPN
- **Tags** : `packet-tracer`, `cisco`, `vpn`, `ipsec`, `gre`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<IP_PUB_LOCAL>` / `<IP_PUB_DIST>` | adresses publiques des routeurs |
| `<LAN_LOCAL>` / `<LAN_DIST>` + `<WILDCARD>` | réseaux à relier |
| `<INT_PUB>` | interface publique |
| `<CLE_IKE>` | clé pré-partagée |
| `<IP_TUNNEL>` / `<MASQUE_T>` / `<DEST_TUNNEL>` | tunnel GRE |

## Étapes

### Méthode 1 — Graphique
Adresses et routes par défaut en graphique. Le VPN se fait en CLI.

### Méthode 2 — Ligne de commande
IPsec (le routeur distant : adresses inversées, ACL inversée) :
```
enable
configure terminal
access-list 110 permit ip <LAN_LOCAL> <WILDCARD> <LAN_DIST> <WILDCARD>
crypto isakmp policy 10
 encryption aes 256
 hash sha
 authentication pre-share
 group 5
crypto isakmp key <CLE_IKE> address <IP_PUB_DIST>
crypto ipsec transform-set TS esp-aes 256 esp-sha-hmac
crypto map CMAP 10 ipsec-isakmp
 set peer <IP_PUB_DIST>
 set transform-set TS
 match address 110
interface <INT_PUB>
 crypto map CMAP
end
write memory
```
GRE (en alternative, sans chiffrement) :
```
configure terminal
interface tunnel 0
 ip address <IP_TUNNEL> <MASQUE_T>
 tunnel source <INT_PUB>
 tunnel destination <DEST_TUNNEL>
end
```
👉 Le chiffrement exige une image de sécurité sur le routeur (modèle 1941 ou 2911 avec licence `securityk9`).

### Méthode 3 — Mixte
Réseau en graphique, VPN en CLI.

## Validation et retour arrière

```
show crypto isakmp sa
show crypto ipsec sa
show interface tunnel 0
```
Générer du trafic entre les LAN (ping) puis relire. Retour arrière : `no crypto map CMAP` sur l'interface.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
