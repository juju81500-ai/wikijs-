# Packet Tracer — Services serveur (DNS, HTTP, FTP, mail, TFTP, AAA)

- **Environnement** : Cisco Packet Tracer, équipement **Server**
- **Catégorie** : réseau / services
- **Tags** : `packet-tracer`, `cisco`, `dns`, `http`, `ftp`, `email`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<IP_SERVEUR>` / `<MASQUE>` / `<PASSERELLE>` | adressage du serveur (**Config > FastEthernet0**) |
| `<NOM_DNS>` / `<IP_CIBLE>` | enregistrement DNS (type A) |
| `<DOMAINE_MAIL>` | domaine de messagerie |
| `<UTILISATEUR>` / `<MDP>` | comptes (mail, FTP, AAA) |
| `<CLE_RADIUS>` | secret partagé |

## Étapes

### Méthode 1 — Graphique (méthode principale ici)
Clic sur le serveur > **Services** :
- **DNS** : **On**, nom `<NOM_DNS>`, adresse `<IP_CIBLE>`, type A, **Add**.
- **HTTP** : **On** (HTTP/HTTPS), modifier `index.html` si voulu.
- **FTP** : **On**, ajouter `<UTILISATEUR>` / `<MDP>` et droits.
- **EMAIL** : **On**, domaine `<DOMAINE_MAIL>`, ajouter l'utilisateur ; côté PC : **Desktop > Email**.
- **TFTP** : **On** (stockage de configurations).
- **AAA** : **On**, ajouter un client (routeur) avec `<CLE_RADIUS>` et un utilisateur.
- **SYSLOG**, **NTP** : **On**.
Sur les PC : **IP Configuration > DNS Server** = `<IP_SERVEUR>`.

### Méthode 2 — Ligne de commande (côté clients)
```
ping <NOM_DNS>
ftp <IP_SERVEUR>
```
(dans **Desktop > Command Prompt**). Routeur en client AAA :
```
configure terminal
aaa new-model
radius server SRV
 address ipv4 <IP_SERVEUR> auth-port 1645 acct-port 1646
 key <CLE_RADIUS>
aaa authentication login default group radius local
end
```
👉 Garder un compte local de secours (`local`).

### Méthode 3 — Mixte
Services en graphique, clients testés en ligne de commande.

## Validation et retour arrière

Navigateur : `http://<NOM_DNS>` ; `nslookup <NOM_DNS>` ; envoi d'un mail entre deux PC.
Retour arrière : passer le service sur **Off**.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
