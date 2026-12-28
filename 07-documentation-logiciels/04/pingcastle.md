# PingCastle

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-pingcastle.md) · [Index](readme.md)

## Périmètre

Évaluation de posture Active Directory ; protéger les rapports qui décrivent l'annuaire et limiter la collecte au domaine autorisé.

## Versions et historique

La dernière publication est **PingCastle 4.1.3** (15 décembre 2026), qui remplace 4.1.2.0 ; la référence 3.5.0.37 appartient à une ancienne version/édition : [publication officielle 4.1.3](https://github.com/netwrix/pingcastle/releases/tag/4.1.3). Vérifier les droits et prérequis selon l’édition.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Suivre les instructions et prérequis Windows/.NET de l'éditeur pour la version obtenue ; choisir un compte et une fenêtre autorisés. Docker : méthode officielle non identifiée.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Fiche simple : PingCastle 3.x, Windows Server 2022, PowerShell 5.1](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-pingcastle.md), numéro exact à relever.
- [Guide complet partagé PingCastle / BloodHound](../../02-fiches-completes/transverses/multi-os/installation-deploiement/audit-ad-pingcastle-bloodhound.md) : PingCastle sous Windows, version non fixée. Vérifier les prérequis de l'archive pour les anciennes versions.
- Le [guide officiel PingCastle 3.5](https://docs.netwrix.com/docs/pingcastlecommunity/3_5) indique que cette version embarque le runtime .NET ; ne pas transposer sans vérification les prérequis des versions antérieures ou de l'édition Pro.

## Sources officielles

- [Publications Netwrix PingCastle](https://github.com/netwrix/pingcastle/releases)

- [Guide PingCastle Standard et Basic 3.5](https://docs.netwrix.com/docs/pingcastlecommunity/3_5)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
