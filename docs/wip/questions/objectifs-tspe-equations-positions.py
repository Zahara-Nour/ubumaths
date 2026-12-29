"""Écrit les 12 modèles neufs des objectifs « Positions relatives et intersections » (15 à 20), équations dans l'espace, Tle spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-tspe-equations-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-equations-positions.py scripts/questions/tspe-objectifs-equations-positions
"""
import sys

from objectifs_equations_commun import (COULEUR, F, N, P, POSITIONS, Q, REPERE, U, aff, au_choix, colineaires, dot, droite, droites, eq, fr, groupe, lineaire, moins, par_point, plus, position, produits, pt, rapport, rep, reponse, systeme, valeur, variation, ve, vec, vides)
from objectifs_espace_commun import Figure, triplet

modele = groupe(sys.argv[1], POSITIONS, ('T_SPE',))
V = '\\vec{v}'
AXE = 'xyz'


def k_de(k):
    return '' if k == 1 else '-' if k == -1 else fr(k)


def coords(xs, *extra):
    """Les trois cases des coordonnées d'un point ; `extra(i)` rendu par situation : erreurs (valeur, nom, message)."""
    return [reponse(str(x), *((str(e[i]), n, m) for e, n, m in extra if e[i] != x)) for i, x in enumerate(xs)]


# --- Objectif 15 : position relative de deux droites --------------------------------------------------------------------------------
T15 = 'Trouver la position relative de deux droites : cas %d'
O15 = ['sécantes', 'strictement parallèles', 'confondues', 'non coplanaires']
M15 = {0: ('Sécantes', 'Vérifie les trois lignes du système : y a-t-il un seul point commun ?'), 1: ('Strictement parallèles', 'Compare les vecteurs directeurs, puis cherche un point commun.'), 2: ('Confondues', 'Il faudrait la même direction et un point commun.'), 3: ('Non coplanaires', 'Il faudrait des directions différentes et aucun point commun.')}
H15 = 'Compare d\'abord les vecteurs directeurs. S\'ils ne sont pas colinéaires, cherche un point commun avec le système d\'inconnues $t$ et $s$.'


def systeme_ts(d, e):
    (a, u), (b, v) = d, e
    return systeme([f'{aff(x, k)}={aff(y, m, "s")}' for x, k, y, m in zip(a, u, b, v)])


def pas15(d, e):
    (a, u), (b, v) = d, e
    j, r = position(d, e)
    dits = [f'Vecteurs directeurs : {ve(U, u)} et {ve(V, v)}.']
    if j in (1, 2):
        i = next(i for i in range(3) if u[i])
        t = (F(b[i]) - a[i]) / u[i]
        m = plus(a, u, t)
        dits += [f'${V}={k_de(rapport(u, v))}{U}$ : les droites ont la même direction.', f'Le point {pt("B", b)} de $d\'$ est-il sur $d$ ? La ligne de ${AXE[i]}$ donne $t={fr(t)}$, qui correspond au point {pt("", m)}' + (' : c\'est $B$, donc les droites ont un point commun.' if j == 2 else ' : ce n\'est pas $B$, donc $B$ n\'est pas sur $d$.')]
    elif j == 0:
        t, s = r
        dits += [f'${U}$ et ${V}$ ne sont pas colinéaires. On cherche un point commun : ${systeme_ts(d, e)}$.', f'Les trois lignes sont vérifiées pour $t={fr(t)}$ et $s={fr(s)}$ : le point commun est {pt("I", plus(a, u, t))}.']
    else:
        t, s, i1, i2 = r
        k = ({0, 1, 2} - {i1, i2}).pop()
        dits += [f'${U}$ et ${V}$ ne sont pas colinéaires. On cherche un point commun : ${systeme_ts(d, e)}$.', f'Les lignes de ${AXE[i1]}$ et de ${AXE[i2]}$ donnent $t={fr(t)}$ et $s={fr(s)}$. La ligne de ${AXE[k]}$ donne alors ${fr(plus(a, u, t)[k])}={fr(plus(b, v, s)[k])}$, ce qui est faux : il n\'y a pas de point commun.']
    return j, dits


def pos15(d, e, attendu):
    j, r = pas15(d, e)
    assert j == attendu, (d, e, position(d, e))
    return au_choix(REPERE.replace(' orthonormé', '') + droites(d, e) + '\n\nCes droites sont :', O15, j, M15, [], [*r, f'Les droites sont **{O15[j]}**.'], H15)


V15A = [pos15(*x) for x in [(((1, 0, 2), (2, -1, 1)), ((3, 1, 0), (-4, 2, -2)), 1), (((2, 1, -1), (1, 3, -2)), ((4, 7, -5), (2, 6, -4)), 2), (((0, 2, 1), (-1, 1, 3)), ((-1, 3, 5), (1, -1, -3)), 1), (((3, -1, 0), (2, 2, -1)), ((1, -3, 1), (-2, -2, 1)), 2), (((-1, 4, 2), (3, 0, -1)), ((2, 5, 1), (6, 0, -2)), 1), (((0, 0, 5), (1, -2, 2)), ((3, -6, 11), (-3, 6, -6)), 2)]]
modele('O15a-meme-direction', T15 % 1, 'Vecteurs directeurs colinéaires : parallèles ou confondues.', 'TSPE-567', V15A, vides(V15A), level=2, delay=150)


def croise(m, u, v, t, s, decale=(0, 0, 0)):
    """Deux droites qui passent par m (paramètres t et s), la seconde décalée."""
    return (tuple(map(int, plus(m, u, -t))), u), (tuple(map(int, plus(plus(m, v, -s), decale))), v)


V15B = [pos15(*croise(*x), 0 if len(x) == 5 else 3) for x in [((3, 1, 2), (1, 2, -1), (2, -1, 1), 2, 1), ((2, 0, 1), (1, -1, 2), (3, 1, 0), 1, 1, (0, 0, 2)), ((0, 4, -1), (2, 1, 1), (-1, 3, 2), -1, 2), ((1, 3, 2), (2, 1, -1), (1, -2, 3), 1, -1, (0, 0, 1)), ((-2, 1, 3), (1, 0, 2), (2, 1, -1), 1, -2), ((1, 1, 1), (1, 2, 1), (-1, 1, 3), 2, 1, (0, 0, -3)), ((4, -1, 0), (3, 1, -2), (1, 1, 1), 1, 2)]]
modele('O15b-directions-differentes', T15 % 2, 'Vecteurs directeurs non colinéaires : sécantes ou non coplanaires.', 'TSPE-567', V15B, vides(V15B), level=2, delay=210)

# --- Objectif 16 : point d'intersection de deux droites ------------------------------------------------------------------------------------
T16 = 'Calculer le point d\'intersection de deux droites : %s'
AUTRE = ('Paramètres confondus', 'Le point commun n\'a pas le même paramètre sur les deux droites : ne remplace pas la valeur de l\'un dans l\'autre.')
DEPART = ('Point de paramètre 0', 'C\'est le point de départ de la représentation. Remplace le paramètre par sa valeur.')


def inter16(d, e, enonce=None, avant=()):
    (a, u), (b, v) = d, e
    j, (t, s) = position(d, e)
    assert j == 0 and t != s
    i = plus(a, u, t)
    return variation(enonce or (REPERE.replace(' orthonormé', '') + droites(d, e) + '\n\nElles sont sécantes en un point $I(?\\,;\\,?\\,;\\,?)$.'), [], coords(i, (plus(a, u, s), *AUTRE), (a, *DEPART), (b, *DEPART)),
                     [*avant, f'On cherche $t$ et $s$ tels que ${systeme_ts(d, e)}$.', f'On trouve $t={fr(t)}$ et $s={fr(s)}$, qui vérifient les trois lignes.', f'En remplaçant $t$ par ${fr(t)}$ sur la première droite : ${COULEUR % pt("I", i)[1:-1]}$.'],
                     'Au point commun, les trois coordonnées sont égales. Résous le système d\'inconnues $t$ et $s$.')


V16A = [inter16(*croise(*x)) for x in [((3, 2, -1), (1, 1, -2), (2, -1, 1), 2, 1), ((-1, 4, 2), (2, -1, 1), (1, 3, -1), -1, 2), ((2, 0, 5), (3, 1, 2), (-1, 2, 1), 1, -1), ((0, 3, 1), (1, -2, 4), (3, 1, 1), -2, 1), ((4, -2, 3), (1, 2, 0), (2, 1, -3), 3, 1)]]
modele('O16a-deux-representations', T16 % 'cas 1', 'Deux droites sécantes données par des représentations paramétriques.', 'TSPE-372', V16A, vides(V16A), level=2, delay=180)


def inter16ab(m, u, v, t, s):
    (a, _), e = croise(m, u, v, t, s)
    b = plus(a, u)
    return inter16((a, u), e, REPERE.replace(' orthonormé', '') + f'les points {pt("A", a)} et {pt("B", b)}, et {droite("d", *e, "s")}\n\nLes droites $(AB)$ et $d$ sont sécantes en un point $I(?\\,;\\,?\\,;\\,?)$.', [f'{ve(vec("AB"), u)} dirige $(AB)$, qui a pour représentation paramétrique ${rep(a, u)}$.'])


V16B = [inter16ab(*x) for x in [((5, 1, 0), (2, 1, -1), (1, -1, 3), 2, 1), ((1, 3, 4), (-1, 2, 1), (2, 1, 3), 3, -1), ((2, -2, 1), (1, -3, 2), (3, 1, 1), -1, 2), ((0, 5, 2), (1, 1, -2), (-2, 3, 1), 2, -1), ((3, 1, -4), (2, 0, 3), (1, 2, -1), -2, 1)]]
modele('O16b-deux-points', T16 % 'cas 2', 'Une droite donnée par deux points, l\'autre par une représentation.', 'TSPE-567', V16B, vides(V16B), level=2, delay=240)


def guide16(*x):
    d, e = croise(*x)
    (a, u), (b, v) = d, e
    _, (t, s) = position(d, e)
    i = plus(a, u, t)
    return variation(REPERE.replace(' orthonormé', '') + droites(d, e) + f'\n\nElles sont sécantes en un point $I$.\n\nOn résout le système :\n\n$${systeme_ts(d, e)}$$\n\nOn trouve $t=?$ et $s=?$.\n\nDonc $I(?\\,;\\,?\\,;\\,?)$.', [],
                     [reponse(str(t), (str(s), 'Paramètres échangés', '$t$ est le paramètre de la première droite.'), (str(-t), 'Signe', 'Vérifie cette valeur dans les trois lignes du système.')), reponse(str(s), (str(t), 'Paramètres échangés', '$s$ est le paramètre de la deuxième droite.'), (str(-s), 'Signe', 'Vérifie cette valeur dans les trois lignes du système.')), *coords(i, (plus(a, u, s), *AUTRE), (a, *DEPART), (b, *DEPART))],
                     [f'Deux lignes donnent $t={COULEUR % fr(t)}$ et $s={COULEUR % fr(s)}$. La troisième ligne est vérifiée.', f'En remplaçant $t$ par ${fr(t)}$ sur $d$ : ${COULEUR % pt("I", i)[1:-1]}$.', f'On retrouve le même point en remplaçant $s$ par ${fr(s)}$ sur $d\'$.'],
                     'Utilise deux lignes pour trouver $t$ et $s$, puis vérifie la troisième. Une ligne qui n\'a qu\'une inconnue se résout tout de suite.')


V16E = [guide16(*x) for x in [((3, 1, 2), (1, 2, 0), (2, -1, 1), 2, 1), ((1, 4, 0), (2, 1, -1), (0, 1, 3), 1, 2), ((-2, 3, 5), (1, 0, 2), (3, 1, 1), -1, 1), ((2, 2, 1), (1, -1, 3), (1, 2, 0), 1, -2)]]
modele('O16e-guide', T16 % 'pas à pas', 'Guidé : le système, les deux paramètres, puis le point.', 'TSPE-372', V16E, vides(V16E), level=2, delay=210)

# --- Objectifs 17 et 18 : droite et plan -------------------------------------------------------------------------------------------------------
O17 = [f'sécants', f'strictement parallèles', f'tels que $d$ est contenue dans ${P}$']
M17 = {0: ('Sécants', 'Calcule le produit scalaire du vecteur directeur et du vecteur normal : il est nul.'), 1: ('Strictement parallèles', 'Calcule le produit scalaire du vecteur directeur et du vecteur normal, puis teste un point de $d$ dans l\'équation du plan.'), 2: ('Droite contenue dans le plan', 'Il faudrait qu\'un point de $d$ vérifie l\'équation du plan, et que la droite soit parallèle au plan.')}


def en_t(plan, a, u):
    """L'équation du plan où x, y, z sont remplacés : (constante, coefficient de t)."""
    return valeur(plan, a), dot(plan[:3], u)


def substitue(plan, a, u):
    """« 2(1+t)-(3-t)+4=0 »."""
    t = ''
    for k, c, m in zip(plan[:3], a, u):
        if k:
            t += ('-' if k < 0 else '+' if t else '') + ('' if abs(k) == 1 else fr(abs(k))) + f'({aff(c, m)})'
    d = F(plan[3])
    return t + ('' if not d else ('-' if d < 0 else '+') + fr(abs(d))) + '=0'


def pos17(a, u, n, attendu, ecart=0):
    plan = (*n, -dot(n, a) + ecart)
    c, k = en_t(plan, a, u)
    j = 0 if k else 1 if c else 2
    assert j == attendu
    r = [f'{ve(U, u)} dirige $d$ et {ve(N, n)} est normal à ${P}$ : ${U}\\cdot{N}={produits(u, n)}={fr(k)}$.']
    r += [f'Ce produit scalaire n\'est pas nul : $d$ et ${P}$ sont **sécants**.'] if j == 0 else [f'Il est nul : $d$ est parallèle à ${P}$.', f'Le point {pt("A", a)} de $d$ donne ${fr(c)}$ dans le membre de gauche de l\'équation : ' + (f'il n\'est pas dans ${P}$. $d$ et ${P}$ sont **strictement parallèles**.' if j == 1 else f'il est dans ${P}$. $d$ est **contenue** dans ${P}$.')]
    return au_choix(REPERE + droite('d', a, u) + f'\n\net le plan ${P}$ d\'équation ${eq(plan)}$.\n\n$d$ et ${P}$ sont :', O17, j, M17, [], r, f'Compare un vecteur directeur de $d$ et un vecteur normal à ${P}$. Si leur produit scalaire est nul, teste un point de $d$.')


V17 = [pos17(*x) for x in [((1, 0, 2), (2, -1, 1), (1, 3, 1), 1, 4), ((2, 1, -1), (1, 2, 3), (2, -1, 1), 0, 1), ((0, 3, 1), (1, 1, -2), (3, -1, 1), 2), ((-1, 2, 0), (3, 1, 0), (1, -3, 2), 1, -3), ((4, -1, 2), (2, 0, -1), (1, 5, 2), 2), ((1, 1, 1), (4, -2, 6), (2, -1, 3), 0), ((3, 2, -2), (0, 1, 4), (5, -4, 1), 2)]]
modele('O17a-position', 'Trouver la position relative d\'une droite et d\'un plan', 'Sécants, strictement parallèles, ou droite contenue dans le plan.', 'TSPE-567', V17, vides(V17), level=2, delay=120)

T18 = 'Calculer le point d\'intersection d\'une droite et d\'un plan : cas %d'
H18 = f'Remplace $x$, $y$ et $z$ par leurs expressions en fonction de $t$ dans l\'équation du plan.'


def inter18(enonce, a, u, plan, avant=(), repere=None):
    c, k = en_t(plan, a, u)
    t = -F(c) / k
    i = plus(a, u, t)
    assert t and valeur(plan, i) == 0
    return variation(enonce, [], coords(i, (plus(a, u, -t), 'Signe de t', 'Résous à nouveau l\'équation d\'inconnue $t$ : vérifie le signe.'), (a, *DEPART), (u, 'Vecteur au lieu du point', 'Ce sont les coordonnées du vecteur directeur. Il faut celles du point.')),
                     [*avant, f'On remplace dans l\'équation du plan : ${substitue(plan, a, u)}$.', f'On obtient ${aff(c, k)}=0$, donc $t={fr(t)}$.', f'En remplaçant $t$ par ${fr(t)}$ dans la représentation : ${COULEUR % pt("I", i)[1:-1]}$.'], H18)


def cas18(i, u, n, t):
    a = tuple(map(int, plus(i, u, -t)))
    return a, u, par_point(n, i)


def i18a(*x):
    a, u, plan = cas18(*x)
    return inter18(REPERE + droite('d', a, u) + f'\n\net le plan ${P}$ d\'équation ${eq(plan)}$.\n\nIls se coupent en un point $I(?\\,;\\,?\\,;\\,?)$.', a, u, plan)


V18A = [i18a(*x) for x in [((3, 1, -2), (1, -1, 2), (2, 1, 1), 2), ((0, 4, 1), (2, 1, -1), (1, -3, 2), -1), ((-1, 2, 5), (1, 3, 0), (3, 1, -1), 1), ((4, -2, 1), (3, 0, 1), (1, 2, -1), -2), ((2, 3, -1), (-1, 2, 3), (1, 1, 2), 3)]]
modele('O18a-representation', T18 % 1, 'Droite donnée par une représentation paramétrique.', 'TSPE-372', V18A, vides(V18A), delay=150)


def i18b(*x):
    a, u, plan = cas18(*x)
    b = plus(a, u)
    return inter18(REPERE + f'les points {pt("A", a)} et {pt("B", b)}, et le plan ${P}$ d\'équation ${eq(plan)}$.\n\nLa droite $(AB)$ coupe ${P}$ en un point $I(?\\,;\\,?\\,;\\,?)$.', a, u, plan, [f'{ve(vec("AB"), u)} dirige $(AB)$, qui a pour représentation paramétrique ${rep(a, u)}$.'])


V18B = [i18b(*x) for x in [((5, 0, 1), (2, -1, 1), (1, 1, 3), 2), ((1, 4, -2), (1, 2, -1), (2, -1, 3), 3), ((-3, 1, 2), (2, 1, 3), (1, 2, -1), -1), ((2, 2, 6), (1, -2, 1), (3, 1, 2), -2), ((0, -1, 3), (-1, 3, 2), (2, 1, 1), 2)]]
modele('O18b-deux-points', T18 % 2, 'Droite donnée par deux points.', 'TSPE-567', V18B, vides(V18B), level=2, delay=210)
CUBE, PAVE = ('cube', 'cube 4'), ('pavé droit', 'pave 5 3 3')


def i18c(forme, points, pq, trois, n):
    fig = Figure(forme, points)
    a, b = (tuple(map(F, fig.p[x])) for x in pq)
    u = moins(b, a)
    plan = par_point(n, fig.p[trois[0]])
    assert all(valeur(plan, fig.p[x]) == 0 for x in trois)
    enonce = fig.intro(f'droites: ({pq})', f'plans: ({trois})') + f'\n\nDans le repère $(A\\,;\\,{vec("AB")},\\,{vec("AD")},\\,{vec("AE")})$, le plan $({trois})$ a pour équation ${eq(plan)}$.\n\nLa droite $({pq})$ coupe ce plan en un point $I(?\\,;\\,?\\,;\\,?)$.'
    c, k = en_t(plan, a, u)
    t = -F(c) / k
    i = plus(a, u, t)
    return variation(enonce, [], coords(i, (a, 'Point de la droite', f'Ce sont les coordonnées de ${pq[0]}$, qui n\'est pas dans le plan.'), (b, 'Point de la droite', f'Ce sont les coordonnées de ${pq[1]}$, qui n\'est pas dans le plan.'), ((F(1, 2),) * 3, 'Centre du solide', 'Le point cherché n\'est pas le centre du solide : calcule la valeur de $t$.')),
                     [f'Dans ce repère, {pt(pq[0], a)} et {pt(pq[1], b)}.', f'Donc {ve(vec(pq), u)}.', f'$({pq})$ a pour représentation paramétrique ${rep(a, u)}$.', f'On remplace dans l\'équation du plan : ${aff(c, k)}=0$, donc $t={fr(t)}$.', f'Le point cherché est ${COULEUR % pt("I", i)[1:-1]}$.'],
                     f'Lis les coordonnées de ${pq[0]}$ et de ${pq[1]}$ dans le repère, puis écris une représentation paramétrique de la droite.')


V18C = [i18c(CUBE, (), 'AG', 'BDE', (1, 1, 1)), i18c(PAVE, (), 'BH', 'ACF', (1, -1, -1)), i18c(CUBE, (('J', 'milieu', 'GH'),), 'AJ', 'BDE', (1, 1, 1)), i18c(CUBE, (), 'DF', 'ACH', (1, -1, 1)), i18c(PAVE, (('J', 'milieu', 'CG'),), 'AJ', 'BDE', (1, 1, 1)), i18c(CUBE, (('J', 'milieu', 'AE'),), 'JC', 'BDG', (1, 1, -1))]
modele('O18c-solide', T18 % 3, 'Dans un cube ou un pavé droit muni d\'un repère.', 'TSPE-567', V18C, vides(V18C), level=2, delay=240)

# --- Objectif 19 : deux plans -------------------------------------------------------------------------------------------------------------------
O19 = ['sécants', 'strictement parallèles', 'confondus']
M19 = {0: ('Sécants', 'Compare les vecteurs normaux : ils sont colinéaires.'), 1: ('Strictement parallèles', 'Compare les coefficients des deux équations, puis leurs constantes.'), 2: ('Confondus', 'Les deux équations devraient être proportionnelles, constantes comprises.')}
N1, N2 = '\\vec{n}_1', '\\vec{n}_2'


def pos19(p, q):
    col = colineaires(p[:3], q[:3])
    r = [f'Vecteurs normaux : {ve(N1, p[:3])} et {ve(N2, q[:3])}.']
    if not col:
        j = 0
        r.append('Ils ne sont pas colinéaires : les plans ne sont pas parallèles.')
    else:
        k = rapport(p[:3], q[:3])
        j = 2 if k * p[3] == q[3] else 1
        r += [f'${N2}={k_de(k)}{N1}$ : les plans sont parallèles.', f'En multipliant la première équation par ${fr(k)}$, on obtient ${eq(tuple(k * x for x in p))}$ : ' + ('c\'est la deuxième équation.' if j == 2 else 'ce n\'est pas la deuxième équation.')]
    return au_choix(REPERE + f'les plans ${P}$ et ${Q}$ d\'équations :\n\n$${P} : {eq(p)}$$\n\n$${Q} : {eq(q)}$$\n\nCes plans sont :', O19, j, M19, [], [*r, f'Les plans sont **{O19[j]}**.'], 'Compare les vecteurs normaux. S\'ils sont colinéaires, regarde si les équations sont proportionnelles.')


V19 = [pos19(*x) for x in [((1, -2, 3, 4), (2, -4, 6, 5)), ((2, 1, -1, 3), (-4, -2, 2, -6)), ((1, 3, -2, 1), (2, 6, 4, 2)), ((3, 0, -1, 2), (-3, 0, 1, 2)), ((1, 1, 2, -5), (2, 1, 1, -5)), ((2, -4, 6, 8), (1, -2, 3, 4)), ((0, 2, -1, 3), (0, 6, -3, 1))]]
modele('O19a-position', 'Trouver la position relative de deux plans', 'Sécants, strictement parallèles ou confondus.', 'TSPE-567', V19, vides(V19), delay=90)

# --- Objectif 20 : choisir la démarche --------------------------------------------------------------------------------------------------------------
T20 = 'Choisir la démarche pour étudier une position ou une intersection : cas %d'
O20 = ['comparer deux vecteurs directeurs', 'comparer deux vecteurs normaux', 'calculer le produit scalaire d\'un vecteur directeur et d\'un vecteur normal', 'remplacer $x$, $y$ et $z$ dans l\'équation du plan', 'égaler les deux représentations paramétriques']
M20 = {0: ('Deux vecteurs directeurs', 'Ce calcul compare les directions de deux droites.'), 1: ('Deux vecteurs normaux', 'Ce calcul compare les directions de deux plans.'), 2: ('Produit scalaire', 'Ce calcul dit si une droite est parallèle à un plan, sans donner de point.'), 3: ('Remplacer dans l\'équation', 'Ce calcul cherche les points communs à une droite et à un plan.'), 4: ('Égaler les représentations', 'Ce calcul cherche les points communs à deux droites.')}


def demarche20(donnees, but, j, raison):
    return au_choix(REPERE + donnees + f'\n\n{but}\n\nLe calcul le plus direct est de :', O20, j, M20, [], [raison, f'Le calcul le plus direct est de **{O20[j].replace("$x$, $y$ et $z$", "x, y et z")}**.'], 'As-tu deux droites, deux plans, ou une droite et un plan ? Cherches-tu seulement une direction, ou un point ?')


D1, D2 = ((1, 0, 2), (2, -1, 3)), ((0, 3, 1), (1, 1, -2))
P1, Q1 = (2, 1, -1, 4), (1, -3, 2, 5)
DD, DP = droites(D1, D2), droite('d', *D1) + f'\n\net le plan ${P}$ d\'équation ${eq(P1)}$.'
PP = f'les plans ${P}$ et ${Q}$ d\'équations ${eq(P1)}$ et ${eq(Q1)}$.'
AB = f'les points {pt("A", D1[0])} et {pt("B", D2[0])}, et {droite("d", *D2)}'
V20A = [demarche20(DD, 'On veut savoir si $d$ et $d\'$ sont parallèles.', 0, 'Deux droites sont parallèles quand leurs vecteurs directeurs sont colinéaires.'), demarche20(PP, f'On veut savoir si ${P}$ et ${Q}$ sont parallèles.', 1, 'Deux plans sont parallèles quand leurs vecteurs normaux sont colinéaires.'), demarche20(DP, f'On veut savoir si $d$ est parallèle à ${P}$.', 2, 'Une droite est parallèle à un plan quand son vecteur directeur est orthogonal au vecteur normal.'),
        demarche20(AB, 'On veut savoir si $(AB)$ et $d$ sont parallèles.', 0, f'${vec("AB")}$ dirige $(AB)$ : on le compare au vecteur directeur de $d$.')]
modele('O20a-parallelisme', T20 % 1, 'Étudier un parallélisme.', 'TSPE-567', V20A, vides(V20A), delay=60)
V20B = [demarche20(DP, f'On veut le point d\'intersection de $d$ et de ${P}$.', 3, 'Les coordonnées du point vérifient la représentation de la droite et l\'équation du plan : on obtient une équation d\'inconnue $t$.'), demarche20(droites(*croise((3, 1, 2), (1, 2, -1), (2, -1, 1), 2, 1)), 'On veut le point d\'intersection de $d$ et de $d\'$.', 4, 'Les coordonnées du point vérifient les deux représentations : on obtient un système d\'inconnues $t$ et $s$.'),
        demarche20(droite('d', (2, 1, 0), (1, 0, 3)) + f'\n\net le plan ${P}$ d\'équation $z=6$.', f'On veut le point d\'intersection de $d$ et de ${P}$.', 3, 'On remplace $z$ par son expression en fonction de $t$ : on obtient la valeur de $t$, puis le point.'), demarche20(DP, f'On veut savoir pour quelle valeur de $t$ le point de $d$ est dans ${P}$.', 3, 'On obtient une équation d\'inconnue $t$, qui donne la valeur cherchée.')]
modele('O20b-intersection', T20 % 2, 'Trouver un point d\'intersection.', 'TSPE-567', V20B, vides(V20B), delay=60)
