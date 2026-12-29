"""Écrit les 9 modèles neufs des objectifs « Droites et représentations paramétriques » (1 à 4), équations dans l'espace, Tle spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-tspe-equations-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-equations-droites.py scripts/questions/tspe-objectifs-equations-droites
"""
import sys

from objectifs_equations_commun import (COULEUR, COLORE, DROITE, F, OPTIONS, REPERE, U, aff, au_choix, case, case_aff, case_vecteur, choix, colineaires, droite, droites, err, fr, groupe, moins, plus, position, pt, rapport, rep, reponse, variation, ve, vec, vides)
from objectifs_espace_commun import col

modele = groupe(sys.argv[1], DROITE, ('T_SPE',))
FIN = '\n\n$x=?$\n\n$y=?$\n\n$z=?$'
MODELE = 'La droite passant par $A(x_A\\,;\\,y_A\\,;\\,z_A)$ et de vecteur directeur $\\vec{u}\\begin{pmatrix}a\\\\b\\\\c\\end{pmatrix}$ a pour représentation $x=x_A+at$, $y=y_A+bt$, $z=z_A+ct$.'
ECHANGE = ('Point et vecteur échangés', 'Le point donne le terme constant, et le vecteur le coefficient de $t$.')

# --- Objectif 1 : écrire une représentation ------------------------------------------------------------------------------
T1 = 'Écrire une représentation paramétrique d\'une droite : cas %d'


def lignes(a, u, autres):
    """Les trois cases ; `autres(i)` : erreurs propres à la situation."""
    return [case_aff(a[i], u[i], *autres(i), (u[i], a[i], *ECHANGE), *([(a[i], 1, 'Coordonnée nulle', 'La coordonnée du vecteur est nulle : le terme en $t$ disparaît.')] if not u[i] else []),
                     (a[i], -F(u[i]), 'Signe du coefficient', 'Le coefficient de $t$ est la coordonnée du vecteur directeur, avec son signe.')) for i in range(3)]


def fin1(a, u):
    return f'Le point donne les termes constants et le vecteur les coefficients de $t$ : ${COULEUR % rep(a, u)}$.'


def ecrire1(a, u):
    return variation(REPERE + f'le point {pt("A", a)} et le vecteur {ve(U, u)}.\n\nÉcris la représentation paramétrique de la droite $d$ passant par $A$ et de vecteur directeur ${U}$, obtenue avec ce point et ce vecteur $(t\\in\\mathbb{{R}})$.' + FIN,
                     [], lignes(a, u, lambda i: []), [f'$M(x\\,;\\,y\\,;\\,z)$ est sur $d$ quand ${vec("AM")}=t\\,{U}$, avec $t$ réel.', fin1(a, u)], MODELE)


V1A = [ecrire1(*x) for x in [((2, -1, 4), (3, 0, -2)), ((-3, 5, 1), (0, 2, -1)), ((4, 0, -2), (-1, 3, 0)), ((1, -4, 3), (2, -5, 0)), ((-2, 3, 0), (0, -3, 4)), ((5, 2, -1), (-4, 0, 1))]]
modele('O1a-point-et-vecteur', T1 % 1, 'Un point et un vecteur directeur, dont une coordonnée est nulle.', 'TSPE-365', V1A, vides(V1A), delay=90, options=OPTIONS)


def ecrire2(a, b):
    u = moins(b, a)
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}.\n\nÉcris la représentation paramétrique de la droite $(AB)$ obtenue avec le point $A$ et le vecteur directeur ${vec("AB")}$ $(t\\in\\mathbb{{R}})$.' + FIN,
                     [], lignes(a, u, lambda i: [(a[i], b[i], 'Coordonnées de B', f'Le vecteur directeur est ${vec("AB")}$ : calcule la différence des coordonnées de $B$ et de $A$.')]),
                     [f'{ve(vec("AB"), u)} dirige $(AB)$.', fin1(a, u)], f'Calcule d\'abord les coordonnées de ${vec("AB")}$.')


V1B = [ecrire2(*x) for x in [((1, 3, -2), (4, 1, 2)), ((-2, 0, 5), (1, 4, 3)), ((3, -1, 2), (2, 2, -3)), ((0, 4, -1), (-3, 2, 4)), ((-1, -2, 3), (4, -5, 1)), ((2, 5, 1), (-2, 3, 6))]]
modele('O1b-deux-points', T1 % 2, 'Deux points.', 'TSPE-365', V1B, vides(V1B), delay=120, options=OPTIONS)


def ecrire3(a, b, u):
    return variation(REPERE + f'le point {pt("A", a)} et {droite("d", b, u, "s")}\n\nÉcris la représentation paramétrique de la droite $\\Delta$ passant par $A$ et parallèle à $d$, obtenue avec le point $A$ et le vecteur directeur lu sur $d$ $(t\\in\\mathbb{{R}})$.' + FIN,
                     [], lignes(a, u, lambda i: [(b[i], u[i], 'Point de l\'autre droite', 'Cette droite passe par $A$ : le terme constant est une coordonnée de $A$.'), (a[i], b[i], 'Point lu au lieu du vecteur', 'Le vecteur directeur de $d$ se lit sur les coefficients de $s$.')]),
                     [f'Deux droites parallèles ont les mêmes vecteurs directeurs. Sur $d$, on lit {ve(U, u)}.', fin1(a, u)], 'Sur la représentation de $d$, quels nombres donnent un vecteur directeur ?')


V1C = [ecrire3(*x) for x in [((3, -2, 1), (1, 4, -2), (2, -3, 5)), ((0, 5, -1), (2, -3, 4), (-1, 4, 2)), ((-4, 1, 2), (5, 0, -1), (3, -2, 1)), ((2, 3, -5), (-1, 2, 6), (4, 1, -3)), ((-1, 0, 4), (3, 1, -2), (-2, 5, 3)), ((1, -3, 2), (4, -1, 5), (-3, 2, -4))]]
modele('O1c-parallele', T1 % 3, 'Un point et une droite parallèle donnée par une représentation paramétrique.', 'TSPE-365', V1C, vides(V1C), delay=120, options=OPTIONS)

# --- Objectif 2 : donner un point et un vecteur directeur --------------------------------------------------------------------
T2 = 'Donner un point et un vecteur directeur d\'une droite : %s'
LIRE = 'Dans $x=x_A+at$, le terme constant est une coordonnée du point, et le coefficient de $t$ une coordonnée du vecteur directeur.'


def erreurs2(a, u):
    """Vecteurs faux : le point ; une coordonnée constante recopiée."""
    return [(tuple(k if k else c for c, k in zip(a, u)), 'Coordonnée constante', 'Une ligne sans $t$ donne une coordonnée nulle du vecteur directeur.'), (a, 'Point pris pour le vecteur', 'Le vecteur directeur se lit sur les coefficients de $t$, pas sur les termes constants.'),
            (tuple(abs(k) for k in u), 'Signe oublié', 'Garde le signe de chaque coefficient de $t$.')]


def lire2(a, u, inverses=()):
    cases = [reponse(fr(c), (fr(k), 'Coefficient de t', 'Remplace $t$ par $0$ : il reste le terme constant.'), (fr(c + k), 'Paramètre 1', 'C\'est la valeur pour $t = 1$. Remplace $t$ par $0$.')) for c, k in zip(a, u)]
    return variation(REPERE + droite('d', a, u, 't', inverses) + '\n\nLe point $A$ de $d$ de paramètre $t=0$ a pour coordonnées $A(?\\,;\\,?\\,;\\,?)$.\n\nUn vecteur directeur de $d$ est $\\vec{u}$ $?$.', [], [*cases, case_vecteur(u, *erreurs2(a, u))],
                     [f'Pour $t=0$, il reste les termes constants : ${COULEUR % pt("A", a)[1:-1]}$.', f'Les coefficients de $t$ donnent ${COULEUR % ve(U, u)[1:-1]}$. Tout vecteur colinéaire non nul convient aussi.'], LIRE)


V2A = [lire2(*x) for x in [((2, 3, 0), (-1, 0, 4)), ((0, -1, 5), (3, 2, 0), (1,)), ((-4, 0, 1), (0, 5, -2), (2,)), ((1, 6, -3), (2, 0, -1), (0,)), ((3, 0, -2), (0, -3, 1), (2,)), ((0, 4, 2), (-2, 1, 0), (1,))]]
modele('O2a-lire', T2 % 'cas 1', 'Une coordonnée constante, une ligne sans terme constant, parfois le terme en t écrit en premier.', 'TSPE-366', V2A, vides(V2A), delay=90)


def coche2(a, u, k, faux):
    """`faux` : (vecteur, nom, message)."""
    bons = [u, tuple(k * x for x in u)]
    assert all(not colineaires(u, w) for w, *_ in faux)
    return variation(REPERE + droite('d', a, u) + '\n\nLes vecteurs directeurs de $d$ sont :\n\n' + choix([f'${col(*x)}$' for x in [*bons, *(w for w, *_ in faux)]], plusieurs=True), [],
                     [case('0;1', [err(str(i + 2), n, m) for i, (_, n, m) in enumerate(faux)])],
                     [f'Les coefficients de $t$ donnent le vecteur directeur ${COULEUR % col(*u)}$.', f'Tout vecteur colinéaire non nul convient aussi : ${COULEUR % col(*bons[1])}={k if k != -1 else "-"}{col(*u)}$.'], 'Une droite a une infinité de vecteurs directeurs : ils sont tous colinéaires.')


def faux2(a, u, i):
    signe = tuple(-x if j == i else x for j, x in enumerate(u))
    return [(a, 'Point de la droite', 'Ce sont les coordonnées d\'un point de $d$, pas d\'un vecteur directeur.'), (tuple(x + y for x, y in zip(a, u)), 'Point de paramètre 1', 'Ce sont les coordonnées du point de $d$ de paramètre $1$.'), (signe, 'Un signe changé', 'Compare avec les coefficients de $t$ : une seule coordonnée a changé de signe.')]


V2B = [coche2(a, u, k, faux2(a, u, i)) for a, u, k, i in [((1, -2, 3), (2, 1, -1), -1, 0), ((4, 0, -1), (-1, 3, 2), 2, 1), ((-3, 2, 5), (1, -2, 4), -2, 2), ((2, 5, 1), (3, -1, -2), -1, 1), ((0, 3, -4), (-2, 1, 5), 3, 0), ((5, 1, 2), (4, -2, 6), F(1, 2), 2)]]
modele('O2b-cocher', T2 % 'cas 2', 'Cocher tous les vecteurs directeurs.', 'TSPE-366', V2B, vides(V2B), delay=75)


def guide2(a, u, inverses=()):
    cases = []
    for c, k in zip(a, u):
        cases += [reponse(fr(c), (fr(k), 'Nombres échangés', 'Le terme constant est le nombre qui n\'est pas multiplié par $t$.')), reponse(fr(k), (fr(c), 'Nombres échangés', 'Le coefficient de $t$ est le nombre qui multiplie $t$.'), (fr(-k), 'Signe', 'Garde le signe qui est devant le terme en $t$.'))]
    return variation(REPERE + droite('d', a, u, 't', inverses) + '\n\n' + '\n\n'.join(f'Ligne de ${x}$ : terme constant $?$, coefficient de $t$ $?$' for x in 'xyz') + '\n\nUn vecteur directeur de $d$ est $\\vec{u}$ $?$.', [], [*cases, case_vecteur(u, *erreurs2(a, u))],
                     ['On écrit chaque ligne sous la forme $x=x_A+at$ : ' + ', '.join(f'${x}={fr(c)}{"+" if k >= 0 else ""}{fr(k)}t$' for x, c, k in zip('xyz', a, u)) + '.', f'Les termes constants donnent le point ${COULEUR % pt("A", a)[1:-1]}$ de $d$.', f'Les coefficients de $t$ donnent ${COULEUR % ve(U, u)[1:-1]}$.'],
                     'Une ligne sans $t$ a un coefficient égal à $0$. Une ligne sans nombre seul a un terme constant égal à $0$.')


V2E = [guide2((2, 0, 5), (3, -1, 0)), guide2((-1, 4, 0), (0, 2, 5)), guide2((0, -3, 1), (4, 0, -2), (2,)), guide2((6, 1, -2), (-5, 0, 3), (0,))]
modele('O2e-guide', T2 % 'pas à pas', 'Guidé : terme constant et coefficient de t, ligne par ligne.', 'TSPE-366', V2E, vides(V2E), delay=150)

# --- Objectif 3 : point d'une droite ou non --------------------------------------------------------------------------------------
UNE = {0: 'La ligne de $x$ donne une autre valeur de $t$ que les deux autres.', 1: 'La ligne de $y$ donne une autre valeur de $t$ que les deux autres.', 2: 'Les lignes de $x$ et de $y$ donnent la même valeur de $t$, mais pas celle de $z$.'}


def coche3(a, u, ts, faux):
    """Points de paramètres `ts` ; `faux` : (paramètre, ligne fausse, écart)."""
    bons = [plus(a, u, t) for t in ts]
    mauvais = []
    for t, i, e in faux:
        m = list(plus(a, u, t))
        m[i] += e
        mauvais.append(tuple(m))
    assert not any(colineaires(moins(m, a), u) for m in mauvais)

    def essai(m):
        return ', '.join(f'${x}$ : $t={fr((F(c) - b) / k)}$' if k else f'${x}={fr(b)}$ {"convient" if c == b else "ne convient pas"}' for x, c, b, k in zip('xyz', m, a, u))
    noms = 'KLRS'
    return variation(REPERE + droite('d', a, u) + '\n\nLes points de $d$ sont :\n\n' + choix([pt('', m) for m in [*bons, *mauvais]], plusieurs=True), [],
                     [case('0;1', [err(str(i + 2), 'Une seule ligne fausse', UNE[f[1]] if u[f[1]] else 'Une ligne sans $t$ fixe une coordonnée : elle est la même pour tous les points de $d$.') for i, f in enumerate(faux)])],
                     ['Un point est sur $d$ quand les trois lignes donnent la même valeur de $t$.', *[f'{pt("", m)} : {essai(m)}. {"Il est" if m in bons else "Il n\'est pas"} sur $d$.' for m in [*bons, *mauvais]],
                      f'Les points de $d$ sont ${COULEUR % pt("", bons[0])[1:-1]}$ et ${COULEUR % pt("", bons[1])[1:-1]}$.'], 'Cherche $t$ avec une ligne, puis vérifie les deux autres avec cette valeur.')


V3 = [coche3(*x) for x in [((1, 2, -1), (2, -1, 3), (2, -1), ((1, 2, 1), (3, 0, 1))), ((0, 3, 2), (1, 2, -2), (3, -2), ((2, 2, 2), (-1, 1, -1))), ((4, -1, 1), (-1, 0, 2), (1, 3), ((2, 1, 1), (-1, 2, 3))),
                           ((-2, 1, 5), (3, 1, -1), (1, -2), ((2, 2, -1), (-1, 0, -2))), ((3, 0, -4), (-2, 3, 1), (2, -1), ((1, 2, 2), (3, 1, -1))), ((2, 5, 0), (0, -2, 4), (1, 2), ((-1, 0, 1), (3, 2, 1)))]]
modele('O3a-cocher', 'Dire si un point appartient à une droite donnée par une représentation', 'Cocher les points de la droite ; chaque point faux ne rate qu\'une ligne.', 'TSPE-366', V3, vides(V3), delay=120)

# --- Objectif 4 : même droite ou non --------------------------------------------------------------------------------------------------
T4 = 'Dire si deux représentations décrivent la même droite%s'
O4 = ['la même droite', 'deux droites strictement parallèles', 'deux droites de directions différentes']
M4 = {0: ('Même droite', 'Vérifie les deux conditions : même direction, et un point commun.'), 1: ('Parallèles', 'Compare à nouveau les vecteurs directeurs, puis teste un point de $d\'$ dans la représentation de $d$.'), 2: ('Directions différentes', 'Compare à nouveau les vecteurs directeurs : ils sont colinéaires.')}
V_ = '\\vec{v}'


def memes(d, e):
    p = position(d, e)[0]
    j = {2: 0, 1: 1}.get(p, 2)
    (a, u), (b, v) = d, e
    r = [f'Sur $d$, on lit {ve(U, u)} ; sur $d\'$, on lit {ve(V_, v)}.']
    if j == 2:
        return j, [*r, 'Ces vecteurs ne sont pas colinéaires.' + (' Un point commun ne suffit pas.' if p == 0 else '')]
    k = rapport(u, v)
    i = next(i for i in range(3) if u[i])
    t = (F(b[i]) - a[i]) / u[i]
    m = plus(a, u, t)
    r += [f'${V_}={"" if k == 1 else "-" if k == -1 else fr(k)}{U}$ : les droites ont la même direction.', f'Le point {pt("B", b)} de $d\'$ est-il sur $d$ ? La ligne de ${"xyz"[i]}$ donne $t={fr(t)}$. Pour cette valeur, le point de $d$ est {pt("", m)}' + (' : c\'est $B$.' if j == 0 else ' : ce n\'est pas $B$.')]
    return j, r


def comparer(d, e):
    j, r = memes(d, e)
    return au_choix(REPERE + 'les deux représentations paramétriques :\n\n' + f'$$d : {rep(*d)}$$\n\n$$d\' : {rep(*e, "s")}$$' + '\n\nElles décrivent :', O4, j, M4, [], [*r, f'Elles décrivent **{O4[j]}**.'], 'Compare d\'abord les vecteurs directeurs, puis teste un point de $d\'$ dans la représentation de $d$.')


V4 = [comparer(*x) for x in [(((1, 2, -1), (1, -1, 2)), ((3, 0, 3), (-2, 2, -4))), (((0, 1, 3), (2, 1, -1)), ((2, 2, 4), (4, 2, -2))), (((2, -1, 0), (1, 3, 1)), ((2, -1, 0), (3, 1, 1))), (((4, 0, 1), (-3, 1, 2)), ((1, 1, 3), (3, -1, -2))),
                             (((1, 1, 1), (2, 0, -3)), ((5, 1, -4), (-2, 0, 3))), (((3, 2, -2), (1, -2, 1)), ((4, 0, -1), (2, -4, 3))), (((-1, 3, 0), (2, -2, 1)), ((3, -1, 2), (F(1), -1, F(1, 2)))) ]]
modele('O4a-comparer', T4 % '', 'La même droite, deux droites strictement parallèles, ou deux directions différentes.', 'TSPE-366', V4, vides(V4), level=2, delay=150)


def guide4(d, e):
    (a, u), (b, v) = d, e
    j, _ = memes(d, e)
    k, t = rapport(u, v), (F(b[0]) - a[0]) / u[0]
    m = plus(a, u, t)
    calcul = 'Remplace $t$ par la valeur trouvée, en gardant les signes.'
    return variation(REPERE + 'les deux représentations paramétriques :\n\n' + f'$$d : {rep(*d)}$$\n\n$$d\' : {rep(*e, "s")}$$' + f'\n\nOn note ${U}$ et ${V_}$ les vecteurs directeurs lus sur $d$ et $d\'$. Ils sont colinéaires : ${V_}=k\\,{U}$ avec $k=?$.\n\nLe point {pt("B", b)} est sur $d\'$. On cherche s\'il est sur $d$ : la ligne de $x$ donne $t=?$.\n\nPour cette valeur de $t$, sur $d$ : $y=?$ et $z=?$.\n\nLes deux représentations décrivent :\n\n' + choix(O4, melanger=False), [],
                     [reponse(str(k), (str(-k), 'Signe', 'Vérifie le signe avec une coordonnée.'), (str(1 / k), 'Rapport inversé', 'On cherche par quel nombre multiplier le vecteur de $d$.')), reponse(str(t), (str(-t), 'Signe', 'Résous à nouveau l\'équation de la ligne de $x$.'), (str(b[0]), 'Abscisse recopiée', 'C\'est la valeur de $x$ : il faut trouver $t$.')),
                      reponse(str(m[1]), (str(a[1] - t * u[1]), 'Signe', calcul), (str(a[1]), 'Terme constant seul', calcul)), reponse(str(m[2]), (str(a[2] - t * u[2]), 'Signe', calcul), (str(a[2]), 'Terme constant seul', calcul)), case(str(j), [err(str(i), *x) for i, x in M4.items() if i != j])],
                     [f'{ve(U, u)} et {ve(V_, v)} : $k={COULEUR % fr(k)}$.', f'${aff(a[0], u[0])}={fr(b[0])}$ donne $t={COULEUR % fr(t)}$, puis $y={COULEUR % fr(m[1])}$ et $z={COULEUR % fr(m[2])}$.', ('On retrouve $B$ : les deux droites ont la même direction et un point commun.' if j == 0 else 'On ne retrouve pas $B$ : il n\'est pas sur $d$.') + f' Les représentations décrivent **{O4[j]}**.'],
                     'Même direction et un point commun : c\'est la même droite. Même direction sans point commun : elles sont strictement parallèles.')


V4E = [guide4(*x) for x in [(((1, 0, 2), (1, 2, -1)), ((3, 4, 0), (2, 4, -2))), (((2, 1, -1), (1, -1, 3)), ((4, -1, 4), (-1, 1, -3))), (((0, 3, 1), (2, 1, -2)), ((-2, 2, 3), (-4, -2, 4))), (((5, -2, 0), (-1, 3, 1)), ((2, 7, 4), (-3, 9, 3)))]]
modele('O4e-guide', T4 % ' : pas à pas', 'Guidé : vecteurs directeurs colinéaires, puis un point testé.', 'TSPE-366', V4E, vides(V4E), delay=180)
