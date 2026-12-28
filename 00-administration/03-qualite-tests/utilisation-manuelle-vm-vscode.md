# Utilisation manuelle des VM de test VS Code sur Proxmox

Ce guide concerne uniquement les VM portant le tag `vm-vscode` sur le nœud `julien`. Voir le [rapport de tests](rapport-tests-wiki-debian-13-ubuntu-24-04.md) pour l'inventaire et les résultats déjà obtenus.

## Démarrer et arrêter une VM

Le démarrage automatique au démarrage de l'hôte est désactivé pour ces VM. **Proxmox ne les démarre pas automatiquement à l'ouverture de VS Code et ne les arrête pas automatiquement à sa fermeture.**

1. Dans l'interface Proxmox, sélectionnez le nœud `julien`, puis la VM souhaitée avec le tag `vm-vscode`. Vérifiez son nom et son numéro avant toute action.
2. Cliquez sur **Start / Démarrer**, puis ouvrez **Console** ou connectez-vous à la VM installée. Les accès SSH déjà testés depuis ce poste passent par Proxmox, pas directement par l'adresse DHCP.
3. Réalisez vos tests. Pour un test susceptible de modifier la machine, créez d'abord un snapshot si le stockage le permet. Un snapshot ne remplace pas une sauvegarde et ne garantit pas la cohérence des applications.
4. Quand vous avez terminé, enregistrez le travail, fermez proprement les applications et utilisez **Shutdown / Arrêter proprement** dans Proxmox, ou la commande d'arrêt du système invité.
5. Attendez et vérifiez que l'état de la VM devient `stopped`. Si elle ne s'arrête pas, consultez sa console. **Stop / Arrêt forcé** coupe brutalement la machine : utilisez-le uniquement en dernier recours, après avoir accepté le risque de perte de données.

Ne pas arrêter une VM utilisée par quelqu'un d'autre. Au moment du réglage, les VM 111, 118, 119, 125 et 126 étaient encore démarrées ; elles n'ont pas été interrompues. Arrêtez-les proprement après avoir vérifié qu'elles ne sont plus utilisées.

Le serveur Proxmox est partagé : démarrez seulement les VM nécessaires, idéalement une à la fois, puis arrêtez-les après usage. Vérifiez la RAM et l'espace de stockage disponibles avant d'en démarrer plusieurs. Les pools LVM fins ont signalé un surengagement : leur espace physique doit être surveillé.

## Comptes des VM Linux installées

| VM | Identifiant |
|---|---|
| Debian 13 (111) | `debian` |
| Ubuntu 24.04 (118) | `ubuntu` |
| Debian 12 (119) | `debian` |
| Ubuntu 26.04 (125) | `ubuntu` |
| Rocky Linux 9 (126) | `rocky` |

Le 4 décembre 2026, le mot de passe de chacun de ces comptes était verrouillé. L'accès SSH testé utilise une clé ; l'authentification SSH par mot de passe est désactivée. Aucun mot de passe utilisable n'a été communiqué ou enregistré dans ce guide.

Pour choisir un mot de passe de connexion locale, connectez-vous d'abord en SSH par clé au compte de la VM concernée, puis exécutez :

```bash
sudo passwd "$(whoami)"
```

Saisissez et confirmez un mot de passe différent et robuste pour chaque VM, puis vérifiez la connexion dans sa console Proxmox. Ne mettez pas le mot de passe dans le wiki ni dans une commande. Ce changement n'active pas l'authentification SSH par mot de passe. Ne perdez pas la clé SSH.

La VM Alpine 127 a `alpine` comme utilisateur cloud-init configuré, mais elle n'a pas été démarrée : le compte et son accès ne sont pas vérifiés. Les comptes des autres VM préparées restent à définir ou à confirmer lors de leur installation.

## Installations et actions à effectuer

Les VM suivantes ont été préparées avec leurs ISO ; leur installation avait été laissée à faire et leur état d'installation actuel n'a pas été vérifié. Leurs cartes réseau sont déconnectées ; ne les raccordez pas à un réseau partagé sans plan d'isolation.

Au contrôle du 4 décembre 2026 après les premières séries de tests, les VM 128, 133 et 134 étaient démarrées ; leur console et leur installation n'ont pas été vérifiées. Vérifier si elles sont utilisées avant toute intervention ; ne pas les arrêter automatiquement.

| VM | À faire manuellement dans la console Proxmox |
|---|---|
| Windows 11 (128) et Windows Server 2022 (129) | Démarrer sur l'ISO montée, suivre l'installateur, choisir le disque système de la VM et renseigner les paramètres et la licence requis. Si aucun disque n'apparaît, charger le pilote de stockage approprié depuis l'ISO VirtIO montée. |
| pfSense (130) et OPNsense (131) | Démarrer sur l'ISO et suivre l'installateur. Définir un laboratoire réseau isolé avant de connecter le WAN ou le LAN et avant d'activer DHCP ou le routage. |
| Proxmox VE 8 (132) | Démarrer sur l'ISO et suivre l'installateur sur le disque de la VM. Prévoir un réseau isolé et les ressources nécessaires avant de tester la virtualisation imbriquée. |
| TrueNAS SCALE (133) et CORE (134) | Démarrer sur l'ISO et installer sur le disque système de 24 Gio. Avant de tester ZFS, ajouter des disques de données virtuels distincts, dimensionnés selon l'espace réellement disponible ; ne pas utiliser de données réelles. |

Après une installation, vérifier dans **Options > Boot Order** que le disque système est prioritaire pour éviter de relancer l'installateur, puis vérifier que le système démarre. Ne changer l'état des cartes réseau qu'après avoir défini l'isolation appropriée.

Alpine 3.19 (127) a été démarrée et vérifiée par console série le 5 décembre 2026 ; elle affiche une demande de connexion. Au contrôle de 13 h 40, sa carte était attachée à `vmbr1`, le ping IPv6 link-local répondait et le port SSH annonçait OpenSSH 9.6, mais aucun accès utilisateur n'a été validé. La tentative SSH par clé a été bloquée par la vérification stricte d'une clé d'hôte inconnue ; aucun mot de passe n'a été utilisé. Aucun agent invité QEMU n'est configuré. Alpine 3.19 est en fin de support. Le bridge `vmbr1` n'a pas de port physique, mais il est partagé par plusieurs VM : la connexion n'isole pas Alpine.

Windows 10 et Windows Server 2025 nécessitent une ISO et une licence appropriées. Pour ESXi 8, obtenir l'accès et accepter les conditions requises par Broadcom ; aucun contournement n'est prévu.

## Points à examiner après les contrôles d'entretien

- **Ubuntu 24.04 (118)** : un redémarrage est demandé. Vérifiez d'abord que personne n'utilise la VM, enregistrez le travail, puis planifiez son redémarrage propre ; il n'a pas été effectué automatiquement.
- **Ubuntu 26.04 (125)** : Chrony a journalisé des expirations NTS-KE, même si l'horloge était déclarée synchronisée lors du contrôle. Consultez `sudo journalctl -b -p err -u chrony --no-pager` et faites vérifier les accès nécessaires à la source horaire autorisée avant toute modification réseau. La simulation `apt-get -s autoremove` proposait cinq suppressions : examinez-les avant toute décision, elles n'ont pas été appliquées.
- **Debian 13 (111)** : `systemd-ssh-generator` signale un échec lié à `AF_VSOCK`, alors que le service SSH reste actif. Examinez le journal et la configuration de la VM avec l'administrateur avant de modifier le générateur ou l'hyperviseur.

Les simulations de mises à jour utilisent les informations locales et peuvent être périmées. Une véritable mise à jour nécessite de vérifier les dépôts, les sauvegardes et la fenêtre de maintenance ; aucun paquet n'a été modifié par ces contrôles.
