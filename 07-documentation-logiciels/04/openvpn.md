# OpenVPN

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-logiciel-openvpn.md) · [Index](readme.md)

## Périmètre

VPN : distinguer OpenVPN Community, client et Access Server avant de choisir la documentation.

## Versions et historique

Pour OpenVPN Community, la branche courante est **2.7.10** et la branche 2.6 reçoit **2.6.24** ; cette dernière remplace 2.6.23. Sources directes : [2.7.10](https://github.com/OpenVPN/openvpn/releases/tag/v2.7.10) et [2.6.24](https://github.com/OpenVPN/openvpn/releases/tag/v2.6.24). Access Server est un produit distinct : sa référence de version actuelle est non confirmée ici, consulter son portail officiel.

Lorsqu’elles sont disponibles, les archives et notes ci-dessous permettent de rechercher d’autres versions, y compris anciennes ; elles ne garantissent ni disponibilité des binaires ni support actuel. Vérifier édition, correctifs, fin de maintenance et chemin de mise à niveau avant utilisation.

## Installation et mise en service

Linux, Windows et macOS : utiliser les paquets communautaires correspondant au système ou suivre la procédure Access Server distincte. Sauvegarder PKI et configuration ; aucune méthode Docker commune n'est déduite pour les deux produits.

Avant déploiement : inventorier système, architecture et dépendances, vérifier intégrité et provenance du paquet, préparer sauvegarde et retour arrière. Après installation : limiter les accès, appliquer les correctifs compatibles et valider sur un périmètre pilote.

## Procédures du pack liées depuis la fiche

- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-prerequis-limites.md)
- [installation](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-installer.md)
- [configuration](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-configurer.md)
- [sécurisation](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-securiser.md)
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-valider.md)
- [sauvegarde/restauration](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-sauvegarder-restaurer.md)
- [mise à jour/retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/openvpn/fiche-simple-vm-debian-13-openvpn-mise-a-jour-retour-arriere.md)
- [Ubuntu 24-04 — prérequis et limites](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-prerequis-limites.md)
- [Ubuntu 24-04 — installation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-installer.md)
- [Ubuntu 24-04 — configuration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-configurer.md)
- [Ubuntu 24-04 — sécurisation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-securiser.md)
- [Ubuntu 24-04 — validation](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-valider.md)
- [Ubuntu 24-04 — sauvegarde/restauration](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-sauvegarder-restaurer.md)
- [Ubuntu 24-04 — mise à jour/retour arrière](../../01-fiches-simples/ubuntu/24-04/vie-du-logiciel/openvpn/fiche-simple-vm-ubuntu-24-04-openvpn-mise-a-jour-retour-arriere.md)
- [Rocky Linux 9 — prérequis et limites](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-prerequis-limites.md)
- [Rocky Linux 9 — installation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-installer.md)
- [Rocky Linux 9 — configuration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-configurer.md)
- [Rocky Linux 9 — sécurisation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-securiser.md)
- [Rocky Linux 9 — validation](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-valider.md)
- [Rocky Linux 9 — sauvegarde/restauration](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-sauvegarder-restaurer.md)
- [Rocky Linux 9 — mise à jour/retour arrière](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/openvpn/fiche-simple-vm-rocky-9-openvpn-mise-a-jour-retour-arriere.md)
- [Windows 11 — prérequis et limites](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-prerequis-limites.md)
- [Windows 11 — installation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-installer.md)
- [Windows 11 — configuration](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-configurer.md)
- [Windows 11 — sécurisation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-securiser.md)
- [Windows 11 — validation](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-valider.md)
- [Windows 11 — sauvegarde/restauration](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-sauvegarder-restaurer.md)
- [Windows 11 — mise à jour/retour arrière](../../01-fiches-simples/windows/client-11/vie-du-logiciel/openvpn/fiche-simple-windows-client-11-openvpn-mise-a-jour-retour-arriere.md)

## Fiche complémentaire et limites

- [Sommaire simple OpenVPN Community, serveur Debian 13](../../01-fiches-simples/logiciels/04-reseau-et-cybersecurite/fiche-simple-openvpn.md) : version à relever ; les étapes liées ci-dessus comprennent aussi Ubuntu 24.04, Rocky Linux 9 et client Windows 11 selon leur libellé.
- La série Community 2.6 n'est pas Access Server 2.x/3.x : certificats, configuration et migration doivent être vérifiés pour l'édition et la version réelles. Aucun guide complet dédié n'a été identifié dans le pack.

## Sources officielles

- [Téléchargements communautaires](https://openvpn.net/community-downloads/)
- [Versions Community](https://github.com/OpenVPN/openvpn/releases)
- [Administration Access Server](https://openvpn.net/as-docs/)

Contrôle des sources : 27 décembre 2026. Les pages dynamiques et les portails sous contrat peuvent limiter les accès automatisés ; une absence de méthode ci-dessus ne prouve pas son inexistence.
