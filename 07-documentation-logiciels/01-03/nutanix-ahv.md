# Nutanix AHV

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-nutanix-ahv.md) · [Index](readme.md)

## Versions et historique

Le portail officiel AHV charge son catalogue dynamiquement et n'a pas permis de confirmer une version courante exploitable lors du contrôle du 27 décembre 2026. La référence de version est donc **non confirmée** ; ne pas utiliser AHV 6.7 / AOS 6.7, cité précédemment pour une fonctionnalité, comme indication de dernière version.

- [Historique, versions ou notes de l'éditeur](https://portal.nutanix.com/page/documents/list?type=software&filterKey=software&filterVal=AHV).
## Installation et exploitation

Utiliser les guides éditeur correspondant au matériel, à la version AHV et à AOS ; contrôler compatibilité, licences et micrologiciels.

- [Guide ou portail officiel](https://portal.nutanix.com/page/documents/list?type=software&filterKey=software&filterVal=AHV).

**Limites :** Appliance/hyperviseur propriétaire : pas d'installation Docker ou système générique vérifiée ; portail potentiellement soumis à authentification.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [Guide complet Nutanix AHV : cluster, Prism et première VM](../../02-fiches-completes/transverses/multi-os/installation-deploiement/deploiement-nutanix-ahv-cluster-et-premiere-vm.md) : versions AOS/AHV non fixées, validation sur cible absente.

La [fiche produit simple](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-nutanix-ahv.md) est le seul lien simple identifié ici ; aucune procédure simple d'installation dédiée repérée. Le repère AHV 20220304.10055 avec AOS 6.7 ne prouve qu'une association pour la fonction citée, pas une matrice générale. Confirmer tout couple ancien ou récent avec l'éditeur ; installation non testée.
