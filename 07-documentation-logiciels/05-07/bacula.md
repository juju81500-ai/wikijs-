# Bacula

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-bacula.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Les notes de version officielles Bacula Community 15.0 recensent jusqu'à la version 15.0.3 (2025-03-25). Bacula Enterprise est une édition distincte : ne pas lui appliquer ce numéro. [Notes Bacula Community 15.0](https://docs.baculasystems.com/BEReleaseNotes/CommunityReleaseNotes/RN15.0/index.html).

## Installation et mise en service

Le manuel d'installation décrit Linux et les composants Windows : le client Windows documenté n'implique pas que tous les rôles serveur y soient disponibles. Distinguer Director, Storage Daemon et File Daemon.

Sur Debian 12, le paquet [standard est Bacula 9.6.7-7](https://packages.debian.org/bookworm/bacula), tandis que [bookworm-backports propose 15.0.3-3~bpo12+1](https://packages.debian.org/bookworm-backports/bacula) lors de la consultation. Le guide 15 ci-dessous dépend donc du dépôt backports : un simple choix de Debian 12 ne garantit pas cette version. Révisions et disponibilité évoluent ; installation non testée.

## Limites et précautions

Sauvegarder catalogue, configuration et clés ; tester une restauration. Bacula Community et Enterprise ne sont pas interchangeables ; Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche complète — Bacula 15, Debian 12, backports](../../02-fiches-completes/debian/12/installation-deploiement/68-deploiement-bacula-15-debian-12-backports.md)
- [fiche de restauration](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-valider-restauration.md)
- [cadrer le périmètre Bacula](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-cadrer-perimetre.md)
- [préparer Debian 12 et vérifier la version](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-preparer-debian12-version.md)
- [examiner les ressources et le stockage](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-examiner-ressources-stockage.md)
- [ajouter un job pilote manuel](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-ajouter-job-pilote.md)
- [valider la configuration et démarrer les services](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-valider-config-demarrer.md)
- [exécuter le job et étiqueter un volume](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-executer-job-etiqueter-volume.md)
- [prouver la restauration](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-prouver-restauration.md)
- [secrets, TLS et exploitation](../../01-fiches-simples/debian/12/vie-du-logiciel/bacula/fiche-simple-vm-debian-12-bacula-secrets-tls-exploitation.md)

## Sources officielles

- [Manuels et archives](https://www.bacula.org/documentation/documentation/)
- [Installation Community 15.0.x](https://www.bacula.org/15.0.x-manuals/en/main/Installing_Bacula.html)
