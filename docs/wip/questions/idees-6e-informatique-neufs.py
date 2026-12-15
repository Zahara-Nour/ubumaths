"""Écrit les modèles neufs du chantier idees-6e-informatique dans
scripts/questions/idees-6e-informatique-neufs/.

Phase 0 du 2026-11-29, validée par David le 2026-12-13 (toutes les recommandations ; F1 sur 6-195 ;
F5 sans point). Journal : docs/wip/idees-6e-informatique-progress.md.

- F1 « Où arrive le robot ? » (6-195) : v1 flèches et v2 avance-pivote en robot à exécuter (outil
  n° 104, l'élève touche la case d'arrivée) ; v3 sens final (dessin du robot, case choix) ; v4 « note
  la couleur » (plateau de cases colorées, une case choix par couleur notée).
- F2 « Quel tracé fait le lutin ? » (6-195) : programme Scratch, quatre tracés A à D dans une figure,
  case choix ; 3, 4 ou 5 traits.
- F5 « Écrire une formule dans un tableur » (sans point : le BO de 6e « envisage » le tableur pour les
  suites évolutives, ce n'est pas un objectif) : v1 suite évolutive (nombre), v2 à v4 formules jugées
  en les recalculant (bloc tableur, outil n° 105).

Les scènes sont tirées ici, une fois (graine fixe), vérifiées (le robot reste dans le quadrillage,
les tracés sont distincts, les erreurs prévues ne tombent jamais sur la bonne réponse), puis choisies
par une variable p dans le modèle.

Usage : python3 docs/wip/questions/idees-6e-informatique-neufs.py scripts/questions/idees-6e-informatique-neufs
"""
import json
import os
import random
import sys

DOSSIER = sys.argv[1]
PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
NOEUD = 'Algorithmique > Préalgorithmique'


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def selon(v, textes, k=0):
    """{{if:v==0|t0|{{if:v==1|t1|…}}}} ; un seul texte : lui-même."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def variation(statement, variables, steps, hint, blanks=None, conditions=None):
    """blanks absent : case posée par le bloc (robot, tableur), `blanks: []`."""
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks if blanks is not None else [], 'correction': {'steps': steps}, 'hint': hint}


def choix_case(attendue, erreurs):
    """Case choix : les erreurs prévues n'y sont pas permises (refus de checkTemplate) ; leurs
    messages passent dans le corrigé de la variation (`pieges`)."""
    return {'expectedAnswer': attendue}


def pieges(erreurs):
    """Les messages des erreurs typiques d'une case choix, en une étape du corrigé."""
    return '**Pièges.** ' + ' '.join(m for _, m, _ in erreurs)


def nb(n):
    return '$' + str(n) + '$'


# =============================================================================================
# Robot : moteur (le même que `utils/robot-moteur.ts`, à la main)
# =============================================================================================

FLECHES = {'→': (1, 0), '←': (-1, 0), '↑': (0, 1), '↓': (0, -1)}
SENS = ['haut', 'droite', 'bas', 'gauche']          # pivoter à droite : +1
VECTEUR = {'haut': (0, 1), 'droite': (1, 0), 'bas': (0, -1), 'gauche': (-1, 0)}
MOTS_FLECHE = {'→': 'vers la droite', '←': 'vers la gauche', '↑': 'vers le haut', '↓': 'vers le bas'}


def dans(c, cols, lignes):
    return 1 <= c[0] <= cols and 1 <= c[1] <= lignes


def trajet_fleches(depart, code):
    cases = [depart]
    x, y = depart
    for f in code:
        dx, dy = FLECHES[f]
        x, y = x + dx, y + dy
        cases.append((x, y))
    return cases


def trajet_ap(depart, sens, code):
    """code : liste de ('avance', n) | ('pivote', 'gauche'|'droite') ; rend cases et sens final."""
    cases = [depart]
    x, y = depart
    s = SENS.index(sens)
    for ins, arg in code:
        if ins == 'avance':
            dx, dy = VECTEUR[SENS[s]]
            for _ in range(arg):
                x, y = x + dx, y + dy
                cases.append((x, y))
        else:
            s = (s + (1 if arg == 'droite' else -1)) % 4
    return cases, SENS[s]


def ecrire_ap(code):
    return ', '.join(f'avance de {a}' if i == 'avance' else f'pivote à {a}' for i, a in code)


def case_txt(c):
    return f'{c[0]},{c[1]}'


def mots_case(c):
    return f'colonne ${c[0]}$, ligne ${c[1]}$'


# =============================================================================================
# F1 — Où arrive le robot ?
# =============================================================================================

rng = random.Random(6195)

# --- v1 flèches ---------------------------------------------------------------------------------
F1_COLS, F1_LIGNES = 7, 5


def scene_fleches():
    while True:
        n = rng.randint(4, 6)
        code = [rng.choice('→←↑↓') for _ in range(n)]
        # pas d'aller-retour immédiat, au moins deux directions, une flèche ← ou ↓
        if any(FLECHES[a][0] == -FLECHES[b][0] and FLECHES[a][1] == -FLECHES[b][1]
               for a, b in zip(code, code[1:])):
            continue
        if len(set(code)) < 2 or not ({'←', '↓'} & set(code)):
            continue
        depart = (rng.randint(1, F1_COLS), rng.randint(1, F1_LIGNES))
        cases = trajet_fleches(depart, code)
        if not all(dans(c, F1_COLS, F1_LIGNES) for c in cases):
            continue
        arrivee = cases[-1]
        if arrivee in cases[:-1]:
            continue
        # erreur typique : gauche et droite inversées, case dans le quadrillage, hors du trajet
        miroir = trajet_fleches(depart, [{'→': '←', '←': '→'}.get(f, f) for f in code])[-1]
        if miroir == arrivee or not dans(miroir, F1_COLS, F1_LIGNES) or miroir in cases:
            continue
        return {'depart': depart, 'code': code, 'cases': cases, 'arrivee': arrivee, 'miroir': miroir}


def resume_fleches(code):
    """« 2 cases vers la droite, 1 case vers le haut, … » en regroupant les flèches qui se suivent."""
    morceaux = []
    for f in code:
        if morceaux and morceaux[-1][0] == f:
            morceaux[-1][1] += 1
        else:
            morceaux.append([f, 1])
    return ', '.join(f'${n}$ case{"s" if n > 1 else ""} {MOTS_FLECHE[f]}' for f, n in morceaux)


SC_F1V1 = [scene_fleches() for _ in range(8)]


def robot_fleches(s):
    return ('```robot\nquadrillage: ' + f'{F1_COLS} x {F1_LIGNES}' + '\ndépart: '
            + f'{s["depart"][0]}, {s["depart"][1]}' + '\nexecuter: ' + ' '.join(s['code']) + '\n```')


F1_V1 = variation(
    'Le robot suit ce code, une flèche après l\'autre : chaque flèche le fait avancer d\'une case.\n\n'
    'Touche la case où il s\'arrête.\n\n```robot\nquadrillage: ' + f'{F1_COLS} x {F1_LIGNES}' + '\ndépart: '
    + selon('p', [f'{s["depart"][0]}, {s["depart"][1]}' for s in SC_F1V1]) + '\nexecuter: '
    + selon('p', [' '.join(s['code']) for s in SC_F1V1]) + '\n```',
    [var('p', f'0..{len(SC_F1V1) - 1}')],
    [selon('p', ['Le robot avance de ' + resume_fleches(s['code']) + '.' for s in SC_F1V1]),
     selon('p', ['Il s\'arrête **' + mots_case(s['arrivee']) + '**.' for s in SC_F1V1])],
    'Pose ton doigt sur le robot et déplace-le d\'une case pour chaque flèche, dans l\'ordre.',
)

SPECS_F1 = []
for i in (0, 1):
    s = SC_F1V1[i]
    SPECS_F1 += [
        spec(f'Flèches, scène {i} : arrivée {case_txt(s["arrivee"])}', 0, {'p': i}, 'correct', [case_txt(s['arrivee'])]),
        spec(f'Flèches, scène {i} : case du trajet {case_txt(s["cases"][-2])} (dernière flèche oubliée)', 0,
             {'p': i}, 'incorrect', [case_txt(s['cases'][-2])]),
        spec(f'Flèches, scène {i} : gauche et droite inversées {case_txt(s["miroir"])}', 0, {'p': i},
             'incorrect', [case_txt(s['miroir'])]),
    ]

# --- v2 avance-pivote -----------------------------------------------------------------------------
F1B_COLS, F1B_LIGNES = 8, 6


def scene_ap():
    while True:
        sens = rng.choice(SENS)
        p1, p2 = rng.choice(['gauche', 'droite']), rng.choice(['gauche', 'droite'])
        a, b, c = rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 3)
        code = [('avance', a), ('pivote', p1), ('avance', b), ('pivote', p2), ('avance', c)]
        depart = (rng.randint(1, F1B_COLS), rng.randint(1, F1B_LIGNES))
        cases, _ = trajet_ap(depart, sens, code)
        if not all(dans(x, F1B_COLS, F1B_LIGNES) for x in cases) or cases[-1] in cases[:-1]:
            continue
        inv = [('pivote', {'gauche': 'droite', 'droite': 'gauche'}[a_]) if i_ == 'pivote' else (i_, a_)
               for i_, a_ in code]
        cases_inv, _ = trajet_ap(depart, sens, inv)
        miroir = cases_inv[-1]
        # sens de départ ignoré : le robot regarde vers la droite
        autre_sens = 'droite' if sens != 'droite' else 'haut'
        ignore = trajet_ap(depart, autre_sens, code)[0][-1]
        ok = [m for m in (miroir, ignore) if m != cases[-1] and dans(m, F1B_COLS, F1B_LIGNES) and m not in cases]
        if len(ok) < 2 or miroir == ignore:
            continue
        return {'depart': depart, 'sens': sens, 'code': code, 'cases': cases, 'arrivee': cases[-1],
                'miroir': miroir, 'ignore': ignore}


SC_F1V2 = [scene_ap() for _ in range(8)]


def robot_ap(s):
    return ('```robot\nquadrillage: ' + f'{F1B_COLS} x {F1B_LIGNES}' + '\ncodage: avance-pivote\ndépart: '
            + f'{s["depart"][0]}, {s["depart"][1]}, {s["sens"]}' + '\nexecuter: ' + ecrire_ap(s['code']) + '\n```')


F1_V2 = variation(
    'Le robot regarde dans le sens de son nez. « avance de 2 » le fait avancer de $2$ cases tout droit ; '
    '« pivote à gauche » et « pivote à droite » le font tourner sur place, sans changer de case.\n\n'
    'Touche la case où il s\'arrête.\n\n```robot\nquadrillage: ' + f'{F1B_COLS} x {F1B_LIGNES}'
    + '\ncodage: avance-pivote\ndépart: '
    + selon('p', [f'{s["depart"][0]}, {s["depart"][1]}, {s["sens"]}' for s in SC_F1V2]) + '\nexecuter: '
    + selon('p', [ecrire_ap(s['code']) for s in SC_F1V2]) + '\n```',
    [var('p', f'0..{len(SC_F1V2) - 1}')],
    [selon('p', [f'Au départ, le robot regarde vers {"le " if s["sens"] in ("haut", "bas") else "la "}{s["sens"]}. '
                 'Il suit le code instruction par instruction : chaque pivot change le sens de son nez, '
                 'chaque « avance » le déplace dans ce sens.' for s in SC_F1V2]),
     selon('p', ['Il s\'arrête **' + mots_case(s['arrivee']) + '**.' for s in SC_F1V2])],
    'Le robot pivote vers SA gauche ou SA droite : tourne ta main comme lui à chaque pivot.',
)
for i in (0, 1):
    s = SC_F1V2[i]
    SPECS_F1 += [
        spec(f'Avance-pivote, scène {i} : arrivée {case_txt(s["arrivee"])}', 1, {'p': i}, 'correct', [case_txt(s['arrivee'])]),
        spec(f'Avance-pivote, scène {i} : pivots inversés {case_txt(s["miroir"])}', 1, {'p': i}, 'incorrect',
             [case_txt(s['miroir'])]),
        spec(f'Avance-pivote, scène {i} : sens de départ ignoré {case_txt(s["ignore"])}', 1, {'p': i}, 'incorrect',
             [case_txt(s['ignore'])]),
    ]

# --- v3 sens final ---------------------------------------------------------------------------------
# k : quatre codes dont le total des pivots vaut un quart de tour (à droite ou à gauche) ; n = +1 ou -1
CODES_SENS = [
    ('avance de 1, pivote à droite, avance de 2, pivote à droite, avance de 1, pivote à gauche', 1),
    ('pivote à gauche, avance de 2, pivote à gauche, avance de 1, pivote à droite', -1),
    ('avance de 2, pivote à droite, pivote à droite, avance de 1, pivote à droite', -1),
    ('pivote à gauche, avance de 1, pivote à gauche, pivote à gauche, avance de 2', 1),
]
DIRS = ['vers le haut', 'vers la droite', 'vers le bas', 'vers la gauche']
F1_V3 = variation(
    'Au départ, le robot regarde ' + selon('s', DIRS) + '. Il suit ce code :\n\n**'
    + selon('k', [c for c, _ in CODES_SENS]) + '**\n\n```robot\nquadrillage: 7 x 7\ncodage: avance-pivote\ndépart: 4, 4, '
    + selon('s', SENS) + '\n```\n\nVers où regarde-t-il à la fin ?\n\n```choix\nmelanger: non\n- '
    + '\n- '.join(DIRS) + '\n```',
    [var('s', '0..3'), var('k', '0..3'), var('n', selon('k', [str(n) for _, n in CODES_SENS])),
     var('f', 'eval:mod(s+n+4,4)')],
    ['« avance » ne change pas le sens du robot : seuls les pivots comptent. '
     + selon('k', ['Pivots : à droite, à droite, à gauche ; en tout, un quart de tour à droite.',
                   'Pivots : à gauche, à gauche, à droite ; en tout, un quart de tour à gauche.',
                   'Pivots : trois fois à droite ; en tout, trois quarts de tour à droite, soit un quart de tour à gauche.',
                   'Pivots : trois fois à gauche ; en tout, trois quarts de tour à gauche, soit un quart de tour à droite.']),
     'Parti ' + selon('s', DIRS) + ', le robot regarde à la fin **' + selon('f', DIRS) + '**.'],
    'Seuls les pivots changent le sens du robot : tourne ta main à chaque pivot, comme lui.',
    blanks=[choix_case('{{f}}', [
        ('{{eval:mod(s-n+4,4)}}', 'Tu as tourné dans l\'autre sens : « pivote à droite » fait tourner le robot '
         'vers SA droite, comme les aiguilles d\'une montre.', 'Pivots inversés'),
        ('{{s}}', 'C\'est le sens du départ : le robot a pivoté en chemin, suis chaque pivot.', 'Sens de départ'),
        ('{{eval:mod(s+2,4)}}', 'Le robot regarde à l\'opposé de son départ seulement après un demi-tour : '
         'compte les pivots un par un.', 'Demi-tour'),
    ])],
)
F1_V3['correction']['steps'].append(
    '**Pièges.** « pivote à droite » fait tourner le robot vers SA droite, comme les aiguilles d\'une montre ; '
    'et le robot ne regarde à l\'opposé de son départ qu\'après un demi-tour.')
SPECS_F1 += [
    spec('Sens final : départ haut, droite droite gauche → droite', 2, {'s': 0, 'k': 0, 'n': 1, 'f': 1}, 'correct', ['1']),
    spec('Sens final : pivots inversés → gauche', 2, {'s': 0, 'k': 0, 'n': 1, 'f': 1}, 'incorrect', ['3']),
    spec('Sens final : départ gauche, trois à droite → bas', 2, {'s': 3, 'k': 2, 'n': -1, 'f': 2}, 'correct', ['2']),
    spec('Sens final : sens du départ → gauche', 2, {'s': 3, 'k': 2, 'n': -1, 'f': 2}, 'incorrect', ['3']),
]

# --- v4 note la couleur ------------------------------------------------------------------------------
F1C_COLS, F1C_LIGNES = 6, 4
COULEURS = ['rouge', 'bleu', 'jaune', 'orange', 'violet']
NOMS_COULEURS = ['rouge', 'bleue', 'jaune', 'orange', 'violette']


def plateau():
    """Toutes les cases colorées sauf le départ, jamais deux voisines de la même couleur."""
    while True:
        p = {}
        ok = True
        for y in range(1, F1C_LIGNES + 1):
            for x in range(1, F1C_COLS + 1):
                interdit = {p.get((x - 1, y)), p.get((x, y - 1))}
                choix = [c for c in COULEURS if c not in interdit]
                if not choix:
                    ok = False
                p[(x, y)] = rng.choice(choix)
        if ok:
            return p


def scene_couleurs():
    while True:
        tableau = plateau()
        depart = (rng.randint(1, F1C_COLS), rng.randint(1, F1C_LIGNES))
        morceaux = [[rng.choice('→←↑↓') for _ in range(rng.randint(1, 3))] for _ in range(3)]
        code = [f for m in morceaux for f in m]
        cases = trajet_fleches(depart, code)
        if not all(dans(c, F1C_COLS, F1C_LIGNES) for c in cases) or depart in cases[1:]:
            continue
        arrets, i = [], 0
        for m in morceaux:
            i += len(m)
            arrets.append(i)
        bon = True
        notes = []
        for k, i in enumerate(arrets):
            juste = cases[i]
            avant = cases[i - 1]
            dx, dy = FLECHES[code[i - 1]]
            apres = (juste[0] + dx, juste[1] + dy)
            miroir = trajet_fleches(depart, [{'→': '←', '←': '→'}.get(f, f) for f in code[:i]])[-1]
            fautes = [avant, apres, miroir]
            if not all(dans(c, F1C_COLS, F1C_LIGNES) and c != depart for c in fautes):
                bon = False
                break
            teintes = [tableau[juste]] + [tableau[c] for c in fautes]
            if len(set(teintes)) != 4:
                bon = False
                break
            notes.append({'juste': juste, 'fautes': fautes, 'teintes': teintes})
        if not bon:
            continue
        del tableau[depart]
        return {'depart': depart, 'morceaux': morceaux, 'tableau': tableau, 'notes': notes, 'cases': cases}


SC_F1V4 = [scene_couleurs() for _ in range(6)]


def couleurs_de(s):
    par_teinte = {}
    for (x, y), c in sorted(s['tableau'].items()):
        par_teinte.setdefault(c, []).append(f'{c} {x}, {y}')
    return ' ; '.join(e for c in COULEURS for e in par_teinte.get(c, []))


def robot_couleurs(scenes):
    """Bloc fixe, lignes choisies par p : un bloc entier dans un {{if}} n'est pas relu comme un bloc."""
    return ('```robot\nquadrillage: ' + f'{F1C_COLS} x {F1C_LIGNES}' + '\ndépart: '
            + selon('p', [f'{s["depart"][0]}, {s["depart"][1]}' for s in scenes]) + '\ncouleurs: '
            + selon('p', [couleurs_de(s) for s in scenes]) + '\n```')


def code_couleurs(s):
    return ' '.join(' '.join(m) + ' **(note la couleur)**' for m in s['morceaux'])


ORDINAUX = ['première', 'deuxième', 'troisième']
LISTE_COULEURS = '```choix\nmelanger: non\n- ' + '\n- '.join(NOMS_COULEURS) + '\n```'
F1_V4 = variation(
    'Le robot suit ce code, une flèche après l\'autre. À chaque « note la couleur », il note la couleur '
    'de la case où il se trouve.\n\n' + selon('p', [code_couleurs(s) for s in SC_F1V4]) + '\n\n'
    + robot_couleurs(SC_F1V4) + '\n\n'
    + '\n\n'.join(f'{ORDINAUX[k].capitalize()} couleur notée :\n\n' + LISTE_COULEURS for k in range(3)),
    [var('p', f'0..{len(SC_F1V4) - 1}')]
    + [var(f'j{k + 1}', selon('p', [str(COULEURS.index(s['notes'][k]['teintes'][0])) for s in SC_F1V4]))
       for k in range(3)],
    [selon('p', ['Les arrêts du robot : ' + ' ; '.join(mots_case(n['juste']) for n in s['notes']) + '.'
                 for s in SC_F1V4]),
     selon('p', ['Il note **' + '**, **'.join(NOMS_COULEURS[COULEURS.index(n['teintes'][0])] for n in s['notes'])
                 + '**.' for s in SC_F1V4])],
    'Déplace ton doigt d\'une case par flèche ; à chaque « note la couleur », lis la couleur sous ton doigt.',
    blanks=[choix_case(
        '{{j' + str(k + 1) + '}}',
        [(selon('p', [str(COULEURS.index(s['notes'][k]['teintes'][1])) for s in SC_F1V4]),
          'C\'est la couleur de la case d\'avant : tu as oublié une flèche.', 'Une flèche oubliée'),
         (selon('p', [str(COULEURS.index(s['notes'][k]['teintes'][2])) for s in SC_F1V4]),
          'C\'est la couleur de la case d\'après : tu as fait une flèche de trop.', 'Une flèche de trop'),
         (selon('p', [str(COULEURS.index(s['notes'][k]['teintes'][3])) for s in SC_F1V4]),
          'Tu as inversé la gauche et la droite : la flèche → va vers la droite.', 'Gauche et droite inversées')])
        for k in range(3)],
)
F1_V4['correction']['steps'].append(
    '**Pièges.** Une case trop tôt, c\'est une flèche oubliée ; une case trop loin, une flèche de trop ; '
    'et la flèche → va vers la droite, ← vers la gauche.')
for i in (0, 1):
    s = SC_F1V4[i]
    juste = [str(COULEURS.index(n['teintes'][0])) for n in s['notes']]
    SPECS_F1.append(spec(f'Couleurs, scène {i} : les trois couleurs justes', 3, {'p': i}, 'correct', juste))
    faux = list(juste)
    faux[1] = str(COULEURS.index(s['notes'][1]['teintes'][1]))
    SPECS_F1.append(spec(f'Couleurs, scène {i} : deuxième arrêt une flèche trop tôt', 3, {'p': i}, 'incorrect', faux))

F1 = {
    'rangement': {'noeud': NOEUD, 'point': '6-195'},
    'title': 'Où arrive le robot ?',
    'description': ('Exécuter le code d\'un robot sur un quadrillage : toucher la case d\'arrivée (flèches, '
                    'avance-pivote), trouver le sens final, noter les couleurs des cases où il s\'arrête'),
    'grades': ['6'],
    'level': 1,
    'delay': 90,
    'status': 'draft',
    'variations': [F1_V1, F1_V2, F1_V3, F1_V4],
    'testSpecs': SPECS_F1,
}

# =============================================================================================
# F2 — Quel tracé fait le lutin ?
# =============================================================================================

rng = random.Random(6196)
PAS = 20  # 20 pas = 1 carreau


def trace(longueurs, virages):
    """Points du tracé (en carreaux) ; départ (0, 0) vers la droite ; virage +1 = ↻ (à droite)."""
    pts = [(0, 0)]
    d = 1  # index dans SENS : droite
    x, y = 0, 0
    for i, n in enumerate(longueurs):
        dx, dy = VECTEUR[SENS[d]]
        x, y = x + dx * n, y + dy * n
        pts.append((x, y))
        if i < len(virages):
            d = (d + virages[i]) % 4
    return pts


def forme(pts):
    return tuple(pts)


def auto_croise(pts):
    """Deux traits non voisins qui se touchent : tracé illisible."""
    segs = list(zip(pts, pts[1:]))
    cases = []
    for (a, b) in segs:
        cs = set()
        n = max(abs(b[0] - a[0]), abs(b[1] - a[1]))
        for t in range(n + 1):
            cs.add((a[0] + (b[0] - a[0]) * t // n, a[1] + (b[1] - a[1]) * t // n))
        cases.append(cs)
    for i in range(len(cases)):
        for j in range(i + 2, len(cases)):
            if cases[i] & cases[j]:
                return True
    return False


def scene_trace(n):
    while True:
        longueurs = [rng.randint(1, 4) for _ in range(n)]
        virages = [rng.choice([1, -1]) for _ in range(n - 1)]
        juste = trace(longueurs, virages)
        miroir = trace(longueurs, [-v for v in virages])
        k = rng.randrange(n)
        long_ = list(longueurs)
        long_[k] += 1
        trop_long = trace(long_, virages)
        # premier virage oublié : les deux premiers traits bout à bout
        sans_virage = trace([longueurs[0] + longueurs[1]] + longueurs[2:], virages[1:])
        formes = [juste, miroir, trop_long, sans_virage]
        if len({forme(f) for f in formes}) != 4 or any(auto_croise(f) for f in formes):
            continue
        if max(abs(c) for f in formes for p in f for c in p) > 7:
            continue
        ordre = list(range(4))
        rng.shuffle(ordre)  # ordre[place] = quel tracé (0 juste, 1 miroir, 2 trop long, 3 sans virage)
        return {'longueurs': longueurs, 'virages': virages, 'formes': formes, 'ordre': ordre, 'k': k}


def programme(s):
    lignes = ['quand le drapeau vert pressé', 'stylo en position d\'écriture']
    for i, n in enumerate(s['longueurs']):
        lignes.append(f'avancer de ({n * PAS}) pas')
        if i < len(s['virages']):
            lignes.append(f'tourner {"↻" if s["virages"][i] == 1 else "↺"} de (90) degrés')
    return '```scratch\n' + '\n'.join(lignes) + '\n```'


LETTRES = 'ABCD'


def figure_traces(s):
    """Quatre tracés côte à côte (2 × 2), chacun avec son point de départ rouge et sa lettre."""
    boites = []
    for f in s['formes']:
        xs = [p[0] for p in f]
        ys = [p[1] for p in f]
        boites.append((min(xs), max(xs), min(ys), max(ys)))
    larg = max(b[1] - b[0] for b in boites) + 2
    haut = max(b[3] - b[2] for b in boites) + 3
    lignes = []
    for place in range(4):
        f = s['formes'][s['ordre'][place]]
        b = boites[s['ordre'][place]]
        ox = (place % 2) * larg - b[0]
        oy = (1 - place // 2) * haut - b[2]
        pts = [(x + ox, y + oy) for x, y in f]
        nom = LETTRES[place].lower()
        for i, (x, y) in enumerate(pts):
            lignes.append(f'{nom}{i} = point({x}, {y}, visible=faux)')
        for i in range(len(pts) - 1):
            lignes.append(f'segment({nom}{i}, {nom}{i + 1}, couleur="bleu", epaisseur=3)')
        lignes.append(f'{nom}d = point({pts[0][0]}, {pts[0][1]}, couleur="rouge", etiquette="aucune")')
        # la lettre au-dessus de sa colonne, à la même hauteur pour les deux tracés d'une rangée
        cx = (b[0] + b[1]) / 2 + ox
        lignes.append(f'texte({cx:g}, {(1 - place // 2) * haut + haut - 2:g}, "{LETTRES[place]}")')
    xmax = 2 * larg - 1
    ymax = 2 * haut - 1
    entete = (f'```figure\nfenetre: -1 ; {xmax} ; -1 ; {ymax}\n'
              'description: Quatre tracés A, B, C et D sur un quadrillage, chacun avec son point de départ rouge.\n'
              'grille: oui\n---\n')
    return entete + '\n'.join(lignes) + '\n```'


def f2_variation(n):
    sc = [scene_trace(n) for _ in range(6)]
    place_de = lambda s, quel: s['ordre'].index(quel)  # noqa: E731
    v = variation(
        'Le lutin part du point rouge, tourné vers la droite. Il a le stylo posé : il dessine en avançant. '
        'Sur le quadrillage, $20$ pas = $1$ carreau.\n\n' + selon('p', [programme(s) for s in sc])
        + '\n\nQuel tracé le lutin dessine-t-il ?\n\n' + selon('p', [figure_traces(s) for s in sc])
        + '\n\n```choix\nmelanger: non\n- le tracé A\n- le tracé B\n- le tracé C\n- le tracé D\n```',
        [var('p', f'0..{len(sc) - 1}'), var('j', selon('p', [str(place_de(s, 0)) for s in sc]))],
        ['« tourner ↻ » fait tourner le lutin vers sa droite, comme les aiguilles d\'une montre ; '
         '« tourner ↺ », vers sa gauche. $20$ pas = $1$ carreau.',
         selon('p', ['Le lutin trace ' + ', '.join(
             f'${n_}$ carreau{"x" if n_ > 1 else ""}' for n_ in s['longueurs'])
             + ', en tournant ' + ', '.join('à droite' if v_ == 1 else 'à gauche' for v_ in s['virages'])
             + ' : c\'est **le tracé ' + LETTRES[place_de(s, 0)] + '**.' for s in sc])],
        'Suis le programme ligne par ligne avec ton doigt, en partant du point rouge vers la droite.',
        blanks=[choix_case('{{j}}', [
            (selon('p', [str(place_de(s, 1)) for s in sc]),
             'Le lutin tourne dans l\'autre sens : ↻ tourne comme les aiguilles d\'une montre, ↺ dans l\'autre sens.',
             'Virages inversés'),
            (selon('p', [str(place_de(s, 2)) for s in sc]),
             'Un trait est trop long : compte les pas, $20$ pas font $1$ carreau.', 'Un trait trop long'),
            (selon('p', [str(place_de(s, 3)) for s in sc]),
             'Ce tracé oublie le premier virage : le lutin tourne après le premier « avancer ».', 'Premier virage oublié'),
        ])],
    )
    v['correction']['steps'].append(
        '**Pièges.** Les autres tracés tournent dans l\'autre sens, ont un trait trop long, ou oublient '
        'le premier virage.')
    return v, sc


F2_VARIATIONS, SPECS_F2 = [], []
for vi, n in enumerate((3, 4, 5)):
    v, sc = f2_variation(n)
    F2_VARIATIONS.append(v)
    s = sc[0]
    SPECS_F2 += [
        spec(f'{n} traits, scène 0 : le bon tracé', vi, {'p': 0}, 'correct', [s['ordre'].index(0)]),
        spec(f'{n} traits, scène 0 : virages inversés', vi, {'p': 0}, 'incorrect', [s['ordre'].index(1)]),
        spec(f'{n} traits, scène 0 : premier virage oublié', vi, {'p': 0}, 'incorrect', [s['ordre'].index(3)]),
    ]

F2 = {
    'rangement': {'noeud': NOEUD, 'point': '6-195'},
    'title': 'Quel tracé fait le lutin ?',
    'description': ('Exécuter un programme Scratch stylo posé (avancer, tourner de 90°) et reconnaître son tracé '
                    'parmi quatre ; pièges : virages inversés, trait trop long, premier virage oublié'),
    'grades': ['6'],
    'level': 2,
    'delay': 90,
    'status': 'draft',
    'variations': F2_VARIATIONS,
    'testSpecs': SPECS_F2,
}

# =============================================================================================
# F5 — Formules simples dans un tableur (sans point)
# =============================================================================================

# --- v1 suite évolutive : B6 ---------------------------------------------------------------------
F5_V1 = variation(
    'Dans un tableur, la cellule B1 contient le nombre ${{d}}$. La cellule B2 contient la formule '
    '`=B1+{{r}}`, recopiée vers le bas jusqu\'à B6 : B3 contient `=B2+{{r}}`, B4 contient `=B3+{{r}}`, et ainsi '
    'de suite.\n\n|   | B |\n|---|---|\n| 1 | {{d}} |\n| 2 | `=B1+{{r}}` |\n| 3 | `=B2+{{r}}` |\n'
    '| 4 | `=B3+{{r}}` |\n| 5 | `=B4+{{r}}` |\n| 6 | `=B5+{{r}}` |\n\nQuel nombre s\'affiche dans la cellule B6 ?\n\n$?$',
    [var('d', '2..20'), var('r', '2..9')],
    ['Chaque cellule vaut celle du dessus plus ${{r}}$ : B2 $= {{eval:d+r}}$, B3 $= {{eval:d+2*r}}$, '
     'B4 $= {{eval:d+3*r}}$, B5 $= {{eval:d+4*r}}$.',
     'B6 $= {{eval:d+4*r}} + {{r}} = ' + couleur('{{eval:d+5*r}}') + '$ : de B1 à B6, on a ajouté $5$ fois ${{r}}$.'],
    'Calcule les cellules une par une, de B2 jusqu\'à B6.',
    blanks=[{'expectedAnswer': '{{eval:d+5*r}}', 'expectedErrors': [
        {'answer': '{{eval:d+6*r}}', 'message': 'Tu as ajouté ${{r}}$ une fois de trop : de B1 à B6, il y a $5$ formules.',
         'label': 'Une fois de trop'},
        {'answer': '{{eval:d+r}}', 'message': 'C\'est le nombre de B2 : la formule est recopiée jusqu\'à B6.',
         'label': 'Valeur de B2'},
        {'answer': '{{eval:5*r}}', 'message': 'Tu as oublié le nombre de départ ${{d}}$, écrit dans B1.',
         'label': 'Départ oublié'},
    ]}],
    conditions=['d != 4*r', 'd != 5*r'],
)
SPECS_F5 = [
    spec('B1 = 5, +3 : B6 = 20', 0, {'d': 5, 'r': 3}, 'correct', ['20']),
    spec('Erreur prévue : 23 (une fois de trop)', 0, {'d': 5, 'r': 3}, 'incorrect', ['23']),
    spec('Erreur prévue : 15 (départ oublié)', 0, {'d': 5, 'r': 3}, 'incorrect', ['15']),
]

# --- v2 double, triple, moitié, quart, dixième ------------------------------------------------------
OPS = [('Double', 'le double', '=A2*2'), ('Triple', 'le triple', '=A2*3'), ('Moitié', 'la moitié', '=A2/2'),
       ('Quart', 'le quart', '=A2/4'), ('Dixième', 'le dixième', '=A2/10')]
F5_V2 = variation(
    'Écris dans la cellule B2 une formule qui calcule ' + selon('k', [o[1] for o in OPS])
    + ' du nombre de A2. Elle doit encore marcher si on change le nombre de A2.\n\n```tableur\n  | A      | B\n'
    '1 | Nombre | ' + selon('k', [o[0] for o in OPS]) + '\n2 | {{n}}  | ?\nattendu B2: '
    + selon('k', [o[2] for o in OPS]) + '\n```',
    [var('k', '0..4'), var('n', '12..96')],
    ['Une formule commence par `=` et utilise la cellule A2, pas le nombre ${{n}}$ : elle marche alors pour tout nombre.',
     'Par exemple `' + selon('k', [o[2] for o in OPS]) + '`.'],
    'Commence par =, puis écris le calcul avec A2 à la place du nombre.',
    conditions=['mod(n,4) == 0'],
)
SPECS_F5 += [
    spec('Double : =A2*2', 1, {'k': 0, 'n': 24}, 'correct', ['=A2*2']),
    spec('Double : =2*A2', 1, {'k': 0, 'n': 24}, 'correct', ['=2*A2']),
    spec('Double : =A2+A2', 1, {'k': 0, 'n': 24}, 'correct', ['=A2+A2']),
    spec('Double : le nombre 48 écrit seul', 1, {'k': 0, 'n': 24}, 'incorrect', ['=48']),
    spec('Double : =A2+2', 1, {'k': 0, 'n': 24}, 'incorrect', ['=A2+2']),
    spec('Moitié : =A2/2', 1, {'k': 2, 'n': 24}, 'correct', ['=A2/2']),
    spec('Moitié : =A2*2 (le double)', 1, {'k': 2, 'n': 24}, 'incorrect', ['=A2*2']),
]

# --- v3 somme, produit, volume ----------------------------------------------------------------------
# Un bloc fixe de quatre colonnes : seuls les noms et la formule varient (un `|` dans un {{if}} le
# couperait en deux).
F5_V3_CAS = [
    # (consigne, en-têtes A à D, formule, corrigé)
    ('le prix total des trois articles', ['Article 1', 'Article 2', 'Article 3', 'Total'], '=A2+B2+C2',
     'Le total est la somme des trois prix : `=A2+B2+C2`.'),
    ('le volume du pavé droit', ['Longueur', 'Largeur', 'Hauteur', 'Volume'], '=A2*B2*C2',
     'Le volume d\'un pavé droit est longueur × largeur × hauteur : `=A2*B2*C2`.'),
    ('le prix à payer : les articles, puis la livraison', ['Prix d\'un article', 'Quantité', 'Livraison', 'À payer'],
     '=A2*B2+C2', 'On paie le prix d\'un article autant de fois qu\'il y a d\'articles, puis la livraison : `=A2*B2+C2`.'),
]
F5_V3 = variation(
    'Écris dans la cellule D2 une formule qui calcule ' + selon('t', [c[0] for c in F5_V3_CAS])
    + '. Elle doit encore marcher si on change les nombres.\n\n```tableur\n  | A | B | C | D\n1 | '
    + ' | '.join(selon('t', [c[1][col] for c in F5_V3_CAS]) for col in range(4))
    + '\n2 | {{a}} | {{b}} | {{c}} | ?\nattendu D2: ' + selon('t', [c[2] for c in F5_V3_CAS]) + '\n```',
    [var('t', '0..2'), var('a', '3..15'), var('b', '2..9'), var('c', '2..9')],
    [selon('t', [c[3] for c in F5_V3_CAS]),
     'La formule utilise les cellules, pas les nombres : elle reste juste si on les change.'],
    'Commence par =, puis écris le calcul avec les noms des cellules (A2, B2, C2).',
    conditions=['a != b', 'b != c'],
)
SPECS_F5 += [
    spec('Total : =A2+B2+C2', 2, {'t': 0, 'a': 7, 'b': 4, 'c': 3}, 'correct', ['=A2+B2+C2']),
    spec('Total : =C2+B2+A2', 2, {'t': 0, 'a': 7, 'b': 4, 'c': 3}, 'correct', ['=C2+B2+A2']),
    spec('Total : =A2+B2 (un article oublié)', 2, {'t': 0, 'a': 7, 'b': 4, 'c': 3}, 'incorrect', ['=A2+B2']),
    spec('Volume : =A2*B2*C2', 2, {'t': 1, 'a': 7, 'b': 4, 'c': 3}, 'correct', ['=A2*B2*C2']),
    spec('Volume : =A2*B2 (hauteur oubliée)', 2, {'t': 1, 'a': 7, 'b': 4, 'c': 3}, 'incorrect', ['=A2*B2']),
    spec('Volume : =84 (le résultat écrit)', 2, {'t': 1, 'a': 7, 'b': 4, 'c': 3}, 'incorrect', ['=84']),
    spec('À payer : =A2*B2+C2', 2, {'t': 2, 'a': 7, 'b': 4, 'c': 3}, 'correct', ['=A2*B2+C2']),
    spec('À payer : =C2+B2*A2', 2, {'t': 2, 'a': 7, 'b': 4, 'c': 3}, 'correct', ['=C2+B2*A2']),
    spec('À payer : =A2*(B2+C2) (livraison multipliée)', 2, {'t': 2, 'a': 7, 'b': 4, 'c': 3}, 'incorrect', ['=A2*(B2+C2)']),
]

# --- v4 chaîne d'opérations ----------------------------------------------------------------------------
F5_V4 = variation(
    'Écris une formule dans chaque cellule :\n\n- en B2, ajoute ${{a}}$ au nombre de A2 ;\n'
    '- en C2, multiplie par ${{b}}$ le nombre de B2.\n\nLes formules doivent encore marcher si on change le nombre de A2.\n\n'
    '```tableur\n  | A      | B        | C\n1 | Nombre | Plus {{a}} | Fois {{b}}\n2 | {{n}} | ? | ?\n'
    'attendu B2: =A2+{{a}}\nattendu C2: =B2*{{b}}\n```',
    [var('a', '2..9'), var('b', '2..5'), var('n', '3..20')],
    ['B2 part de A2 : `=A2+{{a}}`.', 'C2 part de B2, pas de A2 : `=B2*{{b}}`.'],
    'Chaque formule commence par = ; celle de C2 utilise la cellule B2.',
    conditions=['a != b'],
)
SPECS_F5 += [
    spec('Chaîne : =A2+5 et =B2*3', 3, {'a': 5, 'b': 3, 'n': 7}, 'correct', ['=A2+5', '=B2*3']),
    spec('Chaîne : =A2+5 et =(A2+5)*3', 3, {'a': 5, 'b': 3, 'n': 7}, 'correct', ['=A2+5', '=(A2+5)*3']),
    spec('Chaîne : C2 calculée sur A2', 3, {'a': 5, 'b': 3, 'n': 7}, 'incorrect', ['=A2+5', '=A2*3']),
    spec('Chaîne : =A2+5 et =36 (le résultat écrit)', 3, {'a': 5, 'b': 3, 'n': 7}, 'incorrect', ['=A2+5', '=36']),
]

F5 = {
    'rangement': {'noeud': NOEUD, 'point': None},
    'title': 'Écrire une formule simple dans un tableur',
    'description': ('Suite évolutive recopiée vers le bas ; formules du double, de la moitié, d\'une somme, '
                    'd\'un volume, d\'un prix avec livraison et d\'une chaîne de deux opérations, jugées en les recalculant '
                    '(hors objectifs du BO de 6e : sans point)'),
    'grades': ['6'],
    'level': 1,
    'delay': 90,
    'status': 'draft',
    'variations': [F5_V1, F5_V2, F5_V3, F5_V4],
    'testSpecs': SPECS_F5,
}

# =============================================================================================
# Écriture (garde l'id d'un fichier déjà publié)
# =============================================================================================

os.makedirs(DOSSIER, exist_ok=True)
for nom, modele in [('f1-ou-arrive-le-robot.json', F1), ('f2-quel-trace-fait-le-lutin.json', F2),
                    ('f5-formule-simple-tableur.json', F5)]:
    chemin = os.path.join(DOSSIER, nom)
    ancien = {}
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
    if 'id' in ancien:
        modele = {'id': ancien['id'], **modele}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(modele, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('écrit', chemin, '—', len(modele['variations']), 'variations,', len(modele['testSpecs']), 'specs')
