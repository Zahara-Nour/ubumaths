"""Écrit les 13 modèles neufs du groupe « Utiliser un cercle ou un disque… » (objectifs 13 à 18).

Usage : python3 docs/wip/questions/objectifs-6e-cercle/g3.py scripts/questions/6e-objectifs-cercle-problemes
⚠️ Une fois les `id` écrits dans les JSON, ne plus relancer : corriger les JSON.
"""
import sys

from cercle_commun import *  # noqa: F403

modele = groupe(sys.argv[1])
ENS, PB = '6-163', '6-164'


def cm(x):
    return E(f'({x})/10', 'd') + CM


def r2(x):
    return round(x, 3)


# --- Objectif 13 : position d'un point ----------------------------------------------------------------------
T13 = 'Dire si un point est sur un cercle, à l\'intérieur ou à l\'extérieur : cas '


def dans_le_disque(ordre):
    """s : sur le cercle ; i : à l'intérieur ; e : juste dehors ; d : à une distance égale au diamètre."""
    L = {'s': '10*r', 'i': '10*r-x', 'e': '10*r+y', 'd': '20*r'}
    justes = [i for i, g in enumerate(ordre) if g in 'si']
    msg = {'e': ('Point à l\'extérieur', 'Un de tes points est plus loin du centre que le rayon : il est hors du disque.'),
           'd': ('Diamètre pris pour le rayon', 'Compare avec le rayon, pas avec le diamètre : un de tes points est hors du disque.')}
    return cocher(f'Un disque a pour centre $O$ et pour rayon ${{{{r}}}}{CM}$. On connaît la distance de quatre points à $O$.\n\n' + donnees(*(f'O{p}={cm(L[g])}' for p, g in zip('ABCD', ordre)))
                  + '\n\nCoche **tous** les points qui appartiennent à ce disque.', [f'${p}$' for p in 'ABCD'], justes, {i: msg[g] for i, g in enumerate(ordre) if g in msg},
                  [var('r', '3..6'), var('x', '2..9'), var('y', '2..9')],
                  [f'Le disque contient tous les points situés à ${{{{r}}}}{CM}$ de $O$ ou moins.',
                   f'C\'est le cas de ${"ABCD"[ordre.index("i")]}$, à l\'intérieur, et de ${"ABCD"[ordre.index("s")]}$, qui est sur le cercle : le bord fait partie du disque.'],
                  'Le disque est formé du cercle et de son intérieur. Compare chaque distance au rayon.', melanger=False)


modele('O13a-rayon-donne', T13 + '1', 'Rayon donné, quatre points : ceux du disque ; piège : oublier celui qui est sur le cercle.', ENS,
       [dans_le_disque(o) for o in ('sedi', 'eids', 'dsie')], [{'r': 4, 'x': 3, 'y': 5}] * 3, delay=60)
OU = ['sur le cercle', 'à l\'intérieur du cercle', 'à l\'extérieur du cercle']


def ou_est(distance, juste, variables, conditions=()):
    DIA = ('Comparaison avec le diamètre', 'Tu as comparé avec le diamètre : calcule d\'abord le rayon.')
    COM = ('Mauvaise comparaison', 'Calcule le rayon, puis compare avec lui la distance de $M$ au centre.')
    mots = ['égale au', 'plus petite que le', 'plus grande que le'][juste]
    return qcm(f'Un cercle a pour centre $O$ et pour **diamètre** ${cm("2*h")}$. Le point $M$ est tel que $OM={cm(distance)}$.\n\nOù est le point $M$ ?', OU, juste,
               {i: (DIA if (i == 1 and juste != 1) or (i == 0 and distance == '2*h') else COM) for i in range(3) if i != juste}, [var('h', '25..49'), *variables],
               [f'Le rayon est la moitié du diamètre : ${E("2*h/10", "d")}\\div2={cm("h")}$', f'La distance ${cm(distance)}$ est {mots} rayon : $M$ est {OU[juste]}.'], 'Quel est le rayon de ce cercle ?', list(conditions))


modele('O13b-diametre-donne', T13 + '2', 'Diamètre donné ; piège : comparer la distance au diamètre.', ENS,
       [ou_est('h', 0, []), ou_est('h+u', 2, [var('u', '3..15')]), ou_est('2*h', 2, []), ou_est('h-u', 1, [var('u', '3..15')])], [{'h': 36}, {'h': 36, 'u': 8}, {'h': 36}, {'h': 36, 'u': 8}], delay=45)

# --- Objectif 14 : ensembles de points ----------------------------------------------------------------------
T14 = 'Trouver tous les points situés à une distance donnée d\'un point, ou plus près : cas '


def rond(r):
    return f'regle(7;7;8;7;1)|cercle(7;7;{7 + r!r};7)'


def tous(phrase, etape):
    return variation(phrase + '\n\n' + construire('0 ; 14 ; 0 ; 14', f'outils: regle, compas\nverifier: cercle c = cercle(O, rayon={E("x/10", "d")} cm)', 'O = point(7, 7)'), [var('x', '26..56')], [],
                     [etape, f'On ouvre le compas de ${cm("x")}$ sur la règle graduée, on le pique en $O$ et on trace.'], 'Imagine plusieurs points à la bonne distance de $O$ : quelle ligne forment-ils ?', ['mod(x,10) != 0'])


modele('O14a-a-distance-exacte', T14 + '1', 'À une distance exacte : l\'élève trace le cercle.', ENS,
       [tous(f'Trace l\'ensemble de **tous** les points situés à ${cm("x")}$ du point $O$.', f'Tous les points situés à ${cm("x")}$ de $O$ forment le cercle de centre $O$ et de rayon ${cm("x")}$'),
        tous(f'Sur ce plan, $1{CM}$ représente $1~\\unit{{m}}$. Un trésor est enterré à ${E("x/10", "d")}~\\unit{{m}}$ du chêne $O$. Trace l\'ensemble de **tous** les endroits où il peut être.',
             f'Sur le plan, le trésor est à ${cm("x")}$ de $O$ : il est sur le cercle de centre $O$ et de rayon ${cm("x")}$')],
       [{'x': 37}] * 2, delay=90, en_plus=[s for i in (0, 1) for s in gestes(i, {'x': 37}, rond(3.7), {'Erreur : rayon trop petit': rond(3.2), 'Erreur : distance prise pour le diamètre': rond(1.85), 'Erreur : compas ouvert sans la règle': rond(3.7).split('|')[1]})])

FOND = 'couleur="bleu", epaisseur=2, remplissage="bleu", opacite_fond=0.35'
BORD_BLEU = 'couleur="bleu", epaisseur=2'
PLEIN = 'remplissage="bleu", opacite_fond=0.35'


def dehors(c, i, x, y, R, a, b):
    """Extérieur du cercle de centre `c` (x ; y), dans un cadre de demi-côtés a et b : deux moitiés, sans rien cacher dedans."""
    P = {'N': (x, y + R), 'S': (x, y - R), 'T': (x, y + b), 'B': (x, y - b), 'G': (x - a, y + b), 'H': (x - a, y - b), 'D': (x + a, y + b), 'F': (x + a, y - b)}
    return [f'{k}{i} = point({p!r}, {q!r}, visible=faux)' for k, (p, q) in P.items()] + [
        f'g{i} = arc(N{i}, {c}, S{i}, visible=faux)', f'd{i} = arc(S{i}, {c}, N{i}, visible=faux)',
        f'zone(N{i}, g{i}, S{i}, B{i}, H{i}, G{i}, T{i}, {PLEIN})', f'zone(S{i}, d{i}, N{i}, T{i}, D{i}, F{i}, B{i}, {PLEIN})', f'cercle({c}, rayon={R}, {BORD_BLEU})']


def zones(ordre):
    """Quatre petites figures : disque, cercle seul, extérieur, disque de diamètre r."""
    l = []
    for i, g in enumerate(ordre):
        x, y = 3 + 6.2 * (i % 2), 9.2 - 6.6 * (i // 2)
        R = 1 if g == 'petit' else 2
        l += [f'texte({x}, {y + 3}, "Figure {i + 1}")', f'O{i} = point({x}, {y}, etiquette="aucune")']
        if g == 'dehors':
            l += dehors(f'O{i}', i, x, y, 2, 2.6, 2.5)
        else:
            l.append(f'cercle(O{i}, rayon={R}, ' + ('couleur="bleu", epaisseur=2)' if g == 'cercle' else FOND + ')'))
        l += [f'M{i} = point({x + R}, {y}, visible=faux)', f'L{i} = point({x - (1 if g == "petit" else 0)}, {y}, visible=faux)', f'segment(L{i}, M{i}, trait="tirets")',
              f'texte({x + (0 if g == "petit" else 1)}, {y + (.4 if g != "petit" else 1.4)}, "{{{{r}}}} cm")', f'texte({x - (.35 if g != "petit" else 0)}, {y - .4}, "O")']
    return figure('0 ; 12.2 ; -0.2 ; 12.8', '\n'.join(l), 'Quatre figures numérotées : un disque, un cercle seul, l\'extérieur d\'un cercle, un petit disque.')


def quelle_zone(mots, ordre, bon, etape):
    juste = ordre.index(bon)
    msg = {'disque': ('Points plus proches ajoutés', 'Ta figure contient des points plus proches du centre que la distance demandée.') if bon != 'disque' else None,
           'cercle': ('Cercle seul', 'Le cercle ne contient que les points situés exactement à cette distance.'),
           'dehors': ('Extérieur du cercle', 'Ta figure contient des points plus éloignés du centre que la distance demandée.'),
           'petit': ('Diamètre pris pour le rayon', 'Dans ta figure, la longueur écrite est celle du diamètre, pas celle du rayon.')}
    return qcm(f'Sur quelle figure l\'ensemble de **tous** les points situés {mots} du point $O$ est-il en bleu ?\n\n' + zones(ordre), [f'Figure {i + 1}' for i in range(4)], juste,
               {i: msg[g] for i, g in enumerate(ordre) if i != juste}, [var('r', '2..9')], [etape, f'C\'est la figure {juste + 1}.'],
               'Choisis un point bleu dans chaque figure : est-il à la bonne distance de $O$ ?')


RR = f'${{{{r}}}}{CM}$'
modele('O14b-choisir-la-zone', T14 + '2', 'Choisir, parmi quatre figures, l\'ensemble de points décrit.', ENS,
       [quelle_zone(f'à {RR} **ou moins**', ['cercle', 'petit', 'disque', 'dehors'], 'disque', f'Les points situés à {RR} ou moins de $O$ forment le disque de centre $O$ et de rayon {RR}'),
        quelle_zone(f'à {RR} **exactement**', ['disque', 'cercle', 'dehors', 'petit'], 'cercle', f'Les points situés exactement à {RR} de $O$ forment le cercle de centre $O$ et de rayon {RR}'),
        quelle_zone(f'à {RR} **ou plus**', ['petit', 'disque', 'cercle', 'dehors'], 'dehors', f'Les points situés à {RR} ou plus de $O$ sont sur le cercle de rayon {RR} ou à l\'extérieur.')],
       [{'r': 4}] * 3, delay=45)

# --- Objectif 15 : décrire une zone -------------------------------------------------------------------------
T15 = 'Décrire une zone coloriée avec des distances : cas '
VRAI = '\n\nLe point $M$ est dans la zone coloriée, pas sur le bord. Coche **toutes** les phrases vraies.'
PETIT, GRAND, EGAL = ' est plus petit que ', ' est plus grand que ', ' est égal à '
INV = ('Plus petit et plus grand échangés', 'Compare la distance du point au centre avec le rayon : est-elle plus petite ou plus grande ?')
BORD = ('Point sur le cercle', 'Cette égalité est vraie seulement pour les points du cercle.')


def zone(fig, justes, faux, etapes, hint, variables, conditions=()):
    return cocher(fig + VRAI, justes + [f[0] for f in faux], list(range(len(justes))), {len(justes) + i: f[1:] for i, f in enumerate(faux)}, variables, etapes, hint, list(conditions))


def un_cercle(ext, diam=False):
    l = ['O = point(0, 0, etiquette="bas")']
    if ext:
        l += dehors('O', 0, 0, 0, 2.7, 4.2, 3.9)
    else:
        l.append(f'cercle(O, rayon=2.7, {FOND})')
    l += ['A = point(2.7, 0, etiquette="aucune")']
    l += ['B = point(-2.7, 0, etiquette="aucune")', 'segment(B, A, trait="tirets")', 'texte(1.3, 0.45, "{{eval:2*r}} cm")'] if diam else ['segment(O, A, trait="tirets")', 'texte(1.35, 0.45, "{{r}} cm")']
    return figure('-4.3 ; 4.3 ; -4 ; 4', '\n'.join(l), 'Un cercle de centre O ; la zone coloriée est ' + ('à l\'extérieur.' if ext else 'à l\'intérieur.'))


VR = [var('r', '3..9')]
DISQUE = f'$M$ appartient au disque de centre $O$ et de rayon {RR}'
HZ = 'Un point de la zone est-il plus près du centre que le cercle, ou plus loin ?'
D2 = f'${{{{eval:2*r}}}}{CM}$'
modele('O15a-un-cercle', T15 + '1', 'Un seul cercle : zone intérieure ou extérieure.', ENS,
       [zone(un_cercle(False), [f'$OM${PETIT}{RR}', DISQUE], [(f'$OM${GRAND}{RR}', *INV), (f'$OM${EGAL}{RR}', *BORD)],
             [f'La zone est l\'intérieur du disque de centre $O$ et de rayon {RR}', 'Le point $M$ est plus près de $O$ que le cercle.'], HZ, VR),
        zone(un_cercle(True), [f'$OM${GRAND}{RR}', f'$M$ n\'appartient pas au disque de centre $O$ et de rayon {RR}'], [(f'$OM${PETIT}{RR}', *INV), (f'$OM${EGAL}{RR}', *BORD)],
             [f'La zone est l\'extérieur du disque de centre $O$ et de rayon {RR}', 'Le point $M$ est plus loin de $O$ que le cercle.'], HZ, VR),
        zone(un_cercle(False, True), [f'$OM${PETIT}{RR}', DISQUE], [(f'$OM${GRAND}{RR}', *INV), (f'$OM${EGAL}{D2}', 'Diamètre pris pour la distance', 'La longueur écrite est celle du diamètre : le rayon est deux fois plus petit.')],
             [f'La longueur écrite est celle d\'un diamètre : le rayon mesure ${{{{eval:2*r}}}}\\div2={{{{r}}}}{CM}$', 'Le point $M$ est plus près de $O$ que le cercle.'], 'La longueur écrite est-elle celle d\'un rayon ou celle d\'un diamètre ?', VR)],
       [{'r': 5}] * 3, delay=60)

AA, BB = f'${{{{a}}}}{CM}$', f'${{{{b}}}}{CM}$'
COUR = figure('-4.3 ; 4.3 ; -4.2 ; 4.2', '\n'.join(['O = point(0, 0, etiquette="bas")', *(f'{k} = point(0, {v}, visible=faux)' for k, v in (('N', 3.7), ('S', -3.7), ('P', 1.9), ('Q', -1.9))),
              *(f'{k} = arc({u}, O, {v}, visible=faux)' for k, u, v in (('g1', 'N', 'S'), ('d1', 'S', 'N'), ('g2', 'P', 'Q'), ('d2', 'Q', 'P'))),
              f'zone(N, g1, S, Q, g2, P, {PLEIN})', f'zone(S, d1, N, P, d2, Q, {PLEIN})', f'cercle(O, rayon=3.7, {BORD_BLEU})', f'cercle(O, rayon=1.9, {BORD_BLEU})', 'A = point(1.9, 0, etiquette="aucune")', 'B = point(-2.616, 2.616, etiquette="aucune")',
              'segment(O, A, trait="tirets")', 'segment(O, B, trait="tirets")', 'texte(0.95, 0.4, "{{a}} cm")', 'texte(-0.45, 1.25, "{{b}} cm")']), 'Deux cercles de même centre O ; la zone coloriée est entre les deux.')
# Deux disques : A(0 ; 0), B(4 ; 0), rayons 3 et 2,6
XI = (16 + 9 - 2.6 ** 2) / 8
YI = math.sqrt(9 - XI ** 2)
PQ = [f'P = point({r2(XI)}, {YI!r}, visible=faux)'.replace(str(r2(XI)), repr(XI)), f'Q = point({XI!r}, {-YI!r}, visible=faux)']
ARCS = ['A = point(0, 0, etiquette="bas")', 'B = point(4, 0, etiquette="bas")', *PQ]
ADANS, BDANS, AHORS = 'arc(Q, A, P, visible=faux)', 'arc(P, B, Q, visible=faux)', 'arc(P, A, Q, visible=faux)'


def deux_disques(lune):
    l = [*ARCS, 'c1 = ' + (AHORS if lune else ADANS), 'c2 = ' + BDANS, 'zone(P, c1, Q, c2, remplissage="bleu", opacite_fond=0.45)',
         'cercle(A, rayon=3, couleur="bleu", epaisseur=2)', 'cercle(B, rayon=2.6, couleur="rouge", epaisseur=2)', 'U = point(-2.12, 2.12, etiquette="aucune")', 'V = point(5.84, 1.84, etiquette="aucune")',
         'segment(A, U, trait="tirets")', 'segment(B, V, trait="tirets")', 'texte(-0.55, 1.35, "{{a}} cm")', 'texte(5.4, 0.55, "{{b}} cm")']
    return figure('-3.4 ; 7 ; -3.4 ; 3.4', '\n'.join(l), 'Un cercle bleu de centre A et un cercle rouge de centre B qui se coupent ; une zone est coloriée.')


AB2 = [var('a', '5..8'), var('b', '3..7')]
modele('O15b-deux-cercles', T15 + '2', 'Deux cercles : zone entre les deux, partie commune, ou un disque sans l\'autre.', ENS,
       [zone(COUR, [f'$OM${GRAND}{AA}', f'$OM${PETIT}{BB}'], [(f'$OM${PETIT}{AA}', *INV), (f'$OM${GRAND}{BB}', *INV)],
             ['La zone est à l\'extérieur du petit cercle et à l\'intérieur du grand.', f'Donc $OM$ est compris entre {AA} et {BB}'], 'Regarde un cercle à la fois : la zone est-elle dedans ou dehors ?',
             [var('a', '2..4'), var('b', '5..8')]),
        zone(deux_disques(False), [f'$AM${PETIT}{AA}', f'$BM${PETIT}{BB}'], [(f'$AM${GRAND}{AA}', *INV), (f'$BM${GRAND}{BB}', *INV)],
             ['La zone est à l\'intérieur des deux cercles à la fois.', f'Donc $AM$ est plus petit que {AA}, et $BM$ est plus petit que {BB}'], 'Regarde un cercle à la fois : la zone est-elle dedans ou dehors ?', AB2, ['a > b']),
        zone(deux_disques(True), [f'$AM${PETIT}{AA}', f'$BM${GRAND}{BB}'], [(f'$AM${GRAND}{AA}', *INV), (f'$BM${PETIT}{BB}', *INV)],
             ['La zone est à l\'intérieur du cercle bleu, mais à l\'extérieur du cercle rouge.', f'Donc $AM$ est plus petit que {AA}, et $BM$ est plus grand que {BB}'], 'Regarde un cercle à la fois : la zone est-elle dedans ou dehors ?', AB2, ['a > b'])],
       [{'a': 3, 'b': 6}, {'a': 6, 'b': 5}, {'a': 6, 'b': 5}], delay=60)

# --- Objectif 16 : distances à deux points ------------------------------------------------------------------
T16 = 'Trouver les points situés à des distances données de deux points : cas '


def placer(AB, angle, x, y):
    return variation(f'Construis un point $C$ situé à ${{{{a}}}}{CM}$ de $A$ **et** à ${{{{b}}}}{CM}$ de $B$, puis trace les segments $[AC]$ et $[BC]$.\n\n'
                     + construire('0 ; 14 ; 0 ; 13', 'verifier: triangle ABC : AC = {{a}} cm ; BC = {{b}} cm',
                                  f'A = point({x}, {y}, etiquette="gauche")\nB = point(A, longueur={AB}, angle={angle}, etiquette="droite")\nsegment(A, B)'),
                     [var('a', '4..6'), var('b', '3..5')], [],
                     [f'Les points situés à ${{{{a}}}}{CM}$ de $A$ forment un cercle de centre $A$.', f'Les points situés à ${{{{b}}}}{CM}$ de $B$ forment un cercle de centre $B$.',
                      'Le point $C$ est à l\'endroit où les deux cercles se coupent : il y a deux positions possibles.'],
                     'Où sont tous les points situés à la bonne distance de $A$ ? Et ceux situés à la bonne distance de $B$ ?', ['a != b', 'a+b >= 9'])


def n(c):
    return '%r;%r' % tuple(map(float, c))


def specs_placer(vi, AB, angle, x, y, a, b):
    A, B = (float(x), float(y)), polaire(x, y, AB, angle)

    def rep(p, q):
        u = (AB ** 2 + p ** 2 - q ** 2) / (2 * AB)
        w = math.sqrt(p ** 2 - u ** 2)
        t = math.radians(angle)
        C = (A[0] + u * math.cos(t) - w * math.sin(t), A[1] + u * math.sin(t) + w * math.cos(t))
        pa, qb = (A[0], A[1] + p), (B[0], B[1] + q)
        return f'regle({n(A)};{n(B)};1)|cercle({n(A)};{n(polaire(*A, p, angle))})|regle({n(B)};{n(A)};1)|cercle({n(B)};{n(polaire(*B, q, angle + 180))})|segment({n(A)};{n(C)})|segment({n(B)};{n(C)})', C
    juste, C = rep(a, b)
    return gestes(vi, {'a': a, 'b': b}, juste, {'Erreur : distances échangées': rep(b, a)[0], 'Erreur : point placé à l\'œil': f'segment({n(A)};{n(C)})|segment({n(B)};{n(C)})'})


R16 = [(7, 0, 3.5, 6), (6, 20, 4, 5)]
modele('O16a-construire', T16 + '1', 'L\'élève construit un point au compas.', PB, [placer(*r) for r in R16], [{'a': 5, 'b': 4}] * 2, delay=150,
       en_plus=[s for i, r in enumerate(R16) for s in specs_placer(i, *r, 5, 4)])
COMB = ['aucun', 'un seul', 'deux']


def combien(ab, juste, pourquoi, variables, conditions=(), dedans=False):
    TOUJ = ('Toujours deux points', 'Deux cercles ne se coupent pas toujours en deux points : compare avec la distance entre les centres.')
    AUTRE = ('Position des cercles', 'Fais un dessin à main levée des deux cercles : se coupent-ils, se touchent-ils, ou sont-ils séparés ?')
    a, b = ('a', 'b') if not dedans else (ab, 'b')
    AB = 'a' if dedans else ab
    return qcm(f'Les points $A$ et $B$ sont tels que $AB={E(AB)}{CM}$.\n\nCombien de points sont à la fois à ${E(a)}{CM}$ de $A$ et à ${E(b)}{CM}$ de $B$ ?', COMB, juste,
               {i: TOUJ if i == 2 else AUTRE for i in range(3) if i != juste}, [var('a', '3..6'), var('b', '3..6'), *variables],
               ['On imagine le cercle de centre $A$ et le cercle de centre $B$ qui ont ces rayons.', pourquoi], 'Fais un dessin à main levée : les deux cercles ont-ils des points communs ?', list(conditions))


modele('O16b-combien-de-points', T16 + '2', 'Aucun, un seul ou deux points ; piège : toujours deux.', PB,
       [combien('a+b-k', 2, 'La somme des rayons, ${{a}}+{{b}}={{eval:a+b}}~\\unit{cm}$, est plus grande que $AB$ : les deux cercles se coupent en deux points.', [var('k', '1..2')], ['a+b-k > max(a,b)']),
        combien('a+b', 1, 'La somme des rayons, ${{a}}+{{b}}={{eval:a+b}}~\\unit{cm}$, est égale à $AB$ : les cercles se touchent en un seul point, sur le segment $[AB]$.', []),
        combien('a+b+k', 0, 'La somme des rayons, ${{a}}+{{b}}={{eval:a+b}}~\\unit{cm}$, est plus petite que $AB$ : les cercles sont trop loin l\'un de l\'autre.', [var('k', '1..3')]),
        combien('a+b+k', 0, 'Le cercle de centre $B$ est entièrement à l\'intérieur de l\'autre : $AB+{{b}}={{eval:a+b}}~\\unit{cm}$, c\'est moins que ${{eval:a+b+k}}~\\unit{cm}$. Ils n\'ont aucun point commun.', [var('k', '1..3')], dedans=True)],
       [{'a': 4, 'b': 5, 'k': 1}, {'a': 4, 'b': 5}, {'a': 4, 'b': 5, 'k': 2}, {'a': 4, 'b': 5, 'k': 2}], delay=60)


def quatre_zones(ordre):
    """commun, union, A sans B, B sans A : deux cercles de rayons 1,6 et 1,3, centres à 1,9."""
    RA, RB, K = 1.6, 1.3, 1.9
    u = (K ** 2 + RA ** 2 - RB ** 2) / (2 * K)
    w = math.sqrt(RA ** 2 - u ** 2)
    l = []
    for i, g in enumerate(ordre):
        x, y = 2.2 + 6 * (i % 2), 7.2 - 4.9 * (i // 2)
        a = f'arc(Q{i}, A{i}, P{i}, visible=faux)' if g in ('commun', 'B') else f'arc(P{i}, A{i}, Q{i}, visible=faux)'
        b = f'arc(P{i}, B{i}, Q{i}, visible=faux)' if g in ('commun', 'A') else f'arc(Q{i}, B{i}, P{i}, visible=faux)'
        l += [f'texte({x + .95}, {y + 2.3}, "Figure {i + 1}")', f'A{i} = point({x}, {y}, etiquette="aucune")', f'B{i} = point({x + K!r}, {y!r}, etiquette="aucune")',
              f'P{i} = point({x + u!r}, {y + w!r}, visible=faux)', f'Q{i} = point({x + u!r}, {y - w!r}, visible=faux)', f'a{i} = {a}', f'b{i} = {b}',
              f'zone(P{i}, a{i}, Q{i}, b{i}, remplissage="bleu", opacite_fond=0.45)', f'cercle(A{i}, rayon={RA}, epaisseur=2)', f'cercle(B{i}, rayon={RB}, epaisseur=2)',
              f'texte({x - .1}, {y - .45}, "A")', f'texte({x + K + .1}, {y - .45}, "B")']
    return figure('0 ; 12 ; 0 ; 10.2', '\n'.join(l), 'Quatre figures numérotées : un cercle de centre A et un cercle de centre B ; une zone coloriée différente dans chacune.')


def zone_commune(ca, cb, ordre, bon, etape):
    j = ordre.index(bon)
    msg = ('Une condition oubliée', 'Choisis un point bleu de ta figure et vérifie ses deux distances : une des conditions est fausse.')
    union = ('Deux disques entiers', 'Le mot « et » demande les deux conditions à la fois : certains points de ta figure n\'en vérifient qu\'une.')
    return qcm(f'Le cercle de centre $A$ a pour rayon {AA} et le cercle de centre $B$ a pour rayon {BB}.\n\nSur quelle figure l\'ensemble de **tous** les points situés à {AA} **{ca}** de $A$ **et** à {BB} **{cb}** de $B$ est-il en bleu ?\n\n' + quatre_zones(ordre),
               [f'Figure {i + 1}' for i in range(4)], j, {i: union if g == 'union' else msg for i, g in enumerate(ordre) if i != j}, [var('a', '5..8'), var('b', '3..7')], [*etape, f'C\'est la figure {j + 1}.'],
               'Traite une condition à la fois : quelle partie du dessin vérifie la première ? Et la seconde ?', ['a > b'])


modele('O16c-choisir-la-zone', T16 + '3', 'Choisir la zone qui vérifie deux conditions ; piège : les deux disques entiers.', PB,
       [zone_commune('ou moins', 'ou moins', ['union', 'A', 'commun', 'B'], 'commun', ['La première condition donne le disque de centre $A$, la seconde le disque de centre $B$.', 'On garde la partie commune aux deux disques.']),
        zone_commune('ou moins', 'ou plus', ['commun', 'A', 'B', 'union'], 'A', ['La première condition donne le disque de centre $A$.', 'On enlève les points trop proches de $B$ : ceux qui sont à l\'intérieur de l\'autre cercle.']),
        zone_commune('ou plus', 'ou moins', ['B', 'commun', 'union', 'A'], 'B', ['La seconde condition donne le disque de centre $B$.', 'On enlève les points trop proches de $A$ : ceux qui sont à l\'intérieur de l\'autre cercle.'])],
       [{'a': 6, 'b': 5}] * 3, delay=60)

# --- Objectif 17 : longueurs et cercles ---------------------------------------------------------------------
T17 = 'Trouver une longueur sur une figure formée de cercles : cas '
ECH = '(La figure n\'est pas en vraie grandeur.)'
TRI = figure('-3.4 ; 7 ; -3.4 ; 3.4', '\n'.join(['A = point(0, 0, etiquette="bas")', 'B = point(4, 0, etiquette="bas")', f'C = point({XI!r}, {YI!r}, etiquette="haut")', 'cercle(A, rayon=3, couleur="bleu")', 'cercle(B, rayon=2.6, couleur="rouge")',
                                                 'segment(A, B)', 'segment(B, C)', 'segment(A, C)']), 'Un cercle bleu de centre A et un cercle rouge de centre B se coupent en C ; le triangle ABC est tracé.')
XE = (9 + 9 - 4) / 6
TRI2 = figure('-3.4 ; 5.4 ; -3.4 ; 3.4', '\n'.join(['A = point(0, 0, etiquette="bas-gauche")', 'B = point(3, 0, etiquette="bas-droite")', f'C = point({XE!r}, {math.sqrt(9 - XE ** 2)!r}, etiquette="haut")', 'cercle(A, rayon=3, couleur="bleu")',
                                                    'cercle(B, rayon=2, couleur="rouge")', 'segment(A, B)', 'segment(B, C)', 'segment(A, C)']), 'Un cercle bleu de centre A passe par B et C ; un cercle rouge de centre B passe par C ; le triangle ABC est tracé.')
H17 = 'Pour chaque segment, demande-toi s\'il joint le centre d\'un cercle à un point de ce cercle.'
PER = f'Le périmètre du triangle $ABC$ mesure $?{CM}$.'
modele('O17a-triangle', T17 + '1', 'Un triangle dont les sommets sont deux centres et un point commun aux deux cercles.', PB,
       [variation(f'Les deux cercles se coupent au point $C$. {ECH}\n\n' + TRI + f'\n\n- le cercle de centre $A$ a pour rayon ${{{{a}}}}{CM}$\n- le cercle de centre $B$ a pour **diamètre** ${{{{eval:2*b}}}}{CM}$\n\n$BC=?{CM}$',
                  [var('a', '5..9'), var('b', '3..7')], [case('{{b}}', [err(E('2*b'), 'Diamètre', 'C\'est le diamètre : $C$ est sur le cercle, et $B$ est son centre.'), err('{{a}}', 'Autre cercle', 'C\'est le rayon de l\'autre cercle : quel cercle a pour centre $B$ ?'),
                                                                        err(E('4*b'), 'Double au lieu de la moitié', 'Tu as doublé : le rayon est la moitié du diamètre.')])],
                  ['$C$ est sur le cercle de centre $B$ : $[BC]$ est un rayon de ce cercle.', '${{eval:2*b}}\\div2={{b}}$, donc $BC={{b}}~\\unit{cm}$'], H17, ['a > b', 'a != 2*b', 'a != 4*b']),
        variation(f'Les deux cercles se coupent au point $C$. {ECH}\n\n' + TRI + f'\n\n- $AB={{{{c}}}}{CM}$\n- le cercle de centre $A$ a pour rayon ${{{{a}}}}{CM}$\n- le cercle de centre $B$ a pour rayon ${{{{b}}}}{CM}$\n\n' + PER,
                  [var('a', '5..9'), var('b', '3..7'), var('c', '8..12')], [case(E('a+b+c'), [err(E('a+b'), 'Un côté oublié', 'Il manque un côté : un triangle en a trois.'), err(E('2*(a+b)'), 'Diamètres ajoutés', 'Tu as ajouté les diamètres : les côtés du triangle sont des rayons.'),
                                                                                         err(E('2*a+2*b+c'), 'Diamètres pris pour des rayons', 'Les côtés qui vont des centres au point $C$ sont des rayons, pas des diamètres.')])],
                  ['$C$ est sur les deux cercles : $AC={{a}}~\\unit{cm}$ et $BC={{b}}~\\unit{cm}$', '${{c}}+{{a}}+{{b}}={{eval:a+b+c}}$, donc le périmètre mesure ${{eval:a+b+c}}~\\unit{cm}$'], H17, ['a > b', 'c < a+b', 'c > a']),
        variation(f'Le cercle de centre $A$ passe par $B$ et par $C$. Le cercle de centre $B$ passe par $C$. {ECH}\n\n' + TRI2 + f'\n\n- le cercle de centre $A$ a pour rayon ${{{{a}}}}{CM}$\n- le cercle de centre $B$ a pour rayon ${{{{b}}}}{CM}$\n\n' + PER,
                  [var('a', '5..9'), var('b', '3..7')], [case(E('2*a+b'), [err(E('a+b'), 'Un côté oublié', 'Il manque un côté : deux des trois côtés sont des rayons du même cercle.'),
                                                                            err(E('a+2*b'), 'Cercles échangés', 'Deux côtés ont pour longueur le rayon du cercle de centre $A$, et un seul celui de l\'autre.'),
                                                                            err(E('2*a+2*b'), 'Un rayon compté en trop', 'Compte les côtés du triangle un par un : il y en a trois.')])],
                  ['$B$ et $C$ sont sur le cercle de centre $A$ : $AB=AC={{a}}~\\unit{cm}$', '$C$ est sur le cercle de centre $B$ : $BC={{b}}~\\unit{cm}$', '${{a}}+{{a}}+{{b}}={{eval:2*a+b}}$, donc le périmètre mesure ${{eval:2*a+b}}~\\unit{cm}$'], H17, ['a > b'])],
       [{'a': 7, 'b': 5}, {'a': 7, 'b': 5, 'c': 9}, {'a': 7, 'b': 5}], delay=90)

TOUCHE = figure('-3.4 ; 7.4 ; -3.2 ; 3.2', '\n'.join(['A = point(0, 0, etiquette="bas")', 'B = point(5, 0, etiquette="bas")', 'T = point(3, 0, etiquette="haut-droite")', 'cercle(A, rayon=3, couleur="bleu")', 'cercle(B, rayon=2, couleur="rouge")', 'segment(A, B)']),
                'Deux cercles de centres A et B qui se touchent au point T du segment AB.')
FILE = figure('-0.8 ; 12.8 ; -2.4 ; 2.4', '\n'.join(['E = point(0, 0, etiquette="haut-droite")', 'F = point(12, 0, etiquette="haut-gauche")', *(f'{c} = point({x}, 0, etiquette="bas")\ncercle({c}, rayon=2, couleur="bleu")' for c, x in (('A', 2), ('B', 6), ('C', 10))), 'segment(E, F)']),
              'Trois cercles identiques de centres A, B et C, côte à côte ; le segment EF les traverse par leurs centres.')
DEDANS = figure('-3.6 ; 3.6 ; -3.4 ; 3.4', '\n'.join(['O = point(0, 0, etiquette="bas-gauche")', 'B = point(3, 0, etiquette="droite")', 'A = point(1.5, 0, etiquette="bas")', 'cercle(O, rayon=3, couleur="bleu")', 'cercle(A, rayon=1.5, couleur="rouge")', 'segment(O, B)']),
                'Un grand cercle de centre O passe par B ; un petit cercle de centre A a pour diamètre OB.')
HL = 'Découpe le segment en morceaux : chacun est-il un rayon ou un diamètre ?'
modele('O17b-centres-alignes', T17 + '2', 'Centres et points alignés ; piège : diamètre pris pour rayon.', PB,
       [variation(f'Le point $T$ du segment $[AB]$ est sur les deux cercles. {ECH}\n\n' + TOUCHE + f'\n\n- le cercle de centre $A$ a pour rayon ${{{{a}}}}{CM}$\n- le cercle de centre $B$ a pour **diamètre** ${{{{eval:2*b}}}}{CM}$\n\n$AB=?{CM}$',
                  [var('a', '5..9'), var('b', '2..6')], [case(E('a+b'), [err(E('a+2*b'), 'Diamètre pris pour un rayon', 'Entre $T$ et $B$, il n\'y a qu\'un rayon du second cercle : prends la moitié de son diamètre.'), err(E('abs(a-b)'), 'Différence au lieu de la somme', 'Les deux morceaux sont bout à bout : ajoute-les.'),
                                                                         err(E('2*a+2*b'), 'Diamètres ajoutés', 'Tu as ajouté deux diamètres : le segment va d\'un centre à l\'autre.')])],
                  ['$[AT]$ est un rayon du premier cercle : $AT={{a}}~\\unit{cm}$', '$[TB]$ est un rayon du second cercle : $TB={{eval:2*b}}\\div2={{b}}~\\unit{cm}$', '$AB={{a}}+{{b}}={{eval:a+b}}~\\unit{cm}$'], HL, ['a != b'] + distinctes('a+b', 'a+2*b', 'abs(a-b)', '2*a+2*b')),
        variation(f'Les trois cercles sont identiques et se touchent. Le segment $[EF]$ passe par leurs centres. {ECH}\n\n' + FILE + f'\n\nChaque cercle a pour rayon ${{{{a}}}}{CM}$.\n\n$EF=?{CM}$', [var('a', '2..9')],
                  [case(E('6*a'), [err(E('3*a'), 'Rayon pris pour un diamètre', 'Le segment traverse chaque cercle en entier : compte un diamètre par cercle.'), err(E('4*a'), 'Distance entre les centres', 'C\'est la distance entre $A$ et $C$ : il manque un rayon de chaque côté.'),
                                   err(E('2*a'), 'Un seul cercle', 'C\'est le diamètre d\'un seul cercle : il y en a trois.')])],
                  ['Le segment $[EF]$ est formé de trois diamètres mis bout à bout.', 'Un diamètre mesure $2\\times{{a}}={{eval:2*a}}~\\unit{cm}$', '$EF=3\\times{{eval:2*a}}={{eval:6*a}}~\\unit{cm}$'], HL),
        variation(f'Le grand cercle a pour centre $O$ et passe par $B$. Le petit cercle a pour centre $A$ et pour diamètre $[OB]$. {ECH}\n\n' + DEDANS + f'\n\nLe **diamètre** du grand cercle mesure ${{{{eval:4*a}}}}{CM}$.\n\n$AB=?{CM}$', [var('a', '2..9')],
                  [case('{{a}}', [err(E('2*a'), 'Rayon du grand cercle', 'C\'est la longueur $OB$, le rayon du grand cercle : on cherche le rayon du petit.'), err(E('4*a'), 'Diamètre du grand cercle', 'C\'est le diamètre du grand cercle : il faut encore deux étapes.')])],
                  ['$[OB]$ est un rayon du grand cercle : $OB={{eval:4*a}}\\div2={{eval:2*a}}~\\unit{cm}$', '$[OB]$ est un diamètre du petit cercle, et $[AB]$ est un rayon : $AB={{eval:2*a}}\\div2={{a}}~\\unit{cm}$'], HL)],
       [{'a': 7, 'b': 4}, {'a': 4}, {'a': 3}], delay=90)

# --- Objectif 18 : vie courante -----------------------------------------------------------------------------
T18 = 'Résoudre un problème de la vie courante avec des distances à un point : cas '


def km(x, u='km'):
    return f'${E(f"({x})/10", "d")}~\\unit{{{u}}}$'


def portee(debut, question, noms, prefixe, unite, ordre, trop, etape, diam=False):
    """p : assez près ; q : près aussi ; l : un peu trop loin ; d : entre le rayon et le diamètre."""
    L = {'p': '10*r-x', 'q': '10*r-y', 'l': '10*r+z', 'd': '20*r-x'}
    justes = [i for i, g in enumerate(ordre) if g in 'pq']
    msg = {'l': ('Trop loin', trop), 'd': ('Diamètre pris pour le rayon', 'Compare avec la distance au centre, c\'est-à-dire le rayon, pas avec le diamètre.')}
    bons = ' et '.join(noms[i] for i in justes)
    return cocher(debut + '\n\n' + '\n'.join(f'- {prefixe}{nom} : {km(L[g], unite)}' for nom, g in zip(noms, ordre)) + '\n\n' + question, [f'{prefixe}{nom}' for nom in noms], justes,
                  {i: msg[g] for i, g in enumerate(ordre) if g in msg}, [var('r', '4..9'), var('x', '2..9'), var('y', '11..25'), var('z', '2..9')],
                  [etape, f'On garde donc {bons}.'], 'La zone atteinte est un disque : quel est son rayon ?', melanger=False)


J18 = {'r': 6, 'x': 4, 'y': 13, 'z': 5}
modele('O18a-une-condition', T18 + '1', 'Une seule condition : portée d\'une antenne, jet d\'eau, corde.', PB,
       [portee('Une antenne envoie un signal jusqu\'à ${{r}}~\\unit{km}$ autour d\'elle. Voici la distance de quatre villages à l\'antenne.', 'Coche **tous** les villages qui reçoivent le signal.', ['Arbois', 'Belval', 'Corbel', 'Dormans'], '', 'km', 'pldq',
               'Un de tes villages est plus loin que la portée de l\'antenne.', 'Un village reçoit le signal s\'il est à ${{r}}~\\unit{km}$ de l\'antenne ou moins.'),
        portee('Un jet d\'eau tournant arrose un disque de **diamètre** ${{eval:2*r}}~\\unit{m}$. Voici la distance de quatre plantes au jet d\'eau.', 'Coche **toutes** les plantes arrosées.', ['le rosier', 'le lilas', 'la menthe', 'le houx'], '', 'm', 'dqpl',
               'Une de tes plantes est plus loin que le rayon du disque arrosé.', 'Le jet d\'eau est au centre : le rayon du disque arrosé est ${{eval:2*r}}\\div2={{r}}~\\unit{m}$. On garde les plantes situées à ${{r}}~\\unit{m}$ ou moins.'),
        portee('Une chèvre est attachée à un piquet par une corde de ${{r}}~\\unit{m}$. Voici la distance de quatre touffes d\'herbe au piquet.', 'Coche **toutes** les touffes que la chèvre peut atteindre.', ['la touffe 1', 'la touffe 2', 'la touffe 3', 'la touffe 4'], '', 'm', 'lpqd',
               'Une de tes touffes est plus loin du piquet que la longueur de la corde.', 'La chèvre atteint tout ce qui est à ${{r}}~\\unit{m}$ du piquet ou moins.')],
       [J18] * 3, delay=60)


def deux_conditions(debut, question, u1, u2, lieu, unite, r, s, ordre, etape):
    """Première distance plus petite que r, seconde plus grande que s. o, k : les deux ; a : la première seulement ; b : la seconde seulement."""
    L = {'o': (f'10*{r}-x', f'10*{s}+y'), 'k': (f'10*{r}-y', f'10*{s}+z'), 'a': (f'10*{r}-z', f'10*{s}-x'), 'b': (f'10*{r}+x', f'10*{s}+y+z')}
    justes = [i for i, g in enumerate(ordre) if g in 'ok']
    msg = {'a': ('Seconde condition oubliée', 'Un de tes choix est trop proche : vérifie aussi la seconde condition.'), 'b': ('Première condition oubliée', 'Un de tes choix est trop loin : vérifie aussi la première condition.')}
    noms = [f'{lieu} {c}' for c in 'ABCD']
    return cocher(debut + '\n\n' + '\n'.join(f'- {nom} : {u1} à {km(L[g][0], unite)}, {u2} à {km(L[g][1], unite)}' for nom, g in zip(noms, ordre)) + '\n\n' + question, noms, justes,
                  {i: msg[g] for i, g in enumerate(ordre) if g in msg}, [var('x', '2..9'), var('y', '3..14'), var('z', '5..15')],
                  [etape, 'On garde donc ' + ' et '.join(('l\'' if lieu[0] == 'e' else 'le ') + noms[i] for i in justes) + '.'], 'Élimine d\'abord tout ce qui ne vérifie pas la première condition, puis regarde la seconde.', melanger=False)


J18b = {'x': 4, 'y': 8, 'z': 11}
modele('O18b-deux-conditions', T18 + '2', 'Deux conditions à la fois ; piège : n\'en vérifier qu\'une.', PB,
       [deux_conditions('On cherche un terrain de camping à **moins de** $5~\\unit{km}$ du lac et à **plus de** $2~\\unit{km}$ de l\'autoroute.', 'Coche **tous** les terrains qui conviennent.', 'lac', 'autoroute', 'terrain', 'km', 5, 2, 'boak',
                        'On garde les terrains qui sont à la fois à moins de $5~\\unit{km}$ du lac et à plus de $2~\\unit{km}$ de l\'autoroute.'),
        deux_conditions('On veut installer une ruche à **moins de** $9~\\unit{m}$ du point d\'eau et à **plus de** $6~\\unit{m}$ de la maison.', 'Coche **tous** les emplacements qui conviennent.', 'eau', 'maison', 'emplacement', 'm', 9, 6, 'okba',
                        'On garde les emplacements qui sont à la fois à moins de $9~\\unit{m}$ de l\'eau et à plus de $6~\\unit{m}$ de la maison.'),
        deux_conditions('Pour un jeu, un plot doit être à **moins de** $7~\\unit{m}$ du but et à **plus de** $3~\\unit{m}$ du mur.', 'Coche **tous** les plots bien placés.', 'but', 'mur', 'plot', 'm', 7, 3, 'aobk',
                        'On garde les plots qui sont à la fois à moins de $7~\\unit{m}$ du but et à plus de $3~\\unit{m}$ du mur.')],
       [J18b] * 3, delay=75)
