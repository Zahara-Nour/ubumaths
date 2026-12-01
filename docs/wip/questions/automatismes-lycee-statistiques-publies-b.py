"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-statistiques-publies/ (chantier automatismes-lycee-statistiques :
fiches P5 à P8, lot B).

Phase 0 : fiches P5 à P8 de docs/archive/wip/automatismes-lycee-statistiques/automatismes-lycee-statistiques-fiches.md (validées par le
prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur
variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Cases de nombre : trois erreurs prévues avec leur message (écriture ordinaire, sans variable ni
  formule) ; le script énumère TOUS les tirages (verifier) et refuse une erreur qui vaut la bonne
  réponse, ou deux erreurs identiques ; les conditions écartent ces tirages.
- Aucun des quatre modèles n'a de `statement`, `conditions` ou `correction` dans `shared`
  (a4de4154, 3c411c3b, 893eb3cd : `blankDefaults.acceptDecimal` seulement ; c2497d96 : pas de
  `shared`) : chaque variation ajoutée écrit les siens.
- P5 (a4de4154, 2-371) : v4 valeur à ajouter pour une moyenne visée (4 ou 5 valeurs, moyenne
  actuelle entière, moyenne visée = actuelle ± 1), trois erreurs : moyenne visée donnée, cible × n au
  lieu de cible × (n + 1), sens de l'écart inversé. v5 deux valeurs remplacées, case choix
  (augmente / ne change pas / diminue), toujours un écart de somme d'au moins 2 quand la moyenne
  bouge.
- P6 (3c411c3b, 2-479) : v4 quatre notes, une note à ajouter pour une médiane visée, règle
  `range` (comme b2908d52, 4-lot-3/02-determiner-la-mediane.json) : M est la 2e ou la 3e note
  rangée, toute note du bon côté convient (de 0 à M, ou de M à 20). Pas d'erreurs prévues : le moteur
  les refuse avec `rulesSuffice` (écart à la fiche). v5 deux valeurs remplacées,
  quatre cas (augmente ; ne change pas, deux valeurs retirées en bas ; idem en haut ; diminue).
- P7 (c2497d96, 4-039) : v5 note manquante (coefficient 1 pour trois notes, 2 ou 3 pour la dernière).
- P8 (893eb3cd, 2-382) : v2 deux séries de 4 valeurs de même moyenne ; l'écart type se compare par
  la somme des carrés des écarts à la moyenne (variance ×4, entière).

Usage : python3 docs/wip/questions/automatismes-lycee-statistiques-publies-b.py scripts/questions/automatismes-lycee-statistiques-publies
"""
import itertools
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'a4de4154': (3, 8), '3c411c3b': (3, 7), 'c2497d96': (5, 14), '893eb3cd': (2, 4)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations is None and status == 'bad_form':
        violations = ['form']
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None, extra=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or [],
         'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}
    if extra:
        v.update(extra)
    return v


def couleur(contenu, k=0):
    return '\\textcolor{{{color:primary.%d}}}{' % k + contenu + '}'


# ---------------------------------------------------------------------------------------------
# Vérification : énumère tous les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


def _pool(expression):
    """Valeurs d'une variable tirée au hasard : `a|b|c`, `a..b`, `a..b;±`, `a..b!0` (None si `eval:`)"""
    if expression.startswith('eval:'):
        return None
    signes = expression.endswith(';±')
    expression = expression.removesuffix(';±')
    exclus = []
    if '!' in expression:
        expression, ex = expression.split('!')
        exclus = [int(ex)]
    if '..' in expression:
        a, b = expression.split('..')
        valeurs = list(range(int(a), int(b) + 1))
    else:
        valeurs = [int(x) for x in expression.split('|')]
    if signes:
        valeurs = valeurs + [-v for v in valeurs]
    return [v for v in valeurs if v not in exclus]


ENV_FONCTIONS = {'floor': math.floor, 'ceil': math.ceil, 'abs': abs, 'min': min, 'max': max,
                 'gcd': math.gcd, 'mod': _mod, 'round': round}


def _evaluer(expression, valeurs):
    expression = expression.split(';')[0].replace('^', '**')
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


def _nombre(modele, valeurs):
    """Valeur numérique d'une réponse écrite avec des `{{…}}` (fractions `\\frac`, `\\dfrac`)"""
    modele = re.sub(r'\{\{if:([^|{}]*)\|-\}\}',
                    lambda m: '-' if _evaluer(m.group(1), valeurs) else '', modele)

    def remplacer(m):
        contenu = m.group(1).strip()
        base = contenu.partition(';')[0]
        if base.startswith('eval:'):
            val = _evaluer(base[5:], valeurs)
        else:
            val = valeurs[base]
        return '(%r)' % val
    texte = re.sub(r'\{\{(.*?)\}\}', remplacer, modele)
    texte = texte.replace('{,}', '.')
    texte = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    return round(float(eval(texte, {'__builtins__': {}}, {})), 9)


def tirages(v):
    """Tous les tirages d'une variation (variables tirées, dérivées, conditions respectées)"""
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if all(_evaluer(c, valeurs) for c in v['conditions']):
            yield valeurs


def verifier(nom, v, entiere=False):
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    total = 0
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if not all(_evaluer(c, valeurs) for c in v['conditions']):
            continue
        total += 1
        for i, b in enumerate(v['blanks']):
            bonne = _nombre(b['expectedAnswer'], valeurs)
            if entiere and abs(bonne - round(bonne)) > 1e-9:
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for er in b.get('expectedErrors', []):
                val = _nombre(er['answer'], valeurs)
                if val == bonne:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {er["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if val in vus:
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


def ajouter(court, variations, specs, entieres=(), sans_verif=()):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        if j in sans_verif:
            continue
        verifier(f'{court} v{nv + j + 1}', v, entiere=j in entieres)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


def reindexer(specs, vi):
    for s in specs:
        s['variationIndex'] = vi
    return specs


def fr(x):
    """Nombre décimal saisi (point), entier sans « .0 »"""
    x = round(x, 9)
    return str(int(x)) if x == int(x) else str(x)


def frac(n, d):
    """LaTeX d'une fraction n/d (n entier relatif), sans simplifier"""
    return ('-' if n < 0 else '') + '\\frac{%d}{%d}' % (abs(n), d)


def liste(noms, sep='\\ ;\\ '):
    return sep.join('{{%s}}' % n for n in noms)


def choix_ordre(*cases):
    return '```choix\nmelanger: non\n' + '\n'.join('- ' + c for c in cases) + '\n```'


# =============================================================================================
# a4de4154 — 2-371, moyenne après l'ajout ou le retrait d'une valeur. P5.
# =============================================================================================

MSG_P5_CIBLE = ('Ce nombre est la moyenne que l\'on veut obtenir, pas la valeur à ajouter : cherche '
                'd\'abord la somme que doit avoir la nouvelle série.')
MSG_P5_N = ('Après l\'ajout, la série a une valeur de plus : la somme à atteindre se calcule avec le '
            'nouveau nombre de valeurs.')
MSG_P5_SENS = ('Vérifie le sens : pour que la moyenne augmente, la valeur ajoutée doit être au-dessus '
               'de la moyenne actuelle ; pour qu\'elle diminue, au-dessous.')

# --- v4 : valeur à ajouter pour une moyenne visée -------------------------------------------------------

P5_VISEE = variation(
    'Voici une série de ${{n}}$ valeurs :\n\n$$' + liste(['x1', 'x2', 'x3', 'x4'])
    + '{{if:n==5|\\ ;\\ {{x5}}| }}$$\n\n'
    'Quelle valeur faut-il ajouter à cette série pour que sa moyenne devienne ${{mv}}$ ?\n\n'
    'Valeur à ajouter : $?$',
    [var('n', '4|5'), var('x1', '6..14'), var('x2', '6..14'), var('x3', '6..14'),
     var('x4', '6..14'), var('x5', '6..14'),
     var('som', 'eval:(x1)+(x2)+(x3)+(x4)+((n)-4)*(x5)'), var('mc', 'eval:(som)/(n)'),
     var('dl', '0|1'), var('mv', 'eval:(mc)+1-2*(dl)'),
     var('v', 'eval:(mv)*((n)+1)-(som)')],
    [case('{{v}}', [
        erreur('{{mv}}', MSG_P5_CIBLE, 'Moyenne visée donnée'),
        erreur('{{eval:(mv)*(n)-(som)}}', MSG_P5_N, 'Cible multipliée par n'),
        erreur('{{eval:(mc)-(1-2*(dl))*((n)+1)}}', MSG_P5_SENS, 'Écart de signe contraire'),
    ])],
    [
        'Somme des ${{n}}$ valeurs : ${{som}}$, donc la moyenne actuelle est $\\dfrac{ {{som}} }{ {{n}} }={{mc}}$.',
        'Après l\'ajout, il y a ${{eval:(n)+1}}$ valeurs : pour que la moyenne soit ${{mv}}$, la somme doit '
        'valoir ${{eval:(n)+1}}\\times{{mv}}={{eval:((n)+1)*(mv)}}$.',
        'Valeur à ajouter : ${{eval:((n)+1)*(mv)}}-{{som}}=' + couleur('{{v}}') + '$.',
    ],
    'Pour une série de ${{eval:(n)+1}}$ valeurs et la moyenne voulue, quelle somme doit-on avoir ?',
    ['mod(som,n) == 0', 'v >= 2', '(mc)-(1-2*(dl))*((n)+1) != (mv)*(n)-(som)'],
)


def p5_visee_vars(n, xs, dl):
    som = sum(xs[:n])
    mc = som // n
    assert mc * n == som
    mv = mc + 1 - 2 * dl
    v = mv * (n + 1) - som
    d = {'n': n, 'dl': dl}
    d.update({'x%d' % (k + 1): xs[k] for k in range(5)})
    d.update({'som': som, 'mc': mc, 'mv': mv, 'v': v})
    return d, som, mc, mv, v


def specs_p5_visee():
    out = []
    for n, xs, dl in [(4, [8, 10, 12, 14, 13], 0), (4, [8, 10, 12, 14, 6], 1),
                      (5, [7, 9, 10, 12, 12], 0), (5, [7, 9, 10, 12, 12], 1)]:
        d, som, mc, mv, v = p5_visee_vars(n, xs, dl)
        nom = '%d valeurs de moyenne %d, visée %d' % (n, mc, mv)
        out += [
            spec('Valeur à ajouter : %s : %d' % (nom, v), 0, d, 'correct', [str(v)]),
            spec('Valeur à ajouter : %s, erreur moyenne visée donnée' % nom, 0, d, 'incorrect',
                 [str(mv)], MSG_P5_CIBLE),
            spec('Valeur à ajouter : %s, erreur cible × n' % nom, 0, d, 'incorrect',
                 [str(mv * n - som)], MSG_P5_N),
            spec('Valeur à ajouter : %s, erreur écart de signe contraire' % nom, 0, d, 'incorrect',
                 [str(mc - (1 - 2 * dl) * (n + 1))], MSG_P5_SENS),
        ]
    d = p5_visee_vars(4, [8, 10, 12, 14, 13], 0)[0]
    out += [
        spec('Valeur à ajouter : 16 écrit 16,0 : forme non optimale', 0, d, 'unoptimal_form', ['16,0'], None, ['zeros']),
        spec('Valeur à ajouter : 16 écrit 16.0 (point) : forme non optimale', 0, d, 'unoptimal_form', ['16.0'], None, ['zeros']),
        spec('Valeur à ajouter : 15 refusé (moyenne actuelle moins un)', 0, d, 'incorrect', ['15']),
    ]
    return out


# --- v5 : deux valeurs remplacées, la moyenne augmente / ne change pas / diminue ------------------------

P5_REMPLACE = variation(
    'Voici une série de $5$ valeurs : $$' + liste(['x3', 'x1', 'x5', 'x2', 'x4']) + '$$\n\n'
    'On remplace ${{x1}}$ et ${{x2}}$ par ${{y1}}$ et ${{y2}}$.\n\nSans calculer la moyenne : la '
    'moyenne de la série…\n\n' + choix_ordre('augmente', 'ne change pas', 'diminue'),
    [var('x1', '5..15'), var('x2', '5..15'), var('x3', '5..15'), var('x4', '5..15'),
     var('x5', '5..15'), var('k', '-4..4!0'), var('g', '2..4'), var('s', '0|1|2'),
     var('y1', 'eval:(x1)+(k)'), var('y2', 'eval:(x2)-(k)+(1-(s))*(g)')],
    [case('{{s}}')],
    [
        'Le nombre de valeurs ne change pas : la moyenne varie comme la **somme**. On compare la somme '
        'des valeurs retirées et celle des valeurs ajoutées.',
        'Retirées : ${{x1}}+{{x2}}={{eval:(x1)+(x2)}}$. Ajoutées : ${{y1}}+{{y2}}={{eval:(y1)+(y2)}}$.',
        '{{if:s==0|La somme augmente de ${{g}}$ : la moyenne $' + couleur('\\text{augmente}')
        + '$.|{{if:s==1|La somme ne change pas : la moyenne $' + couleur('\\text{ne change pas}')
        + '$.|La somme diminue de ${{g}}$ : la moyenne $' + couleur('\\text{diminue}') + '$.}}}}',
    ],
    'Le nombre de valeurs est le même avant et après : compare la somme des deux valeurs retirées '
    'et la somme des deux valeurs ajoutées.',
    ['x1 != x2', 'y1 != x2', 'y2 != x1', 'y2 != x2', 'y1 >= 1', 'y2 >= 1'],
)


def specs_p5_remplace():
    out = []
    for x, k, g, s in [((9, 12, 7, 10, 14), 3, 2, 0), ((9, 12, 7, 10, 14), -2, 4, 0),
                       ((11, 6, 8, 15, 9), 2, 3, 1), ((11, 6, 8, 15, 9), -3, 3, 1),
                       ((10, 13, 6, 8, 12), 4, 2, 2), ((10, 13, 6, 8, 12), -1, 3, 2)]:
        d = {'x%d' % (j + 1): x[j] for j in range(5)}
        y1 = x[0] + k
        y2 = x[1] - k + (1 - s) * g
        d.update({'k': k, 'g': g, 's': s, 'y1': y1, 'y2': y2})
        delta = y1 + y2 - x[0] - x[1]
        assert (delta > 0, delta == 0, delta < 0)[s]
        nom = 'on remplace %d et %d par %d et %d' % (x[0], x[1], y1, y2)
        out.append(spec('Remplacement : %s : %s' % (nom, ('augmente', 'ne change pas', 'diminue')[s]),
                        1, d, 'correct', [str(s)]))
        for faux in range(3):
            if faux != s and (s == 1 or faux == 1 or k > 0 == (faux == 0)):
                out.append(spec('Remplacement : %s, erreur « %s »' % (nom, ('augmente', 'ne change pas', 'diminue')[faux]),
                                1, d, 'incorrect', [str(faux)]))
    return out


# =============================================================================================
# 3c411c3b — 2-479, médiane après l'ajout ou le retrait d'une valeur. P6.
# =============================================================================================

P6_NOTE = variation(
    'Voici quatre notes sur $20$ : $$' + liste(['n3', 'n1', 'n4', 'n2']) + '$$\n\n'
    'On ajoute une cinquième note pour que la médiane des cinq notes soit ${{mv}}$. '
    'Donne une note qui convient.\n\n$$?$$',
    [var('n1', '5..12'), var('g1', '1..4'), var('g2', '1..4'), var('g3', '1..4'),
     var('n2', 'eval:(n1)+(g1)'), var('n3', 'eval:(n2)+(g2)'), var('n4', 'eval:(n3)+(g3)'),
     var('t', '0|1'), var('mv', 'eval:(1-(t))*(n2)+(t)*(n3)'), var('lo', 'eval:(t)*(n3)'),
     var('hi', 'eval:(1-(t))*(n2)+(t)*20')],
    [case('{{mv}}', None, {'rulesSuffice': True,
        'validationRules': [{'type': 'range', 'min': '{{lo}}', 'max': '{{hi}}', 'inclusive': True}]})],
    [
        'Avec la cinquième note, la médiane est la $3^\\text{e}$ note rangée. Rangées, les quatre notes '
        'sont ${{n1}}\\leqslant{{n2}}\\leqslant{{n3}}\\leqslant{{n4}}$.',
        '{{if:t==0|Pour que la $3^\\text{e}$ note rangée soit ${{mv}}$, la nouvelle note doit être '
        'inférieure ou égale à ${{mv}}$ : elle se place alors avant ${{n2}}$ ou juste à sa place. '
        'Toute note de $0$ à ${{mv}}$ convient.|Pour que la $3^\\text{e}$ note rangée soit ${{mv}}$, '
        'la nouvelle note doit être supérieure ou égale à ${{mv}}$ : elle se place alors après '
        '${{n3}}$ ou juste à sa place. Toute note de ${{mv}}$ à $20$ convient.}}',
        'Par exemple, la note ' + '$' + couleur('{{mv}}') + '$ : une médiane des cinq notes de ${{mv}}$.',
    ],
    'Range les quatre notes. Où doit se placer la cinquième pour que la note du milieu soit '
    'celle qu\'on veut ?',
    ['n4 <= 19'],
)


def p6_note_vars(n1, g1, g2, g3, t):
    n2 = n1 + g1
    n3 = n2 + g2
    n4 = n3 + g3
    mv = n3 if t else n2
    lo = n3 if t else 0
    hi = 20 if t else n2
    d = {'n1': n1, 'g1': g1, 'g2': g2, 'g3': g3, 't': t, 'n2': n2, 'n3': n3, 'n4': n4, 'mv': mv,
         'lo': lo, 'hi': hi}
    return d, (n1, n2, n3, n4), lo, hi


def specs_p6_note():
    out = []
    for n1, g1, g2, g3, t, justes, faux in [
        (8, 2, 3, 3, 0, [10, 5, 0, 8, 9.5], [11, 12, 13, 20]),
        (6, 4, 2, 4, 1, [12, 16, 20, 14.5], [11, 10, 6, 0]),
    ]:
        d, (a, b, c, e4), lo, hi = p6_note_vars(n1, g1, g2, g3, t)
        nom = 'notes %d, %d, %d, %d, médiane voulue %d' % (a, b, c, e4, d['mv'])
        for j in justes:
            out.append(spec('Note à ajouter : %s, %s convient' % (nom, fr(j).replace('.', ',')), 0, d,
                            'correct', [fr(j).replace('.', ',')]))
        out.append(spec('Note à ajouter : %s, écriture avec un point' % nom, 0, d, 'correct',
                        [fr(justes[-1])]))
        for f in faux:
            out.append(spec('Note à ajouter : %s, %s ne convient pas' % (nom, fr(f)), 0, d,
                            'incorrect', [fr(f)]))
        for f, nom_f in [(e4 if t == 0 else a, 'note de l\'autre côté'),
                         (c if t == 0 else b, 'autre note du milieu'),
                         ((b + c) / 2, 'milieu des notes centrales')]:
            out.append(spec('Note à ajouter : %s, %s refusé' % (nom, nom_f), 0, d, 'incorrect',
                            [fr(f).replace('.', ',')]))
    return out


# --- v5 : deux valeurs remplacées, la médiane augmente / ne change pas / diminue -----------------------

P6_REMPLACE = variation(
    'Voici une série de $5$ valeurs : $$' + liste(['x4', 'x1', 'x5', 'x3', 'x2']) + '$$\n\n'
    'On remplace '
    '{{if:c==0|${{x1}}$ et ${{x5}}$ par ${{eval:(x3)+(r1)}}$ et ${{eval:(x5)+(r2)}}$|'
    '{{if:c==1|${{x1}}$ et ${{x2}}$ par ${{eval:(x3)-(r1)}}$ et ${{eval:(x3)-(r2)}}$|'
    '{{if:c==2|${{x4}}$ et ${{x5}}$ par ${{eval:(x3)+(r1)}}$ et ${{eval:(x3)+(r2)}}$|'
    '${{x5}}$ et ${{x1}}$ par ${{eval:(x3)-(r1)}}$ et ${{eval:(x1)-(r2)}}$}}}}}}.\n\n'
    'La médiane de la série…\n\n' + choix_ordre('augmente', 'ne change pas', 'diminue'),
    [var('x1', '6..10'), var('g1', '1..3'), var('g2', '1..3'), var('g3', '1..3'),
     var('g4', '1..3'), var('x2', 'eval:(x1)+(g1)'), var('x3', 'eval:(x2)+(g2)'),
     var('x4', 'eval:(x3)+(g3)'), var('x5', 'eval:(x4)+(g4)'), var('r1', '1..4'),
     var('r2', '1..4'), var('c', '0..3')],
    [case('{{if:c==0|0|{{if:c==3|2|1}}}}')],
    [
        'Rangée, la série est ${{x1}}\\leqslant{{x2}}\\leqslant{{x3}}\\leqslant{{x4}}\\leqslant{{x5}}$ : '
        'sa médiane est la $3^\\text{e}$ valeur, ${{x3}}$ (deux valeurs de chaque côté).',
        '{{if:c==0|${{x1}}$ était en dessous de ${{x3}}$ et il est remplacé par ${{eval:(x3)+(r1)}}$, '
        'au-dessus ; ${{x5}}$ est remplacé par ${{eval:(x5)+(r2)}}$, toujours au-dessus. Il y a '
        'maintenant, en dessous de ${{x3}}$, seulement ${{x2}}$ : la valeur du milieu est '
        'plus grande que ${{x3}}$, la médiane $' + couleur('\\text{augmente}') + '$.|'
        '{{if:c==1|Les deux valeurs retirées, ${{x1}}$ et ${{x2}}$, sont en dessous de ${{x3}}$ et les '
        'deux ajoutées aussi : de chaque côté de ${{x3}}$ il reste deux valeurs, la médiane '
        '$' + couleur('\\text{ne change pas}') + '$.|'
        '{{if:c==2|Les deux valeurs retirées, ${{x4}}$ et ${{x5}}$, sont au-dessus de ${{x3}}$ et les '
        'deux ajoutées aussi : de chaque côté de ${{x3}}$ il reste deux valeurs, la médiane '
        '$' + couleur('\\text{ne change pas}') + '$.|'
        '${{x5}}$ était au-dessus de ${{x3}}$ et il est remplacé par ${{eval:(x3)-(r1)}}$, en dessous ; '
        '${{x1}}$ est remplacé par ${{eval:(x1)-(r2)}}$, toujours en dessous. La valeur du milieu est '
        'plus petite que ${{x3}}$, la médiane $' + couleur('\\text{diminue}') + '$.}}}}}}',
    ],
    'Pour la médiane, ce qui compte est de quel côté de la valeur du milieu se trouvent les valeurs '
    'retirées et les valeurs ajoutées.',
    ['r1 != r2',
     'c != 1 or ((x3)-(r1) != x1 and (x3)-(r1) != x2 and (x3)-(r2) != x1 and (x3)-(r2) != x2)',
     'c != 2 or ((x3)+(r1) != x4 and (x3)+(r1) != x5 and (x3)+(r2) != x4 and (x3)+(r2) != x5)'],
)


def mediane(xs):
    return sorted(xs)[len(xs) // 2]


def p6_remplace_vars(x1, g, r1, r2, c):
    xs = [x1]
    for k in g:
        xs.append(xs[-1] + k)
    x1_, x2, x3, x4, x5 = xs
    if c == 0:
        reste = [x2, x3, x4]
        ajoute = [x3 + r1, x5 + r2]
    elif c == 1:
        reste = [x3, x4, x5]
        ajoute = [x3 - r1, x3 - r2]
    elif c == 2:
        reste = [x1_, x2, x3]
        ajoute = [x3 + r1, x3 + r2]
    else:
        reste = [x2, x3, x4]
        ajoute = [x3 - r1, x1_ - r2]
    if c in (1, 2):
        retirees = (x1_, x2) if c == 1 else (x4, x5)
        assert not set(ajoute) & set(retirees) and r1 != r2, (xs, r1, r2, c)
    nouvelle = mediane(reste + ajoute)
    sens = 0 if nouvelle > x3 else (2 if nouvelle < x3 else 1)
    assert sens == (0, 1, 1, 2)[c], (xs, r1, r2, c, nouvelle)
    d = {'x1': x1, 'g1': g[0], 'g2': g[1], 'g3': g[2], 'g4': g[3], 'x2': x2, 'x3': x3, 'x4': x4,
         'x5': x5, 'r1': r1, 'r2': r2, 'c': c}
    return d, sens, (x1_, x2, x3, x4, x5, ajoute)


def specs_p6_remplace():
    out = []
    noms = ('augmente', 'ne change pas', 'diminue')
    for x1, g, r1, r2, c in [(7, (2, 1, 3, 2), 2, 3, 0), (8, (3, 2, 2, 1), 4, 1, 0),
                             (6, (1, 3, 2, 2), 1, 2, 1), (9, (2, 2, 1, 3), 1, 3, 1),
                             (7, (2, 3, 1, 2), 2, 4, 2), (10, (1, 1, 2, 3), 3, 1, 2),
                             (8, (2, 1, 2, 3), 2, 3, 3), (9, (3, 3, 1, 2), 1, 4, 3)]:
        d, sens, (a, b, m, e4, e5, aj) = p6_remplace_vars(x1, g, r1, r2, c)
        nom = 'série %s, valeurs ajoutées %s' % (', '.join(map(str, (a, b, m, e4, e5))),
                                                  ' et '.join(map(str, aj)))
        out.append(spec('Remplacement (médiane) : %s : %s' % (nom, noms[sens]), 1, d, 'correct',
                        [str(sens)]))
        for faux in range(3):
            if faux != sens and (faux != 1 or True):
                out.append(spec('Remplacement (médiane) : %s, erreur « %s »' % (nom, noms[faux]),
                                1, d, 'incorrect', [str(faux)]))
    return out


# =============================================================================================
# c2497d96 — 4-039, moyenne pondérée. P7.
# =============================================================================================

MSG_P7_COEF = ('Tu as oublié le coefficient de la dernière note : elle compte plusieurs fois dans la '
               'somme des notes.')
MSG_P7_NB = ('Pour une moyenne à coefficients, on divise par la somme des coefficients, pas par le '
             'nombre de notes.')
MSG_P7_SOMME = ('Tu as oublié d\'enlever les notes déjà obtenues : la dernière note ne doit '
                'compléter que ce qui manque.')

P7_MANQUANTE = variation(
    'Léa a obtenu trois notes de coefficient $1$ ce trimestre : ${{a}}$, ${{b}}$ et ${{d}}$.\n\n'
    'Il lui reste un contrôle de coefficient ${{co}}$. Quelle note doit-elle obtenir à ce contrôle '
    'pour que sa moyenne soit exactement ${{mv}}$ ?\n\n$$?$$',
    [var('co', '2|3'), var('mm', '3..8'), var('mv', 'eval:(co)*(mm)'), var('a', '6..18'),
     var('b', '6..18'), var('nx', '4..19'),
     var('d', 'eval:(mv)*(3+(co))-(co)*(nx)-(a)-(b)'), var('som', 'eval:(a)+(b)+(d)')],
    [case('{{nx}}', [
        erreur('{{eval:(mv)*(3+(co))-(som)}}', MSG_P7_COEF, 'Coefficient oublié dans la somme'),
        erreur('{{eval:(4*(mv)-(som))/(co);d}}', MSG_P7_NB, 'Division par le nombre de notes'),
        erreur('{{eval:(mv)*(3+(co))/(co);d}}', MSG_P7_SOMME, 'Notes déjà obtenues oubliées'),
    ])],
    [
        '**Moyenne à coefficients.** Avec une dernière note $x$ de coefficient ${{co}}$, la moyenne est '
        '$\\dfrac{ {{a}}+{{b}}+{{d}}+{{co}}\\times x }{ {{eval:3+(co)}} }$.',
        'Somme des coefficients : $3\\times1+{{co}}={{eval:3+(co)}}$. Pour une moyenne de ${{mv}}$, la somme '
        'pondérée doit valoir ${{eval:3+(co)}}\\times{{mv}}={{eval:(3+(co))*(mv)}}$.',
        'Les trois premières notes donnent ${{a}}+{{b}}+{{d}}={{som}}$ : il manque '
        '${{eval:(3+(co))*(mv)}}-{{som}}={{eval:(3+(co))*(mv)-(som)}}$, qui doit venir de la dernière note '
        'comptée ${{co}}$ fois.',
        '$x=\\dfrac{ {{eval:(3+(co))*(mv)-(som)}} }{ {{co}} }=' + couleur('{{nx}}') + '$.',
    ],
    'Écris la somme que doivent atteindre toutes les notes, chacune comptée avec son coefficient, '
    'pour obtenir cette moyenne.',
    ['d >= 4', 'd <= 20', 'mv >= 10', 'mv <= 16', 'nx*(co) >= (mv)*((co)-1)',
     '(mv)*(3+(co))-(som) != (mv)*(3+(co))/(co)'],
)


def specs_p7():
    out = []
    for co, mm, a, b, nx in [(2, 6, 12, 9, 14), (3, 4, 11, 13, 11), (3, 5, 9, 15, 17), (2, 7, 10, 14, 15)]:
        mv = co * mm
        d = mv * (3 + co) - co * nx - a - b
        assert 4 <= d <= 20 and 10 <= mv <= 16, (co, mm, a, b, nx, d)
        som = a + b + d
        v = {'co': co, 'mm': mm, 'mv': mv, 'a': a, 'b': b, 'nx': nx, 'd': d, 'som': som}
        nom = 'notes %d, %d, %d (coef 1), dernière coef %d, visée %d' % (a, b, d, co, mv)
        e1 = mv * (3 + co) - som
        e2 = (4 * mv - som) / co
        e3 = mv * (3 + co) / co
        out += [
            spec('Note manquante : %s : %d' % (nom, nx), 0, v, 'correct', [str(nx)]),
            spec('Note manquante : %s, erreur coefficient oublié' % nom, 0, v, 'incorrect',
                 [fr(e1)], MSG_P7_COEF),
            spec('Note manquante : %s, erreur division par le nombre de notes' % nom, 0, v,
                 'incorrect', [fr(e2).replace('.', ',')], MSG_P7_NB),
            spec('Note manquante : %s, erreur notes déjà obtenues oubliées' % nom, 0, v, 'incorrect',
                 [fr(e3).replace('.', ',')], MSG_P7_SOMME),
        ]
    v = {'co': 2, 'mm': 6, 'mv': 12, 'a': 12, 'b': 9, 'nx': 14, 'd': 12 * 5 - 28 - 21, 'som': 12 + 9 + 11}
    out += [
        spec('Note manquante : 14 écrit 14,0 : forme non optimale', 0, v, 'unoptimal_form', ['14,0'], None, ['zeros']),
        spec('Note manquante : 14 écrit 14.0 (point) : forme non optimale', 0, v, 'unoptimal_form', ['14.0'], None, ['zeros']),
        spec('Note manquante : 13 refusé (note voisine)', 0, v, 'incorrect', ['13']),
    ]
    return out


# =============================================================================================
# 893eb3cd — 2-382, comparer deux séries : moyenne et écart type. P8.
# =============================================================================================

P8_BRUTES = variation(
    'Voici deux séries de $4$ valeurs qui ont la **même moyenne**.\n\n'
    '- Série $A$ : $' + liste(['va1', 'va2', 'va3', 'va4'], '\\ ;\\ ') + '$\n'
    '- Série $B$ : $' + liste(['vb1', 'vb2', 'vb3', 'vb4'], '\\ ;\\ ') + '$\n\n'
    'Compare les écarts types des deux séries.\n\n'
    + choix_ordre('la série $A$', 'la série $B$', 'les deux séries ont le même écart type'),
    [var('m', '8..15'), var('da1', '-4..4'), var('da2', '-4..4'), var('da3', '-4..4'),
     var('da4', 'eval:-((da1)+(da2)+(da3))'), var('db1', '-4..4'), var('db2', '-4..4'),
     var('db3', '-4..4'), var('db4', 'eval:-((db1)+(db2)+(db3))'), var('qq', '0..2'),
     var('q', 'eval:floor((qq)/2)'),
     var('eb1', 'eval:(1-(q))*(db1)-(q)*(da2)'), var('eb2', 'eval:(1-(q))*(db2)-(q)*(da3)'),
     var('eb3', 'eval:(1-(q))*(db3)-(q)*(da4)'), var('eb4', 'eval:(1-(q))*(db4)-(q)*(da1)'),
     var('va1', 'eval:(m)+(da1)'), var('va2', 'eval:(m)+(da2)'), var('va3', 'eval:(m)+(da3)'),
     var('va4', 'eval:(m)+(da4)'), var('vb1', 'eval:(m)+(eb1)'), var('vb2', 'eval:(m)+(eb2)'),
     var('vb3', 'eval:(m)+(eb3)'), var('vb4', 'eval:(m)+(eb4)'),
     var('sa', 'eval:(da1)*(da1)+(da2)*(da2)+(da3)*(da3)+(da4)*(da4)'),
     var('sb', 'eval:(eb1)*(eb1)+(eb2)*(eb2)+(eb3)*(eb3)+(eb4)*(eb4)')],
    [case('{{if:q==1|2|{{if:sa>sb|0|1}}}}')],
    [
        'Les deux séries ont la même moyenne : $\\dfrac{ {{eval:4*(m)}} }{4}={{m}}$. Il reste à comparer la dispersion '
        'autour de cette moyenne : l\'écart type est d\'autant plus grand que les écarts à la moyenne sont grands.',
        'Série $A$ : écarts ${{da1}}\\ ;\\ {{da2}}\\ ;\\ {{da3}}\\ ;\\ {{da4}}$, dont les carrés ont pour somme '
        '${{sa}}$.',
        'Série $B$ : écarts ${{eb1}}\\ ;\\ {{eb2}}\\ ;\\ {{eb3}}\\ ;\\ {{eb4}}$, dont les carrés ont pour somme '
        '${{sb}}$.',
        '{{if:q==1|Les sommes des carrés sont égales, donc les variances (${{sa}}\\div4$) et les écarts types aussi : '
        '$' + couleur('\\text{les deux séries ont le même écart type}') + '$.|La variance est cette somme divisée par $4$ : '
        'la plus grande somme donne le plus grand écart type, c\'est $' + couleur('\\text{la série {{if:sa>sb|A|B}}}')
        + '$.}}',
    ],
    'Compare les écarts de chaque valeur à la moyenne commune : plus ils sont grands, plus la série est '
    'dispersée.',
    ['abs(da4) <= 5', 'abs(db4) <= 5', 'abs((sa)-(sb))*(1-(q)) >= 6*(1-(q))',
     '(da1)*(da1)*(da1)+(da2)*(da2)*(da2)+(da3)*(da3)*(da3)+(da4)*(da4)*(da4) != 0'],
)


def p8_vars(m, da, db, qq):
    da = list(da) + [-sum(da)]
    db = list(db) + [-sum(db)]
    q = qq // 2
    eb = [(1 - q) * db[0] - q * da[1], (1 - q) * db[1] - q * da[2],
          (1 - q) * db[2] - q * da[3], (1 - q) * db[3] - q * da[0]]
    sa = sum(x * x for x in da)
    sb = sum(x * x for x in eb)
    assert abs(da[3]) <= 5 and abs(db[3]) <= 5
    assert q == 1 or abs(sa - sb) >= 6
    assert sum(x ** 3 for x in da) != 0
    d = {'m': m, 'qq': qq, 'q': q, 'sa': sa, 'sb': sb}
    for k in range(4):
        d['da%d' % (k + 1)] = da[k]
        d['db%d' % (k + 1)] = db[k]
        d['eb%d' % (k + 1)] = eb[k]
        d['va%d' % (k + 1)] = m + da[k]
        d['vb%d' % (k + 1)] = m + eb[k]
    sens = 2 if q else (0 if sa > sb else 1)
    return d, sens


def specs_p8():
    out = []
    noms = ('la série A', 'la série B', 'le même écart type')
    for m, da, db, qq in [(10, (-3, 1, 2), (-1, 0, 1), 0), (12, (-1, 0, 2), (3, -4, 2), 1),
                          (9, (4, -2, -1), (1, 2, -3), 2), (13, (2, 1, 2), (-2, -1, 1), 2),
                          (11, (-4, 1, 2), (-1, -1, 2), 0)]:
        d, sens = p8_vars(m, da, db, qq)
        a = [d['va%d' % k] for k in range(1, 5)]
        b = [d['vb%d' % k] for k in range(1, 5)]
        assert sum(a) == sum(b) == 4 * m
        nom = 'A %s, B %s' % (a, b)
        out.append(spec('Écart type : %s : %s' % (nom, noms[sens]), 0, d, 'correct', [str(sens)]))
        for faux in range(3):
            if faux != sens:
                out.append(spec('Écart type : %s, erreur « %s »' % (nom, noms[faux]), 0, d, 'incorrect',
                                [str(faux)]))
    return out


# =============================================================================================
# Contrôles propres aux variations sans erreurs numériques
# =============================================================================================

def controle_p6_note():
    """La règle `range` accepte exactement les notes qui donnent la médiane voulue, tous tirages"""
    total = 0
    for valeurs in tirages(P6_NOTE):
        total += 1
        lo, hi = valeurs['lo'], valeurs['hi']
        notes = sorted(valeurs['n%d' % k] for k in range(1, 5))
        assert lo <= valeurs['mv'] <= hi
        # toute note de [lo, hi] donne bien la médiane voulue, toute autre non
        for essai in (lo, hi, valeurs['mv'], lo - 1, hi + 1):
            if not 0 <= essai <= 20:
                continue
            med = sorted(notes + [essai])[2]
            assert (med == valeurs['mv']) == (lo <= essai <= hi), (valeurs, essai)
    print(f'  contrôle range : P6 v4, {total} tirages')


# =============================================================================================
# Écriture
# =============================================================================================

controle_p6_note()
ajouter('a4de4154', [P5_VISEE, P5_REMPLACE],
        reindexer(specs_p5_visee(), 0) + reindexer(specs_p5_remplace(), 1),
        entieres=(0,), sans_verif=(1,))
ajouter('3c411c3b', [P6_NOTE, P6_REMPLACE],
        reindexer(specs_p6_note(), 0) + reindexer(specs_p6_remplace(), 1), sans_verif=(0, 1))
ajouter('c2497d96', [P7_MANQUANTE], specs_p7(), entieres=(0,))
ajouter('893eb3cd', [P8_BRUTES], specs_p8(), sans_verif=(0,))
