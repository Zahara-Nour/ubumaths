"""Figures de « Vecteurs de l'espace · Pour aller plus loin » : coordonnées CALCULÉES.

figure(nom, en) rend le bloc ```figure exact ; PLACES dit quels blocs sont dans quel fichier, dans
l'ordre. Lancé directement, ce fichier réécrit les blocs (ou les repères @@FIG@@) dans les textes ;
assert_all.py vérifie que les textes contiennent exactement ces blocs.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import itertools
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent


def n(x):
    """Nombre écrit au centième, sans zéro inutile."""
    return f"{round(x, 2) + 0:g}"


def pt(nom, p, place, **style):
    s = "".join(f', {k}="{v}"' for k, v in style.items())
    return f'{nom} = point({n(p[0])}, {n(p[1])}, etiquette="{place}"{s})'


def cache(nom, p):
    return f"{nom} = point({n(p[0])}, {n(p[1])}, visible=faux)"


def seg(p, q, couleur, trait="", epaisseur=0):
    s = f', trait="{trait}"' if trait else ""
    s += f", epaisseur={epaisseur}" if epaisseur else ""
    return f'segment({p}, {q}, couleur="{couleur}"{s})'


def fois(k, p):
    return tuple(k * x for x in p)


def comb(*termes):
    """Combinaison linéaire : comb((s, p), (t, q), …)."""
    return tuple(sum(s * p[i] for s, p in termes) for i in range(len(termes[0][1])))


def bloc(fenetre, taille, description, lignes):
    f = " ; ".join(n(x) for x in fenetre)
    return "\n".join(["```figure", f"fenetre: {f}", f"taille: {taille}", f"description: {description}", "---", *lignes, "```"])


# ---------- P02 : points K, L, M de Desargues à partir de a, b, c
def desargues(A, B, C, a, b, c):
    al, be, ga = a / (1 - a), b / (1 - b), c / (1 - c)
    K = fois(1 / (al - be), comb((al, A), (-be, B)))
    L = fois(1 / (be - ga), comb((be, B), (-ga, C)))
    M = fois(1 / (ga - al), comb((ga, C), (-al, A)))
    return K, L, M


# Dans l'espace : O à l'origine, (x ; y) dans la feuille, troisième coordonnée vers l'observateur.
# Le dessin est la projection (x ; y) : le sommet B est devant, [AC] et [A'C'] derrière les faces.
ESP = {"A": (-0.8, -2.7, 0.0), "B": (1.2, -3.7, 1.5), "C": (3.8, -2.5, 0.0)}
RAP_ESP = (2.25, 1.75, 1.4)
# Dans le plan (question du cas particulier)
PLAN = {"A": (2.0, 2.0), "B": (2.0, 1.0), "C": (3.0, 1.0)}
RAP_PLAN = (2, 3, 1.5)


def config(S, r):
    A, B, C = S["A"], S["B"], S["C"]
    P = {"O": fois(0, A), "A": A, "B": B, "C": C}
    P |= {"A'": fois(r[0], A), "B'": fois(r[1], B), "C'": fois(r[2], C)}
    P["K"], P["L"], P["M"] = desargues(A, B, C, *r)
    return P


def desargues_espace(en, corrige):
    P = config(ESP, RAP_ESP)
    places = {"O": "haut", "A": "gauche", "B": "bas-gauche", "C": "haut-droite", "A'": "bas-gauche", "B'": "bas", "C'": "bas-droite"}
    lignes = [pt(k, P[k], v) for k, v in places.items()]
    if corrige:
        lignes[3] = pt("C", P["C"], "haut")  # [CL) passe en haut à droite
        lignes += [pt(k, P[k], "droite", couleur="vert") for k in "KLM"]
        bas, haut = comb((1.1, P["K"]), (-0.1, P["L"])), comb((1.1, P["L"]), (-0.1, P["K"]))
        lignes += [cache("D1", bas), cache("D2", haut), seg("D1", "D2", "vert", epaisseur=2)]
        lignes += [seg("B", "K", "bleu", "pointilles"), seg("B'", "K", "orange", "pointilles")]
        lignes += [seg("C", "L", "bleu", "pointilles"), seg("C'", "L", "orange", "pointilles")]
        lignes += [seg("C", "M", "bleu", "pointilles"), seg("C'", "M", "orange", "pointilles")]
    lignes += [seg("O", s + "'", "gris") for s in "ABC"]
    for p, coul in (("", "bleu"), ("'", "orange")):
        lignes += [seg("A" + p, "B" + p, coul, epaisseur=2), seg("B" + p, "C" + p, coul, epaisseur=2)]
        lignes.append(seg("A" + p, "C" + p, coul, "tirets", 2))
    if en:
        d = "Three lines through a point O, drawn in perspective. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines."
        d += " The extended sides meet at K, L and M, which lie on a green line." if corrige else ""
    else:
        d = "Trois droites passant par un point O, dessinées en perspective. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites."
        d += " Les côtés prolongés se coupent en K, L et M, qui sont sur une droite verte." if corrige else ""
    fen = (-3, 10, -8.2, 1.2) if corrige else (-3, 6.6, -7.6, 1)
    return bloc(fen, "grande" if corrige else "moyenne", d, lignes)


def desargues_plan(en, corrige):
    P = config(PLAN, RAP_PLAN)
    places = {"O": "bas-gauche", "A": "haut-gauche", "B": "haut-gauche", "C": "bas-droite", "A'": "haut-droite", "B'": "droite", "C'": "bas-droite"}
    if corrige:
        places["C"] = "bas"
    lignes = [pt(k, P[k], v) for k, v in places.items()]
    if corrige:
        lignes += [pt("K", P["K"], "haut-droite", couleur="vert"), pt("L", P["L"], "bas-gauche", couleur="vert")]
        lignes.append(pt("M", P["M"], "droite", couleur="vert"))
        haut, bas = comb((1.1, P["K"]), (-0.1, P["M"])), comb((1.1, P["M"]), (-0.1, P["K"]))
        lignes += [cache("D1", haut), cache("D2", bas), seg("D1", "D2", "vert", epaisseur=2)]
        lignes += [seg("A", "K", "bleu", "pointilles"), seg("A'", "K", "orange", "pointilles")]
        lignes += [seg("C", "L", "bleu", "pointilles"), seg("C'", "L", "orange", "pointilles")]
        lignes += [seg("C", "M", "bleu", "pointilles"), seg("C'", "M", "orange", "pointilles")]
    lignes += [seg("O", s + "'", "gris") for s in "ABC"]
    for p, coul in (("", "bleu"), ("'", "orange")):
        lignes += [seg(x + p, y + p, coul, epaisseur=2) for x, y in ("AB", "BC", "CA")]
    if en:
        d = "In the plane, three lines through O. Triangle ABC, in blue, and triangle A'B'C', in orange, have their vertices on these three lines."
        d += " The extended sides meet at K, L and M, which lie on a green line." if corrige else ""
    else:
        d = "Dans le plan, trois droites passant par O. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites."
        d += " Les côtés prolongés se coupent en K, L et M, qui sont sur une droite verte." if corrige else ""
    fen = (-0.8, 7, -2, 6) if corrige else (-0.8, 7, -0.6, 4.6)
    return bloc(fen, "grande" if corrige else "moyenne", d, lignes)


# ---------- P03 : l'hypercube, un vecteur du dessin par direction (octogone régulier arrondi)
DIR = ((2.9, 1.2), (1.2, 2.9), (-1.2, 2.9), (-2.9, 1.2))
COUL = ("bleu", "orange", "vert", "noir")
SOMMETS = list(itertools.product((0, 1), repeat=4))
IMAGE = {s: comb(*zip(s, DIR)) for s in SOMMETS}
ARETES = [(s, s[:i] + (1,) + s[i + 1 :], i) for i in range(4) for s in SOMMETS if s[i] == 0]
NOMS = {(0, 0, 0, 0): ("O", "bas"), (1, 0, 0, 0): ("A", "bas-droite"), (0, 1, 0, 0): ("B", "bas-droite")}
NOMS |= {(0, 0, 1, 0): ("C", "bas-gauche"), (0, 0, 0, 1): ("D", "bas-gauche")}
AUTRES = {(1, 0, 1, 0): ("M", "droite"), (1, 1, 0, 1): ("N", "haut-droite")}


def hypercube(en, corrige):
    noms = dict(NOMS)
    lignes = [pt(noms[s][0], IMAGE[s], noms[s][1]) for s in NOMS]
    if corrige:
        noms |= AUTRES
        lignes += [pt(noms[s][0], IMAGE[s], noms[s][1], couleur="rouge") for s in AUTRES]
    nom = {}
    for s in SOMMETS:
        if s in noms:
            nom[s] = noms[s][0]
        else:
            nom[s] = "S" + "".join(map(str, s))
            lignes.append(pt(nom[s], IMAGE[s], "aucune"))
    origine = (0, 0, 0, 0)
    for s, t, i in ARETES:
        lignes.append(seg(nom[s], nom[t], COUL[i], epaisseur=4 if s == origine else 0))
    if en:
        d = "Drawing of the hypercube: 16 vertices and 32 edges in four colours, one for each direction. Four thicker edges start from O, at the bottom, and end at A, B, C and D."
        d += " The points M and N are marked." if corrige else ""
    else:
        d = "Dessin de l'hypercube : 16 sommets et 32 arêtes de quatre couleurs, une par direction. Quatre arêtes plus épaisses partent de O, en bas, et arrivent en A, B, C et D."
        d += " Les points M et N sont marqués." if corrige else ""
    return bloc((-5, 5, -0.9, 8.7), "grande", d, lignes)


FIGURES = {"espace": desargues_espace, "plan": desargues_plan, "hyper": hypercube}
PLACES = {"P02": ("espace", "plan"), "P03": ("hyper",)}


def blocs(dossier, cle):
    """Blocs attendus dans <dossier>/<cle>.md, dans l'ordre."""
    en, corrige = "en" in dossier.split("-"), dossier.startswith("sol")
    return [FIGURES[f](en, corrige) for f in PLACES.get(cle[:3], ())]


def ecrire():
    for dossier in ("md", "sol", "en", "sol-en"):
        for f in sorted((ICI / dossier).glob("*.md")):
            attendus = iter(blocs(dossier, f.stem))

            def remplace(m):
                return "\n".join(m[1] + x for x in next(attendus).split("\n"))

            texte = f.read_text(encoding="utf8")
            texte = re.sub(r"^( *)(?:@@FIG@@$|```figure\n.*?^\1```$)", remplace, texte, flags=re.S | re.M)
            assert next(attendus, None) is None, f"figure manquante dans {f}"
            f.write_text(texte, encoding="utf8")


if __name__ == "__main__":
    ecrire()
