# TSSR — Contrôler la continuité AD, DNS et DHCP : graphique

- **Environnement** : deux contrôleurs de domaine et deux serveurs DHCP Windows Server, laboratoire
- **Catégorie** : services réseau / continuité
- **Tags** : `tssr`, `windows-server`, `active-directory`, `dns`, `dhcp`, `gui`

## Objectif et variables

Contrôler une redondance déjà configurée sans provoquer de panne : `DC01` et `DC02` pour AD/DNS, `DHCP01` et `DHCP02` pour une relation de basculement DHCP IPv4. Adapter noms et étendue au [laboratoire](../readme.md#laboratoire-commun). Les deux contrôleurs doivent héberger les zones DNS utiles ; une sauvegarde restaurable reste nécessaire.

## Étapes

1. Dans **Gestionnaire de serveur → Outils → Sites et services Active Directory**, développer le site, **Servers**, puis chaque contrôleur. Vérifier la présence de **NTDS Settings** et des connexions de réplication.
2. Dans **Outils → DNS**, se connecter successivement aux deux serveurs et vérifier la présence de la zone du domaine ainsi que des enregistrements nécessaires.
3. Dans **Outils → DHCP**, afficher l'étendue, clic droit → **Propriétés → Basculement**. Vérifier le partenaire et l'état de la relation, puis consulter le partenaire dans la console.
4. Depuis un client de test, vérifier qu'il connaît les deux DNS internes configurés et qu'il reçoit les bonnes options DHCP.

## Validation et retour arrière

Compléter avec `repadmin /replsummary` et `dcdiag /test:DNS /v` : la présence d'une connexion dans la console ne prouve pas une réplication saine. Planifier séparément un vrai test de panne, sans couper les services de production. Aucune modification ni retour arrière ici.

## Référence

[Microsoft — Basculement DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-failover)
