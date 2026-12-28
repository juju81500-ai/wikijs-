# Fiche_Simple_-_VM_Rocky_Linux_9_Vie_Systeme_03_Verification_D_Integrite_Et

- **Environnement** : [[Glossary:VM]] Rocky Linux 9 (serveur)
- **OS / Version** : Rocky Linux 9; étape 03 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `rocky9`, `vie-du-systeme`, `cycle-de-vie`, `etape-03`

---

## Problème précis à résoudre

Prouver que l'ISO n'est ni corrompue ni modifiée.

## 1. Hors-Production (Lab / Test / POC)

1. Calculer et comparer l'empreinte SHA-256 :
   ```bash
   sha256sum -c Rocky-9-latest-x86_64-minimal.iso.CHECKSUM
   ```
   👉 Explication : doit afficher `Rocky-9-latest-x86_64-minimal.iso: OK`.

2. Importer la clé publique de publication Rocky :
   ```bash
   curl -LO https://download.rockylinux.org/pub/rocky/RPM-GPG-KEY-Rocky-9
   gpg --import RPM-GPG-KEY-Rocky-9
   gpg --fingerprint 702D426D350D275D
   ```
   👉 Explication : charge la clé; comparer l'empreinte avec celle publiée sur le site officiel avant de lui faire confiance.

3. Vérifier la signature du fichier CHECKSUM :
   ```bash
   gpg --verify Rocky-9-latest-x86_64-minimal.iso.CHECKSUM.asc Rocky-9-latest-x86_64-minimal.iso.CHECKSUM
   ```
   👉 Explication : après contrôle de l'empreinte de la clé, `Good signature` confirme l'authenticité du fichier d'empreinte.

## 2. Production — Contrôles

Conserver la preuve de vérification avec l'image archivée.

## 3. Production — Sécurité

Une empreinte qui ne correspond pas impose de supprimer l'ISO et de la retélécharger.

## Validation et retour arrière

- **Validation** : `OK` pour le SHA-256 et `Good signature` pour [[Glossary:GPG]].
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire Rocky Linux 9](./sommaire-vie-du-systeme-rocky-linux-9.md)
- [Documentation officielle](https://docs.rockylinux.org/)
- [Images et sommes officielles Rocky Linux 9](https://download.rockylinux.org/pub/rocky/9/isos/x86_64/)
- [Empreintes des clés Rocky Linux](https://github.com/rocky-linux/checksums/blob/main/keys/fingerprints)
