# TSSR — Gérer une clé OpenSSH Windows : graphique

- **Environnement** : serveur Windows avec OpenSSH Server, client Windows, laboratoire
- **Catégorie** : accès distant / clés SSH
- **Tags** : `tssr`, `windows-server`, `openssh`, `cles`, `gui`

## Objectif et variables

Autoriser la clé d'un compte local **non administrateur** `labssh` sur `FS01.ad.example.com`. Adapter les noms. OpenSSH Server doit être installé et démarré ; limiter le port 22 au réseau de gestion. Conserver un autre accès de secours.

## Étapes

1. Sur le client, avec **PuTTYgen** obtenu auprès de sa source officielle et validé par l'organisation, générer une clé Ed25519. Protéger la clé privée par une phrase secrète et enregistrer le fichier privé uniquement sur le client.
2. Copier le texte **Public key for pasting into OpenSSH authorized_keys file**. Vérifier son empreinte et transmettre la clé publique par un canal autorisé ; ne jamais copier la clé privée sur le serveur.
3. Connecté au serveur avec `labssh`, créer si nécessaire `C:\Users\labssh\.ssh`, puis créer ou modifier `authorized_keys` avec le Bloc-notes : une clé publique OpenSSH sur une ligne, sans effacer les autres clés.
4. Dans les propriétés **Sécurité** du dossier et du fichier, contrôler les ACL : seul le compte et les administrateurs/SYSTEM nécessaires doivent pouvoir modifier les clés ; supprimer les accès non autorisés selon la politique.
5. Dans PuTTY, renseigner l'hôte et le compte, sélectionner le fichier de clé privée dans **Connection → SSH → Auth → Credentials**, puis se connecter. Vérifier l'empreinte de la clé hôte via un canal indépendant avant de l'accepter.

## Validation et retour arrière

Vérifier que la connexion utilise bien la clé et que le fichier reste protégé. Retirer uniquement la ligne correspondant à la clé de test pour la révoquer. Pour un compte administrateur, Windows utilise par défaut un fichier et des ACL spécifiques : consulter la documentation avant intervention.

## Référence

[Microsoft — Authentification par clé OpenSSH Windows](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement)
