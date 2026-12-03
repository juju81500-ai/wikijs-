# TSSR — Gérer une clé OpenSSH Windows : mixte

- **Environnement** : serveur Windows avec OpenSSH Server, client Windows, laboratoire
- **Catégorie** : accès distant / clés SSH
- **Tags** : `tssr`, `windows-server`, `openssh`, `cles`, `mixte`

## Objectif et variables

Autoriser une clé pour le compte local **non administrateur** `labssh` sur `FS01.ad.example.com`. Le serveur SSH doit être installé et limité au réseau de gestion. Adapter les noms et prévoir un accès de secours.

## Étapes

1. **PowerShell sur le client** :

   ```powershell
   $Cle = "$env:USERPROFILE\.ssh\lab_ed25519"
   ssh-keygen -t ed25519 -f $Cle
   ssh-keygen -lf "$Cle.pub"
   Get-Content "$Cle.pub"
   ```
   👉 Explication : utiliser un chemin nouveau, protéger la clé privée par une phrase secrète et transmettre uniquement la clé publique par un canal autorisé.

2. **Graphique sur le serveur**, connecté comme `labssh` : créer `C:\Users\labssh\.ssh` si nécessaire et ajouter la clé publique sur une ligne de `authorized_keys` sans effacer les autres. Dans **Propriétés → Sécurité**, contrôler les ACL du dossier et du fichier et retirer les accès non autorisés selon la politique.
3. **PowerShell sur le client** :

   ```powershell
   $Serveur = "FS01.ad.example.com"
   ssh -i $Cle "labssh@$Serveur"
   ```
   👉 Explication : vérifier l'empreinte de la clé hôte par un canal indépendant avant de l'accepter.

## Validation et retour arrière

Vérifier l'authentification par clé et les ACL. Pour révoquer la clé, retirer seulement sa ligne de `authorized_keys`. Les comptes administrateurs utilisent un fichier et des ACL spécifiques.

## Référence

[Microsoft — Authentification par clé OpenSSH Windows](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)
