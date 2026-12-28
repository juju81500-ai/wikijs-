# FreePBX / Asterisk

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-freepbx-asterisk.md) · [Index](readme.md)

## Périmètre

FreePBX administre un système de téléphonie reposant sur Asterisk ; préserver configuration, sauvegardes et accès SIP.

## Versions et historique

La page officielle Asterisk donne **24.0.0 comme dernière LTS**, avec **23.6.0** et **22.12.0** comme autres branches publiées ; ces versions déjà listées restent les références courantes au 27 décembre 2026. **FreePBX 17** est la génération documentée, distincte du numéro Asterisk : [téléchargements et versions Asterisk](https://www.asterisk.org/downloads/) et [matrice de versions FreePBX](https://sangomakb.atlassian.net/wiki/spaces/FP/pages/653197359/FreePBX+Versions). Vérifier la combinaison supportée avant installation.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux : suivre la documentation d'installation Asterisk et la méthode FreePBX correspondant à la distribution retenue ; les deux composants ne sont pas interchangeables. Docker : aucune méthode officielle commune identifiée ici.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [déploiement FreePBX/Asterisk](../../02-fiches-completes/debian/12/installation-deploiement/13-telephonie-ip-freepbx-asterisk-20-debian-12.md)
- [préparer la téléphonie](../../01-fiches-simples/debian/12/vie-du-logiciel/freepbx-asterisk/fiche-simple-vm-debian-12-freepbx-preparer-telephonie.md)
- [installer selon la méthode supportée](../../01-fiches-simples/debian/12/vie-du-logiciel/freepbx-asterisk/fiche-simple-vm-debian-12-freepbx-installer-methode-supportee.md)
- [configurer les comptes et routes](../../01-fiches-simples/debian/12/vie-du-logiciel/freepbx-asterisk/fiche-simple-vm-debian-12-freepbx-configurer-base.md)
- [sécuriser le réseau et tester](../../01-fiches-simples/debian/12/vie-du-logiciel/freepbx-asterisk/fiche-simple-vm-debian-12-freepbx-configurer-reseau-tester.md)
- [sauvegarder/maintenir](../../01-fiches-simples/debian/12/vie-du-logiciel/freepbx-asterisk/fiche-simple-vm-debian-12-freepbx-sauvegarder-maintenir.md)

## Fiches et compatibilité

Le guide lié ci-dessus cible **Asterisk 20 / Debian 12**, mais ne fixe pas de version FreePBX. La [matrice officielle FreePBX](https://sangomakb.atlassian.net/wiki/spaces/FP/pages/653197359/FreePBX+Versions) indique FreePBX 17 sur Debian 12, avec Asterisk 18–23 proposés et 22 ciblé en LTS ; elle cite 23 en bêta pour les tests non productifs et classe FreePBX 18 / Debian 13 en alpha. La [matrice Asterisk](https://docs.asterisk.org/About-the-Project/Asterisk-Versions/) classe 18 en fin de vie. Une version proposée n'est donc pas nécessairement maintenue ni recommandée en production. Ces tableaux ne valident pas les commandes du guide : vérifier le support exact et l'installateur.

## Sources officielles

- [Installation Asterisk depuis les sources](https://docs.asterisk.org/Getting-Started/Installing-Asterisk/Installing-Asterisk-From-Source/)

- [Documentation Asterisk](https://docs.asterisk.org/)
- [Versions Asterisk](https://github.com/asterisk/asterisk/releases)
- [Documentation FreePBX](https://sangomakb.atlassian.net/wiki/spaces/FP/overview)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
