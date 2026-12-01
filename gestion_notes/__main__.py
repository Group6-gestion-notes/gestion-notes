"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""

import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import ecart, mediane, moyenne_promotion, taux_reussite


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="gestion_notes",
        description="Classement d'une promotion",
    )
    parser.add_argument(
        "fichier",
        help="fichier CSV de notes (nom;note1;note2;...)",
    )
    parser.add_argument(
        "--export",
        metavar="FICHIER",
        help="exporter le classement en CSV",
    )
    parser.add_argument(
        "--json",
        metavar="FICHIER",
        help="exporter le classement en JSON",
    )
    parser.add_argument(
        "--tri",
        choices=("nom", "moyenne"),
        default="moyenne",
        help="ordre des lignes : nom ou moyenne (par défaut)",
    )
    args = parser.parse_args(argv)

    etudiants = lire_csv(args.fichier)

    for nom, notes in etudiants.items():
        if not notes:
            print(
                f"Avertissement : {nom} n'a aucune note, il est ignoré du classement.",
                file=sys.stderr,
            )

    etudiants = {nom: notes for nom, notes in etudiants.items() if notes}
    lignes = classer(etudiants)
    if args.tri == "nom":
        lignes.sort(key=lambda ligne: ligne[1])

    for rang, nom, moy in lignes:
        resultat = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}  {resultat}")

    moyennes = [moy for _, _, moy in lignes]
    if moyennes:
        print()
        print(f"Moyenne de la promotion : {moyenne_promotion(moyennes):.2f}")
        print(f"Médiane                 : {mediane(moyennes):.2f}")
        print(f"Écart (max - min)       : {ecart(moyennes):.2f}")
        print(f"Taux de réussite        : {taux_reussite(moyennes):.0%}")

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if __name__ == "__main__":
    main()