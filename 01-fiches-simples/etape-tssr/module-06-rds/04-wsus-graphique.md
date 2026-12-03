# TSSR — Installer et configurer WSUS : graphique

- **Environnement** : Windows Server 2022 ou 2025, serveur membre du domaine, laboratoire
- **Catégorie** : mises à jour / WSUS
- **Tags** : `tssr`, `windows-server`, `wsus`, `gui`

## Objectif et variables

Installer WSUS avec base WID sur `WSUS01.ad.example.com`, contenu local `D:\WSUS`, et synchroniser un catalogue de test. Adapter serveur, volume, produits et proxy. Prévoir capacité, accès réseau, sauvegarde et clients de test. WSUS est une fonctionnalité dépréciée : vérifier sa prise en charge et étudier les alternatives pour un nouveau projet.

## Étapes

1. **Gestionnaire de serveur → Gérer → Ajouter des rôles et fonctionnalités**. Sélectionner `WSUS01`, cocher **Windows Server Update Services**, accepter les dépendances et choisir **WID Connectivity** ainsi que **WSUS Services**.
2. Indiquer `D:\WSUS` comme emplacement du contenu, puis installer. Dans le drapeau de notification, lancer les **tâches post-installation** et vérifier leur réussite.
3. Ouvrir **Outils → Windows Server Update Services**. Dans l'assistant, choisir la synchronisation depuis Microsoft Update, configurer le proxy si nécessaire, puis démarrer la connexion initiale et attendre sa fin.
4. Choisir les langues, produits et classifications réellement nécessaires au laboratoire, puis une synchronisation manuelle. Lancer la première synchronisation.
5. Créer un groupe de test dans **Ordinateurs**, puis configurer une GPO de test vers l'URL WSUS adaptée. En production, utiliser TLS correctement configuré et ne pas approuver automatiquement toutes les mises à jour.

## Validation et retour arrière

Contrôler l'état de synchronisation, les journaux et la remontée d'un client de test. Approuver une mise à jour seulement après qualification. Pour revenir en arrière, retirer d'abord la GPO de test ; conserver la base et le contenu jusqu'à validation d'une procédure de retrait.

## Références

- [Microsoft — Installer le rôle WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/1-install-the-wsus-server-role)
- [Microsoft — Configurer WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/deploy/2-configure-wsus)
