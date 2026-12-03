# Packet Tracer — DHCP Snooping et Dynamic ARP Inspection

- **Environnement** : Cisco Packet Tracer, commutateur (selon version)
- **Catégorie** : réseau / sécurité niveau 2
- **Tags** : `packet-tracer`, `cisco`, `dhcp-snooping`, `dai`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<VLANS>` | VLAN protégés (ex. `10,20`) |
| `<PORT_CONFIANCE>` | port vers le serveur DHCP ou l'uplink |
| `<PORT_CLIENT>` | ports clients (limite de débit) |
| `<DEBIT>` | requêtes DHCP par seconde (ex. 10) |

## Étapes

### Méthode 1 — Graphique
Aucun écran : CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
ip dhcp snooping
ip dhcp snooping vlan <VLANS>
interface <PORT_CONFIANCE>
 ip dhcp snooping trust
interface <PORT_CLIENT>
 ip dhcp snooping limit rate <DEBIT>
exit
ip arp inspection vlan <VLANS>
interface <PORT_CONFIANCE>
 ip arp inspection trust
end
write memory
```
👉 Ces fonctions ne sont pas présentes sur tous les modèles ni toutes les versions de Packet Tracer : si une commande est refusée, `?` indique ce qui existe.

### Méthode 3 — Mixte
Ajouter un faux serveur DHCP en graphique pour vérifier qu'il est bloqué.

## Validation et retour arrière

```
show ip dhcp snooping
show ip dhcp snooping binding
show ip arp inspection
```
Retour arrière : `no ip dhcp snooping`, `no ip arp inspection vlan <VLANS>`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
