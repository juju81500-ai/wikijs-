# Observium

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/02-supervision-metrologie-logs-et-observabilite/fiche-logiciel-observium.md) · [Index](readme.md)

## Versions et historique

Repères vérifiés : Aucun numéro historique n'a pu être confirmé dans les sources consultées ; consulter l'historique officiel.

- [Historique, versions ou notes de l'éditeur](https://docs.observium.org/changelog/).

L'archive est le point d'entrée pour les autres versions ; cette liste n'est ni exhaustive ni une indication de support. Vérifier la compatibilité des composants et le chemin de mise à jour dans la documentation de la version cible.

## Installation et exploitation

Sous Debian, préparer dépendances et base, déployer l'édition choisie, configurer découverte et collecte, puis tester un hôte SNMP.

- [Guide ou portail officiel](https://docs.observium.org/install_debian/).

**Limites :** Les éditions Community et sous abonnement n'ont pas la même distribution ; Docker et Windows serveur non vérifiés ici.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [guide](../../02-fiches-completes/debian/13/installation-deploiement/69-deploiement-observium-community-debian-13.md).
- [fiche pilote SNMPv3](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-ajouter-hote-snmpv3.md).
- [cadrer et dimensionner Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-cadrer.md).
- [installer les dépendances Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-dependances.md).
- [récupérer l'archive Observium Community](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-archive.md).
- [préparer MariaDB et config.php Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-mariadb-config.md).
- [configurer Apache HTTPS pour Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-apache-https.md).
- [créer l'utilisateur et ajouter un équipement Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-utilisateur-equipement.md).
- [configurer découverte, poller et cron Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-decouverte-cron.md).
- [sauvegarder et sécuriser Observium](../../01-fiches-simples/debian/13/vie-du-logiciel/observium/fiche-simple-vm-debian-13-observium-sauvegarde-securite.md).

**Portée :** guide complet et fiches simples pour **Observium Community sur Debian 13**, sans version applicative fixée. Le [guide éditeur Debian/Ubuntu](https://docs.observium.org/install_debian/) indique Debian 11, 12, 13 et Ubuntu 20.04, 22.04, 24.04, 26.04 pour son guide actuel ; cela ne démontre pas la compatibilité des anciennes releases d'Observium avec chaque OS. Choisir la branche et contrôler ses dépendances ; Docker non confirmé, installations non testées.
