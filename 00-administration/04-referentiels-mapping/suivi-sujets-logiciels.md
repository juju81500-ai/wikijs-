# Suivi des sujets et logiciels

[Administration](../readme.md) · [Référentiels](readme.md)

Ce tableau de bord aide à retrouver les sujets et logiciels du pack, préparer de nouvelles fiches et suivre leur vérification. Il ne valide pas automatiquement leur contenu ni leur fonctionnement.

## Recherche sur le Web

| Besoin | Lien |
|---|---|
| Rechercher un sujet ou un logiciel | [Google](https://www.google.com/) · [DuckDuckGo](https://duckduckgo.com/) |
| Chercher dans la documentation Microsoft | [Recherche Microsoft Learn](https://learn.microsoft.com/fr-fr/search/) |
| Chercher un paquet Debian et ses versions | [Recherche de paquets Debian](https://www.debian.org/distrib/packages) |
| Trouver les sources d'installation déjà recensées | [Méthodes d'installation officielles du pack](../../06-documentation-ext/02-documentation-officielle/methodes-installation-logiciels.md) · [Documentations officielles](../../06-documentation-ext/02-documentation-officielle/liens-docs-logicielles.md) |
| Trouver les projets, discussions et dépôts | [Recherche GitHub](https://github.com/search) |

Pour une recherche utile, préciser **produit, version, OS et objectif**, par exemple `GLPI installation Debian 13` ou `Ansible documentation installation control node`. Ajouter `forum` ou `community` pour trouver de l'entraide, puis privilégier la documentation officielle de la version cible pour vérifier les commandes et la compatibilité.

Noter l'URL de la source retenue, sa date de consultation et les points non vérifiés dans le registre. Un résultat de recherche ou une discussion ne prouve pas qu'une procédure fonctionne. Ne jamais saisir de mots de passe, clés, données privées ou informations internes dans un moteur de recherche.

## 1. Retrouver l'existant

| Recherche | Listing et état |
|---|---|
| Logiciel par nom | [Inventaire des logiciels et état documentaire](inventaire-logiciels.md) : plateforme déclarée, état indiqué par la fiche, liens vers la fiche et sa documentation. |
| Logiciel par catégorie | [Catalogue des logiciels](../../07-documentation-logiciels/catalogue.md) et [index A–Z](../../07-documentation-logiciels/alphabetique/readme.md). |
| Sujet théorique | [Liste des leçons par sujet](../../00-cours-theoriques/tout-en-un/lecons-index.md) et [index des catégories](../../00-cours-theoriques/tout-en-un/readme.md). Ces listes ne prouvent pas qu'une procédure existe pour chaque OS. |
| Actions et fiches par OS | [Parcours de l'installation à la production](../01-gouvernance-architecture/parcours-installation-production-couverture-fiches-simples.md), [matrice des fiches simples](matrice-de-controle-des-fiches-simples-par-os-mise-a-jour-46-t.md) et [catalogue par OS](catalogue-propositions-fiches-simples-par-os.md). Vérifier les dates et les fiches liées avant de reprendre un état. |
| Fiches complètes et questions-réponses | [Matrice de contrôle](../03-qualite-tests/matrice-controle-fiches-completes-et-questions-reponses.md). |
| Tests et résultats | [Index qualité et tests](../03-qualite-tests/readme.md) et [liste de contrôle des fiches simples](../03-qualite-tests/liste-controle-tests-fiches-simples.md). |

### Sujets par famille

| Famille | Sujets et fiches de départ |
|---|---|
| Réseaux et protocoles | [Liste de la famille](../../00-cours-theoriques/tout-en-un/01-reseaux-et-protocoles/lecons/readme.md) : adressage, DNS, DHCP, routage et autres protocoles. |
| Identités et accès | [Liste de la famille](../../00-cours-theoriques/tout-en-un/02-identites-et-acces/lecons/readme.md) : comptes, annuaires et accès. |
| Services d'infrastructure | [Liste de la famille](../../00-cours-theoriques/tout-en-un/03-services-d-infrastructure/lecons/readme.md) : stockage, fichiers, bases et services web. |
| Automatisation et scripting | [Liste de la famille](../../00-cours-theoriques/tout-en-un/04-automatisation-et-scripting/lecons/readme.md) : Bash, PowerShell, Git et Ansible. |
| Sécurité et durcissement | [Liste de la famille](../../00-cours-theoriques/tout-en-un/05-securite-et-durcissement/lecons/readme.md) : protections, chiffrement et segmentation. |
| Virtualisation, conteneurs et cloud | [Liste de la famille](../../00-cours-theoriques/tout-en-un/06-virtualisation-conteneurs-cloud/lecons/readme.md) : machines virtuelles, conteneurs et services cloud. |
| Exploitation, supervision et sauvegarde | [Liste de la famille](../../00-cours-theoriques/tout-en-un/07-exploitation-supervision-sauvegarde/lecons/readme.md) : journaux, supervision et restauration. |
| Support et gestion de service | [Liste de la famille](../../00-cours-theoriques/tout-en-un/08-support-et-gestion-de-service/lecons/readme.md) : incidents, inventaire et support. |

Ces familles renvoient aux sujets théoriques recensés ; consulter également les catalogues et dossiers du pack pour les sujets non présents dans ces leçons.

## 2. Créer une fiche ou documenter une nouveauté

1. Rechercher le nom, ses synonymes, la version et l'OS dans les listes ci-dessus et sur le Web ; ouvrir les fiches existantes pour éviter les doublons et relever les sources officielles.
2. Ajouter une ligne dans le **registre des nouveautés** ci-dessous, avec le périmètre et les liens déjà trouvés.
3. Choisir le modèle adapté : [fiche simple et fiche complète](../../03-templates-machines/templates-officiels-wiki.md) ou [fiche tout-en-un](../../03-templates-machines/template-fiche-tout-en-un.md). Pour un cours ou un TP, suivre la [méthode pédagogique](../01-gouvernance-architecture/creation-document-pedagogique.md).
4. Écrire la fiche dans le dossier du type de fiche et de l'OS/version concernés. Prévoir les prérequis, les sources officielles, la vérification et le retour arrière adaptés. Pour PowerShell, présenter les variables de création et une vérification distincte.
5. Relier la fiche créée au registre et aux index ou catalogues concernés. Pour un logiciel, mettre également à jour le catalogue et l'inventaire des logiciels.
6. Contrôler les liens et la structure, puis tester séparément la procédure si l'environnement le permet. Reporter les résultats et leurs limites ; ne pas marquer une fiche « testée » sans preuve.

## 3. États à renseigner

Renseigner séparément chaque dimension, pour le **sujet, l'OS et la version précis** :

| Dimension | Valeurs | Signification |
|---|---|---|
| Documentation | `À rechercher`, `À créer`, `En cours`, `Partiel`, `Rédigé`, `Non applicable` | La fiche ou le contenu demandé existe-t-il ? `Rédigé` ne signifie pas testé. |
| Liens et sources | `À vérifier`, `Vérifié`, `Erreur`, `Non applicable` | Relever la date ; pour un lien vérifié, conserver son adresse et préciser le résultat. |
| Test fonctionnel | `Non testé`, `En cours`, `OK`, `OK avec écarts`, `KO`, `Non applicable` | Indiquer la date, l'environnement, la version exacte et un lien vers le rapport. Sans preuve, utiliser `Non testé`. |

Une page de présentation d'un produit n'est pas forcément une fiche d'installation. `Partiel` doit expliquer ce qui manque ; `Non applicable` doit être justifié. Les états du tableau logiciel reflètent les fiches sources à la date indiquée, pas nécessairement leur état actuel.

## 4. Registre des nouveautés

Ajouter une ligne par sujet ou logiciel **et par cible/version** lorsque les procédures diffèrent. Si un lien n'existe pas encore, écrire `À créer` plutôt qu'un faux lien. Ne renseigner aucun secret ni donnée réelle de production.

| Sujet / logiciel | OS et version cible | Fiche simple | Fiche complète / installation | Documentation | Liens et sources | Test et preuve | Prochaine action |
|---|---|---|---|---|---|---|---|
| Aucun nouvel élément inscrit | — | — | — | — | — | — | Ajouter une ligne lors du prochain besoin. |

Pour chaque élément, conserver dans une note ou un rapport lié : date de contrôle, version exacte, source officielle, résultat observé, limites, écarts et retour arrière. Utiliser le [journal de test](../03-qualite-tests/liste-controle-tests-fiches-simples.md#3-journal-dun-test-à-recopier-pour-chaque-fiche) pour une fiche simple.

## 5. Contrôle avant publication

- [ ] Le sujet, l'OS, la version, les prérequis et les limites sont indiqués.
- [ ] Les fiches existantes ou à créer sont identifiées et reliées.
- [ ] Les sources d'installation et les liens ont été vérifiés ; la date et les échecs sont notés.
- [ ] Les commandes, les résultats attendus et le retour arrière sont documentés lorsque le sujet le nécessite.
- [ ] Le test est consigné avec sa preuve, ou reste explicitement `Non testé`.
- [ ] Les index et le registre ont été mis à jour ; les changements ne contiennent pas de secrets.

Depuis la racine du dépôt, lancer le contrôle documentaire existant :

```bash
python3 tools/pack-master/pack-master.py check
```

Ce contrôle vérifie la structure et les liens locaux ; il n'exécute pas les procédures, ne teste pas les URL externes et ne garantit pas la compatibilité avec un OS.
