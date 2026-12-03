# TSSR — Installer et configurer WSUS : mixte

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine, laboratoire
- **Catégorie** : mises à jour / WSUS
- **Tags** : `tssr`, `windows-server`, `wsus`, `mixte`

## Objectif et variables

Installer WSUS avec WID et contenu local `D:\WSUS` sur `WSUS01`, puis configurer la synchronisation graphiquement. Adapter volume, produits et proxy. WSUS est déprécié : vérifier sa prise en charge et les alternatives.

## Étapes

1. **PowerShell administrateur** :

   ```powershell
   $Contenu = "D:\WSUS"
   New-Item -ItemType Directory -Path $Contenu
   Install-WindowsFeature -Name UpdateServices -IncludeManagementTools
   & "$env:ProgramFiles\Update Services\Tools\wsusutil.exe" postinstall "CONTENT_DIR=$Contenu"
   ```
   👉 Explication : vérifier chaque résultat et `$LASTEXITCODE` après `wsusutil`; ne pas poursuivre en cas d'échec.

2. **Graphique** : **Gestionnaire de serveur → Outils → Windows Server Update Services**. Dans l'assistant, choisir Microsoft Update et le proxy éventuel, puis attendre la fin de la connexion initiale.
3. Sélectionner langues, produits et classifications nécessaires ; choisir une synchronisation manuelle et la lancer.
4. Créer un groupe de clients de test et configurer leur GPO selon la documentation. Pour la production, configurer TLS et ne pas approuver toutes les mises à jour automatiquement.

## Validation et retour arrière

Vérifier la synchronisation, les journaux et la remontée d'un client de test. Retirer sa GPO avant un retrait WSUS planifié ; conserver données et base jusqu'à validation de la procédure.

## Références

- [Microsoft — Installer le rôle WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/1-install-the-wsus-server-role)
- [Microsoft — Configurer WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus)
