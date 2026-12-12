# Centreon

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-centreon.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 22.04, 22.10, 23.04, 23.10 et 24.04 dans les dépôts archivés ; Centreon Web 26.10.2 dans les notes associées.

- [Historique, versions ou notes de l'éditeur](https://docs.centreon.com/docs/upgrade/archived-repos/).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Choisir la version et l'OS compatibles, installer un serveur central selon le guide correspondant, puis configurer collecte et supervision.

- [Guide ou portail officiel](https://docs.centreon.com/docs/25.10/category/installation-of-a-central-server/).
- [Notes Centreon Web 26.10](https://docs.centreon.com/docs/releases/centreon-os/).

**Limites :** Dépôts archivés : 22.04, 22.10, 23.04, 23.10 et 24.04 ; les versions antérieures à 22.04 ne sont pas proposées dans ces dépôts. Docker non vérifié ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Centreon](../../02-fiches-completes/debian/13/installation-deploiement/48-deploiement-centreon-26-10-debian-13.md).
- [préparer le serveur Centreon](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-preparer.md).
- [télécharger et contrôler le script officiel](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-script.md).
- [installer le Central avec TLS](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-installer-central.md).
- [terminer l'assistant Web](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-assistant-web.md).
- [initialiser la supervision](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-initialiser-supervision.md).
- [vérifier les services](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-verifier-services.md).
- [sécuriser et exploiter Centreon](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-securiser-exploiter.md).

- [Ajouter un hôte pilote — Debian 13](../../01-fiches-simples/debian/13/vie-du-logiciel/centreon/fiche-simple-vm-debian-13-centreon-ajouter-hote-pilote.md).

**Portée :** la procédure complète vise **Centreon 26.10 sur Debian 13**, pas les branches archivées 22.x–24.x. La [procédure officielle 26.10 par paquets](https://docs.centreon.com/docs/installation/installation-of-a-central-server/using-packages/) propose Debian 13 et distingue aussi les variantes Enterprise Linux 9 et 10 ; sélectionner l'onglet adapté. Ne pas transposer les dépôts ni les dépendances entre branches. Docker et autres couples non vérifiés ; installations non testées.
