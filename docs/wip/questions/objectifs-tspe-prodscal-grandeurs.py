"""Écrit les 9 modèles neufs des objectifs « Angles, longueurs, aires et volumes » (25 à 28), produit scalaire, Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-grandeurs.py scripts/questions/tspe-objectifs-produit-scalaire-grandeurs
"""
import sys
from math import acos, degrees, sqrt

from objectifs_espace_commun import Figure, det, plus
from objectifs_prodscal_commun import (ANGLES, COULEUR, ESPACE, F, Metrique, REPERE, au_choix, dot, fr, groupe, moins, pt, racine, reponse, variation, ve, vec, vides)

modele, probleme = groupe(sys.argv[1], ANGLES, ('T_SPE',)), groupe(sys.argv[1], ESPACE, ('T_SPE',))


def cube(c, *points):
    return Metrique((c, c, c), points)


def angle(x):
    return '\\widehat{' + x + '}'


def points3(a, u, v):
    return plus(a, u), plus(a, v)


# --- Objectif 25 : angle ----------------------------------------------------------------------------------------------------
T25 = 'Calculer un angle dans l\'espace : cas %d'
H25 = 'Calcule le produit scalaire et les deux longueurs, puis le cosinus de l\'angle.'
COS = {30: '\\dfrac{\\sqrt{3}}{2}', 45: '\\dfrac{\\sqrt{2}}{2}', 60: '\\dfrac{1}{2}', 120: '-\\dfrac{1}{2}', 135: '-\\dfrac{\\sqrt{2}}{2}', 150: '-\\dfrac{\\sqrt{3}}{2}'}


def erreurs25(t):
    return [(str(180 - t), 'Signe du cosinus', 'Regarde le signe du produit scalaire : négatif, l\'angle est obtus ; positif, il est aigu.'), (str(abs(90 - t)), 'Sinus au lieu du cosinus', 'Le produit scalaire donne le cosinus de l\'angle, pas son sinus.')]


def coord25(a, u, v):
    b, c = points3(a, u, v)
    x, y, p = dot(u, u), dot(v, v), dot(u, v)
    exact = degrees(acos(p / sqrt(x * y)))
    t = round(exact)
    assert abs(exact - t) < 1e-9 and t in COS
    return variation(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}.\n\nEn degrés, ${angle("BAC")}=?$', [], [reponse(str(t), *erreurs25(t))],
                     [f'{ve(vec("AB"), u)} et {ve(vec("AC"), v)}.', f'${vec("AB")}\\cdot{vec("AC")}={fr(p)}$, $AB={racine(x)}$ et $AC={racine(y)}$.', f'$\\cos {angle("BAC")}={COS[t]}$, donc ${angle("BAC")}={COULEUR % t}^\\circ$.'], H25)


V25A = [coord25(*x) for x in [((1, 0, 2), (1, 1, 0), (0, 1, 1)), ((0, 2, -1), (1, 1, 0), (-1, 0, 1)), ((2, 1, 1), (2, 1, 1), (1, 1, 0)), ((-1, 0, 3), (0, 2, -2), (0, -3, 0)), ((1, -2, 0), (2, 1, -1), (1, 2, 1)), ((3, 1, 0), (2, 1, 1), (-1, -1, 0))]]
modele('O25a-coordonnees', T25 % 1, 'Avec les coordonnées de trois points ; angle aigu ou obtus.', 'TSPE-354', V25A, vides(V25A), delay=150)


def solide25(fig, nom):
    a, s, b = nom
    p, x, y = fig.ps(s + a, s + b), fig.carre(s + a), fig.carre(s + b)
    exact = degrees(acos(p / sqrt(x * y)))
    t = round(exact)
    assert p and abs(exact % 1 - .5) > .02
    q = f'{fr(p)}}}{{{racine(x)}\\times{racine(y)}'
    return variation(fig.intro(f'droites: ({s}{a}), ({s}{b})') + f'\n\nEn degrés, arrondi à l\'unité :\n\n${angle(nom)}\\approx ?$', [], [reponse(str(t), *erreurs25(t))],
                     [*fig.developper(s + a, s + b)[:-1], f'${vec(s + a)}\\cdot{vec(s + b)}={fr(p)}$, ${s}{a}={racine(x)}$ et ${s}{b}={racine(y)}$.', f'$\\cos {angle(nom)}=\\dfrac{{{q}}}$, donc ${angle(nom)}\\approx {COULEUR % t}^\\circ$.'], H25)


V25B = [solide25(cube(4), 'DBH'), solide25(cube(4, ('I', 'milieu', 'CG')), 'BIH'), solide25(Metrique((4, 3, 2)), 'ECB'), solide25(cube(2, ('I', 'milieu', 'AB'), ('J', 'milieu', 'CG')), 'CIJ'), solide25(cube(4, ('O', 'centre', 'ABCDEFGH')), 'BOC'),
        solide25(cube(4, ('I', 'milieu', 'EF')), 'AIC')]
modele('O25b-solide', T25 % 2, 'Dans un solide ; valeur arrondie.', 'TSPE-354', V25B, vides(V25B), level=3, delay=210)

# --- Objectif 26 : longueur ------------------------------------------------------------------------------------------------------
T26 = 'Calculer une longueur dans un solide : cas %d'
M_RACINE = ('Racine oubliée', 'C\'est le carré de la longueur : prends la racine carrée.')


def pave26(dims, point, pq):
    fig = Metrique(dims, [('I', 'milieu', point)])
    r = fig.carre(pq)
    autre = pq.replace('I', '')
    bouts = [(racine(fig.carre(autre + s)), 'Milieu pris pour un sommet', '$I$ est au milieu de l\'arête : une des longueurs est à diviser par $2$.') for s in point if s != autre]
    v = fig.v(pq)
    longueurs = [abs(x) * l for x, l in zip(v, dims)]
    return variation(fig.intro(f'segments: [{pq}]') + f'\n\nDonne la valeur exacte.\n\n${pq}=?$', [], [reponse(racine(r), *bouts, (fr(r), *M_RACINE), (fr(sum(longueurs)), 'Longueurs ajoutées', 'On ajoute les carrés des longueurs, pas les longueurs.'))],
                     [f'${vec(pq)}={fig.dec(v)}$.', 'Les arêtes sont perpendiculaires deux à deux : ' + f'${pq}^2={"+".join(f"{fr(x)}^2" if x.denominator == 1 else f"({fr(x)})^2" for x in longueurs if x)}={fr(r)}$.', f'${pq}={COULEUR % racine(r)}$.'],
                     'Décompose le vecteur avec les arêtes du pavé droit, puis calcule le carré de sa norme.')


V26A = [pave26((4, 3, 2), 'CG', 'AI'), pave26((2, 4, 3), 'EH', 'BI'), pave26((5, 2, 4), 'BF', 'DI'), pave26((6, 2, 1), 'GH', 'BI'), pave26((3, 6, 2), 'BC', 'EI')]
modele('O26a-pave-et-milieu', T26 % 1, 'Pavé droit, avec le milieu d\'une arête.', 'TSPE-355', V26A, vides(V26A), delay=120)


def tetra26(s, a, b, x, y, t, milieu=False):
    """SA = x, SB = y, angle ASB = t (60 ou 120) ; AB, ou SI avec I milieu de [AB]."""
    p = F(x * y, 2) * (1 if t == 60 else -1)
    aa, bb = vec(s + a), vec(s + b)
    donnees = f' On donne ${s}{a}={x}$, ${s}{b}={y}$ et ${angle(a + s + b)}={t}^\\circ$. Donne la valeur exacte.'
    ab = ''.join(sorted(a + b))
    if milieu:
        fig = Figure(points=[('I', 'milieu', ab)], tetra=True)
        n, m, cible, k, sig = x * x + y * y + 2 * p, x * x + y * y - 2 * p, s + 'I', F(1, 2), '+'
        lignes = [f'${vec(s + "I")}=\\dfrac{{1}}{{2}}\\left({aa}+{bb}\\right)$, donc $4{s}I^2={s}{a}^2+2{aa}\\cdot{bb}+{s}{b}^2$.']
    else:
        fig = Figure(tetra=True)
        n, m, cible, k, sig = x * x + y * y - 2 * p, x * x + y * y + 2 * p, ab, F(1), '-'
        lignes = [f'${vec(a + b)}={bb}-{aa}$, donc ${ab}^2={s}{a}^2-2{aa}\\cdot{bb}+{s}{b}^2$.']
    juste = racine(n, k)
    return variation(fig.intro(*([f'segments: [{cible}]'] if milieu else [])) + f'\n\n{donnees.strip()}\n\n${cible}=?$', [],
                     [reponse(juste, (racine(m, k), 'Signe', 'Vérifie le signe du double produit et celui du cosinus.'), (racine(x * x + y * y, k), 'Pythagore', 'Le triangle n\'est pas rectangle : il manque le double produit.'), *([(racine(n), 'Moitié oubliée', 'Le point $I$ est un milieu : n\'oublie pas le coefficient.')] if milieu else [(fr(n), *M_RACINE)]))],
                     [f'${aa}\\cdot{bb}={x}\\times{y}\\times\\cos {t}^\\circ={fr(p)}$.', *lignes, f'${"4" if milieu else ""}{cible}^2={x * x}{"+" if (2 * p > 0) == milieu else "-"}{fr(abs(2 * p))}+{y * y}={fr(n)}$, donc ${cible}={COULEUR % juste}$.'],
                     f'Écris le vecteur avec ${aa}$ et ${bb}$, puis développe le carré de sa norme.')


V26B = [tetra26('A', 'B', 'C', 3, 4, 60), tetra26('A', 'B', 'D', 2, 3, 120), tetra26('D', 'B', 'C', 4, 6, 60), tetra26('A', 'B', 'C', 2, 4, 60, True), tetra26('B', 'A', 'C', 2, 5, 120), tetra26('A', 'C', 'D', 3, 5, 120, True)]
modele('O26b-tetraedre', T26 % 2, 'Tétraèdre dont on connaît deux arêtes et leur angle.', 'TSPE-355', V26B, vides(V26B), level=2, delay=150)

# --- Objectif 27 : aire, volume ------------------------------------------------------------------------------------------------------
T27 = 'Calculer une aire ou un volume dans l\'espace : cas %d'


def triangle(a, b, c):
    return {'AB': dot(moins(b, a), moins(b, a)), 'AC': dot(moins(c, a), moins(c, a)), 'BC': dot(moins(c, b), moins(c, b))}


def rect27(sommet, s, u, v):
    """Triangle rectangle en `sommet`, de côtés u et v."""
    assert dot(u, v) == 0
    autres = [n for n in 'ABC' if n != sommet]
    p = {sommet: s, autres[0]: plus(s, u), autres[1]: plus(s, v)}
    d = triangle(p['A'], p['B'], p['C'])
    k1, k2 = (''.join(sorted(sommet + x)) for x in autres)
    hyp = ''.join(autres)
    n = d[k1] * d[k2]
    return variation(REPERE + ', '.join(['les points ' + pt('A', p['A']), pt('B', p['B'])]) + f' et {pt("C", p["C"])}. Donne la valeur exacte.\n\nL\'aire du triangle $ABC$ est égale à $?$.', [],
                     [reponse(racine(n, F(1, 2)), (racine(n), 'Moitié oubliée', 'L\'aire d\'un triangle rectangle est la moitié du produit des côtés de l\'angle droit.'), (racine(d[k1] * d[hyp], F(1, 2)), 'Angle droit mal placé', 'Cherche en quel sommet l\'angle est droit.'), (racine(d[k2] * d[hyp], F(1, 2)), 'Angle droit mal placé', 'Cherche en quel sommet l\'angle est droit.'))],
                     [f'${vec(sommet + autres[0])}\\cdot{vec(sommet + autres[1])}=0$ : le triangle est rectangle en ${sommet}$.', f'${k1}={racine(d[k1])}$ et ${k2}={racine(d[k2])}$.', f'L\'aire est ${COULEUR % racine(n, F(1, 2))}$.'],
                     'Le triangle a-t-il un angle droit ? Teste les produits scalaires à chaque sommet.')


V27A = [rect27(*x) for x in [('B', (1, 0, 2), (2, 1, 0), (-1, 2, 1)), ('C', (0, 1, -1), (1, 1, 1), (2, -1, -1)), ('A', (2, 1, 0), (2, -1, 2), (1, 2, 0)), ('B', (-1, 2, 1), (1, 0, -1), (1, 3, 1)), ('C', (1, -1, 3), (2, 2, 1), (1, -1, 0))]]
probleme('O27a-triangle-rectangle', T27 % 1, 'Aire d\'un triangle rectangle ; le sommet de l\'angle droit n\'est pas dit.', 'TSPE-625', V27A, vides(V27A), level=2, delay=210)


def quelconque27(a, u, v):
    b, c = points3(a, u, v)
    x, y, p = dot(u, u), dot(v, v), dot(u, v)
    assert p and x != p and y != p
    n = x * y - p * p
    return variation(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}. Donne la valeur exacte.\n\nL\'aire du triangle $ABC$ est égale à $?$.', [],
                     [reponse(racine(n, F(1, 2)), (racine(n), 'Moitié oubliée', 'N\'oublie pas de diviser par $2$.'), (racine(x * y, F(1, 2)), 'Angle pris pour un angle droit', 'Le triangle n\'est pas rectangle en $A$ : il faut une hauteur.'), (racine(p * p, F(1, 2)), 'Produit scalaire pris pour l\'aire', 'Le produit scalaire ne donne pas l\'aire : il sert à trouver une hauteur ou un angle.'))],
                     [f'$AB^2={fr(x)}$, $AC^2={fr(y)}$ et ${vec("AB")}\\cdot{vec("AC")}={fr(p)}$.', f'On note $H$ le projeté orthogonal de $C$ sur $(AB)$ : $AH^2=\\dfrac{{{fr(p) if p > 0 else f"({fr(p)})"}^2}}{{AB^2}}={fr(F(p * p) / x)}$.', f'$CH^2=AC^2-AH^2={fr(F(n) / x)}$.', f'L\'aire est $\\dfrac{{AB\\times CH}}{{2}}={COULEUR % racine(n, F(1, 2))}$.'],
                     'Calcule une hauteur du triangle : place le projeté orthogonal de $C$ sur la droite $(AB)$.')


V27B = [quelconque27(*x) for x in [((1, 0, 1), (1, 1, 0), (1, 0, 2)), ((0, 2, -1), (2, 0, 1), (1, 1, 2)), ((2, -1, 0), (1, 2, 2), (2, 0, 1)), ((-1, 1, 3), (1, -1, 1), (0, 2, 1)), ((3, 0, 1), (1, 2, 0), (-2, 0, 1))]]
probleme('O27b-triangle-quelconque', T27 % 2, 'Aire d\'un triangle quelconque.', 'TSPE-625', V27B, vides(V27B), level=3, delay=240)


def volume27(a, u, v, w):
    """D = A + w, w normal à (ABC)."""
    assert dot(w, u) == dot(w, v) == 0
    b, c = points3(a, u, v)
    d = plus(a, w)
    droit = next(n for n, x, y in (('A', u, v), ('B', moins(a, b), moins(c, b)), ('C', moins(a, c), moins(b, c))) if dot(x, y) == 0)
    t = triangle(a, b, c)
    k1, k2 = (''.join(sorted(droit + n)) for n in 'ABC' if n != droit)
    vol = abs(F(det(u, v, w))) / 6
    aire = racine(t[k1] * t[k2], F(1, 2))
    return variation(REPERE + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)} et {pt("D", d)}. On admet que la droite $(AD)$ est orthogonale au plan $(ABC)$, et que le triangle $ABC$ est rectangle en ${droit}$.\n\nLe volume du tétraèdre $ABCD$ est égal à $?$.', [],
                     [reponse(fr(vol), (fr(vol * 3), 'Tiers oublié', 'Le volume est le tiers du produit de l\'aire de la base par la hauteur.'), (fr(vol * 2), 'Moitié oubliée', 'L\'aire du triangle de base est la moitié du produit des côtés de l\'angle droit.'), (fr(vol * 6), 'Tiers et moitié oubliés', 'Il manque le tiers du volume et la moitié de l\'aire.'))],
                     [f'${k1}={racine(t[k1])}$ et ${k2}={racine(t[k2])}$ : l\'aire du triangle $ABC$ est ${aire}$.', f'La hauteur est $AD={racine(dot(w, w))}$.', f'$V=\\dfrac{{1}}{{3}}\\times {aire}\\times {racine(dot(w, w))}={COULEUR % fr(vol)}$.'],
                     'Prends le triangle $ABC$ comme base : la hauteur est alors $AD$.')


V27C = [volume27(*x) for x in [((1, 0, 2), (1, 1, 0), (1, -1, 0), (0, 0, 3)), ((0, 1, 1), (2, 1, 0), (1, 3, 0), (0, 0, 2)), ((2, 0, -1), (1, 1, 1), (1, -1, 0), (1, 1, -2)), ((-1, 2, 0), (2, 1, 2), (1, 2, -2), (-2, 2, 1)), ((1, 1, 3), (1, 0, 1), (2, 0, 0), (0, 4, 0))]]
probleme('O27c-volume', T27 % 3, 'Volume d\'un tétraèdre dont une arête est orthogonale à une face.', 'TSPE-625', V27C, vides(V27C), level=2, delay=210)

# --- Objectif 28 : choisir la démarche -------------------------------------------------------------------------------------------------
T28 = 'Choisir la démarche pour un angle, une longueur, une distance ou une aire : cas %d'
O28 = ['calculer un cosinus avec le produit scalaire', 'développer le carré d\'une norme', 'chercher un projeté orthogonal', 'vérifier un angle droit par un produit scalaire nul']
M28 = {0: ('Cosinus', 'On ne cherche pas la mesure d\'un angle quelconque ici, ou il est déjà connu.'), 1: ('Carré d\'une norme', 'Développer le carré d\'une norme sert à trouver la longueur entre deux points ou la norme d\'une somme.'), 2: ('Projeté orthogonal', 'Le projeté sert quand on cherche une distance à une droite ou à un plan, ou une hauteur.'), 3: ('Angle droit', 'Ici, il n\'y a pas d\'angle droit à démontrer.')}
XY = 'Dans un repère orthonormé, on connaît les coordonnées de tous les points. '


def demarche(donnees, but, j, raison):
    return au_choix(f'{donnees}Pour {but}, le plus direct est de :', O28, j, M28, [], [raison, f'On choisit de **{O28[j]}**.'], 'Que cherche-t-on : un angle, une longueur, une distance ou un angle droit ?')


AB_AC = '\\overrightarrow{AB}\\cdot\\overrightarrow{AC}'
V28A = [demarche(XY, f'trouver une mesure de l\'angle ${angle("BAC")}$', 0, f'On calcule ${AB_AC}$, $AB$ et $AC$, puis le cosinus.'),
        demarche(f'Dans l\'espace, on connaît $AB$, $AC$ et l\'angle ${angle("BAC")}$. ', 'calculer $BC$', 1, '$BC^2$ est le carré de la norme de $\\overrightarrow{AC}-\\overrightarrow{AB}$.'),
        demarche('Dans l\'espace, on connaît $\\|\\vec{u}\\|$, $\\|\\vec{v}\\|$ et $\\vec{u}\\cdot\\vec{v}$. ', 'calculer $\\|\\vec{u}+2\\vec{v}\\|$', 1, 'Le carré de cette norme se développe avec les trois données.'),
        demarche(XY, 'démontrer que le triangle $ABC$ est rectangle en $A$', 3, f'On montre que ${AB_AC}=0$.'), demarche(f'Dans l\'espace, on connaît $AB$, $AC$ et ${AB_AC}$. ', f'trouver une mesure de l\'angle ${angle("BAC")}$', 0, 'Le quotient du produit scalaire par $AB\\times AC$ donne le cosinus.')]
modele('O28a-angle-ou-longueur', T28 % 1, 'Pour un angle ou une longueur.', 'TSPE-354', V28A, vides(V28A), delay=60)
V28B = [demarche(XY, 'calculer la distance du point $M$ au plan $(ABC)$', 2, 'La distance à un plan est la distance au projeté orthogonal sur ce plan.'), demarche(XY, 'calculer la distance du point $M$ à la droite $(AB)$', 2, 'La distance à une droite est la distance au projeté orthogonal sur cette droite.'),
        demarche(XY, 'savoir si l\'aire du triangle $ABC$ est égale à la moitié de $AB\\times AC$', 3, 'Cette formule est vraie quand l\'angle en $A$ est droit.'), demarche(XY, 'calculer la hauteur issue de $D$ dans le tétraèdre $ABCD$', 2, 'La hauteur joint $D$ à son projeté orthogonal sur le plan $(ABC)$.'),
        demarche(f'Dans l\'espace, on connaît $AB$, $AC$ et ${AB_AC}$. L\'aire du triangle $ABC$ est la moitié de $AB\\times AC\\times\\sin{angle("BAC")}$. ', f'trouver l\'angle ${angle("BAC")}$, puis cette aire', 0, 'Le cosinus donne l\'angle, puis son sinus, donc l\'aire.')]
modele('O28b-distance-ou-aire', T28 % 2, 'Pour une distance ou une aire.', 'TSPE-354', V28B, vides(V28B), delay=60)
