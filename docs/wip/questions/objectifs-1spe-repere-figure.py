"""Écrit les 8 modèles neufs des objectifs « Étudier une figure dans un repère » (18, 19, 20, 22), géométrie repérée, 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-geometrie-reperee-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-repere-figure.py scripts/questions/1spe-objectifs-repere-figure
"""
import sys

from objectifs_repere_commun import C, COULEUR, F, OPTIONS, REP, REPERE, au_choix, carres, cas, case, case_cercle, cercle, choix, cocher, det, dot, eq, err, fr, groupe, moins, par_point, pas_projete, produits, pt, racine, reponse, tape, valeur, variation, ve, vec, vides

m = groupe(sys.argv[1], REP)
P = '1SPE-437'
OM = '\\Omega'

# --- Objectif 18 : choisir un repère ------------------------------------------------------------------------------------------------------


def repere(o, *vs):
    """(A ; 1/4 AB , 1/3 AD) ; chaque vecteur = (dénominateur, nom)."""
    return f'$\\left({o}\\,;\\,' + '\\,,\\,'.join(('' if k == 1 else f'\\dfrac{{1}}{{{k}}}') + vec(n) for k, n in vs) + '\\right)$'


NORME = ('Pas normé', 'Un des repères cochés a des axes perpendiculaires, mais ses vecteurs ne sont pas de longueur $1$.')
DROIT = ('Pas orthogonal', 'Les deux vecteurs d\'un des repères cochés ne sont pas orthogonaux.')
INVERSE = ('Coefficients mal placés', 'Dans un des repères cochés, chaque côté est divisé par la longueur de l\'autre.')


def cocher18(figure, options, erreurs, pas):
    return cocher(f'{figure}\n\nLes repères orthonormés sont :', [repere(*o) for o in options], erreurs, [], ['Dans un repère orthonormé, les deux vecteurs sont orthogonaux et de longueur $1$.', *pas], 'Deux conditions : des vecteurs orthogonaux, et tous les deux de longueur $1$.')


def deux_justes(o, a, b, quoi):
    return f'{quoi} : ${vec(a[1])}$ et ${vec(b[1])}$ sont orthogonaux' + (', de longueur $1$.' if a[0] == b[0] == 1 else f', de longueurs ${a[0]}$ et ${b[0]}$. On divise chaque vecteur par sa longueur.')


V18 = [cocher18('$ABCD$ est un carré de côté $1$.', [('A', (1, 'AB'), (1, 'AD')), ('C', (1, 'CB'), (1, 'CD')), ('A', (1, 'AB'), (1, 'AC')), ('A', (1, 'AC'), (1, 'BD')), ('B', (1, 'BA'), (1, 'BD'))],
                [DROIT, ('Diagonales', 'Les diagonales d\'un carré sont perpendiculaires, mais elles ne mesurent pas $1$.'), DROIT], [deux_justes('A', (1, 'AB'), (1, 'AD'), 'Côtés du carré'), 'Les diagonales mesurent $\\sqrt{2}$, et un côté et une diagonale ne sont pas perpendiculaires.']),
       cocher18('$ABCD$ est un rectangle avec $AB=4$ et $AD=3$.', [('A', (4, 'AB'), (3, 'AD')), ('B', (4, 'BA'), (3, 'BC')), ('A', (1, 'AB'), (1, 'AD')), ('A', (3, 'AB'), (4, 'AD')), ('A', (4, 'AB'), (5, 'AC'))],
                [NORME, INVERSE, DROIT], [deux_justes('A', (4, 'AB'), (3, 'AD'), 'Côtés du rectangle')]),
       cocher18('$ABC$ est un triangle rectangle en $A$ avec $AB=2$ et $AC=5$.', [('A', (2, 'AB'), (5, 'AC')), ('A', (5, 'AC'), (2, 'AB')), ('A', (1, 'AB'), (1, 'AC')), ('A', (5, 'AB'), (2, 'AC')), ('B', (2, 'BA'), (1, 'BC'))],
                [NORME, INVERSE, DROIT], [deux_justes('A', (2, 'AB'), (5, 'AC'), 'Côtés de l\'angle droit'), 'On peut échanger les deux vecteurs.']),
       cocher18('$ABC$ est un triangle isocèle en $A$, et $H$ est le milieu de $[BC]$. On sait que $BC=6$ et $AH=4$.', [('H', (3, 'HC'), (4, 'HA')), ('H', (3, 'HB'), (4, 'HA')), ('H', (1, 'HC'), (1, 'HA')), ('H', (6, 'HC'), (4, 'HA')), ('B', (6, 'BC'), (5, 'BA'))],
                [NORME, ('Moitié oubliée', 'Dans un des repères cochés, un vecteur est divisé par la longueur du côté entier, au lieu de sa moitié.'), DROIT], ['Le triangle est isocèle en $A$ : la médiane $(AH)$ est aussi une hauteur.', deux_justes('H', (3, 'HC'), (4, 'HA'), 'Au point $H$')]),
       cocher18('$ABCD$ est un carré de côté $5$.', [('D', (5, 'DA'), (5, 'DC')), ('B', (5, 'BC'), (5, 'BA')), ('A', (1, 'AB'), (1, 'AD')), ('A', (5, 'AB'), (5, 'AC')), ('A', (5, 'AB'), (5, 'DC'))],
                [NORME, DROIT, ('Vecteurs colinéaires', 'Deux vecteurs portés par des côtés parallèles ne forment pas un repère.')], [deux_justes('D', (5, 'DA'), (5, 'DC'), 'Côtés du carré')]),
       cocher18('$ABCD$ est un losange de centre $O$ avec $OA=2$ et $OB=3$.', [('O', (2, 'OA'), (3, 'OB')), ('O', (3, 'OD'), (2, 'OC')), ('O', (1, 'OA'), (1, 'OB')), ('O', (3, 'OA'), (2, 'OB')), ('A', (1, 'AB'), (1, 'AD'))],
                [NORME, INVERSE, ('Côtés du losange', 'Les côtés d\'un losange ne sont pas forcément perpendiculaires, et ceux-ci ne mesurent pas $1$.')], ['Les diagonales d\'un losange sont perpendiculaires et se coupent en leur milieu.', deux_justes('O', (2, 'OA'), (3, 'OB'), 'Au centre $O$')])]
m('O18a-cocher', 'Choisir un repère adapté à une figure', 'Cocher tous les repères orthonormés : carré, rectangle, triangle rectangle, triangle isocèle, losange.', P, V18, vides(V18), delay=120)

# --- Objectif 19 : coordonnées dans un repère choisi ------------------------------------------------------------------------------------------
T19 = 'Donner les coordonnées des points d\'une figure dans un repère choisi : cas %d'


def deux19(p, *faux):
    """`faux` : (point, nom, message)."""
    return [reponse(tape_f(p[i]), *((tape_f(q[i]), *x) for q, *x in faux), *([(tape_f(p[1 - i]), 'Coordonnées échangées', 'L\'abscisse se lit avec le premier vecteur du repère, l\'ordonnée avec le second.')] if p[0] != p[1] else [])) for i in (0, 1)]


def tape_f(x):
    return x.replace('\\dfrac', '\\frac') if isinstance(x, str) else fr(x).replace('\\dfrac', '\\frac')


def aff19(nom, p):
    a, b = (x if isinstance(x, str) else fr(x) for x in p)
    return f'${nom}\\left({COULEUR % a}\\,;\\,{COULEUR % b}\\right)$'


def carre19(o, u, v, nom, definition, p, decompose, *faux):
    return variation(f'$ABCD$ est un carré. {definition}\n\nDans le repère $\\left({o}\\,;\\,{vec(u)}\\,,\\,{vec(v)}\\right)$, les coordonnées de ${nom}$ sont $(?\\,;\\,?)$.', [], deux19(p, *faux),
                     [f'${decompose}$.', f'Les coefficients de ${vec(u)}$ et de ${vec(v)}$ sont les coordonnées : {aff19(nom, p)}.'], f'Écris ${vec(o + nom)}$ à l\'aide des deux vecteurs du repère. Un dessin aide.')


H, T3 = F(1, 2), F(1, 3)
ORIGINE = ('Mauvaise origine', 'Pars bien de l\'origine du repère, puis suis les deux vecteurs.')
V19A = [carre19('A', 'AB', 'AD', 'I', '$I$ est le milieu de $[BC]$.', (1, H), f'{vec("AI")}={vec("AB")}+{vec("BI")}={vec("AB")}+\\dfrac{{1}}{{2}}{vec("AD")}', ((0, H), 'Un côté oublié', 'Pour aller de l\'origine à ce point, il faut aussi parcourir un côté entier.')),
        carre19('A', 'AB', 'AD', 'J', f'$J$ est le point de $[CD]$ tel que ${vec("DJ")}=\\dfrac{{1}}{{3}}{vec("DC")}$.', (T3, 1), f'{vec("AJ")}={vec("AD")}+{vec("DJ")}={vec("AD")}+\\dfrac{{1}}{{3}}{vec("AB")}', ((F(2, 3), 0), 'Mauvais point de départ', 'Le tiers se compte à partir de $D$, et le point est sur le côté opposé à $(AB)$.')),
        carre19('B', 'BC', 'BA', 'K', '$K$ est le milieu de $[AD]$.', (H, 1), f'{vec("BK")}={vec("BA")}+{vec("AK")}={vec("BA")}+\\dfrac{{1}}{{2}}{vec("BC")}', ((0, H), *ORIGINE)),
        carre19('A', 'AB', 'AD', 'E', '$E$ est le symétrique de $A$ par rapport à $B$.', (2, 0), f'{vec("AE")}=2{vec("AB")}', ((-1, 1), 'Mauvais symétrique', 'C\'est $B$ qui est au milieu de $A$ et $E$.')),
        carre19('D', 'DC', 'DA', 'L', f'$L$ est le point de $[BC]$ tel que ${vec("BL")}=\\dfrac{{1}}{{4}}{vec("BC")}$.', (1, F(3, 4)), f'{vec("DL")}={vec("DC")}+{vec("CL")}={vec("DC")}+\\dfrac{{3}}{{4}}{vec("DA")}', ((0, F(1, 4)), 'Mauvais point de départ', 'Le quart se compte à partir de $B$ : quelle fraction reste-t-il à partir de $C$ ?')),
        carre19('A', 'AB', 'AD', 'F', f'$F$ est le point tel que ${vec("CF")}=\\dfrac{{1}}{{2}}{vec("BC")}$.', (1, F(3, 2)), f'{vec("AF")}={vec("AB")}+{vec("BC")}+{vec("CF")}={vec("AB")}+\\dfrac{{3}}{{2}}{vec("AD")}', ((0, H), 'Point sur le côté', 'Ce point est à l\'extérieur du carré, au-delà de $C$.'))]
m('O19a-carre', T19 % 1, 'Repère formé par deux côtés d\'un carré.', P, V19A, vides(V19A), delay=90)


def mesure19(figure, axes, nom, definition, p, pas, *faux):
    return variation(f'{figure} {definition}\n\n{axes}\n\nDans ce repère, les coordonnées de ${nom}$ sont $(?\\,;\\,?)$.', [], deux19(p, *faux), [*pas, f'Donc {aff19(nom, p)}.'], 'Fais un dessin, avec les longueurs sur les axes.')


def axes(o, a, b):
    return f'On choisit le repère orthonormé d\'origine ${o}$, d\'unité $1$, tel que ${a}$ est sur l\'axe des abscisses et ${b}$ sur l\'axe des ordonnées, avec des coordonnées positives.'


UNITE = ('Côté pris pour unité', 'L\'unité est $1$, pas la longueur du côté.')
V19B = [mesure19('$ABCD$ est un rectangle avec $AB=6$ et $AD=4$.', axes('A', 'B', 'D'), 'I', '$I$ est le milieu de $[CD]$.', (3, 4), ['$C(6\\,;\\,4)$ et $D(0\\,;\\,4)$.', '$I$ est le milieu de $[CD]$ : on fait la moyenne des coordonnées.'], ((H, 1), *UNITE), ((6, 2), 'Milieu d\'un autre côté', 'C\'est le milieu d\'un autre côté : relis l\'énoncé.')),
        mesure19('$ABC$ est un triangle rectangle en $A$ avec $AB=5$ et $AC=8$.', axes('A', 'B', 'C'), 'I', '$I$ est le milieu de $[BC]$.', (F(5, 2), 4), ['$B(5\\,;\\,0)$ et $C(0\\,;\\,8)$.', '$I$ est le milieu de $[BC]$ : on fait la moyenne des coordonnées.'], ((H, H), *UNITE), ((5, 8), 'Moitié oubliée', 'Pour un milieu, on divise la somme des coordonnées par $2$.')),
        mesure19('$ABC$ est un triangle isocèle en $A$ avec $AB=5$ et $BC=6$.', axes('H', 'C', 'A'), 'A', '$H$ est le milieu de $[BC]$.', (0, 4), ['$(AH)$ est la hauteur issue de $A$, et $HC=3$.', 'Dans le triangle $AHC$ rectangle en $H$ : $AH^2=5^2-3^2=16$, donc $AH=4$.'], ((3, 5), 'Côté pris pour hauteur', 'La hauteur est plus courte que le côté : utilise le théorème de Pythagore.')),
        mesure19('$ABCD$ est un rectangle avec $AB=9$ et $AD=2$.', axes('A', 'B', 'D'), 'E', f'$E$ est le point de $[AB]$ tel que ${vec("AE")}=\\dfrac{{1}}{{3}}{vec("AB")}$.', (3, 0), ['$B(9\\,;\\,0)$.', f'${vec("AE")}=\\dfrac{{1}}{{3}}{vec("AB")}$ : l\'abscisse de $E$ est $\\dfrac{{1}}{{3}}\\times9=3$.'], ((T3, 1), *UNITE), ((6, 2), 'Mauvais point', 'Le tiers se compte à partir de $A$, et le point est sur l\'axe des abscisses.')),
        mesure19('$ABC$ est un triangle équilatéral de côté $4$.', axes('H', 'C', 'A'), 'A', '$H$ est le milieu de $[BC]$.', (0, '2\\sqrt{3}'), ['$(AH)$ est la hauteur issue de $A$, et $HC=2$.', 'Dans le triangle $AHC$ rectangle en $H$ : $AH^2=4^2-2^2=12$, donc $AH=\\sqrt{12}=2\\sqrt{3}$.'], ((2, 4), 'Côté pris pour hauteur', 'La hauteur est plus courte que le côté : utilise le théorème de Pythagore.')),
        mesure19('$ABCD$ est un carré de côté $6$.', axes('D', 'C', 'A'), 'K', '$K$ est le milieu de $[BC]$.', (6, 3), ['$C(6\\,;\\,0)$ et $B(6\\,;\\,6)$.', '$K$ est le milieu de $[BC]$ : on fait la moyenne des coordonnées.'], ((1, H), *UNITE), ((0, 6), 'Mauvais côté', 'Place les quatre sommets : $K$ est sur le côté opposé à l\'axe des ordonnées.'))]
m('O19b-longueurs', T19 % 2, 'Repère d\'unité 1, longueurs données.', P, V19B, vides(V19B), delay=120)

# --- Objectif 20 : nature d'une figure ------------------------------------------------------------------------------------------------------------
T20 = 'Trouver la nature d\'un triangle ou d\'un quadrilatère avec des coordonnées : '
O20T = ['rectangle, mais pas isocèle', 'isocèle, mais pas rectangle', 'rectangle et isocèle', 'ni rectangle, ni isocèle']
RELIS = 'Calcule les carrés des trois longueurs : deux sont-ils égaux ? L\'un est-il la somme des deux autres ?'
M20T = dict(enumerate([('Rectangle seulement', RELIS), ('Isocèle seulement', RELIS), ('Rectangle et isocèle', RELIS), ('Quelconque', RELIS)]))


def triangle20(a, b, c):
    q = {n: dot(moins(y, x), moins(y, x)) for n, x, y in (('AB', a, b), ('AC', a, c), ('BC', b, c))}
    noms = sorted(q, key=q.get)
    p1, p2, g = noms
    rect = q[p1] + q[p2] == q[g]
    egaux = [(x, y) for x, y in ((p1, p2), (p2, g)) if q[x] == q[y]]
    assert det(moins(b, a), moins(c, a))
    j = 2 if rect and egaux else 0 if rect else 1 if egaux else 3
    s = lambda x, y: next(z for z in x if z in y)
    pas = [', '.join(f'${n}^2={carres(moins(y, x))}={fr(q[n])}$' for n, x, y in (('AB', a, b), ('AC', a, c), ('BC', b, c))) + '.',
           (f'${egaux[0][0]}={egaux[0][1]}$ : le triangle est isocèle en ${s(*egaux[0])}$.' if egaux else 'Les trois longueurs sont différentes : le triangle n\'est pas isocèle.'),
           (f'${p1}^2+{p2}^2={fr(q[p1])}+{fr(q[p2])}={g}^2$ : le triangle est rectangle en ${s(p1, p2)}$.' if rect else f'${p1}^2+{p2}^2={fr(q[p1] + q[p2])}$ et ${g}^2={fr(q[g])}$ : le triangle n\'est pas rectangle.'), f'Le triangle {"n\'est" if j == 3 else "est"} **{O20T[j]}**.']
    return au_choix(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}.\n\nLe triangle $ABC$ est :', O20T, j, M20T, [], pas, 'Calcule les carrés des trois longueurs, puis compare-les.')


V20A = [triangle20(*x) for x in [((1, 1), (5, 3), (0, 3)), ((-1, 2), (3, 4), (1, -2)), ((0, 0), (4, 1), (1, 4)), ((2, -1), (4, 3), (-1, 1)), ((-2, -3), (4, -1), (-3, 0)), ((3, 5), (-1, 3), (1, -1)), ((-3, 1), (2, 2), (-2, 6))]]
m('O20a-triangle', T20 + 'cas 1', 'Triangle : rectangle, isocèle, les deux, ou ni l\'un ni l\'autre.', P, V20A, vides(V20A), level=2, delay=180)
O20Q = ['un parallélogramme, mais ni un losange, ni un rectangle', 'un losange, mais pas un carré', 'un rectangle, mais pas un carré', 'un carré']
RELQ = 'Regarde deux côtés consécutifs : sont-ils perpendiculaires ? Ont-ils la même longueur ?'
M20Q = dict(enumerate([('Parallélogramme seulement', RELQ), ('Losange', RELQ), ('Rectangle', RELQ), ('Carré', RELQ)]))


def quadri20(a, u, v, guide=False):
    b, d = tuple(x + y for x, y in zip(a, u)), tuple(x + y for x, y in zip(a, v))
    c = tuple(x + y for x, y in zip(b, v))
    x, lu, lv = dot(u, v), dot(u, u), dot(v, v)
    j = (2 if x == 0 else 0) + (1 if lu == lv else 0)
    AB, AD, DC = vec('AB'), vec('AD'), vec('DC')
    pas = [f'{ve(AB, u)} et {ve(DC, u)} : ${AB}={DC}$, donc $ABCD$ est un parallélogramme.', f'{ve(AD, v)} et ${AB}\\cdot{AD}={produits(u, v)}={fr(x)}$ : $ABCD$ {"n\'est pas" if x else "est"} un rectangle.', f'$AB^2={fr(lu)}$ et $AD^2={fr(lv)}$ : $ABCD$ {"est" if lu == lv else "n\'est pas"} un losange.', f'$ABCD$ est **{O20Q[j]}**.']
    debut = REPERE + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)} et {pt("D", d)}.\n\n'
    if not guide:
        return au_choix(debut + 'Le quadrilatère $ABCD$ est :', O20Q, j, M20Q, [], pas, 'Commence par comparer deux vecteurs portés par des côtés opposés. Regarde ensuite deux côtés consécutifs.')
    s = lambda p, q, i: reponse(fr(F(q[i]) - p[i]), (fr(F(p[i]) - q[i]), 'Sens du vecteur', 'Soustrais les coordonnées de l\'origine du vecteur à celles de son extrémité.'))
    lg = lambda n: reponse(tape(n), (fr(n), 'Racine oubliée', 'C\'est le carré de la longueur : il reste à prendre la racine carrée.'))
    return variation(debut + f'${AB}\\begin{{pmatrix}}?\\\\?\\end{{pmatrix}}$ et ${DC}$ a les mêmes coordonnées, donc $ABCD$ est un parallélogramme.\n\n${AB}\\cdot{AD}=?$\n\n$AB=?$ et $AD=?$\n\nLe quadrilatère $ABCD$ est :\n\n' + choix(O20Q, melanger=False), [],
                     [s(a, b, 0), s(a, b, 1), reponse(fr(x), (fr(u[0] * v[0] - u[1] * v[1]), 'Signe', 'On ajoute le produit des abscisses et celui des ordonnées.'), (fr(det(u, v)), 'Déterminant', 'C\'est le calcul qui teste si deux vecteurs sont colinéaires, pas le produit scalaire.')), lg(lu), lg(lv), case(str(j), [err(str(i), *z) for i, z in M20Q.items() if i != j])],
                     pas, 'Produit scalaire nul : un angle droit. Longueurs égales : quatre côtés de même longueur.')


V20E = [quadri20(*x, guide=True) for x in [((1, 0), (3, 1), (-1, 3)), ((-2, 1), (4, 2), (-1, 2)), ((0, -1), (4, 1), (1, 4)), ((2, 3), (5, 1), (1, 2))]]
m('O20e-guide', T20 + 'pas à pas', 'Quadrilatère : parallélogramme, puis angle droit, puis côtés égaux.', P, V20E, vides(V20E), level=2, delay=210)
V20B = [quadri20(*x) for x in [((-1, 2), (4, 3), (3, 4)), ((0, 1), (6, 2), (-1, 3)), ((2, -3), (2, 5), (-5, 2)), ((-3, -2), (5, 1), (2, 3)), ((1, 4), (3, -2), (2, 3)), ((-4, 0), (2, -6), (6, 2)), ((3, 1), (1, 2), (-3, 1))]]
m('O20b-quadrilatere', T20 + 'cas 2', 'Quadrilatère : parallélogramme, losange, rectangle ou carré.', P, V20B, vides(V20B), level=2, delay=210)

# --- Objectif 22 : droites, projeté et cercle -------------------------------------------------------------------------------------------------------
T22 = 'Résoudre un problème qui enchaîne droites, projeté orthogonal et cercle : cas %d'
CARRE = ('Rayon pas au carré', 'Le membre de droite est le carré du rayon, pas le rayon.')
SIGNES = ('Signes du centre', 'On soustrait les coordonnées du centre dans l\'équation.')


def tangent22(h, n, t):
    o, d = cas(h, n, t)
    r2 = t * t * dot(n, n)
    w = moins(h, o)
    pas = [x.replace(vec('MH'), '\\overrightarrow{\\Omega H}') for x in pas_projete(o, d, h)]
    return variation(REPERE + f'le point {pt(OM, o)} et la droite $d$ d\'équation ${eq(d)}$.\n\n${C}$ est le cercle de centre ${OM}$ tangent à $d$. Une équation de ${C}$ est $?$.', [],
                     [case_cercle(o, r2, (o, tape(r2), *CARRE), (o, abs(valeur(d, o)), 'Membre de gauche', 'La valeur du membre de gauche de l\'équation au centre n\'est pas le carré du rayon.'), (h, r2, 'Mauvais centre', 'Tu as pris le point de contact pour centre.'), (tuple(-x for x in o), r2, *SIGNES))],
                     [f'Le rayon est la distance de ${OM}$ à $d$, c\'est-à-dire ${OM} H$, où $H$ est le projeté orthogonal de ${OM}$ sur $d$.', *pas, f'{pt("H", h)} et {ve("\\overrightarrow{\\Omega H}", w)}, donc $r^2={carres(w)}={fr(r2)}$.', f'Une équation de ${C}$ est ${COULEUR % cercle(o, r2)}$.'], f'Le cercle touche la droite en un seul point. Quel est ce point, par rapport à ${OM}$ ?')


V22A = [tangent22(*x) for x in [((3, 2), (2, 1), 1), ((-1, 4), (1, -2), 2), ((2, -1), (1, 3), -1), ((0, 5), (3, 2), 1), ((4, 0), (1, 1), 3), ((-2, -3), (3, -1), -1)]]
m('O22a-tangent', T22 % 1, 'Cercle de centre donné, tangent à une droite.', P, V22A, vides(V22A), level=3, delay=300, options=OPTIONS)


def trois22(o, *w):
    a, b, c = (tuple(x + y for x, y in zip(o, v)) for v in w)
    r2 = dot(w[0], w[0])
    assert all(dot(v, v) == r2 for v in w) and det(moins(b, a), moins(c, a))
    med = lambda p, q: par_point(moins(q, p), tuple(F(x + y) / 2 for x, y in zip(p, q)))
    d1, d2 = med(a, b), med(a, c)
    assert valeur(d1, o) == valeur(d2, o) == 0
    g = tuple(F(x + y + z) / 3 for x, y, z in zip(a, b, c))
    milieu = tuple(F(x + y) / 2 for x, y in zip(a, b))
    k = moins(a, milieu)
    return variation(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}.\n\nUne équation du cercle qui passe par $A$, $B$ et $C$ est $?$.', [],
                     [case_cercle(o, r2, (o, tape(r2), *CARRE), (tuple(-x for x in o), r2, *SIGNES), (milieu, dot(k, k), 'Cercle de diamètre [AB]', 'Ton cercle ne passe pas par $C$ : vérifie avec ses coordonnées.'))],
                     [f'Le centre ${OM}$ est à égale distance de $A$, $B$ et $C$ : c\'est le point d\'intersection des médiatrices de $[AB]$ et de $[AC]$.', f'La médiatrice de $[AB]$ a pour équation ${eq(d1)}$ et celle de $[AC]$ a pour équation ${eq(d2)}$.', f'En résolvant le système, on obtient {pt(OM, o)}.', f'$r^2={OM} A^2={carres(moins(a, o))}={fr(r2)}$.', f'Une équation du cercle est ${COULEUR % cercle(o, r2)}$.'], 'Le centre est à la même distance des trois points. Sur quelles droites se trouve-t-il ?')


V22B = [trois22(*x) for x in [((1, 2), (3, 4), (-3, 4), (5, 0)), ((-1, 1), (2, 1), (-1, 2), (-2, 1)), ((2, -1), (1, 3), (3, 1), (-3, 1)), ((0, 3), (4, -3), (0, 5), (-4, -3)), ((-2, -1), (3, 2), (-3, 2), (2, 3)), ((3, 0), (1, 2), (2, -1), (1, -2))]]
m('O22b-trois-points', T22 % 2, 'Cercle passant par trois points.', P, V22B, vides(V22B), level=3, delay=360, options=OPTIONS)
