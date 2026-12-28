# Cisco ASA

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-cisco-asa.md) · [Index](readme.md)

## Périmètre

Pare-feu et VPN Cisco ; inventorier modèle, licence et image avant toute opération.

## Versions et historique

**Référence de version non confirmée.** La page de support Cisco est accessible mais ne donne pas publiquement, dans les sources consultées, le dernier correctif ASA applicable à chaque modèle ; le portail de téléchargement dépend du compte et du matériel. La mention de 9.18 ne suffit pas à établir la version courante : confirmer l’image et le chemin de mise à niveau dans les [guides ASA Cisco](https://www.cisco.com/c/en/us/support/security/adaptive-security-appliance-asa-software/products-installation-and-configuration-guides-list.html) avant intervention.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Appliance : utiliser le guide de la version et du matériel, sauvegarder configuration et accès de secours. Les variantes virtuelles ont leurs propres guides ; aucune installation Docker générique n'est déduite.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé de durcissement des pare-feu](../../02-fiches-completes/transverses/multi-os/installation-deploiement/appliances-pare-feu-forti-pan-cisco-stormshield.md) : ASA physique ou virtuel, version non précisée ; vérifier modèle et chemin de mise à niveau dans les guides Cisco.

## Sources officielles

- [Guides ASA](https://www.cisco.com/c/en/us/support/security/adaptive-security-appliance-asa-software/products-installation-and-configuration-guides-list.html) — accès non confirmé lors du contrôle automatisé (HTTP Error 403: Forbidden)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
