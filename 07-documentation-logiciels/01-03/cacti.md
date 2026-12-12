# Cacti

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-cacti.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : 1.2.31 et 1.2.30.

- [Historique, versions ou notes de l'éditeur](https://github.com/Cacti/cacti/releases).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sous Linux, préparer serveur web, PHP, base et outil de collecte, déployer la release, initialiser puis vérifier le poller.

- [Guide ou portail officiel](https://docs.cacti.net/).
- [Instructions générales](https://docs.cacti.net/General-Installing-Instructions.md) : base, configuration PHP et ordonnanceur sur systèmes compatibles.
- [Installation Windows](https://docs.cacti.net/Installing-Under-Windows.md) : serveur web, PHP, base et tâche de collecte ; vérifier la compatibilité des composants pour la version choisie.

**Limites :** Docker non confirmé ici ; les versions des dépendances sont propres à chaque branche.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide Cacti](../../02-fiches-completes/debian/12/installation-deploiement/51-deploiement-cacti-1-2-31-debian-12.md).
- [cadrer et préparer le déploiement](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-cadrer.md).
- [installer les dépendances](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-installer-dependances.md).
- [installer Cacti depuis la release officielle](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-installer-cacti.md).
- [créer la base et la credential applicative](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-base-et-credential.md).
- [finaliser l'interface et la collecte](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-finaliser-collecte.md).
- [vérifier le déploiement](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-verifier.md).
- [sécuriser et exploiter](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-securiser-exploiter.md).

- [Vérifier le poller — Debian 12](../../01-fiches-simples/debian/12/vie-du-logiciel/cacti/fiche-simple-vm-debian-12-cacti-verifier-poller.md).

**Portée :** le guide complet vise Cacti **1.2.31 sur Debian 12** ; les simples visent Debian 12. Les repères 1.2.30/1.2.31 ne valident pas d'autres couples OS/PHP/base ni les anciennes installations. Le guide général Cacti a renvoyé HTTP 403 lors de ce contrôle. Commandes et installations non testées.
