# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

```bash
python -m venv .venv
# Windows (Git Bash) : source .venv/Scripts/activate
# Linux / macOS      : source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
python -m gestion_notes donnees/exemple.csv --tri nom
python -m gestion_notes donnees/exemple.csv --tri moyenne
```

Le tri par moyenne décroissante est utilisé par défaut. `--tri nom` trie les
lignes par ordre alphabétique en conservant le rang obtenu par moyenne.
Le tri choisi s'applique aussi à l'export CSV.

## Tests

```bash
pytest
ruff check .
```

## Site du projet

Le site est disponible sur [GitHub Pages](https://group6-gestion-notes.github.io/gestion-notes/).

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.
