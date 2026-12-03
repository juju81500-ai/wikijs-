# Packet Tracer — Filtrer avec une ACL étendue

- **Environnement** : Cisco Packet Tracer, 1 routeur, 2 LAN, simulation
- **Catégorie** : réseau / sécurité
- **Tags** : `packet-tracer`, `cisco`, `acl`, `filtrage`

## Objectif et variables

Interdire à un LAN d'accéder en HTTP à un serveur, tout en autorisant le reste.

| Variable | Valeur d'exemple |
|---|---|
| Nom de l'ACL | `BLOQUE-WEB` |
| LAN source | `192.0.2.0/24` |
| Serveur cible | `198.51.100.10` |
| Interface et sens | `GigabitEthernet0/0`, `in` |

## Étapes

### Méthode 1 — Graphique

Aucune page graphique pour les ACL : utiliser la CLI. Tester avec un PC : **Desktop > Web Browser** vers `http://198.51.100.10`.

### Méthode 2 — Ligne de commande

```
enable
configure terminal
ip access-list extended BLOQUE-WEB
 deny tcp 192.0.2.0 0.0.0.255 host 198.51.100.10 eq 80
 permit ip any any
exit
interface GigabitEthernet0/0
 ip access-group BLOQUE-WEB in
end
write memory
```
👉 Les règles sont lues de haut en bas ; une ACL se termine par un `deny` implicite, d'où le `permit ip any any`. Placer une ACL étendue au plus près de la source.

### Méthode 3 — Mixte

Topologie et services (HTTP sur le serveur : **Services > HTTP**) en graphique, ACL en CLI, test navigateur.

## Validation et retour arrière

```
show access-lists
```
Attendu : après un essai bloqué, le compteur `(n match)` de la règle `deny` augmente. Le ping vers le serveur doit encore réussir, seul le HTTP est refusé.

Retour arrière : `interface GigabitEthernet0/0` puis `no ip access-group BLOQUE-WEB in`.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
