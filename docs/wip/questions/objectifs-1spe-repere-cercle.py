"""Écrit les 13 modèles neufs des objectifs « Équations de cercles » (11 à 17), géométrie repérée, 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-geometrie-reperee-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-repere-cercle.py scripts/questions/1spe-objectifs-repere-cercle
"""
import sys

from objectifs_repere_commun import C, CERCLE, COULEUR, F, OPTIONS, REPERE, au_choix, carre, carres, case_cercle, case_droite, cercle, cocher, developpe, dot, eq, eq_dev, erreurs_constante, fin, fr, groupe, moins, par_point, pt, racine, reponse, tape, tourne, variation, ve, vec, vides

m = groupe(sys.argv[1], CERCLE)
OM = '\\Omega'
FORME = 'Le cercle de centre $\\Omega(a\\,;\\,b)$ et de rayon $r$ a pour équation $(x-a)^2+(y-b)^2=r^2$.'
SIGNES = ('Signes du centre', 'On soustrait les coordonnées du centre : remplace $x$ et $y$ par ces coordonnées, les deux carrés doivent être nuls.')
CARRE = ('Rayon pas au carré', 'Le membre de droite est le carré du rayon, pas le rayon.')


def oppose(o):
    return tuple(-F(a) for a in o)


# --- Objectif 11 : centre et rayon ---------------------------------------------------------------------------------------------------
T11 = 'Écrire une équation d\'un cercle avec son centre et son rayon : cas %d'


def rayon11(o, r_ecrit, r2, r2_ecrit, faux):
    """`faux` : (membre de droite, nom, message)."""
    v = variation(REPERE + f'le cercle ${C}$ de centre {pt(OM, o)} et de rayon ${r_ecrit}$.\n\nUne équation de ${C}$ est $?$.', [], [case_cercle(o, r2, *((o, *x) for x in faux), (oppose(o), r2, *SIGNES))],
                  [FORME, f'Ici, $r^2={r2_ecrit}$.', f'Une équation de ${C}$ est ${COULEUR % cercle(o, r2.replace(".", "{,}"))}$.'], 'Que devient le rayon dans l\'équation ? Et les signes des coordonnées du centre ?')
    return v


V11A = [rayon11(o, r.replace('.', '{,}'), r2, f'{r.replace(".", "{,}")}^2={r2.replace(".", "{,}")}', [(r, *CARRE), (d, 'Double du rayon', 'Le carré du rayon, ce n\'est pas son double.')])
        for o, r, r2, d in [((3, -2), '4', '16', '8'), ((0, 5), '3', '9', '6'), ((-1, -4), '1.5', '2.25', '3'), ((-6, 1), '7', '49', '14'), ((2, 0), '0.5', '0.25', '1'), ((4, 3), '10', '100', '20')]]
m('O11a-rayon-entier', T11 % 1, 'Rayon entier ou décimal.', '1SPE-332', V11A, vides(V11A), delay=60, options=OPTIONS)
RACINE = ('Rayon pas au carré', 'Le membre de droite est le carré du rayon : élève la racine carrée au carré.')


def racine11(o, k, n):
    r2 = k * k * n
    faux = [(tape(r2), *RACINE), (str(n * n), 'Carré de trop', 'Le carré de la racine carrée d\'un nombre est ce nombre, pas son carré.')]
    if k > 1:
        faux += [(str(k * n), 'Facteur pas au carré', 'Élève aussi au carré le nombre écrit devant la racine.'), (str(n), 'Facteur oublié', 'Élève aussi au carré le nombre écrit devant la racine.')]
    return rayon11(o, racine(r2), str(r2), f'\\left({racine(r2)}\\right)^2=' + (f'{k}^2\\times{n}=' if k > 1 else '') + str(r2), faux)


V11B = [racine11(*x) for x in [((1, 2), 1, 5), ((-3, 4), 2, 3), ((0, -1), 1, 7), ((5, -2), 3, 2), ((-4, 0), 1, 10), ((-2, -5), 2, 5)]]
m('O11b-rayon-racine', T11 % 2, 'Rayon écrit avec une racine carrée.', '1SPE-332', V11B, vides(V11B), delay=75, options=OPTIONS)

# --- Objectif 12 : centre et point, ou diamètre -------------------------------------------------------------------------------------------
T12 = 'Écrire une équation d\'un cercle avec son centre et un de ses points, ou avec un de ses diamètres : cas %d'


def point12(o, a):
    w = moins(a, o)
    r2 = dot(w, w)
    return variation(REPERE + f'les points {pt(OM, o)} et {pt("A", a)}.\n\nUne équation du cercle de centre ${OM}$ passant par $A$ est $?$.', [],
                     [case_cercle(o, r2, (o, tape(r2), *CARRE), (a, r2, 'Mauvais centre', 'Tu as pris $A$ pour centre : c\'est un point du cercle.'), (oppose(o), r2, *SIGNES), (o, abs(w[0]) + abs(w[1]), 'Carrés oubliés', 'Pour la distance entre deux points, élève les deux différences au carré.'))],
                     [f'Le rayon est ${OM} A$, avec {ve("\\overrightarrow{\\Omega A}", w)}.', f'$r^2={OM} A^2={carres(w)}={fr(r2)}$.', f'Une équation du cercle est ${COULEUR % cercle(o, r2)}$.'], 'Quel segment est un rayon de ce cercle ? Calcule le carré de sa longueur.')


V12A = [point12(*x) for x in [((2, 1), (5, 5)), ((-1, 3), (1, 2)), ((0, -2), (3, 1)), ((4, -3), (-1, -1)), ((-2, -4), (-6, -3)), ((3, 0), (1, 6))]]
m('O12a-centre-et-point', T12 % 1, 'Centre et un point du cercle.', '1SPE-332', V12A, vides(V12A), delay=120, options=OPTIONS)


def diametre12(a, b):
    o, w = tuple(F(x + y) / 2 for x, y in zip(a, b)), moins(b, a)
    r2 = dot(w, w) / 4
    ra = moins(a, o)
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}.\n\nUne équation du cercle de diamètre $[AB]$ est $?$.', [],
                     [case_cercle(o, r2, (o, 4 * r2, 'Diamètre au lieu du rayon', 'Tu as pris la longueur du diamètre : le rayon en est la moitié.'), (o, 2 * r2, 'Moitié du carré', 'Le carré du rayon est le quart du carré du diamètre, pas sa moitié.'), (a, 4 * r2, 'Mauvais centre', 'Le centre est le milieu du diamètre, pas une de ses extrémités.'), (oppose(o), r2, *SIGNES), (o, tape(r2), *CARRE))],
                     [f'Le centre est le milieu de $[AB]$ : {pt("I", o)}.', f'Le rayon est $IA$, avec {ve(vec("IA"), ra)}, donc $r^2={carres(ra)}={fr(r2)}$.', f'Une équation du cercle est ${COULEUR % cercle(o, r2)}$.'], 'Où est le centre, si $[AB]$ est un diamètre ? Et combien mesure le rayon ?')


V12B = [diametre12(*x) for x in [((1, 2), (5, 4)), ((-3, 1), (3, 5)), ((-2, -1), (4, -7)), ((0, 6), (-4, 0)), ((2, -3), (6, 5)), ((-5, -2), (1, 0))]]
m('O12b-diametre', T12 % 2, 'Extrémités d\'un diamètre.', '1SPE-332', V12B, vides(V12B), delay=120, options=OPTIONS)

# --- Objectif 13 : lire le centre et le rayon ----------------------------------------------------------------------------------------------


def cases13(o, r2):
    """Centre (deux cases) et rayon."""
    s = lambda i: [(fr(-F(o[i])), 'Signe', 'Cherche la valeur qui annule le carré : c\'est la coordonnée du centre.')] if o[i] else []
    e = lambda i: [(fr(o[1 - i]), 'Coordonnées échangées', 'L\'abscisse du centre se lit avec $x$, son ordonnée avec $y$.')] if o[1 - i] != -o[i] else []
    return [reponse(fr(o[0]), *s(0), *e(0)), reponse(fr(o[1]), *s(1), *e(1)),
            reponse(tape(r2), (str(r2), 'Carré du rayon', 'C\'est le carré du rayon : il reste à prendre la racine carrée.'), (fr(F(r2) / 2), 'Moitié', 'Prends la racine carrée, pas la moitié.'))]


def lire13(o, r2):
    nul = [f'${"xy"[i]}^2$ s\'écrit $({"xy"[i]}-0)^2$.' for i in (0, 1) if not o[i]]
    return variation(REPERE + f'le cercle ${C}$ d\'équation :\n\n$${cercle(o, r2)}$$\n\nLe centre de ${C}$ est ${OM}(?\\,;\\,?)$ et son rayon est $?$.', [], cases13(o, r2),
                     [FORME, *nul, f'Les carrés s\'annulent pour $x={fr(o[0])}$ et $y={fr(o[1])}$ : le centre est ${OM}({COULEUR % fr(o[0])}\\,;\\,{COULEUR % fr(o[1])})$.', f'$r^2={r2}$, donc $r={COULEUR % racine(r2)}$.'], 'Pour quelles valeurs de $x$ et de $y$ les carrés sont-ils nuls ?')


V13 = [lire13(*x) for x in [((3, -2), 25), ((-1, 4), 7), ((0, 5), 16), ((-6, -3), 12), ((2, 0), 49), ((-4, 1), 18)]]
m('O13a-lire', 'Lire le centre et le rayon d\'un cercle sur son équation', 'Équation de la forme centre et rayon ; coordonnée nulle, rayon avec une racine carrée.', '1SPE-419', V13, vides(V13), delay=75, options=OPTIONS)

# --- Objectif 14 : équation développée -----------------------------------------------------------------------------------------------------
T14 = 'Trouver le centre et le rayon d\'un cercle à partir de son équation développée : cas %d'


def terme(k, x):
    """« x²-6x » ou « x² »."""
    return f'{x}^2' if not k else f'{x}^2{"-" if k < 0 else "+"}{"" if abs(k) == 1 else fr(abs(k))}{x}'


def pas14(o, r2):
    al, be, ga = developpe(o, r2)
    r = [f'${terme(k, x)}={carre(x, a)}-{fr(F(a) ** 2)}$' for k, x, a in ((al, 'x', o[0]), (be, 'y', o[1])) if k]
    g = f'{carre("x", o[0])}{"-" + fr(F(o[0]) ** 2) if al else ""}+{carre("y", o[1])}{"-" + fr(F(o[1]) ** 2) if be else ""}' + ('' if not ga else ('-' if ga < 0 else '+') + fr(abs(ga)))
    return [' et '.join(r) + '.', f'L\'équation s\'écrit ${g}=0$, c\'est-à-dire ${cercle(o, r2)}$.']


def dev14(o, r2):
    al, be, ga = developpe(o, r2)
    cs = []
    for i, k in ((0, al), (1, be)):
        a = o[i]
        x = 'xy'[i]
        cs.append(reponse(fr(a), *([(fr(-F(a)), 'Signe', 'Vérifie le signe : le carré doit s\'annuler en cette valeur.'), (fr(k), 'Coefficient', 'C\'est le coefficient de l\'équation : le double produit fait intervenir le double de la coordonnée du centre.'), (fr(-k), 'Moitié oubliée', 'Il faut prendre la moitié : le coefficient vient d\'un double produit.')] if k else [('1', 'Terme absent', f'Il n\'y a pas de terme en ${x}$ : le carré de ${x}$ est déjà seul.')])))
    faux = [(str(r2), 'Carré du rayon', 'C\'est le carré du rayon : il reste à prendre la racine carrée.')]
    if ga:
        faux.append((tape(abs(ga)), 'Constante de l\'équation', 'La constante de l\'équation développée n\'est pas le carré du rayon : forme d\'abord les deux carrés.'))
    cs.append(reponse(tape(r2), *faux))
    return variation(REPERE + f'le cercle ${C}$ d\'équation :\n\n$${eq_dev(o, r2)}$$\n\nLe centre de ${C}$ est ${OM}(?\\,;\\,?)$ et son rayon est $?$.', [], cs,
                     [*pas14(o, r2), f'Le centre est ${OM}({COULEUR % fr(o[0])}\\,;\\,{COULEUR % fr(o[1])})$ et le rayon est $r={"" if racine(r2) == f"\\sqrt{{{r2}}}" else f"\\sqrt{{{r2}}}="}{COULEUR % racine(r2)}$.'], 'Écris les termes en $x$, puis les termes en $y$, sous la forme d\'un carré moins un nombre.')


V14A = [dev14(*x) for x in [((3, -1), 16), ((-2, 4), 9), ((1, 5), 20), ((-4, -3), 36), ((5, -2), 8), ((-1, 2), 11)]]
m('O14a-complete', T14 % 1, 'Équation développée complète.', '1SPE-419', V14A, vides(V14A), level=2, delay=180, options=OPTIONS)
V14B = [dev14(*x) for x in [((4, 0), 25), ((0, -3), 16), ((3, 4), 25), ((0, 5), 7), ((-2, 0), 12), ((-1, 3), 10)]]
m('O14b-terme-absent', T14 % 2, 'Équation développée sans terme en x, sans terme en y ou sans constante.', '1SPE-419', V14B, vides(V14B), level=2, delay=150, options=OPTIONS)

# --- Objectif 15 : cercle, point ou ensemble vide ----------------------------------------------------------------------------------------------
T15 = 'Dire si une équation est celle d\'un cercle, d\'un point ou de l\'ensemble vide'
O15 = ['un cercle', 'un seul point', 'l\'ensemble vide']
M15 = {0: ('Cercle', 'Regarde le membre de droite une fois les carrés formés : pour un cercle, il est strictement positif.'), 1: ('Point', 'On n\'obtient un seul point que si le membre de droite est nul, une fois les carrés formés.'), 2: ('Ensemble vide', 'L\'ensemble n\'est vide que si le membre de droite est strictement négatif, une fois les carrés formés.')}


def nature15(o, r2):
    j = 0 if r2 > 0 else 1 if r2 == 0 else 2
    pourquoi = [f'${r2}>0$ : c\'est **un cercle**, de centre {pt(OM, o)} et de rayon ${racine(r2) if r2 > 0 else ""}$.', f'Une somme de deux carrés n\'est nulle que si les deux carrés sont nuls : c\'est **un seul point**, {pt(OM, o)}.', f'Une somme de deux carrés n\'est jamais strictement négative : c\'est **l\'ensemble vide**.'][j]
    return au_choix(REPERE + f'l\'ensemble des points $M(x\\,;\\,y)$ tels que :\n\n$${eq_dev(o, r2)}$$\n\nCet ensemble est :', O15, j, M15, [], [*pas14(o, r2), pourquoi], 'Forme les carrés, puis regarde le signe du membre de droite.')


V15A = [nature15(*x) for x in [((2, -3), 4), ((-1, 2), -3), ((4, 1), 0), ((-3, -2), 5), ((1, -4), -2), ((-2, 5), 0), ((3, 1), -6)]]
m('O15a-trois-cas', T15 + ' : cas 1', 'Équation développée, trois choix.', '1SPE-333', V15A, vides(V15A), level=2, delay=120)
VIDE = ('Ensemble vide', 'Forme les carrés dans chaque équation : l\'une d\'elles donne un membre de droite négatif, donc aucun point.')
MOINS = ('Différence de carrés', 'Dans une équation de cercle, les deux carrés sont ajoutés, pas soustraits.')
COEF = ('Coefficients différents', 'Dans une équation de cercle, les termes en $x^2$ et en $y^2$ ont le même coefficient.')


def cocher15(bon, dev, k, moins_, coef, vide):
    """bon, dev : (centre, r²) ; k : coefficient de la première équation."""
    opts = [cercle(*bon) if k == 1 else f'{k}x^2+{k}y^2={k * bon[1]}', eq_dev(*dev), moins_, coef, eq_dev(*vide)]
    premier = f'${opts[0]}$ : ' + ('' if k == 1 else f'en divisant par ${k}$, on obtient $x^2+y^2={bon[1]}$ : ') + f'cercle de centre {pt(OM, bon[0])} et de rayon ${racine(bon[1])}$.'
    return cocher('Dans un repère orthonormé, les équations de cercles sont :', [f'${x}$' for x in opts], [MOINS, COEF, VIDE], [],
                  [premier, f'${opts[1]}$ s\'écrit ${cercle(*dev)}$ : cercle de centre {pt(OM, dev[0])} et de rayon ${racine(dev[1])}$.', f'${opts[4]}$ s\'écrit ${cercle(*vide)}$ : aucun point.', 'Dans les deux autres équations, les termes en $x^2$ et en $y^2$ n\'ont pas le même coefficient.'], 'Peux-tu écrire chaque équation sous la forme d\'une somme de deux carrés égale à un nombre strictement positif ?')


V15B = [cocher15(*x) for x in [(((1, -2), 5), ((3, 0), 9), 1, 'x^2-y^2=4', 'x^2+2y^2=9', ((1, 1), -3)), (((0, 0), 4), ((-1, 2), 3), 3, 'x^2-y^2=9', '4x^2+y^2=16', ((2, 0), -1)),
                               (((-3, 0), 2), ((2, -1), 4), 1, '(x-1)^2-(y+2)^2=9', 'x^2+3y^2=12', ((0, 3), -4)), (((0, 0), 5), ((0, -4), 16), 2, 'y^2-x^2=1', '2x^2+y^2=8', ((-1, 1), -2)),
                               (((4, 1), 7), ((-2, -2), 8), 1, 'x^2-y^2=16', '9x^2+4y^2=36', ((3, 1), -5)), (((0, 0), 9), ((5, 1), 6), 4, '(x+3)^2-y^2=4', 'x^2+5y^2=25', ((-2, 3), -7))]]
m('O15b-cocher', T15 + ' : cas 2', 'Cocher toutes les équations de cercles.', '1SPE-333', V15B, vides(V15B), level=2, delay=150)

# --- Objectif 16 : position d'un point ------------------------------------------------------------------------------------------------------------
O16 = ['sur le cercle', 'à l\'intérieur du cercle', 'à l\'extérieur du cercle']
M16 = {0: ('Sur le cercle', 'Compare la distance du point au centre et le rayon : elles ne sont pas égales.'), 1: ('À l\'intérieur', 'À l\'intérieur, la distance au centre est plus petite que le rayon.'), 2: ('À l\'extérieur', 'À l\'extérieur, la distance au centre est plus grande que le rayon.')}


def pos16(o, r2, a, rayon=False):
    w = moins(a, o)
    x = dot(w, w)
    j = 0 if x == r2 else 1 if x < r2 else 2
    donne = f'de centre {pt(OM, o)} et de rayon ${racine(r2)}$' if rayon else f'd\'équation ${cercle(o, r2)}$'
    return au_choix(REPERE + f'le cercle ${C}$ {donne}, et le point {pt("A", a)}.\n\nLe point $A$ est :', O16, j, M16, [],
                    [*([] if rayon else [f'Le centre est {pt(OM, o)} et $r^2={r2}$.']), f'${OM} A^2={carres(w)}={fr(x)}$' + (f' et $r^2={r2}$.' if rayon else '.'), f'${fr(x)}{"=<>"[j]}{r2}$ : $A$ est **{O16[j]}**.'], 'Compare la distance de $A$ au centre et le rayon, ou leurs carrés.')


V16 = [pos16(*x) for x in [((2, -1), 25, (5, 3)), ((-1, 3), 10, (1, 5)), ((0, 2), 13, (3, 5), True), ((4, 0), 9, (2, 2)), ((-3, -2), 16, (1, -1), True), ((1, 4), 20, (-3, 2)), ((-2, 1), 12, (1, 2), True)]]
m('O16a-position', 'Dire si un point est sur un cercle, à l\'intérieur ou à l\'extérieur', 'Cercle donné par une équation, ou par son centre et son rayon.', '1SPE-418', V16, vides(V16), delay=90)

# --- Objectif 17 : tangente --------------------------------------------------------------------------------------------------------------------------
T17 = 'Écrire une équation de la tangente à un cercle en un point'
OA, T = '\\overrightarrow{\\Omega A}', 'T'


def tangente17(o, a, mode):
    n = moins(a, o)
    r2 = dot(n, n)
    donne = f'${C}$ est le cercle d\'équation ${cercle(o, r2)}$. Il passe par {pt("A", a)}.' if mode == 'equation' else f'${C}$ est le cercle de centre {pt(OM, o)} passant par {pt("A", a)}.'
    debut = f'On se place dans un repère orthonormé. {donne}\n\n'
    c = case_droite(par_point(n, a), (par_point(n, o), 'Passe par le centre', 'Ta droite passe par le centre : la tangente passe par $A$.'), (par_point(tourne(n), a), 'Droite du rayon', 'C\'est la droite qui porte le rayon : la tangente lui est perpendiculaire.'), *erreurs_constante(n, a))
    pas = [*([f'Le centre de ${C}$ est {pt(OM, o)}.'] if mode == 'equation' else []), f'La tangente en $A$ est perpendiculaire au rayon $[{OM} A]$ : {ve(OA, n)} est normal à cette tangente.', f'Elle a une équation de la forme ${fin(T, n, a, "A")[0].split("forme $")[1]}', f'Elle passe par $A$ : {fin(T, n, a, "A")[1].split(" : ")[1]}', f'Une équation de la tangente est ${COULEUR % eq(par_point(n, a))}$. Toute équation proportionnelle convient aussi.']
    if mode == 'guide':
        x = [reponse(fr(n[i]), (fr(-n[i]), 'Sens du vecteur', 'Soustrais les coordonnées du centre à celles de $A$, dans cet ordre.'), (fr(F(a[i]) + o[i]), 'Somme', 'On soustrait les coordonnées, on ne les ajoute pas.')) for i in (0, 1)]
        return variation(debut + f'${OA}\\begin{{pmatrix}}?\\\\?\\end{{pmatrix}}$\n\nCe vecteur est normal à la tangente à ${C}$ en $A$.\n\nUne équation de cette tangente est $?$.', [], [*x, c], pas, 'La tangente est perpendiculaire au rayon : le premier résultat donne deux coefficients de l\'équation.')
    return variation(debut + f'Une équation de la tangente à ${C}$ en $A$ est $?$.', [], [c], pas, 'Quel segment est perpendiculaire à la tangente en $A$ ?')


V17E = [tangente17(o, a, 'guide') for o, a in [((1, 2), (4, 3)), ((-2, 1), (0, 5)), ((3, -1), (2, 2)), ((0, -3), (4, -1))]]
m('O17e-guide', T17 + ' : pas à pas', 'Le rayon donne un vecteur normal, puis l\'équation.', '1SPE-418', V17E, vides(V17E), delay=150, options=OPTIONS)
V17A = [tangente17(o, a, 'centre') for o, a in [((2, 1), (3, 4)), ((-1, 3), (4, 1)), ((0, 2), (-3, 4)), ((5, -2), (1, -1)), ((-3, -1), (-1, -4)), ((1, 0), (6, 3))]]
m('O17a-centre', T17 + ' : cas 1', 'Centre du cercle donné.', '1SPE-418', V17A, vides(V17A), delay=120, options=OPTIONS)
V17B = [tangente17(o, a, 'equation') for o, a in [((3, -1), (5, 2)), ((-2, 4), (-1, 1)), ((0, 5), (4, 2)), ((1, -3), (-1, -2)), ((-4, 0), (-2, 5)), ((-1, -2), (-5, 1))]]
m('O17b-equation', T17 + ' : cas 2', 'Cercle donné par son équation.', '1SPE-418', V17B, vides(V17B), level=2, delay=150, options=OPTIONS)
