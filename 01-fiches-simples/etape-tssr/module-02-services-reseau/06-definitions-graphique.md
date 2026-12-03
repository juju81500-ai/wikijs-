# TSSR — Identifier DNS et l'annuaire : graphique

- **Environnement** : domaine AD DS et DNS Windows Server, laboratoire
- **Catégorie** : révision / DNS et annuaire
- **Tags** : `tssr`, `windows-server`, `dns`, `active-directory`, `gui`

## Objectif et variables

Observer le domaine `ad.example.com` et le contrôleur `DC01` dans les deux services. Adapter ces noms au laboratoire et utiliser un compte autorisé en lecture.

Le **DNS** associe des noms à des données, notamment les adresses A/AAAA et les enregistrements SRV des services. L'**annuaire AD DS** stocke des objets et attributs (utilisateurs, groupes, ordinateurs), leurs relations et des informations nécessaires à l'authentification et aux autorisations. DNS et annuaire sont distincts : AD s'appuie sur DNS pour localiser ses contrôleurs.

## Étapes

1. **Gestionnaire de serveur → Outils → DNS** : développer le serveur → **Zones de recherche directe → ad.example.com**. Observer l'enregistrement d'hôte du contrôleur.
2. Dans les zones ou dossiers `_msdcs` et `_tcp` correspondant au domaine, repérer un enregistrement **SRV** lié à LDAP ; son organisation visible dépend des zones DNS configurées.
3. **Outils → Utilisateurs et ordinateurs Active Directory → ad.example.com → Domain Controllers** : ouvrir les propriétés de l'ordinateur `DC01` et repérer son nom et son emplacement.

## Validation et retour arrière

Expliquer la différence entre un enregistrement DNS de localisation et l'objet ordinateur stocké dans AD. Consultation en lecture seule : aucune modification à annuler.

## Référence

[Microsoft — DNS dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
