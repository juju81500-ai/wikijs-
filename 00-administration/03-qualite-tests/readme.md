# Qualité et tests

[Retour à l'administration](../readme.md)

## Préparer les contrôles

- [Liste de contrôle des fiches simples](liste-controle-tests-fiches-simples.md).
- [Matrice de contrôle des fiches complètes et questions-réponses](matrice-controle-fiches-completes-et-questions-reponses.md).
- [Utilisation manuelle des VM avec VS Code](utilisation-manuelle-vm-vscode.md).

## Consulter les résultats

Chaque rapport décrit son périmètre et ses limites ; il ne valide pas toutes les fiches.

- [Contrôle statique des fiches](rapport-test-statique-fiches.md).
- [Test réel sur Debian 12 en laboratoire](rapport-test-reel-debian-12-laboratoire.md).
- [Tests du wiki, de Debian 13 et d'Ubuntu 24.04](rapport-tests-wiki-debian-13-ubuntu-24-04.md).

## Outils

- [verify-wiki.py](verify-wiki.py) : contrôles structurels.
- [check-links.py](check-links.py) : contrôle des liens Markdown relatifs.
- [Pack Master](../../tools/pack-master/readme.md) : lance les contrôles du pack.

Depuis la racine du dépôt :

```bash
python3 tools/pack-master/pack-master.py check
```
