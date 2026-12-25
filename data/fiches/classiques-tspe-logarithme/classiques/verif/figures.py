"""Blocs ```figure de la fiche (règles à calcul, manche de guitare) : abscisses CALCULÉES.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/, en/, sol/, sol-en/ les blocs
```figure existants, dans l'ordre. `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
Unité des règles : 10 unités de figure = la longueur d'une règle (25 cm). Unité du manche : 5 cm.
"""

import re
import sys
from math import log10
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
MARGE = 0.55  # la règle dépasse un peu ses traits 1 et 10


def pt(x, y):
    return f"point({round(x, 3) + 0:g}, {round(y, 3) + 0:g}, visible=faux)"


def seg(x1, y1, x2, y2, options):
    return f"segment({pt(x1, y1)}, {pt(x2, y2)}, {options})"


def bloc(fenetre, description, lignes):
    corps = "\n".join(lignes)
    return f"```figure\nfenetre: {fenetre}\ntaille: grande\ndescription: {description}\n---\n{corps}\n```"


def regle(decalage, y0, sens, couleur):
    """Une règle de longueur 10 : cadre (avec marge), puis traits de 1 à 10 partant du bord de contact."""
    y1 = y0 + 1.1 * sens
    d, trait = decalage, f'couleur="{couleur}"'
    lignes = [
        seg(d - MARGE, y0, d + 10 + MARGE, y0, trait),
        seg(d - MARGE, y1, d + 10 + MARGE, y1, trait),
        seg(d - MARGE, y0, d - MARGE, y1, trait),
        seg(d + 10 + MARGE, y0, d + 10 + MARGE, y1, trait),
    ]
    for n in range(1, 11):
        x = d + 10 * log10(n)
        lignes.append(seg(x, y0, x, y0 + 0.45 * sens, trait))
        ecart = 0.18 if n == 10 else 0  # « 10 » décalé : il toucherait le « 9 »
        lignes.append(f'texte({round(x + ecart, 3):g}, {round(y0 + 0.75 * sens, 3):g}, "{n}", couleur="{couleur}")')
    return lignes


def regles(decalage, marques, noms, description):
    """Règle fixe en bas (bleue), règle mobile en haut (rouge), décalée ; marques orange aux abscisses données."""
    gauche, droite = min(0, decalage), max(10, decalage + 10)
    lignes = regle(0, 0, -1, "bleu") + regle(decalage, 0.08, 1, "rouge")
    for x in marques:
        lignes.append(seg(x, -0.45, x, 0.53, 'couleur="orange", epaisseur=4'))
    fixe, mobile = noms
    lignes.append(f'texte(5, -1.6, "{fixe}", couleur="bleu")')
    lignes.append(f'texte({round(decalage + 5, 3):g}, 1.7, "{mobile}", couleur="rouge")')
    return bloc(f"{round(gauche - 0.7, 2):g} ; {round(droite + 0.7, 2):g} ; -1.9 ; 2.1", description, lignes)


NOMS = {False: ("règle fixe", "règle mobile"), True: ("fixed rule", "sliding rule")}


def exemple(en=False):
    d = (
        "Two rules touching along an edge, each graduated from 1 to 10 with marks that get closer and closer together. "
        "The 1 of the sliding rule, on top, is opposite the 2 of the fixed rule, below."
        if en
        else "Deux règles accolées, graduées chacune de 1 à 10 par des traits de plus en plus serrés. "
        "Le 1 de la règle mobile, en haut, est en face du 2 de la règle fixe, en bas."
    )
    return regles(10 * log10(2), [], NOMS[en], d)


def quatre_fois_cinq(en=False):
    d = (
        "The 10 of the sliding rule is opposite the 4 of the fixed rule. The 5 of the sliding rule is opposite the 2 of the fixed rule."
        if en
        else "Le 10 de la règle mobile est en face du 4 de la règle fixe. Le 5 de la règle mobile est en face du 2 de la règle fixe."
    )
    return regles(10 * log10(4) - 10, [10 * log10(2), 10 * log10(4)], NOMS[en], d)


def manche(en=False):
    d = (
        "A horizontal string 65 cm long, from the nut on the left to the bridge on the right. "
        "Frets 1 to 12 get closer and closer together; fret 12 is in the middle of the string."
        if en
        else "Une corde horizontale de 65 cm, du sillet à gauche au chevalet à droite. "
        "Les frettes 1 à 12 sont de plus en plus serrées ; la frette 12 est au milieu de la corde."
    )
    L = 13
    x = [L * (1 - 2 ** (-n / 12)) for n in range(13)]
    lignes = [
        seg(0, 0, 0, 1.2, 'couleur="noir", epaisseur=4'),
        seg(L, 0.2, L, 1, 'couleur="noir", epaisseur=4'),
        seg(0, 0, x[12], 0, 'couleur="gris"'),
        seg(0, 1.2, x[12], 1.2, 'couleur="gris"'),
        seg(0, 0.6, L, 0.6, 'couleur="bleu", epaisseur=2'),
    ]
    for n in range(1, 13):
        lignes.append(seg(x[n], 0, x[n], 1.2, 'couleur="orange"' + (", epaisseur=3" if n == 12 else "")))
        if n in (1, 3, 5, 7, 9, 12):  # les autres se toucheraient
            lignes.append(f'texte({round(x[n], 3):g}, -0.4, "{n}", couleur="orange")')
    sillet, chevalet = ("nut", "bridge") if en else ("sillet", "chevalet")
    lignes.append(f'texte(0.1, 1.6, "{sillet}", couleur="noir")')
    lignes.append(f'texte({L - 0.5}, 1.6, "{chevalet}", couleur="noir")')
    return bloc("-0.8 ; 13.6 ; -1.2 ; 2.5", d, lignes)


def attendus():
    """{fichier: [blocs]} dans l'ordre d'apparition."""
    r = {}
    for en, (enonce, corrige) in {False: ("md", "sol"), True: ("en", "sol-en")}.items():
        r[f"{enonce}/C03-guided"] = [exemple(en)]
        r[f"{enonce}/C03-autonomous"] = [exemple(en)]
        r[f"{corrige}/C03-guided"] = [quatre_fois_cinq(en)]
        r[f"{corrige}/C03-autonomous"] = [quatre_fois_cinq(en)]
        r[f"{corrige}/C02-guided"] = [manche(en)]
    return r


MOTIF = re.compile(r"^( *)```figure\n.*?^ *```$", re.S | re.M)


def ecrire():
    for nom, blocs in attendus().items():
        f = DIR / f"{nom}.md"
        suite = iter(blocs)

        def remplace(m):
            return "\n".join(m[1] + ligne for ligne in next(suite).split("\n"))

        texte, k = MOTIF.subn(remplace, f.read_text())
        assert k == len(blocs), f"{nom} : {k} blocs, {len(blocs)} attendus"
        f.write_text(texte)


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        for nom, blocs in attendus().items():
            print(f"== {nom}", *blocs, sep="\n")
