"""Génère le site GitHub Pages du projet dans _site/.

Usage : python outils/construire_site.py
La version vient du dernier tag (git describe), la liste des changements des
messages de commit depuis le tag précédent, l'équipe du fichier EQUIPE.md.
En local comme dans GitHub Actions, le dépôt doit être cloné avec ses tags
(actions/checkout avec fetch-depth: 0).
"""
import datetime
import html
import os
import shutil
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "_site"
TYPES = {"feat": "Nouveautés", "fix": "Corrections", "docs": "Documentation"}


def git(*args):
    r = subprocess.run(["git", *args], cwd=RACINE, capture_output=True, text=True, check=False)
    return r.stdout.strip() if r.returncode == 0 else ""


def version_et_precedente():
    tags = git("tag", "--list", "v*", "--sort=-v:refname").split()
    if not tags:
        return "version de développement", ""
    return tags[0], (tags[1] if len(tags) > 1 else "")


def changements(version, precedente):
    if not version.startswith("v"):
        intervalle = ["HEAD"]
    else:
        intervalle = [f"{precedente}..{version}"] if precedente else [version]
    sujets = git("log", *intervalle, "--no-merges", "--pretty=%s").splitlines()
    groupes = {}
    for s in sujets:
        type_ = s.split(":", 1)[0].split("(", 1)[0].rstrip("!")
        groupes.setdefault(TYPES.get(type_, "Autres changements"), []).append(s)
    if not groupes:
        return "<p>Aucun changement enregistré.</p>"
    blocs = []
    for titre in list(TYPES.values()) + ["Autres changements"]:
        if titre in groupes:
            items = "".join(f"<li><code>{html.escape(s)}</code></li>" for s in groupes[titre])
            blocs.append(f"<h3>{titre}</h3><ul>{items}</ul>")
    return "\n".join(blocs)


def equipe():
    texte = (RACINE / "EQUIPE.md").read_text(encoding="utf-8")
    lignes = [ligne for ligne in texte.splitlines() if ligne.startswith("|")]
    if len(lignes) < 3:
        return "<p>Équipe non renseignée.</p>"
    cellules = [[html.escape(c.strip()) for c in ligne.strip("|").split("|")] for ligne in lignes]
    entete, donnees = cellules[0], [c for c in cellules[2:] if any(c)]
    th = "".join(f"<th>{c}</th>" for c in entete)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in ligne) + "</tr>" for ligne in donnees)
    return f"<table><tr>{th}</tr>{trs}</table>"


def tableau_notes():
    """Présente les données d'exemple avec les calculs de l'application."""
    sys.path.insert(0, str(RACINE))
    from gestion_notes.classement import classer
    from gestion_notes.lecture import lire_csv
    from gestion_notes.notes import admis, mention

    etudiants = lire_csv(RACINE / "donnees" / "exemple.csv")
    etudiants = {nom: notes for nom, notes in etudiants.items() if notes}
    if not etudiants:
        return "<p>Aucune note disponible dans les données d’exemple.</p>"
    lignes = []
    for rang, nom, moy in classer(etudiants):
        notes = " · ".join(f"{note:g}" for note in etudiants[nom])
        statut = "Admis" if admis(moy) else "Ajourné"
        classe = "admis" if admis(moy) else "ajourne"
        lignes.append(
            f'<tr><td>{rang}</td><th scope="row">{html.escape(nom)}</th>'
            f'<td>{html.escape(notes)}</td><td class="moyenne">{moy:.2f}</td>'
            f'<td>{html.escape(mention(moy))}</td>'
            f'<td><span class="statut {classe}">{statut}</span></td></tr>'
        )
    return (
        '<div class="tableau-notes" role="region" aria-label="Notes des étudiants" '
        'tabindex="0"><table><caption>Notes sur 20 — données d’exemple</caption>'
        '<thead><tr><th scope="col">Rang</th><th scope="col">Nom</th>'
        '<th scope="col">Notes</th><th scope="col">Moyenne / 20</th>'
        '<th scope="col">Mention</th><th scope="col">Résultat</th></tr></thead>'
        '<tbody>' + "".join(lignes) + '</tbody></table></div>'
    )


def main():
    version, precedente = version_et_precedente()
    depot = os.environ.get("GITHUB_REPOSITORY", "organisation/depot")
    valeurs = {
        "VERSION": html.escape(version),
        "URL_RELEASE": f"https://github.com/{depot}/releases/latest",
        "CHANGEMENTS": changements(version, precedente),
        "EQUIPE": equipe(),
        "NOTES": tableau_notes(),
        "DATE": datetime.datetime.now(datetime.timezone.utc).strftime("%d/%m/%Y"),
        "COMMIT": git("rev-parse", "--short", "HEAD"),
    }
    page = (RACINE / "site" / "index.html").read_text(encoding="utf-8")
    for cle, val in valeurs.items():
        page = page.replace("{{" + cle + "}}", val)
    shutil.rmtree(SORTIE, ignore_errors=True)
    SORTIE.mkdir()
    (SORTIE / "index.html").write_text(page, encoding="utf-8")
    shutil.copy(RACINE / "site" / "style.css", SORTIE / "style.css")
    print(f"Site généré dans {SORTIE} (version {version})")


if __name__ == "__main__":
    main()
