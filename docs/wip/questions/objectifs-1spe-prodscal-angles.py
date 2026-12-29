"""Écrit les 9 modèles neufs des objectifs « Angles, longueurs et aires » (18 à 22), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-angles.py scripts/questions/1spe-objectifs-produit-scalaire-angles
"""
import sys
from math import acos, cos, degrees, pi, sqrt

from objectifs_1spe_prodscal_commun import (ANGLES, COULEUR, F, U, UV, V, angle, au_choix, carre, co, dot, ecrit, figure, fr, groupe, liste, longueur, moins, norme, ps, racine, reponse,
                                            variation, vec, vides)

modele = groupe(sys.argv[1], ANGLES)
BASE = 'Dans une base orthonormée, on considère '
REP = 'Dans un repère orthonormé, on considère les points '


def arrondi(x, n=0):
    """Texte à point décimal, loin de la limite d'arrondi."""
    t = f'{x:.{n}f}'
    assert abs(x * 10 ** n % 1 - .5) > .02, x
    assert n == 0 or t[-1] != '0', x
    return t


virgule = lambda t: t.replace('.', '{,}')
COS = {30: '\\dfrac{\\sqrt{3}}{2}', 45: '\\dfrac{\\sqrt{2}}{2}', 60: '\\dfrac{1}{2}', 90: '0', 120: '-\\dfrac{1}{2}', 135: '-\\dfrac{\\sqrt{2}}{2}', 150: '-\\dfrac{\\sqrt{3}}{2}'}
CARRE4 = {30: (3, 1), 45: (2, 1), 60: (1, 1), 120: (1, -1), 135: (2, -1), 150: (3, -1)}


def cotes(nom):
    """Triangle PQR vu de P : côtés PQ, PR, côté opposé QR, angle QPR."""
    p, q, r = nom
    return ecrit(p + q), ecrit(p + r), ecrit(q + r), q + p + r


# --- Objectif 18 : une longueur ----------------------------------------------------------------------------------------------------
T18 = 'Calculer une longueur dans un triangle quelconque : cas %d'
H18 = 'Deux côtés et l\'angle qu\'ils forment : la formule d\'Al-Kashi donne le troisième côté.'


def exact18(nom, a, b, t):
    """a = (k, r) pour k√r ; l'angle t entre les deux côtés."""
    (k, r), (l, s) = a, b
    n, signe = CARRE4[t]
    double = F(k * l) * signe * F(int(sqrt(r * s * n) + .5))
    assert int(sqrt(r * s * n) + .5) ** 2 == r * s * n
    somme = k * k * r + l * l * s
    c = somme - double
    x, y, z, abc = cotes(nom)
    ea, eb = racine(r, k), racine(s, l)
    return variation(f'Dans le triangle ${"".join(sorted(nom))}$, ${x}={ea}$, ${y}={eb}$ et ${angle(abc)}={t}^\\circ$. Donne la valeur exacte.\n\n${z}=?$', [],
                     [reponse(racine(c), (racine(somme + double), 'Signe', 'La formule d\'Al-Kashi retranche le double produit : attention au signe du cosinus.'), (racine(somme), 'Pythagore', 'Ce triangle n\'est pas rectangle : il manque le double produit.'), (fr(c), 'Racine oubliée', 'C\'est le carré de la longueur : prends la racine carrée.'))],
                     [f'On connaît deux côtés et l\'angle qu\'ils forment : la formule d\'Al-Kashi donne ${z}$.', f'$\\cos {t}^\\circ={COS[t]}$, donc ${z}^2={k * k * r}+{l * l * s}{"-" if double > 0 else "+"}{fr(abs(double))}={fr(c)}$.', f'${z}={COULEUR % racine(c)}$.'], H18)


V18A = [exact18(*x) for x in [('ABC', (5, 1), (8, 1), 60), ('BAC', (3, 1), (5, 1), 120), ('CAB', (4, 1), (6, 1), 60), ('ABC', (1, 2), (3, 1), 45), ('BAC', (2, 2), (3, 1), 135), ('CAB', (1, 3), (4, 1), 30), ('ABC', (2, 3), (3, 1), 150), ('BAC', (2, 1), (6, 1), 120)]]
modele('O18a-valeur-exacte', T18 % 1, 'Angle remarquable, aigu ou obtus ; valeur exacte.', '1SPE-316', V18A, vides(V18A), delay=120)


def arrondi18(nom, a, b, t):
    c2 = a * a + b * b - 2 * a * b * cos(t * pi / 180)
    c = arrondi(sqrt(c2), 1)
    x, y, z, abc = cotes(nom)
    s = lambda v: f'{sqrt(v):.1f}'
    return variation(f'Dans le triangle ${"".join(sorted(nom))}$, ${x}={a}$, ${y}={b}$ et ${angle(abc)}={t}^\\circ$. Arrondis au dixième.\n\n${z}\\approx ?$', [],
                     [reponse(c, (s(a * a + b * b + 2 * a * b * cos(t * pi / 180)), 'Signe', 'La formule d\'Al-Kashi retranche le double produit.'), (s(a * a + b * b), 'Pythagore', 'Ce triangle n\'est pas rectangle : il manque le double produit.'),
                              (s(a * a + b * b - 2 * a * b * cos(t)), 'Calculatrice en radians', 'Vérifie que ta calculatrice est réglée en degrés.'))],
                     [f'On connaît deux côtés et l\'angle qu\'ils forment : la formule d\'Al-Kashi donne ${z}$.', f'${z}^2={a}^2+{b}^2-2\\times {a}\\times {b}\\times\\cos {t}^\\circ$.', f'La calculatrice donne ${z}\\approx {COULEUR % virgule(c)}$.'], H18)


V18B = [arrondi18(*x) for x in [('EDF', 7, 9, 40), ('MNP', 5, 6, 108), ('TRS', 4, 9, 72), ('KJL', 8, 3, 130), ('DEF', 6, 11, 25), ('PMN', 9, 12, 95)]]
modele('O18b-valeur-arrondie', T18 % 2, 'Triangle qui ne s\'appelle pas ABC ; valeur arrondie.', '1SPE-316', V18B, vides(V18B), delay=120)

# --- Objectif 19 : un angle avec les trois côtés ------------------------------------------------------------------------------------
T19 = 'Calculer un angle dans un triangle dont on connaît les trois côtés : cas %d'


def exact_angle(p, x2, y2):
    return degrees(acos(p / sqrt(x2 * y2)))


def angle19(nom, a, b, c):
    """a, b : côtés de l'angle ; c : côté opposé."""
    x, y, z, abc = cotes(nom)
    n, d = a * a + b * b - c * c, 2 * a * b
    t = arrondi(degrees(acos(n / d)))
    autre = str(round(degrees(acos((a * a + c * c - b * b) / (2 * a * c)))))
    donnees = {x: a, y: b, z: c}
    lit = sorted(donnees)
    return variation(f'Dans le triangle ${"".join(sorted(nom))}$, ${lit[0]}={donnees[lit[0]]}$, ${lit[1]}={donnees[lit[1]]}$ et ${lit[2]}={donnees[lit[2]]}$. En degrés, arrondis à l\'unité.\n\n${angle(abc)}\\approx ?$', [],
                     [reponse(t, (str(180 - int(t)), 'Signe', 'Vérifie le signe du cosinus : négatif, l\'angle est obtus ; positif, il est aigu.'), (autre, 'Mauvais côté opposé', 'Le côté à retrancher est celui qui est en face de l\'angle cherché.'))],
                     [f'Le côté en face de l\'angle cherché est $[{z}]$. D\'après la formule d\'Al-Kashi :', f'$\\cos {angle(abc)}=\\dfrac{{{a}^2+{b}^2-{c}^2}}{{2\\times {a}\\times {b}}}={fr(F(n, d))}$.', f'La calculatrice donne ${angle(abc)}\\approx {COULEUR % t}^\\circ$.'], 'Écris la formule d\'Al-Kashi avec le côté opposé à l\'angle cherché, puis isole le cosinus.')


V19 = [angle19(*x) for x in [('ABC', 5, 6, 7), ('BAC', 4, 5, 8), ('CAB', 6, 7, 5), ('EDF', 3, 6, 8), ('ABC', 9, 7, 4), ('BAC', 5, 8, 11), ('NMP', 10, 8, 9)]]
modele('O19a-trois-cotes', T19 % 1, 'Sommet variable, angle aigu ou obtus.', '1SPE-316', V19, vides(V19), delay=120)

# --- Objectif 20 : un angle avec des coordonnées --------------------------------------------------------------------------------------
T20 = 'Calculer un angle avec des coordonnées dans le plan : cas %d'
H20 = 'Calcule le produit scalaire et les deux normes, puis le cosinus de l\'angle.'


def erreurs20(t):
    t = int(t)
    return [(str(180 - t), 'Signe du cosinus', 'Regarde le signe du produit scalaire : négatif, l\'angle est obtus ; positif, il est aigu.'), (str(abs(90 - t)), 'Sinus au lieu du cosinus', 'Le produit scalaire donne le cosinus de l\'angle, pas son sinus.')]


def deux20(u, v):
    p, x, y = dot(u, v), carre(u), carre(v)
    t = arrondi(exact_angle(p, x, y))
    return variation(f'{BASE}{co(U, u)} et {co(V, v)}. On note $\\theta$ l\'angle entre ces deux vecteurs, compris entre $0^\\circ$ et $180^\\circ$. En degrés, arrondis à l\'unité.\n\n$\\theta\\approx ?$', [], [reponse(t, *erreurs20(t))],
                     [f'${UV}={fr(p)}$, ${norme(U)}={racine(x)}$ et ${norme(V)}={racine(y)}$.', f'$\\cos\\theta=\\dfrac{{{fr(p)}}}{{{racine(x)}\\times{racine(y)}}}$, donc $\\theta\\approx {COULEUR % t}^\\circ$.'], H20)


V20A = [deux20(*x) for x in [((3, 1), (2, 4)), ((-1, 3), (4, 1)), ((5, -2), (1, 1)), ((2, -3), (-4, -1)), ((1, 6), (-3, 1)), ((4, 3), (-2, 5))]]
modele('O20a-deux-vecteurs', T20 % 1, 'Deux vecteurs donnés par leurs coordonnées.', '1SPE-319', V20A, vides(V20A), delay=120)


def trois20(abc, *points):
    q = dict(zip('ABC', points))
    s1, s2 = abc[1] + abc[0], abc[1] + abc[2]
    u, v = moins(q[s1[1]], q[s1[0]]), moins(q[s2[1]], q[s2[0]])
    p, x, y = dot(u, v), carre(u), carre(v)
    t = arrondi(exact_angle(p, x, y))
    return variation(f'{REP}{liste(q)}. En degrés, arrondis à l\'unité.\n\n${angle(abc)}\\approx ?$', [], [reponse(t, *erreurs20(t))],
                     [f'{co(vec(s1), u)} et {co(vec(s2), v)}, donc ${ps(s1, s2)}={fr(p)}$.', f'${ecrit(s1)}={racine(x)}$ et ${ecrit(s2)}={racine(y)}$.', f'$\\cos {angle(abc)}=\\dfrac{{{fr(p)}}}{{{racine(x)}\\times{racine(y)}}}$, donc ${angle(abc)}\\approx {COULEUR % t}^\\circ$.'],
                     'Prends les deux vecteurs qui partent du sommet de l\'angle. ' + H20)


V20B = [trois20(*x) for x in [('BAC', (1, 1), (4, 2), (2, 5)), ('ABC', (0, 3), (2, -1), (6, 0)), ('ACB', (-2, 1), (3, 4), (1, -1)), ('BAC', (2, 0), (-1, 1), (3, 4)), ('ABC', (-3, -1), (0, 2), (5, 1)), ('ACB', (4, 4), (-1, 0), (2, 1))]]
modele('O20b-trois-points', T20 % 2, 'Trois points donnés par leurs coordonnées.', '1SPE-319', V20B, vides(V20B), level=2, delay=150)

# --- Objectif 21 : aire d'un triangle --------------------------------------------------------------------------------------------------
T21 = 'Calculer l\'aire d\'un triangle avec un produit scalaire : cas %d'
MOITIE = ('Moitié oubliée', 'L\'aire d\'un triangle est la moitié de base fois hauteur.')


def aire_coord(a, u, v):
    a, u, v = (tuple(map(F, x)) for x in (a, u, v))
    b, c = tuple(p + q for p, q in zip(a, u)), tuple(p + q for p, q in zip(a, v))
    p, x, y = dot(u, v), carre(u), carre(v)
    ab = racine(x)
    ah = abs(p) / F(int(ab))
    ch2 = y - ah * ah
    ch = racine(ch2)
    aire = F(int(ab)) * F(int(ch)) / 2
    return variation(f'{REP}{liste({"A": a, "B": b, "C": c})}. $H$ est le projeté orthogonal de $C$ sur $(AB)$.\n\nL\'aire du triangle $ABC$ est $?$.', [],
                     [reponse(fr(aire), (fr(2 * aire), *MOITIE), (racine(F(x * y) / 4), 'Triangle cru rectangle', 'Le triangle n\'est pas rectangle en $A$ : cherche la hauteur issue de $C$.'))],
                     [f'{co(vec("AB"), u)} et {co(vec("AC"), v)}, donc ${ps("AB", "AC")}={fr(p)}$ et $AB={ab}$.', f'$AB\\times AH={fr(abs(p))}$, donc $AH={fr(ah)}$.', f'Pythagore dans $ACH$ : $CH^2=AC^2-AH^2={fr(y)}-{fr(ah * ah)}={fr(ch2)}$, donc $CH={ch}$.', f'L\'aire vaut $\\dfrac{{AB\\times CH}}{{2}}={COULEUR % fr(aire)}$.'],
                     'Le produit scalaire donne $AH$ ; le théorème de Pythagore donne ensuite la hauteur $CH$.')


V21A = [aire_coord(*x) for x in [((1, 0), (3, 4), (5, 0)), ((0, 1), (4, 3), (1, 7)), ((-2, 3), (6, -8), (7, -1)), ((2, 1), (3, 4), (-7, -1)), ((1, 2), (4, -3), (11, -2)), ((3, -1), (3, 4), (-5, 10))]]
modele('O21a-coordonnees', T21 % 1, 'Avec les coordonnées des sommets.', '1SPE-320', V21A, vides(V21A), level=2, delay=210)


def aire_cotes(a, b, c):
    n, d = a * a + b * b - c * c, 2 * a * b
    k = F(n, d)
    s2 = 1 - k * k
    s = racine(s2)
    a2 = F(a * a * b * b) * s2 / 4
    return variation(f'$ABC$ est un triangle tel que $AB={a}$, $AC={b}$ et $BC={c}$. Donne la valeur exacte.\n\nL\'aire du triangle $ABC$ est $?$.', [],
                     [reponse(racine(a2), (racine(4 * a2), *MOITIE), (fr(F(a * b, 2) * abs(k)), 'Cosinus au lieu du sinus', 'La hauteur issue de $C$ se calcule avec le sinus de l\'angle en $A$.'), (fr(F(a * b, 2)), 'Triangle cru rectangle', 'Le triangle n\'est pas rectangle en $A$ : cherche d\'abord l\'angle.'))],
                     [f'Al-Kashi : $\\cos {angle("BAC")}=\\dfrac{{{a}^2+{b}^2-{c}^2}}{{2\\times {a}\\times {b}}}={fr(k)}$.', f'$\\sin^2 {angle("BAC")}=1-\\cos^2 {angle("BAC")}={fr(s2)}$, donc $\\sin {angle("BAC")}={s}$.', f'La hauteur issue de $C$ mesure $AC\\times\\sin {angle("BAC")}$.', f'L\'aire vaut $\\dfrac{{1}}{{2}}\\times {a}\\times {b}\\times {s}={COULEUR % racine(a2)}$.'],
                     'La formule d\'Al-Kashi donne le cosinus d\'un angle ; déduis-en son sinus, puis une hauteur.')


V21B = [aire_cotes(*x) for x in [(5, 6, 7), (13, 14, 15), (5, 7, 8), (3, 5, 7), (8, 7, 9), (4, 5, 7)]]
modele('O21b-trois-longueurs', T21 % 2, 'Avec les trois longueurs.', '1SPE-320', V21B, vides(V21B), level=3, delay=240)

# --- Objectif 22 : choisir la formule --------------------------------------------------------------------------------------------------
T22 = 'Choisir la formule pour une longueur ou un angle dans un triangle : cas %d'
O22 = ['la formule d\'Al-Kashi, pour une longueur', 'la formule d\'Al-Kashi, pour un angle', 'le produit scalaire avec des coordonnées', 'les formules du triangle rectangle']
M22 = [('Al-Kashi, longueur', 'Pour une longueur, cette formule demande deux côtés et l\'angle qu\'ils forment.'), ('Al-Kashi, angle', 'Pour un angle, cette formule demande les trois longueurs.'),
       ('Coordonnées', 'L\'énoncé ne donne pas de coordonnées.'), ('Triangle rectangle', 'Rien ne dit que le triangle est rectangle.')]
FIN22 = ['On connaît deux côtés et l\'angle qu\'ils forment ; on cherche le troisième côté.', 'On connaît les trois longueurs ; on cherche un angle.', 'On connaît les coordonnées : elles donnent le produit scalaire et les normes, donc le cosinus.', 'Le triangle est rectangle : le cosinus, le sinus, la tangente ou Pythagore suffisent.']


def formule(donnees, cherche, juste):
    return au_choix(f'{donnees}\n\nPour calculer {cherche}, on utilise directement :', O22, juste, dict(enumerate(M22)), [], [FIN22[juste], f'On utilise **{O22[juste]}**.'], 'Fais la liste de ce qui est donné, puis regarde ce qu\'on cherche : une longueur ou un angle ?')


BAC, ABC = f'${angle("BAC")}$', f'${angle("ABC")}$'
V22A = [formule(f'$ABC$ est un triangle. On connaît $AB$, $AC$ et {BAC}.', '$BC$', 0), formule('$ABC$ est un triangle. On connaît $AB$, $AC$ et $BC$.', ABC, 1), formule('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$.', BAC, 2),
        formule(f'$ABC$ est un triangle rectangle en $A$. On connaît $AB$ et {ABC}.', '$BC$', 3), formule(f'$EFG$ est un triangle. On connaît $EF$, $FG$ et ${angle("EFG")}$.', '$EG$', 0), formule('$ABC$ est un triangle isocèle en $A$. On connaît $AB$ et $BC$.', BAC, 1),
        formule(f'$ABC$ est un triangle rectangle en $B$. On connaît $AB$ et $AC$.', BAC, 3)]
modele('O22a-sans-figure', T22 % 1, 'Données sans figure.', '1SPE-436', V22A, vides(V22A), delay=45, noeud='Géométrie > Produit scalaire')
T = {'A': (0, 0), 'B': (6, 0), 'C': (2, 3.6)}
G = (2.7, 1.2)
TRI = 'polygone(A, B, C)'
marque = lambda x, y, t: [f'k = point({x}, {y}, visible=faux)', f'texte(k, "{t}", dx=0, dy=0, ancre="centre")']
L = lambda p, q, t, pts=T, g=G: longueur(p, q, t, pts, g)
R = {'A': (0, 0), 'B': (6, 0), 'C': (0, 3.6)}
F0 = figure(T, [TRI, 'angle(B, A, C)', *marque(1.25, 0.62, '61°'), *L('A', 'B', '6'), *L('A', 'C', '4,1'), *L('B', 'C', '?')], 'Triangle ABC ; AB mesure 6, AC mesure 4,1, l\'angle en A mesure 61 degrés ; BC est inconnue.', centre=G)
F1 = figure(T, [TRI, 'angle(B, A, C)', *marque(1.15, 0.6, '?'), *L('A', 'B', '6'), *L('A', 'C', '4'), *L('B', 'C', '5')], 'Triangle ABC ; AB mesure 6, AC mesure 4, BC mesure 5 ; l\'angle en A est inconnu.', centre=G)
P = {'O': (0, 0), 'A': (-2, -1), 'B': (4, 1), 'C': (0, 3)}
F2 = figure(P, [TRI, 'i = point(1, 0, visible=faux)', 'j = point(0, 1, visible=faux)', 'vecteur(O, i, couleur="noir")', 'vecteur(O, j, couleur="noir")', 'angle(B, A, C)'], 'Triangle ABC sur un quadrillage qui porte un repère orthonormé.', grille=True, etiquettes={'O': 'gauche', 'A': 'bas', 'B': 'droite', 'C': 'haut'})
F3 = figure(R, [TRI, 'angle(B, A, C, marque="carre")', 'angle(C, B, A)', *marque(4.55, 0.35, '31°'), *L('A', 'B', '6', R, (2, 1.2)), *L('A', 'C', '?', R, (2, 1.2))], 'Triangle ABC rectangle en A ; AB mesure 6, l\'angle en B mesure 31 degrés ; AC est inconnue.', centre=(2, 1.2))
FIG = 'On utilise les données portées sur la figure.\n\n'
V22B = [formule(FIG + F0, '$BC$', 0), formule(FIG + F1, BAC, 1), formule('Le quadrillage porte un repère orthonormé.\n\n' + F2, BAC, 2), formule(FIG + F3, '$AC$', 3)]
modele('O22b-donnees-sur-une-figure', T22 % 2, 'Données lues sur une figure.', '1SPE-436', V22B, vides(V22B), delay=60, noeud='Géométrie > Produit scalaire')
