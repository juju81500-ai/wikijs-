# AlmaLinux

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-almalinux.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Au contrôle du 2026-12-27, les versions mineures les plus récentes sont AlmaLinux 10.3 et 9.9 (toutes deux publiées le 2026-11-16) ; les branches 8, 9 et 10 ont des cycles de support distincts. La branche mineure précédente cesse d'être maintenue au lancement de la suivante. [Notes de version officielles](https://wiki.almalinux.org/release-notes/).

## Installation et mise en service

Pour un serveur, choisir l'ISO correspondant à l'architecture, vérifier son intégrité et suivre l'installateur. Pour un conteneur, l'image AlmaLinux publiée sur Docker Hub fournit un environnement utilisateur, pas un système complet démarré comme une VM.

## Limites et précautions

Sauvegarder et vérifier l'éligibilité avant toute migration depuis une autre distribution. Ne pas confondre compatibilité applicative et support éditeur.

## Procédures du pack liées depuis la fiche

- [Fiche complète transversale — différences RHEL / AlmaLinux par rapport à Rocky Linux 9](../../02-fiches-completes/transverses/multi-os/installation-deploiement/complement-rhel-almalinux-par-rapport-a-rocky-linux-9.md) ; cette comparaison ne valide pas les branches AlmaLinux 8 ou 10. Installation non testée.
- [AlmaLinux](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-simple-almalinux.md)
- [inventaire differences](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/almalinux/fiche-simple-vm-rocky-9-almalinux-inventaire-differences.md)
- [convergence rocky alma](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/almalinux/fiche-simple-vm-rocky-9-almalinux-convergence-rocky-alma.md)
- [elevate](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/almalinux/fiche-simple-vm-rocky-9-almalinux-elevate.md)
- [verification apres transition](../../01-fiches-simples/rocky-linux/9/vie-du-logiciel/almalinux/fiche-simple-vm-rocky-9-almalinux-verification-apres-transition.md)
- [Cycle de vie Rocky Linux 9](../../01-fiches-simples/rocky-linux/9/vie-du-systeme/cycle-de-vie-50-etapes.md)
- [Fiche système — récupération de l’image Rocky 9](../../01-fiches-simples/rocky-linux/9/vie-du-systeme/fiche-simple-vm-rocky-linux-9-vie-systeme-02-recuperation-de-l-image.md)
- [Fiche système — mise à jour initiale Rocky 9](../../01-fiches-simples/rocky-linux/9/vie-du-systeme/fiche-simple-vm-rocky-linux-9-vie-systeme-20-mise-a-jour-initiale.md)
- [Fiche système — mises à jour et inventaire](../../01-fiches-simples/rocky-linux/9/vie-du-systeme/fiches-par-theme/securite/fiche-simple-vm-rocky-9-securite-hardening-mises-a-jour-inventaire.md)
- [Fiche d’entrée Rocky Linux](../../01-fiches-simples/logiciels/05-systemes-annuaires-et-services/fiche-logiciel-rocky-linux.md)

## Sources officielles

- [Notes et historique](https://wiki.almalinux.org/release-notes/)
- [Installation](https://wiki.almalinux.org/documentation/installation-guide.html)
- [Image Docker](https://hub.docker.com/_/almalinux)
