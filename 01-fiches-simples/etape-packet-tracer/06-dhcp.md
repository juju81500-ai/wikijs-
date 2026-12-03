# Packet Tracer — Serveur DHCP sur routeur

- **Environnement** : Cisco Packet Tracer, 1 routeur, PC clients, simulation
- **Catégorie** : réseau / DHCP
- **Tags** : `packet-tracer`, `cisco`, `dhcp`

## Objectif et variables

Distribuer automatiquement les adresses du LAN.

| Variable | Valeur d'exemple |
|---|---|
| Nom du pool | `LAN1` |
| Réseau | `192.0.2.0 255.255.255.0` |
| Passerelle | `192.0.2.1` |
| DNS | `192.0.2.53` |
| Exclusions | `192.0.2.1` à `192.0.2.20` |

## Étapes

### Méthode 1 — Graphique

Cliquer sur un **Server** > **Services > DHCP** : **On**, saisir pool, passerelle, DNS, adresse de départ, masque, **Save**. Sur chaque PC : **Desktop > IP Configuration > DHCP**.

### Méthode 2 — Ligne de commande (routeur)

```
enable
configure terminal
ip dhcp excluded-address 192.0.2.1 192.0.2.20
ip dhcp pool LAN1
 network 192.0.2.0 255.255.255.0
 default-router 192.0.2.1
 dns-server 192.0.2.53
end
write memory
```
👉 Les exclusions se déclarent avant le pool pour éviter de distribuer la passerelle. Pour un DHCP dans un autre réseau, ajouter sur l'interface du routeur voisin : `ip helper-address <IP du serveur>`.

### Méthode 3 — Mixte

Pool en CLI, clients en graphique (cliquer **DHCP** dans IP Configuration).

## Validation et retour arrière

Sur le routeur :
```
show ip dhcp binding
show ip dhcp pool
```
Attendu : un bail par PC, première adresse `192.0.2.21`. Sur le PC : `ipconfig /all`.

Retour arrière : `no ip dhcp pool LAN1`, `no ip dhcp excluded-address 192.0.2.1 192.0.2.20`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
