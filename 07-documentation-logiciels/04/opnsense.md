# OPNsense

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-opnsense.md) · [Index](readme.md)

## Périmètre

Pare-feu et routeur : préparer interfaces, réseau d'administration, sauvegarde et accès console avant installation.

## Versions et historique

Les notes officielles répertorient notamment les séries Community Edition 15.1, 24.7, 25.1 et 26.1, ainsi que des séries Business distinctes. Relever le numéro exact et vérifier la succession des mises à jour avant intervention.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Appliance ou machine virtuelle : utiliser l'image et le guide d'installation officiels ; affecter les interfaces puis sécuriser l'administration. Une installation Docker n'est pas équivalente à une appliance et n'est pas documentée ici.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [installation OPNsense](../../02-fiches-completes/opnsense/toutes-versions/installation-deploiement/33-installation-appliance-opnsense-production.md)
- [HA](../../02-fiches-completes/opnsense/toutes-versions/autres/10-pare-feu-appliance-opnsense-carp-pfsync-ha.md)
- [préparer l'architecture OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-preparer-architecture.md)
- [installer le système OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-installer-systeme.md)
- [assistant initial OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-assistant-initial.md)
- [créer les règles nécessaires OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-regles-necessaires.md)
- [recette OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-recette.md)
- [retour arrière OPNsense](../../01-fiches-simples/opnsense/toutes-versions/vie-du-systeme/fiches-par-theme/installation-systeme/fiche-simple-appliance-opnsense-installation-retour-arriere.md)
- [préparer le basculement](../../01-fiches-simples/opnsense/toutes-versions/vie-du-logiciel/carp-pfsync-ha/fiche-simple-appliance-opnsense-carp-pfsync-preparer-basculement.md)
- [configurer les interfaces et la synchronisation](../../01-fiches-simples/opnsense/toutes-versions/vie-du-logiciel/carp-pfsync-ha/fiche-simple-appliance-opnsense-carp-pfsync-configurer-interfaces-synchronisation.md)
- [créer les VIP CARP](../../01-fiches-simples/opnsense/toutes-versions/vie-du-logiciel/carp-pfsync-ha/fiche-simple-appliance-opnsense-carp-pfsync-creer-vip-carp.md)
- [tester le basculement](../../01-fiches-simples/opnsense/toutes-versions/vie-du-logiciel/carp-pfsync-ha/fiche-simple-appliance-opnsense-carp-pfsync-tester-basculement.md)
- [exploitation et retour arrière](../../01-fiches-simples/opnsense/toutes-versions/vie-du-logiciel/carp-pfsync-ha/fiche-simple-appliance-opnsense-carp-pfsync-exploitation-retour-arriere.md)

## Guides complémentaires et limites

- [Diagnostic OPNsense : flux, DNS et VPN](../../02-fiches-completes/opnsense/toutes-versions/diagnostic/35-diagnostic-reseau-opnsense-flux-dns-vpn.md).
- [Sauvegarde et restauration OPNsense](../../02-fiches-completes/opnsense/toutes-versions/autres/36-sauvegarde-restauration-configuration-opnsense.md).

Ces guides et ceux liés ci-dessus sont rangés sous « toutes versions » mais ne démontrent pas la compatibilité avec chaque version historique ou modèle. Vérifier les notes et les sauvegardes avant migration.

## Sources officielles

- [Guide d'installation](https://docs.opnsense.org/manual/install.html)
- [Notes de versions](https://docs.opnsense.org/releases.html)

Contrôle des sources : 12 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
