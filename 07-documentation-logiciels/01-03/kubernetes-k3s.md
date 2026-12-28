# Kubernetes / K3s

**Suivi des versions : 2026-12**

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-logiciel-kubernetes-k3s.md) · [Index](readme.md)

## Versions et historique

Derniers repères publiés : **Kubernetes 1.38.0** et **K3s v1.37.4+k3s1** (basé sur Kubernetes 1.37.4). K3s suit son propre calendrier : son mineur courant n'est pas nécessairement celui de Kubernetes amont.

- [Kubernetes 1.38.0](https://github.com/kubernetes/kubernetes/releases/tag/v1.38.0).
- [K3s v1.37.4+k3s1](https://github.com/k3s-io/k3s/releases/tag/v1.37.4%2Bk3s1).
- [Historique, versions ou notes de l'éditeur](https://kubernetes.io/releases/).
## Installation et exploitation

Pour kubeadm préparer machines et runtime compatible puis initialiser le cluster ; pour K3s suivre séparément les prérequis et le guide K3s.

- [Guide ou portail officiel](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
- [Versions K3s](https://github.com/k3s-io/k3s/releases).
- [Installer K3s](https://docs.k3s.io/installation).
- [Notes K3s 1.37](https://docs.k3s.io/release-notes/v1.37.X).

**Limites :** Kubernetes et K3s ont des cycles distincts ; un poste Windows n'est pas assimilable à un plan de contrôle Linux. Kubernetes ne s'installe pas comme simple application Docker.

Avant déploiement, vérifier les prérequis officiels de la version choisie, préparer sauvegarde et retour arrière, isoler les secrets et valider le service sur un pilote.

## Procédures présentes dans le pack

- [Guide complet kubeadm — Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/89-deploiement-cluster-kubernetes-kubeadm-debian-13.md).
- [Guide complet K3s — Debian 13](../../02-fiches-completes/debian/13/installation-deploiement/14-orchestration-cluster-k3s-kubernetes-debian-13.md).
- [Kubernetes / K3s](../../01-fiches-simples/logiciels/03-virtualisation-et-conteneurisation/fiche-simple-kubernetes-k3s.md).
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-cadrer.md).
- [préparation/sauvegarde](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-sauvegarder-preparer.md).
- [runtime](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-installer-runtime.md).
- [paquets](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-installer-paquets.md).
- [plan de contrôle](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-initialiser.md).
- [workers](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-ajouter-workers.md).
- [validation](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-valider-cluster.md).
- [sauvegarde/mise à jour](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-sauvegarde-mise-a-jour.md).
- [durcissement](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-kubeadm-durcir.md).
- [cadrage](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-k3s-cadrer.md).
- [installation du nœud de laboratoire](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-k3s-installer-noeud-lab.md).
- [ajout de nœuds et applications](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-k3s-ajouter-noeuds-applications.md).
- [sécurité et supervision](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-k3s-securiser-surveiller.md).
- [maintenance/reprise](../../01-fiches-simples/debian/13/vie-du-logiciel/kubernetes-k3s/fiche-simple-vm-debian-13-k3s-maintenance-reprise.md).

**Portée :** kubeadm et K3s sont deux déploiements distincts ; les guides ciblent Debian 13, sans garantir toute version du produit sur cet OS. Les [prérequis K3s](https://docs.k3s.io/installation/requirements) mentionnent Linux et les architectures x86_64, armhf et arm64, mais pas une certification Debian 13 précise. La [politique Kubernetes](https://kubernetes.io/releases/version-skew-policy/) limite notamment les écarts entre kubelet et API server ; ne pas sauter ces contrôles lors d'une migration ancienne/nouvelle. Installations non testées.
