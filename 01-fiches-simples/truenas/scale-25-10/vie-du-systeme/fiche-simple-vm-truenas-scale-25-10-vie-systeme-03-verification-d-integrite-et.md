# Fiche_Simple_-_VM_TrueNAS_SCALE_25.10_Vie_Systeme_03_Verification_D_Integrite_Et

- **Environnement** : Serveur de stockage TrueNAS SCALE 25.10
- **OS / Version** : TrueNAS SCALE 25.10; étape 03 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `truenasscale2510`, `vie-du-systeme`, `cycle-de-vie`, `etape-03`

---

## Problème précis à résoudre

S'assurer que l'ISO n'est ni corrompue ni modifiée.

## 1. Hors-Production (Lab / Test / POC)

1. Calculer l'empreinte SHA256 de l'ISO :
   ```bash
   sha256sum TrueNAS-SCALE-*.iso
   ```
   👉 Explication : affiche l'empreinte à comparer.

2. Télécharger le fichier `.sha256` depuis le [répertoire officiel de la version](https://download.truenas.com/TrueNAS-SCALE-Goldeye/), puis comparer sa valeur :
   ```bash
   cat TrueNAS-SCALE-VERSION.iso.sha256
   ```
   👉 Explication : le fichier contient uniquement l'empreinte ; les deux valeurs doivent être identiques. VERSION est la version téléchargée.

3. Consigner l'empreinte validée dans le dossier du projet.
   👉 Explication : preuve de l'image utilisée.

## 2. Production — Contrôles

Refuser toute ISO dont l'empreinte diffère, la télécharger à nouveau.

## 3. Production — Sécurité

La comparaison doit se faire avec une valeur lue sur le site officiel, pas avec celle d'un tiers.

## Validation et retour arrière

- **Validation** : les deux empreintes SHA-256 sont identiques.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire TrueNAS SCALE 25.10](./sommaire-vie-du-systeme-truenas-scale-25-10.md)
- [Documentation officielle](https://www.truenas.com/docs/scale/)
