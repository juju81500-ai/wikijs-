# VMware / Omnissa Horizon

- **Tags** : `logiciels`, `versions`, `installation`

**Suivi des versions : 2026-12**

[Fiche produit existante](../../01-fiches-simples/logiciels/13-poste-de-travail-et-vdi/fiche-logiciel-vmware-horizon.md) · [Index des familles 12–15](readme.md)

## Versions et historique

Contrôle du 2026-12-27 : Horizon est désormais documenté par Omnissa ; les branches VMware Horizon 7/8 ne sont pas interchangeables avec les versions actuelles. Le portail officiel consulté ne permet pas de confirmer le dernier numéro de version : référence précise non confirmée. Vérifier les notes de version Omnissa correspondant aux composants installés.

La version précise n’étant pas confirmée, vérifier auprès d’Omnissa les notes de version, composants et matrices de support applicables.

## Installation et exploitation

Installer les composants sur les systèmes et appliances pris en charge par la version ; consulter la documentation Omnissa. Docker : méthode non vérifiée.

Les fiches locales visent Windows Server 2022, sans fixer de branche Horizon. Le portail Omnissa a refusé la consultation automatique (HTTP 403) : la compatibilité de chaque composant et des versions historiques Horizon 7/8 avec cet OS reste à confirmer auprès d'Omnissa.

Contrôler compatibilité hyperviseur, agents, certificats, passerelle et licences avant changement.

Avant toute opération : vérifier les prérequis officiels, les droits et licences, préparer une sauvegarde testée et un retour arrière. Après installation, contrôler le service, ses journaux et l’accès autorisé. Les liens « latest » ou « stable » changent avec le temps ; sélectionner la documentation de la version cible.

## Procédures existantes dans le pack

- [prérequis et limites VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-prerequis-limites.md)
- [installer VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-installer.md)
- [configurer VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-configurer.md)
- [sécuriser VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-securiser.md)
- [valider VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-valider.md)
- [sauvegarder et restaurer VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-sauvegarder-restaurer.md)
- [mettre à jour et revenir en arrière VMware Horizon](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/vmware-horizon/fiche-simple-windows-server-2022-vmware-horizon-mise-a-jour-retour-arriere.md)

## Sources officielles

- [Portail documentation Omnissa](https://docs.omnissa.com/)

Sources consultées le 12 décembre 2026 ; vérifier les liens et prérequis avant utilisation.
