import json

from gestion_notes.__main__ import main


def test_option_json_exporte_le_classement(tmp_path):
    notes = tmp_path / "notes.csv"
    sortie = tmp_path / "classement.json"
    notes.write_text("Alice;12\n", encoding="utf-8")

    main([str(notes), "--json", str(sortie)])

    assert json.loads(sortie.read_text(encoding="utf-8")) == [
        {"rang": 1, "nom": "Alice", "moyenne": 12.0, "mention": "Assez bien"}
    ]
