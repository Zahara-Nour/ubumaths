"""Écrit les 11 modèles neufs des objectifs « Orthogonalité, projetés et distances » (21 à 28), équations dans l'espace, Tle spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-tspe-equations-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-equations-projetes.py scripts/questions/tspe-objectifs-equations-projetes
"""
import sys

from objectifs_equations_commun import (COULEUR, DROITE, F, N, OPTIONS, ORTHO, P, PROJETE, Q, REPERE, U, aff, au_choix, case_aff, colineaires, dot, droite, droites, eq, fr, groupe, moins, par_point, plus, position, produits, pt, rapport, remplace, rep, reponse, valeur, variation, ve, vec, vides)
from objectifs_espace_commun import triplet
from objectifs_prodscal_commun import carres, racine
from objectifs_tspe_suites_ranger import ranger

ortho, proj, param = (groupe(sys.argv[1], n, ('T_SPE',)) for n in (ORTHO, PROJETE, DROITE))
V, N1, N2 = '\\vec{v}', '\\vec{n}_1', '\\vec{n}_2'

# --- Objectif 21 : deux droites orthogonales ou non ------------------------------------------------------------------------------------
O21 = ['perpendiculaires', 'orthogonales, mais non sécantes', 'non orthogonales']
M21 = {0: ('Perpendiculaires', 'Deux droites perpendiculaires sont orthogonales et ont un point commun : vérifie les deux.'), 1: ('Orthogonales non sécantes', 'Calcule le produit scalaire des vecteurs directeurs, puis cherche un point commun.'), 2: ('Non orthogonales', 'Refais le produit scalaire des vecteurs directeurs : il est nul.')}


def ortho21(m, u, v, t, s, decale=(0, 0, 0)):
    a, b = tuple(map(int, plus(m, u, -t))), tuple(map(int, plus(plus(m, v, -s), decale)))
    x, (p, r) = dot(u, v), position((a, u), (b, v))
    j = 2 if x else 0 if p == 0 else 1
    pas = [f'Vecteurs directeurs : {ve(U, u)} et {ve(V, v)}.', f'${U}\\cdot{V}={produits(u, v)}={fr(x)}$.']
    if j == 0:
        pas += ['Les droites sont orthogonales.', f'On cherche un point commun : $t={fr(r[0])}$ et $s={fr(r[1])}$ donnent le même point {pt("I", m)}.']
    elif j == 1:
        i, k = r[2:]
        l = ({0, 1, 2} - {i, k}).pop()
        pas += ['Les droites sont orthogonales.', f'On cherche un point commun : les lignes de ${"xyz"[i]}$ et de ${"xyz"[k]}$ donnent $t={fr(r[0])}$ et $s={fr(r[1])}$, mais la ligne de ${"xyz"[l]}$ n\'est pas vérifiée. Il n\'y a pas de point commun.']
    else:
        pas += ['Ce produit scalaire n\'est pas nul.']
    return au_choix(REPERE + droites((a, u), (b, v)) + '\n\nCes droites sont :', O21, j, M21, [], [*pas, f'Les droites sont **{O21[j]}**.'], 'Calcule le produit scalaire des vecteurs directeurs. S\'il est nul, cherche si les droites ont un point commun.')


V21 = [ortho21(*x) for x in [((2, 1, 3), (1, 2, -1), (3, -1, 1), 1, 1), ((1, 0, 2), (2, 1, 0), (1, -2, 3), 1, -1, (0, 0, 2)), ((3, 2, 1), (1, 1, 2), (2, -1, 1), 2, 1), ((0, 4, -1), (1, -1, 3), (2, 5, 1), -1, 1), ((-1, 2, 0), (3, 0, 1), (1, 2, -3), 1, 2, (0, 1, 0)), ((1, 1, 5), (2, 3, 1), (1, -1, 4), -1, 2, (1, 0, 0))]]
ortho('O21a-deux-droites', 'Dire si deux droites données par des représentations sont orthogonales', 'Perpendiculaires, orthogonales non sécantes, ou non orthogonales.', 'TSPE-357', V21, vides(V21), level=2, delay=180)

# --- Objectif 22 : droite orthogonale à un plan ou non -------------------------------------------------------------------------------------
O22 = [f'orthogonale à ${P}$', f'parallèle à ${P}$ ou contenue dans ${P}$', f'ni orthogonale, ni parallèle à ${P}$']
M22 = {0: ('Orthogonale au plan', 'Il faudrait un vecteur directeur de la droite colinéaire au vecteur normal, pas orthogonal.'), 1: ('Parallèle au plan', 'Il faudrait un produit scalaire nul entre le vecteur directeur et le vecteur normal.'), 2: ('Ni l\'un ni l\'autre', 'Compare à nouveau les deux vecteurs : ils sont colinéaires ou orthogonaux.')}


def ortho22(a, u, plan):
    n = plan[:3]
    x = dot(u, n)
    j = 0 if colineaires(u, n) else 1 if x == 0 else 2
    k = rapport(n, u) if j == 0 else None
    pas = [f'{ve(U, u)} dirige $d$ et {ve(N, n)} est normal à ${P}$.', f'${U}={"" if k == 1 else "-" if k == -1 else fr(k)}{N}$ : ces vecteurs sont colinéaires.' if j == 0 else f'Ils ne sont pas colinéaires et ${U}\\cdot{N}={produits(u, n)}={fr(x)}$.' + (' Un produit scalaire nul veut dire que $d$ est parallèle au plan, ou contenue dans le plan.' if j == 1 else '')]
    return au_choix(REPERE + droite('d', a, u) + f'\n\net le plan ${P}$ d\'équation ${eq(plan)}$.\n\n$d$ est :', O22, j, M22, [], [*pas, 'La droite est **' + ['orthogonale au plan', 'parallèle au plan ou contenue dans le plan', 'ni orthogonale, ni parallèle au plan'][j] + '**.'], f'Compare un vecteur directeur de $d$ et un vecteur normal à ${P}$ : colinéaires, orthogonaux, ou ni l\'un ni l\'autre ?')


V22 = [ortho22(*x) for x in [((1, 0, 3), (2, -4, 6), (1, -2, 3, 5)), ((0, 2, 1), (3, 1, -1), (1, -1, 2, 4)), ((2, -1, 4), (1, 2, 1), (2, 1, 1, -3)), ((4, 1, 0), (-3, 0, 6), (1, 0, -2, 1)), ((-1, 3, 2), (2, 5, 1), (3, -1, -1, 6)), ((3, 0, -2), (1, -2, 3), (1, 2, 3, 0))]]
ortho('O22a-droite-et-plan', 'Dire si une droite est orthogonale à un plan donné par une équation', 'Orthogonale, parallèle, ou ni l\'un ni l\'autre.', 'TSPE-563', V22, vides(V22), delay=90)

# --- Objectif 23 : deux plans perpendiculaires ou non -----------------------------------------------------------------------------------------
O23 = ['perpendiculaires', 'parallèles', 'sécants, mais pas perpendiculaires']
M23 = {0: ('Perpendiculaires', 'Calcule le produit scalaire de deux vecteurs normaux : il n\'est pas nul.'), 1: ('Parallèles', 'Les vecteurs normaux ne sont pas colinéaires.'), 2: ('Sécants seulement', 'Compare à nouveau les vecteurs normaux : ils sont orthogonaux ou colinéaires.')}


def plans23(p, q):
    u, v = p[:3], q[:3]
    x = dot(u, v)
    j = 1 if colineaires(u, v) else 0 if x == 0 else 2
    k = rapport(u, v) if j == 1 else None
    pas = [f'Vecteurs normaux : {ve(N1, u)} et {ve(N2, v)}.', f'${N2}={"-" if k == -1 else fr(k)}{N1}$ : ils sont colinéaires.' if j == 1 else f'${N1}\\cdot{N2}={produits(u, v)}={fr(x)}$.' + (' Ils ne sont ni orthogonaux, ni colinéaires.' if j == 2 else ' Ils sont orthogonaux.')]
    return au_choix(REPERE + f'deux plans distincts ${P}$ et ${Q}$ d\'équations :\n\n$${P} : {eq(p)}$$\n\n$${Q} : {eq(q)}$$\n\nCes plans sont :', O23, j, M23, [], [*pas, f'Les plans sont **{O23[j]}**.'], 'Compare les vecteurs normaux : orthogonaux, colinéaires, ou ni l\'un ni l\'autre ?')


V23 = [plans23(*x) for x in [((2, 1, -1, 3), (1, 3, 5, -2)), ((1, -2, 3, 4), (-2, 4, -6, 1)), ((1, 2, 0, -1), (3, -1, 2, 5)), ((3, 0, -2, 1), (2, 5, 3, 0)), ((2, -4, 1, 6), (6, -12, 3, 2)), ((0, 1, 4, -3), (2, 1, -1, 7)), ((1, 1, -2, 0), (4, 2, 3, -1))]]
ortho('O23a-deux-plans', 'Dire si deux plans donnés par des équations sont perpendiculaires', 'Perpendiculaires, parallèles, ou sécants sans être perpendiculaires.', 'TSPE-353', V23, vides(V23), delay=75)

# --- Objectif 24 : droite orthogonale à un plan --------------------------------------------------------------------------------------------------


def perp24(a, plan):
    n = plan[:3]
    cases = [case_aff(a[i], n[i], *([(a[i], 1, 'Variable absente', 'Cette variable est absente de l\'équation : la coordonnée du vecteur normal est nulle.')] if not n[i] else []), (n[i], a[i], 'Point et vecteur échangés', 'Le point donne le terme constant, et le vecteur le coefficient de $t$.'),
                      (a[i], plan[3], 'Constante de l\'équation', 'La constante de l\'équation n\'est pas une coordonnée du vecteur normal.')) for i in range(3)]
    return variation(REPERE + f'le point {pt("A", a)} et le plan ${P}$ d\'équation ${eq(plan)}$.\n\nÉcris la représentation paramétrique de la droite $d$ passant par $A$ et orthogonale à ${P}$, obtenue avec le point $A$ et le vecteur normal lu sur l\'équation $(t\\in\\mathbb{{R}})$.\n\n$x=?$\n\n$y=?$\n\n$z=?$', [], cases,
                     [f'Un vecteur normal à ${P}$ dirige toute droite orthogonale à ${P}$ : {ve(N, n)}.', f'Avec le point $A$ : ${COULEUR % rep(a, n)}$.'], f'Quel vecteur, lu sur l\'équation, dirige une droite orthogonale à ${P}$ ?')


V24 = [perp24(*x) for x in [((1, -2, 3), (2, 5, -1, 4)), ((3, 0, -1), (4, 0, 3, -5)), ((0, 4, 2), (1, -3, 2, 6)), ((-2, 1, 5), (0, 2, -3, 1)), ((5, 3, -4), (-1, 4, 0, 2)), ((2, -1, 0), (3, 1, -2, -7))]]
param('O24a-representation', 'Écrire une représentation paramétrique d\'une droite orthogonale à un plan', 'Point donné, vecteur normal lu sur l\'équation, parfois une variable absente.', 'TSPE-365', V24, vides(V24), delay=90, options=OPTIONS)

# --- Objectif 25 : projeté orthogonal sur un plan -------------------------------------------------------------------------------------------------------
T25 = 'Calculer les coordonnées du projeté orthogonal d\'un point sur un plan : cas %d'
H_ = f'$H$ est l\'intersection de ${P}$ et de la droite passant par $M$ et orthogonale à ${P}$.'


def cas25(h, n, t):
    """M = H − t n : le paramètre de H sur la droite (M, n) est t."""
    return tuple(map(int, plus(h, n, -t))), par_point(n, h)


def pas25(m, plan):
    n = plan[:3]
    t = -F(valeur(plan, m)) / dot(n, n)
    h = plus(m, n, t)
    assert valeur(plan, h) == 0
    return t, h, [f'La droite passant par $M$ et orthogonale à ${P}$ est dirigée par {ve(N, n)} : ${rep(m, n)}$.', f'On remplace dans l\'équation de ${P}$ : ${aff(valeur(plan, m), dot(n, n))}=0$, donc $t={fr(t)}$.']


def trois(xs, *extra, fixes=()):
    """`fixes` : les coordonnées qui ne changent pas (coefficient nul du vecteur)."""
    return [reponse(str(x), *((str(e[i]), a, b) for e, a, b in extra if e[i] != x), *([('0' if x else '1', 'Coordonnée modifiée', 'La coordonnée du vecteur est nulle : celle du point ne change pas.')] if i in fixes else [])) for i, x in enumerate(xs)]


def proj25(h, n, t):
    m, plan = cas25(h, n, t)
    t2, h2, pas = pas25(m, plan)
    assert t2 == t and h2 == tuple(map(F, h))
    return variation(REPERE + f'le point {pt("M", m)} et le plan ${P}$ d\'équation ${eq(plan)}$.\n\nLe projeté orthogonal de $M$ sur ${P}$ est $H(?\\,;\\,?\\,;\\,?)$.', [], trois(h, (plus(m, n, -t), 'Signe de t', 'Résous à nouveau l\'équation d\'inconnue $t$ : vérifie le signe.'), (m, 'Point de départ', 'C\'est une coordonnée de $M$. Avance le long du vecteur normal jusqu\'au plan.'), (plus(h, n, t), 'Point symétrique', 'Tu as avancé deux fois trop loin : arrête-toi dans le plan.'), fixes=[i for i in range(3) if not n[i]]),
                     [*pas, f'En remplaçant $t$ par ${fr(t)}$ : ${COULEUR % pt("H", h)[1:-1]}$.'], H_)


V25A = [proj25(*x) for x in [((1, 2, 0), (2, -1, 1), 1), ((3, -1, 2), (1, 1, -2), -1), ((0, 1, 4), (1, 2, 2), 2), ((2, 3, -1), (3, 0, -1), 1), ((-1, 1, 1), (1, -3, 1), -2), ((4, 0, -2), (2, 2, -1), -1)]]
proj('O25a-plan-quelconque', T25 % 1, 'Plan quelconque donné par une équation.', 'TSPE-369', V25A, vides(V25A), level=2, delay=240)


def repere25(m, x, k, ecrite=None):
    i = 'xyz'.index(x)
    h = tuple(k if j == i else c for j, c in enumerate(m))
    plan_nom = {'z': '(xOy)', 'y': '(xOz)', 'x': '(yOz)'}[x]
    cases = []
    for j, c in enumerate(h):
        if j == i:
            cases.append(reponse(str(c), (str(m[j]), 'Point de départ', 'C\'est une coordonnée de $M$ : le projeté doit être dans le plan.'), (str(m[j] - k), 'Distance', 'C\'est un écart, pas la coordonnée du projeté.')))
        else:
            cases.append(reponse(str(c), ('0' if c else str(k), 'Coordonnée modifiée', 'On se déplace parallèlement à un axe du repère : cette coordonnée ne change pas.')))
    return variation(REPERE + f'le point {pt("M", m)} et le plan ${P}$ d\'équation ${ecrite or f"{x}={k}"}$.\n\nLe projeté orthogonal de $M$ sur ${P}$ est $H(?\\,;\\,?\\,;\\,?)$.', [], cases,
                     [f'${P}$ est parallèle au plan ${plan_nom}$ : la droite $(MH)$ est parallèle à l\'axe $(O{x})$. Seule la coordonnée ${x}$ change.', f'$H$ est dans ${P}$, donc sa coordonnée ${x}$ vaut ${fr(k)}$ : ${COULEUR % pt("H", h)[1:-1]}$.'], f'Une droite orthogonale à ce plan est parallèle à un axe du repère. Quelles coordonnées restent les mêmes ?')


V25B = [repere25(*x) for x in [((2, -3, 5), 'z', 1), ((4, 1, -2), 'x', -1), ((-1, 6, 3), 'y', 2), ((3, 5, 7), 'z', -2, 'z+2=0'), ((-4, 2, 1), 'x', 3, '2x-6=0'), ((1, -5, 4), 'y', -1, 'y+1=0')]]
proj('O25b-plan-du-repere', T25 % 2, 'Plan parallèle à un plan du repère.', 'TSPE-369', V25B, vides(V25B), delay=60)

# --- Objectif 26 : projeté orthogonal sur une droite --------------------------------------------------------------------------------------------------------
T26 = 'Calculer les coordonnées du projeté orthogonal d\'un point sur une droite : cas %d'


def coord_t(nom, a, u):
    return f'${nom}\\left({"\\,;\\,".join(aff(x, y) for x, y in zip(a, u))}\\right)$'


def proj26(h, u, t, w, deux_points=False):
    """H = A + t u et M = H + w, avec w orthogonal à u."""
    assert dot(u, w) == 0
    a, m = tuple(map(int, plus(h, u, -t))), plus(h, w)
    v0 = moins(a, m)
    dir_ = vec('AB') if deux_points else U
    nom = '$(AB)$' if deux_points else '$d$'
    enonce = REPERE + (f'les points {pt("A", a)}, {pt("B", plus(a, u))} et {pt("M", m)}.' if deux_points else f'la droite $d$ passant par {pt("A", a)} et de vecteur directeur {ve(U, u)}, et le point {pt("M", m)}.')
    r = [f'{ve(vec("AB"), u)} dirige $(AB)$.'] if deux_points else []
    return variation(enonce + f'\n\nLe projeté orthogonal de $M$ sur {nom} est $H(?\\,;\\,?\\,;\\,?)$.', [], trois(h, (plus(a, u, -t), 'Signe de t', 'Résous à nouveau l\'équation d\'inconnue $t$ : vérifie le signe.'), (a, 'Point de départ', 'C\'est une coordonnée de $A$ : remplace $t$ par sa valeur.'), (m, 'Point M', 'C\'est une coordonnée de $M$ : le projeté doit être sur la droite.')),
                     [*r, f'$H$ est sur la droite : {coord_t("H", a, u)}.', f'Donc ${vec("MH")}{triplet(*(aff(x, y) for x, y in zip(v0, u)))}$.', f'${vec("MH")}\\cdot{dir_}=0$ donne ${aff(dot(v0, u), dot(u, u))}=0$, donc $t={fr(t)}$.', f'En remplaçant $t$ par ${fr(t)}$ : ${COULEUR % pt("H", h)[1:-1]}$.'],
                     f'$H$ est sur la droite, et ${vec("MH")}$ est orthogonal à un vecteur directeur de la droite.')


C26 = [((3, 1, 2), (1, -1, 2), 2, (1, 1, 0)), ((0, 2, -1), (2, 1, 0), -1, (1, -2, 3)), ((-2, 4, 1), (1, 2, 1), 1, (1, 0, -1)), ((4, 0, 3), (1, 0, -3), -2, (3, 2, 1)), ((1, -3, 2), (2, -1, -1), 1, (1, 1, 1)), ((2, 5, 0), (0, 1, 2), 3, (4, 2, -1))]
V26A = [proj26(*x) for x in C26]
proj('O26a-point-et-vecteur', T26 % 1, 'Droite donnée par un point et un vecteur directeur.', 'TSPE-370', V26A, vides(V26A), level=2, delay=210)
V26B = [proj26(*x, deux_points=True) for x in [((1, 3, 0), (1, 1, 2), 2, (1, 1, -1)), ((2, -1, 4), (3, -1, 0), -1, (1, 3, 2)), ((0, 2, 5), (1, -2, 1), 3, (2, 1, 0)), ((-3, 1, 1), (2, 0, 1), -2, (1, 4, -2)), ((5, 2, -1), (1, 3, -1), 2, (0, 1, 3))]]
proj('O26b-deux-points', T26 % 2, 'Droite donnée par deux points.', 'TSPE-370', V26B, vides(V26B), level=2, delay=240)

# --- Objectif 27 : distance d'un point à un plan -----------------------------------------------------------------------------------------------------------------


def tape_racine(n):
    return racine(n).replace('\\dfrac', '\\frac')


def dist27(h, n, t):
    m, plan = cas25(h, n, t)
    _, h2, pas = pas25(m, plan)
    w = moins(h2, m)
    c = dot(w, w)
    return variation(REPERE + f'le point {pt("M", m)} et le plan ${P}$ d\'équation ${eq(plan)}$.\n\nLa distance de $M$ à ${P}$ est égale à $?$ (valeur exacte).', [], [reponse(tape_racine(c), (fr(c), 'Racine oubliée', 'C\'est le carré de la distance : il reste à prendre la racine carrée.'), (fr(abs(valeur(plan, m))), 'Valeur du membre de gauche', 'C\'est la valeur du membre de gauche de l\'équation en $M$, pas une distance.'), (tape_racine(dot(n, n)), 'Norme du vecteur normal', 'C\'est la norme du vecteur normal : il faut la longueur entre $M$ et son projeté.'))],
                     [*pas, f'Le projeté orthogonal de $M$ est {pt("H", h)}, donc {ve(vec("MH"), w)}.', f'$MH=\\sqrt{{{carres(w)}}}={COULEUR % racine(c)}$.'], f'La distance de $M$ à ${P}$ est $MH$, où $H$ est le projeté orthogonal de $M$ sur ${P}$.')


V27 = [dist27(*x) for x in [((1, 0, 2), (1, -1, 2), 2), ((2, 1, -1), (2, 1, 2), -1), ((0, 3, 1), (1, 1, 1), 3), ((-1, 2, 0), (3, 0, -1), -2), ((3, -2, 1), (2, -3, 1), -2), ((1, 1, 4), (1, 2, -2), 2)]]
proj('O27a-distance', 'Calculer la distance d\'un point à un plan donné par une équation', 'Valeur exacte, par le projeté orthogonal.', 'TSPE-562', V27, vides(V27), level=2, delay=300)

# --- Objectif 28 : étapes à remettre dans l'ordre --------------------------------------------------------------------------------------------------------------------
T28 = 'Remettre dans l\'ordre le calcul d\'un projeté orthogonal : cas %d'


def ordre_plan(h, n, t):
    m, plan = cas25(h, n, t)
    k, c = dot(n, n), valeur(plan, m)
    return REPERE + f'le point {pt("M", m)} et le plan ${P}$ d\'équation ${eq(plan)}$. On calcule les coordonnées du projeté orthogonal $H$ de $M$ sur ${P}$. Remets les étapes dans l\'ordre.', [
        f'On lit un vecteur normal à ${P}$ : {ve(N, n)}.', f'Ce vecteur dirige la droite $(MH)$, donc {coord_t("H", m, n)}.', f'Ce point est dans ${P}$ : ses coordonnées vérifient l\'équation, qui devient ${aff(c, k)}=0$.', f'Cette équation donne $t={fr(t)}$.', f'On remplace $t$ par cette valeur : {pt("H", h)}.']


def ordre_droite(h, u, t, w):
    a, m = tuple(map(int, plus(h, u, -t))), plus(h, w)
    v0 = moins(a, m)
    return REPERE + f'la droite $d$ passant par {pt("A", a)} et de vecteur directeur {ve(U, u)}, et le point {pt("M", m)}. On calcule les coordonnées du projeté orthogonal $H$ de $M$ sur $d$. Remets les étapes dans l\'ordre.', [
        f'$H$ est sur $d$, donc {coord_t("H", a, u)}.', f'Avec ce point $H$, on obtient ${vec("MH")}{triplet(*(aff(x, y) for x, y in zip(v0, u)))}$.', f'Ce vecteur est orthogonal à ${U}$ : leur produit scalaire est nul, ce qui donne ${aff(dot(v0, u), dot(u, u))}=0$.', f'Cette équation donne $t={fr(t)}$.', f'On remplace $t$ par cette valeur : {pt("H", h)}.']


ranger(proj, 'O28a-plan', T28 % 1, 'Projeté sur un plan, avec des données chiffrées.', 'TSPE-369', 'On écrit d\'abord les coordonnées de $H$ en fonction de $t$, puis on utilise l\'équation du plan.',
       ['Le vecteur normal donne la direction de $(MH)$, donc les coordonnées de $H$ en fonction de $t$.', 'L\'équation du plan donne $t$, puis on obtient le point $H$.'], [ordre_plan((1, 2, 0), (1, -1, 2), 1), ordre_plan((2, 0, -1), (2, 1, -1), -1), ordre_plan((0, 3, 1), (1, 1, 3), 2)], level=2, delay=120)
ranger(proj, 'O28b-droite', T28 % 2, 'Projeté sur une droite, avec des données chiffrées.', 'TSPE-370', 'On écrit d\'abord les coordonnées de $H$ en fonction de $t$, puis on utilise un angle droit.',
       ['$H$ est sur la droite : ses coordonnées s\'écrivent en fonction de $t$.', 'L\'angle droit donne une équation d\'inconnue $t$, puis on obtient le point $H$.'], [ordre_droite((3, 0, 1), (1, -1, 1), 2, (1, 1, 0)), ordre_droite((1, 2, 4), (2, 0, 1), -1, (1, 3, -2)), ordre_droite((-1, 1, 2), (1, 2, -1), 1, (1, 0, 1))], level=2, delay=120)
