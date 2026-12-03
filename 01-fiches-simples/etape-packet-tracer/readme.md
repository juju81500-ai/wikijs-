# Packet Tracer — Parcours de laboratoires (tout est en variables)

- **Environnement** : Cisco Packet Tracer (installation : [fiche logiciel](../logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-cisco-packet-tracer.md))
- **Catégorie** : réseau / simulation
- **Tags** : `packet-tracer`, `cisco`, `parcours`

Chaque fiche contient : un tableau de **variables** (`<VARIABLE>` à remplacer partout avant de coller), les méthodes **graphique**, **ligne de commande** et **mixte**, une **vérification** et un **retour arrière**. Aucune valeur n'est figée : un exercice quelconque se traite en remplissant le tableau.

## Sommaire

| N° | Sujet |
|---|---|
| 00 | [À quoi servent les fonctions (explications et schémas)](00-a-quoi-ca-sert.md) |
| 01 | [Base d'un équipement](01-base-equipement.md) |
| 02 | [VLAN et trunk](02-vlan-trunk.md) |
| 03 | [Inter-VLAN](03-inter-vlan.md) |
| 04 | [Commutateur L3 et SVI](04-switch-l3.md) |
| 05 | [Routage statique](05-routage-statique.md) |
| 06 | [RIPv2](06-rip.md) |
| 07 | [EIGRP](07-eigrp.md) |
| 08 | [OSPF](08-ospf.md) |
| 09 | [BGP](09-bgp.md) |
| 10 | [DHCP et relais](10-dhcp.md) |
| 11 | [NAT et PAT](11-nat-pat.md) |
| 12 | [ACL](12-acl.md) |
| 13 | [Port security](13-port-security.md) |
| 14 | [STP](14-stp.md) |
| 15 | [EtherChannel](15-etherchannel.md) |
| 16 | [HSRP](16-hsrp.md) |
| 17 | [VTP](17-vtp.md) |
| 18 | [IPv6](18-ipv6.md) |
| 19 | [Services serveur (DNS, HTTP, FTP, mail, AAA)](19-services-serveur.md) |
| 20 | [Wi-Fi](20-wifi.md) |
| 21 | [NTP, Syslog, SNMP, CDP/LLDP](21-supervision.md) |
| 22 | [DHCP snooping et DAI](22-dhcp-snooping-dai.md) |
| 23 | [GRE et VPN IPsec](23-vpn-gre-ipsec.md) |
| 24 | [WAN série, PPP, CHAP](24-ppp-serie.md) |
| 25 | [Téléphonie IP](25-telephonie-voip.md) |
| 26 | [IoT et programmation](26-iot-programmation.md) |
| 27 | [Sauvegarde et TFTP](27-sauvegarde-tftp.md) |
| 28 | [Simulation et dépannage](28-simulation-depannage.md) |
| 29 | [Abréviations et sigles](29-abreviations.md) |

## Notes

- Ordre conseillé : 01, 02, 03, 05, 10, 11, 12, puis le reste selon l'exercice.
- Packet Tracer est un simulateur : certaines commandes IOS manquent selon le modèle et la version. Les commandes n'ont pas été exécutées dans Packet Tracer lors de la rédaction ; `?` dans la CLI liste les options disponibles.
- Les noms d'interfaces (`Gi0/0`, `Fa0/1`) dépendent de l'équipement.
- `write memory` avant de fermer, sinon la configuration est perdue.
- Éviter les `<…>` restants : une commande collée avec un `<` non remplacé échoue.
