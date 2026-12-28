# GlobalProtect

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-globalprotect.md) · [Index](readme.md)

## Périmètre

Client d'accès distant Palo Alto Networks ; vérifier compatibilité avec portail, passerelle et authentification.

## Versions et historique

La dernière branche GlobalProtect publiquement documentée reste **6.3** ; 6.2, 6.1 et 6.0 sont des branches précédentes, et 6.3 ne désigne pas PAN-OS. La référence exacte du correctif/build est non confirmée par la page de documentation : vérifier le build offert pour le système et la passerelle dans les [notes GlobalProtect 6.3](https://docs.paloaltonetworks.com/globalprotect/6-3/globalprotect-app-release-notes/features-introduced-in-gp-app-63).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Choisir le guide client de la version et le paquet système approprié ; distribuer profils et certificats par la méthode de gestion retenue. Aucun client Docker générique identifié.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

Voir les fiches complémentaires ci-dessous.

## Fiches et compatibilité

- [Guide complet partagé des clients VPN](../../02-fiches-completes/transverses/multi-os/installation-deploiement/clients-vpn-anyconnect-forticlient-globalprotect.md) : OS et versions selon produit, non fixés. Vérifier séparément la version de l'application, de PAN-OS et du système client.

## Sources officielles

- [Nouveautés du client 6.3](https://docs.paloaltonetworks.com/globalprotect/6-3/globalprotect-app-release-notes/features-introduced-in-gp-app-63)

- [Documentation GlobalProtect](https://docs.paloaltonetworks.com/globalprotect)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
