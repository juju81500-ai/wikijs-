# TSSR — Installer GLPI sur Windows : PowerShell

- **Environnement** : VM Windows Server, IIS et GLPI 11, laboratoire isolé
- **Catégorie** : gestion de parc / GLPI
- **Tags** : `tssr`, `windows-server`, `glpi`, `iis`, `powershell`

## Objectif et variables

Installer GLPI avec une base de test vide. Prérequis déjà préparés : IIS/PHP FastCGI/URL Rewrite, règles IIS de GLPI configurées selon sa documentation, extensions PHP compatibles, MySQL ou MariaDB compatible, base vide et compte SQL dédié, archive officielle vérifiée et décompressée dans `D:\glpi`. Le compte qui lance la console et l'identité IIS doivent avoir les droits nécessaires sur les fichiers.

```powershell
$Glpi = "D:\glpi"
$Php = "C:\PHP\php.exe"
$Site = "GLPI-Lab"
$Base = "glpi_lab"
$CompteSql = "glpi_user"
$HoteSql = "localhost"
```
👉 Explication : adapter les chemins, la version de PHP et les valeurs au laboratoire ; ne jamais écrire le mot de passe SQL dans le script.

## Étapes

```powershell
Import-Module WebAdministration
New-Website -Name $Site -PhysicalPath "$Glpi\public" -IPAddress "127.0.0.1" -Port 8088
& $Php "$Glpi\bin\console" glpi:system:check_requirements
```
👉 Explication : le site HTTP est limité à la boucle locale. Corriger tous les prérequis bloquants avant de poursuivre ; vérifier les ACL et le traitement PHP.

```powershell
& $Php "$Glpi\bin\console" db:install --db-host=$HoteSql --db-name=$Base --db-user=$CompteSql --db-password
```
👉 Explication : saisir le mot de passe à l'invite et suivre les confirmations ; ne pas forcer une installation sur une base non vide. Vérifier le code de sortie et les droits des fichiers créés.

## Validation et retour arrière

Sur la VM, vérifier `http://127.0.0.1:8088/`, les avertissements GLPI et les journaux IIS. Remplacer les identifiants par défaut avant usage. Pour un accès réseau, prévoir HTTPS, filtrage, sauvegardes et tâches automatiques. Désactiver le site avant tout retrait planifié.

## Références

- [GLPI — Prérequis et configuration IIS](https://glpi-install.readthedocs.io/en/latest/prerequisites.html)
- [GLPI — Installation en ligne de commande](https://glpi-install.readthedocs.io/en/latest/command-line.html)
