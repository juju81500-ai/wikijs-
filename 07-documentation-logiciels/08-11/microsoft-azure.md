# Microsoft Azure

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/10-cloud-public-et-hybride/fiche-logiciel-microsoft-azure.md)

## Versions et documentation


Jalons vérifiés dans les publications officielles : [azure-cli-2.94.1](https://github.com/Azure/azure-cli/releases/tag/azure-cli-2.94.1) (2026-12-07), [azure-cli-2.51.0](https://github.com/Azure/azure-cli/releases/tag/azure-cli-2.51.0) (2023-08-01), [azure-cli-2.17.0](https://github.com/Azure/azure-cli/releases/tag/azure-cli-2.17.0) (2020-12-29).

[Guide officiel d’installation ou de téléchargement](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) · [Historique, versions ou compatibilité](https://learn.microsoft.com/en-us/cli/azure/release-notes-azure-cli).
- [Azure CLI en conteneur](https://learn.microsoft.com/en-us/cli/azure/run-azure-cli-docker)

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Créer une souscription et appliquer des rôles adaptés ; installer Azure CLI sur le poste compatible, se connecter puis sélectionner la souscription avant toute commande.

Docker : image de la CLI documentée par Microsoft ; elle n’installe pas Azure en local.

**Points de vigilance.** La version de la CLI n’est pas une version globale de la plateforme Azure ; quotas, ressources, agents et API ont leurs propres cycles.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous concernent les services Azure, non une version précise d'Azure CLI ni un OS hôte. Aucune fiche complète dédiée Azure identifiée dans le pack ; vérifier séparément versions et prérequis des services utilisés.
- [Compte, organisation sécurisée et budgets](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-compte-organisation-budgets.md)
- [VNet et pare-feu](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-vpc-firewall.md)
- [VM Linux et Windows avec accès par clé](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-vm-linux-windows-cles.md)
- [Stockage objet chiffré](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-stockage-objet-chiffre.md)
- [Sauvegardes et snapshots](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-sauvegardes-snapshots.md)
- [Journalisation et audit](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-journalisation-audit.md)
- [Supervision et alertes](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-supervision-alertes.md)
- [Maîtrise des coûts](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-couts.md)
- [Nettoyage et retour arrière](../../01-fiches-simples/transverses/cloud-saas/azure/fiche-simple-cloud-azure-nettoyage-retour-arriere.md)
