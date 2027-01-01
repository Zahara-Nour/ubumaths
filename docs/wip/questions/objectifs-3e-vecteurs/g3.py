"""Écrit les 10 modèles neufs du groupe « Ajouter des vecteurs » (objectifs 11 à 15).

Usage : python3 docs/wip/questions/objectifs-3e-vecteurs/g3.py scripts/questions/3e-objectifs-vecteurs-somme
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], SOMME)
P, CH = '3-026', '3-027'
SOM = 'Repère gradué de 1 en 1, de −6 à 6 ; '
AB = [var('a', '1..3;±'), var('b', '1..3;±')]
UV = [*AB, var('c', '-3..3'), var('d', '-3..3')]
A = [var('xa', '-4..4'), var('ya', '-4..4')]
# u en haut à gauche, v en haut à droite, A en bas
HAUT = [var('xa', '-3..3'), var('ya', '-4..-1'), *UV, var('px', 'eval:-4-floor(a/2)'), var('py', 'eval:3-floor(b/2)'), var('rx', 'eval:3-floor(c/2)'), var('ry', 'eval:3-floor(d/2)')]
LIB = ['abs(a*d-b*c) >= 4', 'c*d != 0']
CHAUT = LIB + dedans('px+a', 'py+b', 'rx+c', 'ry+d', 'xa+a', 'ya+b', 'xa+a+c', 'ya+b+d')
PA, PB, PC = pt('A', 'xa', 'ya'), pt('B', 'xa+a', 'ya+b'), pt('C', 'xa+c', 'ya+d')
PP, PQ, PR, PS = pt('P', 'px', 'py'), pt('Q', 'px+a', 'py+b'), pt('R', 'rx', 'ry'), pt('S', 'rx+c', 'ry+d')
JL = {'a': 2, 'b': 1, 'c': 1, 'd': -3, 'xa': 0, 'ya': -1}
JM = {'a': 3, 'b': 1, 'c': 1, 'd': 3, 'xa': -2, 'ya': -1}


def pas(x, y):
    return (f'{{{{eval:abs({x})}}}} carreau{{{{if:abs({x})>1|x|}}}} vers la {{{{if:{x}>0|droite|gauche}}}} et {{{{eval:abs({y})}}}} vers le {{{{if:{y}>0|haut|bas}}}}')


DEUX = [f'Premier déplacement, à partir de $A$ : {pas("a", "b")}.', f'Second déplacement, à partir du point obtenu : {pas("c", "d")}.']


# --- Objectif 11 : deux translations à la suite -------------------------------------------------------------
def arrivee(u, w, vecteurs):
    return variation(f'On applique au point $A$ la translation de vecteur ${u}$, puis la translation de vecteur ${w}$. Place le point d\'arrivée $N$.\n\n'
                     + repere([PA, PP, PQ, PR, PS], f'placer: N=({E("xa+a+c")} ; {E("ya+b+d")})', SOM + 'le point A, la flèche de P à Q et la flèche de R à S.', vecteurs),
                     HAUT, [], DEUX + [f'On arrive au point $N({E("xa+a+c")}\\,;\\,{E("ya+b+d")})$.'],
                     'Fais le premier déplacement à partir de $A$, puis le second à partir du point où tu es arrivé.', CHAUT)


modele('O11a-deux-translations-quadrillage', 'Trouver l\'image d\'un point par deux translations à la suite : cas 1', 'Un point à placer sur un quadrillage.', P,
       [arrivee(v('u'), v('v'), 'u = PQ, v = RS'), arrivee(v('PQ'), v('RS'), 'PQ, RS')], [JL] * 2, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, JL, '3;-3', {'Erreur : premier déplacement seul': '2;0', 'Erreur : second déplacement seul': '1;-4', 'Erreur : second déplacement à l\'envers': '1;3'})])


def trajet(depart, u, w, fin, faux):
    d = (NOEUDS[depart][0] + ecart(u)[0], NOEUDS[depart][1] + ecart(u)[1])
    nom = {q: c for c, q in NOEUDS.items()}
    un, arr = nom[d], nom[d[0] + ecart(w)[0], d[1] + ecart(w)[1]]
    assert arr == fin and len({fin, *(f[0] for f in faux)}) == 4, (arr, fin)
    return qcm(PAREIL + reseau() + f'\n\nOn applique au point ${depart}$ la translation de vecteur ${v(u)}$, puis la translation de vecteur ${v(w)}$. Sur quel point arrive-t-on ?',
               [f'le point ${p}$' for p in [fin, *(f[0] for f in faux)]], 0, {i + 1: f[1:] for i, f in enumerate(faux)}, RES,
               [f'La translation de vecteur ${v(u)}$ transforme ${depart}$ en ${un}$.', f'La translation de vecteur ${v(w)}$ transforme ensuite ${un}$ en ${arr}$.'],
               f'Cherche une flèche égale à la première qui part de ${depart}$.', melanger=True)


S1 = ('Premier déplacement seul', 'Tu as oublié la seconde translation.')
S2 = ('Second déplacement seul', 'Tu as oublié la première translation.')
SX = ('Flèche suivie sur place', 'C\'est l\'extrémité de la seconde flèche : fais ce déplacement à partir du point où tu es arrivé.')
SI = ('Sens contraire', 'Regarde l\'ordre des lettres de chaque vecteur : un des déplacements est fait à l\'envers.')
modele('O11b-deux-translations-reseau', 'Trouver l\'image d\'un point par deux translations à la suite : cas 2', 'Dans un réseau de parallélogrammes.', P,
       [trajet('A', 'DE', 'CF', 'E', [('B', *S1), ('D', *S2), ('F', *SX)]), trajet('G', 'AB', 'IF', 'E', [('H', *S1), ('D', *S2), ('F', *SX)]),
        trajet('F', 'BA', 'DG', 'H', [('E', *S1), ('I', *S2), ('G', *SX)]), trajet('C', 'EH', 'IH', 'E', [('F', *S1), ('B', *S2), ('H', *SX)])],
       [*JRES, {'m': 0, 'n': 2}], delay=60)

# --- Objectif 12 : tracer la somme --------------------------------------------------------------------------
EXT = f'L\'extrémité de la flèche est au point de coordonnées $({E("xa+a+c")}\\,;\\,{E("ya+b+d")})$.'


def tracer(u, w, combi, points, vecteurs, variables, conditions, etapes, hint, desc):
    return variation(f'Trace le vecteur ${u}+{w}$ à partir du point $A$ : place l\'extrémité de la flèche.\n\n' + repere(points, f'tracer: vecteur {combi} depuis A', SOM + desc, vecteurs),
                     variables, [], etapes + [EXT], hint, conditions)


BOUT = LIB + dedans('xa+a', 'ya+b', 'xa+a+c', 'ya+b+d')
DB = 'On met les deux flèches bout à bout : la somme va de l\'origine de la première à l\'extrémité de la seconde.'
HB = 'Suis la première flèche, puis la seconde : d\'où es-tu parti, où es-tu arrivé ?'
PBC = pt('C', 'xa+a+c', 'ya+b+d')
modele('O12a-somme-bout-a-bout', 'Tracer la somme de deux vecteurs : cas 1', 'La seconde flèche part de l\'extrémité de la première.', P,
       [tracer(v('u'), v('v'), 'u + v', [PA, PB, PBC], 'u = AB, v = BC', A + UV, BOUT, [DB], HB, 'les flèches u (de A à B) et v (de B à C).'),
        tracer(v('AB'), v('BC'), 'AB + BC', [PA, PB, PBC], 'AB, BC', A + UV, BOUT, [DB], HB, 'les flèches de A à B et de B à C.')], [JM] * 2, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, JM, '-2;-1/2;3', {'Erreur : première flèche seule': '-2;-1/1;0', 'Erreur : différence': '-2;-1/0;-3', 'Erreur : seconde flèche seule': '-2;-1/-1;2'})])
HA = [x for x in HAUT if x['name'] not in ('px', 'py')]
HC = 'Fais le déplacement de la première flèche à partir de $A$ ; de là, fais celui de la seconde.'
modele('O12b-somme-deux-endroits', 'Tracer la somme de deux vecteurs : cas 2', 'Vecteurs dessinés à deux endroits.', P,
       [tracer(v('u'), v('v'), 'u + v', [PA, PP, PQ, PR, PS], 'u = PQ, v = RS', HAUT, CHAUT, DEUX, HC, 'le point A, les flèches u (de P à Q) et v (de R à S).'),
        tracer(v('AB'), v('RS'), 'AB + RS', [PA, PB, PR, PS], 'AB, RS', HA, LIB + dedans('rx+c', 'ry+d', 'xa+a', 'ya+b', 'xa+a+c', 'ya+b+d') + ['ya+b < 1', 'ya+b+d < 1'], DEUX, HC,
               'la flèche de A à B et la flèche de R à S.')], [JL] * 2, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, JL, '0;-1/3;-3', {'Erreur : différence': '0;-1/1;3', 'Erreur : première flèche seule': '0;-1/2;0', 'Erreur : seconde flèche seule': '0;-1/1;-4'})])
COIN = LIB + dedans('xa+a', 'ya+b', 'xa+c', 'ya+d', 'xa+a+c', 'ya+b+d')
DP = 'Les deux flèches partent de $A$ : leur somme est la diagonale du parallélogramme qui part de $A$.'
HP = 'Les deux flèches ont la même origine : complète le parallélogramme. Quelle diagonale part de $A$ ?'
modele('O12c-somme-meme-origine', 'Tracer la somme de deux vecteurs : cas 3', 'Vecteurs de même origine.', P,
       [tracer(v('u'), v('v'), 'u + v', [PA, PB, PC], 'u = AB, v = AC', A + UV, COIN, [DP], HP, 'les flèches u (de A à B) et v (de A à C).'),
        tracer(v('AB'), v('AC'), 'AB + AC', [PA, PB, PC], 'AB, AC', A + UV, COIN, [DP], HP, 'les flèches de A à B et de A à C.')], [JM] * 2, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, JM, '-2;-1/2;3', {'Erreur : différence': '-2;-1/0;-3', 'Erreur : première flèche seule': '-2;-1/1;0', 'Erreur : milieu de la diagonale': '-2;-1/0;1'})])

# --- Objectif 13 : vecteur égal à une somme -----------------------------------------------------------------
CONT = ('Sens contraire', 'Regarde l\'ordre des lettres : ce vecteur va dans le sens contraire.')
SEUL = ('Un seul des deux vecteurs', 'Ce vecteur est égal à un seul des deux vecteurs de la somme.')
DIAG = ('Autre diagonale', 'C\'est l\'autre diagonale du parallélogramme : ce vecteur n\'a pas la bonne direction.')


def somme(x, y, justes, faux, etapes, hint):
    cible = (ecart(x)[0] + ecart(y)[0], ecart(x)[1] + ecart(y)[1])
    return dans_reseau(f'Coche **tous** les vecteurs qui sont égaux à la somme ${v(x)}+{v(y)}$', cible, justes, faux,
                       etapes + ['Les vecteurs égaux à cette somme sont ' + ' et '.join(f'${v(j)}$' for j in justes) + '.'], hint)


def bout(x, y, justes, faux):
    assert x[1] == y[0]
    return somme(x, y, justes, faux, [f'Les deux vecteurs sont bout à bout : on va de ${x[0]}$ à ${x[1]}$, puis de ${y[0]}$ à ${y[1]}$. La somme est ${v(x[0] + y[1])}$.'],
                 'Suis les deux flèches à la suite : d\'où pars-tu, où arrives-tu ?')


modele('O13a-somme-figure-bout-a-bout', 'Trouver sur une figure un vecteur égal à une somme : cas 1', 'Vecteurs bout à bout, dans un réseau de parallélogrammes.', P,
       [bout('AB', 'BE', ['AE', 'DH'], [('EA', *CONT), ('EH', *SEUL), ('BD', *DIAG)]), bout('DE', 'EB', ['DB', 'HF'], [('BD', *CONT), ('EF', *SEUL), ('AE', *DIAG)]),
        bout('IH', 'HE', ['IE', 'FB'], [('BF', *CONT), ('FC', *SEUL), ('HF', *DIAG)])], JRES, delay=60)


def remplace(x, y, egal, resultat, justes, faux):
    assert ecart(egal) == ecart(y) and egal[0] == x[1] and resultat == x[0] + egal[1]
    return somme(x, y, justes, faux, [f'On remplace ${v(y)}$ par un vecteur égal qui part de ${x[1]}$ : c\'est ${v(egal)}$.',
                                      f'On va de ${x[0]}$ à ${x[1]}$, puis de ${egal[0]}$ à ${egal[1]}$ : la somme est ${v(resultat)}$.'],
                 f'Les deux flèches ne sont pas bout à bout. Cherche une flèche égale à ${v(y)}$ qui part de ${x[1]}$.')


modele('O13b-somme-figure-vecteur-a-remplacer', 'Trouver sur une figure un vecteur égal à une somme : cas 2', 'Un des deux vecteurs est à remplacer par un vecteur égal.', P,
       [remplace('AB', 'AD', 'BE', 'AE', ['AE', 'BF'], [('IE', *CONT), ('EH', *SEUL), ('DB', *DIAG)]), remplace('EH', 'ED', 'HG', 'EG', ['EG', 'CE'], [('EC', *CONT), ('IH', *SEUL), ('HD', *DIAG)]),
        remplace('BE', 'GH', 'EF', 'BF', ['AE', 'DH'], [('EA', *CONT), ('EF', *SEUL), ('BD', *DIAG)])], JRES, delay=60)

# --- Objectif 14 : relation de Chasles ----------------------------------------------------------------------
L, V, J = alphabet('ABCD', 'MNPQ', 'EFGH')
NON = 'la relation de Chasles ne permet pas de simplifier'
ZERO = ('Nombre 0', 'Une somme de vecteurs est un vecteur : il faut une flèche au-dessus du zéro.')


def chasles(mots, options, juste, erreurs, etapes, hint):
    return qcm('$$' + '+'.join(V(m) for m in mots) + '$$', options, juste, erreurs, [J], etapes, hint, melanger=True)


HN = 'Suis le trajet : d\'où part-il, où arrive-t-il ?'
NUL = ['$\\vec{0}$', '$0$']
ARR = ('Un vecteur oublié', 'Tu t\'es arrêté trop tôt : il reste un vecteur à ajouter.')
FINN = 'On revient au point de départ : la somme est le vecteur nul, $\\vec{0}$'
modele('O14a-chasles-vecteur-nul', 'Simplifier une somme de vecteurs : retour au départ', 'La somme est le vecteur nul.', CH,
       [chasles(['AB', 'BA'], NUL + [f'${V("AB")}$', NON], 0, {1: ZERO, 2: ('Premier vecteur seul', 'Après le premier déplacement, on revient sur ses pas : où arrive-t-on ?'),
                                                              3: ('Simplification refusée', 'Le second vecteur part de l\'extrémité du premier : la relation de Chasles s\'applique.')},
                [f'On va de ${L("A")}$ à ${L("B")}$, puis de ${L("B")}$ à ${L("A")}$.', FINN], HN),
        chasles(['AB', 'BC', 'CA'], NUL + [f'${V("AC")}$', f'${V("CA")}$'], 0, {1: ZERO, 2: ARR, 3: ('Dernier vecteur seul', 'C\'est le dernier vecteur seul : il en reste deux à compter.')},
                [f'${V("AB")}+{V("BC")}={V("AC")}$', f'${V("AC")}+{V("CA")}={V("AA")}$', FINN], HN),
        chasles(['BC', 'AB', 'CA'], NUL + [f'${V("AC")}$', NON], 0, {1: ZERO, 2: ARR, 3: ('Ordre non changé', 'Remets d\'abord les vecteurs dans l\'ordre : chaque extrémité doit être l\'origine du suivant.')},
                [f'On change l\'ordre : ${V("AB")}+{V("BC")}+{V("CA")}$', FINN], 'Remets les vecteurs dans l\'ordre, puis suis le trajet.')],
       [{'j': 0}, {'j': 1}, {'j': 2}], consigne='Simplifie.', delay=45)

PAS = 'On ne peut pas mettre ces vecteurs bout à bout : même en changeant l\'ordre, l\'extrémité de l\'un n\'est jamais l\'origine de l\'autre.'
HO = 'Pour utiliser la relation de Chasles, l\'extrémité d\'un vecteur doit être l\'origine de l\'autre. Tu peux changer l\'ordre.'
modele('O14b-chasles-impossible', 'Simplifier une somme de vecteurs, si c\'est possible', 'La relation de Chasles s\'applique, ou non.', CH,
       [chasles(['AB', 'AC'], [NON, f'${V("BC")}$', f'${V("CB")}$', '$\\vec{0}$'], 0,
                {1: ('Lettre commune supprimée', 'Les deux vecteurs ont la même origine : ils ne sont pas bout à bout.'), 2: ('Lettre commune supprimée', 'Les deux vecteurs ont la même origine : ils ne sont pas bout à bout.'),
                 3: ('Vecteur nul', 'Ces deux vecteurs ne sont pas opposés : ils ne se compensent pas.')}, [PAS], HO),
        chasles(['AB', 'CB'], [NON, f'${V("AC")}$', f'${V("CA")}$', '$\\vec{0}$'], 0,
                {1: ('Lettres échangées', 'Regarde le sens du second vecteur : il arrive à l\'extrémité du premier, il n\'en part pas.'), 2: ('Lettre commune supprimée', 'Les deux vecteurs ont la même extrémité : ils ne sont pas bout à bout.'),
                 3: ('Vecteur nul', 'Ces deux vecteurs ne sont pas opposés : ils ne se compensent pas.')}, [PAS], HO),
        chasles(['AB', 'CA'], [f'${V("CB")}$', f'${V("BC")}$', NON, '$\\vec{0}$'], 0,
                {1: ('Sens contraire', 'Change l\'ordre des vecteurs, puis regarde où le trajet commence et où il finit.'), 2: ('Ordre non changé', 'Change l\'ordre des vecteurs : le second peut passer devant le premier.'),
                 3: ('Vecteur nul', 'Ces deux vecteurs ne sont pas opposés : ils ne se compensent pas.')},
                [f'On change l\'ordre : ${V("CA")}+{V("AB")}$', f'On va de ${L("C")}$ à ${L("A")}$, puis de ${L("A")}$ à ${L("B")}$ : la somme est ${V("CB")}$.'], HO),
        chasles(['AB', 'CD'], [NON, f'${V("AD")}$', f'${V("BC")}$', f'${V("AC")}$'], 0,
                {1: ('Premier et dernier points', 'Il manque le trajet entre les deux vecteurs : le second ne part pas de l\'extrémité du premier.'),
                 2: ('Lettres du milieu', 'Ces deux vecteurs n\'ont aucune lettre commune : ils ne sont pas bout à bout.'), 3: ('Lettres au hasard', 'Ces deux vecteurs n\'ont aucune lettre commune : ils ne sont pas bout à bout.')},
                [PAS], HO)],
       [{'j': 0}, {'j': 1}, {'j': 2}, {'j': 0}], consigne='Simplifie.', delay=45)

# --- Objectif 15 : décomposer -------------------------------------------------------------------------------
L, V, J = alphabet('ACMN', 'EGKP', 'RTBD')


def decompose(cible, justes, faux, etapes):
    def s(mots):
        return '$' + '+'.join(V(m) for m in mots) + '$'
    return cocher(f'Coche **toutes** les sommes qui sont égales au vecteur ${V(cible)}$', [s(x) for x in justes] + [s(f[0]) for f in faux], list(range(len(justes))),
                  {len(justes) + i: f[1] for i, f in enumerate(faux)}, [J], etapes + ['Les sommes justes sont ' + ' et '.join(s(x) for x in justes) + '.'],
                  f'Le trajet doit partir de ${L(cible[0])}$ et arriver en ${L(cible[1])}$. Tu peux changer l\'ordre des vecteurs d\'une somme.')


LIEN = ('Vecteurs pas bout à bout', 'Ces vecteurs ne sont pas bout à bout : l\'extrémité de l\'un doit être l\'origine du suivant.')
TROU = ('Une étape manque', 'Il manque une étape : le trajet s\'interrompt entre deux points.')
ENV = ('Sens contraire', 'Le trajet est fait à l\'envers : regarde le point de départ et le point d\'arrivée.')
modele('O15a-decomposer', 'Compléter une égalité avec la relation de Chasles', 'Toutes les sommes égales à un vecteur donné.', CH,
       [decompose('AC', [('AM', 'MC'), ('NC', 'AN')], [(('AM', 'CM'), LIEN), (('MA', 'MC'), LIEN), (('CM', 'MA'), ENV)],
                  [f'De ${L("A")}$ à ${L("C")}$, on peut passer par ${L("M")}$ ou par ${L("N")}$ : chaque vecteur part de l\'extrémité du précédent.']),
        decompose('AC', [('AM', 'MN', 'NC'), ('MC', 'AM')], [(('AM', 'NC'), TROU), (('CN', 'NA'), ENV), (('AN', 'CN'), LIEN)],
                  [f'De ${L("A")}$ à ${L("C")}$, on peut passer par ${L("M")}$, ou par ${L("M")}$ puis par ${L("N")}$.']),
        decompose('MN', [('MA', 'AN'), ('CN', 'MC')], [(('AM', 'AN'), LIEN), (('NA', 'AM'), ENV), (('MA', 'CN'), TROU)],
                  [f'De ${L("M")}$ à ${L("N")}$, on peut passer par ${L("A")}$ ou par ${L("C")}$ : chaque vecteur part de l\'extrémité du précédent.'])],
       [{'j': 0}, {'j': 1}, {'j': 2}], delay=60)
