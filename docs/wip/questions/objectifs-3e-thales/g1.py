"""Écrit les 8 modèles neufs du groupe « Reconnaître une situation de Thalès » (objectifs 1 à 4).

Usage : python3 docs/wip/questions/objectifs-3e-thales/g1.py scripts/questions/3-objectifs-thales-reconnaitre
Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (`places.json`), relevée par places.py.
"""
import json
import os
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], LONG, G)

# --- Objectif 1 : peut-on utiliser le théorème ? ---------------------------------------------------------------
OUI, RIEN, NON = 0, 1, 2


def peut_on(noms, positions, papillon, donnee, juste, pourquoi, hint, **fig):
    a, b, c, m, n = noms
    d = f'$({m}{n})$ et $({b}{c})$'
    messages = {
        OUI: ('Oui à tort', 'Le théorème de Thalès demande deux droites parallèles : la figure ne suffit pas, il faut que l\'énoncé permette de le savoir.' if juste == RIEN
              else 'Le théorème de Thalès demande deux droites parallèles : ici, l\'énoncé permet de voir qu\'elles ne le sont pas.'),
        RIEN: ('Rien ne le dit, à tort', 'Relis l\'énoncé : une information permet de savoir si ces droites sont parallèles.'),
        NON: ('Non parallèles à tort', 'Relis l\'énoncé : rien ne dit que ces droites se coupent.' if juste == RIEN else 'Relis l\'énoncé : ces droites sont bien parallèles.'),
    }
    enonce = (situation(noms, papillon) + ' ' + donnee).strip() + '\n\n' + figure(noms, positions, papillon=papillon, **fig)
    return qcm(enonce + f'\n\nPeut-on utiliser le théorème de Thalès dans les triangles ${a}{m}{n}$ et ${a}{b}{c}$ ?',
               ['Oui', f'Non, rien ne dit que les droites {d} sont parallèles', f'Non, les droites {d} ne sont pas parallèles'],
               juste, {i: t for i, t in messages.items() if i != juste}, [], pourquoi, hint)


H1 = 'Le théorème de Thalès demande deux droites parallèles. Cherche cette information dans l\'énoncé, pas sur la figure.'
REGLE = 'Le théorème de Thalès demande deux droites sécantes, coupées par deux droites **parallèles**.'
ABSENT = 'L\'énoncé ne dit pas que les droites sont parallèles, et rien ne permet de le prouver. Elles en ont l\'air sur la figure, mais cela ne suffit pas : on ne peut pas utiliser le théorème.'
modele('O1a-parallelisme-donne', 'Peut-on utiliser le théorème de Thalès ? cas 1', 'Le parallélisme est donné, absent, ou faux.', '3-022', [
    peut_on(L1, EMB[0], False, paralleles(L1), OUI, [REGLE, 'L\'énoncé dit que $(MN)$ et $(BC)$ sont parallèles : on peut utiliser le théorème.'], H1),
    peut_on(L2, PAP[1], True, paralleles(L2), OUI, [REGLE, 'L\'énoncé dit que $(UV)$ et $(ST)$ sont parallèles : on peut utiliser le théorème.'], H1),
    peut_on(L3, EMB[2], False, '', RIEN, [REGLE, ABSENT], H1),
    peut_on(L4, PAP[0], True, '', RIEN, [REGLE, ABSENT], H1),
    peut_on(L1, EMB[1], False, 'Les droites $(MN)$ et $(BC)$ se coupent en un point qui n\'est pas sur la figure.', NON,
            [REGLE, 'Les droites $(MN)$ et $(BC)$ se coupent, donc elles ne sont pas parallèles : on ne peut pas utiliser le théorème.'], H1),
], [{}] * 5, delay=45)

H1B = 'Les droites sont-elles parallèles ? Pense aux droites perpendiculaires à une même droite et aux paires d\'angles.'
RECT = ((1, 1), (9, 1), (9, 5.6))
PRESQUE = ((1, 1), (9, 1), (8.5, 5.6))


def droit(noms, *sommets):
    a, b, c, m, n = noms
    return [f'angle({a}, {b}, {c}, marque="carre")' if s == b else f'angle({a}, {m}, {n}, marque="carre")' for s in sommets]


NPRES = 'N = point(5.8, 3.944, etiquette="haut-gauche")'


def presque():
    v = peut_on(L1, PRESQUE, False, 'L\'angle $\\widehat{ABC}$ mesure $84°$ et l\'angle $\\widehat{AMN}$ est droit.', NON,
                ['Les angles $\\widehat{AMN}$ et $\\widehat{ABC}$ sont des angles correspondants.',
                 'L\'un mesure $90°$ et l\'autre $84°$ : ils ne sont pas égaux, donc $(MN)$ et $(BC)$ ne sont pas parallèles. On ne peut pas utiliser le théorème.'],
                H1B, plus=droit(L1, 'M'))
    lignes = v['statement'].split('\n')
    v['statement'] = '\n'.join(NPRES if x.startswith('N = point') else x for x in lignes)
    return v


modele('O1b-parallelisme-a-deduire', 'Peut-on utiliser le théorème de Thalès ? cas 2', 'Le parallélisme se déduit, ou non, d\'angles.', '3-022', [
    peut_on(L2, RECT, False, 'Les droites $(UV)$ et $(ST)$ sont toutes les deux perpendiculaires à la droite $(RS)$ de la figure.', OUI,
            ['Les droites $(UV)$ et $(ST)$ sont perpendiculaires à $(RS)$, donc elles sont parallèles.', 'On peut utiliser le théorème de Thalès.'],
            H1B, plus=droit(L2, 'S', 'U')),
    peut_on(L3, PAP[1], True, 'Les angles $\\widehat{OKL}$ et $\\widehat{OFG}$ mesurent tous les deux $68°$ (la figure n\'est pas à l\'échelle).', OUI,
            ['Les angles $\\widehat{OKL}$ et $\\widehat{OFG}$ sont alternes-internes et égaux : les droites $(FG)$ et $(KL)$ sont donc parallèles.', 'On peut utiliser le théorème de Thalès.'], H1B),
    peut_on(L4, RECT, False, 'Au point $A$, le triangle $DAC$ a un angle droit.', RIEN,
            ['On sait que $(AC)$ est perpendiculaire à $(DA)$, mais pour $(HJ)$ rien ne le dit.', 'On ne peut pas prouver que les droites sont parallèles : on ne peut pas utiliser le théorème.'],
            H1B, plus=droit(L4, 'A')),
    peut_on(L2, PAP[2], True, 'Les angles $\\widehat{SRT}$ et $\\widehat{URV}$ sont égaux.', RIEN,
            ['Les angles $\\widehat{SRT}$ et $\\widehat{URV}$ sont opposés par le sommet : ils sont toujours égaux, même quand les droites $(UV)$ et $(ST)$ ne sont pas parallèles.',
             'On ne peut pas utiliser le théorème.'], H1B),
    presque(),
    peut_on(L4, PAP[3], True, 'L\'angle $\\widehat{DAC}$ mesure $52°$ et l\'angle $\\widehat{DHJ}$ mesure $49°$ (la figure n\'est pas à l\'échelle).', NON,
            ['Les angles $\\widehat{DAC}$ et $\\widehat{DHJ}$ sont alternes-internes.', 'Ils ne sont pas égaux, donc $(HJ)$ et $(AC)$ ne sont pas parallèles : on ne peut pas utiliser le théorème.'], H1B),
], [{}] * 6, delay=60)

# --- Objectif 2 : côtés qui se correspondent -------------------------------------------------------------------


def associer(noms, positions, papillon):
    a, b, c, m, n = noms
    bloc = '```associer\ngeste: étiquettes\n' + ''.join(f'- ${x}$ -> ${y}$\n' for x, y in ((a + m, a + b), (a + n, a + c), (m + n, b + c))) + f'- -> ${m}{b}$\n- -> ${n}{c}$\n```'
    raison = (f'${m}$ est sur la droite $({a}{b})$' if papillon else f'${m}$ est sur $[{a}{b}]$')
    raison2 = (f'${n}$ est sur la droite $({a}{c})$' if papillon else f'${n}$ est sur $[{a}{c}]$')
    return variation(situation(noms, papillon) + ' ' + paralleles(noms) + '\n\n' + figure(noms, positions, papillon=papillon)
                     + f'\n\nAssocie chaque côté du triangle ${a}{m}{n}$ au côté qui lui correspond dans le triangle ${a}{b}{c}$.\n\n' + bloc, [], [],
                     [f'Les deux triangles ont le sommet ${a}$ en commun. {raison}, donc ${a}{m}$ correspond à ${a}{b}$. {raison2}, donc ${a}{n}$ correspond à ${a}{c}$.',
                      f'Les deux côtés parallèles se correspondent : ${m}{n}$ et ${b}{c}$. Les longueurs ${m}{b}$ et ${n}{c}$ ne sont pas des côtés de ces triangles.'],
                     f'Les deux triangles ont le sommet ${a}$ en commun. Pars de ${a}$ : sur quelle droite es-tu ? Les côtés parallèles se correspondent aussi.')


# Places affichées des étiquettes AB, AC, BC, puis des deux intrus : relevées par places.py
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'places.json')
PLACES = json.load(open(_p)) if os.path.exists(_p) else {'O2a': [None] * 4, 'O2b': [None] * 4}


def specs_associer(cle):
    specs = []
    for vi, places in enumerate(PLACES[cle]):
        if places:
            ab, ac, bc, mb, _ = map(str, places)
            specs += [spec('juste', vi, [ab, ac, bc], 'correct', {}), spec('Erreur : AB et AC échangés', vi, [ac, ab, bc], 'incorrect', {}),
                      spec('Erreur : un morceau pris pour AB', vi, [mb, ac, bc], 'incorrect', {})]
    return specs


modele('O2a-cotes-correspondants-emboites', 'Trouver les côtés qui se correspondent : cas 1', 'Triangles emboîtés.', '3-059',
       [associer(L1, EMB[2], False), associer(L2, EMB[0], False), associer(L3, EMB[3], False), associer(L4, EMB[1], False)], [{}] * 4, specs_associer('O2a'), delay=45)
modele('O2b-cotes-correspondants-papillon', 'Trouver les côtés qui se correspondent : cas 2', 'Papillon.', '3-059',
       [associer(L1, PAP[2], True), associer(L2, PAP[0], True), associer(L3, PAP[1], True), associer(L4, PAP[3], True)], [{}] * 4, specs_associer('O2b'), delay=45)

# --- Objectifs 3 et 4 : l'égalité -----------------------------------------------------------------------------


def completer(noms, positions, papillon, caches, grand_en_haut=False):
    """`caches` : pour chacun des trois quotients, True si c'est le numérateur qui est à trouver."""
    a, b, c, m, n = noms
    couples = [(a + m, a + b), (a + n, a + c), (m + n, b + c)]
    entier = {a + m: m + b, a + b: m + b, a + n: n + c, a + c: n + c}
    membres, cases, rep = [], [], []
    for i, ((petit, grand), h) in enumerate(zip(couples, caches)):
        haut, bas = (grand, petit) if grand_en_haut else (petit, grand)
        trou, visible = (haut, bas) if h else (bas, haut)
        membres.append(q('?', bas) if h else q(haut, '?'))
        rep.append(trou)
        autre = couples[(i + 1) % 2][couples[i].index(trou)] if i < 2 else (a + b if trou == b + c else a + m)
        triangle = f'{a}{m}{n}' if trou == petit else f'{a}{b}{c}'
        erreurs = [err(autre, 'Mauvais côté', f'{autre} ne correspond pas à {visible} : ' + (f'cherche les deux longueurs portées par la même droite.' if i < 2 else 'les deux côtés parallèles se correspondent.'))]
        if i < 2:
            erreurs.insert(0, err(entier[trou], 'Morceau pris pour un côté', f'{entier[trou]} n\'est pas un côté du triangle {triangle}. Pars du sommet {a}.'))
        cases.append(case(trou, erreurs))
    plein = ' = '.join(q(g, p) if grand_en_haut else q(p, g) for p, g in couples)
    return variation(situation(noms, papillon) + ' ' + paralleles(noms) + '\n\n' + figure(noms, positions, papillon=papillon)
                     + '\n\nComplète l\'égalité donnée par le théorème de Thalès.\n\n$$' + ' = '.join(membres) + '$$', [], cases,
                     [f'Les triangles ${a}{m}{n}$ et ${a}{b}{c}$ ont le sommet ${a}$ en commun. Chaque quotient met un côté de l\'un avec le côté correspondant de l\'autre, toujours dans le même sens.',
                      f'$${plein}$$'],
                     f'Chaque quotient compare deux côtés qui se correspondent : l\'un dans ${a}{m}{n}$, l\'autre dans ${a}{b}{c}$, toujours dans le même ordre.'), rep


def modele_completer(nom, titre, description, liste):
    vs, retournes = [], []
    for vi, args in enumerate(liste):
        v, rep = completer(*args)
        vs.append(v)
        retournes.append(spec('juste, lettres dans l\'autre ordre', vi, [r[::-1] for r in rep], 'correct', {}))
    modele(nom, titre, description, '3-059', vs, [{}] * len(vs), retournes, delay=60)


BHB, HBH, BBH = (False, True, False), (True, False, True), (False, False, True)
modele_completer('O3a-completer-egalite-emboites', 'Écrire l\'égalité de Thalès, triangles emboîtés : cas 1', 'Trois longueurs à écrire.',
                 [(L1, EMB[0], False, BHB), (L2, EMB[2], False, HBH), (L3, EMB[1], False, BHB, True), (L4, EMB[3], False, BBH, True)])
modele_completer('O4a-completer-egalite-papillon', 'Écrire l\'égalité de Thalès, papillon : cas 1', 'Trois longueurs à écrire.',
                 [(L1, PAP[1], True, BHB), (L2, PAP[3], True, HBH), (L3, PAP[0], True, BHB, True), (L4, PAP[2], True, BBH, True)])


def cocher_egalites(noms, positions, papillon, autre_jeu=False):
    a, b, c, m, n = noms
    am, ab, an, ac, mn, bc = a + m, a + b, a + n, a + c, m + n, b + c
    if autre_jeu:
        justes = [(an, ac, mn, bc), (ac, an, ab, am)]
        faux = [((an, n + c, mn, bc), 'Morceau pris pour un côté', f'{n}{c} n\'est pas un côté du triangle {a}{b}{c} : c\'est {a}{c} qui correspond à {a}{n}.'),
                ((am, ab, bc, mn), 'Quotient retourné', f'Un des quotients est à l\'envers : à gauche, le côté de {a}{m}{n} est en haut ; à droite, il est en bas.'),
                ((an, ab, am, ac), 'Côtés échangés', f'{a}{n} et {a}{b} ne se correspondent pas : ils ne sont pas sur la même droite.')]
    else:
        justes = [(am, ab, mn, bc), (ab, am, ac, an)]
        faux = [((am, m + b, mn, bc), 'Morceau pris pour un côté', f'{m}{b} n\'est pas un côté du triangle {a}{b}{c} : c\'est {a}{b} qui correspond à {a}{m}.'),
                ((an, ac, bc, mn), 'Quotient retourné', f'Un des quotients est à l\'envers : à gauche, le côté de {a}{m}{n} est en haut ; à droite, il est en bas.'),
                ((am, ac, an, ab), 'Côtés échangés', f'{a}{m} et {a}{c} ne se correspondent pas : ils ne sont pas sur la même droite.')]

    def eg(t):
        return f'${q(t[0], t[1])} = {q(t[2], t[3])}$'
    return cocher(situation(noms, papillon) + ' ' + paralleles(noms) + '\n\n' + figure(noms, positions, papillon=papillon) + '\n\nD\'après le théorème de Thalès :',
                  [eg(t) for t in justes] + [eg(t) for t, *_ in faux], [f[1:] for f in faux], [],
                  [f'Le théorème de Thalès donne ${q(am, ab)} = {q(an, ac)} = {q(mn, bc)}$. On peut aussi retourner tous les quotients : ${q(ab, am)} = {q(ac, an)} = {q(bc, mn)}$.',
                   f'Parmi les propositions, {eg(justes[0])} et {eg(justes[1])} sont donc justes.'],
                  f'Écris d\'abord les trois quotients avec les côtés de ${a}{m}{n}$ en haut et ceux de ${a}{b}{c}$ en bas, puis compare.')


modele('O3b-cocher-egalites-emboites', 'Écrire l\'égalité de Thalès, triangles emboîtés : cas 2', 'Égalités justes à cocher.', '3-059',
       [cocher_egalites(L1, EMB[1], False), cocher_egalites(L2, EMB[3], False, True), cocher_egalites(L3, EMB[0], False), cocher_egalites(L4, EMB[2], False, True)], [{}] * 4, delay=60)
modele('O4b-cocher-egalites-papillon', 'Écrire l\'égalité de Thalès, papillon : cas 2', 'Égalités justes à cocher.', '3-059',
       [cocher_egalites(L1, PAP[0], True), cocher_egalites(L2, PAP[2], True, True), cocher_egalites(L3, PAP[3], True), cocher_egalites(L4, PAP[1], True, True)], [{}] * 4, delay=60)
