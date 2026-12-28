"""Écrit les 14 modèles neufs des objectifs « Bases et repères » (14 à 19), vecteurs de l'espace, Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-vecteurs-de-l-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-espace-bases.py scripts/questions/tspe-objectifs-espace-bases
"""
import sys

from objectifs_espace_commun import (COULEUR, CUBE, F, PAVE, REPERE, Figure, col, colineaires, comb, det, e, mult, nul, rapport, rep, resoudre,
                                     triplet, variation, vec)
from objectifs_suites_commun import case, choix, err, groupe, var

COPL, COORD = 'Géométrie > Espace > coplanarité et décomposition', 'Géométrie > Espace > coordonnées'
modele = groupe(sys.argv[1], COPL, ('T_SPE',))
C, P = Figure(CUBE), Figure(PAVE)
COLORE = COULEUR % '\\text{%s}'


def points(*pts, forme=CUBE):
    return Figure(forme, pts)


def et(m):
    return ', '.join(m[:-1]) + ' et ' + m[-1] if len(m) > 1 else ''.join(m)


def egalites(fig, noms):
    """« EG = AB + AD et HG = AB. », sans les vecteurs déjà dans la base."""
    m = [f'${vec(n)}={fig.dec(fig.v(n))}$' for n in dict.fromkeys(noms) if fig.dec(fig.v(n)) != vec(n)]
    return [et(m) + '.'] if m else []


def au_choix(enonce, options, juste, messages, variables, etapes, hint, conditions=None):
    """Mêmes choix, dans le même ordre, pour toutes les situations de l'objectif ; `messages` : {indice: (nom, message)}."""
    return variation(enonce + '\n\n' + choix(options, melanger=False), variables,
                     [case(str(juste), [err(str(i), *m) for i, m in messages.items() if i != juste])], etapes, hint, conditions)


# --- Objectif 14 : deux vecteurs, base d'un plan ou non ----------------------------------------------------------------
T14 = 'Dire si deux vecteurs forment une base d\'un plan : cas %d'
B14 = ['forment une base du plan : ils ne sont pas colinéaires', 'ne forment pas une base du plan : ils sont colinéaires', 'ne forment pas une base du plan : ils ne sont pas orthogonaux']
ORTHO = ('Orthogonalité', 'Les vecteurs d\'une base n\'ont pas besoin d\'être orthogonaux.')


def base_plan(fig, plan, u, v):
    p, q = fig.v(plan[0] + plan[1]), fig.v(plan[0] + plan[2])
    assert det(p, q, fig.v(u)) == 0 == det(p, q, fig.v(v)), (plan, u, v)
    juste = 1 if colineaires(fig.v(u), fig.v(v)) else 0
    fin = f'${vec(u)}={comb((rapport(fig.v(v), fig.v(u)),), (v,))}$ : ils sont colinéaires, ils ${COLORE % "ne forment pas une base"}$ du plan.' if juste else f'Aucun réel ne permet de passer de l\'un à l\'autre : ils ne sont pas colinéaires, ils ${COLORE % "forment une base"}$ du plan.'
    return au_choix(fig.intro(f'plans: ({plan})', f'vecteurs: {u}, {v}') + f'\n\n${vec(u)}$ et ${vec(v)}$ sont deux vecteurs du plan $({plan})$. Ces vecteurs :', B14, juste,
                    {0: ('Colinéaires', 'Décompose les deux vecteurs : l\'un est un multiple de l\'autre.'), 1: ('Non colinéaires', 'Décompose les deux vecteurs : aucun n\'est un multiple de l\'autre.'), 2: ORTHO}, [],
                    [*egalites(fig, (u, v)), fin], 'Deux vecteurs d\'un plan en forment une base quand ils ne sont pas colinéaires.')


modele('O14a-aretes-et-diagonales', T14 % 1, 'Arêtes et diagonales d\'une figure.', 'TSPE-337', [
    base_plan(C, 'ABC', 'EG', 'BD'), base_plan(P, 'ABC', 'AB', 'GH'), base_plan(C, 'BCG', 'AH', 'BC'), base_plan(C, 'ABF', 'AF', 'GD'),
    base_plan(P, 'EFG', 'AC', 'FG'), base_plan(C, 'CDH', 'CH', 'BE')], [{}] * 6, delay=60)


def deux(i, j, forme=CUBE):
    return points(('I', *i), ('J', *j), forme=forme)


modele('O14b-milieux', T14 % 2, 'Vecteurs entre milieux ou points des arêtes, colinéaires ou non.', 'TSPE-337', [
    base_plan(deux(('milieu', 'AB'), ('milieu', 'BC')), 'ABC', 'IJ', 'CA'), base_plan(deux(('milieu', 'AB'), ('milieu', 'BC')), 'ABC', 'IJ', 'BD'),
    base_plan(deux(('1/3', 'AB'), ('1/3', 'AD')), 'ABC', 'IJ', 'BD'), base_plan(deux(('1/3', 'AB'), ('milieu', 'AD')), 'ABC', 'IJ', 'BD'),
    base_plan(deux(('milieu', 'AE'), ('milieu', 'EH'), PAVE), 'ADH', 'IJ', 'HA'), base_plan(deux(('1/4', 'BF'), ('1/2', 'BC')), 'BCG', 'IJ', 'FC')], [{}] * 6, level=2, delay=90)

# --- Objectif 15 : trois vecteurs, base de l'espace ou non ----------------------------------------------------------------
T15 = 'Dire si trois vecteurs forment une base de l\'espace : cas %d'
B15 = ['forment une base de l\'espace', 'sont coplanaires, et aucun n\'est colinéaire à un autre', 'sont coplanaires, et deux d\'entre eux sont colinéaires']
M15 = {0: ('Base', 'Cherche une relation entre eux : ils sont coplanaires.'), 1: ('Coplanaires', 'Compare les vecteurs deux à deux, puis cherche si l\'un s\'écrit avec les deux autres.'),
       2: ('Deux vecteurs colinéaires', 'Compare-les deux à deux : aucun n\'est un multiple d\'un autre.')}
H15 = 'Regarde d\'abord si deux d\'entre eux sont colinéaires, puis si le troisième s\'écrit avec les deux premiers.'


def base_espace(fig, u, v, w):
    a, b, c = (fig.v(x) for x in (u, v, w))
    paire = next(((x, y) for x, y in ((u, v), (u, w), (v, w)) if colineaires(fig.v(x), fig.v(y))), None)
    if paire:
        juste, fin = 2, f'${vec(paire[1])}={comb((rapport(fig.v(paire[0]), fig.v(paire[1])),), (paire[0],))}$ : {COLIN2}'
    elif det(a, b, c) == 0:
        juste, fin = 1, f'${vec(w)}={comb(resoudre(a, b, c), (u, v))}$ : ils sont ${COLORE % "coplanaires"}$, ils ne forment pas une base.'
    else:
        juste, fin = 0, f'${vec(u)}$ et ${vec(v)}$ dirigent un plan, et ${vec(w)}$ n\'est pas un vecteur de ce plan : ils ${COLORE % "forment une base"}$ de l\'espace.'
    return au_choix(fig.intro(f'vecteurs: {u}, {v}, {w}') + f'\n\nLes vecteurs ${vec(u)}$, ${vec(v)}$ et ${vec(w)}$ :', B15, juste, M15, [], [*egalites(fig, (u, v, w)), fin], H15)


COLIN2 = f'${COLORE % "deux vecteurs sont colinéaires"}$, ils ne forment pas une base.'
modele('O15a-figure', T15 % 1, 'Sur une figure.', 'TSPE-553', [
    base_espace(C, 'EH', 'BF', 'HG'), base_espace(C, 'AB', 'EH', 'EG'), base_espace(P, 'AF', 'BC', 'GD'), base_espace(C, 'AC', 'BD', 'BH'),
    base_espace(C, 'CH', 'CF', 'BD'), base_espace(P, 'AC', 'CG', 'HF')], [{}] * 6, level=2, delay=90)

N = [var(x, '2..5;±') for x in 'abcd']
RST = '$(\\vec{r},\\vec{s},\\vec{t})$ est une base de l\'espace. On pose :\n\n'


def pose(u, v, w):
    """Trois vecteurs donnés sur (r, s, t) ; une coordonnée None ne s'écrit pas."""
    def ecrire(x):
        t = ''
        for k, n in zip(x, 'rst'):
            if k is not None:
                t += (k if not t else k.replace('}}', ';+}}')) + '\\vec{' + n + '}'
        return t
    return RST + '\n\n'.join(f'$\\vec{{{n}}}={ecrire(x)}$' for n, x in zip('uvw', (u, v, w))) + '\n\nLes vecteurs $\\vec{u}$, $\\vec{v}$ et $\\vec{w}$ :'


A, B, C1, D = ('{{%s}}' % x for x in 'abcd')
modele('O15b-combinaisons-lineaires', T15 % 2, 'Vecteurs donnés par des combinaisons linéaires, sans système à résoudre.', 'TSPE-553', [
    au_choix(pose([A, B, None], [C1, D, None], [B, C1, A]), B15, 0, M15, N,
             ['$\\vec{u}$ et $\\vec{v}$ ne sont pas colinéaires ; ils s\'écrivent avec $\\vec{r}$ et $\\vec{s}$ seulement.', f'$\\vec{{w}}$ contient $\\vec{{t}}$ : il ne s\'écrit pas avec $\\vec{{u}}$ et $\\vec{{v}}$. Ils ${COLORE % "forment une base"}$ de l\'espace.'], H15, ['a*d - b*c != 0']),
    au_choix(pose([A, B, None], [C1, D, None], [e('a+2*c'), e('b+2*d'), None]), B15, 1, M15, N,
             ['Les trois vecteurs s\'écrivent avec $\\vec{r}$ et $\\vec{s}$ seulement, et aucun n\'est colinéaire à un autre.', f'Ce sont des vecteurs du plan dirigé par $\\vec{{r}}$ et $\\vec{{s}}$ : ils sont ${COLORE % "coplanaires"}$.'], H15, ['a*d - b*c != 0', 'abs(a+2*c) > 1', 'abs(b+2*d) > 1']),
    au_choix(pose([A, B, C1], [B, C1, D], [e('a+b'), e('b+c'), e('c+d')]), B15, 1, M15, N,
             ['On ajoute les coefficients : $\\vec{w}=\\vec{u}+\\vec{v}$.', f'$\\vec{{w}}$ s\'écrit avec $\\vec{{u}}$ et $\\vec{{v}}$ : ils sont ${COLORE % "coplanaires"}$.'], H15, ['a*c - b*b != 0', 'abs(a+b) > 1', 'abs(b+c) > 1', 'abs(c+d) > 1']),
    au_choix(pose([A, B, C1], [D, None, A], [e('k*a'), e('k*b'), e('k*c')]), B15, 2, M15, [*N, var('k', '2..3;±')],
             [f'Les trois coefficients de $\\vec{{w}}$ sont ceux de $\\vec{{u}}$ multipliés par ${{{{k}}}}$ : $\\vec{{w}}={{{{k}}}}\\vec{{u}}$.', COLIN2[0].upper() + COLIN2[1:]], H15)],
       [[{'a': '2', 'b': '-3', 'c': '4', 'd': '5'}, {'a': '-5', 'b': '2', 'c': '3', 'd': '-4'}], [{'a': '2', 'b': '-3', 'c': '4', 'd': '5'}, {'a': '-5', 'b': '2', 'c': '4', 'd': '-4'}],
        [{'a': '2', 'b': '3', 'c': '-5', 'd': '2'}, {'a': '-5', 'b': '2', 'c': '3', 'd': '4'}], [{'a': '2', 'b': '-3', 'c': '4', 'd': '5', 'k': '-2'}, {'a': '-5', 'b': '2', 'c': '3', 'd': '-4', 'k': '3'}]], level=2, delay=90)


# --- Objectifs 16 et 17 : coordonnées lues sur une figure ---------------------------------------------------------------------
def dans_base(v, b):
    d = det(*b)
    return tuple(F(x) / d for x in (det(v, b[1], b[2]), det(b[0], v, b[2]), det(b[0], b[1], v)))


def trajet_de(fig, p, q):
    """Le long des arêtes ; pour le centre d'une face : jusqu'au sommet le plus proche de cette face, puis la demi-diagonale."""
    face = next((sur for n, genre, sur in fig.points if n == q and genre == 'centre'), None)
    if not face:
        return fig.chemin(p, q)
    return [*min((fig.chemin(p, x) for x in face), key=len), q]


def lire(fig, base, xy, enonce, sortie, fin, avant=(), hint=''):
    """Trois coordonnées à écrire ; erreurs : signe, vecteur en trop, deux coordonnées échangées."""
    x = dans_base(fig.v(xy), [fig.v(b) for b in base])
    cases = []
    for i, (k, n) in enumerate(zip(x, base)):
        faux = [err('1', 'Vecteur en trop', f'${vec(n)}$ ne sert pas ici : cette coordonnée est $0$.')] if k == 0 else [err(rep(-k), 'Signe', f'Vérifie le sens du déplacement : compare-le à celui de ${vec(n)}$.')]
        autre = next((y for j, y in enumerate(x) if j != i and y not in (k, *(F(f['answer']) for f in faux))), None)
        if autre is not None:
            faux.append(err(rep(autre), 'Ordre des coordonnées', 'Les coordonnées suivent l\'ordre des vecteurs de la base.'))
        cases.append(case(rep(k), faux, acceptDecimal=True))
    pas = trajet_de(fig, *xy)
    trajet = [a + b for a, b in zip(pas, pas[1:])]
    lignes = [f'Relation de Chasles : ${vec(xy)}={"+".join(vec(t) for t in trajet)}$.'] if len(trajet) > 1 else []
    traduits = [(vec(t), fig.dec(fig.v(t)) if avant else comb(dans_base(fig.v(t), [fig.v(b) for b in base]), base)) for t in trajet]
    if len(trajet) > 1 and any(g != d for g, d in traduits):
        lignes.append(et([f'${g}={d}$' for g, d in traduits if g != d]) + '.')
    lignes += [*avant, f'Donc ${vec(xy)}={comb(x, base)}$.', fin % (COULEUR % triplet(*(('-' if k < 0 else '') + (str(abs(k)) if k.denominator == 1 else '\\dfrac{%d}{%d}' % (abs(k.numerator), k.denominator)) for k in x)))]
    return variation(enonce + '\n\n' + sortie, [], cases, lignes, hint)


T16 = 'Lire sur une figure les coordonnées d\'un vecteur dans une base : cas %d'


def nom_base(b):
    return '$(' + ',\\,'.join(vec(x) for x in b) + ')$'


def vecteur16(fig, base, xy, avant=()):
    return lire(fig, base, xy, fig.intro('marquer: ' + ', '.join(f'arete {b}' for b in base)) if not avant else fig.intro('vecteurs: ' + ', '.join(base)),
                f'Dans la base {nom_base(base)}, le vecteur ${vec(xy)}$ a pour coordonnées :\n\n$(?\\,;\\,?\\,;\\,?)$', f'Les coordonnées de ${vec(xy)}$ sont $%s$.', avant,
                'Écris ce vecteur en fonction des trois vecteurs de la base : ses coordonnées sont les coefficients, dans l\'ordre.')


modele('O16a-autre-sommet', T16 % 1, 'Base d\'arêtes qui part d\'un autre sommet que A.', 'TSPE-338', [
    vecteur16(C, ('BA', 'BC', 'BF'), 'AG'), vecteur16(P, ('GH', 'GF', 'GC'), 'AC'), vecteur16(C, ('DA', 'DC', 'DH'), 'HB'), vecteur16(C, ('EF', 'EH', 'EA'), 'BG'),
    vecteur16(P, ('CB', 'CD', 'CG'), 'EB'), vecteur16(C, ('FE', 'FG', 'FB'), 'DF')], [{}] * 6, level=2, delay=120)
AD_AC = f'${vec("AC")}={vec("AB")}+{vec("AD")}$, donc ${vec("AD")}={vec("AC")}-{vec("AB")}$.'
AB_AC = f'${vec("AC")}={vec("AB")}+{vec("AD")}$, donc ${vec("AB")}={vec("AC")}-{vec("AD")}$.'
AE_AF = f'${vec("AF")}={vec("AB")}+{vec("AE")}$, donc ${vec("AE")}={vec("AF")}-{vec("AB")}$.'
AD_AH = f'${vec("AH")}={vec("AD")}+{vec("AE")}$, donc ${vec("AD")}={vec("AH")}-{vec("AE")}$.'
AE_AG = f'${vec("AG")}={vec("AB")}+{vec("AD")}+{vec("AE")}$, donc ${vec("AE")}={vec("AG")}-{vec("AB")}-{vec("AD")}$.'
modele('O16b-avec-une-diagonale', T16 % 2, 'Base qui contient une diagonale.', 'TSPE-338', [
    vecteur16(C, ('AB', 'AC', 'AE'), 'AH', [AD_AC]), vecteur16(P, ('AC', 'AD', 'AE'), 'DF', [AB_AC]), vecteur16(C, ('AB', 'AD', 'AF'), 'BG', [AE_AF]), vecteur16(C, ('AB', 'AH', 'AE'), 'FD', [AD_AH]),
    vecteur16(C, ('AB', 'AD', 'AG'), 'AE', [AE_AG]), vecteur16(P, ('AB', 'AC', 'AE'), 'EC', [AD_AC])], [{}] * 6, level=3, delay=150)

T17 = 'Lire sur une figure les coordonnées d\'un point dans un repère : cas %d'


def point17(fig, o, base, m):
    return lire(fig, base, o + m, fig.intro('marquer: ' + ', '.join(f'arete {b}' for b in base)),
                f'Dans le repère $({o}\\,;\\,{",".join(vec(b) for b in base)})$, le point ${m}$ a pour coordonnées :\n\n${m}(?\\,;\\,?\\,;\\,?)$', f'Les coordonnées de ${m}$ sont $%s$.', (),
                f'Va de l\'origine ${o}$ au point ${m}$ en suivant les arêtes : relation de Chasles.')


modele('O17a-autre-origine', T17 % 1, 'Un sommet, dans un repère dont l\'origine n\'est pas A.', 'TSPE-332', [
    point17(C, 'B', ('BA', 'BC', 'BF'), 'H'), point17(P, 'G', ('GH', 'GF', 'GC'), 'E'), point17(C, 'D', ('DA', 'DC', 'DH'), 'F'), point17(C, 'E', ('EF', 'EH', 'EA'), 'C'),
    point17(P, 'C', ('CB', 'CD', 'CG'), 'E'), point17(C, 'F', ('FE', 'FG', 'FB'), 'C')], [{}] * 6, noeud=COORD, delay=90)
modele('O17b-milieu-ou-centre', T17 % 2, 'Le milieu d\'une arête ou le centre d\'une face.', 'TSPE-332', [
    point17(points(('I', 'milieu', 'FG')), 'A', ('AB', 'AD', 'AE'), 'I'), point17(points(('N', 'centre', 'EFGH')), 'A', ('AB', 'AD', 'AE'), 'N'), point17(points(('I', 'milieu', 'CG'), forme=PAVE), 'A', ('AB', 'AD', 'AE'), 'I'),
    point17(points(('N', 'centre', 'BCGF')), 'D', ('DA', 'DC', 'DH'), 'N'), point17(points(('I', 'milieu', 'EF')), 'B', ('BA', 'BC', 'BF'), 'I'), point17(points(('N', 'centre', 'CDHG')), 'A', ('AB', 'AD', 'AE'), 'N')], [{}] * 6, noeud=COORD, level=2, delay=120)

# --- Objectif 18 : coordonnées d'un vecteur ou d'une combinaison linéaire ---------------------------------------------------
T18 = 'Calculer les coordonnées d\'un vecteur ou d\'une combinaison linéaire : %s'
XYZ = 'xyz'
A3 = [var(f'a{x}', '1..6;±') for x in XYZ]
U3, V3 = [var(x, '1..5;±') for x in 'uvw'], [var(x, '1..5;±') for x in 'rst']
TROIS_CASES = '(?\\,;\\,?\\,;\\,?)'


def pt(nom, f):
    """Le point ou le vecteur ; `f(i)` : l'expression de la i-ième coordonnée."""
    return f'${nom}{triplet(*(e(f(i)) for i in range(3)))}$'


def cv(nom, f):
    return f'${nom}{col(*(e(f(i)) for i in range(3)))}$'


a_, u_, v_ = (lambda i: f'a{XYZ[i]}'), (lambda i: 'uvw'[i]), (lambda i: 'rst'[i])
b_ = lambda i: f'a{XYZ[i]}+{u_(i)}'
VAL_A = [{'ax': '1', 'ay': '-2', 'az': '3', 'u': '2', 'v': '1', 'w': '-4'}, {'ax': '-4', 'ay': '5', 'az': '-2', 'u': '-1', 'v': '3', 'w': '4'}]
VAL_UV = [{**x, **y} for x, y in zip(VAL_A, ({'r': '3', 's': '-2', 't': '1'}, {'r': '-5', 's': '4', 't': '2'}))]
NON_NUL = [f'{b_(i)} != 0' for i in range(3)]


def reponses(attendu, erreurs):
    """Une case par coordonnée ; `erreurs` : [(expression selon i, nom, message)]."""
    return [case(e(attendu(i)), [err(e(f(i)), nom, m) for f, nom, m in erreurs]) for i in range(3)]


SOMME = 'On soustrait les coordonnées, on ne les ajoute pas.'


def vecteur18(noms):
    x, y = noms
    k = 1 if noms == 'AB' else -1
    ligne = [f'{{{{eval:{b_(i) if k == 1 else a_(i)}}}}}-{{{{eval:{a_(i) if k == 1 else b_(i)};()}}}}' for i in range(3)]
    return variation(REPERE + f'les points {pt("A", a_)} et {pt("B", b_)}.\n\nLe vecteur ${vec(noms)}$ a pour coordonnées :\n\n${TROIS_CASES}$', [*A3, *U3],
                     reponses(lambda i: f'{k}*{u_(i)}', [(lambda i: f'{-k}*{u_(i)}', 'Sens du vecteur', f'On retranche les coordonnées de ${x}$ à celles de ${y}$, pas l\'inverse.'), (lambda i: f'2*{a_(i)}+{u_(i)}', 'Coordonnées ajoutées', SOMME)]),
                     [f'On retranche les coordonnées de ${x}$ à celles de ${y}$ : ${vec(noms)}{col(*ligne)}$.', f'Donc ${vec(noms)}{COULEUR % col(*(e(f"{k}*{u_(i)}") for i in range(3)))}$.'], f'Les coordonnées de ${y}$ moins celles de ${x}$.', NON_NUL)


modele('O18a-vecteur-ab', T18 % 'cas 1', 'Vecteur entre deux points.', 'TSPE-332', [vecteur18('AB'), vecteur18('BA')], [VAL_A, VAL_A], noeud=COORD, delay=60)


def comb18(p, q):
    ligne = [f'{p}\\times{{{{{u_(i)};()}}}}-{q}\\times{{{{{v_(i)};()}}}}' for i in range(3)]
    return variation(REPERE + f'les vecteurs {cv("\\vec{u}", u_)} et {cv("\\vec{v}", v_)}.\n\nLe vecteur ${p}\\vec{{u}}-{q}\\vec{{v}}$ a pour coordonnées :\n\n${TROIS_CASES}$', [*U3, *V3],
                     reponses(lambda i: f'{p}*{u_(i)}-{q}*{v_(i)}', [(lambda i: f'{p}*{u_(i)}+{q}*{v_(i)}', 'Signe moins oublié', 'Le second vecteur se retranche : attention aux signes.'), (lambda i: f'{p}*{u_(i)}-{v_(i)}', 'Coefficient oublié', 'Multiplie aussi chaque coordonnée du second vecteur.')]),
                     [f'On calcule coordonnée par coordonnée : ${col(*ligne)}$.', f'Le vecteur a pour coordonnées ${COULEUR % col(*(e(f"{p}*{u_(i)}-{q}*{v_(i)}") for i in range(3)))}$.'], 'Multiplie d\'abord chaque vecteur par son coefficient, puis soustrais.')


modele('O18b-combinaison', T18 % 'cas 2', 'Combinaison linéaire de deux vecteurs, avec un signe moins.', 'TSPE-332', [comb18(2, 3), comb18(3, 2), comb18(4, 3)],
       [[{k: x[k] for k in 'uvwrst'} for x in VAL_UV]] * 3, noeud=COORD, level=2, delay=90)


def guide18():
    f = lambda i: f'{u_(i)}-2*{v_(i)}'
    return variation(REPERE + f'les points {pt("A", a_)} et {pt("B", b_)}, et le vecteur {cv("\\vec{v}", v_)}.\n\nCoordonnées de ${vec("AB")}$ : ${TROIS_CASES}$\n\nCoordonnées de $2\\vec{{v}}$ : ${TROIS_CASES}$\n\nCoordonnées de ${vec("AB")}-2\\vec{{v}}$ : ${TROIS_CASES}$', [*A3, *U3, *V3],
                     [*reponses(u_, [(lambda i: f'-{u_(i)}', 'Sens du vecteur', 'On retranche les coordonnées de $A$ à celles de $B$, pas l\'inverse.')]), *reponses(lambda i: f'2*{v_(i)}', [(v_, 'Coefficient oublié', 'Multiplie chaque coordonnée par $2$.')]),
                      *reponses(f, [(lambda i: f'{u_(i)}+2*{v_(i)}', 'Signe moins oublié', 'Le second vecteur se retranche : attention aux signes.')])],
                     [f'${vec("AB")}{col(*(e(u_(i)) for i in range(3)))}$ et $2\\vec{{v}}{col(*(e("2*" + v_(i)) for i in range(3)))}$.', f'On soustrait : ${COULEUR % col(*(e(f(i)) for i in range(3)))}$.'], 'Une étape à la fois : le vecteur, le double, puis la différence des coordonnées.')


modele('O18e-coordonnees-guide', T18 % 'pas à pas', 'Guidé : le vecteur, le multiple, puis la combinaison.', 'TSPE-332', [guide18()], [VAL_UV], noeud=COORD, delay=150)

# --- Objectif 19 : coordonnées d'un point défini par une égalité de vecteurs ----------------------------------------------------
T19 = 'Calculer les coordonnées d\'un point défini par une égalité de vecteurs : cas %d'
c_ = lambda i: f'a{XYZ[i]}+{v_(i)}'
bc_ = lambda i: f'a{XYZ[i]}+{u_(i)}+{v_(i)}'


def reponse_point(nom, f):
    return f'${nom}{COULEUR % triplet(*(e(f(i)) for i in range(3)))}$'


def parallelogramme(cherche):
    """ABCD : AB = DC. On cherche D (A, B, C donnés, C = B + v) ou C (A, B, D donnés, D = A + v)."""
    if cherche == 'D':
        donnes, juste, faux, eg_ = f'{pt("A", a_)}, {pt("B", b_)} et {pt("C", bc_)}', c_, lambda i: f'a{XYZ[i]}+2*{u_(i)}+{v_(i)}', (f'{vec("AD")}={vec("BC")}', f'{vec("BC")}', 'A')
    else:
        donnes, juste, faux, eg_ = f'{pt("A", a_)}, {pt("B", b_)} et {pt("D", c_)}', bc_, lambda i: f'a{XYZ[i]}-{u_(i)}+{v_(i)}', (f'{vec("BC")}={vec("AD")}', f'{vec("AD")}', 'B')
    return variation(REPERE + f'les points {donnes}.\n\nLe quadrilatère $ABCD$ est un parallélogramme quand ${cherche}$ a pour coordonnées :\n\n${cherche}{TROIS_CASES}$', [*A3, *U3, *V3],
                     reponses(juste, [(faux, 'Ordre des sommets', 'Vérifie l\'ordre des sommets : fais le tour du quadrilatère.')]),
                     [f'$ABCD$ est un parallélogramme : ${eg_[0]}$.', f'${eg_[1]}{col(*(e(v_(i)) for i in range(3)))}$ : on ajoute ces coordonnées à celles de ${eg_[2]}$.', f'Donc {reponse_point(cherche, juste)}.'], 'Fais un schéma, puis écris deux côtés opposés comme des vecteurs égaux.')


VAL_L = [VAL_UV, VAL_UV]
modele('O19a-parallelogramme', T19 % 1, 'Sommet d\'un parallélogramme.', 'TSPE-332', [parallelogramme('D'), parallelogramme('C')], VAL_L, noeud=COORD, level=2, delay=120)


def point19(p, q):
    f = lambda i: f'{p}*{u_(i)}+({q})*{v_(i)}'
    m = lambda i: f'a{XYZ[i]}+{f(i)}'
    droite = f'{p}{vec("AB")}' + (f'+{q}' if q > 0 else str(q)) + vec('AC')
    return variation(REPERE + f'les points {pt("A", a_)}, {pt("B", b_)} et {pt("C", c_)}.\n\nLe point $M$ vérifie ${vec("AM")}={droite}$. Il a pour coordonnées :\n\n$M{TROIS_CASES}$', [*A3, *U3, *V3],
                     reponses(m, [(f, 'Coordonnées du vecteur', 'Ce sont les coordonnées du vecteur qui va de $A$ à $M$ : il reste à ajouter celles de $A$.')]),
                     [f'${vec("AB")}{col(*(e(u_(i)) for i in range(3)))}$ et ${vec("AC")}{col(*(e(v_(i)) for i in range(3)))}$.', f'Donc ${vec("AM")}{col(*(e(f(i)) for i in range(3)))}$.', f'On ajoute les coordonnées de $A$ : {reponse_point("M", m)}.'], 'Calcule les coordonnées de $\\overrightarrow{AM}$, puis ajoute celles de $A$.')


modele('O19b-combinaison', T19 % 2, 'AM égal à une combinaison linéaire de AB et AC.', 'TSPE-332', [point19(2, 3), point19(2, -3), point19(3, -2)], [VAL_UV] * 3, noeud=COORD, level=2, delay=150)


def extremite(phrase, x, y):
    b = lambda i: f'a{XYZ[i]}+2*{u_(i)}'
    return variation(REPERE + f'les points {pt(x, a_)} et {pt("I", b_)}.\n\n{phrase} Il a pour coordonnées :\n\n${y}{TROIS_CASES}$', [*A3, *U3],
                     reponses(b, [(lambda i: f'a{XYZ[i]}-{u_(i)}', 'Points échangés', f'Vérifie : $I$ est au milieu, entre ${x}$ et ${y}$.')]),
                     [f'$I$ est le milieu de $[{x}{y}]$ : ${vec("I" + y)}={vec(x + "I")}$, avec ${vec(x + "I")}{col(*(e(u_(i)) for i in range(3)))}$.', f'On ajoute ces coordonnées à celles de $I$ : {reponse_point(y, b)}.'], f'Écris l\'égalité de vecteurs qui dit que $I$ est le milieu de $[{x}{y}]$.')


modele('O19c-extremite', T19 % 3, 'Extrémité d\'un segment dont on connaît le milieu.', 'TSPE-332', [extremite('$I$ est le milieu du segment $[AB]$. On cherche le point $B$.', 'A', 'B'), extremite('Le point $D$ est le symétrique de $C$ par rapport à $I$.', 'C', 'D')],
       [VAL_A, VAL_A], noeud=COORD, level=2, delay=90)
