# TSSR — Installer AD DS et créer une forêt : graphique

- **Environnement** : VM Windows Server 2022 ou 2025 avec expérience utilisateur, laboratoire isolé
- **Catégorie** : Active Directory / installation graphique
- **Tags** : `tssr`, `windows-server`, `active-directory`, `ad-ds`, `gui`

## Objectif et prérequis

Installer AD DS puis promouvoir le serveur comme premier contrôleur d'une nouvelle forêt avec DNS. Suivre le [plan d'adressage du laboratoire](../readme.md#laboratoire-commun) et adapter ses exemples. Être administrateur local ; disposer d'un mot de passe DSRM fort, conservé dans un coffre sécurisé. Cette opération ne doit pas être lancée sur une forêt existante ou un serveur de production.

## Étapes

1. Dans **Gestionnaire de serveur → Serveur local**, vérifier le nom du serveur. Si nécessaire, cliquer sur le nom de l'ordinateur, puis **Modifier**, saisir `DC01` et redémarrer.
2. Ouvrir **Panneau de configuration → Réseau et Internet → Centre Réseau et partage → Modifier les paramètres de la carte**. Clic droit sur la carte → **Propriétés → Protocole Internet version 4 (TCP/IPv4) → Propriétés**.
3. Renseigner une adresse fixe, le masque et la passerelle du laboratoire. Pour ce premier contrôleur qui hébergera DNS, renseigner sa propre adresse comme DNS préféré.
4. Dans **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**, choisir **Installation basée sur un rôle ou une fonctionnalité**, puis sélectionner `DC01`.
5. Cocher **Services AD DS**, accepter les outils proposés, puis choisir **Suivant → Installer**.
6. Cliquer sur le drapeau de notification, puis **Promouvoir ce serveur en contrôleur de domaine**.
7. Choisir **Ajouter une nouvelle forêt** et saisir `ad.example.com`, adapté au laboratoire.
8. Conserver **Serveur DNS**, choisir les niveaux fonctionnels adaptés aux contrôleurs prévus et saisir le mot de passe DSRM. Lire l'avertissement éventuel de délégation DNS : dans un laboratoire isolé sans zone parente, il n'est pas nécessairement bloquant.
9. Vérifier le nom NetBIOS `AD`, puis les chemins de base, journaux et SYSVOL. Lancer la vérification des prérequis ; corriger toute erreur bloquante, puis choisir **Installer**. Le serveur redémarre.
10. Se connecter avec le compte administrateur du domaine.

## Validation et retour arrière

- Dans **Gestionnaire de serveur → Outils → Utilisateurs et ordinateurs Active Directory**, vérifier le domaine et `DC01` dans **Domain Controllers**.
- Dans **Outils → DNS**, vérifier la zone du domaine et les enregistrements du contrôleur.
- Installer le rôle et promouvoir le serveur sont deux opérations distinctes. En cas d'échec, consulter les erreurs de l'assistant ; ne pas supprimer manuellement la base AD. Une suppression de forêt ou une rétrogradation doit suivre une procédure planifiée et sauvegardée.

## Référence

[Microsoft — Installation d'AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
