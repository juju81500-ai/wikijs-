# TSSR — Installer et configurer Windows Server : graphique

- **Environnement** : VM vierge, ISO Windows Server 2022 ou 2025 avec expérience utilisateur
- **Catégorie** : Windows Server / installation
- **Tags** : `tssr`, `windows-server`, `installation`, `gui`

## Objectif et variables

Installer un serveur de laboratoire `FS01` : adresse `192.0.2.12/24`, passerelle `192.0.2.1`, DNS AD `192.0.2.10`. Adapter le plan d'adressage. Vérifier l'ISO, la licence, les ressources et le disque cible vierge. L'installation peut effacer les données du disque sélectionné.

## Étapes

1. Démarrer la VM sur l'ISO officielle. Choisir langue et clavier puis **Installer maintenant**.
2. Choisir l'édition autorisée avec **Expérience utilisateur**, accepter les termes, puis choisir l'installation personnalisée.
3. Sélectionner uniquement le disque vierge de la VM de test, créer ou choisir l'espace souhaité puis lancer l'installation. Le serveur redémarre.
4. Définir un mot de passe administrateur local fort à l'invite et se connecter.
5. Dans **Gestionnaire de serveur → Serveur local**, modifier le nom en `FS01` puis redémarrer.
6. Dans **Panneau de configuration → Réseau et Internet → Centre Réseau et partage → Modifier les paramètres de la carte**, ouvrir les propriétés IPv4 et saisir l'adresse, le masque, la passerelle et le DNS AD adaptés.
7. Configurer les mises à jour et l'activation selon la politique du laboratoire.

## Validation et retour arrière

Vérifier nom, édition, adresse et DNS dans **Serveur local** ; tester la résolution du domaine. Une réinstallation est destructive : conserver une sauvegarde et ne modifier aucun disque de production.

## Référence

[Microsoft — Installation de Windows Server](https://learn.microsoft.com/en-us/windows-server/get-started/install-windows-server)
