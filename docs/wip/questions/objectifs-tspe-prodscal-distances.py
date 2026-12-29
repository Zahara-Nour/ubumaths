"""Écrit les 9 modèles neufs des objectifs « Projeté orthogonal et distances » (21 à 24), produit scalaire, Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-distances.py scripts/questions/tspe-objectifs-produit-scalaire-distances
"""
import sys

from objectifs_espace_commun import colineaires, det, nul, plus, qcm_points
from objectifs_prodscal_commun import (COULEUR, F, Metrique, PROJETE, REPERE, U, carres, dot, fr, groupe, moins, produits, pt, racine, ranger, reponse, triplet, variation, ve, vec, vides)

modele = groupe(sys.argv[1], PROJETE, ('T_SPE',))
N, P = '\\vec{n}', '\\mathcal{P}'


def cube(c, *points):
    return Metrique((c, c, c), points)


# --- Objectif 21 : projeté orthogonal ------------------------------------------------------------------------------------
T21 = 'Trouver un projeté orthogonal dans un solide : cas %d'


def projete(fig, x, sur, juste, autres):
    plan = len(sur) == 3
    dirs = [sur[:2], sur[0] + sur[2]] if plan else [sur]

    def dedans(h):
        w = fig.v(sur[0] + h)
        return det(fig.v(dirs[0]), fig.v(dirs[1]), w) == 0 if plan else colineaires(fig.v(sur), w)

    bon = lambda h: dedans(h) and all(fig.ps(x + h, d) == 0 for d in dirs)
    assert bon(juste) and not any(bon(a) for a in autres) and not dedans(x)
    quoi = f'{"le plan" if plan else "la droite"} $({sur})$'
    ou = 'dans le plan' if plan else 'sur la droite'

    def message(h):
        return ('Pas orthogonal', f'Ce point est {ou}, mais l\'angle n\'est pas droit.') if dedans(h) else ('Point extérieur', f'Le projeté doit être {ou}.')

    xh = vec(x + juste)
    return qcm_points(fig.intro(f'{"plans" if plan else "droites"}: ({sur})') + f'\n\nLe projeté orthogonal de ${x}$ sur {quoi} est :', juste, autres, message,
                      [f'${juste}$ est {ou}.', ' et '.join(f'${xh}\\cdot{vec(d)}=0$' for d in dirs) + (f' : ${xh}$ est orthogonal au plan.' if plan else ' : les droites sont perpendiculaires.'), f'Le projeté est ${COULEUR % juste}$.'],
                      f'Cherche le point {"du plan" if plan else "de la droite"} qui forme un angle droit avec ${x}$.')


O_, K = ('O', 'centre', 'ABCD'), ('K', 'centre', 'ABCDEFGH')
V21A = [projete(cube(4, O_, K), 'B', 'ACG', 'O', ['A', 'C', 'K']), projete(cube(4, ('I', 'centre', 'BCGF')), 'C', 'ABG', 'I', ['B', 'G', 'F']), projete(cube(4, ('J', 'milieu', 'BD'), ('I', '2/3', 'GJ')), 'E', 'BDG', 'I', ['G', 'B', 'J']),
        projete(cube(4, ('I', 'milieu', 'AB'), O_), 'H', 'ABC', 'D', ['A', 'O', 'E']), projete(cube(4, ('I', 'centre', 'EFGH'), K), 'F', 'ACG', 'I', ['E', 'G', 'K']), projete(cube(4, ('I', 'milieu', 'EF'), ('J', 'milieu', 'AB')), 'I', 'ABC', 'J', ['A', 'B', 'D'])]
modele('O21a-sur-un-plan', T21 % 1, 'Sur un plan.', 'TSPE-561', V21A, vides(V21A), delay=75)
V21B = [projete(cube(4, O_), 'E', 'BD', 'O', ['B', 'D', 'A']), projete(cube(4, ('I', 'milieu', 'AB')), 'G', 'AB', 'B', ['A', 'I', 'F']), projete(cube(4, ('I', 'milieu', 'EB')), 'D', 'EB', 'I', ['E', 'B', 'A']),
        projete(cube(4, K, ('J', '1/3', 'CE')), 'B', 'CE', 'J', ['C', 'E', 'K']), projete(cube(4, O_), 'H', 'AC', 'O', ['A', 'C', 'D']), projete(cube(4, ('I', 'milieu', 'AE')), 'C', 'AE', 'A', ['E', 'I', 'B'])]
modele('O21b-sur-une-droite', T21 % 2, 'Sur une droite.', 'TSPE-350', V21B, vides(V21B), delay=75)

# --- Objectif 22 : distance à une droite -----------------------------------------------------------------------------------------
T22 = 'Calculer la distance d\'un point à une droite : %s'


def droite22(a, u, t, w):
    """M = A + t u + w, w orthogonal à u : distance |w|."""
    assert dot(u, w) == 0 and t
    h = plus(a, u, t)
    m = plus(h, w)
    return h, m, moins(m, a)


def donnees22(a, u, m):
    return REPERE + f'la droite $d$ passant par {pt("A", a)}, de vecteur directeur {ve(U, u)}, et le point {pt("M", m)}. $H$ est le projeté orthogonal de $M$ sur $d$.'


def calcul22(a, u, t, w):
    h, m, am = droite22(a, u, t, w)
    return [f'${vec("AH")}=t{U}$ et ${vec("MH")}\\cdot{U}=0$ : $t=\\dfrac{{{vec("AM")}\\cdot{U}}}{{\\|{U}\\|^2}}=\\dfrac{{{fr(dot(am, u))}}}{{{fr(dot(u, u))}}}={fr(t)}$.', f'Donc {pt("H", h)} et {ve(vec("MH"), moins(h, m))}.', f'$MH=\\sqrt{{{carres(moins(h, m))}}}={COULEUR % racine(dot(w, w))}$.']


def coord22(a, u, t, w):
    h, m, am = droite22(a, u, t, w)
    return variation(donnees22(a, u, m) + ' Donne la valeur exacte.\n\nLa distance de $M$ à $d$ est $MH=?$.', [],
                     [reponse(racine(dot(w, w)), (racine(dot(am, am)), 'Distance au point A', 'C\'est la distance $AM$ : elle ne se mesure pas perpendiculairement à la droite.'), (racine(t * t * dot(u, u)), 'Longueur AH', 'C\'est la longueur $AH$, sur la droite.'), (fr(dot(w, w)), 'Racine oubliée', 'C\'est le carré de la distance.'))],
                     calcul22(a, u, t, w), 'Cherche d\'abord le réel $t$ tel que $\\overrightarrow{AH}=t\\,\\vec{u}$, avec $\\overrightarrow{MH}$ orthogonal à $\\vec{u}$.')


V22A = [coord22(*x) for x in [((1, 0, 2), (1, 1, 0), 2, (1, -1, 1)), ((0, 1, -1), (1, -1, 1), 1, (2, 1, -1)), ((2, 1, 0), (2, 0, 1), -1, (1, 3, -2)), ((-1, 2, 1), (1, 2, 2), 1, (2, 1, -2)), ((3, 0, 1), (0, 1, -1), 3, (1, 1, 1))]]
modele('O22a-coordonnees', T22 % 'cas 1', 'Avec des coordonnées ; droite donnée par un point et un vecteur directeur.', 'TSPE-356', V22A, vides(V22A), level=3, delay=240)


def solide22(fig, x, d):
    p, q = d
    s, l2, x2 = fig.ps(p + x, d), fig.carre(d), fig.carre(p + x)
    t = s / l2
    ph2 = t * t * l2
    r = x2 - ph2
    assert t not in (0, 1) and r > 0
    return variation(fig.intro(f'droites: ({d})') + f'\n\nDonne la valeur exacte. La distance de ${x}$ à la droite $({d})$ est égale à $?$.', [],
                     [reponse(racine(r), (racine(x2), 'Distance à un point', f'C\'est la longueur ${p}{x}$ : elle ne se mesure pas perpendiculairement à la droite.'), (racine(ph2), 'Longueur sur la droite', 'C\'est une longueur prise sur la droite, pas la distance à la droite.'), (racine(fig.carre(q + x)), 'Distance à un point', f'C\'est la longueur ${q}{x}$ : elle ne se mesure pas perpendiculairement à la droite.'))],
                     [f'On note $K$ le projeté orthogonal de ${x}$ sur $({d})$. ${vec(p + x)}\\cdot{vec(d)}={fr(s)}$ et ${d}^2={fr(l2)}$, donc ${vec(p + "K")}={fr(t)}{vec(d)}$.', f'${p}K^2={fr(ph2)}$ et ${p}{x}^2={fr(x2)}$.', f'Le triangle ${p}K{x}$ est rectangle en $K$ : ${x}K^2={fr(x2)}-{fr(ph2)}={fr(r)}$.', f'${x}K={COULEUR % racine(r)}$.'],
                     'Place le projeté orthogonal du point sur la droite, puis utilise le triangle rectangle obtenu.')


V22B = [solide22(cube(4), 'A', 'BD'), solide22(cube(2), 'E', 'BD'), solide22(cube(3), 'A', 'BH'), solide22(cube(2), 'D', 'EB'), solide22(Metrique((2, 2, 1)), 'A', 'BH'), solide22(Metrique((4, 3, 2)), 'B', 'AC')]
modele('O22b-solide', T22 % 'cas 2', 'Dans un solide.', 'TSPE-356', V22B, vides(V22B), level=3, delay=210)


def guide22(a, u, t, w):
    h, m, am = droite22(a, u, t, w)
    s, n = dot(am, u), dot(u, u)
    sens = 'Pars de $A$ et ajoute $t$ fois le vecteur directeur.'
    return variation(donnees22(a, u, m) + f' On cherche $t$ tel que ${vec("AH")}=t{U}$. Donne les valeurs exactes.\n\n${vec("AM")}\\cdot{U}=?$ et $\\|{U}\\|^2=?$\n\nDonc $t=?$.\n\nLe point $H$ a pour coordonnées $(?\\,;\\,?\\,;\\,?)$.\n\nLa distance de $M$ à $d$ est $MH=?$.', [],
                     [reponse(fr(s), (fr(-s), 'Sens du vecteur', 'Coordonnées de $\\overrightarrow{AM}$ : arrivée moins départ.'), (fr(dot(m, u)), 'Coordonnées de M', 'Utilise le vecteur $\\overrightarrow{AM}$, pas les coordonnées de $M$.')), reponse(fr(n), (racine(n), 'Norme au lieu de son carré', 'On demande le carré de la norme.')),
                      reponse(str(F(t)), (str(F(1) / F(t)), 'Quotient inversé', 'Divise le produit scalaire par le carré de la norme.'), (str(-F(t)), 'Signe', 'Vérifie le signe du produit scalaire.')),
                      *(reponse(fr(x), (fr(2 * F(p) - x), 'Signe', sens), (fr(x - p), 'Point A oublié', sens)) for x, p in zip(h, a)), reponse(racine(dot(w, w)), (fr(dot(w, w)), 'Racine oubliée', 'C\'est le carré de la distance.'), (racine(dot(am, am)), 'Distance au point A', 'C\'est $AM$, pas $MH$.'))],
                     [f'{ve(vec("AM"), am)}, donc ${vec("AM")}\\cdot{U}={COULEUR % fr(s)}$ et $\\|{U}\\|^2={COULEUR % fr(n)}$.', f'$t={COULEUR % fr(t)}$ et $H{COULEUR % triplet(*map(fr, h))}$.', f'{ve(vec("MH"), moins(h, m))}, donc $MH={COULEUR % racine(dot(w, w))}$.'],
                     f'Comme ${vec("MH")}\\cdot{U}=0$, on a $t\\times\\|{U}\\|^2={vec("AM")}\\cdot{U}$.')


V22E = [guide22((1, 2, 0), (1, 0, 1), 2, (1, 1, -1)), guide22((0, 1, 1), (1, 1, 1), 1, (1, -2, 1)), guide22((2, -1, 3), (1, 2, 0), -1, (2, -1, 2)), guide22((-1, 0, 2), (2, 1, -1), 1, (0, 1, 1))]
modele('O22e-guide', T22 % 'pas à pas', 'Guidé : le réel t, le projeté, la distance.', 'TSPE-356', V22E, vides(V22E), delay=240)

# --- Objectif 23 : distance à un plan ---------------------------------------------------------------------------------------------
T23 = 'Calculer la distance d\'un point à un plan : cas %d'


def donnees23(a, n, m):
    return REPERE + f'le plan ${P}$ passant par {pt("A", a)}, de vecteur normal {ve(N, n)}, et le point {pt("M", m)}.'


def coord23(a, n, t, w):
    """H = A + w (w orthogonal à n) ; M = H − t n, donc MH = t n."""
    assert dot(n, w) == 0 and t
    h = plus(a, w)
    m = plus(h, n, -t)
    am = moins(m, a)
    n2, s = dot(n, n), dot(am, n)
    d2 = F(t) ** 2 * n2
    return variation(donnees23(a, n, m) + f' Donne la valeur exacte.\n\nLa distance de $M$ à ${P}$ est égale à $?$.', [],
                     [reponse(racine(d2), (racine(dot(am, am)), 'Distance au point A', 'C\'est la distance $AM$ : elle ne se mesure pas perpendiculairement au plan.'), (fr(abs(s)), 'Norme oubliée', 'Tu as calculé un produit scalaire, pas une distance.'), (racine(dot(w, w)), 'Longueur dans le plan', 'C\'est la longueur $AH$, dans le plan.'))],
                     [f'On note $H$ le projeté orthogonal de $M$ sur ${P}$ : ${vec("MH")}=t{N}$ et ${vec("AH")}\\cdot{N}=0$.', f'${vec("AH")}={vec("AM")}+t{N}$, donc ${fr(s)}+{fr(n2)}t=0$ et $t={fr(t)}$.', f'$MH={fr(abs(F(t))) + chr(92) + "times" if abs(t) != 1 else ""}\\|{N}\\|={COULEUR % racine(d2)}$.'],
                     'Note $H$ le projeté de $M$ : $\\overrightarrow{MH}$ est colinéaire au vecteur normal, et $H$ est dans le plan.')


V23A = [coord23(*x) for x in [((1, 0, 1), (1, 1, 1), -2, (1, -1, 0)), ((0, 2, -1), (2, -1, 2), 1, (1, 2, 0)), ((2, 1, 0), (1, 0, -1), 3, (1, 2, 1)), ((-1, 1, 2), (1, 2, 1), -1, (2, 0, -2)), ((1, -2, 3), (2, 2, 1), 2, (1, 0, -2)), ((0, 0, 4), (3, 1, -1), 1, (1, -1, 2))]]
modele('O23a-coordonnees', T23 % 1, 'Avec des coordonnées ; plan donné par un point et un vecteur normal.', 'TSPE-562', V23A, vides(V23A), level=3, delay=240)


def solide23(c, x, plan, h, ou, fraction, seg):
    """Le projeté de x est h, avec xh = fraction × seg."""
    fig = cube(c, ('O', *h))
    assert fig.v(x + 'O') == plus((0, 0, 0), fig.v(seg), F(fraction)) and all(fig.ps(x + 'O', plan[0] + q) == 0 for q in plan[1:]) and det(fig.v(plan[:2]), fig.v(plan[0] + plan[2]), fig.v(plan[0] + 'O')) == 0
    l2 = fig.carre(seg)
    juste = racine(l2, F(fraction))
    return variation(cube(c).intro(f'plans: ({plan})') + f'\n\nDonne la valeur exacte. La distance de ${x}$ au plan $({plan})$ est égale à $?$.', [],
                     [reponse(juste, (racine(l2), 'Segment entier', 'Le projeté n\'est pas au bout de cette diagonale : repère où elle coupe le plan.'), (str(c), 'Longueur de l\'arête', 'L\'arête n\'est pas orthogonale à ce plan.'), (racine(l2, 1 - F(fraction)) if F(fraction) != F(1, 2) else str(F(c, 2)), 'Mauvaise partie du segment', 'Vérifie la position du projeté sur la diagonale.'))],
                     [f'Le projeté de ${x}$ est $O$, {ou} : $O$ est dans le plan, et $({x}O)$ est orthogonale à $({plan[:2]})$ et à $({plan[0]}{plan[2]})$.', f'${x}O={fr(F(fraction))}\\times {seg}$ et ${seg}={racine(l2)}$.', f'La distance est ${COULEUR % juste}$.'],
                     f'Cherche une diagonale issue de ${x}$ qui soit orthogonale au plan. Où coupe-t-elle ce plan ?')


V23B = [solide23(4, 'B', 'ACG', ('centre', 'ABCD'), 'centre de la face $ABCD$', '1/2', 'BD'), solide23(6, 'C', 'ABG', ('centre', 'BCGF'), 'centre de la face $BCGF$', '1/2', 'CF'), solide23(3, 'E', 'BDG', ('centre', 'BDG'), 'centre de gravité du triangle $BDG$', '2/3', 'EC'),
        solide23(6, 'A', 'BDE', ('centre', 'BDE'), 'centre de gravité du triangle $BDE$', '1/3', 'AG'), solide23(5, 'G', 'BDH', ('centre', 'EFGH'), 'centre de la face $EFGH$', '1/2', 'GE')]
modele('O23b-solide', T23 % 2, 'Dans un cube ; plan diagonal.', 'TSPE-562', V23B, vides(V23B), level=3, delay=210)

# --- Objectif 24 : étapes à remettre dans l'ordre --------------------------------------------------------------------------------------
T24 = 'Remettre dans l\'ordre le calcul d\'une distance : cas %d'


def en_t(a, k):
    """« a + k t » écrit simplement."""
    a, k = F(a), F(k)
    if not k:
        return fr(a)
    m = ('' if abs(k) == 1 else fr(abs(k))) + 't'
    return ('-' if k < 0 else '') + m if not a else fr(a) + ('-' if k < 0 else '+') + m


def point_t(nom, a, k):
    return f'${nom}\\left({"\\,;\\,".join(en_t(x, y) for x, y in zip(a, k))}\\right)$'


def etapes24(debut, second, p, u, q, t, equation):
    """H = p + t u ; `q` : le point d'où part le second vecteur."""
    h = plus(p, u, t)
    v0 = moins(p, q)
    b, a = dot(v0, u), dot(u, u)
    assert b + a * t == 0
    return h, [f'{debut}, donc {point_t("H", p, u)}.', f'Ce point $H$ donne le vecteur ${second}$ de coordonnées ${triplet(*(en_t(x, y) for x, y in zip(v0, u)))}$.', f'{equation} : ${en_t(b, a)}=0$, soit $t={fr(t)}$.']


def ordre_droite(a, u, t, w):
    h, m, _ = droite22(a, u, t, w)
    hh, r = etapes24(f'$H$ est sur $d$ : ${vec("AH")}=t{U}$', vec('MH'), a, u, m, F(t), f'Ce vecteur est orthogonal à ${U}$')
    return donnees22(a, u, m) + ' On calcule la distance de $M$ à $d$. Remets les étapes dans l\'ordre.', [*r, f'On remplace $t$ par ${fr(t)}$ : {pt("H", hh)}.', f'Conclusion : la distance est $MH={racine(dot(w, w))}$.']


def ordre_plan(a, n, t, w):
    h = plus(a, w)
    m = plus(h, n, -t)
    hh, r = etapes24(f'$({"MH"})$ est orthogonale à ${P}$ : ${vec("MH")}=t{N}$', vec('AH'), m, n, a, F(t), f'$H$ est dans ${P}$, donc ce vecteur est orthogonal à ${N}$')
    assert tuple(hh) == tuple(map(F, h))
    return donnees23(a, n, m) + f' $H$ est le projeté orthogonal de $M$ sur ${P}$. On calcule la distance de $M$ à ${P}$. Remets les étapes dans l\'ordre.', [*r, f'On remplace $t$ par ${fr(t)}$ : {pt("H", hh)}.', f'Conclusion : la distance est $MH={racine(F(t) ** 2 * dot(n, n))}$.']


ranger(modele, 'O24a-droite', T24 % 1, 'Distance à une droite, avec des données chiffrées.', 'TSPE-356', 'On écrit d\'abord les coordonnées de $H$ en fonction de $t$.',
       ['On traduit d\'abord que $H$ est sur la droite, puis que $(MH)$ lui est perpendiculaire : on trouve $t$.', 'Avec $t$, on a le point $H$, puis la distance $MH$.'], [ordre_droite((1, 0, 2), (1, 1, 0), 2, (1, -1, 1)), ordre_droite((0, 1, 1), (1, -1, 2), 1, (1, 1, 0)), ordre_droite((2, 1, 0), (2, 0, 1), -1, (1, 3, -2))], level=2, delay=150)
ranger(modele, 'O24b-plan', T24 % 2, 'Distance à un plan, avec des données chiffrées.', 'TSPE-562', 'On écrit d\'abord les coordonnées de $H$ en fonction de $t$, à partir de celles de $M$.',
       ['On traduit d\'abord que $(MH)$ est orthogonale au plan, puis que $H$ est dans le plan : on trouve $t$.', 'Avec $t$, on a le point $H$, puis la distance $MH$.'], [ordre_plan((1, 0, 1), (1, 1, 1), -2, (1, -1, 0)), ordre_plan((0, 2, -1), (2, -1, 2), 1, (1, 2, 0)), ordre_plan((2, 1, 0), (1, 0, -1), 3, (1, 2, 1))], level=2, delay=150)
