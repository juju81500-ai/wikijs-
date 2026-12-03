# TSSR — Exploiter DHCP : graphique

- **Environnement** : serveur DHCP Windows Server 2022 ou 2025, domaine AD et réseau de laboratoire
- **Catégorie** : services réseau / DHCP
- **Tags** : `tssr`, `windows-server`, `dhcp`, `gui`

## Objectif et variables

Créer et activer une étendue IPv4 sur un serveur DHCP déjà installé et autorisé dans AD. Exemple : serveur `DHCP01.ad.example.com`, sous-réseau `192.0.2.0/24`, plage `192.0.2.100–192.0.2.150`, passerelle `192.0.2.1`, DNS AD `192.0.2.10`. Adapter les valeurs et utiliser un réseau isolé sans DHCP concurrent.

## Étapes

1. Ouvrir **Gestionnaire de serveur → Outils → DHCP**, développer `DHCP01` puis **IPv4**. Vérifier que le serveur est autorisé et actif.
2. Clic droit sur **IPv4 → Nouvelle étendue**. Nommer l'étendue, saisir le début, la fin et le masque `/24`.
3. Ajouter les exclusions nécessaires et choisir la durée du bail selon le laboratoire.
4. Choisir de configurer les options : saisir le routeur, le nom de domaine et le serveur DNS AD selon les valeurs réelles.
5. Activer l'étendue dans l'assistant. Un client de test doit être configuré pour obtenir son adresse automatiquement.

## Validation et retour arrière

Dans **Baux d'adresses**, vérifier le bail du client ; sur celui-ci exécuter `ipconfig /all` et contrôler adresse, serveur DHCP, DNS et passerelle. En cas d'erreur, désactiver l'étendue avant de corriger les paramètres ; ne pas supprimer des baux utilisés sans plan de changement.

## Référence

[Microsoft — DHCP dans Windows Server](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top)
