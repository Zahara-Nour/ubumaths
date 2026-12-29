"""Écrit les 15 modèles neufs des objectifs « Droites et plans orthogonaux » (11 à 16), produit scalaire, Tle spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-tspe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-prodscal-orthogonalite.py scripts/questions/tspe-objectifs-produit-scalaire-orthogonalite
"""
import sys

from objectifs_espace_commun import det, moins as moins_
from objectifs_prodscal_commun import (COLORE, COULEUR, F, Metrique, ORTHO, PS, REPERE, U, V, au_choix, case, col, dot, e, err, fr, groupe, moins, produits, pt, ranger, reponse, somme, triplet, var, variation, ve, vec, vides)

modele = groupe(sys.argv[1], ORTHO, ('T_SPE',))
modele_ps = groupe(sys.argv[1], PS, ('T_SPE',))  # O11 : le point TSPE-343 est sur « produit scalaire »
UV = f'{U}\\cdot{V}'


def cube(c, *points):
    return Metrique((c, c, c), points)


C = cube(4)

# --- Objectif 11 : deux vecteurs orthogonaux ou non -------------------------------------------------------------------
T11 = 'Dire si deux vecteurs de l\'espace sont orthogonaux : %s'
O11 = ['orthogonaux', 'colinéaires', 'ni orthogonaux, ni colinéaires']
H11 = 'Calcule leur produit scalaire : est-il nul ?'


def verdict11(p, coli):
    return 0 if p == 0 else 1 if coli else 2


def colin(u, v):
    return all(u[i] * v[j] == u[j] * v[i] for i in range(3) for j in range(3))


M11 = {0: ('Orthogonaux', 'Calcule leur produit scalaire : il n\'est pas nul.'), 1: ('Colinéaires', 'Cherche un même nombre pour les trois coordonnées : il n\'y en a pas.'), 2: ('Ni l\'un ni l\'autre', 'Vérifie ton produit scalaire et compare les coordonnées.')}
M11F = {**M11, 1: ('Colinéaires', 'Ces vecteurs n\'ont pas la même direction.'), 2: ('Ni l\'un ni l\'autre', 'Décompose les deux vecteurs avec les arêtes, puis développe.')}


def coord11(u, v):
    j = verdict11(dot(u, v), colin(u, v))
    suite = {0: 'il est nul', 1: 'il n\'est pas nul', 2: 'il n\'est pas nul'}[j]
    lignes = [f'${UV}={produits(u, v)}={fr(dot(u, v))}$ : {suite}.']
    if j == 1:
        i = next(i for i in range(3) if u[i])
        lignes.append(f'De plus, ${V}={fr(F(v[i], u[i]))}{U}$.')
    if j == 2:
        lignes.append('Les coordonnées ne sont pas proportionnelles non plus.')
    return au_choix(REPERE + f'les vecteurs {ve(U, u)} et {ve(V, v)}.\n\n${U}$ et ${V}$ sont :', O11, j, M11, [], [*lignes, f'${U}$ et ${V}$ sont ${COLORE % O11[j]}$.'], H11)


V11A = [coord11(*x) for x in [((2, -1, 3), (4, 5, -1)), ((1, 2, -2), (-3, 1, 1)), ((3, -6, 2), (-6, 12, -4)), ((0, 4, -3), (5, 3, 4)), ((2, 1, -1), (1, 2, 3)), ((-1, 3, 2), (5, 1, 1)), ((4, -2, 1), (1, 3, 1))]]
modele_ps('O11a-coordonnees', T11 % 'cas 1', 'Avec des coordonnées.', 'TSPE-343', V11A, vides(V11A), delay=60)


def figure11(fig, a, b):
    u, v = fig.v(a), fig.v(b)
    j = verdict11(fig.ps(a, b), colin(u, v))
    lignes = fig.developper(a, b)[:-1] if j != 1 else []
    p = fr(fig.ps(a, b))
    if j == 1:
        i = next(i for i in range(3) if u[i])
        k = v[i] / u[i]
        lignes = [f'${vec(b)}={"" if k == 1 else "-" if k == -1 else fr(k)}{vec(a)}$.']
    else:
        lignes.append(f'${vec(a)}\\cdot{vec(b)}={p}$.')
    return au_choix(fig.intro(f'vecteurs: {a}, {b}') + f'\n\n${vec(a)}$ et ${vec(b)}$ sont :', O11, j, M11F, [], [*lignes, f'${vec(a)}$ et ${vec(b)}$ sont ${COLORE % O11[j]}$.'], 'Écris les deux vecteurs avec les arêtes, puis développe leur produit scalaire.')


V11B = [figure11(C, 'BD', 'CG'), figure11(C, 'BH', 'AC'), figure11(C, 'BG', 'HA'), figure11(C, 'EB', 'BD'), figure11(cube(4, ('I', 'milieu', 'AB'), ('J', 'milieu', 'BC')), 'DI', 'AJ'), figure11(Metrique((5, 3, 2)), 'AC', 'BD')]
modele_ps('O11b-figure', T11 % 'cas 2', 'Sur une figure.', 'TSPE-343', V11B, vides(V11B), level=2, delay=90)


def guide11(u, v):
    p = [F(a) * b for a, b in zip(u, v)]
    s = sum(p)
    cs = [reponse(fr(x), (fr(-x), 'Signe', 'Vérifie la règle des signes.')) if x else reponse('0', ('1', 'Produit par zéro', 'Un produit par $0$ est nul.')) for x in p]
    j = 0 if s == 0 else 1
    return variation(REPERE + f'les vecteurs {ve(U, u)} et {ve(V, v)}.\n\n$xx\'=?$, $yy\'=?$ et $zz\'=?$\n\nDonc ${UV}=?$.\n\nLes vecteurs ${U}$ et ${V}$ sont :\n\n```choix\nmelanger: non\n- orthogonaux\n- non orthogonaux\n```', [],
                     [*cs, reponse(fr(s), (fr(sum(abs(x) for x in p)), 'Signes oubliés', 'Ajoute les trois produits en gardant leurs signes.')),
                      case(str(j), [err(str(1 - j), 'Mauvaise conclusion', 'Deux vecteurs sont orthogonaux exactement quand leur produit scalaire est nul.')])],
                     [f'${UV}={produits(u, v)}={COULEUR % fr(s)}$.', f'Le produit scalaire {"est nul" if j == 0 else "n\'est pas nul"} : les vecteurs sont ${COLORE % ("orthogonaux" if j == 0 else "non orthogonaux")}$.'], 'Multiplie les coordonnées qui se correspondent, puis ajoute les trois produits.')


V11E = [guide11((3, 1, -2), (2, 4, 5)), guide11((1, -4, 2), (2, 3, 1)), guide11((-2, 5, 3), (4, 1, 1)), guide11((4, 0, -3), (3, 7, 4))]
modele_ps('O11e-guide', T11 % 'pas à pas', 'Guidé : les trois produits, la somme, la conclusion.', 'TSPE-343', V11E, vides(V11E), delay=75)

# --- Objectif 12 : coordonnée inconnue ------------------------------------------------------------------------------------
T12 = 'Trouver une coordonnée inconnue pour obtenir une orthogonalité : cas %d'


def m_tex(a, b):
    """« a m + b » ; a, b entiers."""
    t = '' if a == 0 else ('' if a == 1 else '-' if a == -1 else str(a)) + 'm'
    return (t + (f'+{b}' if b > 0 else str(b) if b else '')) if t else str(b)


def inconnue12(u, v):
    """Coordonnées (a, b) = a m + b ; le produit scalaire est affine en m (pas de carré)."""
    a = sum(p[0] * q[1] + p[1] * q[0] for p, q in zip(u, v))
    b = sum(p[1] * q[1] for p, q in zip(u, v))
    assert a and b and all(p[0] * q[0] == 0 for p, q in zip(u, v))
    s = F(-b, a)
    ecrit = lambda x: m_tex(*x)
    p_ = lambda x: f'({ecrit(x)})' if ecrit(x)[0] == '-' or (x[0] and x[1]) else ecrit(x)
    prod = [f'${ecrit(p)}$' if q == (0, 1) else f'${p_(p)}\\times {p_(q)}$' for p, q in zip(u, v)]
    return variation(REPERE + f'les vecteurs ${U}{col(*map(ecrit, u))}$ et ${V}{col(*map(ecrit, v))}$, où $m$ est un réel.\n\n${U}$ et ${V}$ sont orthogonaux pour $m=?$.', [],
                     [reponse(fr(s), (fr(-s), 'Signe', 'Vérifie le signe quand tu isoles $m$.'), (fr(F(a, -b)), 'Division inversée', 'Vérifie par quel nombre tu divises pour isoler $m$.'))],
                     [f'On ajoute les trois produits : {prod[0]}, {prod[1]} et {prod[2]}.', f'On obtient ${UV}={m_tex(a, b)}$.', f'${U}$ et ${V}$ sont orthogonaux quand ${m_tex(a, b)}=0$, soit $m={COULEUR % fr(s)}$.'], 'Écris le produit scalaire en fonction de $m$ : il doit être nul.')


V12A = [inconnue12(*x) for x in [(((1, 0), (0, 2), (0, -1)), ((0, 3), (1, 0), (0, 10))), (((0, 2), (1, 0), (0, 3)), ((1, 0), (0, -4), (0, 2))), (((1, 1), (0, 3), (0, -2)), ((0, 4), (0, -1), (1, 0))),
                                 (((0, -1), (1, 0), (0, 5)), ((1, 0), (0, 3), (0, 1))), (((2, 0), (0, 1), (0, 4)), ((0, 3), (1, -2), (0, 2))), (((1, -2), (0, 1), (0, 2)), ((0, 2), (1, 0), (0, -1)))]]
modele('O12a-inconnue-deux-fois', T12 % 1, 'L\'inconnue est dans les deux vecteurs.', 'TSPE-352', V12A, vides(V12A), delay=90)


def rectangle12(sommet, p, q, rang):
    """Triangle rectangle en `sommet` ; la coordonnée `rang` du dernier point est m."""
    noms = 'ABC'
    autres = [n for n in noms if n != sommet[0]]
    s = sommet[1]
    u = moins(p, s)
    v = moins(q, s)
    assert u[rang]
    fixe = sum(u[i] * v[i] for i in range(3) if i != rang)
    val = F(s[rang]) - fixe / u[rang]
    juste = val
    xs = {sommet[0]: triplet(*map(fr, s)), autres[0]: triplet(*map(fr, p)), autres[1]: triplet(*[fr(x) if i != rang else 'm' for i, x in enumerate(q)])}
    a, b = vec(sommet[0] + autres[0]), vec(sommet[0] + autres[1])
    mm = 'm' if s[rang] == 0 else m_tex(1, -s[rang])
    cv = [fr(x) if i != rang else mm for i, x in enumerate(v)]
    aff = m_tex(int(u[rang]), int(fixe - u[rang] * s[rang]))
    oubli = -fixe / u[rang]
    return variation(REPERE + 'les points ' + ', '.join(f'${n}{xs[n]}$' for n in noms[:2]) + f' et $C{xs["C"]}$, où $m$ est un réel.\n\nLe triangle $ABC$ est rectangle en ${sommet[0]}$ pour $m=?$.', [],
                     [reponse(fr(juste), (fr(2 * F(s[rang]) - val), 'Signe', 'Vérifie le signe quand tu isoles $m$.'), (fr(oubli), 'Coordonnée du sommet oubliée', f'Calcule bien les coordonnées des vecteurs qui partent de ${sommet[0]}$.'))],
                     [f'${a}{col(*map(fr, u))}$ et ${b}{col(*cv)}$.', f'${a}\\cdot{b}={aff}$.', f'L\'angle en ${sommet[0]}$ est droit quand ${aff}=0$, soit $m={COULEUR % fr(juste)}$.'],
                     'L\'angle droit est au sommet indiqué : quels sont les deux vecteurs qui partent de ce point ?')


V12B = [rectangle12(*x) for x in [(('A', (1, 0, 2)), (3, 1, 1), (2, 3, 0), 2), (('B', (2, 1, -1)), (0, 2, 1), (4, 0, 0), 1), (('A', (-1, 2, 1)), (1, 3, 2), (0, 0, 4), 0), (('B', (0, 3, 1)), (1, 1, 4), (2, 0, 2), 1)]]
modele('O12b-triangle-rectangle', T12 % 2, 'Triangle à rendre rectangle en un sommet donné.', 'TSPE-352', V12B, vides(V12B), level=2, delay=150)

# --- Objectif 13 : deux droites orthogonales ou non ----------------------------------------------------------------------------
T13 = 'Dire si deux droites de l\'espace sont orthogonales : %s'
O13 = ['perpendiculaires', 'orthogonales, mais pas sécantes', 'pas orthogonales']
M13 = {0: ('Perpendiculaires', 'Des droites perpendiculaires sont orthogonales et sécantes : vérifie les deux.'), 1: ('Orthogonales sans être sécantes', 'Vérifie l\'orthogonalité, puis cherche si les droites se coupent.'), 2: ('Pas orthogonales', 'Calcule le produit scalaire de deux vecteurs directeurs : il est nul.')}
H13 = 'Deux questions : le produit scalaire de deux vecteurs directeurs est-il nul ? Les droites se coupent-elles ?'


def secantes(p, u, q, v):
    """Coplanaires et non parallèles ; `p`, `q` : un point de chaque droite."""
    return not colin(u, v) and det(u, v, moins_(q, p)) == 0


def figure13(fig, a, b, raison):
    x = fig.ps(a, b)
    s = secantes(fig.p[a[0]], fig.v(a), fig.p[b[0]], fig.v(b))
    j = 2 if x else 0 if s else 1
    lignes = [*fig.developper(a, b)[:-1], f'${vec(a)}\\cdot{vec(b)}={fr(x)}$ : les droites {"ne sont pas orthogonales" if x else "sont orthogonales"}.']
    return au_choix(fig.intro(f'droites: ({a}), ({b})') + f'\n\nLes droites $({a})$ et $({b})$ sont :', O13, j, M13, [], [*lignes, *([raison] if not x else []), f'Les droites $({a})$ et $({b})$ sont ${COLORE % O13[j]}$.'], H13)


PASPLAN = 'Elles ne sont pas dans un même plan : elles ne se coupent pas.'
V13A = [figure13(C, 'BC', 'DH', PASPLAN), figure13(C, 'AC', 'BD', 'Elles se coupent au centre de la face $ABCD$.'), figure13(C, 'BH', 'AC', PASPLAN), figure13(C, 'BG', 'BD', ''), figure13(C, 'BH', 'CE', ''),
        figure13(C, 'BG', 'CF', 'Elles se coupent au centre de la face $BCGF$.'), figure13(Metrique((5, 3, 2)), 'EB', 'CD', '')]
modele('O13a-figure', T13 % 'cas 1', 'Sur une figure.', 'TSPE-357', V13A, vides(V13A), delay=90)


def coord13(a, u, commun, w):
    """(AB) : A et u. `commun` : (t, s) si les droites se coupent (C = A + t u − s w), sinon le point C ; w dirige (CD)."""
    b = tuple(p + q for p, q in zip(a, u))
    c = tuple(p + commun[0] * q - commun[1] * r for p, q, r in zip(a, u, w)) if len(commun) == 2 else commun
    d = tuple(p + q for p, q in zip(c, w))
    s = secantes(a, u, c, w)
    assert s == (len(commun) == 2)
    x = dot(u, w)
    j = 2 if x else 0 if s else 1
    lignes = [f'{ve(vec("AB"), u)} et {ve(vec("CD"), w)}.', f'${vec("AB")}\\cdot{vec("CD")}={produits(u, w)}={fr(x)}$ : les droites {"ne sont pas orthogonales" if x else "sont orthogonales"}.']
    if not x and s:
        i = tuple(p + commun[0] * q for p, q in zip(a, u))
        lignes.append(f'Elles ont en commun le point de coordonnées ${triplet(*map(fr, i))}$ : ' + ' et '.join(f'${vec(n + "M")}={"" if k == 1 else "-" if k == -1 else k}{vec(m)}$' for n, k, m in (('A', commun[0], 'AB'), ('C', commun[1], 'CD'))) + '.')
    elif not x:
        lignes.append('L\'égalité $\\overrightarrow{AC}=x\\,\\overrightarrow{AB}+y\\,\\overrightarrow{CD}$ n\'est possible pour aucun couple de réels : les droites ne se coupent pas.')
    return au_choix(REPERE + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)} et {pt("D", d)}.\n\nLes droites $(AB)$ et $(CD)$ sont :', O13, j, M13, [], [*lignes, f'Les droites $(AB)$ et $(CD)$ sont ${COLORE % O13[j]}$.'],
                    H13 + ' Pour cela, cherche si $\\overrightarrow{AC}$ est une combinaison linéaire de $\\overrightarrow{AB}$ et $\\overrightarrow{CD}$.')


V13B = [coord13((1, 0, 2), (1, 1, -1), (2, 1), (1, 1, 2)), coord13((0, 1, 1), (2, -1, 0), (3, 0, 4), (1, 2, 1)), coord13((2, 1, 0), (1, 2, 1), (1, 0, 3), (2, 1, -1)), coord13((1, 1, 1), (0, 2, 1), (1, 2), (3, 1, -2)),
        coord13((-1, 2, 0), (1, 0, 2), (0, 0, 1), (-2, 3, 1)), coord13((0, 0, 3), (1, -1, 1), (1, 1), (2, 1, 1))]
modele('O13b-coordonnees', T13 % 'cas 2', 'Avec des coordonnées.', 'TSPE-357', V13B, vides(V13B), level=3, delay=210)


def guide13(fig, a, b, m):
    """PQ = PM + MQ, avec PM et MQ orthogonaux à l'autre droite : (a) orthogonale à (b)."""
    p, q = b[0] + m, m + b[1]
    assert fig.ps(a, p) == 0 and fig.ps(a, q) == 0
    s = secantes(fig.p[a[0]], fig.v(a), fig.p[b[0]], fig.v(b))
    j = 0 if s else 1
    zero = lambda x: reponse('0', ('16', 'Orthogonalité non vue', 'Regarde l\'angle entre ces deux vecteurs : il est droit.'))
    return variation(fig.intro(f'droites: ({a}), ({b})') + f'\n\n${vec(a)}\\cdot{vec(p)}=?$\n\n${vec(a)}\\cdot{vec(q)}=?$\n\nDonc ${vec(a)}\\cdot{vec(b)}=?$ : les droites sont orthogonales.\n\nEn plus, elles sont :\n\n```choix\nmelanger: non\n- sécantes\n- non sécantes\n```', [],
                     [zero(p), zero(q), zero(b), case(str(j), [err(str(1 - j), 'Lecture du dessin', 'Cherche si les deux droites ont un point commun dans le solide, pas seulement sur le dessin.')])],
                     [f'Les deux premiers produits sont nuls : ${COULEUR % 0}$, car les vecteurs sont orthogonaux.', f'${vec(b)}={vec(p)}+{vec(q)}$, donc ${vec(a)}\\cdot{vec(b)}={COULEUR % 0}$.', f'Les droites $({a})$ et $({b})$ sont ${COLORE % ("sécantes" if s else "non sécantes")}${" : elles sont perpendiculaires" if s else ""}.'],
                     f'${vec(b)}$ est la somme des deux vecteurs précédents.')


V13E = [guide13(C, 'AE', 'BD', 'A'), guide13(C, 'BC', 'EB', 'A'), guide13(C, 'CD', 'BG', 'F'), guide13(C, 'BF', 'FH', 'E')]
modele('O13e-guide', T13 % 'pas à pas', 'Guidé : les produits scalaires, puis la position.', 'TSPE-357', V13E, vides(V13E), delay=120)

# --- Objectif 14 : droite orthogonale à un plan ou non -----------------------------------------------------------------------------
T14 = 'Dire si une droite est orthogonale à un plan : cas %d'
O14 = ['orthogonale au plan', 'orthogonale à une seule des deux directions', 'orthogonale à aucune des deux directions']
H14 = 'Une droite est orthogonale à un plan quand elle est orthogonale à deux droites sécantes de ce plan. Fais les deux calculs.'
M14 = {0: ('Orthogonale au plan', 'Fais les deux calculs : les deux produits scalaires doivent être nuls.'), 1: ('Une seule direction', 'Vérifie les deux produits scalaires.'), 2: ('Aucune direction', 'Vérifie les deux produits scalaires : l\'un d\'eux au moins est nul.')}


def cas14(enonce, d, u, v, x, y, lignes):
    j = 0 if x == y == 0 else 1 if x == 0 or y == 0 else 2
    options = ['orthogonale au plan', f'orthogonale à une seule des droites $({u})$ et $({v})$', f'orthogonale ni à $({u})$, ni à $({v})$']
    fin = {0: f'$({d})$ est orthogonale à deux droites sécantes du plan : elle est **orthogonale au plan**.', 1: f'$({d})$ est orthogonale à **une seule** des deux droites : elle n\'est pas orthogonale au plan.', 2: f'$({d})$ n\'est orthogonale **ni à l\'une, ni à l\'autre**.'}[j]
    return au_choix(enonce + f'\n\nLa droite $({d})$ est :', options, j, M14, [], [*lignes, fin], H14)


def figure14(fig, d, plan):
    u, v = plan[0] + plan[1], plan[0] + plan[2]
    x, y = fig.ps(d, u), fig.ps(d, v)
    lignes = [f'${vec(z)}={fig.dec(fig.v(z))}$.' for z in (d, u, v) if vec(z) != fig.dec(fig.v(z))]
    lignes.append('Les arêtes sont perpendiculaires deux à deux : ' + ' et '.join(f'${vec(d)}\\cdot{vec(z)}={fr(p)}$' for z, p in ((u, x), (v, y))) + '.')
    return cas14(fig.intro(f'droites: ({d})', f'plans: ({plan})') + f'\n\nOn étudie la droite $({d})$ et le plan $({plan})$.', d, u, v, x, y, lignes)


V14A = [figure14(C, 'EC', 'BDG'), figure14(C, 'BH', 'ACF'), figure14(C, 'BD', 'CAG'), figure14(C, 'CF', 'BAG'), figure14(Metrique((5, 3, 2)), 'BD', 'AEC'), figure14(C, 'CE', 'ABD'), figure14(C, 'BG', 'CDH')]
modele('O14a-figure', T14 % 1, 'Sur une figure.', 'TSPE-563', V14A, vides(V14A), level=2, delay=120)


def coord14(a, u, v, w, d=(0, 0, 0)):
    b, c = (tuple(p + q for p, q in zip(a, z)) for z in (u, v))
    f = tuple(p + q for p, q in zip(d, w))
    x, y = dot(w, u), dot(w, v)
    lignes = [f'{ve(vec("DE"), w)}, {ve(vec("AB"), u)} et {ve(vec("AC"), v)}.', f'${vec("DE")}\\cdot{vec("AB")}={produits(w, u)}={fr(x)}$.', f'${vec("DE")}\\cdot{vec("AC")}={produits(w, v)}={fr(y)}$.']
    return cas14(REPERE + f'les points {pt("A", a)}, {pt("B", b)}, {pt("C", c)}, {pt("D", d)} et {pt("E", f)}. On étudie la droite $(DE)$ et le plan $(ABC)$.', 'DE', 'AB', 'AC', x, y, lignes)


V14B = [coord14((1, 0, 1), (1, 2, 0), (0, 1, 1), (2, -1, 1), (0, 1, 2)), coord14((0, 2, -1), (1, 1, 1), (2, 0, 1), (1, -2, 1), (3, 0, 1)), coord14((2, 1, 0), (1, -1, 2), (3, 1, 0), (-1, 3, 2), (1, 1, 1)),
        coord14((1, 1, 1), (2, 1, 0), (1, 0, -1), (1, 2, 3), (0, -1, 2)), coord14((0, 0, 2), (2, 3, 1), (1, 0, -1), (1, -1, 1), (2, 2, 0)), coord14((-1, 0, 1), (1, 1, 0), (0, 2, 1), (1, 2, 1), (1, 0, 0))]
modele('O14b-coordonnees', T14 % 2, 'Avec des coordonnées ; parfois, un seul produit scalaire est nul.', 'TSPE-563', V14B, vides(V14B), level=2, delay=180)

# --- Objectif 15 : choisir la démarche ---------------------------------------------------------------------------------------------------
T15 = 'Choisir la démarche pour démontrer une orthogonalité : cas %d'
Q15 = ['un seul produit scalaire est nul', 'deux produits scalaires sont nuls', 'l\'une des droites est orthogonale à un plan qui contient l\'autre', 'deux vecteurs sont colinéaires']
M15 = [('Un seul produit scalaire', 'Un seul produit scalaire nul ne suffit pas ici, ou les données ne permettent pas de le calculer.'), ('Deux produits scalaires', 'Deux produits scalaires servent pour une droite et un plan.'),
       ('Passer par un plan', 'L\'énoncé ne donne pas de plan orthogonal à l\'une des droites.'), ('Vecteurs colinéaires', 'Des vecteurs colinéaires donnent des droites parallèles.')]


def demarche(enonce, juste, explication, **m):
    messages = {**dict(enumerate(M15)), **{int(k[1:]): (M15[int(k[1:])][0], v) for k, v in m.items()}}
    return au_choix(enonce, Q15, juste, messages, [], [explication, f'On montre donc que **{Q15[juste]}**.'], 'Regarde les données, puis ce qu\'on veut : deux droites, ou une droite et un plan ?')


XY = 'Dans un repère orthonormé, on connaît les coordonnées de tous les points. '
POUR = 'Pour démontrer que %s, le plus direct est de montrer que :'
V15A = [demarche(XY + POUR % 'les droites $(AB)$ et $(CD)$ sont orthogonales', 0, 'On calcule $\\overrightarrow{AB}\\cdot\\overrightarrow{CD}$ : un seul calcul suffit pour deux droites.'),
        demarche(XY + POUR % 'le triangle $ABC$ est rectangle en $A$', 0, 'On calcule $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}$.', _1='Un angle droit entre deux droites demande un seul calcul.'),
        demarche('Dans l\'espace, on sait que la droite $(d)$ est orthogonale au plan $(ABC)$. On n\'a pas de coordonnées. ' + POUR % 'les droites $(d)$ et $(BC)$ sont orthogonales', 2, 'Une droite orthogonale à un plan est orthogonale à toutes les droites de ce plan, donc à $(BC)$.', _0='On n\'a pas de coordonnées ni de longueurs pour le calculer.'),
        demarche('$SABC$ est un tétraèdre dont l\'arête $[SA]$ est orthogonale au plan $(ABC)$. ' + POUR % 'les droites $(SA)$ et $(BC)$ sont orthogonales', 2, '$(SA)$ est orthogonale au plan $(ABC)$, qui contient $(BC)$.', _0='On n\'a pas de coordonnées ni de longueurs pour le calculer.')]
modele('O15a-deux-droites', T15 % 1, 'Pour deux droites.', 'TSPE-352', V15A, vides(V15A), delay=60)
UNSEUL = 'Un seul produit scalaire nul ne suffit pas : il faut deux directions du plan.'
V15B = [demarche(XY + POUR % 'la droite $(DE)$ est orthogonale au plan $(ABC)$', 1, 'On montre que $\\overrightarrow{DE}\\cdot\\overrightarrow{AB}=0$ et $\\overrightarrow{DE}\\cdot\\overrightarrow{AC}=0$.', _0=UNSEUL, _2='On cherche une droite orthogonale à un plan, pas deux droites orthogonales.'),
        demarche(XY + POUR % f'la droite de vecteur directeur ${U}$ est orthogonale au plan $(BCD)$', 1, f'On montre que ${U}$ est orthogonal à $\\overrightarrow{{BC}}$ et à $\\overrightarrow{{BD}}$.', _0=UNSEUL, _2='On cherche une droite orthogonale à un plan, pas deux droites orthogonales.'),
        demarche('$ABCDEFGH$ est un cube. ' + POUR % 'la droite $(EC)$ est orthogonale au plan $(BDG)$', 1, 'On montre que $\\overrightarrow{EC}\\cdot\\overrightarrow{BD}=0$ et $\\overrightarrow{EC}\\cdot\\overrightarrow{BG}=0$.', _0=UNSEUL, _2='On cherche une droite orthogonale à un plan, pas deux droites orthogonales.')]
modele('O15b-droite-et-plan', T15 % 2, 'Pour une droite et un plan.', 'TSPE-352', V15B, vides(V15B), delay=60)

# --- Objectif 16 : démonstration à remettre dans l'ordre ------------------------------------------------------------------------------------
T16 = 'Remettre dans l\'ordre la démonstration d\'une orthogonalité : %s'
H16 = 'Commence par décomposer les vecteurs et finis par la phrase qui conclut.'
FIN = 'Remets les étapes dans l\'ordre.'


def ps_etape(fig, d, z):
    """Un produit scalaire nul, développé."""
    assert fig.ps(d, z) == 0
    termes = [('' if c > 0 else '-') + fig.base[i] + '^2' for i, c in enumerate(x * y for x, y in zip(fig.v(d), fig.v(z))) if c]
    return f'${vec(d)}\\cdot{vec(z)}={somme(termes) + "=" if termes else ""}0$'


def demo_plan(d, plan):
    u, v = plan[0] + plan[1], plan[0] + plan[2]
    dec = lambda z: f'${vec(z)}={C.dec(C.v(z))}$'
    return (C.intro(f'droites: ({d})', f'plans: ({plan})') + f'\n\nOn veut démontrer que la droite $({d})$ est orthogonale au plan $({plan})$. {FIN}', [
        f'On décompose avec les arêtes : {dec(d)}, {dec(u)} et {dec(v)}.', f'On développe les deux produits scalaires : {ps_etape(C, d, u)} et {ps_etape(C, d, v)}.',
        f'Donc $({d})$ est orthogonale aux droites $({u})$ et $({v})$.', f'Or $({u})$ et $({v})$ sont deux droites sécantes du plan $({plan})$.', f'Conclusion : $({d})$ est orthogonale au plan $({plan})$.'])


R16 = ['On décompose, on calcule les deux produits scalaires, puis on traduit le résultat avec des droites.', 'Deux droites **sécantes** du plan suffisent pour conclure.']
ranger(modele, 'O16a-droite-et-plan', T16 % 'cas 1', 'Droite orthogonale à un plan.', 'TSPE-563', H16, R16, [demo_plan('EC', 'BDG'), demo_plan('BH', 'ACF'), demo_plan('BD', 'CAG')], level=2, delay=150)


def demo_droites(d, plan, b, x, y):
    """(d) ⊥ (x) et (y), sécantes dans `plan`, qui contient (b)."""
    assert all(C.ps(d, z) == 0 for z in (x, y, b))
    pourquoi = lambda z: f'$({d})$ est orthogonale à $({z})$'
    return (C.intro(f'droites: ({d}), ({b})', f'plans: ({plan})') + f'\n\nOn veut démontrer que les droites $({d})$ et $({b})$ sont orthogonales. {FIN}', [
        f'$ABCDEFGH$ est un cube : {pourquoi(x)} et à $({y})$.', f'Or $({x})$ et $({y})$ sont deux droites sécantes du plan $({plan})$.', f'Donc $({d})$ est orthogonale au plan $({plan})$.',
        f'La droite $({b})$ est dans ce plan : $({d})$ est donc orthogonale à $({b})$.'])


ranger(modele, 'O16b-deux-droites', T16 % 'cas 2', 'Deux droites orthogonales, en passant par un plan.', 'TSPE-357', 'On montre d\'abord que la première droite est orthogonale à un plan.',
       ['On montre que la droite est orthogonale à deux droites sécantes d\'un plan, donc à ce plan.', 'Une droite orthogonale à un plan est orthogonale à toutes les droites de ce plan.'],
       [demo_droites('BD', 'ACG', 'EC', 'AC', 'AE'), demo_droites('CF', 'ABG', 'BH', 'AB', 'BG'), demo_droites('AE', 'BCD', 'BD', 'AB', 'AD')], level=2, delay=150)


def demo_courte(d, plan):
    u, v = plan[0] + plan[1], plan[0] + plan[2]
    return (C.intro(f'droites: ({d})', f'plans: ({plan})') + f'\n\nOn veut démontrer que la droite $({d})$ est orthogonale au plan $({plan})$. {FIN}', [
        f'$ABCDEFGH$ est un cube : $({d})$ est orthogonale à $({u})$ et à $({v})$.', f'Or les droites $({u})$ et $({v})$ sont sécantes et contenues dans le plan $({plan})$.', f'Donc $({d})$ est orthogonale au plan $({plan})$.'])


ranger(modele, 'O16e-guide', T16 % 'avec un coup de pouce', 'Droite orthogonale à une face, en trois étapes.', 'TSPE-563', 'Il faut deux droites du plan, et elles doivent être sécantes : dans quel ordre le dire ?',
       ['On donne deux droites orthogonales à la première, puis on dit qu\'elles sont sécantes dans le plan.', 'Alors, et seulement alors, on conclut.'], [demo_courte('AE', 'ABD'), demo_courte('BC', 'BAE'), demo_courte('GH', 'GCF')], delay=75)
