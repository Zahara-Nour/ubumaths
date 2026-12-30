"""Écrit les 11 modèles neufs du groupe « Variations et tableau de variations » (objectifs 1 à 6).

Usage : python3 docs/wip/questions/objectifs-2de-variations/g1.py scripts/questions/2de-objectifs-variations-tableau
"""
import sys

from socle import *  # noqa: F403

modele = groupe2(sys.argv[1], VAR)
SUR3, SUR4 = ', définie sur $' + joli('a', 'c') + '$.', ', définie sur $' + joli('a', 'd') + '$.'
J3 = {'a': -4, 'g': 3, 'h': 4, 'q': 1, 'u': 3, 'w': 4}
J4 = {'a': -5, 'g': 3, 'h': 3, 'l': 2, 'q': 1, 'u': 2, 'w': 4, 'z': 3}
BORNES = '(Écris les bornes comprises.)'

# --- Objectif 1 : où f est croissante, décroissante ------------------------------------------------------------------
H1 = 'Suis la courbe de gauche à droite : où monte-t-elle, où descend-elle ? Lis les abscisses où elle change de sens.'
ORD = 'Tu as lu des ordonnées : un intervalle où $f$ est croissante se lit sur l\'axe des abscisses.'
ORDD = 'Tu as lu des ordonnées : un intervalle où $f$ est décroissante se lit sur l\'axe des abscisses.'
DESC = 'Sur cet intervalle, la courbe descend : $f$ y est décroissante.'
MONT = 'Sur cet intervalle, la courbe monte : $f$ y est croissante.'


def sens3(s):
    monte, descend = (('a', 'b'), ('b', 'c')) if s > 0 else (('b', 'c'), ('a', 'b'))
    ym, yd = (('p', 'q'), ('r', 'q')) if s > 0 else (('q', 'r'), ('q', 'p'))
    return variation(LA + SUR3 + '\n\n' + trace(ABC, PQR) + '\n\n$f$ est croissante sur $?$ et décroissante sur $?$. ' + BORNES, X3 + images(s, 3),
                     [ens(intervalle(*monte), [err(intervalle(*descend), 'Croissante et décroissante échangées', DESC), err(intervalle(*ym), 'Ordonnées lues', ORD)]),
                      ens(intervalle(*descend), [err(intervalle(*monte), 'Croissante et décroissante échangées', MONT), err(intervalle(*yd), 'Ordonnées lues', ORDD)])],
                     ['La courbe %s jusqu\'à l\'abscisse ${{b}}$, puis elle %s.' % (('monte', 'descend') if s > 0 else ('descend', 'monte')),
                      f'$f$ est croissante sur ${joli(*monte)}$ et décroissante sur ${joli(*descend)}$.'], H1,
                     ['abs(a-p)+abs(b-q) != 0', 'abs(b-q)+abs(c-r) != 0'])


def sens4(s):
    seul, deux, autre = ('décroissante', 'croissante', MONT) if s > 0 else ('croissante', 'décroissante', DESC)
    entier = 'Tout l\'intervalle pris'
    return variation(LA + SUR4 + '\n\n' + trace(ABCD, PQRT) + f'\n\n$f$ est {seul} sur $?$. De gauche à droite, $f$ est {deux} sur $?$ et sur $?$. {BORNES}', X4 + images(s, 4),
                     [ens(intervalle('b', 'c'), [err(intervalle('a', 'b'), 'Mauvais sens', autre), err(intervalle(*(('r', 'q') if s > 0 else ('q', 'r'))), 'Ordonnées lues', ORDD if s > 0 else ORD)]),
                      ens(intervalle('a', 'b'), [err(intervalle('a', 'd'), entier, 'La courbe change de sens dans cet intervalle : arrête-toi au premier changement.')]),
                      ens(intervalle('c', 'd'), [err(intervalle('b', 'd'), 'Changement de sens oublié', 'La courbe change encore de sens dans cet intervalle.')])],
                     ['La courbe change de sens aux abscisses ${{b}}$ et ${{c}}$.', f'$f$ est {deux} sur ${joli("a", "b")}$ et sur ${joli("c", "d")}$, et {seul} sur ${joli("b", "c")}$.'], H1,
                     ['abs(b-%s)+abs(c-%s) != 0' % (('r', 'q') if s > 0 else ('q', 'r'))])


modele('O1a-sens-courbe', 'Lire où une fonction est croissante sur sa courbe : cas 1', 'Un changement de sens.', '2-345', [sens3(1), sens3(-1)], [J3, J3], delay=45)
modele('O1b-sens-courbe', 'Lire où une fonction est croissante sur sa courbe : cas 2', 'Deux changements de sens.', '2-345', [sens4(1), sens4(-1)], [J4, J4], delay=60)

# --- Objectif 2 : dresser le tableau ------------------------------------------------------------------------------------
H2 = 'Repère d\'abord les abscisses où la courbe change de sens, puis lis l\'ordonnée de chaque point du tableau.'
XY = 'Tu as lu l\'ordonnée du point : sur la ligne de $x$, on écrit son abscisse.'
YX = 'Tu as lu l\'abscisse du point : sur la ligne de $f(x)$, on écrit son ordonnée.'


def dresser(s, n):
    xs, ys, sur = (ABC, PQR, SUR3) if n == 3 else (ABCD, PQRT, SUR4)
    ex = {i: [err(v(ys[i]), 'Ordonnée au lieu de l\'abscisse', XY)] for i in range(1, n - 1)}
    ey = {i: [err(v(xs[i]), 'Abscisse au lieu de l\'ordonnée', YX)] for i in range(n)}
    chgt = 'à l\'abscisse ${{b}}$' if n == 3 else 'aux abscisses ${{b}}$ et ${{c}}$'
    lus = ', '.join(f'$f({v(x)})={v(y)}$' for x, y in zip(xs, ys))
    return variation(LA + sur + '\n\n' + trace(xs, ys) + '\n\nComplète le tableau de variations de $f$.\n\n' + tableau(xs, ys, s, True), (X3 if n == 3 else X4) + images(s, n),
                     cellules(xs, ys, s, ex, ey), [f'La courbe change de sens {chgt}.', f'On lit : {lus}.', tableau(xs, ys, s)], H2, [f'{x} != {y}' for x, y in zip(xs, ys)])


modele('O2a-dresser-tableau', 'Dresser un tableau de variations avec la courbe : cas 1', 'Un changement de sens, tout à remplir.', '2-349', [dresser(1, 3), dresser(-1, 3)], [J3, J3], delay=90, level=2)
modele('O2b-dresser-tableau', 'Dresser un tableau de variations avec la courbe : cas 2', 'Deux changements de sens, tout à remplir.', '2-349', [dresser(1, 4), dresser(-1, 4)], [J4, J4], delay=120, level=2)

# --- Objectif 3 : lire un tableau ----------------------------------------------------------------------------------------
H3 = 'Les intervalles se lisent sur la ligne de $x$ ; les images se lisent sur la ligne de $f(x)$.'
IMX = 'Ces bornes sont des images : un intervalle se lit sur la ligne de $x$.'
ECH = 'C\'est l\'inverse : sur la ligne de $x$, on lit le nombre de départ ; sur la ligne de $f(x)$, son image.'
CR, DE = 'croissante', 'décroissante'


def phrases(s, n, vraies, fausses, corrige):
    xs, ys = (ABC, PQR) if n == 3 else (ABCD, PQRT)
    return cocher('Voici le tableau de variations d\'une fonction $f$.\n\n' + tableau(xs, ys, s) + '\n\nCoche les phrases vraies.', vraies + [f[0] for f in fausses], [f[1:] for f in fausses],
                  (X3 if n == 3 else X4) + images(s, n), corrige, H3, [f'{x} != {y}' for x, y in zip(xs, ys)])


def su(sens, a, b):
    return f'$f$ est {sens} sur ${joli(a, b)}$.'


modele('O3a-phrases-tableau', 'Cocher les phrases vraies avec un tableau de variations', 'Ensemble de définition, sens de variation, images.', '2-473', [
    phrases(1, 4, [f'$f$ est définie sur ${joli("a", "d")}$.', su(DE, 'b', 'c')],
            [(su(CR, 'p', 'q'), 'Images prises pour des abscisses', IMX), ('L\'image de ${{q}}$ par $f$ est ${{b}}$.', 'Image et antécédent échangés', ECH), (su(CR, 'a', 'c'), 'Changement de sens oublié', 'La flèche change de sens dans cet intervalle.')],
            [f'La ligne de $x$ va de ${{{{a}}}}$ à ${{{{d}}}}$ : $f$ est définie sur ${joli("a", "d")}$.', f'La flèche descend entre ${{{{b}}}}$ et ${{{{c}}}}$ : $f$ est décroissante sur ${joli("b", "c")}$.']),
    phrases(-1, 4, ['L\'image de ${{c}}$ par $f$ est ${{r}}$.', su(CR, 'b', 'c')],
            [(f'$f$ est définie sur ${joli("q", "r")}$.', 'Images prises pour des abscisses', IMX), (su(CR, 'c', 'd'), 'Mauvais sens', 'Sur cet intervalle, la flèche descend.'), ('L\'image de ${{q}}$ par $f$ est ${{b}}$.', 'Image et antécédent échangés', ECH)],
            ['Sous ${{c}}$, on lit ${{r}}$ : $f({{c}})={{r}}$.', f'La flèche monte entre ${{{{b}}}}$ et ${{{{c}}}}$ : $f$ est croissante sur ${joli("b", "c")}$.']),
    phrases(1, 3, ['$f({{b}})={{q}}$', su(DE, 'b', 'c')],
            [('$f({{q}})={{b}}$', 'Image et antécédent échangés', ECH), (su(DE, 'r', 'q'), 'Images prises pour des abscisses', IMX), (su(CR, 'a', 'c'), 'Changement de sens oublié', 'La flèche change de sens dans cet intervalle.')],
            ['Sous ${{b}}$, on lit ${{q}}$ : $f({{b}})={{q}}$.', f'La flèche descend entre ${{{{b}}}}$ et ${{{{c}}}}$ : $f$ est décroissante sur ${joli("b", "c")}$.'])],
       [J4, J4, J3], delay=60)

# --- Objectif 4 : reconnaître la courbe -------------------------------------------------------------------------------------
H4 = 'Regarde d\'abord le sens des flèches, puis les abscisses où il change, puis les images.'


def reconnaitre(s, n):
    xs, ys = (ABC, PQR) if n == 3 else (ABCD, PQRT)
    liste = ','.join(ys)
    renverse = [f'max({liste})+min({liste})-({y})' for y in ys]
    decale = [xs[0], 'b-2'] + xs[2:]
    faux_y = [ys[0], 'q-1' if s > 0 else 'q+1'] + ys[2:]
    cadre = fenetre(xs, ys)
    dessins = [trace(x, y, 'petite', cadre, nom=False, description=d) for x, y, d in
               [(xs, ys, 'Première courbe.'), (xs, renverse, 'Deuxième courbe.'), (decale, ys, 'Troisième courbe.'), (xs, faux_y, 'Quatrième courbe.')]]
    va = ('monte jusqu\'à l\'abscisse ${{b}}$, puis descend' if s > 0 else 'descend jusqu\'à l\'abscisse ${{b}}$, puis monte') + ('' if n == 3 else (' jusqu\'à l\'abscisse ${{c}}$, puis ' + ('remonte' if s > 0 else 'redescend')))
    return variation('Voici le tableau de variations d\'une fonction $f$.\n\n' + tableau(xs, ys, s) + '\n\nQuelle courbe peut représenter $f$ ?\n\n' + blocs(dessins), (X3 if n == 3 else X4) + images(s, n, '3..4', '-1..1'),
                     [case('0', [err('1', 'Sens inversé', 'Cette courbe monte quand la flèche descend.'), err('2', 'Mauvaise abscisse', 'Cette courbe ne change pas de sens à la bonne abscisse : lis la ligne de $x$.'),
                                 err('3', 'Mauvaise image', 'Le sens est bon, mais une image est fausse : compare les ordonnées à la ligne de $f(x)$.')])],
                     [f'La courbe {va}. Elle passe par les points ' + ', '.join(f'$({v(x)}\\,;{v(y)})$' for x, y in zip(xs, ys)) + '.', trace(xs, ys)], H4)


modele('O4a-reconnaitre-courbe', 'Reconnaître la courbe d\'un tableau de variations', 'Une courbe à choisir parmi quatre.', '2-349', [reconnaitre(s, n) for n in (3, 4) for s in (1, -1)],
       [{**J3, 'u': 3}, {**J3, 'u': 3}, {**J4, 'u': 3}, {**J4, 'u': 3}], delay=60)

# --- Objectif 5 : comparer deux images ------------------------------------------------------------------------------------------
H5 = 'Les deux nombres sont-ils dans un même intervalle où $f$ garde le même sens ? Sinon, encadre chaque image.'
INF, SUP, RIEN = '$f({{m}})<f({{n}})$', '$f({{m}})>f({{n}})$', 'On ne peut pas savoir avec ce tableau.'
W4 = [var('a', '-10..-8'), var('b', 'eval:a+5'), var('c', 'eval:b+5'), var('d', 'eval:c+5')]
ENC = 'Encadre chaque image avec les valeurs du tableau, puis compare les deux encadrements.'


def comparer(s, juste, variables, etapes, faux, conditions=None):
    noms = {0: 'Inégalité à l\'envers', 1: 'Inégalité à l\'envers', 2: 'Conclusion refusée'} if juste != 2 else {0: 'Conclusion hâtive', 1: 'Conclusion hâtive'}
    return qcm('Voici le tableau de variations d\'une fonction $f$.\n\n' + tableau(ABCD, PQRT, s) + '\n\nQue peut-on dire de $f({{m}})$ et $f({{n}})$ ?', [INF, SUP, RIEN], juste,
               {i: (noms[i], m) for i, m in faux.items()}, variables, etapes, H5, conditions)


def meme(s, i):
    g, d = ABCD[i], ABCD[i + 1]
    monte = (i % 2 == 0) == (s > 0)
    mot, ordre = ('croissante', 'garde l\'ordre') if monte else ('décroissante', 'change l\'ordre')
    vs = W4 + images(s, 4) + [var('k', '1..2'), var('j', '3..4'), var('m', f'eval:{g}+k'), var('n', f'eval:{g}+j')]
    return comparer(s, 0 if monte else 1, vs, [f'${{{{m}}}}$ et ${{{{n}}}}$ sont dans ${joli(g, d)}$, où $f$ est {mot}.', f'Une fonction {mot} {ordre} : ${{{{m}}}}<{{{{n}}}}$, donc ' + (INF if monte else SUP) + '.'],
                    {1 if monte else 0: f'Sur cet intervalle, la flèche {"monte" if monte else "descend"} : une fonction {mot} {ordre}.', 2: 'Les deux nombres sont dans un même intervalle où $f$ garde le même sens : on peut conclure.'})


JM = {'a': -9, 'q': 1, 'u': 3, 'w': 4, 'z': 2, 'k': 1, 'j': 3}
modele('O5a-comparer-images', 'Comparer deux images avec un tableau de variations : cas 1', 'Un même intervalle.', '2-345', [meme(1, 1), meme(-1, 1), meme(1, 2), meme(-1, 0)], [JM] * 4, delay=45)


def deux(s, juste, bornes, i, conclusion, conseil):
    """m dans le premier morceau, n dans le morceau i ; `bornes` : plages de p, q, r, t pour s = 1, opposées sinon."""
    vs = W4 + [x for nom, plage in zip(PQRT, bornes) for x in ([var(nom, plage)] if s > 0 else [var(nom + '0', plage), var(nom, f'eval:-{nom}0')])]
    vs += [var('k', '1..4'), var('j', '1..4'), var('m', 'eval:a+k'), var('n', f'eval:{ABCD[i]}+j')]
    bas_m, haut_m = ('p', 'q') if s > 0 else ('q', 'p')
    bas_n, haut_n = (PQRT[i], PQRT[i + 1]) if ((i % 2 == 0) == (s > 0)) else (PQRT[i + 1], PQRT[i])
    pas = [f'${{{{m}}}}$ est dans ${joli("a", "b")}$ : ${v(bas_m)}<f({{{{m}}}})<{v(haut_m)}$.', f'${{{{n}}}}$ est dans ${joli(ABCD[i], ABCD[i + 1])}$ : ${v(bas_n)}<f({{{{n}}}})<{v(haut_n)}$.', conclusion]
    return comparer(s, juste, vs, pas, conseil)


SEP = {2: 'Les deux encadrements ne se chevauchent pas : on peut conclure.'}
B5 = ['3..4', '6..8', '-5..-3', '0..2']
C5 = ['0..1', '6..8', '-5..-3', '3..5']
JB, JB0 = {'a': -9, 'p': 3, 'q': 7, 'r': -4, 't': 1, 'k': 2, 'j': 3}, {'a': -9, 'p0': 3, 'q0': 7, 'r0': -4, 't0': 1, 'k': 2, 'j': 3}
modele('O5b-comparer-images', 'Comparer deux images avec un tableau de variations : cas 2', 'Deux intervalles, on peut conclure.', '2-345',
       [deux(1, 1, B5, 2, 'Toutes les valeurs du premier encadrement sont plus grandes : ' + SUP + '.', {0: ENC, **SEP}),
        deux(-1, 0, B5, 2, 'Toutes les valeurs du premier encadrement sont plus petites : ' + INF + '.', {1: ENC, **SEP})], [JB, JB0], delay=75, level=2)
CHE = 'Les deux encadrements se chevauchent : l\'une ou l\'autre image peut être la plus grande. On ne peut pas savoir.'
FC = {0: 'Les deux nombres ne sont pas dans un même intervalle où $f$ garde le même sens : compare les encadrements.', 1: 'Les deux nombres ne sont pas dans un même intervalle où $f$ garde le même sens : compare les encadrements.'}
JC, JC0 = {**JB, 'p': 0, 't': 4}, {**JB0, 'p0': 0, 't0': 4}
modele('O5c-comparer-images', 'Comparer deux images avec un tableau de variations : cas 3', 'On ne peut pas savoir.', '2-345',
       [deux(s, 2, C5, i, CHE, FC) for i in (2, 1) for s in (1, -1)], [JC, JC0] * 2, delay=75, level=2)

# --- Objectif 6 : avec la calculatrice --------------------------------------------------------------------------------------------
H6 = 'Trace la courbe avec ta calculatrice, en réglant la fenêtre sur cet intervalle, ou affiche un tableau de valeurs avec un petit pas.'
CALC = 'La fonction $f$ est définie sur $' + '%s' + '$ par $f(x)=%s$.\n\nUtilise ta calculatrice.\n\n'
MIL = 'Affiche un tableau de valeurs : sur cet intervalle, $f(x)$ %s quand $x$ augmente.'
TOUT = 'La courbe change de sens dans cet intervalle : cherche l\'abscisse exacte du changement.'


def calc3(expr, s, vs, etape, conditions=None):
    monte, descend = (('a', 'b'), ('b', 'c')) if s > 0 else (('b', 'c'), ('a', 'b'))
    return variation(CALC % (joli('a', 'c'), expr) + f'$f$ semble croissante sur $?$ et décroissante sur $?$. {BORNES}', vs,
                     [ens(intervalle(*monte), [err(intervalle(*descend), 'Croissante et décroissante échangées', MIL % 'diminue'), err(intervalle('a', 'c'), 'Tout l\'intervalle', TOUT)]),
                      ens(intervalle(*descend), [err(intervalle(*monte), 'Croissante et décroissante échangées', MIL % 'augmente'), err(intervalle('a', 'c'), 'Tout l\'intervalle', TOUT)])],
                     [etape, f'$f$ semble croissante sur ${joli(*monte)}$ et décroissante sur ${joli(*descend)}$.'], H6, conditions)


VB = [var('b', '-4..4!0'), var('a', 'eval:b-g'), var('c', 'eval:b+h')]
VP = [var('g', '3..5'), var('h', '3..5')] + VB + [var('k', '-6..6!0')]
LIT = 'Sur la courbe ou dans le tableau de valeurs, $f(x)$ %s jusqu\'à $x={{b}}$, puis %s.'
modele('O6a-calculatrice', 'Trouver les variations avec la calculatrice : cas 1', 'Un changement de sens.', '2-351', [
    calc3('x^2{{eval:-2*b;+}}x{{k;+}}', -1, VP, LIT % ('diminue', 'augmente'), ['g != h']),
    calc3('-2x^2{{eval:4*b;+}}x{{k;+}}', 1, VP, LIT % ('augmente', 'diminue'), ['g != h']),
    calc3('x+\\dfrac{ {{eval:b^2}} }{x}', -1, [var('b', '2..5'), var('a', '1|1'), var('c', '8..12')], LIT % ('diminue', 'augmente'), ['c != b*b'])],
       [{'b': 2, 'g': 3, 'h': 4, 'k': 1}, {'b': -1, 'g': 3, 'h': 4, 'k': 2}, {'b': 3, 'a': 1, 'c': 10}], delay=120, level=2)


def calc4(s):
    seul, deux_ = ('décroissante', 'croissante') if s > 0 else ('croissante', 'décroissante')
    sg = '' if s > 0 else '-'
    expr = f'{sg}x^3' + '{{eval:%s3*(b+c)/2;+}}x^2{{eval:%s3*b*c;+}}x{{k;+}}' % (('-', '') if s > 0 else ('', '-'))
    return variation(CALC % (joli('a', 'd'), expr) + f'$f$ semble {seul} sur $?$. De gauche à droite, $f$ semble {deux_} sur $?$ et sur $?$. {BORNES}',
                     [var('b', '-4..1!0'), var('l', '2|4'), var('c', 'eval:b+l'), var('g', '1..3'), var('h', '1..3'), var('a', 'eval:b-g'), var('d', 'eval:c+h'), var('k', '-5..5!0')],
                     [ens(intervalle('b', 'c'), [err(intervalle('a', 'd'), 'Tout l\'intervalle', TOUT), err(intervalle('a', 'b'), 'Mauvais sens', MIL % ('augmente' if s > 0 else 'diminue'))]),
                      ens(intervalle('a', 'b'), [err(intervalle('a', 'd'), 'Tout l\'intervalle', TOUT), err(intervalle('b', 'c'), 'Mauvais sens', MIL % ('diminue' if s > 0 else 'augmente'))]),
                      ens(intervalle('c', 'd'), [err(intervalle('b', 'd'), 'Changement de sens oublié', TOUT)])],
                     ['Sur la courbe ou dans le tableau de valeurs, $f(x)$ change de sens deux fois : en $x={{b}}$ et en $x={{c}}$.', f'$f$ semble {deux_} sur ${joli("a", "b")}$ et sur ${joli("c", "d")}$, et {seul} sur ${joli("b", "c")}$.'], H6,
                     ['b+c != 0', 'c != 0'])


modele('O6b-calculatrice', 'Trouver les variations avec la calculatrice : cas 2', 'Deux changements de sens.', '2-351', [calc4(1), calc4(-1)], [{'b': -1, 'l': 4, 'g': 2, 'h': 3, 'k': 2}] * 2, delay=150, level=2)
