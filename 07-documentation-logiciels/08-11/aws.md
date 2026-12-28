# Amazon Web Services

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-aws.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

AWS n’a pas de numéro de version global : les services évoluent indépendamment. Pour AWS CLI, l’historique officiel de la branche v2 indique [2.44.8](https://github.com/aws/aws-cli/blob/v2/CHANGELOG.rst) comme dernière version stable vérifiée ; les préversions ne sont pas à confondre avec celle-ci. CLI v1 et v2 ont des cycles distincts.

[Guide officiel d’installation ou de téléchargement](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) · [Historique, versions ou compatibilité](https://docs.aws.amazon.com/cli/latest/userguide/cliv2-migration.html).
- [Image officielle AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.html)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

AWS est un service cloud : ouvrir un compte et appliquer les droits minimaux. Pour l’administration locale, installer AWS CLI v2 sur Linux, macOS ou Windows suivant le guide, puis configurer une identité et une région.

Docker : AWS documente aussi une image de la CLI ; celle-ci n’installe pas AWS en local.

**Points de vigilance.** Le numéro de la CLI n’est pas une version globale d’AWS. Les comptes, services et agents ont des cycles propres ; v1 et v2 ont des différences de migration.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous concernent les services AWS et leur configuration, non l'installation d'une version précise d'AWS CLI ni un OS hôte particulier. Aucune fiche complète dédiée AWS identifiée dans le pack ; les scénarios anciens et actuels restent à valider avec les guides du service concerné.
- [Compte, organisation sécurisée et budgets](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-compte-organisation-budgets.md)
- [VPC et pare-feu](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-vpc-firewall.md)
- [VM Linux et Windows avec accès par clé](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-vm-linux-windows-cles.md)
- [Stockage objet chiffré](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-stockage-objet-chiffre.md)
- [Sauvegardes et snapshots](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-sauvegardes-snapshots.md)
- [Journalisation et audit](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-journalisation-audit.md)
- [Supervision et alertes](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-supervision-alertes.md)
- [Maîtrise des coûts](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-couts.md)
- [Nettoyage et retour arrière](../../01-fiches-simples/transverses/cloud-saas/aws/fiche-simple-cloud-aws-nettoyage-retour-arriere.md)
