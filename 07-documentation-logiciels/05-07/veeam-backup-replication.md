# Veeam Backup & Replication

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-veeam-backup-replication.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

La version courante publiée de Veeam Backup & Replication est 13.2.0.193 (2026-12-01), branche 13.2 ; elle dépasse les générations 5 à 13 précédemment recensées. Les prérequis et chemins de mise à niveau varient selon la version et le composant installé. [Téléchargements et versions courantes Veeam](https://www.veeam.com/products/downloads/latest-version.html).

## Installation et mise en service

Vérifier la matrice serveur, base de données et composants, puis suivre le programme d'installation officiel et configurer dépôt et infrastructure protégée.

## Limites et précautions

Ne pas confondre systèmes protégés et systèmes compatibles pour le serveur de sauvegarde. Licence, dépendances et version conditionnent le déploiement ; Docker non vérifié ici.

## Procédures du pack liées depuis la fiche

- [Fiche simple — job Hyper-V pilote avec Veeam sur Windows Server 2022](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/hyper-v/fiche-simple-vm-windows-server-2022-veeam-job-hyper-v-pilote.md) ; confirmer build et rôles compatibles avec la matrice éditeur. Installation et restauration non testées.
- [guide Veeam 13](../../02-fiches-completes/windows/server-2022/installation-deploiement/58-deploiement-veeam-backup-replication-13-windows-server-2022.md)
- [dimensionner l'infrastructure](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-dimensionner-infrastructure.md)
- [installer le serveur de sauvegarde](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-installer-serveur-sauvegarde.md)
- [ajouter un dépôt de sauvegarde](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-ajouter-depot-sauvegarde.md)
- [créer le job Hyper-V pilote](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-creer-job-hyperv-pilote.md)
- [recette obligatoire](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-recette-obligatoire.md)
- [exploitation et reprise](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/veeam/fiche-simple-vm-windows-server-2022-veeam-exploitation-reprise.md)

## Sources officielles

- [Historique des builds](https://www.veeam.com/kb2680)
- [Chemins de mise à niveau](https://www.veeam.com/kb2053)
- [Prérequis](https://helpcenter.veeam.com/docs/backup/vsphere/system_requirements.html)
- [Installation](https://helpcenter.veeam.com/docs/backup/vsphere/install_vbr.html)
