"""Ajoute les variations du chantier idees-6e-informatique à deux modèles publiés, exportés de la prod
dans scripts/questions/idees-6e-informatique-publies/ (`scripts/export-question-templates.ts`).

Phase 0 du 2026-11-29, validée par David le 2026-12-13. Journal : docs/wip/idees-6e-informatique-progress.md.

- F3 → a8ec4c14 « Répéter à la main une séquence d'instructions » (6-196), variations 4 à 6 :
  v4 une boucle « répéter » exécutée à la main par le robot, quatre cases colorées candidates
  (outil n° 104 : `couleurs:`), case choix ; v5 tous les programmes qui tracent un segment de L pas
  (plusieurs bonnes réponses) ; v6 tous les programmes qui tracent un carré de périmètre P.
- F4 → 94d75415 « Programmer un chemin sur quadrillage » (6-197), variations 5 et 6 : robot à
  produire en avance-pivote dans un couloir de cases grises (en S, 3 virages ; en escalier, 4 virages,
  départ vers le haut).

Les variations sont ajoutées À LA FIN (les réponses des élèves gardent l'indice de leur variation).
Le script repart du nombre de variations exporté (3 et 4) : il peut être relancé.

Usage : python3 docs/wip/questions/idees-6e-informatique-publies.py scripts/questions/idees-6e-informatique-publies
"""
import json
import os
import random
import sys

DOSSIER = sys.argv[1]
ORIGINE = {'a8ec4c14.json': 3, '94d75415.json': 4}

SENS = ['haut', 'droite', 'bas', 'gauche']
VECTEUR = {'haut': (0, 1), 'droite': (1, 0), 'bas': (0, -1), 'gauche': (-1, 0)}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def selon(v, textes, k=0):
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def variation(statement, variables, steps, hint, blanks=None, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks if blanks is not None else [], 'correction': {'steps': steps}, 'hint': hint}


def dans(c, cols, lignes):
    return 1 <= c[0] <= cols and 1 <= c[1] <= lignes


def trajet_ap(depart, sens, code):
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


def mots_case(c):
    return f'colonne ${c[0]}$, ligne ${c[1]}$'


rng = random.Random(6197)

# =============================================================================================
# F3 v4 — répéter à la main : où s'arrête le robot ? (cases colorées candidates)
# =============================================================================================
R_COLS, R_LIGNES = 8, 6
TEINTES = ['rouge', 'bleu', 'jaune', 'orange']
NOMS = ['la case rouge', 'la case bleue', 'la case jaune', 'la case orange']
AUTRE = {'gauche': 'droite', 'droite': 'gauche'}


def scene_boucle():
    while True:
        r = rng.randint(2, 3)
        a = rng.randint(1, 3)
        cote = rng.choice(['gauche', 'droite'])
        sens = rng.choice(SENS)
        depart = (rng.randint(1, R_COLS), rng.randint(1, R_LIGNES))
        corps = [('avance', a), ('pivote', cote)]
        juste, _ = trajet_ap(depart, sens, corps * r)
        une, _ = trajet_ap(depart, sens, corps)
        trop, _ = trajet_ap(depart, sens, corps * (r + 1))
        inverse, _ = trajet_ap(depart, sens, [('avance', a), ('pivote', AUTRE[cote])] * r)
        candidats = [juste[-1], une[-1], trop[-1], inverse[-1]]
        tous = juste + trop + inverse
        if not all(dans(c, R_COLS, R_LIGNES) for c in tous):
            continue
        if len(set(candidats)) != 4 or depart in candidats:
            continue
        ordre = list(range(4))
        rng.shuffle(ordre)  # ordre[teinte] = quel candidat (0 juste, 1 un tour, 2 un tour de trop, 3 pivots inversés)
        return {'r': r, 'a': a, 'cote': cote, 'sens': sens, 'depart': depart, 'candidats': candidats,
                'ordre': ordre}


SC_V4 = [scene_boucle() for _ in range(8)]


def couleurs_v4(s):
    return ' ; '.join(f'{TEINTES[t]} {s["candidats"][s["ordre"][t]][0]}, {s["candidats"][s["ordre"][t]][1]}'
                      for t in range(4))


A8_V4 = variation(
    'Le robot regarde dans le sens de son nez ; « pivote » le fait tourner sur place. Il exécute ce programme :\n\n'
    + selon('p', [f'**répéter ${s["r"]}$ fois :** avance de {s["a"]}, pivote à {s["cote"]}' for s in SC_V4])
    + '\n\n```robot\nquadrillage: ' + f'{R_COLS} x {R_LIGNES}' + '\ncodage: avance-pivote\ndépart: '
    + selon('p', [f'{s["depart"][0]}, {s["depart"][1]}, {s["sens"]}' for s in SC_V4]) + '\ncouleurs: '
    + selon('p', [couleurs_v4(s) for s in SC_V4]) + '\n```\n\nSur quelle case s\'arrête-t-il ?\n\n'
    '```choix\nmelanger: non\n- ' + '\n- '.join(NOMS) + '\n```',
    [var('p', f'0..{len(SC_V4) - 1}'), var('j', selon('p', [str(s['ordre'].index(0)) for s in SC_V4]))],
    [selon('p', [f'Un passage dans la boucle : le robot avance de ${s["a"]}$ case{"s" if s["a"] > 1 else ""}, '
                 f'puis pivote à {s["cote"]}. Il fait ce passage ${s["r"]}$ fois.' for s in SC_V4]),
     selon('p', ['Il s\'arrête ' + mots_case(s['candidats'][0]) + ' : **' + NOMS[s['ordre'].index(0)] + '**.'
                 for s in SC_V4]),
     '**Pièges.** Les autres cases colorées : la boucle faite une seule fois, une fois de trop, ou les pivots '
     'pris dans l\'autre sens.'],
    'Fais la boucle avec ton doigt, un passage après l\'autre, en comptant les passages.',
    blanks=[{'expectedAnswer': '{{j}}'}],
)
SPECS_A8 = []
for i in (0, 1):
    s = SC_V4[i]
    SPECS_A8 += [
        spec(f'Boucle du robot, scène {i} : la bonne case', 3, {'p': i}, 'correct', [s['ordre'].index(0)]),
        spec(f'Boucle du robot, scène {i} : un seul passage', 3, {'p': i}, 'incorrect', [s['ordre'].index(1)]),
        spec(f'Boucle du robot, scène {i} : un passage de trop', 3, {'p': i}, 'incorrect', [s['ordre'].index(2)]),
    ]

# =============================================================================================
# F3 v5 — tous les programmes qui tracent un segment de L pas
# =============================================================================================


def scratch_option(lignes):
    return '- ```scratch\n' + '\n'.join('  ' + l for l in ['quand le drapeau vert pressé', 'stylo en position d\'écriture'] + lignes) + '\n  ```'


A8_V5 = variation(
    'Le lutin a le stylo posé : il dessine en avançant.\n\nCoche **tous** les programmes qui tracent un segment de '
    '${{eval:c*k}}$ pas.\n\n````choix\nplusieurs: oui\n'
    + '\n'.join([
        scratch_option(['avancer de ({{eval:c*k}}) pas']),
        scratch_option(['répéter ({{k}}) fois', 'avancer de ({{c}}) pas', 'fin']),
        scratch_option(['répéter ({{eval:k-1}}) fois', 'avancer de ({{c}}) pas', 'fin']),
        scratch_option(['avancer de ({{eval:c*k/2}}) pas', 'avancer de ({{eval:c*k/2}}) pas']),
        scratch_option(['répéter ({{eval:k+1}}) fois', 'avancer de ({{c}}) pas', 'fin']),
    ]) + '\n````',
    [var('c', '10|20|30|40'), var('k', '3..6')],
    ['On compte les pas de chaque programme : « répéter ($n$) fois » refait $n$ fois ce qu\'il contient.',
     '${{eval:c*k}}$ pas en une fois ; ${{k}} \\times {{c}} = {{eval:c*k}}$ ; ${{eval:c*k/2}} + {{eval:c*k/2}} = {{eval:c*k}}$ : '
     'ces trois programmes conviennent. Les deux autres font ${{eval:k-1}} \\times {{c}} = {{eval:c*(k-1)}}$ et '
     '${{eval:k+1}} \\times {{c}} = {{eval:c*(k+1)}}$ pas.'],
    'Pour chaque programme, calcule le nombre total de pas : répétitions × pas à chaque fois.',
    blanks=[{'expectedAnswer': '0;1;3'}],
)
SPECS_A8 += [
    spec('Segment de 120 pas : les trois bons programmes', 4, {'c': 20, 'k': 6}, 'correct', ['0;1;3']),
    spec('Segment : un programme faux coché (répéter 5 fois)', 4, {'c': 20, 'k': 6}, 'incorrect', ['0;1;2;3']),
    spec('Segment : seulement le programme sans boucle', 4, {'c': 20, 'k': 6}, 'unoptimal_form', ['0']),
]

# =============================================================================================
# F3 v6 — tous les programmes qui tracent un carré de périmètre P
# =============================================================================================
A8_V6 = variation(
    'Le lutin a le stylo posé : il dessine en avançant.\n\nCoche **tous** les programmes qui tracent un carré de '
    'périmètre ${{eval:4*c}}$ pas.\n\n````choix\nplusieurs: oui\n'
    + '\n'.join([
        scratch_option(['répéter (4) fois', 'avancer de ({{c}}) pas', 'tourner ↻ de (90) degrés', 'fin']),
        scratch_option(['répéter (4) fois', 'avancer de ({{eval:4*c}}) pas', 'tourner ↻ de (90) degrés', 'fin']),
        scratch_option(['répéter (4) fois', 'avancer de ({{c}}) pas', 'tourner ↺ de (90) degrés', 'fin']),
        scratch_option(['répéter (3) fois', 'avancer de ({{c}}) pas', 'tourner ↻ de (90) degrés', 'fin']),
        scratch_option(['répéter (4) fois', 'avancer de ({{c}}) pas', 'tourner ↻ de (60) degrés', 'fin']),
    ]) + '\n````',
    [var('c', '20|30|40|50')],
    ['Un carré a $4$ côtés de même longueur et $4$ angles droits : il faut répéter $4$ fois « avancer, '
     'tourner de $90$ degrés ». Le périmètre ${{eval:4*c}}$ est la somme des $4$ côtés : chaque côté mesure '
     '${{eval:4*c}} \\div 4 = {{c}}$ pas.',
     'Tourner ↻ ou ↺ trace le même carré, d\'un côté ou de l\'autre : les deux programmes conviennent. '
     'Les autres tracent un carré de côté ${{eval:4*c}}$, ne font que $3$ côtés, ou tournent de $60$ degrés.'],
    'Un carré : 4 côtés égaux et 4 angles droits. Le périmètre est la somme des 4 côtés.',
    blanks=[{'expectedAnswer': '0;2'}],
)
SPECS_A8 += [
    spec('Carré de périmètre 160 : les deux bons programmes', 5, {'c': 40}, 'correct', ['0;2']),
    spec('Carré : côté = périmètre coché', 5, {'c': 40}, 'incorrect', ['0;1;2']),
    spec('Carré : seulement le programme ↻', 5, {'c': 40}, 'unoptimal_form', ['0']),
]

# =============================================================================================
# F4 — couloir imposé : robot à produire en avance-pivote (94d75415 v5, v6)
# =============================================================================================
C_COLS, C_LIGNES = 8, 6


def couloir(depart, sens, longueurs, virages):
    code = []
    for i, n in enumerate(longueurs):
        code.append(('avance', n))
        if i < len(virages):
            code.append(('pivote', virages[i]))
    cases, _ = trajet_ap(depart, sens, code)
    return code, cases


def voisins(c):
    return [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]


def scene_couloir(sens, nb_virages, alterner):
    while True:
        longueurs = [rng.randint(1, 3) for _ in range(nb_virages + 1)]
        if alterner:  # escalier : gauche, droite, gauche… ou l'inverse
            v0 = rng.choice(['gauche', 'droite'])
            virages = [v0 if i % 2 == 0 else AUTRE[v0] for i in range(nb_virages)]
        else:  # en S : deux virages du même côté puis un de l'autre
            v0 = rng.choice(['gauche', 'droite'])
            virages = [v0, v0, AUTRE[v0]]
        depart = (rng.randint(1, C_COLS), rng.randint(1, C_LIGNES))
        code, cases = couloir(depart, sens, longueurs, virages)
        if not all(dans(c, C_COLS, C_LIGNES) for c in cases) or len(set(cases)) != len(cases):
            continue
        # pas de raccourci : deux cases du couloir voisines sont consécutives sur le chemin
        rang = {c: i for i, c in enumerate(cases)}
        if any(abs(rang[c] - rang[v]) > 1 for c in cases for v in voisins(c) if v in rang):
            continue
        grises = [(x, y) for y in range(1, C_LIGNES + 1) for x in range(1, C_COLS + 1) if (x, y) not in rang]
        inverse = [('pivote', AUTRE[a]) if i == 'pivote' else (i, a) for i, a in code]
        return {'depart': depart, 'sens': sens, 'code': code, 'arrivee': cases[-1], 'grises': grises,
                'inverse': inverse}


def f4_variation(sens, nb_virages, alterner, forme):
    sc = [scene_couloir(sens, nb_virages, alterner) for _ in range(5)]
    v = variation(
        f'Le couloir blanc est {forme} : le robot doit y rester, les cases grises sont interdites. Au départ, il '
        f'regarde vers {"le haut" if sens == "haut" else "la droite"}.\n\nÉcris le code qui le mène à la case verte.\n\n'
        '```robot\nquadrillage: ' + f'{C_COLS} x {C_LIGNES}' + '\ncodage: avance-pivote\ndépart: '
        + selon('p', [f'{s["depart"][0]}, {s["depart"][1]}, {s["sens"]}' for s in sc]) + '\narrivée: '
        + selon('p', [f'{s["arrivee"][0]}, {s["arrivee"][1]}' for s in sc]) + '\ninterdites: '
        + selon('p', [' ; '.join(f'{x}, {y}' for x, y in s['grises']) for s in sc]) + '\nproduire: oui\n```',
        [var('p', f'0..{len(sc) - 1}')],
        [f'Le couloir a {nb_virages + 1} parties droites et {nb_virages} virages : le robot avance jusqu\'au bout '
         'de chaque partie droite, puis pivote du côté où le couloir tourne, vu par lui.',
         selon('p', ['Un code juste : ' + ecrire_ap(s['code']) + '.' for s in sc])],
        'À chaque virage, demande-toi vers où le robot regarde avant de choisir « pivote à gauche » ou « à droite ».',
    )
    return v, sc


V5, SC5 = f4_variation('droite', 3, False, 'en S')
V6, SC6 = f4_variation('haut', 4, True, 'en escalier')
SPECS_94 = []
for vi, sc in ((4, SC5), (5, SC6)):
    for i in (0, 1):
        s = sc[i]
        SPECS_94 += [
            spec(f'Couloir, variation {vi + 1}, scène {i} : le code du couloir', vi, {'p': i}, 'correct', [ecrire_ap(s['code'])]),
            spec(f'Couloir, variation {vi + 1}, scène {i} : pivots inversés', vi, {'p': i}, 'incorrect', [ecrire_ap(s['inverse'])]),
        ]

# =============================================================================================
# Écriture
# =============================================================================================
AJOUTS = {'a8ec4c14.json': ([A8_V4, A8_V5, A8_V6], SPECS_A8), '94d75415.json': ([V5, V6], SPECS_94)}
for nom, (variations, specs) in AJOUTS.items():
    chemin = os.path.join(DOSSIER, nom)
    with open(chemin, encoding='utf-8') as f:
        modele = json.load(f)
    n0 = ORIGINE[nom]
    modele['variations'] = modele['variations'][:n0] + variations
    modele['testSpecs'] = [t for t in modele['testSpecs'] if t['variationIndex'] < n0] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(modele, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print('écrit', chemin, '—', len(modele['variations']), 'variations,', len(modele['testSpecs']), 'specs')
