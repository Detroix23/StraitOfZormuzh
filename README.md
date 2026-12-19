# La défense du _Détroit de Zormuzh_.
_Nuit du Code._

> [!warning]  
> Toute ressemblance à quelque événement, personnes, organisations, serait purement fortuite.

## Thème.

![Title : the Strait of Zormuzh.](resources/images/Title1.png)

Informations générales.
- **Équipe** : Le _Samossad_.
- **Thème** : Tower défense.
- **Scénario** :
> Nos ennemis volent nos ressources et fuient par le détroit de Zormuzh !
> Défendez à tout prix le passage grâce à notre glorieux arsenal.
- **Commandes**:
    - Utilisez la souris-radar pour placer des protections patriotiques.
    - Click gauche pour sélectionner et confirmer le déploiement.

Apercu.

![Apercu : nos drones pourfendent fièrement les impérialistes envahisseurs.](resources/images/Game1.1.png)

## Execution.

**Prérequis**:
- `pyxel`
- `mypy` (dev)
- `ruff` (dev)

**Lancer le script**,
depuis la racine du projet:

Avec `uv` (recommandé).
```bash
uv run src/game
```

Avec Python classique.
1. Utiliser un environment virtuel :
```bash
py -m venv .venv

# Windows.
.venv/Scripts/activate
# Linux.
source ./venv/bin/activate
```
2. Installer le script localement :
```bash
py -m pip install --editable .
```
3. Lancer le projet :
```bash
py src/game

# Ou avec `pyxel`:
pyxel run src/game/__main__.py

# Si le jeu est déjà en package, avec `pyxel`:
pyxel play <game-file-name>.pyxapp
```
