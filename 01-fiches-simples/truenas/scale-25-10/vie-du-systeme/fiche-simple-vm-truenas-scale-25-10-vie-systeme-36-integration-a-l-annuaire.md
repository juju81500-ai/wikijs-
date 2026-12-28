# Fiche_Simple_-_VM_TrueNAS_SCALE_25.10_Vie_Systeme_36_Integration_A_L_Annuaire

- **Environnement** : Serveur de stockage TrueNAS SCALE 25.10
- **OS / Version** : TrueNAS SCALE 25.10; étape 36 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `truenasscale2510`, `vie-du-systeme`, `cycle-de-vie`, `etape-36`

---

## Problème précis à résoudre

Joindre le [[Glossary:NAS]] à Active Directory ou [[Glossary:LDAP]].

## 1. Hors-Production (Lab / Test / POC)

1. [[Glossary:GUI]] : Identifiants > Services d'annuaire > Configurer Active Directory (domaine, compte de jonction).
   ```bash
   sudo midclt call directoryservices.config | python3 -m json.tool | head -20
   ```
   👉 Explication : affiche la configuration de l'annuaire ([API 25.10](https://api.truenas.com/v25.10.0/api_methods_directoryservices.config.html)).

2. Contrôler :
   ```bash
   sudo midclt call directoryservices.status
   wbinfo -u | head
   ```
   👉 Explication : état du service d'annuaire et liste des utilisateurs du domaine.

## 2. Production — Contrôles

Vérifier d'abord [[Glossary:DNS]] et [[Glossary:NTP]] (écart d'horloge maximum : 5 minutes).

## 3. Production — Sécurité

Utiliser un compte de jonction dédié à droits limités.

## Validation et retour arrière

- **Validation** : Les utilisateurs du domaine sont visibles.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire TrueNAS SCALE 25.10](./sommaire-vie-du-systeme-truenas-scale-25-10.md)
- [Documentation officielle](https://www.truenas.com/docs/scale/)
