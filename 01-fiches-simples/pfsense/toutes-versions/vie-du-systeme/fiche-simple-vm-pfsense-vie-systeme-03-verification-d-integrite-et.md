# Fiche_Simple_-_VM_pfSense_Vie_Systeme_03_Verification_D_Integrite_Et

- **Environnement** : Pare-feu pfSense CE ([[Glossary:VM]] ou matériel)
- **OS / Version** : pfSense CE; étape 03 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `pfsense`, `vie-du-systeme`, `cycle-de-vie`, `etape-03`

---

## Problème précis à résoudre

Prouver que l'image n'est ni corrompue ni modifiée.

## 1. Hors-Production (Lab / Test / POC)

1. Comparer l'empreinte SHA-256 de l'archive :
   ```sh
   sha256sum netgate-installer-VERSION-amd64.iso.gz
   ```
   👉 Explication : remplacer `VERSION` selon le nom téléchargé ; sous FreeBSD utiliser `sha256`. Comparer la valeur à celle de la [page officielle des sommes de contrôle](https://www.netgate.com/hubfs/pfSense-plus-installer-checksums.txt) pour ce fichier.

2. Vérifier la somme avant décompression conformément à la [documentation Netgate](https://docs.netgate.com/pfsense/en/latest/install/download-installer-image.html).
   👉 Explication : la somme publiée correspond à l'archive compressée.

## 2. Production — Contrôles

Conserver la preuve de vérification avec l'image archivée.

## 3. Production — Sécurité

Une empreinte différente impose de supprimer l'archive et de la retélécharger depuis Netgate.

## Validation et retour arrière

- **Validation** : les deux valeurs SHA-256 sont identiques.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire pfSense CE](./sommaire-vie-du-systeme-pfsense.md)
- [Documentation officielle](https://docs.netgate.com/pfsense/en/latest/)
