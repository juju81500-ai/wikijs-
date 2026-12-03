# Normes, lois et référentiels de l'informatique — à quoi ils servent

- **Environnement** : TSSR, administration de systèmes d'information
- **Catégorie** : normes / conformité
- **Tags** : `tssr`, `normes`, `iso27001`, `rgpd`, `itil`, `conformite`

## Objectif

Distinguer une **loi** (obligatoire), une **norme** (volontaire, certifiable), un **référentiel / bonnes pratiques** (guide) et savoir quand les utiliser.

```
 OBLIGATOIRE            RECOMMANDÉ / CERTIFIABLE        GUIDE
 Lois, règlements       Normes (ISO, NF)                Référentiels (ITIL, ANSSI,
 (RGPD, NIS2, LPM)      -> audit -> certificat          NIST, CIS)
```

## 1. Lois et règlements

| Texte | Sert à | Points clés |
|---|---|---|
| **RGPD** (règlement UE 2016/679) | protéger les données personnelles | base légale, droits des personnes, registre des traitements, **notification d'une violation sous 72 h**, DPO dans certains cas |
| Loi Informatique et Libertés | version française, contrôlée par la CNIL | complète le RGPD |
| **NIS 2** (directive UE 2022/2555) | cybersécurité des entités essentielles et importantes | gestion des risques, notification des incidents |
| RGS | référentiel général de sécurité des services publics | niveaux de sécurité, homologation |
| HDS | hébergement de données de santé | certification de l'hébergeur |
| PCI DSS | sécurité des cartes bancaires | exigé par les réseaux de cartes |

## 2. Normes (ISO / NF / IEEE)

| Norme | Domaine | Retenir |
|---|---|---|
| **ISO/IEC 27001** | système de management de la sécurité (SMSI) | certifiable ; cycle PDCA |
| ISO/IEC 27002 | catalogue de mesures de sécurité | guide de l'annexe de la 27001 |
| ISO/IEC 27005 | gestion des risques SI | analyse de risques |
| **ISO 9001** | management de la qualité | satisfaction client, amélioration continue |
| ISO 14001 | management environnemental | impact écologique |
| **ISO/IEC 20000-1** | gestion des services informatiques | base de la démarche ITSM |
| ISO 22301 | continuité d'activité | plans de reprise (PCA/PRA) |
| ISO 31000 | management du risque | principes généraux |
| ISO/IEC 15408 | Critères Communs | évaluation de la sécurité des produits |
| IEEE 802.3 / 802.11 / 802.1Q | réseau | Ethernet, Wi-Fi, VLAN |
| RFC (IETF) | protocoles | RFC 791 (IP), RFC 1918 (adresses privées), RFC 2131 (DHCP) |

```
 PDCA (roue de Deming, au cœur des normes ISO)
      Plan  -->  Do
        ^          |
      Act   <--  Check
 Planifier, Faire, Contrôler, Améliorer
```

## 3. Référentiels et bonnes pratiques

| Référentiel | Sert à |
|---|---|
| **ITIL** | organiser les services IT : incidents, problèmes, changements |
| COBIT | gouvernance du SI |
| **Guide d'hygiène informatique (ANSSI)** | 42 mesures de base de sécurité |
| NIST CSF | cadre : Identifier, Protéger, Détecter, Répondre, Récupérer |
| CIS Benchmarks | guides de durcissement par système |
| EBIOS RM | méthode française d'analyse de risques |
| 3-2-1 | règle de sauvegarde : 3 copies, 2 supports, 1 hors site |

## 4. Les processus ITIL en un schéma

```
 Utilisateur --> Incident (rétablir vite) --> Problème (supprimer la cause)
      |
      +--> Demande de service --> Changement (modifier avec contrôle) --> Mise en production
```

## 5. Que faire en pratique ?

```
 1. Quelles lois s'appliquent ?         (RGPD ? NIS 2 ? santé ?)
 2. Quels risques ?                     (analyse EBIOS / ISO 27005)
 3. Quelles mesures ?                   (ISO 27002, guide ANSSI)
 4. Documenter et prouver               (procédures, journaux, registre)
 5. Auditer et améliorer                (PDCA, certification éventuelle)
```

## Validation et retour arrière

Test : pour trois situations (fuite de données, panne de service, nouvel hébergeur de santé), nomme le texte ou la norme concernée. Aucun changement système : fiche de culture générale. Les numéros et échéances évoluent : confirmer sur les sites officiels.

## Référence(s)

- [CNIL — RGPD](https://www.cnil.fr/fr/reglement-europeen-protection-donnees)
- [ANSSI — guide d'hygiène informatique](https://cyber.gouv.fr/)
- [ISO — normes](https://www.iso.org/)
