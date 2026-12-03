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
& {
    $Glpi = "D:\glpi"
    $Php = "C:\PHP\php.exe"
    $Site = "GLPI-Lab"

    Import-Module WebAdministration -ErrorAction Stop
    New-Website -Name $Site -PhysicalPath "$Glpi\public" -IPAddress "127.0.0.1" -Port 8088 -ErrorAction Stop
    & $Php "$Glpi\bin\console" glpi:system:check_requirements
    if ($LASTEXITCODE -ne 0) { throw "Contrôle des prérequis GLPI en échec ; lire les détails." }
}
```
👉 Explication : le site HTTP est limité à la boucle locale. Corriger tous les prérequis bloquants avant de poursuivre ; vérifier les ACL et le traitement PHP.

```powershell
$Glpi = "D:\glpi"
$Php = "C:\PHP\php.exe"
$Base = "glpi_lab"
$CompteSql = "glpi_user"
$HoteSql = "localhost"
& $Php "$Glpi\bin\console" db:install --db-host=$HoteSql --db-name=$Base --db-user=$CompteSql --db-password
if ($LASTEXITCODE -ne 0) { throw "Installation de la base en échec ; lire les détails." }
```
👉 Explication : saisir le mot de passe à l'invite et suivre les confirmations ; ne pas forcer une installation sur une base non vide. Vérifier le code de sortie et les droits des fichiers créés.

## Validation et retour arrière

Sur la VM, copier séparément ce contrôle :

```powershell
& {
    $Glpi = "D:\glpi"
    $Php = "C:\PHP\php.exe"
    $Site = "GLPI-Lab"
    $Url = "http://127.0.0.1:8088/"

    Import-Module WebAdministration -ErrorAction Stop
    Get-Website -Name $Site -ErrorAction Stop | Format-List Name, State, PhysicalPath, Bindings
    & $Php "$Glpi\bin\console" glpi:system:check_requirements
    if ($LASTEXITCODE -ne 0) { throw "Contrôle des prérequis GLPI en échec ; lire les détails." }
    $Reponse = Invoke-WebRequest -Uri $Url -UseBasicParsing -ErrorAction Stop
    Write-Host "Réponse HTTP : $($Reponse.StatusCode). Vérifier l'installation et la connexion dans le navigateur."
}
```

Vérifier aussi les avertissements GLPI et les journaux IIS. Une réponse HTTP ne garantit pas que la base et la connexion utilisateur fonctionnent. Remplacer les identifiants par défaut avant usage. Pour un accès réseau, prévoir HTTPS, filtrage, sauvegardes et tâches automatiques. Désactiver le site avant tout retrait planifié.

## Références

- [GLPI — Prérequis et configuration IIS](https://glpi-install.readthedocs.io/en/latest/prerequisites.html)
- [GLPI — Installation en ligne de commande](https://glpi-install.readthedocs.io/en/latest/command-line.html)
