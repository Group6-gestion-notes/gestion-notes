"""Statistiques simples sur une liste de notes."""

from .notes import admis


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def moyenne_promotion(moyennes):
    """Moyenne des moyennes de la promotion, arrondie à 2 décimales."""
    if not moyennes:
        raise ValueError("Impossible de calculer les statistiques : aucune moyenne.")
    return round(sum(moyennes) / len(moyennes), 2)


def taux_reussite(moyennes):
    """Part des admis (entre 0 et 1) parmi les moyennes données."""
    if not moyennes:
        raise ValueError("Impossible de calculer les statistiques : aucune moyenne.")
    return sum(1 for m in moyennes if admis(m)) / len(moyennes)
