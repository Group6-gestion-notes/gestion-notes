from gestion_notes.__main__ import main


def test_affiche_le_resultat_admis_ou_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Alice;12\nBenoit;8\n", encoding="utf-8")

    main([str(fichier)])

    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].endswith("Admis")
    assert lignes[1].endswith("Ajourné")
