# Samba / Samba 4

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-samba-samba4.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Les correctifs de sécurité publiés le 2026-12-17 concernent Samba 4.25.4, 4.24.11 et 4.23.15 ; 4.25.4 est la branche la plus récente. Relever la version exacte du paquet et appliquer le correctif adapté à sa branche. [Historique et annonces officielles Samba](https://www.samba.org/samba/history/).

## Installation et mise en service

Installer les paquets adaptés à l'OS et au rôle souhaité : serveur de fichiers ou contrôleur de domaine AD. Le manuel samba-tool décrit les opérations d'administration AD.

## Limites et précautions

Ne pas mélanger les procédures d'un serveur membre et d'un contrôleur de domaine ; vérifier DNS, temps, sauvegarde et restauration AD. Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche simple — Samba AD DC sur Debian 13](../../01-fiches-simples/debian/13/vie-du-systeme/fiches-par-theme/services-systeme/fiche-simple-vm-debian-13-services-installation-samba-ad-dc.md) ; version Samba selon les dépôts actifs, autres OS et versions non validés, installation non testée.
- [Fiche simple transversale — diagnostic SMB/Samba](../../01-fiches-simples/transverses/multi-os/nas-san/fiche-simple-hote-multi-os-nas-san-diagnostiquer-smb-samba.md)
- [Fiche complète transversale — diagnostic NAS/SAN, Samba, NFS, iSCSI](../../02-fiches-completes/transverses/multi-os/diagnostic/38-diagnostic-nas-san-samba-nfs-iscsi.md)
- [guide Samba AD DC Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/65-deploiement-samba-ad-dc-debian-13.md)
- [NAS/SAN](../../02-fiches-completes/transverses/multi-os/installation-deploiement/07-stockage-reseau-nas-san-samba-nfsv4-iscsi.md)
- [cadrer les limites et prérequis](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-prerequis.md)
- [préparer Debian](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-preparer-debian.md)
- [provisionner le domaine de laboratoire](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-provisionner.md)
- [configurer le résolveur et démarrer](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-resolveur-demarrage.md)
- [vérifier AD, Kerberos et DNS](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-verifier-ad.md)
- [ouvrir uniquement les flux AD nécessaires](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-reseau-securite.md)
- [sauvegarder et restaurer le DC](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-sauvegarde.md)
- [revenir en arrière et connaître les limites](../../01-fiches-simples/debian/13/vie-du-logiciel/samba-ad-dc/fiche-simple-vm-debian-13-samba-ad-dc-retour-arriere.md)
- [concevoir avant d'installer](../../01-fiches-simples/transverses/multi-os/stockage-reseau/fiche-simple-hote-multi-os-stockage-reseau-concevoir.md)
- [déployer Samba](../../01-fiches-simples/transverses/multi-os/stockage-reseau/fiche-simple-hote-multi-os-stockage-reseau-samba.md)
- [déployer NFSv4](../../01-fiches-simples/transverses/multi-os/stockage-reseau/fiche-simple-hote-multi-os-stockage-reseau-nfsv4.md)
- [présenter une cible iSCSI](../../01-fiches-simples/transverses/multi-os/stockage-reseau/fiche-simple-hote-multi-os-stockage-reseau-iscsi.md)
- [vérifier et protéger](../../01-fiches-simples/transverses/multi-os/stockage-reseau/fiche-simple-hote-multi-os-stockage-reseau-verifier.md)

## Sources officielles

- [Historique](https://www.samba.org/samba/history/)
- [Manuel serveur](https://www.samba.org/samba/docs/current/man-html/samba.8.html)
- [Administration AD](https://www.samba.org/samba/docs/current/man-html/samba-tool.8.html)
