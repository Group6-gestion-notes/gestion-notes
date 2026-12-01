import csv

import pytest

from gestion_notes.__main__ import main


def test_affiche_le_resultat_admis_ou_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Alice;12\nBenoit;8\n", encoding="utf-8")

    main([str(fichier)])

    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].endswith("Admis")
    assert lignes[1].endswith("Ajourné")


@pytest.mark.parametrize("tri", [None, "moyenne", "nom"])
def test_tri_cli(tmp_path, capsys, tri):
    source = tmp_path / "notes.csv"
    source.write_text("Zoe;18;18\nAlice;12;12\nBinta;8;8\n", encoding="utf-8")
    export = tmp_path / "classement.csv"
    arguments = [str(source), "--export", str(export)]
    if tri is not None:
        arguments.extend(["--tri", tri])

    main(arguments)

    attendu = ["Alice", "Binta", "Zoe"] if tri == "nom" else ["Zoe", "Alice", "Binta"]
    lignes = capsys.readouterr().out.splitlines()[:3]
    assert [ligne.split()[1] for ligne in lignes] == attendu
    with export.open(encoding="utf-8", newline="") as fichier:
        donnees = list(csv.DictReader(fichier, delimiter=";"))
    assert [ligne["nom"] for ligne in donnees] == attendu
    assert {ligne["nom"]: ligne["rang"] for ligne in donnees} == {
        "Zoe": "1", "Alice": "2", "Binta": "3"
    }


def test_tri_invalide():
    with pytest.raises(SystemExit) as erreur:
        main(["notes.csv", "--tri", "invalide"])
    assert erreur.value.code == 2
