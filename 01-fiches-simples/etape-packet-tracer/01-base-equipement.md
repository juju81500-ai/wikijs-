# Packet Tracer — Configuration de base d'un équipement (nom, mots de passe, SSH)

- **Environnement** : Cisco Packet Tracer, routeur ou commutateur Cisco, simulation
- **Catégorie** : réseau / base IOS
- **Tags** : `packet-tracer`, `cisco`, `ios`, `base`, `ssh`

## Objectif et variables

Donner un nom à l'équipement, protéger l'accès administrateur et activer SSH. Modifier les valeurs avant de coller :

| Variable | Valeur d'exemple |
|---|---|
| Nom | `SW1` |
| Domaine | `lab.local` |
| Mot de passe enable | `Lab-Enable-1` |
| Utilisateur / mot de passe SSH | `admin` / `Lab-Ssh-1` |

Ce sont des valeurs de laboratoire : ne jamais les réutiliser sur un équipement réel. Packet Tracer simule IOS : certaines commandes ou options peuvent manquer.

## Étapes

### Méthode 1 — Graphique

1. Cliquer sur l'équipement, onglet **Config**.
2. **GLOBAL > Settings** : champ **Display Name** et **Hostname** = `SW1`.
3. Les mots de passe et SSH ne se règlent pas ici : passer à l'onglet **CLI** (méthode 2 ou 3).
👉 L'onglet Config ne couvre que le nom et les interfaces.

### Méthode 2 — Ligne de commande (onglet CLI)

```
enable
configure terminal
hostname SW1
ip domain-name lab.local
enable secret Lab-Enable-1
username admin secret Lab-Ssh-1
crypto key generate rsa modulus 2048
ip ssh version 2
line vty 0 4
 login local
 transport input ssh
exit
service password-encryption
end
write memory
```
👉 `enable secret` stocke un hachage ; `login local` force l'utilisateur local. Un routeur ou commutateur sans nom de domaine ne peut pas générer de clé RSA.

### Méthode 3 — Mixte

Régler le nom dans **Config** (méthode 1), puis coller dans **CLI** uniquement les lignes de sécurité (de `ip domain-name` à `end`). Vérifier ensuite avec la commande ci-dessous.

## Validation et retour arrière

```
show running-config | include hostname|username|transport
show ip ssh
```
Attendu : le nom, l'utilisateur `admin` et `SSH Enabled - version 2.0`. Depuis un PC : **Desktop > Command Prompt**, `ssh -l admin 192.0.2.2` (l'équipement doit avoir une IP, voir la [fiche VLAN](02-vlan-trunk.md)).

Retour arrière : `erase startup-config` puis `reload`, ou supprimer le fichier `.pkt` de test.

## Référence(s)

- [Cisco Packet Tracer — documentation et cours](https://www.netacad.com/resources/lab-downloads)
