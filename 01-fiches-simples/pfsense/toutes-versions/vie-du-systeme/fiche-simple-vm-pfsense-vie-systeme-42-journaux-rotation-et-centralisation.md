# Fiche_Simple_-_VM_pfSense_Vie_Systeme_42_Journaux_Rotation_Et_Centralisation

- **Environnement** : Pare-feu pfSense CE ([[Glossary:VM]] ou matériel)
- **OS / Version** : pfSense CE; étape 42 sur 50 de la vie du système
- **Catégorie** : vie du système / cycle de vie
- **Tags** : `pfsense`, `vie-du-systeme`, `cycle-de-vie`, `etape-42`

---

## Problème précis à résoudre

Centraliser et conserver les journaux.

## 1. Hors-Production (Lab / Test / POC)

1. Aller dans Status > System Logs > Settings > Enable Remote Logging, renseigner `IP_SYSLOG:514` et cocher les catégories.
   👉 Explication : `IP_SYSLOG` est le serveur de journaux; les événements sont envoyés en temps réel.

2. Régler la rétention locale (Log Rotation Size, nombre de fichiers) dans la même page.
   👉 Explication : évite de remplir le disque.

3. Contrôler en shell (pfSense CE 2.5.0 / Plus 21.02 et versions ultérieures) :
   ```sh
   ls -lh /var/log | head
   tail -5 /var/log/filter.log
   ```
   👉 Explication : liste les journaux et affiche les dernières lignes du pare-feu. Avant CE 2.5.0 / Plus 21.02, utiliser `clog /var/log/filter.log | tail -5` pour l'ancien format circulaire ([Netgate](https://docs.netgate.com/pfsense/en/latest/monitoring/logs/manage.html)).

## 2. Production — Contrôles

Conserver les journaux selon la politique de rétention (12 mois pour la traçabilité).

## 3. Production — Sécurité

Journaliser les règles de blocage et protéger le serveur de journaux.

## Validation et retour arrière

- **Validation** : Les événements arrivent sur le serveur `IP_SYSLOG`.
- **Retour arrière** : restaurer le snapshot ou la sauvegarde pris avant l'étape; consigner l'écart avant de poursuivre.

## Si le problème n'est pas résolu

- [Vie du système : les 50 étapes, tous OS](../../../../00-administration/01-gouvernance-architecture/vie-du-systeme.md)
- [Sommaire pfSense CE](./sommaire-vie-du-systeme-pfsense.md)
- [Documentation officielle](https://docs.netgate.com/pfsense/en/latest/)
