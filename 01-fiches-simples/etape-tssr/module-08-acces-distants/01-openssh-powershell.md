# TSSR — Gérer une clé OpenSSH Windows : PowerShell

- **Environnement** : serveur Windows avec OpenSSH Server, client Windows, laboratoire
- **Catégorie** : accès distant / clés SSH
- **Tags** : `tssr`, `windows-server`, `openssh`, `cles`, `powershell`

## Objectif et variables

Autoriser une clé pour le compte local **non administrateur** `labssh` sur `FS01.ad.example.com`. OpenSSH Server est installé et démarré ; le port 22 est limité au réseau de gestion. Adapter les noms et conserver un accès de secours.

## Étapes

1. Sur le client, vérifier que le chemin n'existe pas puis générer une clé et protéger la clé privée par une phrase secrète :

   ```powershell
   $Cle = "$env:USERPROFILE\.ssh\lab_ed25519"
   ssh-keygen -t ed25519 -f $Cle
   ssh-keygen -lf "$Cle.pub"
   Get-Content "$Cle.pub"
   ```
   👉 Explication : transmettre uniquement la clé publique au serveur via un canal autorisé et vérifier son empreinte. Ne pas écraser une clé existante.

2. Sur le serveur, connecté comme `labssh`, créer le dossier si nécessaire et ajouter la clé publique transmise :

   ```powershell
   $Dossier = Join-Path $env:USERPROFILE ".ssh"
   New-Item -ItemType Directory -Path $Dossier -Force
   $Fichier = Join-Path $Dossier "authorized_keys"
   $ClePublique = Read-Host "Coller la clé publique OpenSSH Ed25519 vérifiée"
   if ($ClePublique -notmatch '^ssh-ed25519 [A-Za-z0-9+/]+={0,3}(\s.*)?$') {
     throw "Format de clé publique Ed25519 invalide."
   }
   [System.IO.File]::AppendAllText($Fichier, "`n$ClePublique`n", [System.Text.UTF8Encoding]::new($false))
   Get-Acl $Dossier | Format-List
   Get-Acl $Fichier | Format-List
   ```
   👉 Explication : la clé est ajoutée sans effacer les autres, en UTF-8 sans BOM. Vérifier et restreindre les ACL du dossier et du fichier aux comptes autorisés selon la politique ; consulter la référence pour les exigences d'OpenSSH.

3. Depuis le client :

   ```powershell
   $Serveur = "FS01.ad.example.com"
   ssh -i $Cle "labssh@$Serveur"
   ```
   👉 Explication : vérifier la clé hôte par un canal indépendant avant de l'accepter.

## Validation et retour arrière

Vérifier que la connexion utilise la clé et contrôler les ACL. Révoquer la clé de test en supprimant seulement sa ligne du fichier. Les comptes administrateurs utilisent par défaut `administrators_authorized_keys` avec des ACL spécifiques : ne pas appliquer cette procédure telle quelle à ces comptes.

## Référence

[Microsoft — Authentification par clé OpenSSH Windows](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)
