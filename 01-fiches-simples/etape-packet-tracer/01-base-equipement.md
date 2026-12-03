# Packet Tracer — Base d'un équipement (nom, accès, SSH, bannière)

- **Environnement** : Cisco Packet Tracer, routeur ou commutateur
- **Catégorie** : réseau / base IOS
- **Tags** : `packet-tracer`, `cisco`, `ios`, `base`, `ssh`

## Objectif et variables

Nommer l'équipement, protéger l'accès et activer SSH. Remplacer chaque `<VARIABLE>` avant de coller (Packet Tracer ne gère pas de vraies variables : c'est un modèle à compléter).

| Variable | Rôle |
|---|---|
| `<NOM>` | nom de l'équipement |
| `<DOMAINE>` | nom de domaine (obligatoire pour la clé RSA) |
| `<MDP_ENABLE>` | mot de passe du mode privilégié |
| `<UTILISATEUR>` / `<MDP_SSH>` | compte SSH local |
| `<MESSAGE>` | bannière d'avertissement |

## Étapes

### Méthode 1 — Graphique
Clic sur l'équipement > **Config > GLOBAL > Settings** : renseigner **Display Name** et **Hostname** = `<NOM>`. Le reste se fait en CLI.

### Méthode 2 — Ligne de commande
```
enable
configure terminal
hostname <NOM>
ip domain-name <DOMAINE>
enable secret <MDP_ENABLE>
username <UTILISATEUR> secret <MDP_SSH>
crypto key generate rsa modulus 2048
ip ssh version 2
banner motd #<MESSAGE>#
line console 0
 password <MDP_ENABLE>
 login
 logging synchronous
line vty 0 4
 login local
 transport input ssh
exit
service password-encryption
no ip domain-lookup
end
write memory
```
👉 `no ip domain-lookup` évite l'attente en cas de commande mal tapée.

### Méthode 3 — Mixte
Nom en graphique, puis coller le bloc CLI à partir de `ip domain-name`.

## Validation et retour arrière

```
show running-config | include hostname|username|transport
show ip ssh
```
Attendu : `SSH Enabled - version 2.0`. Depuis un PC : **Desktop > Command Prompt** puis `ssh -l <UTILISATEUR> <IP_EQUIPEMENT>`.
Retour arrière : `erase startup-config` puis `reload`.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
