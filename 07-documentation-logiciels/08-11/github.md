# GitHub

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/09-automatisation-deploiement-et-iac/fiche-logiciel-github.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

La dernière publication vérifiée de GitHub Enterprise Server est [3.23.0](https://docs.github.com/en/enterprise-server@3.23/admin/release-notes) (2026-12-15). GitHub.com est un service à mises à jour continues sans numéro de version global public ; ses cycles sont distincts de ceux de GitHub Enterprise Server.

[Guide officiel d’installation ou de téléchargement](https://docs.github.com/en/enterprise-server/admin/installation) · [Historique, versions ou compatibilité](https://docs.github.com/en/enterprise-server/admin/release-notes).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

GitHub.com est un service hébergé : créer une organisation et gérer les accès, sans installation locale du service. GitHub Enterprise Server est une appliance distincte à installer sur une plateforme de virtualisation compatible.

Docker : aucune installation du service GitHub.com, qui est hébergé ; les appliances Enterprise Server ont leurs plateformes propres.

**Points de vigilance.** Vérifier le contrat et le cycle de support de la version Enterprise Server ; ne pas assimiler le client Git, la CLI ou Actions Runner au service lui-même. Pas de procédure Docker du service SaaS identifiée ici.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- Les fiches simples ci-dessous concernent GitHub.com : elles ne constituent pas une installation GitHub Enterprise Server 3.23 ni un guide pour une ancienne appliance. Aucune fiche complète dédiée GitHub identifiée dans le pack.
- [Actions Secrets](../../01-fiches-simples/transverses/cloud-saas/github/fiche-simple-github-actions-secrets.md)
- [Cles SSH](../../01-fiches-simples/transverses/cloud-saas/github/fiche-simple-github-cles-ssh.md)
- [Compte](../../01-fiches-simples/transverses/cloud-saas/github/fiche-simple-github-compte.md)
