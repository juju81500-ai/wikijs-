# TSSR — Activer RDP pour l'administration : graphique

- **Environnement** : Windows Server 2022 ou 2025 avec expérience utilisateur, laboratoire
- **Catégorie** : administration distante / RDP
- **Tags** : `tssr`, `windows-server`, `rdp`, `gui`

## Objectif et variables

Autoriser la connexion RDP de l'administrateur depuis le réseau de gestion vers `FS01.ad.example.com`. Adapter le serveur et prévoir un accès console de secours. Ne pas exposer directement RDP sur Internet ; utiliser un accès distant approuvé.

## Étapes

1. Sur `FS01`, ouvrir **Gestionnaire de serveur → Serveur local**, puis cliquer sur l'état de **Bureau à distance**.
2. Choisir **Autoriser les connexions à distance à cet ordinateur** et conserver l'authentification au niveau du réseau (**NLA**).
3. Via **Sélectionner des utilisateurs**, ajouter uniquement les comptes autorisés si nécessaire ; les administrateurs autorisés disposent déjà de l'accès selon la configuration locale.
4. Dans **Pare-feu Windows Defender avec fonctions avancées de sécurité → Règles de trafic entrant**, vérifier les règles Bureau à distance et restreindre les adresses sources au réseau de gestion selon la politique.
5. Depuis un client autorisé, lancer **Connexion Bureau à distance**, saisir le FQDN du serveur et les identifiants.

## Validation et retour arrière

Vérifier identité/certificat du serveur, connexion autorisée et refus depuis un réseau non autorisé. En cas d'erreur, revenir par la console de secours, désactiver l'accès ou restaurer les règles précédentes. Les GPO peuvent imposer les paramètres.

## Référence

[Microsoft — Bureau à distance](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access)
