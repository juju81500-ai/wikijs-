# Organismes et administrations du numérique — qui fait quoi (schémas simples)

- **Environnement** : TSSR, culture générale réseau et sécurité (France, Europe, international)
- **Catégorie** : normes / organismes
- **Tags** : `tssr`, `organismes`, `afnor`, `iso`, `anssi`, `cnil`, `schemas`

## Objectif

Savoir **qui écrit les règles, qui les contrôle, qui aide** quand on administre un système d'information. Ces rôles sont distincts : une norme est un document volontaire, une loi est obligatoire, une certification est une preuve donnée par un tiers.

## 1. Vue d'ensemble

```
 INTERNATIONAL      ISO · IEC · ITU · IETF · IEEE · ICANN
        |
 EUROPE             CEN · CENELEC · ETSI · ENISA · Commission (RGPD, NIS2)
        |
 FRANCE             AFNOR · ANSSI · CNIL · COFRAC · ARCEP · AFNIC
        |
 TOI / ENTREPRISE   applique, documente, fait auditer
```

```
 Qui écrit ?        Qui contrôle ?        Qui prouve ?          Qui aide ?
 ISO, AFNOR, IEEE   CNIL, ANSSI, ARCEP    organismes certifiés  ANSSI, CERT-FR,
 IETF (RFC)         (sanctions, audits)   (accrédités COFRAC)   Cybermalveillance
```

## 2. Normalisation (écrire les standards)

| Organisme | Nom complet | Rôle simple |
|---|---|---|
| ISO | International Organization for Standardization | normes internationales (qualité, sécurité…) |
| IEC / CEI | International Electrotechnical Commission | normes électriques et électroniques |
| ITU | International Telecommunication Union | télécoms mondiales (agence de l'ONU) |
| IETF | Internet Engineering Task Force | protocoles d'Internet, publie les **RFC** |
| IEEE | Institute of Electrical and Electronics Engineers | normes **802.x** (Ethernet 802.3, Wi-Fi 802.11, VLAN 802.1Q) |
| W3C | World Wide Web Consortium | standards du web (HTML, CSS) |
| CEN / CENELEC / ETSI | comités européens | normes européennes (général, électrique, télécoms) |
| **AFNOR** | Association française de normalisation | représente la France à l'ISO et au CEN ; publie les normes **NF** |
| NIST | National Institute of Standards and Technology (États-Unis) | cadre de cybersécurité très utilisé |

```
 Besoin du marché --> AFNOR (France) --> CEN (Europe) --> ISO (monde)
                          norme NF         norme EN         norme ISO
```

## 3. Sécurité et régulation en France

| Organisme | Rôle simple |
|---|---|
| **ANSSI** | Agence nationale de la sécurité des systèmes d'information : conseille, qualifie les produits et prestataires, réglemente les opérateurs critiques ; publie le guide d'hygiène informatique |
| **CERT-FR** | équipe de l'ANSSI qui diffuse les alertes de vulnérabilités et aide en cas d'incident |
| **CNIL** | Commission nationale de l'informatique et des libertés : protège les données personnelles, contrôle, sanctionne |
| **Cybermalveillance.gouv.fr** | assistance aux particuliers, entreprises et collectivités victimes d'attaques |
| **ARCEP** | régulateur des télécoms et des postes |
| **AFNIC** | gère le domaine `.fr` |
| **COFRAC** | organisme d'accréditation : vérifie la compétence des organismes qui certifient |
| **DINUM** | direction interministérielle du numérique de l'État |
| **ENISA** | agence de l'UE pour la cybersécurité |
| **ICANN / IANA / RIPE NCC** | noms de domaine, plages d'adresses IP ; RIPE NCC pour l'Europe |

```
 Incident de sécurité ?
      |
      +--> données personnelles touchées ? --> CNIL (notification sous 72 h)
      +--> aide technique / alerte         --> CERT-FR / Cybermalveillance
      +--> plainte                         --> police / gendarmerie
```

## 4. Chaîne de confiance (certification)

```
 Norme (ISO 27001)  -->  Organisme certificateur  -->  Certificat
                              ^                         de l'entreprise
                              |
                        accrédité par le COFRAC
```
👉 L'AFNOR écrit la norme **et** a une branche séparée (AFNOR Certification) qui délivre la marque NF.

## Validation et retour arrière

Test : tu sais dire, pour chaque organisme, s'il **écrit**, **contrôle**, **certifie** ou **aide**. Rien à défaire : fiche de culture générale.

## Référence(s)

- [AFNOR](https://www.afnor.org/)
- [ANSSI](https://cyber.gouv.fr/)
- [CNIL](https://www.cnil.fr/)
- [ISO](https://www.iso.org/)
