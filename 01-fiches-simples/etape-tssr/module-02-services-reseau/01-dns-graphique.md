# TSSR — Exploiter DNS : graphique

- **Environnement** : Windows Server 2022 ou 2025, DNS installé sur un contrôleur de domaine de laboratoire
- **Catégorie** : services réseau / DNS
- **Tags** : `tssr`, `windows-server`, `dns`, `gui`

## Objectif et variables

Créer une zone directe intégrée à AD et un enregistrement A de test. Adapter les valeurs du [laboratoire](../readme.md#laboratoire-commun) : zone `lab.ad.example.com`, nom `srv-test`, adresse `192.0.2.20`. L'adresse doit être celle d'une machine de test réelle. Compte autorisé à administrer DNS requis.

## Étapes

1. **Gestionnaire de serveur → Outils → DNS**. Développer le serveur puis **Zones de recherche directe**.
2. Clic droit → **Nouvelle zone**. Choisir **Zone principale** et cocher **Stocker la zone dans Active Directory**.
3. Choisir la réplication vers tous les serveurs DNS du domaine, nommer la zone `lab.ad.example.com`, puis choisir **Autoriser uniquement les mises à jour dynamiques sécurisées**. Terminer l'assistant.
4. Clic droit sur la nouvelle zone → **Nouvel hôte (A ou AAAA)**. Nom `srv-test`, adresse du serveur de test ; laisser la création de PTR décochée si aucune zone inverse adaptée n'existe. Cliquer sur **Ajouter un hôte**.
5. Depuis un poste configuré pour utiliser le DNS AD, interroger `srv-test.lab.ad.example.com` avec `nslookup` et vérifier l'adresse renvoyée.

## Validation et retour arrière

La réponse doit provenir du DNS prévu et contenir l'adresse attendue. Si nécessaire, supprimer uniquement l'hôte de test, puis la zone de laboratoire après vérification de son absence d'utilisation. Ne pas supprimer la zone du domaine AD.

## Référence

[Microsoft — DNS sur Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
