# Le système d'information (SI) — rôles et fonctions des personnes

- **Environnement** : TSSR, organisation d'une entreprise ou d'une administration
- **Catégorie** : organisation / rôles
- **Tags** : `tssr`, `si`, `roles`, `dsi`, `rssi`, `dpo`, `organisation`

## Objectif

Comprendre ce qu'est le **système d'information (SI)** et **qui fait quoi** autour de lui, pour savoir à qui s'adresser, qui valide un changement et quel est le rôle du TSSR.

## 1. Le SI en une image

Le SI regroupe tout ce qui sert à **collecter, stocker, traiter et diffuser l'information** : matériel, logiciels, réseaux, données **et personnes**.

```
        +------------------ SYSTÈME D'INFORMATION ------------------+
        |  Personnes  <->  Processus  <->  Données                  |
        |       ^                              ^                    |
        |       |        Logiciels             |                    |
        |       +------- Serveurs, postes -----+                    |
        |                Réseau, sécurité                           |
        +-----------------------------------------------------------+
```
👉 SI ≠ informatique : le SI inclut les règles et les personnes. Il est piloté par la **DSI** (ou la DINUM pour l'État, au niveau interministériel).

## 2. Organigramme type

```
                      Direction générale
                             |
        +--------------------+---------------------+
        |                    |                     |
       DSI              Direction métiers      Juridique / RH
 (directeur du SI)      (compta, prod...)         (+ DPO)
        |
   +----+----------+-------------------+------------------+
   |               |                   |                  |
 Études /       Exploitation       Sécurité            Support
 développement  (systèmes, réseau)  (RSSI)           (helpdesk)
```
Le **RSSI** et le **DPO** sont souvent rattachés à la direction pour rester indépendants de la DSI.

## 3. Rôles et fonctions

| Rôle | Mission simple | Exemple concret |
|---|---|---|
| **DG / direction** | décide, finance, assume la responsabilité | valide le budget sécurité |
| **DSI** (directeur des systèmes d'information) | stratégie, budget, cohérence du SI | choisit le passage à Windows Server récent |
| **Responsable métier / MOA** (maîtrise d'ouvrage) | exprime le besoin | « il nous faut un outil de facturation » |
| **MOE** (maîtrise d'œuvre) | réalise la solution | équipe qui installe et configure |
| **Chef de projet** | planning, coûts, qualité | pilote une migration |
| **Architecte SI / réseau** | conçoit la structure | dessine le réseau VLAN/DMZ |
| **Administrateur systèmes** | installe, configure, maintient les serveurs | AD, GPO, sauvegardes |
| **Administrateur réseau** | gère commutateurs, routeurs, pare-feu | VLAN, routage, VPN |
| **Technicien TSSR** | exploite et dépanne systèmes et réseaux, applique les procédures | création de comptes, déploiement de postes, surveillance |
| **Technicien support / helpdesk** | premier contact des utilisateurs (niveau 1) | réinitialise un mot de passe, ouvre un ticket |
| **DBA** | gère les bases de données | sauvegarde et performance SQL |
| **Développeur / DevOps** | crée et déploie les applications | scripts, intégration continue |
| **RSSI** (responsable de la sécurité des SI) | définit et fait appliquer la politique de sécurité (PSSI) | audit, gestion des incidents |
| **DPO / DPD** | veille à la conformité RGPD, conseille, contact avec la CNIL | tient le registre des traitements |
| **Correspondant / référent sécurité** | relais local de la sécurité | sensibilise son service |
| **Utilisateur** | utilise le SI en respectant la charte | signale un mail suspect |
| **Prestataire / infogérant** | réalise une partie sous contrat (SLA) | supervision externalisée |
| **Auditeur** | contrôle la conformité, interne ou externe | audit ISO 27001, PASSI |

## 4. Niveaux de support (qui traite quoi)

```
 Utilisateur --> N1 helpdesk  --> N2 technicien / admin --> N3 expert, éditeur
                 (simple)          (technique)                (complexe)
        ticket ouvert         escalade si non résolu     correction définitive
```

## 5. Qui décide d'un changement ?

```
 Demande (utilisateur / métier)
        |
 Analyse (technicien, architecte)  -->  Risque ? RSSI / DPO consultés
        |
 Validation (CAB / DSI / responsable)
        |
 Réalisation (admin / technicien)  -->  Test  -->  Mise en production  -->  Documentation
```
👉 Le TSSR **applique** les procédures, **alerte** et **documente** : il ne décide pas seul des changements majeurs ni des droits sensibles.

## 6. Modèle simple des responsabilités (RACI)

| Activité | Technicien | Admin | RSSI | DSI |
|---|---|---|---|---|
| Créer un compte utilisateur | **R** | A | I | – |
| Modifier une GPO de sécurité | C | **R** | C | **A** |
| Gérer un incident de sécurité | R | R | **A** | I |
| Notifier une fuite de données | C | C | R | I (A : direction, avec le DPO) |

R = réalise, A = rend des comptes, C = consulté, I = informé.

## 7. Le rôle du TSSR en pratique

- Installer et maintenir serveurs, postes, réseaux.
- Gérer comptes, groupes, droits (principe du **moindre privilège**).
- Sauvegarder, superviser, dépanner (N2).
- Appliquer la charte informatique et la PSSI ; remonter les incidents au RSSI.
- Documenter chaque intervention.

## Validation et retour arrière

Test : pour trois situations (mot de passe oublié, suspicion de fuite de données, achat d'un nouveau pare-feu), indique qui intervient et dans quel ordre. Fiche de culture générale, rien à défaire. Les intitulés varient selon les structures.

## Référence(s)

- [ANSSI](https://cyber.gouv.fr/)
- [CNIL — délégué à la protection des données](https://www.cnil.fr/fr/designation-dpo)
