# Fiche_Simple_-_VM_pfSense_Vie_Systeme_02_Recuperation_De_L_Image

- **Environnement** : Pare-feu pfSense CE ([[Glossary:VM]] ou matériel)
- **OS / Version** : pfSense CE; étape 02 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `pfsense`, `vie-du-systeme`, `cycle-de-vie`, `etape-02`

---

## Problème précis à résoudre

Obtenir l'image officielle de pfSense CE.

## 1. Hors-Production (Lab / Test / POC)

1. Télécharger l'image AMD64 ISO du [Netgate Installer](https://docs.netgate.com/pfsense/en/latest/install/download-installer-image.html) depuis la boutique Netgate ; le téléchargement est gratuit mais nécessite un compte.
   👉 Explication : l'installateur permet de choisir pfSense CE lors de l'installation ; vérifier l'archive compressée avant de la décompresser (étape 03).

2. Décompresser l'image :
   ```sh
   gunzip -k netgate-installer-VERSION-amd64.iso.gz
   ```
   👉 Explication : remplacer `VERSION` selon le nom téléchargé, par exemple `v1.2-RELEASE` ; `-k` conserve l'archive vérifiée.

3. Ranger l'ISO dans le stockage de l'hyperviseur (Proxmox : Datacenter > Stockage > ISO Images > Upload).
   👉 Explication : l'image devient sélectionnable à la création de la VM.

## 2. Production — Contrôles

Utiliser un dépôt d'images interne contrôlé et tracer la version retenue.

## 3. Production — Sécurité

Télécharger uniquement depuis le site officiel de Netgate, en HTTPS.

## Validation et retour arrière

- **Validation** : Archive vérifiée et fichier `.iso` présent, taille cohérente (`ls -lh`).
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire pfSense CE](./sommaire-vie-du-systeme-pfsense.md)
- [Documentation officielle](https://docs.netgate.com/pfsense/en/latest/)
