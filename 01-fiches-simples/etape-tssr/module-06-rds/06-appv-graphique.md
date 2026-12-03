# TSSR — Déployer une application virtuelle App-V : graphique

- **Environnement** : infrastructure App-V existante, poste Windows compatible de laboratoire
- **Catégorie** : applications / virtualisation
- **Tags** : `tssr`, `windows`, `app-v`, `application`, `gui`

## Objectif et variables

Publier le paquet de test `\\FS01\appv\LabApp.appv` au groupe AD `AD\GG_AppV_Lab`. Le paquet doit déjà avoir été séquencé, validé et hébergé sur un partage autorisé ; le serveur de gestion/publication et le client App-V compatible doivent déjà être configurés. Vérifier les licences et le cycle de vie Microsoft avant tout nouveau projet.

App-V virtualise le paquet applicatif ; **RemoteApp** publie une application exécutée dans une session RDS : les deux mécanismes ne sont pas synonymes.

## Étapes

1. Ouvrir la **console Web de gestion App-V** autorisée. Dans **Packages → Add or Upgrade Packages**, saisir le chemin UNC du paquet et choisir **Add**. Vérifier **Import Status**.
2. Clic droit sur le paquet → **Edit active directory access**. Rechercher `AD\GG_AppV_Lab` avec **Check**, sélectionner le groupe puis **Grant Access**.
3. Sélectionner le paquet → **Publish**. Vérifier le statut **Published**.
4. Depuis un poste dont l'utilisateur appartient au groupe et dont le client est configuré pour le serveur de publication, attendre la synchronisation prévue puis lancer l'application de test.

## Validation et retour arrière

Vérifier le lancement avec le compte autorisé et l'absence d'accès pour un compte non autorisé. En cas d'échec, consulter l'import, les droits du partage, le serveur de publication et les journaux du client. Retirer l'accès du groupe ou dépublier le paquet de test selon la procédure App-V.

## Référence

[Microsoft — Console App-V](https://learn.microsoft.com/en-us/microsoft-desktop-optimization-pack/app-v/appv-administering-virtual-applications-with-the-management-console)
