# TSSR — Installer GLPI sur Windows : mixte

- **Environnement** : VM Windows Server, IIS et GLPI 11, laboratoire isolé
- **Catégorie** : gestion de parc / GLPI
- **Tags** : `tssr`, `windows-server`, `glpi`, `iis`, `mixte`

## Objectif et variables

Installer GLPI depuis une archive officielle vérifiée et décompressée dans `D:\glpi`. Prérequis préparés : IIS/PHP FastCGI/URL Rewrite, règles IIS GLPI, extensions PHP compatibles, base MySQL ou MariaDB vide `glpi_lab` et compte SQL dédié `glpi_user`. Adapter les chemins, versions et ACL ; le site de test est limité à la boucle locale.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Glpi = "D:\glpi"
   $Php = "C:\PHP\php.exe"
   Import-Module WebAdministration
   New-Website -Name "GLPI-Lab" -PhysicalPath "$Glpi\public" -IPAddress "127.0.0.1" -Port 8088
   & $Php "$Glpi\bin\console" glpi:system:check_requirements
   ```
   👉 Explication : adapter les chemins et corriger les prérequis bloquants. Vérifier les droits IIS et la réécriture configurée selon la documentation officielle.

2. **Graphique** : dans **Gestionnaire IIS → Sites → GLPI-Lab**, vérifier le chemin `public`, la liaison locale et le traitement PHP.
3. Depuis la VM, ouvrir `http://127.0.0.1:8088/` et terminer l'assistant avec `glpi_lab` et le compte SQL dédié ; saisir son mot de passe sans l'enregistrer dans la fiche.
4. Remplacer les identifiants GLPI par défaut et vérifier les avertissements.

## Validation et retour arrière

Vérifier l'accès local et les journaux IIS. Avant un accès réseau, prévoir HTTPS, filtrage, sauvegardes et tâches automatiques. Désactiver le site avant tout retrait planifié.

## Références

- [GLPI — Prérequis et configuration IIS](https://glpi-install.readthedocs.io/en/latest/prerequisites.html)
- [GLPI — Installation](https://glpi-install.readthedocs.io/en/latest/install/index.html)
