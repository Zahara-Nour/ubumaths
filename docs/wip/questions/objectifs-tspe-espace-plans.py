"""Écrit les 10 modèles neufs des objectifs « Plans et coplanarité » (10 à 13), vecteurs de l'espace, Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-espace-plans.py scripts/questions/tspe-objectifs-espace-plans
"""
import sys

from objectifs_espace_commun import (COULEUR, CUBE, F, PAVE, REPERE, Figure, cocher_noms, col, colineaires, comb, det, e, liste, oui_non, rapport,
                                     rep, resoudre, triplet, variation, vec)
from objectifs_suites_commun import case, choix, err, groupe, var

COPL = 'Géométrie > Espace > coplanarité et décomposition'
modele = groupe(sys.argv[1], COPL, ('T_SPE',))
C, P = Figure(CUBE), Figure(PAVE)
COLORE = COULEUR % '\\text{%s}'


def points(*pts, forme=CUBE):
    return Figure(forme, pts)


def egal(fig, xy):
    """« AC = AB + AD », ou rien quand le vecteur est déjà une arête de la base."""
    d = fig.dec(fig.v(xy))
    return None if d == vec(xy) else f'${vec(xy)}={d}$'


def et(morceaux):
    m = [x for x in morceaux if x]
    return ', '.join(m[:-1]) + ' et ' + m[-1] if len(m) > 1 else ''.join(m)


# --- Objectif 10 : deux vecteurs qui dirigent un plan ------------------------------------------------------------------
T10 = 'Reconnaître deux vecteurs qui dirigent un plan : %s'
H10 = 'Deux conditions : chaque vecteur est un vecteur du plan, et les deux ne sont pas colinéaires.'


def couples(fig, plan, bons, faux):
    p, q = fig.v(plan[0] + plan[1]), fig.v(plan[0] + plan[2])
    dedans = lambda x: det(p, q, fig.v(x)) == 0
    assert all(dedans(x) and dedans(y) and not colineaires(fig.v(x), fig.v(y)) for x, y in bons), (plan, bons)

    def message(c):
        dehors = [x for x in c if not dedans(x)]
        if dehors:
            return 'Vecteur hors du plan', f'${vec(dehors[0])}$ n\'est pas un vecteur du plan $({plan})$.'
        assert colineaires(fig.v(c[0]), fig.v(c[1])), (plan, c)
        return 'Vecteurs colinéaires', 'Ces deux vecteurs sont colinéaires : ils ne donnent qu\'une direction.'
    ecrire = lambda c: f'${vec(c[0])}$ et ${vec(c[1])}$'

    def dans(x):
        a, b = resoudre(p, q, fig.v(x))
        t = comb((a, b), (plan[0] + plan[1], plan[0] + plan[2]))
        return None if t == vec(x) else f'${vec(x)}={t}$'
    return cocher_noms(fig.intro(f'plans: ({plan})') + f'\n\nParmi ces couples de vecteurs, ceux qui dirigent le plan $({plan})$ sont :', bons, faux, message,
                       [f'Dans le plan $({plan})$ : ' + et(dict.fromkeys(dans(x) for c in bons for x in c)) + '.', 'Dans chaque couple, les deux vecteurs ne sont pas colinéaires.',
                        'Les couples sont ' + ' ; '.join(f'${COULEUR % vec(a)}$ et ${COULEUR % vec(b)}$' for a, b in bons) + '.'], H10, ecrire)


modele('O10a-plan-d-une-face', T10 % 'cas 1', 'Plan d\'une face, avec des vecteurs dessinés ailleurs.', 'TSPE-330', [
    couples(C, 'ABC', [('EF', 'FG'), ('EG', 'HG')], [('EH', 'FG'), ('AB', 'AF'), ('BD', 'BF')]),
    couples(P, 'BCG', [('AD', 'AE'), ('EH', 'AH')], [('AE', 'DH'), ('AB', 'BC'), ('BG', 'BE')]),
    couples(C, 'ABF', [('DC', 'CG'), ('HG', 'DG')], [('HG', 'DC'), ('AE', 'AH'), ('AF', 'EH')]),
    couples(C, 'EFG', [('AB', 'BC'), ('AC', 'AD')], [('BC', 'AD'), ('EF', 'FB'), ('EG', 'AG')]),
    couples(P, 'CDH', [('AB', 'BF'), ('EF', 'AF')], [('BF', 'AE'), ('DC', 'DA'), ('DG', 'DB')]),
    couples(C, 'ADH', [('BC', 'CG'), ('FG', 'BG')], [('CG', 'BF'), ('AE', 'AB'), ('AH', 'AG')])], [{}] * 6, delay=90)
modele('O10b-plan-qui-coupe-le-solide', T10 % 'cas 2', 'Plan qui coupe le solide.', 'TSPE-330', [
    couples(C, 'BDE', [('FH', 'CH'), ('CF', 'BD')], [('BD', 'FH'), ('BD', 'BH'), ('CF', 'CE')]),
    couples(C, 'ACG', [('BF', 'EG'), ('DH', 'AC')], [('BF', 'DH'), ('AC', 'BD'), ('EG', 'EH')]),
    couples(P, 'BDH', [('AE', 'FH'), ('CG', 'BD')], [('BD', 'FH'), ('AE', 'AC'), ('BD', 'BG')]),
    couples(C, 'ABG', [('EF', 'BG'), ('DC', 'AH')], [('AH', 'BG'), ('AB', 'AF'), ('EF', 'EH')]),
    couples(C, 'ACF', [('EG', 'DG'), ('EG', 'AF')], [('AC', 'EG'), ('AC', 'AH'), ('DG', 'DF')]),
    couples(P, 'CDE', [('AB', 'CF'), ('HG', 'DE')], [('CF', 'DE'), ('CD', 'CG'), ('DE', 'DA')])], [{}] * 6, level=2, delay=120)


def reels(fig, u, base, oubli='Ce vecteur ne sert pas ici : son coefficient est $0$.'):
    """Les cases d'une décomposition sur deux vecteurs, avec les erreurs de signe."""
    x = resoudre(fig.v(base[0]), fig.v(base[1]), fig.v(u))
    r = []
    for k in x:
        faux = [err('1', 'Vecteur en trop', oubli)] if k == 0 else [err(rep(-k), 'Signe', 'Vérifie le sens du déplacement.'), err('0', 'Vecteur oublié', 'On se déplace aussi dans cette direction.')]
        r.append(case(rep(k), faux))
    return x, r


def guide10(fig, plan, base, u, v):
    """Les deux vecteurs dans une base du plan, puis la conclusion."""
    (a, cu), (b, cv) = reels(fig, u, base), reels(fig, v, base)
    oui = a[0] * b[1] != a[1] * b[0]
    ligne = lambda x: f'${vec(x)}=?\\,{vec(base[0])}+?\\,{vec(base[1])}$'
    options = ['dirigent le plan', 'ne dirigent pas le plan : ils sont colinéaires']
    fin = [err('1', 'Colinéaires', 'Compare les coefficients : aucun réel ne convient pour les deux.')] if oui else [err('0', 'Vecteurs du plan', 'Ce sont des vecteurs du plan, mais compare leurs coefficients.')]
    return variation(fig.intro(f'plans: ({plan})') + f'\n\n{ligne(u)}\n\n{ligne(v)}\n\nCe sont donc deux vecteurs du plan $({plan})$. Ces deux vecteurs :\n\n' + choix(options, melanger=False), [],
                     [*cu, *cv, case('0' if oui else '1', fin)],
                     [f'${vec(u)}={comb(a, base)}$ et ${vec(v)}={comb(b, base)}$ : ce sont des vecteurs du plan $({plan})$.',
                      f'Ils ne sont pas colinéaires : ils ${COLORE % "dirigent le plan"}$.' if oui else f'${vec(v)}={comb((rapport(fig.v(u), fig.v(v)),), (u,))}$ : ils sont colinéaires, ils ${COLORE % "ne dirigent pas le plan"}$.'],
                     'Remplace chaque vecteur par un vecteur égal dessiné dans le plan.')


modele('O10e-direction-guidee', T10 % 'pas à pas', 'Guidé : les deux vecteurs dans le plan, puis la conclusion.', 'TSPE-330', [
    guide10(C, 'ABC', ('AB', 'AD'), 'EG', 'HG'), guide10(C, 'BCG', ('BC', 'BF'), 'AH', 'ED'), guide10(P, 'ABF', ('AB', 'AE'), 'DG', 'GH'), guide10(C, 'BCG', ('BC', 'BF'), 'AH', 'GB'),
    guide10(C, 'ABC', ('AB', 'AD'), 'HF', 'BD')], [{}] * 5, delay=150)

# --- Objectif 11 : trois vecteurs coplanaires ou non ---------------------------------------------------------------------
T11 = 'Dire si trois vecteurs sont coplanaires : cas %d'
COP = ['coplanaires', 'non coplanaires']
MOK = ('Relation oubliée', 'Cherche encore : l\'un des trois s\'écrit avec les deux autres.')
MNON = ('Relation inexistante', 'Vérifie dans les trois directions : aucun ne s\'écrit avec les deux autres.')


def trois(fig, u, v, w):
    """« u, v et w sont : » ; la relation cherchée est w = a u + b v."""
    x = resoudre(fig.v(u), fig.v(v), fig.v(w))
    juste = 1 if x is None else 0
    decs = et(egal(fig, n) for n in (u, v, w))
    fin = (f'${vec(w)}={comb(x, (u, v))}$ : ' if x else f'${vec(u)}$ et ${vec(v)}$ dirigent un plan, et ${vec(w)}$ n\'est pas un vecteur de ce plan : ') + f'les trois vecteurs sont ${COLORE % COP[juste]}$.'
    return oui_non(fig.intro(f'vecteurs: {u}, {v}, {w}') + f'\n\nLes vecteurs ${vec(u)}$, ${vec(v)}$ et ${vec(w)}$ sont :', COP, juste, MNON if juste else MOK, [], [decs + '.', fin],
                   'Remplace-les par des vecteurs égaux de même origine : sont-ils dessinés dans un même plan ?')


modele('O11a-figure', T11 % 1, 'Sur une figure, vecteurs d\'origines différentes.', 'TSPE-330', [
    trois(C, 'EH', 'HG', 'AC'), trois(P, 'EF', 'GC', 'BD'), trois(P, 'DC', 'CG', 'AF'), trois(C, 'BG', 'HC', 'BD'), trois(C, 'CH', 'CF', 'FH'), trois(C, 'AC', 'FG', 'DH')],
       [{}] * 6, level=2, delay=90)

UV = [var('r', '-3..3'), var('s', '-3..3'), var('t', '-3..3'), var('z', '-3..3'), var('p', '1..3;±'), var('q', '1..3;±')]
CUV = ['r*t != 1', 'p != q', 'abs(s)+abs(z) > 0']  # u (1 ; r ; s), v (t ; 1 ; z)
W = ['p+q*t', 'p*r+q', 'p*s+q*z']
SYSTEME = [f'On cherche $a$ et $b$ tels que $%s=a\\,%s+b\\,%s$. Les deux premières coordonnées donnent $a={{{{p}}}}$ et $b={{{{q}}}}$.',
           'La troisième convient aussi : ${{p}}\\times{{s;()}}+{{q;()}}\\times{{z;()}}={{eval:p*s+q*z}}$.',
           'La troisième ne convient pas : ${{p}}\\times{{s;()}}+{{q;()}}\\times{{z;()}}={{eval:p*s+q*z}}$, et non ${{eval:p*s+q*z+d}}$.']


def systeme(enonce, options, juste, message, noms, conclusion, hint, avant=()):
    """Deux vecteurs (1 ; r ; s) et (t ; 1 ; z), le troisième combinaison (p, q), à `d` près sur la dernière coordonnée."""
    return oui_non(enonce, options, juste, message, [*avant, *UV, *([var('d', '1..3;±')] if juste else [])],
                   [SYSTEME[0] % noms, SYSTEME[1 + juste], conclusion], hint, CUV)


JEUX = [{'r': '2', 's': '-1', 't': '3', 'z': '2', 'p': '2', 'q': '-1'}, {'r': '-1', 's': '3', 't': '0', 'z': '1', 'p': '-2', 'q': '3'}]
VALS = [JEUX, [{**JEUX[0], 'd': '1'}, {**JEUX[1], 'd': '-2'}]]
HSYS = 'Cherche $a$ et $b$ avec les deux premières coordonnées, puis vérifie la troisième.'


def coord11(juste):
    w = [e(x) for x in W]
    if juste:
        w[2] = e(W[2] + '+d')
    enonce = REPERE + f'les vecteurs $\\vec{{u}}{col("1", "{{r}}", "{{s}}")}$, $\\vec{{v}}{col("{{t}}", "1", "{{z}}")}$ et $\\vec{{w}}{col(*w)}$.\n\nLes vecteurs $\\vec{{u}}$, $\\vec{{v}}$ et $\\vec{{w}}$ sont :'
    return systeme(enonce, COP, juste, MNON if juste else MOK, ('\\vec{w}', '\\vec{u}', '\\vec{v}'), f'Les vecteurs sont ${COLORE % COP[juste]}$.', HSYS)


modele('O11b-coordonnees', T11 % 2, 'Avec des coordonnées.', 'TSPE-330', [coord11(0), coord11(1)], VALS, level=3, delay=180)

# --- Objectif 12 : quatre points coplanaires ou non -------------------------------------------------------------------------
T12 = 'Dire si quatre points sont coplanaires : %s'
A = [var('ax', '1..4;±'), var('ay', '1..4;±'), var('az', '1..4;±')]


def quatre(fig, a, b, c, d):
    u, v, w = a + b, a + c, a + d
    x = resoudre(fig.v(u), fig.v(v), fig.v(w))
    juste = 1 if x is None else 0
    noms = sorted((a, b, c, d))
    fin = (f'${vec(w)}={comb(x, (u, v))}$ : ' if x else f'Aucun réel ne permet d\'écrire ${vec(w)}$ avec ${vec(u)}$ et ${vec(v)}$ : ') + f'les quatre points sont ${COLORE % COP[juste]}$.'
    message = ('Lecture du dessin', 'Le dessin ne suffit pas : décompose les trois vecteurs qui partent d\'un même point.')
    return oui_non(fig.intro() + f'\n\nLes points {liste(noms)} sont :', COP, juste, message, [], [*(egal(fig, n) + '.' for n in (u, v, w) if egal(fig, n)), fin],
                   f'Prends les trois vecteurs qui partent de ${a}$ : sont-ils coplanaires ?')


def ij(i, j, forme=CUBE):
    return points(('I', 'milieu', i), ('J', 'milieu', j), forme=forme)


modele('O12a-figure', T12 % 'cas 1', 'Sur une figure, avec des milieux.', 'TSPE-339', [
    quatre(ij('AE', 'CG'), 'B', 'I', 'J', 'H'), quatre(ij('AE', 'CG', PAVE), 'B', 'I', 'J', 'D'), quatre(ij('AB', 'GH'), 'C', 'I', 'J', 'E'), quatre(ij('AB', 'FG'), 'I', 'B', 'J', 'H'),
    quatre(ij('AB', 'BC', PAVE), 'E', 'G', 'I', 'J'), quatre(ij('BF', 'DH'), 'A', 'I', 'J', 'C')], [{}] * 6, noeud='Géométrie > Espace', level=2, delay=180)


def coord12(juste, enonce, options, message, conclusion, noms, hint):
    return systeme(enonce, options, juste, message, noms, conclusion, hint, A)


def coordonnees_de(vecteur, base=('ax', 'ay', 'az')):
    return triplet(*(e(f'{a}+{x}') for a, x in zip(base, vecteur)))


def points12(juste):
    w = [*W[:2], W[2] + ('+d' if juste else '')]
    enonce = (REPERE + f'les points $A{triplet("{{ax}}", "{{ay}}", "{{az}}")}$, $B{coordonnees_de("1rs")}$, $C{coordonnees_de("t1z")}$ et $D{coordonnees_de(w)}$.\n\nLes points $A$, $B$, $C$ et $D$ sont :')
    v = coord12(juste, enonce, COP, MNON if juste else MOK, f'Les points sont ${COLORE % COP[juste]}$.', (vec('AD'), vec('AB'), vec('AC')), 'Calcule $\\overrightarrow{AB}$, $\\overrightarrow{AC}$ et $\\overrightarrow{AD}$. ' + HSYS)
    v['correction']['steps'].insert(0, f'${vec("AB")}{col("1", "{{r}}", "{{s}}")}$, ${vec("AC")}{col("{{t}}", "1", "{{z}}")}$ et ${vec("AD")}{col(*(e(x) for x in w))}$.')
    return v


PT = [{'ax': '1', 'ay': '-2', 'az': '3'}, {'ax': '-4', 'ay': '3', 'az': '2'}]
VALA = [[{**p, **j} for p, j in zip(PT, js)] for js in VALS]
modele('O12b-coordonnees', T12 % 'cas 2', 'Avec des coordonnées.', 'TSPE-339', [points12(0), points12(1)], VALA, noeud='Géométrie > Espace', level=3, delay=240)


def guide12(fig, diag, autre):
    """IJ et l'autre segment en fonction d'une même diagonale : droites parallèles, donc points coplanaires."""
    k, m = rapport(fig.v(diag), fig.v('IJ')), rapport(fig.v(diag), fig.v(autre))
    a, b = autre
    return variation(fig.intro() + f'\n\n${vec("IJ")}=?\\,{vec(diag)}$\n\n${vec(autre)}=?\\,{vec(diag)}$\n\nDonc les droites $(IJ)$ et $({autre})$ sont :\n\n' + choix(['parallèles', 'sécantes', 'non coplanaires'], melanger=False)
                     + f'\n\nLes points $I$, $J$, ${a}$ et ${b}$ sont :\n\n' + choix(COP, melanger=False), [],
                     [case(rep(k), [err(rep(1 / k), 'Inverse', f'${vec("IJ")}$ est plus court que ${vec(diag)}$.'), err(rep(-k), 'Signe', 'Vérifie le sens des deux vecteurs.'), err('1', 'Milieux pris pour des sommets', '$I$ et $J$ sont des milieux : on ne parcourt que la moitié.')]),
                      case(rep(m), [err(rep(-m), 'Signe', 'Vérifie le sens des deux vecteurs.')]),
                      case('0', [err('1', 'Sécantes', 'Les deux vecteurs sont colinéaires : les droites ont la même direction.'), err('2', 'Non coplanaires', 'Les deux vecteurs sont colinéaires : les droites ont la même direction.')]),
                      case('0', [err('1', 'Non coplanaires', 'Deux droites parallèles sont toujours dans un même plan.')])],
                     [f'${vec("IJ")}={comb((k,), (diag,))}$ et ${vec(autre)}={comb((m,), (diag,))}$ : les droites $(IJ)$ et $({autre})$ sont parallèles.', f'Deux droites parallèles sont dans un même plan : les quatre points sont ${COLORE % "coplanaires"}$.'],
                     'Dans un triangle, le segment qui joint deux milieux est parallèle au troisième côté et en mesure la moitié.')


modele('O12e-quatre-points-guide', T12 % 'pas à pas', 'Guidé : deux droites parallèles, donc quatre points coplanaires.', 'TSPE-339', [
    guide12(ij('AB', 'BC'), 'AC', 'EG'), guide12(ij('AE', 'EH'), 'AH', 'BG'), guide12(ij('BF', 'FG', PAVE), 'BG', 'AH'), guide12(ij('CD', 'DH'), 'CH', 'BE')], [{}] * 4, noeud='Géométrie > Espace', level=2, delay=150)

# --- Objectif 13 : point d'un plan donné par un point et deux vecteurs ----------------------------------------------------------
T13 = 'Dire si un point appartient à un plan donné par un point et deux vecteurs : cas %d'
DANS = ['appartient au plan $\\mathcal{P}$', 'n\'appartient pas au plan $\\mathcal{P}$']


def point13(juste):
    w = [*W[:2], W[2] + ('+d' if juste else '')]
    enonce = (REPERE + f'le plan $\\mathcal{{P}}$ qui passe par $A{triplet("{{ax}}", "{{ay}}", "{{az}}")}$, dirigé par $\\vec{{u}}{col("1", "{{r}}", "{{s}}")}$ et $\\vec{{v}}{col("{{t}}", "1", "{{z}}")}$.\n\nLe point $M{coordonnees_de(w)}$ :')
    v = coord12(juste, enonce, DANS, ('Troisième coordonnée', 'Vérifie la troisième coordonnée avec les réels trouvés.') if juste else ('Relation oubliée', 'Le vecteur qui va de $A$ à $M$ s\'écrit avec les deux vecteurs du plan.'),
                f'Le point $M$ ${COLORE % ("n’appartient pas au plan" if juste else "appartient au plan")}$.', (vec('AM'), '\\vec{u}', '\\vec{v}'), 'Calcule $\\overrightarrow{AM}$. ' + HSYS)
    v['correction']['steps'].insert(0, f'${vec("AM")}{col(*(e(x) for x in w))}$.')
    return v


modele('O13a-coordonnees', T13 % 1, 'Avec des coordonnées.', 'TSPE-331', [point13(0), point13(1)], VALA, level=3, delay=180)


def plan_par(fig, a, u, v, bons, faux):
    x = {n: resoudre(fig.v(u), fig.v(v), fig.v(a + n)) for n in [*bons, *faux]}
    assert all(x[n] for n in bons) and not any(x[n] for n in faux), (a, u, v, x)

    def message(n):
        if n in u + v:
            return 'Extrémité d\'un vecteur', f'${n}$ est une extrémité d\'un des vecteurs, mais le plan passe par ${a}$.'
        return 'Point hors du plan', f'${vec(a + n)}$ ne s\'écrit pas avec ${vec(u)}$ et ${vec(v)}$.'
    return cocher_noms(fig.intro(f'vecteurs: {u}, {v}') + f'\n\nLe plan $\\mathcal{{P}}$ passe par ${a}$ et il est dirigé par ${vec(u)}$ et ${vec(v)}$. Parmi ces points, ceux du plan $\\mathcal{{P}}$ sont :', bons, faux, message,
                       [f'$M$ est dans $\\mathcal{{P}}$ quand ${vec(a + "M")}$ s\'écrit avec ${vec(u)}$ et ${vec(v)}$.', ' et '.join(f'${vec(a + n)}={comb(x[n], (u, v))}$' for n in bons) + '.', f'Les points de $\\mathcal{{P}}$ sont ${COULEUR % bons[0]}$ et ${COULEUR % bons[1]}$.'],
                       f'Fais partir de ${a}$ des flèches égales à ${vec(u)}$ et à ${vec(v)}$.', lambda n: f'${n}$')


modele('O13b-figure', T13 % 2, 'Sur une figure.', 'TSPE-331', [
    plan_par(C, 'D', 'AB', 'AF', 'CG', 'FAB'), plan_par(P, 'F', 'AC', 'AD', 'GH', 'CDB'), plan_par(C, 'F', 'BD', 'BE', 'CH', 'EDG'), plan_par(C, 'A', 'BF', 'EG', 'CG', 'BDF'),
    plan_par(points(('I', 'milieu', 'AE'), ('J', 'milieu', 'BF'), ('K', 'milieu', 'DH')), 'I', 'AB', 'AD', 'JK', 'BEG'),
    plan_par(points(('I', 'milieu', 'AB'), ('J', 'milieu', 'CD'), ('K', 'milieu', 'EF')), 'I', 'BC', 'BG', 'JK', 'CGD')], [{}] * 6, level=2, delay=90)
