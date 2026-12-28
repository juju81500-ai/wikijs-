# Exchange Online

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-exchange-online.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : Exchange Online est un service Microsoft 365 mis à jour côté fournisseur, sans version serveur publique à installer chez le client. La référence de version est donc sans objet ; suivre la [documentation](https://learn.microsoft.com/en-us/exchange/exchange-online) et la [description du service](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-service-description).

Le service n’ayant pas de version publique installable, vérifier les informations de service et de cycle de vie auprès de Microsoft au moment du déploiement.

## Installation et exploitation

Provisionner le service et les licences dans le tenant Microsoft 365 puis configurer domaines et utilisateurs ; pas d’installation serveur locale ni Docker à déduire.

Contrôler DNS, authentification multifacteur, licences, conformité et sauvegarde des données.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète comparative Exchange Server / Exchange Online — serveur local et SaaS](../../02-fiches-completes/transverses/multi-os/installation-deploiement/exchange-server-et-exchange-online-deux-chemins-deploiement.md).

- [prérequis et limites](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-prerequis-limites.md)
- [vérifier le domaine](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-verifier-domaine.md)
- [activer le MFA](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-activer-mfa.md)
- [configurer SPF, DKIM et DMARC](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-configurer-spf-dkim-dmarc.md)
- [définir la rétention](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-definir-retention.md)
- [valider la recette](../../01-fiches-simples/transverses/cloud-saas/exchange-online/fiche-simple-cloud-exchange-online-valider-recette.md)

## Sources officielles

- [Documentation Exchange Online](https://learn.microsoft.com/en-us/exchange/exchange-online)
- [Description du service](https://learn.microsoft.com/en-us/office365/servicedescriptions/exchange-online-service-description/exchange-online-service-description)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
