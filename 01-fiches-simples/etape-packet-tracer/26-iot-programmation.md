# Packet Tracer — IoT, Home Gateway et programmation

- **Environnement** : Cisco Packet Tracer 8/9, objets connectés, SBC / micro:bit
- **Catégorie** : simulation / IoT
- **Tags** : `packet-tracer`, `iot`, `home-gateway`, `python`

## Objectif et variables

| Variable | Rôle |
|---|---|
| `<SSID>` / `<CLE_WIFI>` | réseau de la passerelle |
| `<NOM_COMPTE>` / `<MDP_COMPTE>` | compte du serveur IoT |
| `<IP_SERVEUR_IOT>` | adresse du serveur d'enregistrement |
| `<OBJET>` | nom de l'objet (lampe, capteur…) |
| `<CONDITION>` / `<ACTION>` | règle « si… alors… » |

## Étapes

### Méthode 1 — Graphique
1. Ajouter **Home Gateway** (Wireless Devices ou End Devices > Home). **Config > Wireless** : `<SSID>`, WPA2, `<CLE_WIFI>`.
2. Ajouter un objet connecté (lampe, porte, capteur). **Config > Wireless0** : SSID et clé.
3. Cliquer sur l'objet : **Config > IoT Server** : adresse `<IP_SERVEUR_IOT>`, `<NOM_COMPTE>` / `<MDP_COMPTE>`, **Connect**.
4. Sur le serveur IoT (ou le navigateur d'un PC) : **Conditions** > **Add** : `<CONDITION>` → `<ACTION>`.
5. Facultatif : **Programming** (onglet) pour scripter en Blockly, JavaScript ou Python.

### Méthode 2 — Ligne de commande
Contrôle côté PC (**Command Prompt**) : `ping <IP_SERVEUR_IOT>`. Le programme de l'objet s'écrit dans **Programming > Python/JavaScript**.

### Méthode 3 — Mixte
Réseau en graphique, règles et programmes en script.

## Validation et retour arrière

L'objet doit apparaître **Registered** dans la liste du serveur et réagir à la règle. Retour arrière : supprimer la condition ou l'objet.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
