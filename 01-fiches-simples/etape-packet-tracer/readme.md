# Packet Tracer — Parcours de laboratoires simples

- **Environnement** : Cisco Packet Tracer (installation : voir la [fiche logiciel](../logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-cisco-packet-tracer.md))
- **Catégorie** : réseau / simulation
- **Tags** : `packet-tracer`, `cisco`, `parcours`

Chaque fiche contient les valeurs à adapter (tableau de variables), les méthodes **graphique**, **ligne de commande (onglet CLI)** et **mixte**, puis un bloc de **vérification** (`show ...`, `ping`) et un retour arrière.

| N° | Sujet |
|---|---|
| 01 | [Base d'un équipement (nom, mots de passe, SSH)](01-base-equipement.md) |
| 02 | [VLAN et trunk](02-vlan-trunk.md) |
| 03 | [Routage inter-VLAN](03-inter-vlan.md) |
| 04 | [Routage statique](04-routage-statique.md) |
| 05 | [OSPF](05-ospf.md) |
| 06 | [DHCP](06-dhcp.md) |
| 07 | [NAT/PAT](07-nat-pat.md) |
| 08 | [ACL](08-acl.md) |
| 09 | [Port security](09-port-security.md) |

## Notes

- Adresses de documentation (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) : à adapter à ton exercice.
- Packet Tracer est un simulateur : certaines commandes IOS sont absentes ou différentes selon le modèle et la version. Les commandes n'ont pas été exécutées dans Packet Tracer lors de la rédaction ; en cas d'erreur, `?` dans la CLI liste les options disponibles.
- Les noms d'interfaces (`Gi0/0`, `Fa0/1`) dépendent de l'équipement choisi.
- Enregistrer la configuration avec `write memory` avant de fermer le fichier, sinon elle est perdue.
