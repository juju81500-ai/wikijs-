# 📄 Docker_Hote_Installation_Docker-Et-Compose.md

- **Environnement** : [[Glossary:VM]] / Hôte Physique
- **OS / Version** : Debian 12 / Ubuntu 24-04 - Famille Debian
- **Catégorie** : Virtualisation & Conteneurs
- **Tags** : `[docker]`, `[docker-compose]`, `[debian-family]`, `[conteneurs]`, `[hardening]`

## 🎯 Problème précis à résoudre
Installer le moteur officiel Docker Engine et le plugin Docker Compose v2 depuis les dépôts de l'éditeur, et sécuriser l'accès au socket local.

---

## 🧪 1. Hors-Production (Lab / Test / POC)
1. Installation rapide depuis les dépôts par défaut de la distribution :
   `apt-get update && apt-get install -y docker.io && if [ "$(. /etc/os-release; echo "$ID")" = ubuntu ]; then apt-get install -y docker-compose-v2; else apt-get install -y docker-compose; fi`
   👉 Explication : Installe les paquets de la distribution ; Debian 12 fournit Compose v1, Ubuntu 24-04 Compose v2.
2. Lancement d'un conteneur de test :
   `docker run --rm hello-world`
   👉 Explication : Télécharge l'image de test, l'exécute et détruit le conteneur à la fin.

---

## ⚡ 2. Production — Façon Simplifiée
1. Installation des dépendances et certificats :
   `apt-get update && apt-get install -y ca-certificates curl gnupg`
   👉 Explication : Prépare le système pour le téléchargement et la vérification des paquets sécurisés.
2. Déclaration de la source officielle du dépôt Docker :
   ```bash
   . /etc/os-release
   install -m 0755 -d /etc/apt/keyrings
   curl -fsSL "https://download.docker.com/linux/$ID/gpg" -o /etc/apt/keyrings/docker.asc
   chmod a+r /etc/apt/keyrings/docker.asc
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/$ID $VERSION_CODENAME stable" > /etc/apt/sources.list.d/docker.list
   apt-get update
   ```
   `apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin`
   👉 Explication : Installe Docker CE et Compose. En cas de paquets de distribution déjà présents, traiter les conflits selon la documentation Docker avant installation.
3. Activation du service système :
   `systemctl enable --now docker`
   👉 Explication : Active et démarre le moteur Docker au lancement du serveur.

---

## 🔒 3. Production — Façon Sécurisée (Hardening Enterprise & Daemon Protection)
1. Restriction d'accès au groupe docker dédié :
   `groupadd -f docker && usermod -aG docker sysadmin`
   👉 Explication : Délègue l'exécution des conteneurs à l'administrateur sans recourir au compte root.
2. Hardening du démon via le fichier de configuration `/etc/docker/daemon.json` :
   `echo '{"no-new-privileges": true, "userland-proxy": false, "live-restore": true}' > /etc/docker/daemon.json`
   👉 Explication : Interdit l'élévation de privilèges dans les conteneurs, désactive le proxy utilisateur redondant et maintient les conteneurs en vie si le démon redémarre.
3. Rechargement et sécurisation du service systemd :
   `systemctl restart docker`
   👉 Explication : Applique les règles du fichier de configuration sécurisé.
