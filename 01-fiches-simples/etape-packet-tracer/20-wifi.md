# Packet Tracer — Wi-Fi (point d'accès, WPA2, contrôleur)

- **Environnement** : Cisco Packet Tracer, Access Point / Wireless Router / WLC
- **Catégorie** : réseau / sans fil
- **Tags** : `packet-tracer`, `cisco`, `wifi`, `wpa2`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<SSID>` | nom du réseau |
| `<CLE_WIFI>` | phrase secrète WPA2-PSK |
| `<CANAL>` | canal (1, 6 ou 11) |
| `<IP_BOX>` / `<MASQUE>` | adresse du routeur sans fil |
| `<DEBUT_DHCP>` / `<MAX_USERS>` | plage DHCP de la box |

## Étapes

### Méthode 1 — Graphique
- **Routeur sans fil** : **Config > Wireless** : SSID `<SSID>`, **Authentication** WPA2-PSK, clé `<CLE_WIFI>`, canal `<CANAL>`. **Config > LAN** : IP `<IP_BOX>`, DHCP, `<DEBUT_DHCP>`, `<MAX_USERS>`.
- **Point d'accès** : **Config > Port 1** : SSID, WPA2-PSK, clé.
- **Client** : retirer la carte filaire, insérer un module sans fil (PT-LAPTOP-NM-1W) ; **Config > Wireless0** : SSID et clé.

### Méthode 2 — Ligne de commande
Le routeur et le point d'accès domestiques se règlent en graphique. Contrôle côté client (**Command Prompt**) :
```
ipconfig /all
ping <IP_BOX>
```

### Méthode 3 — Mixte
Réseau sans fil en graphique, test et dépannage en ligne de commande.

## Validation et retour arrière

Le client doit obtenir une IP du pool ; si la connexion échoue : SSID, clé et type de sécurité identiques ?
Retour arrière : passer l'authentification en **Disabled** (laboratoire uniquement).

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
