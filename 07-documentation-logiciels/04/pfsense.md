# pfSense

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-pfsense.md) · [Index](readme.md)

## Périmètre

Pare-feu Netgate : distinguer pfSense CE et Plus ainsi que leur support respectif.

## Versions et historique

Dernières versions publiées indiquées par Netgate : **pfSense CE 2.9.2** et **pfSense Plus 26.07.2**. Les références CE 2.7.2, Plus 24.11 et 26.07 sont dépassées. Plus 26.10 apparaît dans la documentation comme version à venir, sans date de publication confirmée (TBD) : ne pas la traiter comme une version GA. [Détails et historique des versions](https://docs.netgate.com/pfsense/en/latest/releases/versions.html).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Machine physique ou virtuelle : choisir l'image officielle et suivre le guide Netgate ; sauvegarder la configuration et conserver un accès console. Docker : non identifié.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [guide](../../02-fiches-completes/pfsense/toutes-versions/installation-deploiement/70-deploiement-pfsense-ce-2-9-0-proxmox-lab.md)
- [fiche de validation](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/administration-systeme/fiche-simple-pfsense-ce-2-9-0-valider-flux-lab.md)
- [périmètre, prérequis et réseau](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-perimetre-prerequis-reseau.md)
- [télécharger et vérifier l'image CE](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-telecharger-verifier-image.md)
- [créer la VM de pare-feu](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-creer-vm-pare-feu.md)
- [installer pfSense CE](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-installer-pfsense-ce.md)
- [accéder au GUI et sécuriser les premiers réglages](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-acces-gui-premiers-reglages.md)
- [définir et tester les règles du laboratoire](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-regles-lab-tester.md)
- [sauvegarder et éprouver la restauration](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-sauvegarder-restaurer.md)
- [exploitation et limites](../../01-fiches-simples/pfsense/toutes-versions/vie-du-systeme/fiches-par-theme/deploiement-ce-lab/fiche-simple-vm-proxmox-pfsense-ce-deploiement-exploitation-limites.md)

## Compatibilité des fiches

Le guide complet et les étapes liées ci-dessus ciblent **pfSense CE 2.9.0 en VM Proxmox de laboratoire**, et non Plus 26.07.2 ni tous les modèles. Pour CE 2.9.2 / Plus 26.07.2, consulter les [notes Netgate précises](https://docs.netgate.com/pfsense/en/latest/releases/26-07-2_2-9-2.html) et le chemin de mise à niveau ; ne pas transposer les étapes sans vérification.

## Sources officielles

- [Installation Netgate](https://docs.netgate.com/pfsense/en/latest/install/index.html)
- [Notes de versions](https://docs.netgate.com/pfsense/en/latest/releases/index.html)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
