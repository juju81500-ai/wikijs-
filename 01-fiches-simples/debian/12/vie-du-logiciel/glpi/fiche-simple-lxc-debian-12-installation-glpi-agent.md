# 📄 LXC_Debian_12_Services_Installation-GLPI-Agent.md

- **Environnement** : [[Glossary:LXC]] (Proxmox VE)
- **OS / Version** : Debian 12 (Bookworm) - Famille Debian
- **Catégorie** : Services & Automatisation
- **Tags** : `[debian12]`, `[debian-family]`, `[glpi]`, `[glpi-agent]`, `[inventaire]`, `[lxc]`, `[hardening]`

## 🎯 Problème précis à résoudre
Installer, configurer et sécuriser l'agent officiel [[Glossary:GLPI]] (`glpi-agent`) sur un conteneur LXC Debian 12 pour remonter l'inventaire matériel et logiciel vers le serveur GLPI central.

---

## 🧪 1. Hors-Production (Lab / Test / POC)
1. Téléchargement et exécution du script d'inventaire ponctuel :
   `apt-get update && apt-get install -y glpi-agent`
   👉 Explication : Installe le paquet officiel glpi-agent directement depuis les dépôts Debian.
2. Lancement d'un inventaire immédiat en mode verbeux imprimé sur la console :
   `glpi-inventory`
   👉 Explication : Exécute un inventaire autonome sans serveur GLPI pour vérifier la détection des composants.

---

## ⚡ 2. Production — Façon Simplifiée
1. Vérifier que `include conf.d/` est actif dans `/etc/glpi-agent/agent.cfg`, puis créer un fichier dédié dans `/etc/glpi-agent/conf.d/` contenant par exemple `server = https://glpi.example.org/`.
   👉 Explication : Pour l'inventaire natif de GLPI 10 ou ultérieur, utiliser l'URL de base du serveur ; avec un plugin ou un sous-répertoire, choisir l'URL propre à la version et à la configuration selon la [documentation officielle](https://glpi-agent.readthedocs.io/en/latest/configuration.html). Remplacer le nom d'exemple.
2. Déclenchement manuel de la première remontée d'inventaire :
   `glpi-agent --force`
   👉 Explication : Force l'envoi immédiat de la fiche d'inventaire au serveur GLPI sans attendre le délai planifié.
3. Activation et démarrage du service d'arrière-plan :
   `systemctl enable --now glpi-agent`
   👉 Explication : Garantit que l'agent s'exécute en démon et remonte périodiquement les modifications d'état.

---

## 🔒 3. Production — Façon Sécurisée (Hardening & Isolation Enterprise)
1. Utiliser une URL HTTPS et vérifier la chaîne de confiance du serveur. Dans le fichier dédié, conserver `no-ssl-check = 0` ; si nécessaire, renseigner `ca-cert-file` avec le fichier des autorités approuvées.
   👉 Explication : `ca-cert-file` désigne les autorités de certification ; `ssl-cert-file` désigne un certificat **client**, pas les autorités. Voir les [paramètres TLS de l'agent](https://glpi-agent.readthedocs.io/en/latest/configuration.html).
2. Restriction des permissions du fichier de configuration aux seuls utilisateurs privilégiés :
   Appliquer les permissions appropriées au fichier dédié dans `conf.d/`, en conservant l'accès nécessaire au compte du service.
   👉 Explication : Limite la lecture d'éventuels identifiants et jetons d'authentification.
3. Confinement du service via un override systemd (NoNewPrivileges & PrivateTmp) :
   `mkdir -p /etc/systemd/system/glpi-agent.service.d/ && echo -e "[Service]\nNoNewPrivileges=true\nPrivateTmp=true" > /etc/systemd/system/glpi-agent.service.d/override.conf && systemctl daemon-reload`
   👉 Explication : Restreint les capacités du démon systemd pour empêcher toute élévation de privilèges en cas de vulnérabilité.
