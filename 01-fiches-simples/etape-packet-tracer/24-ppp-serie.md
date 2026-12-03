# Packet Tracer — WAN série, PPP et authentification CHAP

- **Environnement** : Cisco Packet Tracer, routeurs avec modules série (HWIC-2T)
- **Catégorie** : réseau / WAN
- **Tags** : `packet-tracer`, `cisco`, `ppp`, `chap`, `serial`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<INT_SERIE>` | ex. `Serial0/0/0` |
| `<IP>` / `<MASQUE>` | adresse du lien |
| `<DEBIT>` | horloge en bit/s, côté DCE seulement (ex. 64000) |
| `<NOM_VOISIN>` / `<MDP_CHAP>` | nom du routeur voisin et secret partagé |

## Étapes

### Méthode 1 — Graphique
Ajouter le module série : éteindre le routeur, glisser le module, rallumer. Câble **Serial DCE** (côté horloge). **Config > INTERFACE** : IP et **On**.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
username <NOM_VOISIN> password <MDP_CHAP>
interface <INT_SERIE>
 ip address <IP> <MASQUE>
 encapsulation ppp
 ppp authentication chap
 clock rate <DEBIT>
 no shutdown
end
write memory
```
👉 `clock rate` seulement sur l'extrémité DCE. Le nom d'utilisateur doit être le hostname du voisin, le secret identique des deux côtés.

### Méthode 3 — Mixte
Câblage en graphique, configuration en CLI.

## Validation et retour arrière

```
show interfaces <INT_SERIE>
show ip interface brief
```
Attendu : `Serial ... is up, line protocol is up`, `LCP Open`.
Retour arrière : `encapsulation hdlc`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
