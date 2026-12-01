import pytest

from gestion_notes.__main__ import main
from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)

def test_moyenne_liste_vide():
    with pytest.raises(ValueError, match="aucune note"):
        moyenne([])

def test_cli_avertit_pour_un_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr()
    assert "Abena" in sortie.out
    assert "Gaston" not in sortie.out
    assert "Gaston" in sortie.err

def test_cli_affiche_les_statistiques(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(
        "Abena;12;12\nBella;8;8\nCarine;16;16\n",
        encoding="utf-8",
    )

    main([str(fichier)])

    sortie = capsys.readouterr().out

    assert "Moyenne de la promotion : 12.00" in sortie
    assert "Médiane                 : 12.00" in sortie
    assert "Écart (max - min)       : 8.00" in sortie
    assert "Taux de réussite        : 67%" in sortie


def test_mention_excellent():
    assert mention(17.99) == "Très bien"
    assert mention(18) == "Excellent"
    assert mention(20) == "Excellent"
