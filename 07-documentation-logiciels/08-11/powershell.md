# PowerShell

- **Tags** : `logiciels`, `versions`, `installation`

[Index](README.md) · [Fiche produit existante](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-logiciel-powershell.md)

## Versions et documentation

**Suivi des versions : 2026-12** — contrôle effectué le 2026-12-27.

Dernières versions publiées vérifiées : [PowerShell 7.7.1](https://github.com/PowerShell/PowerShell/releases/tag/v7.7.1) (branche STS) et [7.6.11](https://github.com/PowerShell/PowerShell/releases/tag/v7.6.11) (branche LTS), toutes deux publiées le 2026-12-08. Vérifier la politique de support pour choisir la branche.

[Guide officiel d’installation ou de téléchargement](https://learn.microsoft.com/en-us/powershell/scripting/install/installing-powershell) · [Historique, versions ou compatibilité](https://github.com/PowerShell/PowerShell/releases).

Les versions anciennes peuvent être obsolètes ou vulnérables. Vérifier la disponibilité, les prérequis et le support dans la documentation de la version exacte avant utilisation.

## Installation et mise en service

Choisir le guide d’installation Windows, Linux ou macOS pour PowerShell 7 ; installer le paquet approprié et vérifier pwsh --version. Windows PowerShell 5.1 est une branche différente.

Docker : Microsoft documente [PowerShell dans une image SDK .NET](https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-in-docker). Choisir une étiquette prise en charge puis lancer `pwsh` dans le conteneur ; ce shell ne remplace pas l’installation de l’hôte.

**Points de vigilance.** Tester compatibilité des modules et scripts avant migration. Les versions 5.1 et 7 peuvent coexister et ne partagent pas nécessairement les mêmes modules.

Après installation, contrôler la version réellement exécutée, les accès et le fonctionnement avec un test adapté ; documenter le résultat et conserver une procédure de retour arrière adaptée au contexte.

## Procédures du pack

- [Parcours débutant : PowerShell et automatisation](../../00-cours-theoriques/terminal-automatisation/02-terminal-powershell.md).
- [Fiche complète : PowerShell 7.6.9 MSI sur Windows 11 x64](../../02-fiches-completes/windows/client-11/installation-deploiement/85-administration-powershell-7-6-9-windows-11.md) ; elle documente une version antérieure à la LTS 7.6.11 courante et distincte de Windows PowerShell 5.1. Les fiches Linux et Windows ci-dessous sont liées à leur OS respectif : aucune compatibilité des modules entre versions ou OS n'est garantie.
- [PowerShell](../../01-fiches-simples/logiciels/11-scripting-developpement-et-administration/fiche-simple-powershell.md)
- [PowerShell Configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-configurer.md)
- [PowerShell Installer](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-installer.md)
- [PowerShell Mise A Jour Retour Arriere](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-mise-a-jour-retour-arriere.md)
- [PowerShell Prerequis Limites](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-prerequis-limites.md)
- [PowerShell Sauvegarder Restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-sauvegarder-restaurer.md)
- [PowerShell Securiser](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-securiser.md)
- [PowerShell Valider](../../01-fiches-simples/debian/13/vie-du-logiciel/powershell/fiche-simple-vm-debian-13-powershell-valider.md)
- [PowerShell7 Commandes Objets](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-commandes-objets.md)
- [PowerShell7 Executer Script Precaution](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-executer-script-precaution.md)
- [PowerShell7 Installer Version Stable](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-installer-version-stable.md)
- [PowerShell7 Mise A Jour Validation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-mise-a-jour-validation.md)
- [PowerShell7 Modules Aide](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-modules-aide.md)
- [PowerShell7 Profils Journalisation Secrets](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-profils-journalisation-secrets.md)
- [PowerShell7 Verifier Shell Actif](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-verifier-shell-actif.md)
- [PowerShell7 Versions Perimetre](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell7-versions-perimetre.md)
- [PowerShell Valider Shell Admin](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-powershell-valider-shell-admin.md)
- [Reseau IP Statique PowerShell](../../01-fiches-simples/windows/client-11/vie-du-logiciel/powershell/fiche-simple-vm-windows-11-reseau-ip-statique-powershell.md)
- [Ubuntu 24-04 PowerShell Configurer Profils Modules](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-configurer-profils-modules.md)
- [Ubuntu 24-04 PowerShell Installer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-installer.md)
- [Ubuntu 24-04 PowerShell Mise A Jour Retour Arriere](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 PowerShell Prerequis Limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-prerequis-limites.md)
- [Ubuntu 24-04 PowerShell Remoting SSH](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-remoting-ssh.md)
- [Ubuntu 24-04 PowerShell Sauvegarder Restaurer](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-sauvegarder-restaurer.md)
- [Ubuntu 24-04 PowerShell Securiser Signature](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-securiser-signature.md)
- [Ubuntu 24-04 PowerShell Valider](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/powershell/fiche-simple-vm-ubuntu-24-04-powershell-valider.md)
- [Rocky 9 PowerShell Configurer Profils Modules](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-configurer-profils-modules.md)
- [Rocky 9 PowerShell Installer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-installer.md)
- [Rocky 9 PowerShell Mise A Jour Retour Arriere](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-mise-a-jour-retour-arriere.md)
- [Rocky 9 PowerShell Prerequis Limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-prerequis-limites.md)
- [Rocky 9 PowerShell Remoting SSH](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-remoting-ssh.md)
- [Rocky 9 PowerShell Sauvegarder Restaurer](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-sauvegarder-restaurer.md)
- [Rocky 9 PowerShell Securiser Signature](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-securiser-signature.md)
- [Rocky 9 PowerShell Valider](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/powershell/fiche-simple-vm-rocky-9-powershell-valider.md)
- [Windows Server 2022 IP Statique PowerShell](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-vm-windows-server-2022-ip-statique-powershell.md)
- [Windows Server 2022 PowerShell Configurer Profils Modules](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-configurer-profils-modules.md)
- [Windows Server 2022 PowerShell Installer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-installer.md)
- [Windows Server 2022 PowerShell Mise A Jour Retour Arriere](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-mise-a-jour-retour-arriere.md)
- [Windows Server 2022 PowerShell Prerequis Limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-prerequis-limites.md)
- [Windows Server 2022 PowerShell Remoting SSH](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-remoting-ssh.md)
- [Windows Server 2022 PowerShell Sauvegarder Restaurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-sauvegarder-restaurer.md)
- [Windows Server 2022 PowerShell Securiser Signature](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-securiser-signature.md)
- [Windows Server 2022 PowerShell Valider](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/powershell/fiche-simple-windows-server-2022-powershell-valider.md)
