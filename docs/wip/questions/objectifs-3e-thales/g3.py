"""Écrit les 9 modèles neufs du groupe « Dire si deux droites sont parallèles » (objectifs 9 à 12).

Usage : python3 docs/wip/questions/objectifs-3e-thales/g3.py scripts/questions/3-objectifs-thales-paralleles
AM = p, AB = g, AN = r, AC = s ; les figures sont tracées avec les vrais quotients p/g et r/s.
"""
import sys

from commun import *  # noqa: F403
from commun import _cote

modele = groupe(sys.argv[1], RECI, G)


T = '\\times'
RS, SS = E('r', 'd'), E('s', 'd')


def croix(noms, g, egaux):
    """« AM×AC = … et AB×AN = …, donc les quotients … »"""
    a, b, c, m, n = noms
    return (f'${a}{m}{T} {a}{c}={{{{p}}}}{T}{SS}={E("p*s", "d")}$ et ${a}{b}{T} {a}{n}={g}{T}{RS}={E(G_VAL + "*r", "d")}$, '
            f'donc les quotients ${q(a + m, a + b)}$ et ${q(a + n, a + c)}$ {"sont égaux" if egaux else "ne sont pas égaux"}.')


G_VAL = 'g'

# --- Objectif 9 : deux quotients sont-ils égaux ? ----------------------------------------------------------------
H9 = 'Calcule les deux produits en croix : les quotients sont égaux exactement quand ces produits sont égaux.'


def egaux(noms, variables, oui, conditions, message, jeu=None):
    a, b, c, m, n = noms
    P, Gd, R, S = a + m, a + b, a + n, a + c
    return qcm(donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, RS), (S, SS)) + f'\n\nLes quotients ${q(P, Gd)}$ et ${q(R, S)}$ sont-ils égaux ?',
               ['Oui', 'Non'], 0 if oui else 1, {1 if oui else 0: message}, variables,
               ['On compare les produits en croix.', croix(noms, '{{g}}', oui)], H9, conditions)


PG = [var('g', '5..12'), var('p', '2..9')]
ENTRE = ['p/g >= 0.3', 'p/g <= 0.8']
NON_TORT = ('Non à tort', 'Calcule les deux produits en croix : ils sont égaux.')
ECART = ('Mêmes écarts', 'Les deux différences sont égales, mais cela ne rend pas les quotients égaux : compare les produits en croix.')
OUI_TORT = ('Oui à tort', 'Calcule les deux produits en croix : ils sont différents.')
ARRONDI = ('Valeurs arrondies', 'Les deux quotients sont proches, mais une valeur arrondie ne suffit pas : compare les produits en croix.')
modele('O9a-quotients-simples', 'Deux quotients de longueurs sont-ils égaux ? cas 1', 'Quotients simples, égaux ou non.', '3-055', [
    egaux(L1, [*PG, var('h', '2|3|5|6'), var('r', 'eval:p*h/2'), var('s', 'eval:g*h/2')], True, [*ENTRE, 'h != 2'], NON_TORT),
    egaux(L2, [*PG, var('t', '2..5'), var('r', 'eval:p+t'), var('s', 'eval:g+t')], False, ENTRE, ECART),
    egaux(L3, [*PG, var('h', '3|4|5'), var('r', 'eval:p*h/2'), var('s', 'eval:g*h/2')], True, ENTRE, NON_TORT),
    egaux(L4, [*PG, var('h', '2|3'), var('r', 'eval:p*h'), var('s', 'eval:g*h-g+p+1')], False, [*ENTRE, 'p*s != g*r', 's > r', 'abs(p/g-r/s) >= 0.05'], OUI_TORT),
], [{'g': 6, 'p': 4, 'h': 3}, {'g': 7, 'p': 3, 't': 2}, {'g': 8, 'p': 5, 'h': 4}, {'g': 9, 'p': 4, 'h': 2}], delay=60)
PER = [var('g', '6|7|9|11'), var('p', '2..8'), var('h', '11|12|13|14|15|16|17')]
PROCHE = [*ENTRE, 'gcd(p,g) == 1', 'p*s != g*r']
modele('O9b-quotients-proches', 'Deux quotients de longueurs sont-ils égaux ? cas 2', 'Quotients proches : les arrondis trompent.', '3-055', [
    egaux(L1, [*PER, var('r', 'eval:p*h/10+0.1'), var('s', 'eval:g*h/10')], False, PROCHE, ARRONDI),
    egaux(L2, [*PER, var('r', 'eval:p*h/10'), var('s', 'eval:g*h/10')], True, [*ENTRE, 'gcd(p,g) == 1'], NON_TORT),
    egaux(L3, [*PER, var('r', 'eval:p*h/10'), var('s', 'eval:g*h/10+0.1')], False, PROCHE, ARRONDI),
    egaux(L4, [*PER, var('r', 'eval:p*h/10'), var('s', 'eval:g*h/10')], True, [*ENTRE, 'gcd(p,g) == 1'], NON_TORT),
], [{'g': 7, 'p': 5, 'h': 13}, {'g': 9, 'p': 4, 'h': 12}, {'g': 11, 'p': 5, 'h': 15}, {'g': 7, 'p': 3, 'h': 14}], delay=90)

# --- Objectifs 10 et 11 : les droites sont-elles parallèles ? ----------------------------------------------------
OUI, CONTRA, ORDRE = 0, 1, 2
CHOIX = ['Oui, d\'après la réciproque du théorème de Thalès', 'Non, d\'après la contraposée du théorème de Thalès', 'Non, les points ne sont pas alignés dans le même ordre']
H10 = 'Regarde d\'abord l\'ordre des points sur les deux droites. Puis compare les quotients avec les produits en croix.'
H10B = 'Il manque la longueur d\'un côté du grand triangle : calcule-la d\'abord. Puis compare les quotients avec les produits en croix.'
PB = ('Points mal ordonnés, à tort', 'Regarde la figure : les points sont bien alignés dans le même ordre sur les deux droites.')


def place(noms, papillon):
    a, b, c, m, n = noms
    if papillon:
        return f'Le point ${a}$ est sur les segments $[{b}{m}]$ et $[{c}{n}]$ tracés ci-dessous.'
    return situation(noms)


MEME = 'L\'ordre des points est donc le même sur les deux droites.'


def meme_ordre(noms):
    a, b, c, m, n = noms
    return f'Les points ${m}$ et ${n}$ sont sur les côtés $[{a}{b}]$ et $[{a}{c}]$ du grand triangle. ' + MEME


def meme_ordre_pap(noms):
    a, b, c, m, n = noms
    return f'Le point ${a}$ est entre ${m}$ et ${b}$ sur une droite, et entre ${n}$ et ${c}$ sur l\'autre. ' + MEME


def droites(noms, positions, papillon, oui, variables, conditions, entier=False, piege=False):
    """`entier` : AB n'est pas donné (MB l'est, lettre t) ; `piege` : AM/MB et AN/AC sont égaux."""
    a, b, c, m, n = noms
    P, Gd, R, S = a + m, a + b, a + n, a + c
    lignes = donnees((P, '{{p}}'), (m + b, '{{t}}') if entier else (Gd, '{{g}}'), (R, RS), (S, SS))
    enonce = (place(noms, papillon) + '\n\n' + figure(noms, positions, '{{p}}/{{g}}', papillon, kn=f'{RS}/{SS}') + '\n\n' + lignes
              + f'\n\nLes droites $({m}{n})$ et $({b}{c})$ sont-elles parallèles ?')
    if oui:
        faux = ('Contraposée à tort', (f'{m}{b} n\'est pas un côté du triangle {a}{b}{c} : calcule {Gd}, puis compare les produits en croix.' if entier
                                       else 'Calcule les produits en croix : les quotients sont égaux.'))
    else:
        faux = ('Réciproque à tort', (f'{m}{b} n\'est pas un côté du triangle {a}{b}{c} : calcule {Gd}, puis compare les produits en croix.' if entier
                                      else 'Calcule les produits en croix : les quotients ne sont pas égaux.'))
    etapes = [meme_ordre_pap(noms) if papillon else meme_ordre(noms)]
    if entier:
        etapes.append(f'${Gd}={m}{b}-{P}={{{{t}}}}-{{{{p}}}}={{{{g}}}}~\\unit{{cm}}$.' if papillon else f'${Gd}={P}+{m}{b}={{{{p}}}}+{{{{t}}}}={{{{g}}}}~\\unit{{cm}}$.')
    etapes += [croix(noms, '{{g}}', oui), f'D\'après la {"réciproque" if oui else "contraposée"} du théorème de Thalès, les droites $({m}{n})$ et $({b}{c})$ {"sont" if oui else "ne sont pas"} parallèles.']
    return qcm(enonce, CHOIX, OUI if oui else CONTRA, {(CONTRA if oui else OUI): faux, ORDRE: PB}, variables, etapes, H10B if entier else H10, conditions)


H = var('h', '2|3|5')
VOUI = [*PG, H, var('r', 'eval:p*h/4'), var('s', 'eval:g*h/4')]
VNON = [*PG, H, var('z', '-1|1'), var('r', 'eval:p*h/4'), var('s', 'eval:g*h/4+z/2')]
CNON = [*ENTRE, 'r/s <= 0.85', 'abs(p/g-r/s) >= 0.03', 'abs(p/g-r/s) <= 0.15']
J1 = [{'g': 10, 'p': 6, 'h': 3}, {'g': 8, 'p': 4, 'h': 3, 'z': 1}, {'g': 9, 'p': 4, 'h': 5}, {'g': 12, 'p': 7, 'h': 2, 'z': -1}]


def quatre(poses, papillon):
    return [droites(L1, poses[0], papillon, True, VOUI, ENTRE), droites(L2, poses[1], papillon, False, VNON, CNON),
            droites(L3, poses[2], papillon, True, VOUI, ENTRE), droites(L4, poses[3], papillon, False, VNON, CNON)]


def entiers(poses, papillon):
    """AB = p + t (emboîtés) ou t − p (papillon) ; deux « oui », un piège (AM/MB = AN/AC), un « non » proche."""
    t = [var('p', '2..6'), var('t', '6..16' if papillon else '3..9'), var('g', 'eval:t-p' if papillon else 'eval:p+t')]
    h = var('h', '2|3|4|5')
    oui = [*t, h, var('r', 'eval:p*h/4'), var('s', 'eval:g*h/4')]
    piege = [*t, h, var('r', 'eval:p*h/4'), var('s', 'eval:t*h/4')]
    non = [*t, h, var('z', '-1|1'), var('r', 'eval:p*h/4'), var('s', 'eval:g*h/4+z/2')]
    cp = [*ENTRE, 'h != 4', 'r/s >= 0.25', 'r/s <= 0.8', 's/g >= 0.5', 's/g <= 1.4']
    cn = [*CNON, 'p/t != r/s']
    return [droites(L1, poses[0], papillon, True, oui, ENTRE, True), droites(L2, poses[1], papillon, False, piege, cp, True, True),
            droites(L3, poses[2], papillon, True, oui, ENTRE, True), droites(L4, poses[3], papillon, False, non, cn, True)]


modele('O10a-emboites-quatre-longueurs', 'Droites parallèles ou non, triangles emboîtés : cas 1', 'Les quatre longueurs utiles sont données.', '3-055',
       quatre([EMB[0], EMB[1], EMB[2], EMB[3]], False), J1, delay=120)
modele('O10b-emboites-cote-entier', 'Droites parallèles ou non, triangles emboîtés : cas 2', 'Un côté entier à calculer d\'abord.', '3-055',
       entiers([EMB[1], EMB[2], EMB[3], EMB[0]], False),
       [{'p': 4, 't': 6, 'h': 3}, {'p': 3, 't': 6, 'h': 5}, {'p': 5, 't': 3, 'h': 5}, {'p': 4, 't': 4, 'h': 3, 'z': 1}], delay=150)
modele('O11a-papillon-quatre-longueurs', 'Droites parallèles ou non, papillon : cas 1', 'Les quatre longueurs utiles sont données.', '3-055',
       quatre([PAP[2], PAP[0], PAP[3], PAP[1]], True), J1, delay=120)
modele('O11b-papillon-cote-entier', 'Droites parallèles ou non, papillon : cas 2', 'Un côté entier à calculer d\'abord.', '3-055',
       entiers([PAP[1], PAP[3], PAP[0], PAP[2]], True),
       [{'p': 4, 't': 14, 'h': 3}, {'p': 3, 't': 9, 'h': 3}, {'p': 5, 't': 13, 'h': 5}, {'p': 4, 't': 12, 'h': 3, 'z': 1}], delay=150)


def faux_papillon(noms, positions):
    """M entre A et B, mais A entre N et C : quotients égaux, droites non parallèles."""
    a, b, c, m, n = noms
    A, B, C = positions
    ub, uc = [B[i] - A[i] for i in (0, 1)], [C[i] - A[i] for i in (0, 1)]
    k = '{{p}}/{{g}}'

    def perp(u, vers, signe):
        d = [u[1], -u[0]]
        return _cote(*(d if (d[0] * vers[0] + d[1] * vers[1]) * signe > 0 else [-d[0], -d[1]]))
    pl = {a: perp(uc, ub, -1), b: _cote(*ub), c: _cote(*uc), m: perp(ub, uc, 1), n: _cote(-uc[0], -uc[1])}
    f = [f'{x} = point({X[0]}, {X[1]}, etiquette="{pl[x]}")' for x, X in ((a, A), (b, B), (c, C))]
    f.append(f'{m} = point({A[0]} + ({k})*({round(ub[0], 3)}), {A[1]} + ({k})*({round(ub[1], 3)}), etiquette="{pl[m]}")')
    f.append(f'{n} = point({A[0]} - ({k})*({round(uc[0], 3)}), {A[1]} - ({k})*({round(uc[1], 3)}), etiquette="{pl[n]}")')
    f += [f'segment({a}, {b})', f'segment({n}, {c})', f'segment({b}, {c})', f'segment({m}, {n})']
    fig = ('```figure\nfenetre: 0 ; 10 ; 0 ; 6.6\n' + f'description: {m} sur [{a}{b}], {a} sur [{n}{c}], segments [{b}{c}] et [{m}{n}].\n---\n' + '\n'.join(f) + '\n```')
    P, Gd, R, S = a + m, a + b, a + n, a + c
    return qcm(f'Le point ${m}$ est sur le segment $[{a}{b}]$ et le point ${a}$ est sur le segment $[{n}{c}]$ de la figure.\n\n' + fig + '\n\n'
               + donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, RS), (S, SS)) + f'\n\nLes droites $({m}{n})$ et $({b}{c})$ sont-elles parallèles ?',
               CHOIX, ORDRE,
               {OUI: ('Ordre des points oublié', f'Les quotients sont égaux, mais cela ne suffit pas : {m} est entre {a} et {b}, alors que {n} n\'est pas entre {a} et {c}.'),
                CONTRA: ('Contraposée à tort', 'Les quotients sont égaux : ce n\'est pas eux qui permettent de répondre. Regarde l\'ordre des points sur les deux droites.')},
               VOUI, [croix(noms, '{{g}}', True),
                      f'Mais ${m}$ est entre ${a}$ et ${b}$, alors que ${n}$ n\'est pas entre ${a}$ et ${c}$ sur la figure. Les points ne sont donc pas alignés dans le même ordre.',
                      f'Les droites $({m}{n})$ et $({b}{c})$ ne sont donc pas parallèles.'], H10, ENTRE)


modele('O11c-papillon-ordre', 'Droites parallèles ou non, papillon : cas 3', 'Quotients égaux, mais points dans un autre ordre.', '3-055',
       [faux_papillon(L1, PAP[0]), faux_papillon(L2, PAP[1]), faux_papillon(L3, PAP[2]), faux_papillon(L4, PAP[3])],
       [{'g': 10, 'p': 6, 'h': 3}, {'g': 8, 'p': 4, 'h': 3}, {'g': 9, 'p': 4, 'h': 5}, {'g': 12, 'p': 7, 'h': 2}], delay=90)

# --- Objectif 12 : quelle propriété ? ----------------------------------------------------------------------------
PROP = ['Le théorème de Thalès', 'La réciproque du théorème de Thalès', 'La contraposée du théorème de Thalès', 'Le théorème de Pythagore']
H12 = 'Que cherche-t-on : une longueur, ou savoir si des droites sont parallèles ? Et que sait-on déjà ?'
SERT = 'La réciproque et la contraposée servent à dire si des droites sont parallèles, pas à calculer une longueur.'
RECT = ((1, 1), (8.6, 1), (8.6, 5.6))


def longueur(noms, positions, papillon, juste, info, lignes, cherche, variables, conditions, pourquoi, k, plus=()):
    autre = {0: ('Pythagore à tort', 'Le théorème de Pythagore demande un triangle rectangle dont on connaît deux côtés.'),
             3: ('Thalès à tort', 'Regarde les longueurs connues : pour écrire l\'égalité de Thalès, il en manque.')}[juste]
    return qcm(place(noms, papillon) + ' ' + info + '\n\n' + figure(noms, positions, k, papillon, plus=plus) + '\n\n' + lignes
               + f'\n\nOn cherche la longueur ${cherche}$ de la figure. Quelle propriété utiliser ?', PROP, juste,
               {3 - juste: autre, 1: ('Réciproque à tort', SERT), 2: ('Contraposée à tort', SERT)}, variables, pourquoi, H12, conditions)


def carre(noms):
    a, b, c, *_ = noms
    return [f'angle({a}, {b}, {c}, marque="carre")']


def th(noms, cherche):
    _, b, c, m, n = noms
    return ['On cherche une longueur.', f'On sait que les droites $({m}{n})$ et $({b}{c})$ sont parallèles, et on connaît trois longueurs des triangles : le théorème de Thalès donne ${cherche}$ par un produit en croix.']


def py(noms):
    a, b, c, *_ = noms
    return ['On cherche une longueur.', f'Le triangle ${a}{b}{c}$ est rectangle en ${b}$ et on connaît deux de ses côtés : le théorème de Pythagore donne le troisième côté.']


VL = [*PG, var('s', '4..12')]
VP = [var('g', '6..12'), var('s', '3..7')]
CP = ['s/g >= 0.45', 's/g <= 0.8']
modele('O12a-propriete-longueur', 'Quelle propriété utiliser avec deux triangles ? cas 1', 'On cherche une longueur : Thalès ou Pythagore.', '3-055', [
    longueur(L1, EMB[0], False, 0, paralleles(L1), donnees(('AM', '{{p}}'), ('AB', '{{g}}'), ('BC', '{{s}}')), 'MN', VL, [*ENTRE, 's/g >= 0.5', 's/g <= 1.2'], th(L1, 'MN'), '{{p}}/{{g}}'),
    longueur(L2, RECT, False, 3, paralleles(L2) + ' Le triangle $RST$ est rectangle en $S$ (angle marqué).', donnees(('RS', '{{g}}'), ('ST', '{{s}}')),
             'RT', VP, CP, py(L2), '0.6', carre(L2)),
    longueur(L3, PAP[0], True, 0, paralleles(L3), donnees(('OF', '{{p}}'), ('OK', '{{g}}'), ('OL', '{{s}}')), 'OG', VL, [*ENTRE, 's/g >= 0.5', 's/g <= 1.2'], th(L3, 'OG'), '{{p}}/{{g}}'),
    longueur(L4, RECT, False, 0, paralleles(L4) + ' Le triangle $DAC$ est rectangle en $A$ (angle marqué).', donnees(('DH', '{{p}}'), ('DA', '{{g}}'), ('AC', '{{s}}')), 'HJ',
             [*PG, var('s', '3..7')], [*ENTRE, *CP], th(L4, 'HJ'), '{{p}}/{{g}}', carre(L4)),
], [{'g': 10, 'p': 4, 's': 8}, {'g': 8, 's': 6}, {'g': 9, 'p': 6, 's': 7}, {'g': 10, 'p': 6, 's': 5}], delay=60)

H12B = 'On veut savoir si des droites sont parallèles : compare les deux quotients pour choisir entre la réciproque et la contraposée.'


def propriete(noms, positions, papillon, oui):
    a, b, c, m, n = noms
    P, Gd, R, S = a + m, a + b, a + n, a + c
    juste = 1 if oui else 2
    return qcm(place(noms, papillon) + '\n\n' + figure(noms, positions, '{{p}}/{{g}}', papillon, kn=f'{RS}/{SS}') + '\n\n'
               + donnees((P, '{{p}}'), (Gd, '{{g}}'), (R, RS), (S, SS))
               + f'\n\nOn veut savoir si les droites $({m}{n})$ et $({b}{c})$ sont parallèles. Quelle propriété utiliser ?', PROP, juste,
               {0: ('Théorème à tort', 'Le théorème de Thalès part de droites parallèles. Ici, on ne sait pas encore si elles le sont.'),
                3 - juste: (('Contraposée à tort', 'Calcule les produits en croix : les quotients sont égaux.') if oui else ('Réciproque à tort', 'Calcule les produits en croix : les quotients ne sont pas égaux.')),
                3: ('Pythagore à tort', 'Le théorème de Pythagore parle d\'un triangle rectangle : il ne dit pas si des droites sont parallèles.')},
               VOUI if oui else VNON,
               ['On veut savoir si des droites sont parallèles : on compare les quotients.', croix(noms, '{{g}}', oui),
                'C\'est la réciproque qui prouve que les droites sont parallèles.' if oui else 'C\'est la contraposée qui prouve que les droites ne sont pas parallèles.'],
               H12B, ENTRE if oui else CNON)


modele('O12b-propriete-paralleles', 'Quelle propriété utiliser avec deux triangles ? cas 2', 'Droites parallèles ou non : réciproque ou contraposée.', '3-055',
       [propriete(L1, PAP[3], True, True), propriete(L2, EMB[3], False, False), propriete(L3, EMB[1], False, True), propriete(L4, PAP[1], True, False)], J1, delay=120)
