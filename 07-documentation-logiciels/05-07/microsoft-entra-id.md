# Microsoft Entra ID

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-microsoft-entra-id.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Entra ID est un service cloud à mises à jour continues : Microsoft ne publie pas de numéro de version unique du service à installer. Le suivi public est constitué d'annonces mensuelles, consultées le 2026-12-27 (page mise à jour le 2026-12-03). Entra Connect Sync et Cloud Sync ont leurs propres versions et prérequis ; ne pas les confondre avec la version du service. [Nouveautés et annonces Microsoft Entra](https://learn.microsoft.com/en-us/entra/fundamentals/whats-new).

Microsoft indique que [Azure AD Connect V1 est retiré et non pris en charge depuis le 31 août 2022](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect). Évaluer Connect V2 ou Cloud Sync selon le besoin et vérifier les prérequis de la version choisie ; les fiches du pack ne valident pas toutes les configurations hybrides.

## Installation et mise en service

Activer et administrer le locataire dans le portail ; pour la synchronisation hybride, suivre le guide Entra Connect et ses prérequis Windows. Prévoir des comptes d'accès d'urgence et tester l'accès conditionnel.

## Limites et précautions

Ne pas assimiler Entra ID à un contrôleur de domaine local. Installation Docker du service non applicable ; licences et fonctionnalités dépendent de l'offre.

## Procédures du pack liées depuis la fiche

Les fiches suivantes portent sur le service cloud et la synchronisation hybride ; ce ne sont pas des guides d'installation d'un serveur Entra ID local. Aucune installation ni synchronisation n'a été testée ici.

- [prérequis et limites](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-prerequis-limites.md)
- [comptes d’urgence](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-comptes-urgence.md)
- [architecture Entra Connect](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-connect-architecture.md)
- [mode staging Entra Connect](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-connect-staging.md)
- [surveillance Entra Connect](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-connect-health.md)
- [retour arrière Entra Connect](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-connect-retour-arriere.md)
- [MFA](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-mfa-activer.md)
- [accès conditionnel en report-only](../../01-fiches-simples/transverses/cloud-saas/entra-id/fiche-simple-cloud-entra-id-acces-conditionnel-report-only.md)

## Sources officielles

- [Présentation](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra)
- [Entra Connect](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/whatis-azure-ad-connect)
