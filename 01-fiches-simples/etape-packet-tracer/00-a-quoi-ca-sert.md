# Packet Tracer — À quoi servent toutes les fonctions (explications simples et schémas)

- **Environnement** : Cisco Packet Tracer
- **Catégorie** : réseau / comprendre avant de configurer
- **Tags** : `packet-tracer`, `cisco`, `explications`, `schemas`

Lecture conseillée avant les autres fiches. Pour chaque fonction : **à quoi ça sert**, **image mentale**, **schéma**, **la fiche à ouvrir**.

Légende : `PC` = ordinateur, `SW` = commutateur (switch), `R` = routeur, `SRV` = serveur, `---` = câble.

## 1. Bases

### Base d'un équipement ([fiche 01](01-base-equipement.md))
- **Sert à** : donner un nom, un mot de passe et un accès sécurisé (SSH) à l'équipement.
- **Image** : mettre une plaque de nom et une serrure sur la porte d'une salle technique.
```
 Toi ---SSH (mot de passe)---> [R1]
```

### Sauvegarde / TFTP ([fiche 27](27-sauvegarde-tftp.md))
- **Sert à** : copier la configuration pour la restaurer après une panne ou une erreur.
- **Image** : photocopier le classeur de réglages et le ranger ailleurs.
```
 [R1] --copie--> [SRV TFTP]  (et retour pour restaurer)
```

### Simulation et dépannage ([fiche 28](28-simulation-depannage.md))
- **Sert à** : voir les paquets avancer pas à pas et trouver où ça bloque.
- **Image** : suivre une lettre de la boîte aux lettres jusqu'au destinataire.
```
 PC1 --> SW --> R --X (bloqué ici) --> SRV
```

## 2. Commutation (réseau local)

### VLAN et trunk ([fiche 02](02-vlan-trunk.md))
- **Sert à** : séparer virtuellement des groupes (compta, technique) sur les mêmes switchs ; le trunk transporte plusieurs VLAN sur un seul câble.
- **Image** : un immeuble avec des étages privés ; l'ascenseur (trunk) dessert tous les étages.
```
 PC-compta(V10)--+        +--PC-compta(V10)
                 [SW1]====[SW2]     ==== = trunk (V10 + V20)
 PC-tech (V20)---+        +--PC-tech (V20)
```

### Inter-VLAN ([fiche 03](03-inter-vlan.md))
- **Sert à** : permettre à deux VLAN de se parler, via un routeur.
- **Image** : la réception de l'immeuble qui transmet les messages entre étages.
```
 V10 <--> [SW] ==trunk== [R] <--> V20
```

### Commutateur L3 / SVI ([fiche 04](04-switch-l3.md))
- **Sert à** : router entre VLAN directement dans le switch (plus rapide, pas de routeur dédié) ; donner une IP de gestion.
```
 V10 --+
       [SW L3 : interface vlan 10 / vlan 20] --> routage interne
 V20 --+
```

### STP ([fiche 14](14-stp.md))
- **Sert à** : empêcher les boucles quand les switchs sont reliés en double, en coupant logiquement un lien de secours.
- **Image** : fermer une route en double pour éviter de tourner en rond, et la rouvrir si l'autre est coupée.
```
 [SW1]----[SW2]
   \       /
    [SW3]   <- un des liens est bloqué (X)
```

### EtherChannel ([fiche 15](15-etherchannel.md))
- **Sert à** : regrouper plusieurs câbles en un seul lien plus rapide et tolérant à la panne.
- **Image** : une route à plusieurs voies.
```
 [SW1] ==(3 câbles = 1 lien)== [SW2]
```

### VTP ([fiche 17](17-vtp.md))
- **Sert à** : créer les VLAN une fois sur un switch, ils se copient sur les autres.
- **Attention** : un mauvais switch peut écraser les VLAN de tous.
```
 [SW serveur] --> [SW client] --> [SW client]
```

### Port security ([fiche 13](13-port-security.md))
- **Sert à** : n'autoriser sur une prise que les appareils connus (adresse MAC).
- **Image** : un badge d'accès lié à la prise.
```
 PC connu --OK--> [SW]      intrus --X--> prise coupée
```

### DHCP snooping et DAI ([fiche 22](22-dhcp-snooping-dai.md))
- **Sert à** : bloquer un faux serveur DHCP et les usurpations ARP.
```
 vrai SRV DHCP --(port de confiance)--> [SW] <--X-- faux serveur
```

## 3. Routage (relier des réseaux)

### Routage statique ([fiche 05](05-routage-statique.md))
- **Sert à** : dire au routeur à la main « pour aller là-bas, passe par ce voisin ».
- **Image** : un panneau routier écrit à la main.
```
 LAN1 --[R1]-----[R2]-- LAN2     R1 : « LAN2 ? via R2 »
```

### RIP, EIGRP, OSPF ([06](06-rip.md), [07](07-eigrp.md), [08](08-ospf.md))
- **Sert à** : les routeurs s'échangent leurs routes automatiquement et s'adaptent aux pannes.
- **Différences** : RIP = simple, petits réseaux ; EIGRP = Cisco, rapide ; OSPF = standard, grands réseaux, zones.
```
 [R1]<--échange de routes-->[R2]<-->[R3]
```

### BGP ([fiche 09](09-bgp.md))
- **Sert à** : échanger des routes entre organisations (c'est le routage d'Internet).
```
 [Entreprise AS 65001] <--BGP--> [Fournisseur AS 65002]
```

### HSRP ([fiche 16](16-hsrp.md))
- **Sert à** : deux routeurs partagent une passerelle virtuelle ; si l'un tombe, l'autre prend le relais sans que les PC le voient.
```
        [R1 actif]
 PC --> (GW virtuelle)
        [R2 secours]
```

### IPv6 ([fiche 18](18-ipv6.md))
- **Sert à** : utiliser les adresses de nouvelle génération (immenses, plus de NAT nécessaire).
```
 2001:db8:1::1/64  <-->  2001:db8:1::2/64
```

## 4. Services réseau

### DHCP et relais ([fiche 10](10-dhcp.md))
- **Sert à** : donner automatiquement IP, passerelle et DNS aux PC ; le relais transmet la demande vers un serveur situé ailleurs.
```
 PC : « Qui me donne une IP ? » --> [SRV DHCP] : « Voici 192.168.1.21 »
```

### NAT / PAT ([fiche 11](11-nat-pat.md))
- **Sert à** : faire sortir des adresses privées sur Internet avec une adresse publique ; le NAT statique publie un serveur.
- **Image** : la standardiste d'une entreprise : tout le monde appelle avec le même numéro.
```
 PC privé --> [R : NAT] --> Internet (adresse publique)
```

### ACL ([fiche 12](12-acl.md))
- **Sert à** : autoriser ou refuser du trafic selon l'origine, la destination et le port.
- **Image** : un videur avec une liste.
```
 PC --> [R + ACL] --HTTP refusé X--> SRV     (ping autorisé OK)
```

### Services serveur ([fiche 19](19-services-serveur.md))
- **Sert à** : DNS (noms → IP), HTTP (site web), FTP (fichiers), mail, AAA (qui a le droit).
```
 PC --« www.lab.local ? »--> [SRV DNS] --> IP --> [SRV HTTP]
```

### Supervision : NTP, Syslog, SNMP, CDP/LLDP ([fiche 21](21-supervision.md))
- **Sert à** : horloge commune (NTP), journal centralisé (Syslog), surveillance (SNMP), découverte des voisins (CDP/LLDP).
```
 [R] --logs--> [SRV Syslog]       [R] <--« qui est mon voisin ? »--> [SW]
```

## 5. Sans fil, WAN, sécurité avancée

### Wi-Fi ([fiche 20](20-wifi.md))
- **Sert à** : connecter des appareils sans câble avec un nom (SSID) et une clé.
```
 Laptop ~~~wifi~~~ [AP] --- [SW]
```

### PPP / série / CHAP ([fiche 24](24-ppp-serie.md))
- **Sert à** : lien WAN point à point entre deux sites ; CHAP vérifie l'identité du voisin.
```
 [R site A] ==série (PPP+CHAP)== [R site B]
```

### GRE et VPN IPsec ([fiche 23](23-vpn-gre-ipsec.md))
- **Sert à** : relier deux sites à travers Internet ; GRE = tunnel simple, IPsec = tunnel chiffré.
- **Image** : un tuyau opaque passant dans un lieu public.
```
 LAN A --[R]=====(tunnel chiffré sur Internet)=====[R]-- LAN B
```

## 6. Voix et objets connectés

### Téléphonie IP ([fiche 25](25-telephonie-voip.md))
- **Sert à** : téléphones sur le réseau, pilotés par un routeur (CME) ; le VLAN voix sépare l'audio des données.
```
 Tél 1001 --[SW PoE]--[R CME]--[SW]-- Tél 1002
```

### IoT et programmation ([fiche 26](26-iot-programmation.md))
- **Sert à** : objets connectés (lampe, capteur) pilotés par des règles « si… alors… » ou par un programme.
```
 [capteur] --wifi--> [Home Gateway] --> [Serveur IoT : si T° > 25 alors ventilo ON]
```

## Où commencer ?

```
 01 Base --> 02 VLAN --> 03 Inter-VLAN --> 05 Statique --> 10 DHCP --> 11 NAT --> 12 ACL
                                                  \--> 08 OSPF (dynamique)
```

## Référence(s)

- [Cisco Packet Tracer — ressources](https://www.netacad.com/resources/lab-downloads)
