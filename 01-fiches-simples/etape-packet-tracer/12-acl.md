# Packet Tracer — ACL standard, étendue et filtrage d'accès distant

- **Environnement** : Cisco Packet Tracer, routeurs
- **Catégorie** : réseau / sécurité
- **Tags** : `packet-tracer`, `cisco`, `acl`, `filtrage`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<NOM_ACL>` | nom de l'ACL |
| `<SRC>` / `<WILDCARD_SRC>` | réseau source |
| `<DST>` / `<WILDCARD_DST>` | réseau ou hôte destination |
| `<PROTO>` | `tcp` ou `udp` pour une règle avec port |
| `<PORT>` | port (ex. `80`, `443`, `22`) |
| `<INT>` / `<SENS>` | interface et `in` ou `out` |
| `<RESEAU_ADMIN>` | réseau autorisé à administrer en SSH |

## Étapes

### Méthode 1 — Graphique
Aucun écran ACL. Tester avec **Desktop > Web Browser** ou **Command Prompt**.

### Méthode 2 — Ligne de commande
ACL étendue :
```
enable
configure terminal
ip access-list extended <NOM_ACL>
 deny <PROTO> <SRC> <WILDCARD_SRC> <DST> <WILDCARD_DST> eq <PORT>
 permit ip any any
exit
interface <INT>
 ip access-group <NOM_ACL> <SENS>
end
```
ACL standard (filtre sur la source seulement, à placer près de la destination) :
```
configure terminal
ip access-list standard <NOM_ACL_STD>
 permit <SRC> <WILDCARD_SRC>
 deny any
end
```
Limiter l'accès SSH aux administrateurs :
```
configure terminal
ip access-list standard ADMIN
 permit <RESEAU_ADMIN> <WILDCARD_SRC>
line vty 0 4
 access-class ADMIN in
end
write memory
```
👉 Lecture de haut en bas, `deny` implicite à la fin. Pour un hôte unique : `host <IP>`.

### Méthode 3 — Mixte
Topologie et services en graphique, ACL en CLI, test navigateur.

## Validation et retour arrière

```
show access-lists
show ip interface <INT>
```
Le compteur `(n match)` augmente quand une règle s'applique.
Retour arrière : `no ip access-group <NOM_ACL> <SENS>` sur l'interface.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
- [Cisco — syntaxe des ACL](https://www.cisco.com/c/en/us/td/docs/routers/sdwan/command/iosxe/qualified-cli-command-reference-guide/m-acl-commands.html)
- [Cisco — modes de commande](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/16-8/command_reference/b_168_9400_cr/b_168_9400_cr_chapter_01.html)
