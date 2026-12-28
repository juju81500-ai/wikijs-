# HAProxy

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-logiciel-haproxy.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : la branche stable la plus récente est HAProxy [3.5.2](https://www.haproxy.org/#docs) ; la branche LTS courante est [3.4.11](https://www.haproxy.org/#docs). La 3.6-dev2 est en développement, pas une version de production. Les manuels 2.8 et 3.0 conservés ci-dessous sont des références historiques.

La référence ci-dessus est un repère au contrôle du 2026-12-27, pas une garantie de compatibilité ou de support. Vérifier la branche et le cycle de vie avant intervention.

## Installation et exploitation

Linux : paquets de distribution ou compilation selon le projet. Le [site HAProxy](https://www.haproxy.org/#docs) référence des images Docker Alpine et Debian ; vérifier tags et modalités de maintenance sur leur [fiche Docker Official Image](https://hub.docker.com/_/haproxy/) avant utilisation.

Tester la configuration et le basculement ; vérifier compatibilité TLS, modules et stratégie de rechargement.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [Fiche simple — installer et valider HAProxy avec Keepalived, Linux multi-OS](../../01-fiches-simples/transverses/multi-os/keepalived-haproxy/fiche-simple-vm-linux-keepalived-haproxy-installer-valider-haproxy.md)
- [Fiche simple — tester le basculement HAProxy / Keepalived, Linux multi-OS](../../01-fiches-simples/transverses/multi-os/keepalived-haproxy/fiche-simple-vm-linux-keepalived-haproxy-tester-basculement.md)

- [guide Keepalived + HAProxy](../../02-fiches-completes/transverses/multi-os/autres/08-haute-disponibilite-keepalived-vrrp-haproxy.md)
- [HAProxy](../../01-fiches-simples/logiciels/14-services-web-et-bases-de-donnees/fiche-simple-haproxy.md)
- [prérequis et limites](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-prerequis-limites.md)
- [installer](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-installer.md)
- [configurer](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-configurer.md)
- [sécuriser](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-securiser.md)
- [valider (recette)](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-valider.md)
- [sauvegarder / restaurer](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-sauvegarder-restaurer.md)
- [mise à jour et retour arrière](../../01-fiches-simples/debian/13/vie-du-logiciel/haproxy/fiche-simple-vm-debian-13-haproxy-mettre-a-jour.md)

## Sources officielles

- [Documentation et versions](https://www.haproxy.org/#docs)
- [Manuel 2.8](https://docs.haproxy.org/2.8/configuration.html)
- [Manuel 3.0](https://docs.haproxy.org/3.0/configuration.html)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
