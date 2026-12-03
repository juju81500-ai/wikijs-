# Packet Tracer — Sauvegarde et restauration des configurations (TFTP, USB, fichiers)

- **Environnement** : Cisco Packet Tracer, routeurs/commutateurs + serveur TFTP
- **Catégorie** : exploitation
- **Tags** : `packet-tracer`, `cisco`, `tftp`, `sauvegarde`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<IP_TFTP>` | serveur TFTP (Server > Services > TFTP : **On**) |
| `<NOM_FICHIER>` | nom du fichier de sauvegarde |

## Étapes

### Méthode 1 — Graphique
Sauvegarder le fichier du projet : **Fichier > Enregistrer** (`.pkt`). Serveur TFTP : **Services > TFTP** pour voir les fichiers reçus. Équipement : **Config > GLOBAL > Settings** a des boutons **Save** / **Load** et **Erase**.

### Méthode 2 — Ligne de commande
Sauvegarder :
```
enable
copy running-config startup-config
copy running-config tftp
```
(l'adresse et le nom de fichier `<IP_TFTP>` / `<NOM_FICHIER>` sont demandés). Restaurer :
```
copy tftp running-config
```
Version de l'IOS : `show version`. Effacer : `erase startup-config` puis `reload`.

### Méthode 3 — Mixte
Fichier `.pkt` en graphique, configurations d'équipement en TFTP.

## Validation et retour arrière

```
show startup-config
show flash:
```
Le fichier apparaît dans la liste du serveur TFTP. `copy tftp running-config` **fusionne** : pour un état propre, effacer puis recharger.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
