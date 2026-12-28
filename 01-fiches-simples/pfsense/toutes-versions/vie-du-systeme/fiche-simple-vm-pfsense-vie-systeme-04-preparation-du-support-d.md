# Fiche_Simple_-_VM_pfSense_Vie_Systeme_04_Preparation_Du_Support_D

- **Environnement** : Pare-feu pfSense CE ([[Glossary:VM]] ou matériel)
- **OS / Version** : pfSense CE; étape 04 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `pfsense`, `vie-du-systeme`, `cycle-de-vie`, `etape-04`

---

## Problème précis à résoudre

Rendre l'image amorçable sur le matériel ou l'hyperviseur.

## 1. Hors-Production (Lab / Test / POC)

1. Sur un matériel physique, télécharger et vérifier l'image AMD64 Memstick du Netgate Installer, puis décompresser l'archive. Identifier la clé [[Glossary:USB]] et y écrire l'image (remplacer `/dev/sdX`) :
   ```sh
   lsblk -o NAME,SIZE,MODEL,TRAN
   sudo dd if=netgate-installer-VERSION-amd64.img of=/dev/sdX bs=4M status=progress oflag=sync
   ```
   👉 Explication : remplacer `VERSION` selon le nom téléchargé ; `/dev/sdX` est le disque entier de la clé (sans numéro de partition); une erreur effacerait un autre disque.

2. Sur un hyperviseur, attacher l'ISO comme lecteur CD-ROM de la VM (Proxmox : VM > Matériel > Lecteur CD/DVD > Utiliser un fichier ISO).
   👉 Explication : évite de créer une clé physique.

3. Pour un équipement sans écran, utiliser la console série.
   👉 Explication : l'image AMD64 Memstick actuelle prend en charge les consoles série et VGA ([Netgate](https://docs.netgate.com/pfsense/en/latest/install/download-installer-image.html)).

## 2. Production — Contrôles

Utiliser le virtuel ou une image préparée pour les déploiements en série.

## 3. Production — Sécurité

Vérifier deux fois le périphérique cible avant `dd`.

## Validation et retour arrière

- **Validation** : L'écran de démarrage pfSense (menu de boot) apparaît.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire pfSense CE](./sommaire-vie-du-systeme-pfsense.md)
- [Documentation officielle](https://docs.netgate.com/pfsense/en/latest/)
