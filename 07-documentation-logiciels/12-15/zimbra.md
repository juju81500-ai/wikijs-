# Zimbra Collaboration

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-zimbra.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : le portail officiel indique Zimbra Daffodil 10 Network Edition et la note de version la plus récente est [10.1.23](https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23). La référence 10.1.22 est dépassée ; vérifier l’édition et les prérequis associés à cette version.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier l’édition et le cycle de vie avant intervention.

## Installation et exploitation

Linux : suivre le guide single-server de la version retenue, ses prérequis et la matrice OS ; téléchargement et licence selon édition. Docker : méthode non vérifiée.

Le [guide mono-serveur Daffodil](https://zimbra.github.io/documentation/zimbra-10/single-server-install.html) s'applique à 10.0 et 10.1.0 et précise qu'une licence est requise ; 10.1 change le service de licence et l'installateur. Ne pas supposer que ce guide couvre la mise à jour 10.1.23 ou les anciennes éditions.

Prévoir DNS, certificats, stockage et sauvegarde cohérente des boîtes et annuaires.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète comparative multi-produits : Zimbra / BlueMind / BleuKango](../../02-fiches-completes/transverses/multi-os/installation-deploiement/zimbra-bluemind-bleukango-produits-versions-choix-deploiement.md) — cadrage seulement ; choisir le guide Zimbra et l'OS de la version cible. La réserve de cette fiche sur l'identité de BleuKango est dépassée.

Aucune procédure locale liée depuis la fiche produit au moment de cette revue.

## Sources officielles

- [Documentation et versions](https://www.zimbra.com/product/documentation/)
- [Installation mono-serveur 10](https://zimbra.github.io/documentation/zimbra-10/single-server-install.html)
- [Téléchargement Network Edition](https://www.zimbra.com/product/download/zimbra-collaboration-network-edition/)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
