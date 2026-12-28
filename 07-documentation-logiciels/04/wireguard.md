# WireGuard

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-wireguard.md) · [Index](readme.md)

## Périmètre

VPN : distinguer protocole, implémentation noyau et outils de configuration ; protéger clés privées et autorisations.

## Versions et historique

WireGuard n’a pas de numéro universel : module noyau, outils et paquets Android, iOS, Windows, macOS ou BSD évoluent séparément. La version exacte dépend de la plateforme et du canal ; la référence d’une version globale est non confirmée au 27 décembre 2026. Utiliser les références de la page officielle [Installation par plateforme](https://www.wireguard.com/install/) et du dépôt [wireguard-tools](https://git.zx2c4.com/wireguard-tools/).

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux, Windows et macOS : utiliser les instructions officielles par plateforme, puis créer les clés et pairs selon la politique locale. Un conteneur n'est pas nécessairement la méthode supportée par le système hôte.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-prerequis-limites.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-installer.md)
- [configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-configurer.md)
- [sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-securiser.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/wireguard/fiche-simple-vm-debian-13-wireguard-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-prerequis-limites.md)
- [Ubuntu 24-04 — installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-installer.md)
- [Ubuntu 24-04 — configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-configurer.md)
- [Ubuntu 24-04 — sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-securiser.md)
- [Ubuntu 24-04 — validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-valider.md)
- [Ubuntu 24-04 — sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/wireguard/fiche-simple-vm-ubuntu-24-04-wireguard-mise-a-jour-retour-arriere.md)
- [Rocky Linux 9 — prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-prerequis-limites.md)
- [Rocky Linux 9 — installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-installer.md)
- [Rocky Linux 9 — configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-configurer.md)
- [Rocky Linux 9 — sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-securiser.md)
- [Rocky Linux 9 — validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-valider.md)
- [Rocky Linux 9 — sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-sauvegarder-restaurer.md)
- [Rocky Linux 9 — mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/wireguard/fiche-simple-vm-rocky-9-wireguard-mise-a-jour-retour-arriere.md)
- [Windows 11 — prérequis et limites](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-prerequis-limites.md)
- [Windows 11 — installation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-installer.md)
- [Windows 11 — configuration](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-configurer.md)
- [Windows 11 — sécurisation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-securiser.md)
- [Windows 11 — validation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-valider.md)
- [Windows 11 — sauvegarde/restauration](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-sauvegarder-restaurer.md)
- [Windows 11 — mise à jour/retour arrière](../../01-fiches-simples/windows/client-11/vie-du-logiciel/wireguard/fiche-simple-windows-client-11-wireguard-mise-a-jour-retour-arriere.md)
- [WireGuard](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-wireguard.md)

## Fiche complémentaire et limites

- [Sommaire simple : WireGuard natif, Debian 13](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-wireguard.md). Les fiches ci-dessus déclinent aussi Ubuntu 24.04, Rocky Linux 9 et Windows 11.
- Les versions du noyau, des outils et du client sont distinctes ; vérifier module et paquet sur l'OS retenu. Aucun guide complet dédié n'a été identifié dans le pack.

## Sources officielles

- [Installation par plateforme](https://www.wireguard.com/install/)
- [Dépôt des outils](https://git.zx2c4.com/wireguard-tools/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
