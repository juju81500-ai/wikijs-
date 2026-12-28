# Google Workspace

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/12-messagerie-et-collaboratif/fiche-logiciel-google-workspace.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : Google Workspace est un service SaaS dont les applications évoluent côté fournisseur ; aucun numéro de version serveur installable par le client n’est publié. Le suivi public pertinent est le [journal officiel des mises à jour Workspace](https://workspaceupdates.googleblog.com/) ; contrôle daté, version serveur sans objet.

Le service n’ayant pas de version publique installable, vérifier les informations de service et de cycle de vie auprès de Google au moment du déploiement.

## Installation et exploitation

Configurer le domaine et les comptes dans la console d’administration. Les applications clientes ou connecteurs ont leurs propres prérequis ; Docker serveur non applicable dans ce cadre.

Vérifier propriété du domaine, DNS, MFA, conservation et export avant migration.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche complète Google Workspace — administration initiale, SSO et messagerie SaaS](../../02-fiches-completes/transverses/cloud-saas/installation-deploiement/google-workspace-administration-initiale-sso-messagerie.md).

- [prérequis et limites](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-prerequis-limites.md)
- [vérifier le domaine](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-verifier-domaine.md)
- [activer le MFA](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-activer-mfa.md)
- [configurer SPF, DKIM et DMARC](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-configurer-spf-dkim-dmarc.md)
- [définir la rétention](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-definir-retention.md)
- [valider la recette](../../01-fiches-simples/transverses/cloud-saas/google-workspace/fiche-simple-cloud-google-workspace-valider-recette.md)

## Sources officielles

- [Aide administrateur](https://support.google.com/a/)
- [Démarrer Google Workspace](https://support.google.com/a/answer/6365252)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
