"""Export du classement."""
import csv
import json

from .notes import mention


def exporter_csv(lignes, chemin):
    """Écrit le classement [(rang, nom, moyenne)] dans un fichier CSV."""
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        sortie = csv.writer(f, delimiter=";")
        sortie.writerow(["rang", "nom", "moyenne", "mention"])
        for rang, nom, moy in lignes:
            sortie.writerow([rang, nom, f"{moy:.2f}", mention(moy)])


def exporter_json(lignes, chemin):
    """Écrit le classement [(rang, nom, moyenne)] dans un fichier JSON."""
    classement = [
        {"rang": rang, "nom": nom, "moyenne": moy, "mention": mention(moy)}
        for rang, nom, moy in lignes
    ]
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(classement, fichier, ensure_ascii=False, indent=2)
