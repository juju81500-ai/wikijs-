# Fiche_Simple_-_VM_OPNsense_Vie_Systeme_03_Verification_D_Integrite_Et

- **Environnement** : Pare-feu OPNsense ([[Glossary:VM]] ou matériel)
- **OS / Version** : OPNsense; étape 03 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `opnsense`, `vie-du-systeme`, `cycle-de-vie`, `etape-03`

---

## Problème précis à résoudre

Prouver que l'image n'est ni corrompue ni modifiée.

## 1. Hors-Production (Lab / Test / POC)

1. Comparer l'empreinte SHA-256 de l'archive téléchargée :
   ```sh
   sha256sum OPNsense-VERSION-dvd-amd64.iso.bz2
   grep dvd-amd64.iso.bz2 OPNsense-VERSION-checksums-amd64.sha256
   ```
   👉 Explication : les deux valeurs hexadécimales doivent être identiques (sous FreeBSD : `sha256`).

2. Pour OPNsense 24.1 et versions ultérieures, télécharger la signature et la clé publique de la version, vérifier cette clé auprès d'une autre source officielle, puis vérifier l'image décompressée :
   ```sh
   curl -fLO https://MIROIR/releases/VERSION/OPNsense-VERSION-dvd-amd64.iso.sig
   curl -fLO https://MIROIR/releases/VERSION/OPNsense-VERSION.pub
   openssl base64 -d -in OPNsense-VERSION-dvd-amd64.iso.sig -out sig.bin
   openssl dgst -sha256 -verify OPNsense-VERSION.pub -signature sig.bin OPNsense-VERSION-dvd-amd64.iso
   ```
   👉 Explication : `Verified OK` valide l'image décompressée avec la clé vérifiée. Pour les versions antérieures, suivre les instructions propres à la version ([documentation OPNsense](https://docs.opnsense.org/manual/install.html#download-and-verification)).

## 2. Production — Contrôles

Conserver la preuve de vérification (sortie des commandes) avec l'image archivée.

## 3. Production — Sécurité

Une empreinte ou une signature invalide impose de supprimer le fichier et de le retélécharger depuis un autre miroir.

## Validation et retour arrière

- **Validation** : SHA-256 identique et `Verified OK` pour la signature.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire OPNsense](./sommaire-vie-du-systeme-opnsense.md)
- [Documentation officielle](https://docs.opnsense.org/)
