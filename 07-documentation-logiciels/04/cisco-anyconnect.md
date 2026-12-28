# Cisco AnyConnect / Secure Client

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-cisco-anyconnect.md) · [Index](readme.md)

## Périmètre

Client VPN et modules de sécurité : aligner client, passerelle, profil et licences.

## Versions et historique

Cisco recommande désormais **Secure Client 5.1.22.661** ; la série 5.0 n’est plus maintenue et la version 5.1 citée précédemment sans correctif est dépassée : [notes de version officielles](https://www.cisco.com/c/en/us/td/docs/security/vpn_client/anyconnect/Cisco-Secure-Client-5/release/notes/release-notes-cisco-secure-client-5-1.html). Les téléchargements requièrent un compte Cisco.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Windows, macOS et Linux : sélectionner dans le guide 5.1 le paquet et la méthode de déploiement compatibles ; déploiement possible via passerelle ou outil de gestion selon le contexte. Docker : aucune méthode de poste identifiée.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé des clients VPN](../../02-fiches-completes/transverses/multi-os/installation-deploiement/clients-vpn-anyconnect-forticlient-globalprotect.md) : Windows, macOS et Linux selon produit ; versions non fixées. La fiche ne démontre pas la compatibilité entre AnyConnect 4.x, Secure Client 5.1 et une passerelle donnée.

## Sources officielles

- [Déploiement Secure Client 5.1](https://www.cisco.com/c/en/us/td/docs/security/vpn_client/anyconnect/Cisco-Secure-Client-5/admin/guide/b-cisco-secure-client-admin-guide-5-1/deploy-anyconnect.html)
- [Notes Secure Client 5.0](https://www.cisco.com/c/en/us/td/docs/security/vpn_client/anyconnect/Cisco-Secure-Client-5/release/notes/release-notes-cisco-secure-client-5-0.html) : les téléchargements nécessitent un compte Cisco.

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
