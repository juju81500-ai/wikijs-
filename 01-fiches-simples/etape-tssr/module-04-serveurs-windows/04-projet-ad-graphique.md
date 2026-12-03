# TSSR — Projet fil rouge AD de bout en bout : graphique

- **Environnement** : VM Windows Server et client Windows dans un réseau de laboratoire isolé
- **Catégorie** : infrastructure / projet fil rouge
- **Tags** : `tssr`, `windows-server`, `active-directory`, `projet`, `gui`

## Objectif et variables

Construire puis tester un domaine, DNS, DHCP, comptes et partage. Exemples : domaine `ad.example.com`, contrôleur/DNS `DC01` : `192.0.2.10`, DHCP `DHCP01` : `192.0.2.11`, fichiers `FS01` : `192.0.2.12`, client `CLIENT01`. Adapter le réseau, les adresses, noms et comptes ; éviter tout DHCP concurrent. Prévoir des sauvegardes et une console de secours.

## Étapes

1. Installer Windows Server sur les VM, configurer leurs noms, adresses fixes et DNS. Sur `DC01`, suivre la [fiche d'installation AD graphique](../module-01-active-directory/01-installation-graphique.md).
2. Joindre `DHCP01` et `FS01` au domaine : **Gestionnaire de serveur → Serveur local → Groupe de travail → Modifier → Domaine**. Fournir un compte autorisé, puis redémarrer.
3. Sur `DHCP01`, **Ajouter des rôles et fonctionnalités → Serveur DHCP**, installer, puis utiliser le drapeau de notification **Terminer la configuration DHCP** pour autoriser le serveur dans AD avec un compte habilité.
4. Créer une étendue isolée et ses options en suivant la [fiche DHCP graphique](../module-02-services-reseau/02-dhcp-graphique.md). Configurer le client pour recevoir son adresse automatiquement.
5. Sur `CLIENT01`, vérifier le DNS du domaine, puis joindre le domaine avec **Paramètres → Système → Informations système → Domaine ou groupe de travail → Modifier** ; saisir le domaine et les identifiants autorisés, puis redémarrer.
6. Dans **Utilisateurs et ordinateurs Active Directory**, créer une OU de test `Lab`, puis suivre la [fiche comptes et groupes](../module-02-services-reseau/05-comptes-groupes-graphique.md).
7. Sur `FS01`, installer le rôle, créer le dossier de test, appliquer AGDLP pour créer le groupe de domaine local, puis créer et sécuriser le partage en suivant les [fiches serveur de fichiers](../readme.md#serveur-de-fichiers). Contrôler les permissions SMB et NTFS avant utilisation.

## Validation et retour arrière

Depuis `CLIENT01`, contrôler le bail, le DNS, la découverte du contrôleur et la connexion d'un utilisateur de test ; tester le partage avec un compte autorisé puis un compte non autorisé. Documenter les résultats et une sauvegarde restaurable. Défaire le laboratoire uniquement après vérification des dépendances ; ne pas appliquer ces suppressions à la production.

## Référence

[Microsoft — Installation AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
