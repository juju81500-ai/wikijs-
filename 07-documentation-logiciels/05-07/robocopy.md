# Robocopy

- **Tags** : `logiciels`, `versions`, `installation`

[Fiche produit existante](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-logiciel-robocopy.md) · [Index](readme.md)

## Versions et historique

**Suivi des versions : 2026-12**

Robocopy est un outil intégré à Windows, pas un produit publié avec une série de versions autonome : Microsoft ne fournit pas de numéro de version Robocopy indépendant. Ses options et correctifs dépendent de la version et de la maintenance de Windows ; contrôle effectué le 2026-12-27. [Référence Microsoft Robocopy](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy).

## Installation et mise en service

Utiliser la commande fournie par Windows depuis une console adaptée et lire l'aide Microsoft pour les options et codes de retour.

## Limites et précautions

Une synchronisation n'est pas automatiquement une sauvegarde historique. Tester sans modification avec /L ; /MIR peut supprimer des fichiers dans la destination. Docker non applicable à l'installation de l'outil hôte.

## Procédures du pack liées depuis la fiche

- [Fiche complète — copie et sauvegarde Robocopy sur Windows Server 2022](../../02-fiches-completes/windows/server-2022/autres/93-copie-sauvegarde-fichiers-robocopy-windows-server-2022.md) ; les fiches opérationnelles suivantes visent aussi Server 2022. Options des autres versions à vérifier dans l'aide locale ; copie et restauration non testées ici.
- [Robocopy](../../01-fiches-simples/logiciels/07-sauvegarde-restauration-et-pra-pca/fiche-simple-robocopy.md)
- [périmètre et limites](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-perimetre.md)
- [préparer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-preparer.md)
- [prévisualiser (mode par défaut)](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-previsualiser.md)
- [exécuter la copie sans suppression](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-copie.md)
- [modes destructifs (avec approbation)](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-modes-destructifs.md)
- [valider et restaurer](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-valider-restaurer.md)
- [retour arrière](../../01-fiches-simples/windows/server-2022/vie-du-logiciel/robocopy/fiche-simple-vm-windows-server-2022-robocopy-retour-arriere.md)

## Sources officielles

- [Référence et systèmes concernés](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy)
