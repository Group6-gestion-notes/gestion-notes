import pytest

from gestion_notes.stats import (
    ecart,
    mediane,
    moyenne_promotion,
    taux_reussite,
)


def test_ecart():
    assert ecart([8, 12, 17]) == 9


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11


def test_moyenne_promotion():
    assert moyenne_promotion([10, 12, 14]) == 12
    assert moyenne_promotion([9, 10]) == 9.5


def test_taux_reussite():
    assert taux_reussite([8, 10, 12, 14]) == 0.75
    assert taux_reussite([5, 9.99]) == 0


def test_taux_reussite_tous_admis():
    assert taux_reussite([10, 15]) == 1


def test_stats_liste_vide():
    with pytest.raises(ValueError, match="aucune moyenne"):
        moyenne_promotion([])

    with pytest.raises(ValueError, match="aucune moyenne"):
        taux_reussite([])
