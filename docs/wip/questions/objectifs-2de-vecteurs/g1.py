"""Écrit les 15 modèles neufs du groupe « Vecteurs sur une figure » (objectifs 1 à 6).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g1.py scripts/questions/2de-objectifs-vecteurs-figure
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EGAL, N)


def gestes(vi, jeu, juste, fausses):
    """Specs d'un geste (point à placer, flèche à tracer) : `fausses` = {description: réponse}."""
    return [spec('juste', vi, juste, 'correct', jeu)] + [spec(d, vi, r, 'incorrect', jeu) for d, r in fausses.items()]


AB = [var('a', '1..3;±'), var('b', '1..3;±')]

# --- Objectif 1 : vecteurs égaux ---------------------------------------------------------------------------
H1 = 'Deux vecteurs égaux ont la même direction, le même sens et la même longueur. Compte les carreaux.'
CASES = [(9, 9), (15, 9), (3, 3), (9, 3), (15, 3)]
NOMS = ['v', 'w', 's', 't', 'z']
FAUX = {'opp': ('-a', '-b', 'Vecteur opposé', 'Regarde les pointes : cette flèche va dans le sens contraire.'),
        'mir': ('a', '-b', 'Autre direction', 'Cette flèche a la même longueur, mais pas la même direction.'),
        'ech': ('b', 'a', 'Carreaux échangés', 'Tu as échangé les carreaux horizontaux et les carreaux verticaux.')}


def fleches_egales(ordre):
    corps, justes, erreurs = [centree('a', 'b', 3, 9, 'u')], [], {}
    for i, genre in enumerate(ordre):
        dx, dy, *e = FAUX.get(genre, ('a', 'b'))
        corps.append(centree(dx, dy, *CASES[i], NOMS[i]))
        if e:
            erreurs[i] = tuple(e)
        else:
            justes.append(i)
    noms = ' et '.join(f'${v(NOMS[i])}$' for i in justes)
    return cocher('Coche **tous** les vecteurs qui sont égaux à $\\vec{u}$.\n\n'
                  + figure('0 ; 18 ; 0 ; 12', '\n'.join(corps), 'Quadrillage ; six flèches nommées u, v, w, s, t et z.'),
                  [f'${v(n)}$' for n in NOMS], justes, erreurs, AB,
                  ['De son origine à son extrémité, $\\vec{u}$ avance de ${{a}}$ horizontalement et de ${{b}}$ verticalement.',
                   f'Seuls {noms} font le même déplacement : ce sont les vecteurs égaux à $\\vec{{u}}$.'], H1, ['abs(a) != abs(b)'])


modele('O1a-vecteurs-egaux-fleches', 'Reconnaître des vecteurs égaux sur une figure : cas 1', 'Des flèches sur un quadrillage.', '2-287',
       [fleches_egales(o) for o in [('=', 'opp', '=', 'mir', 'ech'), ('mir', '=', 'opp', 'ech', '='), ('ech', '=', 'mir', '=', 'opp')]],
       [{'a': 3, 'b': 1}, {'a': -2, 'b': 1}, {'a': 1, 'b': -3}], delay=60)

# Réseau : A B C en bas, D E F au milieu, G H I en haut ; AB = (4 ; m), AD = (n ; 3).
NOEUDS = {c: (i % 3, i // 3) for i, c in enumerate('ABCDEFGHI')}
RES = [var('m', '-1..1'), var('n', '-1..2')]


def reseau():
    corps = [f'{c} = point({{{{eval:3+4*{i}+n*{j}}}}}, {{{{eval:3+m*{i}+3*{j}}}}}, etiquette="{"bas" if j == 0 else "haut"}-droite")' for c, (i, j) in NOEUDS.items()]
    corps += ['polygone(A, C, I, G)', 'segment(D, F)', 'segment(B, H)']
    return figure('0 ; 17 ; 0 ; 13', '\n'.join(corps), 'Quatre parallélogrammes identiques : A, B, C en bas, D, E, F au milieu, G, H, I en haut.', grille=False)


def noms_egaux(cible, justes, faux):
    options = justes + [f[0] for f in faux]
    return cocher('Les quatre petits parallélogrammes sont identiques.\n\n' + reseau() + f'\n\nCoche **tous** les vecteurs qui sont égaux à ${v(cible)}$.',
                  [f'${v(o)}$' for o in options], list(range(len(justes))),
                  {len(justes) + i: f[1:] for i, f in enumerate(faux)}, RES,
                  [f'On cherche les vecteurs qui font le même déplacement que ${v(cible)}$ : même direction, même sens, même longueur.',
                   'Ce sont ' + ' et '.join(f'${v(j)}$' for j in justes) + '.'],
                  'Fais glisser la flèche sans la tourner, et regarde l\'ordre des lettres : la première est l\'origine.')


SENS = 'Regarde l\'ordre des lettres : ce vecteur va dans le sens contraire.'
LONG = 'Même direction et même sens, mais ce vecteur est deux fois plus long.'
DIRE = 'Ce vecteur n\'a pas la même direction.'
modele('O1b-vecteurs-egaux-parallelogrammes', 'Reconnaître des vecteurs égaux sur une figure : cas 2', 'Dans un réseau de parallélogrammes.', '2-287',
       [noms_egaux('AB', ['EF', 'GH'], [('ED', 'Sens contraire', SENS), ('AC', 'Deux fois trop long', LONG), ('AD', 'Autre direction', DIRE)]),
        noms_egaux('AE', ['BF', 'DH'], [('IE', 'Sens contraire', SENS), ('AI', 'Deux fois trop long', LONG), ('BD', 'Autre diagonale', DIRE)]),
        noms_egaux('HE', ['EB', 'FC'], [('AD', 'Sens contraire', SENS), ('GA', 'Deux fois trop long', LONG), ('HG', 'Autre direction', DIRE)])],
       [{'m': 0, 'n': 1}, {'m': 1, 'n': 2}, {'m': -1, 'n': 1}], delay=60)

# --- Objectif 2 : placer un point ---------------------------------------------------------------------------
TROIS = [var('xa', '-4..4'), var('ya', '-4..4'), *AB, var('xc', '-4..4'), var('yc', '-4..4')]
NONALIGNES = ['a*(yc-ya)-b*(xc-xa) != 0', 'abs(a) != abs(b)']
REP = 'Repère gradué de 1 en 1, de −6 à 6 ; les points A, B et C.'


def placer(egalite, x, y, dep, etape, hint):
    return variation(f'Place le point $D$ tel que ${egalite}$.\n\n'
                     + repere([pt('A', 'xa', 'ya'), pt('B', 'xa+a', 'ya+b'), pt('C', 'xc', 'yc')], f'placer: D=({{{{eval:{x}}}}} ; {{{{eval:{y}}}}})', REP),
                     TROIS, [], [dep, etape + f' : $D({{{{eval:{x}}}}}\\,;\\,{{{{eval:{y}}}}})$.'], hint,
                     NONALIGNES + dedans('xa+a', 'ya+b', x, y))


DEP = 'De $A$ à $B$, on avance de ${{a}}$ horizontalement et de ${{b}}$ verticalement.'
DEPBC = 'De $B$ à $C$, on avance de ${{eval:xc-xa-a}}$ horizontalement et de ${{eval:yc-ya-b}}$ verticalement.'
J2 = {'xa': -3, 'ya': 1, 'a': 2, 'b': 1, 'xc': 1, 'yc': -2}
modele('O2a-placer-extremite', 'Placer un point défini par une égalité de vecteurs : cas 1', 'Le point cherché est l\'extrémité.', '2-288',
       [placer('\\overrightarrow{CD}=\\overrightarrow{AB}', 'xc+a', 'yc+b', DEP, 'On fait le même déplacement à partir de $C$', 'Compte les carreaux de $A$ à $B$, puis fais le même déplacement en partant de $C$.'),
        placer('\\overrightarrow{AD}=\\overrightarrow{BC}', 'xc-a', 'yc-b', DEPBC, 'On fait le même déplacement à partir de $A$', 'Compte les carreaux de $B$ à $C$, puis fais le même déplacement en partant de $A$.')],
       [J2] * 2, delay=60,
       en_plus=gestes(0, J2, '3;-1', {'Erreur : sens contraire': '-1;-3', 'Erreur : carreaux échangés': '2;0', 'Erreur : point B': '-1;2'})
       + gestes(1, J2, '-1;-3', {'Erreur : sens contraire': '-5;5', 'Erreur : CD = AB': '3;-1'}))
modele('O2b-placer-origine', 'Placer un point défini par une égalité de vecteurs : cas 2', 'Le point cherché est l\'origine.', '2-288',
       [placer('\\overrightarrow{DC}=\\overrightarrow{AB}', 'xc-a', 'yc-b', DEP, 'Ce déplacement doit arriver en $C$ : on le fait à l\'envers à partir de $C$', 'Ici, $D$ est l\'origine du vecteur : le déplacement part de $D$ et arrive en $C$.'),
        placer('\\overrightarrow{DA}=\\overrightarrow{BC}', '2*xa+a-xc', '2*ya+b-yc', DEPBC, 'Ce déplacement doit arriver en $A$ : on le fait à l\'envers à partir de $A$', 'Ici, $D$ est l\'origine du vecteur : le déplacement part de $D$ et arrive en $A$.')],
       [J2] * 2, delay=60,
       en_plus=gestes(0, J2, '-1;-3', {'Erreur : CD = AB': '3;-1', 'Erreur : carreaux échangés': '0;-4'})
       + gestes(1, J2, '-5;5', {'Erreur : AD = BC': '-1;-3', 'Erreur : point C': '1;-2'}))

# --- Objectif 3 : somme -------------------------------------------------------------------------------------
UV = [*AB, var('c', '-3..3'), var('d', '-3..3')]
A = [var('xa', '-4..4'), var('ya', '-4..4')]
PQ = [var('px', '-5..5'), var('py', '-5..5')]
HAUT = [var('xa', '-3..3'), var('ya', '-4..-1'), *UV, var('px', 'eval:-4-floor(a/2)'), var('py', 'eval:3-floor(b/2)'),
        var('rx', 'eval:3-floor(c/2)'), var('ry', 'eval:3-floor(d/2)')]
LIB = ['abs(a*d-b*c) >= 4', 'c*d != 0']
TRACE = 'Trace le représentant d\'origine $A$ du vecteur ${}$ : place son extrémité.'


def tracer(debut, combinaison, tex, points, vecteurs, variables, ex, ey, etapes, hint, conditions, desc):
    return variation(debut + TRACE.format(tex) + '\n\n' + repere(points, f'tracer: vecteur {combinaison} depuis A', desc, vecteurs),
                     variables, [], etapes + [f'L\'extrémité est le point de coordonnées $({{{{eval:{ex}}}}}\\,;\\,{{{{eval:{ey}}}}})$.'], hint,
                     conditions + dedans(ex, ey))


PA, PB, PC = pt('A', 'xa', 'ya'), pt('B', 'xa+a', 'ya+b'), pt('C', 'xa+c', 'ya+d')
PP, PQ_, PR, PS = pt('P', 'px', 'py'), pt('Q', 'px+a', 'py+b'), pt('R', 'rx', 'ry'), pt('S', 'rx+c', 'ry+d')
SOM = 'Repère gradué de 1 en 1, de −6 à 6 ; '
PARA = 'Les deux vecteurs partent de $A$ : leur somme est la diagonale, issue de $A$, du parallélogramme qu\'ils forment.'
HPARA = 'Les deux vecteurs ont la même origine : complète le parallélogramme.'
CHA = 'On met les deux vecteurs bout à bout à partir de $A$ : d\'abord $\\vec{u}$, puis $\\vec{v}$.'
HCHA = 'Pars de $A$, fais le déplacement de $\\vec{u}$, puis, de là, celui de $\\vec{v}$.'
J3 = {'a': 3, 'b': 1, 'c': 1, 'd': 3, 'xa': -2, 'ya': -1}
# u en haut à gauche, v en haut à droite, A en bas
J3L = {'a': 2, 'b': 1, 'c': 1, 'd': -3, 'xa': 0, 'ya': -1}
modele('O3a-somme-meme-origine', 'Construire la somme de deux vecteurs : cas 1', 'Vecteurs de même origine.', '2-297',
       [tracer('', 'u + v', '\\vec{u}+\\vec{v}', [PA, PB, PC], 'u = AB, v = AC', A + UV, 'xa+a+c', 'ya+b+d', [PARA], HPARA,
               LIB + dedans('xa+a', 'ya+b', 'xa+c', 'ya+d'), SOM + 'les flèches u (de A à B) et v (de A à C).'),
        tracer('', 'AB + AC', '\\overrightarrow{AB}+\\overrightarrow{AC}', [PA, PB, PC], 'AB, AC', A + UV, 'xa+a+c', 'ya+b+d', [PARA], HPARA,
               LIB + dedans('xa+a', 'ya+b', 'xa+c', 'ya+d'), SOM + 'les flèches de A à B et de A à C.')],
       [J3] * 2, noeud=SOMME, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, J3, '-2;-1/2;3', {'Erreur : différence': '-2;-1/0;-3', 'Erreur : un seul vecteur': '-2;-1/1;0', 'Erreur : milieu': '-2;-1/0;1'})])
modele('O3b-somme-deux-endroits', 'Construire la somme de deux vecteurs : cas 2', 'Vecteurs dessinés à deux endroits.', '2-297',
       [tracer('', 'u + v', '\\vec{u}+\\vec{v}', [PA, PP, PQ_, PR, PS], 'u = PQ, v = RS', HAUT, 'xa+a+c', 'ya+b+d', [CHA], HCHA,
               LIB + dedans('px+a', 'py+b', 'rx+c', 'ry+d', 'xa+a', 'ya+b'), SOM + 'le point A, les flèches u (de P à Q) et v (de R à S).')],
       [J3L], noeud=SOMME, delay=60,
       en_plus=gestes(0, J3L, '0;-1/3;-3', {'Erreur : différence': '0;-1/1;3', 'Erreur : u seul': '0;-1/2;0', 'Erreur : v seul': '0;-1/1;-4'}))
DIFF = 'Enlever $\\vec{v}$, c\'est ajouter son opposé : on part de $A$, on suit $\\vec{u}$, puis $\\vec{v}$ à l\'envers.'
HDIFF = '$\\vec{u}-\\vec{v}=\\vec{u}+(-\\vec{v})$ : fais le déplacement de $\\vec{u}$, puis celui de $\\vec{v}$ à l\'envers.'
modele('O3c-difference', 'Construire la différence de deux vecteurs', 'u − v, vecteurs de même origine ou non.', '2-297',
       [tracer('', 'u - v', '\\vec{u}-\\vec{v}', [PA, PB, PC], 'u = AB, v = AC', A + UV, 'xa+a-c', 'ya+b-d', [DIFF], HDIFF,
               LIB + dedans('xa+a', 'ya+b', 'xa+c', 'ya+d'), SOM + 'les flèches u (de A à B) et v (de A à C).'),
        tracer('', 'u - v', '\\vec{u}-\\vec{v}', [PA, PP, PQ_, PR, PS], 'u = PQ, v = RS', HAUT, 'xa+a-c', 'ya+b-d', [DIFF], HDIFF,
               LIB + dedans('px+a', 'py+b', 'rx+c', 'ry+d', 'xa+a', 'ya+b'), SOM + 'le point A, les flèches u (de P à Q) et v (de R à S).')],
       [J3, J3L], noeud=SOMME, delay=60,
       en_plus=gestes(0, J3, '-2;-1/0;-3', {'Erreur : somme': '-2;-1/2;3', 'Erreur : v − u': '-2;-1/-4;1'})
       + gestes(1, J3L, '0;-1/1;3', {'Erreur : somme': '0;-1/3;-3', 'Erreur : v − u': '0;-1/-1;-5'}))

# --- Objectif 4 : produit par un nombre ---------------------------------------------------------------------
# Tout est placé par construction : flèche u à gauche, A et la réponse à droite ; g = 1 ou −1 échange le haut et le bas.
J4 = {'a': 2, 'b': 1, 'g': 1}


def multiple(k, tex, phrase, hint):
    variables = [var('a', '-3..3'), var('b', '-3..3'), var('g', '1|-1'), var('px', 'eval:-4-floor(a/2)'), var('py', 'eval:3*g-floor(b/2)'),
                 var('xa', f'eval:2-floor(({k})*a/2)'), var('ya', f'eval:-2*g-floor(({k})*b/2)')]
    return tracer('', f'{k}u', tex, [PA, PP, PQ_], 'u = PQ', variables, f'xa+({k})*a', f'ya+({k})*b',
                  ['$\\vec{u}$ avance de ${{a}}$ horizontalement et de ${{b}}$ verticalement.', phrase], hint,
                  ['abs(a)+abs(b) >= 2', 'abs(a) != abs(b)'] + dedans('px', 'py', 'px+a', 'py+b', 'xa', 'ya'), SOM + 'le point A et la flèche u (de P à Q).')


modele('O4a-multiple-positif', 'Construire le produit d\'un vecteur par un nombre : cas 1', 'Nombre entier positif.', '2-289',
       [multiple('2', '2\\vec{u}', 'On fait deux fois ce déplacement à partir de $A$.', '$2\\vec{u}=\\vec{u}+\\vec{u}$ : fais deux fois le déplacement de $\\vec{u}$.'),
        multiple('3', '3\\vec{u}', 'On fait trois fois ce déplacement à partir de $A$.', '$3\\vec{u}=\\vec{u}+\\vec{u}+\\vec{u}$ : fais trois fois le déplacement de $\\vec{u}$.')],
       [J4] * 2, noeud=PRODUIT, delay=45,
       en_plus=gestes(0, J4, '0;-3/4;-1', {'Erreur : une seule fois': '0;-3/2;-2', 'Erreur : sens contraire': '0;-3/-4;-5', 'Erreur : un seul déplacement doublé': '0;-3/4;-2'})
       + gestes(1, J4, '-1;-3/5;0', {'Erreur : deux fois': '-1;-3/3;-1', 'Erreur : on ajoute 3': '-1;-3/4;1'}))
OPP = 'Le nombre est négatif : on fait ce déplacement '
HNEG = 'Le signe « − » change le sens de la flèche ; sa direction reste la même.'
modele('O4b-multiple-negatif', 'Construire le produit d\'un vecteur par un nombre : cas 2', 'Nombre entier négatif.', '2-289',
       [multiple('-1', '-\\vec{u}', OPP + 'dans le sens contraire, à partir de $A$.', HNEG),
        multiple('-2', '-2\\vec{u}', OPP + 'deux fois, dans le sens contraire, à partir de $A$.', HNEG),
        multiple('-3', '-3\\vec{u}', OPP + 'trois fois, dans le sens contraire, à partir de $A$.', HNEG)],
       [J4] * 3, noeud=PRODUIT, delay=45,
       en_plus=gestes(0, J4, '3;-1/1;-2', {'Erreur : sens': '3;-1/5;0'})
       + gestes(1, J4, '4;-1/0;-3', {'Erreur : un seul signe changé': '4;-1/0;1', 'Erreur : une seule fois': '4;-1/2;-2'})
       + gestes(2, J4, '5;0/-1;-3', {'Erreur : deux fois': '5;0/1;-2'}))


def fraction(q, p, ps, hint):
    x, y = 'xa+p*a', 'ya+p*b'
    k = '\\dfrac{ {{p}} }{ %d }' % q if p > 0 else '-\\dfrac{ {{eval:-p}} }{ %d }' % q
    mots = {2: 'deux', 3: 'trois'}[q]
    return variation(f'Place le point $M$ défini par l\'égalité $\\overrightarrow{{AM}}={k}\\overrightarrow{{AB}}$.\n\n'
                     + repere([PA, pt('B', f'xa+{q}*a', f'ya+{q}*b')], f'placer: M=({{{{eval:{x}}}}} ; {{{{eval:{y}}}}})', SOM + 'les points A et B.', f'AB'),
                     A + [var('a', '-3..3'), var('b', '-3..3'), var('p', ps)], [],
                     [f'On partage le segment $[AB]$ en {mots} parts égales : une part avance de ${{{{a}}}}$ horizontalement et de ${{{{b}}}}$ verticalement.',
                      ('On prend ${{p}}$ part{{if:p>1|s|}} à partir de $A$, dans le sens de $\\overrightarrow{AB}$' if p > 0
                       else 'On prend ${{eval:-p}}$ part{{if:p<-1|s|}} à partir de $A$, dans le sens contraire de $\\overrightarrow{AB}$')
                      + f' : $M({{{{eval:{x}}}}}\\,;\\,{{{{eval:{y}}}}})$.'], hint,
                     ['abs(a)+abs(b) >= 1'] + dedans(f'xa+{q}*a', f'ya+{q}*b', x, y))


HF = 'Partage $[AB]$ en parts égales : le dénominateur dit combien. Puis pars de $A$.'
F0, F1, F2 = {'xa': -3, 'ya': 1, 'a': 2, 'b': -1, 'p': 1}, {'xa': -4, 'ya': -2, 'a': 2, 'b': 1, 'p': 2}, {'xa': 0, 'ya': 1, 'a': 2, 'b': 1, 'p': -1}
modele('O4c-multiple-fraction', 'Construire le produit d\'un vecteur par un nombre : cas 3', 'Nombre en fraction ; un point à placer.', '2-289',
       [fraction(2, 1, '1|3', HF), fraction(3, 1, '1|2|4', HF), fraction(2, -1, '-1|-3', HF + ' Le signe « − » change le sens.')],
       [F0, F1, F2], noeud=PRODUIT, delay=60,
       en_plus=gestes(0, F0, '-1;0', {'Erreur : point B': '1;-1', 'Erreur : sens': '-5;2'})
       + gestes(1, F1, '0;0', {'Erreur : à partir de B': '-2;-1', 'Erreur : point B': '2;1'})
       + gestes(2, F2, '-2;0', {'Erreur : sens': '2;2', 'Erreur : −2 au lieu de −1/2': '-8;-3'}))

# --- Objectif 5 : colinéaires, quel nombre ? ----------------------------------------------------------------
IMPO = 'impossible'
H5 = 'Compare les déplacements horizontaux des deux flèches, puis les déplacements verticaux : faut-il multiplier par le même nombre ?'
DU = '$\\vec{u}$ avance de ${{ux}}$ horizontalement et de ${{uy}}$ verticalement ; $\\vec{v}$, de ${{vx}}$ et de ${{vy}}$.'


def coefficient(variables, attendu, erreurs, etape, conditions=None):
    return variation('Trouve, si c\'est possible, le nombre $k$ tel que $\\vec{v}=k\\,\\vec{u}$.\n\n'
                     + figure('0 ; 20 ; 0 ; 12', centree('ux', 'uy', 4, 6, 'u') + '\n' + centree('vx', 'vy', 13, 6, 'v'), 'Quadrillage ; à gauche la flèche u, à droite la flèche v.')
                     + '\n\n$k=?$', variables, [{**cas_impossible(attendu, erreurs, impossible=IMPO), 'acceptDecimal': True}], [DU, etape], H5, conditions)


PETIT = [var('a', '-2..2'), var('b', '-2..2')]
NUL = ['abs(a)+abs(b) >= 1', 'abs(a) != 2 || abs(b) != 2']
SGN = err('{{eval:-k}}', 'Sens oublié', 'Compare le sens des deux flèches : le signe de $k$ en dépend.')
modele('O5a-coefficient-entier', 'Dire si deux vecteurs sont colinéaires, et trouver le nombre : cas 1', None, '2-290',
       [coefficient(PETIT + [var('k', '-1|2|-2|3|-3'), var('ux', 'eval:a'), var('uy', 'eval:b'), var('vx', 'eval:k*a'), var('vy', 'eval:k*b')], '{{k}}',
                    [SGN, err('{{eval:1/k}}', 'Rapport renversé', 'Le rapport est renversé : on cherche par quel nombre multiplier $\\vec{u}$ pour obtenir $\\vec{v}$.')],
                    'On multiplie les deux déplacements par le même nombre, ${{k}}$ : $\\vec{v}={{if:k==-1|-|{{k}}}}\\vec{u}$.', NUL)],
       [[{'a': 2, 'b': -1, 'k': 3}, {'a': 1, 'b': 2, 'k': -2}]], noeud=COLIN, delay=45)
modele('O5b-coefficient-fraction', 'Dire si deux vecteurs sont colinéaires, et trouver le nombre : cas 2', None, '2-290',
       [coefficient(PETIT + [var('q', str(q)), var('p', ps), var('ux', 'eval:q*a'), var('uy', 'eval:q*b'), var('vx', 'eval:p*a'), var('vy', 'eval:p*b')], '{{eval:p/q}}',
                    [err('{{eval:-p/q}}', 'Sens oublié', 'Compare le sens des deux flèches : le signe de $k$ en dépend.'),
                     err('{{eval:q/p}}', 'Rapport renversé', 'Le rapport est renversé : on cherche par quel nombre multiplier $\\vec{u}$ pour obtenir $\\vec{v}$.')],
                    'On multiplie les deux déplacements par le même nombre, ${{eval:p/q}}$ : $\\vec{v}={{eval:p/q}}\\,\\vec{u}$.', NUL)
        for q, ps in [(2, '1|-1|3|-3'), (3, '1|-1|2|-2')]],
       [{'a': 2, 'b': 1, 'q': 2, 'p': -3}, {'a': 1, 'b': -2, 'q': 3, 'p': 2}], noeud=COLIN, delay=45)
PAS = 'Aucun nombre ne convient à la fois pour les deux déplacements : les vecteurs ne sont pas colinéaires, c\'est impossible.'
UNSEUL = 'Vérifie aussi le déplacement vertical : ce nombre ne convient que pour le déplacement horizontal.'
modele('O5c-non-colineaires', 'Dire si deux vecteurs sont colinéaires, et trouver le nombre : cas 3', None, '2-290',
       [coefficient([var('a', '1..2;±'), var('b', '1..2;±'), var('k', '2|-2|3|-3'), var('h', '1|-1'), var('ux', 'eval:a'), var('uy', 'eval:b'), var('vx', 'eval:k*a'), var('vy', 'eval:k*b+h')], IMPO,
                    [err('{{k}}', 'Un seul déplacement regardé', UNSEUL)], PAS, ['abs(k*b+h) <= 5', 'abs(a)+abs(b) == 3']),
        coefficient([var('a', '1..3;±'), var('b', '1..3;±'), var('k', '1|-1'), var('ux', 'eval:a'), var('uy', 'eval:b'), var('vx', 'eval:k*a'), var('vy', 'eval:-k*b')], IMPO,
                    [err('{{k}}', 'Un seul déplacement regardé', UNSEUL)], PAS, ['abs(a) != abs(b)'])],
       [{'a': 2, 'b': 1, 'k': 2, 'h': 1}, {'a': 3, 'b': 1, 'k': -1}], noeud=COLIN, delay=45)

# --- Objectif 6 : écrire un vecteur avec deux autres -------------------------------------------------------
H6 = 'Va de l\'origine à l\'extrémité de $\\vec{w}$ en ne suivant que les directions de $\\vec{i}$ et de $\\vec{j}$.'


def signes(x, y):
    m = 'Regarde le sens : faut-il avancer dans le sens de $%s$ ou dans le sens contraire ?'
    return lambda i, j: [nombre(f'{{{{eval:{x}}}}}', [err(f'{{{{eval:-({x})}}}}', 'Sens du premier vecteur', m % i), err(f'{{{{eval:{y}}}}}', 'Nombres échangés', 'Tu as échangé les deux nombres.')]),
                         nombre(f'{{{{eval:{y}}}}}', [err(f'{{{{eval:-({y})}}}}', 'Sens du second vecteur', m % j), err(f'{{{{eval:{x}}}}}', 'Nombres échangés', 'Tu as échangé les deux nombres.')])]


def decomposer(base, x, y, xv, yv, conditions):
    corps = '\n'.join([centree('p', 'q', 3, 2, 'i'), centree('r', 's', 3, 7, 'j'), centree('wx', 'wy', 9, 5, 'w')])
    return variation('Écris $\\vec{w}$ en fonction de $\\vec{i}$ et de $\\vec{j}$.\n\n' + figure('0 ; 14 ; 0 ; 10', corps, 'Quadrillage ; à gauche les flèches i et j, à droite la flèche w.')
                     + '\n\n$$\\vec{w}=?\\,\\vec{i}+?\\,\\vec{j}$$',
                     base + [var('x', xv), var('y', yv), var('wx', f'eval:({x})*p+({y})*r'), var('wy', f'eval:({x})*q+({y})*s')], signes(x, y)('\\vec{i}', '\\vec{j}'),
                     [f'Pour aller de l\'origine à l\'extrémité de $\\vec{{w}}$, on suit ${{{{eval:{x}}}}}$ fois $\\vec{{i}}$, puis ${{{{eval:{y}}}}}$ fois $\\vec{{j}}$.',
                      f'Vérification en carreaux : ${{{{eval:{x}}}}}\\times{{{{p;()}}}}+{{{{eval:{y};()}}}}\\times{{{{r;()}}}}={{{{wx}}}}$ horizontalement, '
                      f'${{{{eval:{x}}}}}\\times{{{{q;()}}}}+{{{{eval:{y};()}}}}\\times{{{{s;()}}}}={{{{wy}}}}$ verticalement.'], H6,
                     ['p*s-q*r != 0', 'abs(wx) <= 6', 'abs(wy) <= 6', 'abs(wx)+abs(wy) >= 2', 'abs(x) != abs(y)'] + conditions)


modele('O6a-decomposer-quadrillage', 'Écrire un vecteur en fonction de deux autres : cas 1', 'Trois flèches sur un quadrillage.', '2-291',
       [decomposer([var('p', '1..3'), var('q', '-1..1'), var('r', '-1..1'), var('s', '1..2')], 'x', 'y', '1..3;±', '1..3;±', []),
        decomposer([var('p', '2|4'), var('q', '0|2'), var('r', '-1..1'), var('s', '1..2')], 'x/2', 'y', '1|-1|3|-3', '1..2;±', [])],
       [{'p': 2, 'q': 1, 'r': 0, 's': 1, 'x': 2, 'y': -3}, {'p': 2, 'q': 0, 'r': -1, 's': 2, 'x': 3, 'y': -2}], noeud=COMBI, delay=90)


def sur_reseau(cible, chemin):
    (i0, j0), (i1, j1) = NOEUDS[cible[0]], NOEUDS[cible[1]]
    x, y = i1 - i0, j1 - j0
    m = 'Regarde le sens : faut-il avancer dans le sens de $%s$ ou dans le sens contraire ?'
    b, d = '\\overrightarrow{AB}', '\\overrightarrow{AD}'
    ech = lambda autre, moi: [err(str(autre), 'Nombres échangés', 'Tu as échangé les deux nombres.')] if autre != moi and autre != -moi else []
    return variation('Les quatre petits parallélogrammes sont identiques.\n\n' + reseau()
                     + f'\n\nÉcris ${v(cible)}$ en fonction des vecteurs ${b}$ et ${d}$.\n\n$${v(cible)}=?\\,{b}+?\\,{d}$$', RES,
                     [case(str(x), [err(str(-x), 'Sens du premier vecteur', m % b)] + ech(y, x)), case(str(y), [err(str(-y), 'Sens du second vecteur', m % d)] + ech(x, y))],
                     [f'Pour aller de ${cible[0]}$ à ${cible[1]}$, on peut passer par ${chemin}$ : ${v(cible)}={v(cible[0] + chemin)}+{v(chemin + cible[1])}$.',
                      f'Or ${v(cible[0] + chemin)}={x if abs(x) > 1 else "-" if x < 0 else ""}{b}$ et ${v(chemin + cible[1])}={y if abs(y) > 1 else "-" if y < 0 else ""}{d}$.'],
                     f'Va de ${cible[0]}$ à ${cible[1]}$ en suivant les côtés des parallélogrammes.')


R0 = {'m': 0, 'n': 1}
modele('O6b-decomposer-reseau', 'Écrire un vecteur en fonction de deux autres : cas 2', 'Dans un réseau de parallélogrammes.', '2-291',
       [sur_reseau(*c) for c in [('AF', 'C'), ('DC', 'F'), ('HC', 'I'), ('IA', 'G'), ('GB', 'H'), ('FG', 'D')]],
       [R0] * 6, noeud=COMBI, delay=60)
