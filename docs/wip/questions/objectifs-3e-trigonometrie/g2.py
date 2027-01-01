"""Écrit les 9 modèles neufs du groupe « Calculer une longueur » (objectifs 5 à 8).

Usage : python3 docs/wip/questions/objectifs-3e-trigonometrie/g2.py scripts/questions/3-objectifs-trigonometrie-longueurs
"""
import sys

from commun import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], LONG, G))

# --- 5 : trouver une longueur dans une égalité -----------------------------------------------------------------------


def egalite(f, nom, haut):
    F, A = f_de(f, 'b'), f'\\{f}({deg("{{b}}")})'
    x = f'k*{F}' if haut else f'k/{F}'
    faux = [(f'k/{F}' if haut else f'k*{F}', 'Division au lieu de multiplication' if haut else 'Multiplication au lieu de division',
             f'{nom} est au {"numérateur : on multiplie" if haut else "dénominateur : on divise"}, on ne {"divise" if haut else "multiplie"} pas.'),
            (f'k*{f_de(f, "b", False)}' if haut else f'k/{f_de(f, "b", False)}', *RADIANS)]
    eg = q(nom, '{{k}}') if haut else q('{{k}}', nom)
    return variation(f'On sait que ${A}={eg}$ et que ${nom}$ est une longueur en centimètres.\n\nCalcule la longueur ${nom}$ arrondie au dixième.\n\n${nom}\\approx ?~\\unit{{cm}}$',
                     [var('b', '20..70'), var('k', '3..15')], [reponse(x, faux)],
                     [f'La longueur cherchée est au {"numérateur : on multiplie les deux membres par" if haut else "dénominateur : avec un produit en croix, on divise"} {"${{k}}$ pour la trouver." if haut else "${{k}}$ par " + NOM[f] + " de l" + chr(39) + "angle."}',
                      f'$${nom}={"{{k}}" + chr(92) + "times" + A if haut else q("{{k}}", A)}$$', environ(nom, x, 'cm') + ' en réglant la calculatrice en degrés.'],
                     'Écris l\'égalité comme une égalité de deux quotients, puis fais un produit en croix. Vérifie que la calculatrice est en degrés.', conditions(x, faux))


modele('O5a-egalite-numerateur', 'Trouver une longueur dans une égalité avec cos, sin ou tan : cas 1', 'La longueur est au numérateur.', '3-061',
       [egalite('cos', 'AB', True), egalite('sin', 'RT', True), egalite('tan', 'EG', True)], delay=60)
modele('O5b-egalite-denominateur', 'Trouver une longueur dans une égalité avec cos, sin ou tan : cas 2', 'La longueur est au dénominateur.', '3-061',
       [egalite('cos', 'BC', False), egalite('sin', 'ST', False), egalite('tan', 'EF', False)], level=2, delay=75)

# --- 6 : un côté de l'angle droit --------------------------------------------------------------------------------------
modele('O6a-cote-hypotenuse-connue', 'Calculer un côté de l\'angle droit : cas 1', 'L\'hypoténuse est connue.', '3-061', [
    longueur('cos', L1, 'adj', 15, -1), longueur('sin', L2, 'opp', 200, 1), longueur('cos', L3, 'adj', 180, -1, 'm'), longueur('sin', L4, 'opp', 110, 1, 'm')], delay=120)
modele('O6b-cote-oppose-tangente', 'Calculer un côté de l\'angle droit : cas 2', 'Le côté adjacent est connu, on cherche le côté opposé.', '3-061', [
    longueur('tan', L5, 'opp', 0, 1), longueur('tan', L1, 'opp', 160, 1), longueur('tan', L2, 'opp', -40, 1, 'm')], delay=120)
modele('O6c-cote-adjacent-tangente', 'Calculer un côté de l\'angle droit : cas 3', 'Le côté opposé est connu, on cherche le côté adjacent.', '3-061', [
    longueur('tan', L6, 'adj', 180, -1), longueur('tan', L3, 'adj', 30, -1), longueur('tan', L4, 'adj', 230, 1, 'm')], level=2, delay=120)

# --- 7 : l'hypoténuse ----------------------------------------------------------------------------------------------------
modele('O7a-hypotenuse-figure', 'Calculer l\'hypoténuse : cas 1', 'Avec une figure.', '3-061', [
    longueur('cos', L2, 'hyp', 0, 1), longueur('sin', L1, 'hyp', 200, 1), longueur('cos', L6, 'hyp', 115, 1, 'm'), longueur('sin', L5, 'hyp', 180, -1, 'm')], level=2, delay=120)
modele('O7b-hypotenuse-sans-figure', 'Calculer l\'hypoténuse : cas 2', 'Sans figure.', '3-061', [
    longueur('cos', L1, 'hyp', 0, 1, figure=False), longueur('sin', L3, 'hyp', 180, -1, figure=False), longueur('cos', L4, 'hyp', 20, 1, 'm', figure=False),
    longueur('sin', L2, 'hyp', 160, -1, 'm', figure=False)], level=2, delay=150)

# --- 8 : deux triangles rectangles ------------------------------------------------------------------------------------------
GARDE = 'Garde les valeurs exactes dans la calculatrice jusqu\'au dernier calcul.'
TOT = ('Arrondi trop tôt', 'Tu as arrondi la première longueur avant de continuer. Garde sa valeur exacte dans la calculatrice.')
SOM = 'Calcule d\'abord la longueur commune aux deux triangles. Tu pourras ensuite travailler dans l\'autre triangle.'


def rad(x):
    return f'({x})*\\pi/180'


def avec_hauteur(noms, b, c, marques):
    """Triangle ABC quelconque, [BC] horizontal, hauteur [AH] ; angles `b` en B et `c` en C, en degrés."""
    a, s, t, h = noms
    H = f'8/(1/tan({rad(b)})+1/tan({rad(c)}))'
    X = f'1+({H})/tan({rad(b)})'
    l = [f'{s} = point(1, 1, etiquette="bas-gauche")', f'{t} = point(9, 1, etiquette="bas-droite")', f'{a} = point({arr(X)}, {arr("1+" + H)}, etiquette="haut")',
         f'{h} = point({arr(X)}, 1, etiquette="bas")', f'segment({s}, {t})', f'segment({s}, {a})', f'segment({a}, {t})', f'segment({a}, {h})',
         f'angle({t}, {h}, {a}, marque="carre")', *([f'angle({t}, {s}, {a})'] if s in marques else []), *([f'angle({a}, {t}, {s})'] if t in marques else [])]
    return bloc(l, f'Triangle {a}{s}{t}, {h} pied de la hauteur issue de {a}.', '6.8'), [f'{H} <= 5', f'{H} >= 2', f'{b} <= 70', f'{c} <= 70', f'{c} >= 22']


def eventail(noms):
    """ABC rectangle en B, ACD rectangle en C, angles `b` et `c` en A."""
    a, b, c, d = noms
    L = '7.4'
    pts = [(b, f'1+{L}*cos({rad("c")})*cos({rad("b")})', '1', 'bas'), (c, f'1+{L}*cos({rad("c")})*cos({rad("b")})', f'1+{L}*cos({rad("c")})*sin({rad("b")})', 'droite'),
           (d, f'1+{L}*cos({rad("b+c")})', f'1+{L}*sin({rad("b+c")})', 'haut')]
    l = [f'{a} = point(1, 1, etiquette="bas-gauche")'] + [f'{n} = point({arr(x)}, {arr(y)}, etiquette="{e}")' for n, x, y, e in pts]
    l += [f'segment({a}, {b})', f'segment({b}, {c})', f'segment({a}, {c})', f'segment({c}, {d})', f'segment({a}, {d})', f'angle({a}, {b}, {c}, marque="carre")', f'angle({a}, {c}, {d}, marque="carre")',
          f'angle({b}, {a}, {c})', f'angle({c}, {a}, {d})']
    return bloc(l, f'Triangle {a}{b}{c} rectangle en {b} et triangle {a}{c}{d} rectangle en {c}, accolés par [{a}{c}].', '8.8')


def deux(texte, donnees, fig, nom, variables, x, faux, tot, etapes, cond):
    return variation(f'{texte} On donne :\n\n{donnees}\n\n{fig}\n\nCalcule la longueur ${nom}$ arrondie au dixième. {GARDE}\n\n${nom}\\approx ?~\\unit{{cm}}$', variables,
                     [reponse(x, faux, libres=[(tot, *TOT)])], etapes, SOM, [*conditions(x, faux), *cond])


PIED = 'Dans le triangle ${}{}{}$ ci-dessous, ${}$ est le pied de la hauteur issue de ${}$ sur la figure.'
fig1, c1 = avec_hauteur('ABCH', 'b', 'c', 'BC')
K, S, CC = f'k*sin({rad("b")})', f'sin({rad("c")})', f'cos({rad("c")})'
x1 = f'{K}/{S}'
v1 = deux(PIED.format(*'ABCHA'), puces(long('AB', '{{k}}') + f' et $\\widehat{{ABC}}={deg("{{b}}")}$', f'$\\widehat{{ACB}}={deg("{{c}}")}$'), fig1, 'AC',
          [var('b', '25..60'), var('c', '25..60'), var('k', '4..15')], x1,
          [(K, 'Calcul arrêté trop tôt', 'C\'est la longueur AH. Il reste à calculer AC dans le triangle ACH.'),
           (f'{K}*{S}', 'Multiplication au lieu de division', 'La première étape est juste. Ensuite, AC est l\'hypoténuse du triangle ACH : elle est au dénominateur, on divise.'),
           (f'{K}/{CC}', 'Cosinus au lieu de sinus', 'Dans le triangle ACH, AH est le côté opposé à l\'angle connu : il faut le sinus.')],
          f'round(10*{K})/10/{S}',
          ['Le côté $[AH]$ est commun aux deux triangles rectangles $ABH$ et $ACH$ de la figure.',
           f'$$\\sin\\widehat{{ABH}}={q("AH", "AB")}$$', f'$$AH={{{{k}}}}\\times\\sin({deg("{{b}}")})\\approx {E(f"round(1000*{K})/1000")}$$',
           f'$$\\sin\\widehat{{ACH}}={q("AH", "AC")}$$', f'$$AC={q("AH", chr(92) + "sin(" + deg("{{c}}") + ")")}$$', environ('AC', x1, 'cm') + ' au dixième près.'],
          [*c1, 'abs(b-c) >= 4'])
CB, CD = f'cos({rad("b")})', f'cos({rad("c")})'
x2 = f'k/{CB}/{CD}'
v2 = deux('Le triangle $ABC$ est rectangle en $B$ et le triangle $ACD$ est rectangle en $C$ sur cette figure.',
          puces(long('AB', '{{k}}') + f' et $\\widehat{{BAC}}={deg("{{b}}")}$', f'$\\widehat{{CAD}}={deg("{{c}}")}$'), eventail('ABCD'), 'AD',
          [var('b', '22..42'), var('c', '22..42'), var('k', '4..12')], x2,
          [(f'k/{CB}', 'Calcul arrêté trop tôt', 'C\'est la longueur AC. Il reste à calculer AD dans le triangle ACD.'),
           (f'k/cos({rad("b+c")})', 'Angles ajoutés', 'Tu as ajouté les deux angles, comme si le triangle ABD était rectangle en B. Passe par AC, le côté commun.'),
           (f'k*{CB}*{CD}', 'Multiplication au lieu de division', 'À chaque étape, la longueur cherchée est l\'hypoténuse : elle est au dénominateur, on divise.')],
          f'round(10*k/{CB})/10/{CD}',
          ['Le côté $[AC]$ est commun aux deux triangles rectangles $ABC$ et $ACD$ de la figure.',
           f'$$\\cos\\widehat{{BAC}}={q("AB", "AC")}$$', f'$$AC={q("{{k}}", chr(92) + "cos(" + deg("{{b}}") + ")")}\\approx {E(f"round(1000*k/{CB})/1000")}$$',
           f'$$\\cos\\widehat{{CAD}}={q("AC", "AD")}$$', f'$$AD={q("AC", chr(92) + "cos(" + deg("{{c}}") + ")")}$$', environ('AD', x2, 'cm') + ' au dixième près.'],
          ['b+c >= 50', 'b+c <= 76'])
modele('O8a-deux-triangles-trigo', 'Calculer une longueur avec deux triangles rectangles : cas 1', 'Trigonométrie dans les deux triangles.', '3-061', [v1, v2], level=3, delay=240)

fig3, c3 = avec_hauteur('ABCH', 'b', f'atan({K}/m)*180/\\pi', 'B')
x3 = f'sqrt(({K})*({K})+m*m)'
v3 = deux(PIED.format(*'ABCHA'), puces(long('AB', '{{k}}') + f' et $\\widehat{{ABC}}={deg("{{b}}")}$', long('HC', '{{m}}').replace('HC', 'CH')), fig3, 'AC',
          [var('b', '25..65'), var('k', '5..14'), var('m', '4..12')], x3,
          [(K, 'Calcul arrêté trop tôt', 'C\'est la longueur AH. Il reste à calculer AC dans le triangle ACH.'),
           (f'{K}+m', 'Somme au lieu de Pythagore', 'Dans un triangle rectangle, on n\'ajoute pas les longueurs : ce sont leurs carrés qui s\'ajoutent.')],
          f'sqrt(round(10*{K})/10*round(10*{K})/10+m*m)',
          ['Le côté $[AH]$ est commun aux deux triangles rectangles $ABH$ et $ACH$ de la figure.',
           f'$$\\sin\\widehat{{ABH}}={q("AH", "AB")}$$', f'$$AH={{{{k}}}}\\times\\sin({deg("{{b}}")})\\approx {E(f"round(1000*{K})/1000")}$$',
           'Le triangle $ACH$ est rectangle en $H$ et on y connaît maintenant deux côtés. Avec le théorème de Pythagore :', f'$$AC^2=AH^2+{{{{m}}}}^2$$', environ('AC', x3, 'cm') + ' au dixième près.'], c3)
T4 = f'k*tan({rad("b")})'
fig4, c4 = avec_hauteur('RSTH', 'b', f'asin({T4}/m)*180/\\pi', 'S')
x4 = f'sqrt(m*m-({T4})*({T4}))'
v4 = deux(PIED.format(*'RSTHR'), puces(long('HS', '{{k}}') + f' et $\\widehat{{RST}}={deg("{{b}}")}$', long('RT', '{{m}}')), fig4, 'HT',
          [var('b', '25..60'), var('k', '4..10'), var('m', '6..16')], x4,
          [(T4, 'Calcul arrêté trop tôt', 'C\'est la longueur HR. Il reste à calculer HT dans le triangle RHT.'),
           (f'sqrt(m*m+({T4})*({T4}))', 'Somme des carrés', 'RT est l\'hypoténuse du triangle RHT : pour trouver un autre côté, on soustrait les carrés.'),
           (f'm-{T4}', 'Différence au lieu de Pythagore', 'Dans un triangle rectangle, on ne soustrait pas les longueurs : ce sont leurs carrés qu\'on soustrait.')],
          f'sqrt(m*m-round(10*{T4})/10*round(10*{T4})/10)',
          ['Le côté $[HR]$ est commun aux deux triangles rectangles $RSH$ et $RTH$ de la figure.',
           f'$$\\tan\\widehat{{RSH}}={q("HR", "HS")}$$', f'$$HR={{{{k}}}}\\times\\tan({deg("{{b}}")})\\approx {E(f"round(1000*{T4})/1000")}$$',
           'Le triangle $RTH$ est rectangle en $H$ et son hypoténuse est $[RT]$ ici. Avec le théorème de Pythagore :', f'$$HT^2={{{{m}}}}^2-HR^2$$', environ('HT', x4, 'cm') + ' au dixième près.'],
          [f'm-{T4} >= 1', *c4])
modele('O8b-deux-triangles-pythagore', 'Calculer une longueur avec deux triangles rectangles : cas 2', 'Trigonométrie, puis Pythagore.', '3-061', [v3, v4], level=3, delay=240)
