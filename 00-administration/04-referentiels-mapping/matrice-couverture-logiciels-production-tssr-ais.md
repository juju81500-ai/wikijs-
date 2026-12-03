# Matrice de couverture des logiciels de production TSSR / AIS

Cette matrice reprend la liste maximale fournie et la compare au contenu actuellement présent dans `01-fiches-simples` et `02-fiches-completes`. Elle sert de registre de travail : un produit cité dans un guide générique n'est pas considéré comme ayant une fiche dédiée.

Pour les mémos, scripts communautaires, listes d'outils et requêtes GitHub, consulter le [référentiel externe Sysadmin/TSSR](../../06-documentation-ext/05-referentiel-github/github-tssr.md); ses liens sont des pistes à vérifier et non des procédures de production approuvées.

**Mise à jour au 31 octobre 2026 :** les nouvelles fiches dédiées comblent les lacunes documentaires recensées ci-dessous. Leur présence dans cette matrice ne signifie pas qu'elles ont été testées sur la plateforme cible ; chaque procédure doit être vérifiée pour la version et la licence effectivement utilisées.

Pour les premiers repères de versions et les critères de passage de testing en production, consulter la [compatibilité des versions](compatibilite-versions-os-paquets-base.md#production-et-testing--premiers-repères-vérifiés). Les autres produits de cette matrice restent à vérifier individuellement : leur état de couverture ne garantit ni une version actuelle ni une validation en production.

## Légende

| État | Sens |
|---|---|
| `Couvert` | Guide complet dédié et/ou fiche simple spécifique présents; voir la référence. |
| `Partiel` | Cité comme composant ou traité dans une procédure générique, sans fiche dédiée couvrant le produit. |
| `Manquant` | Pas de fiche spécifique identifiée dans le pack. |
| `Défensif uniquement` | Pas de fiche opérationnelle offensive; seuls l'administration défensive, la détection et les labs isolés sont envisageables. |

## 1. Gestion de parc, ticketing et inventaire

| Produit | Plateforme | État / référence |
|---|---|---|
| [[Glossary:GLPI]] | Linux / Windows | Couvert — [guide GLPI](../../02-fiches-completes/debian/12/installation-deploiement/03-helpdesk-itsm-glpi-11-12-debian-12-13.md) et fiches simples par étape |
| OCS Inventory | Linux / Windows | Couvert — [guide OCS Inventory](../../02-fiches-completes/debian/13/installation-deploiement/41-deploiement-ocs-inventory-3-debian-13.md) et fiches simples par étape |
| Snipe-IT | Linux / Windows | Couvert — [guide Snipe-IT](../../02-fiches-completes/transverses/docker/installation-deploiement/39-deploiement-snipe-it-8-docker-mariadb-traefik.md) et fiches simples par étape |
| Jira Service Management | Cloud/SaaS | Couvert — [guide JSM](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/43-deploiement-jira-service-management-cloud-itsm.md) et fiches simples par étape |
| OTRS / Znuny | Linux | Couvert — [guide Znuny](../../02-fiches-completes/debian/12/installation-deploiement/42-deploiement-znuny-7-3-8-debian-12.md) et fiches simples par étape |
| Lansweeper | Windows | Couvert — [guide Lansweeper](../../02-fiches-completes/windows/server-2022/installation-deploiement/44-deploiement-lansweeper-classic-windows-server.md) et fiches simples par étape |
| iTop | Linux | Couvert — [guide iTop](../../02-fiches-completes/transverses/multi-os/installation-deploiement/40-deploiement-itop-3-3-debian12-ubuntu2404.md) et fiches simples par étape |

## 2. Supervision, métrologie, logs et observabilité

| Produit | Plateforme | État / référence |
|---|---|---|
| Centreon | Linux | Couvert — [guide Centreon](../../02-fiches-completes/debian/13/installation-deploiement/48-deploiement-centreon-26-10-debian-13.md) et fiches simples par étape |
| Zabbix | Linux | Couvert — [guide Zabbix](../../02-fiches-completes/debian/12/installation-deploiement/04-supervision-centralisee-zabbix-70-lts-debian-12.md) et fiches simples par étape |
| [[Glossary:PRTG]] Network Monitor | Windows | Couvert — [guide PRTG](../../02-fiches-completes/windows/server-2022/installation-deploiement/47-deploiement-prtg-network-monitor-windows-server.md) et fiches simples par étape |
| Prometheus + Grafana | Multiplateforme | Couvert — [guide Prometheus/Grafana](../../02-fiches-completes/debian/13/installation-deploiement/45-deploiement-prometheus-grafana-debian-13.md) et fiches simples par étape |
| Datadog | Cloud/SaaS | Couvert — [guide Datadog Agent](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/52-deploiement-datadog-agent-linux-saas.md) et fiches simples par étape |
| Dynatrace | Cloud/SaaS | Couvert — [guide OneAgent](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/53-deploiement-dynatrace-oneagent-linux-saas.md) et fiches simples par étape |
| Cacti | Linux | Couvert — [guide Cacti](../../02-fiches-completes/debian/12/installation-deploiement/51-deploiement-cacti-1-2-31-debian-12.md) et fiches simples par étape |
| LibreNMS | Linux | Couvert — [guide LibreNMS](../../02-fiches-completes/ubuntu/26-04/installation-deploiement/46-deploiement-librenms-26-10-2-ubuntu-26-04.md) et fiches simples par étape |
| Observium | Linux | Couvert pour l'édition Community sur Debian 13 — [guide](../../02-fiches-completes/debian/13/installation-deploiement/69-deploiement-observium-community-debian-13.md) et [fiche pilote SNMPv3](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-ajouter-hote-snmpv3.md) et fiches simples par étape |
| Graylog | Multiplateforme | Couvert — [guide Graylog](../../02-fiches-completes/ubuntu/24-04/installation-deploiement/49-deploiement-graylog-7-2-ubuntu-24-04.md) et fiches simples par étape |
| [[Glossary:ELK]] Stack | Multiplateforme | Couvert — [guide Elastic Stack](../../02-fiches-completes/debian/13/installation-deploiement/50-deploiement-elastic-stack-9-5-debian-13.md) et fiches simples par étape |
| Splunk Enterprise / Cloud | Multiplateforme / SaaS | Couvert pour Enterprise sur Debian 12 — [guide existant](../../02-fiches-completes/debian/12/installation-deploiement/54-deploiement-splunk-enterprise-10-2-debian-12.md) ; [onboarding Splunk Cloud](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/splunk-cloud-platform-onboarding-forwarders-hec-saas.md) — non testé sur plateforme cible |

## 3. Virtualisation et conteneurisation

| Produit | Plateforme | État / référence |
|---|---|---|
| VMware vSphere (ESXi / vCenter) | Appliance / bare-metal | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-vmware-vsphere.md) et fiches simples par étape |
| Microsoft Hyper-V | Windows Server | Couvert — [guide Hyper-V 2022](../../02-fiches-completes/windows/server-2022/installation-deploiement/55-deploiement-hyper-v-windows-server-2022.md) et fiches simples par étape |
| Proxmox VE | Appliance Debian | Couvert — [guide Proxmox VE](../../02-fiches-completes/proxmox/ve-8/installation-deploiement/09-hyperviseur-proxmox-ve-8x-cluster-corosync.md) et fiches simples par étape |
| Nutanix [[Glossary:AHV]] | Appliance | Fiche de cadrage du cluster et de la première [[Glossary:VM]] — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-nutanix-ahv-cluster-et-premiere-vm.md), non testé |
| Docker / Docker Compose | Linux / Windows | Couvert — [guide de durcissement Docker](../../02-fiches-completes/transverses/docker/autres/32-hardening-hote-docker-production.md), [guide de sauvegarde Compose](../../02-fiches-completes/transverses/docker/autres/37-sauvegarde-restauration-stacks-docker.md) et fiches simples par étape |
| Kubernetes / K3s | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-kubernetes-k3s.md) et fiches simples par étape |
| Podman / Buildah | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-podman-buildah.md) et fiches simples par étape |

## 4. Réseau et cybersécurité

| Produit / famille | Plateforme | État / référence |
|---|---|---|
| pfSense | Appliance / VM FreeBSD | Couvert pour pfSense CE 2.9.0 en laboratoire Proxmox — [guide](../../02-fiches-completes/pfsense/toutes-versions/installation-deploiement/70-deploiement-pfsense-ce-2-9-0-proxmox-lab.md) et [fiche de validation](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-pfsense-ce-2-9-0-valider-flux-lab.md); appliance physique et production non couvertes et fiches simples par étape |
| OPNsense | Appliance FreeBSD | Couvert — [installation OPNsense](../../02-fiches-completes/opnsense/toutes-versions/installation-deploiement/33-installation-appliance-opnsense-production.md), [HA](../../02-fiches-completes/opnsense/toutes-versions/autres/10-pare-feu-appliance-opnsense-carp-pfsync-ha.md) et fiches simples par étape |
| [[Glossary:DMZ]] / segmentation des zones | Multi-OS / pare-feu | Couvert pour la conception et la validation en laboratoire — [guide DMZ](../../02-fiches-completes/transverses/multi-os/autres/86-conception-dmz-segmentation-flux-multi-os.md) et [checklist de flux](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-dmz-valider-flux-zone-lab.md); configurations détaillées par constructeur non couvertes et fiches simples par étape |
| FortiOS / FortiGate, PAN-OS / Palo Alto, Cisco ASA / Firepower, Stormshield | Appliances | Fiche comparative de configuration défensive multi-appliance — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/appliances-pare-feu-forti-pan-cisco-stormshield.md), non testé par constructeur |
| Snort / Suricata / Zeek | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-suricata.md) et fiches simples par étape |
| Wazuh | Linux / multiplateforme | Couvert — [guide Wazuh](../../02-fiches-completes/debian/12/installation-deploiement/11-siem-xdr-centralise-wazuh-4x-debian-12.md) et fiches simples par étape |
| CrowdStrike Falcon / SentinelOne / Defender for Endpoint | SaaS / agents | Fiche de déploiement pilote et gestion des agents — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/edr-crowdstrike-sentinelone-defender.md), non testé |
| Bitdefender GravityZone / Kaspersky Endpoint Security | Multiplateforme | Fiche comparative de déploiement et gestion défensive — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/antivirus-bitdefender-gravityzone-kaspersky.md), non testé |
| Wireshark / tcpdump | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-wireshark.md) et fiches simples par étape |
| Nmap / Zenmap | Multiplateforme | Défensif uniquement — pas de fiche de scan opérationnel général |
| Nessus / OpenVAS | Linux | Fiche de scan limité aux cibles autorisées — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/scan-vulnerabilites-nessus-openvas.md), non testé |
| PingCastle / BloodHound | Windows / multiplateforme | Fiche d'audit [[Glossary:AD]] défensif et autorisé — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/audit-ad-pingcastle-bloodhound.md), non testé |
| OpenVPN / WireGuard | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-wireguard.md) et fiches simples par étape |
| FreePBX / Asterisk | Appliance / Linux supporté | Couvert pour un déploiement de laboratoire — [guide téléphonie IP](../../02-fiches-completes/debian/12/installation-deploiement/13-telephonie-ip-freepbx-asterisk-20-debian-12.md) et fiches simples par étape; utiliser une combinaison officiellement supportée |
| Cisco AnyConnect / FortiClient / GlobalProtect | Multiplateforme | Fiche de déploiement et contrôle des clients [[Glossary:VPN]] — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/clients-vpn-anyconnect-forticlient-globalprotect.md), non testé par éditeur |
| Apache Guacamole | Linux | Déploiement de base par [guide Docker](../../02-fiches-completes/transverses/docker/installation-deploiement/121-deploiement-apache-guacamole-1-6-docker.md) et complément [[Glossary:MFA]]/SSO/HA/cibles — [guide d'architecture](../../02-fiches-completes/transverses/multi-os/installation-deploiement/apache-guacamole-architecture-complete-mfa-sso-ha-cibles.md), non testé |
| FreeRADIUS | Linux | Fiche de cadrage et configuration d'authentification réseau — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/authentification-freeradius.md), non testé |
| Keycloak / Authelia / Authentik | Linux | Fiche comparative de déploiement [[Glossary:SSO]] — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sso-keycloak-authelia-authentik.md), non testé par produit |
| Cisco ISE | Appliance | Fiche de cadrage du contrôle d'accès réseau — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/controle-acces-cisco-ise.md), non testé |

## 5. Systèmes, annuaires et services

| Produit / famille | Plateforme | État / référence |
|---|---|---|
| Windows Server 2016 / 2019 / 2022 : AD DS, [[Glossary:DNS]], [[Glossary:DHCP]], [[Glossary:GPO]], [[Glossary:WSUS]], DFS, RDS | Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-windows-server-2016-2019-2022.md) et fiches simples par étape |
| Windows 10 / 11 | Windows | Couvert — [déploiement Windows 11](../../02-fiches-completes/windows/client-11/installation-deploiement/25-deploiement-postes-windows-11-production.md) et fiches simples par étape |
| Microsoft Entra ID | Cloud | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-microsoft-entra-id.md) et fiches simples par étape |
| Debian / Ubuntu Server | Linux | Couvert — guides OS et services selon les versions documentées |
| [[Glossary:RHEL]] / AlmaLinux / Rocky Linux | Linux | Rocky Linux 9 documenté ; [fiche comparative des prérequis RHEL/Alma/Rocky](../../02-fiches-completes/transverses/multi-os/installation-deploiement/complement-rhel-almalinux-par-rapport-a-rocky-linux-9.md). Les déploiements RHEL/Alma restent à valider sur versions supportées |
| Samba / Samba4 | Linux | Couvert pour un lab AD [[Glossary:DC]] — [guide Samba AD DC Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/65-deploiement-samba-ad-dc-debian-13.md); partage SMB traité séparément dans [NAS/SAN](../../02-fiches-completes/transverses/multi-os/installation-deploiement/07-stockage-reseau-nas-san-samba-nfsv4-iscsi.md). Migration de forêt et validation production non couvertes et fiches simples par étape |
| OpenLDAP / FreeIPA | Linux | Guides d'installation existants : [OpenLDAP Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/87-deploiement-openldap-2-6-debian-13.md) et [FreeIPA Rocky Linux 9](../../02-fiches-completes/rocky-linux/9/installation-deploiement/88-deploiement-freeipa-rocky-linux-9.md) ; réplication/HA décrites dans le [guide comparatif](../../02-fiches-completes/transverses/multi-os/installation-deploiement/replication-et-haute-disponibilite-openldap-et-freeipa-comparatif.md), non testé |
| [[Glossary:BIND]] 9 | Linux | Couvert — [guide autoritatif Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/63-deploiement-bind9-autoritatif-debian-13.md) et fiche simple Debian existante et fiches simples par étape |
| Kea DHCPv4 | Linux | Couvert — [guide DHCPv4 Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/64-deploiement-kea-dhcpv4-debian-13.md) et fiche simple de contrôle et fiches simples par étape |
| ISC DHCP Server (dhcpd) | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-isc-dhcp-server.md) et fiches simples par étape |

## 6. Stockage et SAN / NAS

| Produit | Plateforme | État / référence |
|---|---|---|
| TrueNAS Core | Appliance FreeBSD | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/06-stockage-et-san-nas/fiche-logiciel-truenas-core.md) et fiches simples par étape |
| TrueNAS SCALE | Appliance Linux | Couvert — [guide SCALE 25.10](../../02-fiches-completes/truenas/scale-25-10/installation-deploiement/60-deploiement-truenas-scale-25-10.md) et fiches simples par étape |
| OpenMediaVault | Linux Debian | Couvert — [guide OpenMediaVault 8 sur Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/66-deploiement-openmediavault-8-debian-13.md) et fiches simples par étape |
| Ceph | Linux | Couvert pour un lab Tentacle 20.2.4 / Ubuntu 22-04 — [guide cephadm](../../02-fiches-completes/ubuntu/22-04/installation-deploiement/67-deploiement-ceph-tentacle-20-2-4-ubuntu-22-04.md). Debian 13 n'est pas listé comme plateforme testée par Ceph; revue et essais de production manquants et fiches simples par étape |
| StarWind Virtual [[Glossary:SAN]] | Windows / Linux | Fiche de cadrage d'un cluster à deux nœuds — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-starwind-virtual-san-stockage-hyperconverge-2-noeuds.md), non testé |
| NetApp ONTAP / Dell EMC | Appliances | Fiche de comparaison des solutions et interfaces d'administration — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/stockage-netapp-ontap-et-dell-emc-solutions-et-interfaces.md), non testé par équipement |

## 7. Sauvegarde, restauration et PRA / PCA

| Produit | Plateforme | État / référence |
|---|---|---|
| Veeam Backup & Replication | Windows | Couvert — [guide Veeam 13](../../02-fiches-completes/windows/server-2022/installation-deploiement/58-deploiement-veeam-backup-replication-13-windows-server-2022.md) et fiches simples par étape |
| Proxmox Backup Server | Linux | Couvert — [guide PBS](../../02-fiches-completes/proxmox/toutes-versions/autres/12-proxmox-backup-server-3x-pbs-deduplication.md) et [parcours de sauvegarde/restauration LXC Alpine](../../02-fiches-completes/alpine/toutes-versions/autres/18-alpine-lxc-sauvegarde-restauration-production.md) avec fiches simples par étape |
| Nakivo / Altaro (Hornetsecurity) | Multiplateforme | Fiche comparative des produits, prérequis et licences — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sauvegarde-nakivo-et-altaro-hornetsecurity-produits-et-licences.md), non testé |
| Bacula | Linux | Couvert pour Bacula Community 15.0.3 / Debian 12 Backports — [guide](../../02-fiches-completes/debian/12/installation-deploiement/68-deploiement-bacula-15-debian-12-backports.md) et [fiche de restauration](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-valider-restauration.md) et fiches simples par étape |
| Bareos | Linux | Couvert — [guide Bareos 25](../../02-fiches-completes/debian/13/installation-deploiement/59-deploiement-bareos-25-debian-13.md) et fiches simples par étape |
| BorgBackup / Restic | Linux | Couvert — [BorgBackup Debian 12](../../02-fiches-completes/debian/12/autres/19-sauvegarde-restauration-borgbackup-debian-12.md) avec fiches simples par étape, [Restic](../../02-fiches-completes/ubuntu/toutes-versions/autres/29-sauvegarde-restauration-ubuntu-server-restic.md) |
| rsync / Robocopy | Linux / Windows | Couvert pour les copies de fichiers sur Debian 13 et Windows Server 2022 — [rsync](../../02-fiches-completes/debian/13/autres/92-sauvegarde-fichiers-rsync-debian-13.md) avec fiches simples par étape, [Robocopy](../../02-fiches-completes/windows/server-2022/autres/93-copie-sauvegarde-fichiers-robocopy-windows-server-2022.md); ne remplace pas une sauvegarde historisée |

## 8. Gestion des secrets et mots de passe

| Produit | Plateforme | État |
|---|---|---|
| Bitwarden | Multiplateforme / Docker / SaaS | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-bitwarden.md) et fiches simples par étape |
| Vaultwarden | Multiplateforme / Docker | Couvert pour un déploiement Docker Compose avec SQLite — [guide Vaultwarden](../../02-fiches-completes/transverses/docker/installation-deploiement/94-deploiement-vaultwarden-docker-compose.md); logiciel communautaire non équivalent au serveur officiel Bitwarden, non testé et fiches simples par étape |
| Passbolt | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/08-gestion-des-secrets-et-mots-de-passe/fiche-logiciel-passbolt.md) et fiches simples par étape |
| HashiCorp Vault | Linux | Couvert — [guide Vault Raft](../../02-fiches-completes/debian/13/installation-deploiement/61-deploiement-hashicorp-vault-raft-debian-13.md) et fiches simples par étape |
| KeePass / KeePassXC | Multiplateforme | Couvert pour KeePassXC 2.8.0 sur Debian 13 — [guide d'installation, coffre KDBX et restauration](../../02-fiches-completes/debian/13/installation-deploiement/79-deploiement-keepassxc-2-8-0-debian-13.md) et [fiche de validation du coffre](../../01-fiches-simples/debian/13/vie-du-logiciel/keepassxc/fiche-simple-vm-debian-13-keepassxc-valider-coffre.md); KeePass (Windows) non documenté et fiches simples par étape |

## 9. Automatisation, déploiement et IaC

| Produit | Plateforme | État |
|---|---|---|
| Ansible | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-ansible.md) et fiches simples par étape |
| Terraform / OpenTofu | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-terraform-opentofu.md) et fiches simples par étape |
| Microsoft MECM / SCCM | Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-microsoft-mecm-sccm.md) et fiches simples par étape |
| WDS + [[Glossary:MDT]] / FOG Project | Windows / Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-wds-mdt.md) et fiches simples par étape |
| Git / GitLab / GitHub / Gitea | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-git.md) et fiches simples par étape |
| Packer | Multiplateforme | [Pilote Debian 13 avec plugin Docker local](../../02-fiches-completes/debian/13/installation-deploiement/126-administration-packer-debian-13.md) et [complément builders VM/cloud et publication d'images](../../02-fiches-completes/transverses/multi-os/installation-deploiement/packer-builders-vm-et-cloud-et-publication-dimages.md), non testés sur les cibles correspondantes |

## 10. Cloud public et hybride

| Produit | Plateforme | État |
|---|---|---|
| Microsoft Azure | Cloud | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-microsoft-azure.md) et fiches simples par étape |
| AWS | Cloud | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-aws.md) et fiches simples par étape |
| Google Cloud Platform | Cloud | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-google-cloud-platform.md) et fiches simples par étape |
| Proxmox / OpenStack | Linux | Proxmox avec [cluster VE](../../02-fiches-completes/proxmox/ve-8/installation-deploiement/09-hyperviseur-proxmox-ve-8x-cluster-corosync.md), [création de LXC Alpine](../../02-fiches-completes/alpine/toutes-versions/installation-deploiement/16-installation-lxc-alpine-proxmox.md) et [diagnostic LXC](../../02-fiches-completes/alpine/toutes-versions/diagnostic/17-diagnostic-lxc-alpine-reseau-services.md) ; [guide OpenStack de laboratoire](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-openstack-plateforme-de-laboratoire-et-controles.md), non testé |

## 11. Scripting, développement et administration

| Produit | Plateforme | État |
|---|---|---|
| PowerShell | Windows / Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-powershell.md) et fiches simples par étape |
| Bash / Shell | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-bash-shell.md) et fiches simples par étape |
| Python | Multiplateforme | Couvert pour l'administration sur Debian 13 — [guide Python 3 avec venv/pipx](../../02-fiches-completes/debian/13/installation-deploiement/81-administration-python-3-debian-13-venv-pipx.md) et [fiche simple de validation des environnements](../../01-fiches-simples/debian/13/vie-du-logiciel/python/fiche-simple-vm-debian-13-python-valider-venv-pipx.md); autres OS non couverts et fiches simples par étape |
| Visual Studio Code | Multiplateforme | Couvert pour Stable 1.143.1 sur Debian 13 amd64 — [guide d'installation et de sécurisation des espaces de travail/extensions](../../02-fiches-completes/debian/13/installation-deploiement/80-deploiement-visual-studio-code-1-143-1-debian-13.md) et [fiche simple de validation](../../01-fiches-simples/debian/13/vie-du-logiciel/vs-code/fiche-simple-vm-debian-13-vscode-valider-installation.md); autres OS non couverts et fiches simples par étape |
| Postman / cURL | Multiplateforme | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-postman.md) et fiches simples par étape |
| PuTTY / MobaXterm / mRemoteNG / Royal TS | Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-mobaxterm.md) et fiches simples par étape |
| Sysinternals | Windows | [Guide existant de diagnostic défensif Windows 11](../../02-fiches-completes/windows/client-11/installation-deploiement/123-administration-microsoft-sysinternals-windows-11.md) et [complément Sysmon/Autoruns contrôlé](../../02-fiches-completes/transverses/multi-os/installation-deploiement/sysinternals-usages-defensifs-controles-sysmon-autoruns-windows.md), non testé sur les variantes ciblées |

## 12. Messagerie et collaboratif

| Produit | Plateforme | État |
|---|---|---|
| Exchange Server / Exchange Online | Windows / Cloud | Deux parcours distincts (sur site, SaaS et hybride) dans le [guide Exchange](../../02-fiches-completes/transverses/multi-os/installation-deploiement/exchange-server-et-exchange-online-deux-chemins-deploiement.md), non testé |
| Google Workspace | Cloud | Fiche d'administration initiale, identité et messagerie — [guide](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/google-workspace-administration-initiale-sso-messagerie.md), non testé |
| Postfix / Dovecot | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-dovecot.md) et fiches simples par étape |
| Zimbra / BleuKango / BlueMind | Linux | Fiche de comparaison et de sélection de version — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/zimbra-bluemind-bleukango-produits-versions-choix-deploiement.md). BleuKango reste à identifier ; non testé |
| Nextcloud / ownCloud | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-nextcloud.md) et fiches simples par étape |

## 13. Poste de travail et VDI

| Produit | Plateforme | État |
|---|---|---|
| Microsoft RDS | Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-microsoft-rds.md) et fiches simples par étape |
| Citrix Virtual Apps and Desktops | Windows / Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-citrix-virtual-apps-and-desktops.md) et fiches simples par étape |
| VMware Horizon | Appliance / Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-vmware-horizon.md) et fiches simples par étape |
| Apache Guacamole | Linux | Déploiement de base par [guide Docker](../../02-fiches-completes/transverses/docker/installation-deploiement/121-deploiement-apache-guacamole-1-6-docker.md) et complément MFA/SSO/HA/cibles — [guide d'architecture](../../02-fiches-completes/transverses/multi-os/installation-deploiement/apache-guacamole-architecture-complete-mfa-sso-ha-cibles.md), non testé |

## 14. Services Web et bases de données

| Produit | Plateforme | État |
|---|---|---|
| Apache / Nginx / [[Glossary:IIS]] | Linux / Windows | Guides existants : [Apache Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/124-deploiement-apache-http-server-debian-13.md), [LEMP Nginx Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/02-pile-lemp-debian-13-nginx-php-mariadb.md) et [IIS Windows Server 2022](../../02-fiches-completes/windows/server-2022/installation-deploiement/122-installation-iis-windows-server-2022.md), complétés par l'[architecture de production comparative](../../02-fiches-completes/transverses/multi-os/installation-deploiement/architectures-production-apache-nginx-iis-comparatif-linux-windows.md), non testée |
| HAProxy / Traefik / Caddy | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-traefik.md) et fiches simples par étape |
| MySQL / MariaDB / PostgreSQL / [[Glossary:SQL]] Server | Linux / Windows | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-mariadb.md) et fiches simples par étape |
| MongoDB / Redis / InfluxDB | Linux | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-influxdb.md) et fiches simples par étape |

## 15. Topologie, IPAM et outils métiers

| Produit | Plateforme | État |
|---|---|---|
| NetBox | Linux | Couvert pour NetBox 4.7.4 sur Debian 13 — [guide](../../02-fiches-completes/debian/13/installation-deploiement/73-deploiement-netbox-4-7-4-debian-13.md), fiches simples par étape et [fiche pilote IPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/netbox/fiche-simple-vm-debian-13-netbox-valider-ipam.md) |
| phpIPAM | Linux | Couvert pour phpIPAM 1.8.3 sur Debian 13 — [guide](../../02-fiches-completes/debian/13/installation-deploiement/74-deploiement-phpipam-1-8-3-debian-13.md) et [fiche pilote IPAM](../../01-fiches-simples/debian/13/vie-du-logiciel/phpipam/fiche-simple-vm-debian-13-phpipam-valider-ipam.md) et fiches simples par étape |
| QGIS | Multiplateforme | Couvert pour QGIS 3.44.15 LTR sur Debian 13 — [guide](../../02-fiches-completes/debian/13/installation-deploiement/75-deploiement-qgis-3-44-ltr-debian-13.md) et [fiche projet](../../01-fiches-simples/debian/13/vie-du-logiciel/qgis/fiche-simple-vm-debian-13-qgis-valider-projet.md) et fiches simples par étape |
| draw-io Desktop | Multiplateforme | Couvert pour draw-io Desktop 32.6.1 hors ligne sur Debian 13 — [guide](../../02-fiches-completes/debian/13/installation-deploiement/76-deploiement-draw-io-desktop-32-6-1-debian-13.md) et [fiche de contrôle](../../01-fiches-simples/debian/13/vie-du-logiciel/draw-io/fiche-simple-vm-debian-13-draw-io-valider-diagramme.md) et fiches simples par étape |
| Microsoft Visio | Windows / Microsoft 365 | Couvert — [fiche logiciel](../../01-fiches-simples/logiciels/15-topologie-ipam-et-outils-metiers/fiche-logiciel-microsoft-visio.md) et fiches simples par étape |
| GNS3 | Multiplateforme | Couvert pour GNS3 2.2.61 stable sur Debian 13, lab local isolé — [guide](../../02-fiches-completes/debian/13/installation-deploiement/77-deploiement-gns3-2-2-61-debian-13.md) et [fiche de contrôle](../../01-fiches-simples/debian/13/vie-du-logiciel/gns3/fiche-simple-vm-debian-13-gns3-valider-lab-isole.md) et fiches simples par étape |
| Cisco Packet Tracer | Windows / macOS / Ubuntu | Couvert pour Packet Tracer 9.0.1 sur Ubuntu 24-04 — [guide](../../02-fiches-completes/ubuntu/24-04/installation-deploiement/78-deploiement-cisco-packet-tracer-9-0-1-ubuntu-24-04.md) et [fiche de validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/packet-tracer/fiche-simple-vm-ubuntu-24-04-packet-tracer-valider-simulation.md); compte Cisco/NetAcad requis, Debian non pris en charge et fiches simples par étape |
| EVE-NG | Appliance / VM | Guide de déploiement de laboratoire et de cadrage des éditions/licences — [guide](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-eve-ng-community-freemium-pro-licences-et-statut.md) ; confirmer statut/EOL Community et droits sur les images avant usage, non testé |

## 16. Kali Linux / Parrot OS et outillage offensif

Les outils et actions orientés intrusion, exploitation, déauthentification Wi-Fi, brute-force/cracking, vol d'identifiants ou exécution d'exploits ne recevront pas de fiches opératoires. Une couverture future peut porter sur la préparation défensive d'un lab isolé, l'inventaire et le durcissement, l'analyse passive autorisée, la détection et le traitement des résultats. Toute activité doit relever d'un périmètre explicitement autorisé.

| Produit / groupe d'outils | État |
|---|---|
| Kali Linux / Parrot Security OS | Guide de préparation d'un laboratoire défensif isolé — [fiche](../../02-fiches-completes/transverses/multi-os/installation-deploiement/kali-linux-parrot-os-laboratoire-defensif-isole.md), non testée |
| Aircrack-ng / Wifite | Défensif uniquement — pas de procédures de capture d'identifiants, déauthentification ou cassage |
| Kismet | Guide de détection radio passive dans un périmètre autorisé — [fiche](../../02-fiches-completes/transverses/multi-os/installation-deploiement/kismet-detection-sans-fil-passive-autorisee-laboratoire.md), non testé |
| Nmap / Zenmap, Maltego, Recon-ng | Défensif uniquement — inventaire passif/autorisé seulement; pas de reconnaissance autonome de tiers |
| SearchSploit / Nikto | Défensif uniquement — pas de reproduction ou exploitation de vulnérabilités |
| Burp Suite / SQLmap / Gobuster / Dirb | Défensif uniquement — pas de procédure d'exploitation ou de brute-force web |
| Metasploit / BeEF / Responder | Défensif uniquement — détection, prévention et labs sans instructions d'intrusion |
| John the Ripper / Hashcat / Hydra | Défensif uniquement — pas de cracking ou brute-force opératoire |

## Ordre de traitement proposé pour la suite

1. Sauvegarde d'entreprise : Veeam, puis Bacula/Bareos.
2. Stockage virtualisé et [[Glossary:NAS]] : TrueNAS, Ceph et ONTAP selon l'environnement disponible.
3. Identité/secrets : Vaultwarden/Bitwarden et HashiCorp Vault.
4. Réseau/sécurité défensive : pfSense, [[Glossary:IDS]]/IPS, scanners de vulnérabilités et outils de logs/endpoint, avec sources et autorisation explicites.
5. Automatisation et cloud : Ansible complet, Terraform/OpenTofu, MECM/WDS, puis fournisseurs cloud.

Les sujets commerciaux (Veeam, Fortinet, Cisco, Citrix, etc.) nécessitent de préciser la version/licence et l'environnement effectivement visés avant de produire un runbook détaillé.
