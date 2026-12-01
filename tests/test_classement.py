from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_ex_aequo_par_ordre_alphabetique():
    etudiants = {
        "Daouda": [12, 14],
        "Carine": [16, 18],
        "Abena": [13, 13],
        "Binta": [9, 8],
    }
    assert classer(etudiants) == [
        (1, "Carine", 17),
        (2, "Abena", 13),
        (3, "Daouda", 13),
        (4, "Binta", 8.5),
    ]
