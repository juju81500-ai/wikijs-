# Packet Tracer — Sécuriser un port de commutateur (port security)

- **Environnement** : Cisco Packet Tracer, 1 commutateur, simulation
- **Catégorie** : réseau / sécurité niveau 2
- **Tags** : `packet-tracer`, `cisco`, `port-security`

## Objectif et variables

Limiter un port d'accès à une seule adresse MAC.

| Variable | Valeur d'exemple |
|---|---|
| Port | `FastEthernet0/1` |
| Nombre de MAC | `1` |
| Action | `shutdown` |

## Étapes

### Méthode 1 — Graphique

Pas de page graphique : utiliser la CLI.

### Méthode 2 — Ligne de commande

```
enable
configure terminal
interface FastEthernet0/1
 switchport mode access
 switchport port-security
 switchport port-security maximum 1
 switchport port-security mac-address sticky
 switchport port-security violation shutdown
end
write memory
```
👉 `sticky` apprend la MAC du premier appareil. Le port doit être en mode access.

### Méthode 3 — Mixte

Brancher un PC en graphique, coller la CLI, pinguer, puis remplacer le PC par un autre sur le même port pour provoquer la violation.

## Validation et retour arrière

```
show port-security interface FastEthernet0/1
show port-security address
```
Attendu : `Port Status : Secure-up`, puis `Secure-shutdown` après l'intrus. Pour réactiver : `shutdown` puis `no shutdown` sur le port.

Retour arrière : `no switchport port-security` sur l'interface.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
