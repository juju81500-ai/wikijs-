# Google Cloud

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-google-cloud-platform.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Google Cloud n’a pas de version globale de plateforme. La dernière version de Google Cloud CLI repérée dans les notes officielles est [596.0.2](https://cloud.google.com/sdk/docs/release-notes#59602_2026-12-23) (2026-12-23) ; les versions des services évoluent indépendamment.

[Guide officiel d’installation ou de téléchargement](https://cloud.google.com/sdk/docs/install) · [Historique, versions ou compatibilité](https://cloud.google.com/sdk/docs/release-notes).
- [Conteneurs Google Cloud CLI](https://cloud.google.com/sdk/docs/downloads-docker)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Créer un projet Google Cloud ; installer la Google Cloud CLI sur une plateforme indiquée, initialiser gcloud, choisir projet et compte, puis activer uniquement les API nécessaires.

Docker : image de la CLI documentée par Google ; elle n’installe pas le cloud en local.

**Points de vigilance.** Le service cloud ne possède pas de version unique : les notes ci-dessus concernent le SDK/CLI. Vérifier l’authentification, les quotas et les coûts.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous concernent les services Google Cloud, pas une version précise de la CLI ni un OS hôte. Aucune fiche complète dédiée Google Cloud identifiée dans le pack ; vérifier les compatibilités des services et images sélectionnés.
- [Compte, organisation sécurisée et budgets](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-compte-organisation-budgets.md)
- [VPC et pare-feu](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-vpc-firewall.md)
- [VM Linux et Windows avec accès par clé](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-vm-linux-windows-cles.md)
- [Stockage objet chiffré](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-stockage-objet-chiffre.md)
- [Sauvegardes et snapshots](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-sauvegardes-snapshots.md)
- [Journalisation et audit](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-journalisation-audit.md)
- [Supervision et alertes](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-supervision-alertes.md)
- [Maîtrise des coûts](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-couts.md)
- [Nettoyage et retour arrière](../../01-fiches-simples/transverses/cloud-saas/gcp/fiche-simple-cloud-gcp-nettoyage-retour-arriere.md)
