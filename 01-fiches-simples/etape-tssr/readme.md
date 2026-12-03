# Étapes TSSR — Révisions Windows Server

Ce parcours propose, pour chaque action, trois fiches distinctes : graphique, ligne de commande et mixte. Les exemples sont à adapter au laboratoire ; certains sujets larges sont abordés par un cas pratique ciblé, précisé dans la fiche.

**Pour commencer avec les GPO :** suivre d'abord la [fiche graphique expliquée pas à pas](module-01-active-directory/05-gpo-graphique.md), puis la [fiche PowerShell avec bloc à copier et adapter](module-01-active-directory/05-gpo-powershell.md).

**Commandes PowerShell :** les fiches de création et de configuration indiquent les variables et un contrôle séparé, mais tous les blocs ne sont pas autonomes : certains nécessitent la préparation ou les étapes précédentes. Pour utiliser un bloc : copier dans le Bloc-notes, adapter ses variables, puis coller dans PowerShell sur la machine indiquée. Lire les prérequis et exécuter les blocs dans l'ordre. Un contrôle peut exiger une comparaison manuelle ou un test sur un poste : un résultat partiel ne prouve pas à lui seul que tout fonctionne.

Certaines procédures comportent plusieurs étapes, des redémarrages ou des éléments non fournis : par exemple le fichier de réponses pour l'installation de Windows, la préparation IIS/PHP/SQL pour GLPI et la configuration des langues et de la GPO client pour WSUS. Les fiches de consultation et diagnostic n'ont pas toujours d'objet à créer. Tester uniquement en laboratoire avant tout usage réel.

## Module 1 — Installer et configurer un domaine Active Directory

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| 1. Installer AD DS et créer une forêt | [Graphique](module-01-active-directory/01-installation-graphique.md) | [PowerShell](module-01-active-directory/01-installation-powershell.md) | [Mixte](module-01-active-directory/01-installation-mixte.md) |
| 2. Configurer un suffixe UPN | [Graphique](module-01-active-directory/02-configuration-graphique.md) | [PowerShell](module-01-active-directory/02-configuration-powershell.md) | [Mixte](module-01-active-directory/02-configuration-mixte.md) |
| 3. Identifier les objets de l'annuaire | [Graphique](module-01-active-directory/03-objets-graphique.md) | [PowerShell](module-01-active-directory/03-objets-powershell.md) | [Mixte](module-01-active-directory/03-objets-mixte.md) |
| 4. Créer une OU | [Graphique](module-01-active-directory/04-ou-graphique.md) | [PowerShell](module-01-active-directory/04-ou-powershell.md) | [Mixte](module-01-active-directory/04-ou-mixte.md) |
| 5. Configurer une GPO | [Graphique](module-01-active-directory/05-gpo-graphique.md) | [PowerShell](module-01-active-directory/05-gpo-powershell.md) | [Mixte](module-01-active-directory/05-gpo-mixte.md) |
| 6. Sauvegarder et restaurer AD | [Graphique](module-01-active-directory/06-sauvegarde-graphique.md) | [PowerShell](module-01-active-directory/06-sauvegarde-powershell.md) | [Mixte](module-01-active-directory/06-sauvegarde-mixte.md) |
| 7. Joindre un poste au domaine | [Graphique](module-01-active-directory/07-joindre-domaine-graphique.md) | [PowerShell](module-01-active-directory/07-joindre-domaine-powershell.md) | [Mixte](module-01-active-directory/07-joindre-domaine-mixte.md) |

## Services réseau

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| Exploiter DNS | [Graphique](module-02-services-reseau/01-dns-graphique.md) | [PowerShell](module-02-services-reseau/01-dns-powershell.md) | [Mixte](module-02-services-reseau/01-dns-mixte.md) |
| Exploiter DHCP | [Graphique](module-02-services-reseau/02-dhcp-graphique.md) | [PowerShell](module-02-services-reseau/02-dhcp-powershell.md) | [Mixte](module-02-services-reseau/02-dhcp-mixte.md) |
| Réservation DHCP et test | [Graphique](module-02-services-reseau/03-reservation-dhcp-graphique.md) | [PowerShell](module-02-services-reseau/03-reservation-dhcp-powershell.md) | [Mixte](module-02-services-reseau/03-reservation-dhcp-mixte.md) |
| Contrôler la continuité AD/DNS/DHCP | [Graphique](module-02-services-reseau/04-continuite-graphique.md) | [PowerShell](module-02-services-reseau/04-continuite-powershell.md) | [Mixte](module-02-services-reseau/04-continuite-mixte.md) |
| Paramétrer utilisateur et groupe | [Graphique](module-02-services-reseau/05-comptes-groupes-graphique.md) | [PowerShell](module-02-services-reseau/05-comptes-groupes-powershell.md) | [Mixte](module-02-services-reseau/05-comptes-groupes-mixte.md) |
| Définitions DNS et annuaire | [Graphique](module-02-services-reseau/06-definitions-graphique.md) | [PowerShell](module-02-services-reseau/06-definitions-powershell.md) | [Mixte](module-02-services-reseau/06-definitions-mixte.md) |
| Exploiter le déploiement des postes | [Graphique](module-02-services-reseau/07-deploiement-postes-graphique.md) | [PowerShell](module-02-services-reseau/07-deploiement-postes-powershell.md) | [Mixte](module-02-services-reseau/07-deploiement-postes-mixte.md) |

## Serveur de fichiers

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| Installer le rôle | [Graphique](module-03-fichiers/01-installation-graphique.md) | [PowerShell](module-03-fichiers/01-installation-powershell.md) | [Mixte](module-03-fichiers/01-installation-mixte.md) |
| Configurer un partage | [Graphique](module-03-fichiers/02-configuration-graphique.md) | [PowerShell](module-03-fichiers/02-configuration-powershell.md) | [Mixte](module-03-fichiers/02-configuration-mixte.md) |
| Appliquer AGDLP | [Graphique](module-03-fichiers/03-agdlp-graphique.md) | [PowerShell](module-03-fichiers/03-agdlp-powershell.md) | [Mixte](module-03-fichiers/03-agdlp-mixte.md) |
| Sécuriser les partages | [Graphique](module-03-fichiers/04-securisation-graphique.md) | [PowerShell](module-03-fichiers/04-securisation-powershell.md) | [Mixte](module-03-fichiers/04-securisation-mixte.md) |

## Hyper-V

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| Installer Hyper-V | [Graphique](module-05-hyper-v/01-installation-graphique.md) | [PowerShell](module-05-hyper-v/01-installation-powershell.md) | [Mixte](module-05-hyper-v/01-installation-mixte.md) |
| Paramétrer l'hôte | [Graphique](module-05-hyper-v/02-parametrage-graphique.md) | [PowerShell](module-05-hyper-v/02-parametrage-powershell.md) | [Mixte](module-05-hyper-v/02-parametrage-mixte.md) |
| Réseau virtuel | [Graphique](module-05-hyper-v/03-reseau-graphique.md) | [PowerShell](module-05-hyper-v/03-reseau-powershell.md) | [Mixte](module-05-hyper-v/03-reseau-mixte.md) |
| Stockage virtuel | [Graphique](module-05-hyper-v/04-stockage-graphique.md) | [PowerShell](module-05-hyper-v/04-stockage-powershell.md) | [Mixte](module-05-hyper-v/04-stockage-mixte.md) |
| Points de contrôle | [Graphique](module-05-hyper-v/05-points-controle-graphique.md) | [PowerShell](module-05-hyper-v/05-points-controle-powershell.md) | [Mixte](module-05-hyper-v/05-points-controle-mixte.md) |
| Diagnostic | [Graphique](module-05-hyper-v/06-diagnostic-graphique.md) | [PowerShell](module-05-hyper-v/06-diagnostic-powershell.md) | [Mixte](module-05-hyper-v/06-diagnostic-mixte.md) |
| Cluster Hyper-V | [Graphique](module-05-hyper-v/07-cluster-graphique.md) | [PowerShell](module-05-hyper-v/07-cluster-powershell.md) | [Mixte](module-05-hyper-v/07-cluster-mixte.md) |

## Administration distante et RDS

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| Administration distante RDP | [Graphique](module-04-serveurs-windows/01-rdp-graphique.md) | [PowerShell](module-04-serveurs-windows/01-rdp-powershell.md) | [Mixte](module-04-serveurs-windows/01-rdp-mixte.md) |
| Durcissement : SMB 1.0 | [Graphique](module-04-serveurs-windows/02-durcissement-graphique.md) | [PowerShell](module-04-serveurs-windows/02-durcissement-powershell.md) | [Mixte](module-04-serveurs-windows/02-durcissement-mixte.md) |
| Versions et rôles Windows Server | [Graphique](module-04-serveurs-windows/03-versions-graphique.md) | [PowerShell](module-04-serveurs-windows/03-versions-powershell.md) | [Mixte](module-04-serveurs-windows/03-versions-mixte.md) |
| Projet fil rouge AD | [Graphique](module-04-serveurs-windows/04-projet-ad-graphique.md) | [PowerShell](module-04-serveurs-windows/04-projet-ad-powershell.md) | [Mixte](module-04-serveurs-windows/04-projet-ad-mixte.md) |
| Installer et configurer Windows Server | [Graphique](module-04-serveurs-windows/05-installer-windows-graphique.md) | [Ligne de commande](module-04-serveurs-windows/05-installer-windows-powershell.md) | [Mixte](module-04-serveurs-windows/05-installer-windows-mixte.md) |
| Installer RDS | [Graphique](module-06-rds/01-installation-rds-graphique.md) | [PowerShell](module-06-rds/01-installation-rds-powershell.md) | [Mixte](module-06-rds/01-installation-rds-mixte.md) |
| Ressources locales de session | [Graphique](module-06-rds/02-ressources-graphique.md) | [PowerShell](module-06-rds/02-ressources-powershell.md) | [Mixte](module-06-rds/02-ressources-mixte.md) |
| Publier une RemoteApp | [Graphique](module-06-rds/03-remoteapp-graphique.md) | [PowerShell](module-06-rds/03-remoteapp-powershell.md) | [Mixte](module-06-rds/03-remoteapp-mixte.md) |
| Installer et configurer WSUS | [Graphique](module-06-rds/04-wsus-graphique.md) | [PowerShell](module-06-rds/04-wsus-powershell.md) | [Mixte](module-06-rds/04-wsus-mixte.md) |
| BYOD : limiter les redirections | [Graphique](module-06-rds/05-byod-graphique.md) | [PowerShell](module-06-rds/05-byod-powershell.md) | [Mixte](module-06-rds/05-byod-mixte.md) |
| Application virtuelle App-V | [Graphique](module-06-rds/06-appv-graphique.md) | [PowerShell](module-06-rds/06-appv-powershell.md) | [Mixte](module-06-rds/06-appv-mixte.md) |

## Automatisation, accès distant et GLPI

| Action | Graphique | PowerShell | Mixte |
|---|---|---|---|
| Automatiser une modification AD | [Graphique](module-07-automatisation/01-powershell-ad-graphique.md) | [PowerShell](module-07-automatisation/01-powershell-ad-powershell.md) | [Mixte](module-07-automatisation/01-powershell-ad-mixte.md) |
| Clés OpenSSH Windows | [Graphique](module-08-acces-distants/01-openssh-graphique.md) | [PowerShell](module-08-acces-distants/01-openssh-powershell.md) | [Mixte](module-08-acces-distants/01-openssh-mixte.md) |
| Installer GLPI sur Windows | [Graphique](module-09-glpi/01-installation-graphique.md) | [PowerShell](module-09-glpi/01-installation-powershell.md) | [Mixte](module-09-glpi/01-installation-mixte.md) |

## Laboratoire commun

Les fiches visent Windows Server 2022 ou 2025 avec expérience utilisateur. Utiliser une VM de test isolée, un compte administrateur autorisé et un nom de domaine choisi pour le laboratoire. Les adresses `192.0.2.0/24` et le domaine `example.com` sont réservés à la documentation : les remplacer par les valeurs du laboratoire.

| Élément | Exemple |
|---|---|
| Serveur / interface | `DC01` / `Ethernet` |
| IPv4 / passerelle | `192.0.2.10/24` / `192.0.2.1` |
| Domaine AD / NetBIOS | `ad.example.com` / `AD` |
| Suffixe UPN supplémentaire | `identites.example.com` |

La première action crée une **nouvelle forêt**, pas un contrôleur supplémentaire pour un domaine existant. Ne pas l'exécuter sur un serveur de production. Les procédures sont à valider dans le laboratoire ; elles n'ont pas été exécutées sur un serveur Windows dans ce dépôt.
