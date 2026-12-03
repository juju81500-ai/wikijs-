# Packet Tracer — Abréviations et sigles réseau (lexique)

- **Environnement** : Cisco Packet Tracer, réseau en général
- **Catégorie** : réseau / lexique
- **Tags** : `packet-tracer`, `cisco`, `abreviations`, `lexique`

Chaque ligne donne le sigle, son sens complet et son rôle en une phrase. Classement par thème.

## Adressage et couches

| Sigle | Signification | Rôle |
|---|---|---|
| IP | Internet Protocol | adresse logique d'une machine |
| MAC | Media Access Control | adresse physique de la carte réseau |
| LAN | Local Area Network | réseau local (un site) |
| WAN | Wide Area Network | réseau étendu entre sites |
| MAN | Metropolitan Area Network | réseau d'une ville |
| OSI | Open Systems Interconnection | modèle à 7 couches |
| TCP/IP | Transmission Control Protocol / Internet Protocol | famille de protocoles d'Internet |
| TCP | Transmission Control Protocol | transport fiable, avec accusés |
| UDP | User Datagram Protocol | transport rapide, sans garantie |
| ICMP | Internet Control Message Protocol | messages de contrôle (ping) |
| ARP | Address Resolution Protocol | trouve la MAC d'une IP |
| MTU | Maximum Transmission Unit | taille maximale d'un paquet |
| TTL | Time To Live | durée de vie d'un paquet (en sauts) |
| CIDR | Classless Inter-Domain Routing | notation `/24` des masques |
| VLSM | Variable Length Subnet Mask | masques de tailles différentes |
| PDU | Protocol Data Unit | unité de données (paquet, trame…) |
| GW | Gateway | passerelle : sortie du réseau |
| SSID | Service Set Identifier | nom d'un réseau Wi-Fi |

## Équipements

| Sigle | Signification | Rôle |
|---|---|---|
| SW | Switch | commutateur : relie des machines du LAN |
| R | Router | routeur : relie des réseaux |
| AP | Access Point | point d'accès Wi-Fi |
| WLC | Wireless LAN Controller | contrôleur de points d'accès |
| SRV | Server | serveur |
| PC | Personal Computer | poste client |
| NIC | Network Interface Card | carte réseau |
| PoE | Power over Ethernet | alimentation par le câble réseau |
| DCE | Data Communications Equipment | extrémité qui fournit l'horloge (série) |
| DTE | Data Terminal Equipment | extrémité qui reçoit l'horloge |
| IOS | Internetwork Operating System | système des équipements Cisco |
| CLI | Command Line Interface | ligne de commande |
| GUI | Graphical User Interface | interface graphique |
| NVRAM | Non-Volatile RAM | mémoire de la configuration sauvegardée |

## Commutation

| Sigle | Signification | Rôle |
|---|---|---|
| VLAN | Virtual LAN | réseau local virtuel |
| 802.1Q (dot1q) | norme d'étiquetage VLAN | marque les trames sur un trunk |
| STP | Spanning Tree Protocol | évite les boucles |
| RSTP | Rapid STP | version rapide de STP |
| PVST | Per-VLAN Spanning Tree | un STP par VLAN |
| BPDU | Bridge Protocol Data Unit | messages de STP |
| LACP | Link Aggregation Control Protocol | agrégation de liens (standard) |
| PAgP | Port Aggregation Protocol | agrégation de liens (Cisco) |
| VTP | VLAN Trunking Protocol | diffuse les VLAN |
| SVI | Switch Virtual Interface | interface IP d'un VLAN sur un switch |
| CAM | Content Addressable Memory | table des adresses MAC du switch |
| CDP | Cisco Discovery Protocol | découverte des voisins (Cisco) |
| LLDP | Link Layer Discovery Protocol | découverte des voisins (standard) |

## Routage

| Sigle | Signification | Rôle |
|---|---|---|
| RIP | Routing Information Protocol | routage simple, compte les sauts |
| EIGRP | Enhanced Interior Gateway Routing Protocol | routage Cisco rapide |
| OSPF | Open Shortest Path First | routage à état de liens, par zones |
| BGP | Border Gateway Protocol | routage entre organisations |
| IGP | Interior Gateway Protocol | routage interne (RIP, OSPF, EIGRP) |
| EGP | Exterior Gateway Protocol | routage externe (BGP) |
| AS | Autonomous System | ensemble de réseaux d'un même gestionnaire |
| AD | Administrative Distance | confiance en une source de route |
| ABR | Area Border Router | routeur entre zones OSPF |
| DR / BDR | Designated / Backup Designated Router | chef et suppléant OSPF d'un segment |
| HSRP | Hot Standby Router Protocol | passerelle redondante Cisco |
| VRRP | Virtual Router Redundancy Protocol | idem, standard |
| ECMP | Equal-Cost Multi-Path | partage sur plusieurs routes égales |

## Services

| Sigle | Signification | Rôle |
|---|---|---|
| DHCP | Dynamic Host Configuration Protocol | distribue les IP |
| DNS | Domain Name System | nom → adresse IP |
| NAT | Network Address Translation | traduit des adresses |
| PAT | Port Address Translation | NAT avec les ports (overload) |
| HTTP / HTTPS | HyperText Transfer Protocol (Secure) | web (sécurisé) |
| FTP | File Transfer Protocol | transfert de fichiers |
| TFTP | Trivial FTP | transfert simple, sans authentification |
| SMTP | Simple Mail Transfer Protocol | envoi de mails |
| POP3 / IMAP | Post Office Protocol / Internet Message Access Protocol | lecture de mails |
| SSH | Secure Shell | accès distant chiffré |
| Telnet | Teletype Network | accès distant non chiffré (à éviter) |
| NTP | Network Time Protocol | synchronisation de l'heure |
| SNMP | Simple Network Management Protocol | supervision |
| Syslog | System Logging | journaux centralisés |
| AAA | Authentication, Authorization, Accounting | qui, quels droits, quelles traces |
| RADIUS / TACACS+ | protocoles AAA | serveur d'authentification |
| QoS | Quality of Service | priorité de certains flux |

## Sécurité

| Sigle | Signification | Rôle |
|---|---|---|
| ACL | Access Control List | liste de règles de filtrage |
| VPN | Virtual Private Network | réseau privé à travers Internet |
| IPsec | IP Security | tunnel chiffré |
| GRE | Generic Routing Encapsulation | tunnel simple, non chiffré |
| IKE | Internet Key Exchange | négociation des clés IPsec |
| PSK | Pre-Shared Key | clé secrète partagée |
| WPA2 | Wi-Fi Protected Access 2 | chiffrement Wi-Fi |
| DAI | Dynamic ARP Inspection | bloque les faux ARP |
| MAC flooding / spoofing | attaques sur adresses MAC | saturer ou usurper |
| DMZ | Demilitarized Zone | zone des serveurs exposés |
| CHAP | Challenge Handshake Authentication Protocol | authentification PPP sans mot de passe en clair |
| PPP | Point-to-Point Protocol | liaison WAN point à point |
| HDLC | High-Level Data Link Control | encapsulation série par défaut Cisco |

## Voix, IPv6 et objets

| Sigle | Signification | Rôle |
|---|---|---|
| VoIP | Voice over IP | téléphonie sur IP |
| CME | Communications Manager Express | standard téléphonique du routeur |
| SIP | Session Initiation Protocol | signalisation d'appels |
| IPv6 | Internet Protocol version 6 | adresses sur 128 bits |
| SLAAC | Stateless Address Auto-Configuration | IPv6 auto-configurée |
| RA | Router Advertisement | annonce de préfixe IPv6 |
| ND | Neighbor Discovery | « ARP » d'IPv6 |
| LL | Link-Local | adresse IPv6 valable sur le lien (`FE80::`) |
| IoT | Internet of Things | objets connectés |
| SBC | Single Board Computer | mini-ordinateur programmable |

## Abréviations des commandes IOS

| Commande courte | Commande complète |
|---|---|
| `en` | `enable` |
| `conf t` | `configure terminal` |
| `int g0/0` | `interface GigabitEthernet0/0` |
| `int fa0/1` | `interface FastEthernet0/1` |
| `sh run` | `show running-config` |
| `sh ip int br` | `show ip interface brief` |
| `sh ip ro` | `show ip route` |
| `sh vlan br` | `show vlan brief` |
| `wr` | `write memory` |
| `no sh` | `no shutdown` |
| `sw mo ac` | `switchport mode access` |
| `ex` | `exit` |

👉 Le mode privilégié `Router#` permet `show`, le mode config `Router(config)#` permet les réglages. `Tab` complète une commande, `?` liste les options.

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
