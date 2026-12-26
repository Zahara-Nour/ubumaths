"""Ajoute les variations validées à 4 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-geometrie-publies/ (chantier automatismes-lycee-geometrie :
fiches P1 à P4, lot A).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-geometrie/automatismes-lycee-geometrie-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère TOUS les
  tirages (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se
  confondent ; les conditions écartent les tirages où cela arrive. Messages sans variable ni
  formule (écriture ordinaire).
- fdd849f5 (P4) a un `shared` qui porte `statement`, `conditions` (`a>b`) et `correction` : chaque
  variation ajoutée écrit les siens (les remplacements sont en bloc), `conditions` compris.
- P1 (a692569a, 2de) : v8 cinquièmes (unité partagée en 5, départ a - o, point de -3 à 3, signe tiré),
  v9 quarts de 0 à 3 (k = 1 à 3, la fraction se simplifie pour k = 2). Fraction irréductible exigée
  par `requiredForm` : v8 (signe tiré) `exactReduced` (le motif ne sait pas écrire à la fois -7/5 et
  \\frac{-7}{5}), qui accepte aussi un décimal de même valeur ; v9 motif sur la fraction réduite
  (positive : le décimal est refusé). Le modèle n'a pas l'option `reducedFractions`, qu'on ne change pas.
  Erreurs v8 : dénominateur compté en traits (6 au lieu de 5), signe perdu, trait de départ compté.
  Erreurs v9 : dénominateur compté en traits (5 au lieu de 4), graduation lue 0,1 (« vers la gauche » donnait −k/4 pour a = 0),
  trait de départ compté. ÉCART À LA FICHE : « 2/4 non simplifié » n'est pas une erreur prévue
  (même valeur que la bonne réponse : le juge la reconnaît) ; elle est une spec `bad_form` de la
  forme exigée. « Signe oublié à gauche de 0 » de la fiche devient « signe perdu » (nombre opposé),
  valable pour tout tirage, y compris à droite de 0.
- P2 (d4f38d30, 5e) : v6 repère de -3 à 3 en bloc `figure` (`courbe` ne sait pas graduer en tiers :
  ses graduations sont décimales) : grille en 1/dx et 1/dy, nombres écrits de 1 en 1. Deux cases,
  fractions irréductibles (`exactReduced` : le signe est tiré ; un décimal de même valeur est accepté). Erreurs : abscisse : coordonnées échangées, signe perdu, pas de
  l'axe des ordonnées appliqué à l'abscisse ; ordonnée : pas de l'axe des abscisses appliqué à
  l'ordonnée, coordonnées échangées, signe perdu. Condition xn != yn (sinon deux erreurs se
  confondent).
- P3 (11bce2bf, 2de) : v6 quadrilatère figuré, deux côtés en cm (2 à 9), deux en mm (20 à 90) ;
  périmètre en cm. La case est un nombre, l'unité est dans l'énoncé (comme v5 du modèle).
  Erreurs : somme sans conversion, mm divisés par 100, réponse en mm.
- P4 (fdd849f5, 6e) : v10 quadrilatère codé (angle droit, côtés opposés égaux), v11 diagonales
  codées (quatre demi-diagonales égales : même milieu, même longueur), v12 terrain en m et cm.
  ÉCART À LA FICHE (à signaler) : la case est un nombre SANS unité (fiche : « unité dans l'énoncé »),
  alors que les variations publiées v7 et v8 demandent l'unité dans la case : la consigne donne
  l'unité de la réponse (`A=?~cm²`). Erreurs v10 et v11 : produit sans conversion, mm divisés par
  100, périmètre ; v12 : produit sans conversion, cm divisés par 10, périmètre. ÉCART À LA FICHE :
  la « conversion par 10 au lieu de 100 (m et cm) » est écrite pour v12 ; pour v10 et v11
  (cm et mm) la conversion fautive est par 100 au lieu de 10.

Usage : python3 docs/wip/questions/automatismes-lycee-geometrie-publies-a.py scripts/questions/automatismes-lycee-geometrie-publies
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
ORIGINE = {'a692569a': (7, 34), 'd4f38d30': (5, 23), '11bce2bf': (5, 11), 'fdd849f5': (9, 17)}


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


def ajouter(court, variations, specs, entieres=()):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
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


def reduite(n, d):
    g = math.gcd(abs(n), d)
    return n // g, d // g


# =============================================================================================
# a692569a — 2-249, lire l'abscisse d'un point sur une droite graduée. P1.
# =============================================================================================

MSG_P1_TRAITS = ('On compte les parts entre deux nombres écrits, pas les traits : le trait de départ '
                 'et celui d\'arrivée font un trait de plus que de parts.')
MSG_P1_SIGNE = 'Revois le signe : le point est-il à gauche ou à droite de 0 ?'
MSG_P1_DEPART = ('On compte les intervalles entre les traits, pas les traits : le trait de départ ne '
                 'compte pas.')
MSG_P1_DIXIEME = ('Regarde combien de graduations il y a entre deux nombres écrits : une graduation '
                  'ne vaut pas 0,1 ici.')

# --- v8 : cinquièmes, point de -3 à 3 ---------------------------------------------------------------

P1_CINQ = variation(
    'Lis l\'abscisse du point $A$. Donne-la sous la forme d\'une fraction irréductible.\n\n```line\n'
    'start: {{s}}\nend: {{eval:(s)+2}}\nstep: 1/5\nmajor: 5\npoints: A={{N}}/5\n```\n\n$$A=?$$',
    [var('a', '-3..2'), var('k', '1..4'), var('o', '0..1'), var('s', 'eval:(a)-(o)'),
     var('N', 'eval:5*(a)+(k)')],
    [case('{{if:N<0|-}}\\frac{ {{eval:abs(N)}} }{5}', [
        erreur('\\frac{ {{eval:6*(a)+(k)}} }{6}', MSG_P1_TRAITS, 'Dénominateur compté en traits'),
        erreur('\\frac{ {{eval:-(N)}} }{5}', MSG_P1_SIGNE, 'Signe perdu'),
        erreur('\\frac{ {{eval:(N)+1}} }{5}', MSG_P1_DEPART, 'Trait de départ compté'),
    ], {'requiredForm': 'exactReduced'})],
    [
        'Entre deux nombres entiers écrits, la droite est partagée en $5$ parts égales : une '
        'graduation vaut $\\dfrac{1}{5}$.',
        '$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de ${{a}}$ : $A={{a}}+\\dfrac{ {{k}} }{5}='
        + couleur('{{if:N<0|-}}\\dfrac{ {{eval:abs(N)}} }{5}') + '$.',
    ],
    'Combien de parts égales y a-t-il entre deux nombres entiers écrits ? Compte les espaces entre '
    'les traits, pas les traits.',
)


def specs_p1_cinq():
    out = []
    for a, k, o in [(-2, 3, 0), (1, 2, 1), (0, 1, 0), (-3, 4, 1)]:
        v = {'a': a, 'k': k, 'o': o}
        N = 5 * a + k
        nom = 'A = %d/5' % N
        out.append(spec('Cinquièmes : %s' % nom, 0, v, 'correct', [frac(N, 5)]))
        out += [
            spec('Cinquièmes : %s, erreur dénominateur compté en traits' % nom, 0, v, 'incorrect',
                 [frac(6 * a + k, 6)], MSG_P1_TRAITS),
            spec('Cinquièmes : %s, erreur signe perdu' % nom, 0, v, 'incorrect', [frac(-N, 5)],
                 MSG_P1_SIGNE),
            spec('Cinquièmes : %s, erreur trait de départ compté' % nom, 0, v, 'incorrect',
                 [frac(N + 1, 5)], MSG_P1_DEPART),
        ]
    v = {'a': -2, 'k': 3, 'o': 0}
    out += [
        spec('Cinquièmes : −7/5 écrit avec le signe au numérateur : ½ point', 0, v, 'unoptimal_form',
             ['\\frac{-7}{5}'], None, ['reducedFractions']),
        spec('Cinquièmes : 14/10 refusé (fraction à réduire)', 0, v, 'bad_form', ['-\\frac{14}{10}']),
    ]
    return out


# --- v9 : quarts de 0 à 3, la fraction se simplifie pour k = 2 ------------------------------------------

P1_QUARTS = variation(
    'Lis l\'abscisse du point $A$. Donne-la sous la forme d\'une fraction irréductible.\n\n```line\n'
    'start: 0\nend: 3\nstep: 1/4\nmajor: 4\npoints: A={{N}}/4\n```\n\n$$A=?$$',
    [var('a', '0..2'), var('k', '1..3'), var('N', 'eval:4*(a)+(k)'), var('g', 'eval:gcd(N,4)'),
     var('pn', 'eval:(N)/(g)'), var('pd', 'eval:4/(g)')],
    [case('\\frac{ {{pn}} }{ {{pd}} }', [
        erreur('\\frac{ {{eval:5*(a)+(k)}} }{5}', MSG_P1_TRAITS, 'Dénominateur compté en traits'),
        erreur('{{eval:(10*(a)+(k))/10;d}}', MSG_P1_DIXIEME, 'Graduation lue 0,1'),
        erreur('\\frac{ {{eval:(N)+1}} }{4}', MSG_P1_DEPART, 'Trait de départ compté'),
    ], {'requiredForm': {'pattern': '{{pn}}/{{pd}}'}})],
    [
        'Entre deux nombres entiers écrits, la droite est partagée en $4$ parts égales : une '
        'graduation vaut $\\dfrac{1}{4}$.',
        '$A$ est à ${{k}}$ graduation{{if:k>1|s}} de ${{a}}$ : {{if:g>1|$A={{a}}+\\dfrac{ {{k}} }{4}='
        '\\dfrac{ {{N}} }{4}=' + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '$|$A={{a}}+\\dfrac{ {{k}} }{4}='
        + couleur('\\dfrac{ {{pn}} }{ {{pd}} }') + '$}}.',
    ],
    'Combien de parts égales y a-t-il entre deux nombres entiers écrits ? Compte les espaces entre '
    'les traits, pas les traits. Pense ensuite à simplifier.',
)


def specs_p1_quarts():
    out = []
    for a, k in [(0, 1), (1, 3), (2, 2), (0, 2)]:
        v = {'a': a, 'k': k}
        N = 4 * a + k
        pn, pd = reduite(N, 4)
        nom = 'A = %d/4' % N
        out.append(spec('Quarts : %s' % nom, 0, v, 'correct', [frac(pn, pd)]))
        out += [
            spec('Quarts : %s, erreur dénominateur compté en traits' % nom, 0, v, 'incorrect',
                 [frac(5 * a + k, 5)], MSG_P1_TRAITS),
            spec('Quarts : %s, erreur graduation lue 0,1' % nom, 0, v, 'incorrect',
                 [fr(a + k / 10)], MSG_P1_DIXIEME),
            spec('Quarts : %s, erreur trait de départ compté' % nom, 0, v, 'incorrect',
                 [frac(N + 1, 4)], MSG_P1_DEPART),
        ]
    v = {'a': 1, 'k': 2}
    out += [
        spec('Quarts : 6/4 non simplifié refusé', 0, v, 'bad_form', ['\\frac{6}{4}']),
        spec('Quarts : 3/2 en décimal refusé (fraction demandée)', 0, v, 'bad_form', ['1.5']),
    ]
    v = {'a': 1, 'k': 3}
    out.append(spec('Quarts : 7/4 en décimal refusé (fraction demandée)', 0, v, 'bad_form', ['1.75']))
    return out


# =============================================================================================
# d4f38d30 — 5-047, lire les coordonnées d'un point. P2.
# =============================================================================================
# Bloc `figure` : `courbe` gradue de façon décimale (1/3 s'écrirait 0,3333). Grille en 1/dx et 1/dy,
# nombres écrits de 1 en 1 (`graduations: 1 ; 1`) : l'élève compte les parts entre deux nombres.

MSG_P2_ECH = 'Tu as échangé les deux coordonnées : on écrit d\'abord l\'abscisse, lue sur l\'axe horizontal.'
MSG_P2_SIGNE_X = ('Attention au signe : à gauche de l\'axe des ordonnées, l\'abscisse est négative ; '
                  'à droite, elle est positive.')
MSG_P2_SIGNE_Y = ('Attention au signe : sous l\'axe des abscisses, l\'ordonnée est négative ; '
                  'au-dessus, elle est positive.')
MSG_P2_PAS_X = ('Sur l\'axe des abscisses, l\'unité n\'est pas partagée comme sur l\'axe des '
                'ordonnées : compte les parts de chaque axe séparément.')
MSG_P2_PAS_Y = ('Sur l\'axe des ordonnées, l\'unité n\'est pas partagée comme sur l\'axe des '
                'abscisses : compte les parts de chaque axe séparément.')

P2_FRACTIONS = variation(
    'Lis les coordonnées du point $A$. Donne chaque coordonnée sous la forme d\'une fraction '
    'irréductible.\n\n'
    '```figure\nfenetre: -3.6 ; 3.6 ; -3.6 ; 3.6\naxes: oui\ngrille: 1/{{dx}} ; 1/{{dy}}\n'
    'graduations: 1 ; 1\ntaille: moyenne\n'
    'description: Repère de −3 à 3 sur chaque axe. L\'unité est partagée en {{dx}} parts égales sur '
    'l\'axe des abscisses et en {{dy}} parts égales sur l\'axe des ordonnées. Le point A.\n---\n'
    'A = point({{xn}}/{{dx}}, {{yn}}/{{dy}}, etiquette="haut-droite")\n```\n\n$A(?\\,;\\,?)$',
    [var('dx', '3|4|5'), var('dy', '3|4|5'), var('rx', '0..59'), var('ry', '0..59'),
     var('xn', 'eval:mod(rx,6*(dx)-1)+1-3*(dx)'), var('yn', 'eval:mod(ry,6*(dy)-1)+1-3*(dy)'),
     var('gx', 'eval:gcd(abs(xn),dx)'), var('gy', 'eval:gcd(abs(yn),dy)'),
     var('xp', 'eval:(xn)/(gx)'), var('xq', 'eval:(dx)/(gx)'),
     var('yp', 'eval:(yn)/(gy)'), var('yq', 'eval:(dy)/(gy)')],
    [case('{{if:xp<0|-}}\\frac{ {{eval:abs(xp)}} }{ {{xq}} }', [
        erreur('\\frac{ {{yp}} }{ {{yq}} }', MSG_P2_ECH, 'Coordonnées échangées'),
        erreur('\\frac{ {{eval:-(xp)}} }{ {{xq}} }', MSG_P2_SIGNE_X, 'Signe de l\'abscisse'),
        erreur('\\frac{ {{xn}} }{ {{dy}} }', MSG_P2_PAS_X, 'Pas de l\'ordonnée appliqué à l\'abscisse'),
    ], {'requiredForm': 'exactReduced'}),
     case('{{if:yp<0|-}}\\frac{ {{eval:abs(yp)}} }{ {{yq}} }', [
        erreur('\\frac{ {{yn}} }{ {{dx}} }', MSG_P2_PAS_Y, 'Pas de l\'abscisse appliqué à l\'ordonnée'),
        erreur('\\frac{ {{xp}} }{ {{xq}} }', MSG_P2_ECH, 'Coordonnées échangées'),
        erreur('\\frac{ {{eval:-(yp)}} }{ {{yq}} }', MSG_P2_SIGNE_Y, 'Signe de l\'ordonnée'),
    ], {'requiredForm': 'exactReduced'})],
    [
        'On regarde d\'abord en combien de parts égales l\'unité est partagée sur chaque axe : en '
        '${{dx}}$ parts sur l\'axe des abscisses (une graduation vaut $\\dfrac{1}{ {{dx}} }$), en '
        '${{dy}}$ parts sur l\'axe des ordonnées (une graduation vaut $\\dfrac{1}{ {{dy}} }$).',
        'Depuis l\'origine, $A$ est à ${{eval:abs(xn)}}$ graduation{{if:abs(xn)>1|s}} {{if:xn>0|à droite|à gauche}}'
        ' : l\'abscisse est ${{if:xn<0|-}}\\dfrac{ {{eval:abs(xn)}} }{ {{dx}} }$'
        '{{if:gx>1|, soit ${{if:xp<0|-}}\\dfrac{ {{eval:abs(xp)}} }{ {{xq}} }$ une fois simplifiée}}. Puis $A$ est à '
        '${{eval:abs(yn)}}$ graduation{{if:abs(yn)>1|s}} {{if:yn>0|vers le haut|vers le bas}} : '
        'l\'ordonnée est ${{if:yn<0|-}}\\dfrac{ {{eval:abs(yn)}} }{ {{dy}} }$'
        '{{if:gy>1|, soit ${{if:yp<0|-}}\\dfrac{ {{eval:abs(yp)}} }{ {{yq}} }$ une fois simplifiée}}.',
        '$A\\left(' + couleur('{{if:xp<0|-}}\\dfrac{ {{eval:abs(xp)}} }{ {{xq}} }') + '\\,;\\,'
        + couleur('{{if:yp<0|-}}\\dfrac{ {{eval:abs(yp)}} }{ {{yq}} }', 1) + '\\right)$',
    ],
    'Compte d\'abord, séparément pour chaque axe, en combien de parts égales l\'unité est partagée : '
    'ce n\'est pas le même nombre sur les deux axes.',
    ['dx != dy', 'mod(xn,dx) != 0', 'mod(yn,dy) != 0', 'xn != yn'],
)


def specs_p2():
    out = []
    for dx, dy, xn, yn in [(3, 5, -4, 7), (4, 3, 5, -8), (5, 4, -7, 6), (3, 4, 2, 10)]:
        v = {'dx': dx, 'dy': dy, 'xn': xn, 'yn': yn}
        # les variables `rx` et `ry` donnent xn et yn : on les retrouve
        v['rx'] = xn - 1 + 3 * dx
        v['ry'] = yn - 1 + 3 * dy
        xp, xq = reduite(xn, dx)
        yp, yq = reduite(yn, dy)
        nom = 'A(%d/%d ; %d/%d)' % (xn, dx, yn, dy)
        ok = [frac(xp, xq), frac(yp, yq)]
        out.append(spec('Fractions : %s' % nom, 0, v, 'correct', ok))
        out += [
            spec('Fractions : %s, erreur abscisse et ordonnée échangées' % nom, 0, v, 'incorrect',
                 [frac(yp, yq), ok[1]], MSG_P2_ECH),
            spec('Fractions : %s, erreur signe de l\'abscisse' % nom, 0, v, 'incorrect',
                 [frac(-xp, xq), ok[1]], MSG_P2_SIGNE_X),
            spec('Fractions : %s, erreur pas de l\'ordonnée pour l\'abscisse' % nom, 0, v, 'incorrect',
                 [frac(xn, dy), ok[1]], MSG_P2_PAS_X),
            spec('Fractions : %s, erreur pas de l\'abscisse pour l\'ordonnée' % nom, 0, v, 'incorrect',
                 [ok[0], frac(yn, dx)], MSG_P2_PAS_Y),
            spec('Fractions : %s, erreur ordonnée copiée dans la case de l\'abscisse et l\'inverse' % nom,
                 0, v, 'incorrect', [ok[0], frac(xp, xq)], MSG_P2_ECH),
            spec('Fractions : %s, erreur signe de l\'ordonnée' % nom, 0, v, 'incorrect',
                 [ok[0], frac(-yp, yq)], MSG_P2_SIGNE_Y),
        ]
    v = {'dx': 4, 'dy': 3, 'xn': 6, 'yn': -4, 'rx': 6 - 1 + 12, 'ry': -4 - 1 + 9}
    out += [
        spec('Fractions : A(3/2 ; −4/3), 6/4 non simplifié refusé', 0, v, 'bad_form',
             ['\\frac{6}{4}', '-\\frac{4}{3}']),
        spec('Fractions : A(3/2 ; −4/3), signe devant la fraction', 0, v, 'correct',
             ['\\frac{3}{2}', '-\\frac{4}{3}']),
    ]
    return out


# =============================================================================================
# 11bce2bf — 2-401, périmètre d'un polygone. P3.
# =============================================================================================

MSG_P3_1 = ('Les côtés ne sont pas tous dans la même unité : convertis les millimètres en '
            'centimètres avant d\'additionner.')
MSG_P3_2 = ('Un centimètre vaut 10 millimètres, pas 100 : pour passer des millimètres aux '
            'centimètres, on divise par 10.')
MSG_P3_3 = 'On te demande le périmètre en centimètres : tu as donné un nombre de millimètres.'

LAB = '{{if:t==0|%s|%s}}'

P3_MIXTE = variation(
    'Calcule le périmètre du quadrilatère ci-dessous, en centimètres.\n\n'
    '```figure\nfenetre: -1 ; 12 ; -1 ; 9\naxes: non\ngrille: non\ntaille: moyenne\n'
    'description: Un quadrilatère, la longueur de chaque côté écrite le long du côté, deux côtés en '
    'centimètres et deux côtés en millimètres.\n---\n'
    'A = point(0, 1, etiquette="bas-gauche")\nB = point(8, 0, etiquette="bas-droite")\n'
    'C = point(10, 5, etiquette="haut-droite")\nD = point(3, 8, etiquette="haut-gauche")\n'
    'polygone(A, B, C, D)\n'
    'texte(4, -0.2, "' + LAB % ('{{c1}} cm', '{{m1}} mm') + '")\n'
    'texte(10.3, 2.3, "' + LAB % ('{{m1}} mm', '{{c1}} cm') + '")\n'
    'texte(7.4, 7.3, "' + LAB % ('{{c2}} cm', '{{m2}} mm') + '")\n'
    'texte(0.4, 5, "' + LAB % ('{{m2}} mm', '{{c2}} cm') + '")\n```\n\n'
    '_La figure n\'est pas en vraie grandeur._\n\n$P=?~\\text{cm}$',
    [var('t', '0|1'), var('c1', '2..9'), var('c2', '2..9'), var('m1', '20..90'),
     var('m2', '20..90')],
    [case('{{eval:(c1)+(c2)+((m1)+(m2))/10;d}}', [
        erreur('{{eval:(c1)+(c2)+(m1)+(m2)}}', MSG_P3_1, 'Somme sans conversion'),
        erreur('{{eval:(c1)+(c2)+((m1)+(m2))/100;d}}', MSG_P3_2, 'Millimètres divisés par 100'),
        erreur('{{eval:10*((c1)+(c2))+(m1)+(m2)}}', MSG_P3_3, 'Réponse en millimètres'),
    ])],
    [
        'Le **périmètre** d\'un polygone est la **somme des longueurs de tous ses côtés**.',
        'Avant d\'ajouter, on met **toutes les longueurs dans la même unité** : $10~\\unit{mm}=1~\\unit{cm}$, '
        'donc ${{m1}}~\\unit{mm}=' + couleur('{{eval:(m1)/10;d}}', 1) + '~\\unit{cm}$ et '
        '${{m2}}~\\unit{mm}=' + couleur('{{eval:(m2)/10;d}}', 1) + '~\\unit{cm}$.',
        '$$P={{c1}}+{{c2}}+' + couleur('{{eval:(m1)/10;d}}', 1) + '+' + couleur('{{eval:(m2)/10;d}}', 1)
        + '=' + couleur('{{eval:(c1)+(c2)+((m1)+(m2))/10;d}}') + '~\\unit{cm}$$',
    ],
    'Les côtés ne sont pas dans la même unité : avant d\'additionner, à combien de millimètres '
    'correspond un centimètre ?',
    ['m1 != m2', 'c1 != c2'],
)


def specs_p3():
    out = []
    for t, c1, c2, m1, m2 in [(0, 4, 7, 35, 62), (1, 3, 8, 40, 50), (0, 9, 2, 21, 89)]:
        v = {'t': t, 'c1': c1, 'c2': c2, 'm1': m1, 'm2': m2}
        bonne = c1 + c2 + (m1 + m2) / 10
        nom = '%d cm, %d cm, %d mm, %d mm' % (c1, c2, m1, m2)
        out += [
            spec('Quadrilatère %s : %s' % (('(cm sur AB et CD)' if t == 0 else '(mm sur AB et CD)'), nom),
                 0, v, 'correct', [fr(bonne)]),
            spec('Quadrilatère %s : erreur somme sans conversion' % nom, 0, v, 'incorrect',
                 [fr(c1 + c2 + m1 + m2)], MSG_P3_1),
            spec('Quadrilatère %s : erreur millimètres divisés par 100' % nom, 0, v, 'incorrect',
                 [fr(round(c1 + c2 + (m1 + m2) / 100, 9))], MSG_P3_2),
            spec('Quadrilatère %s : erreur réponse en millimètres' % nom, 0, v, 'incorrect',
                 [fr(10 * (c1 + c2) + m1 + m2)], MSG_P3_3),
        ]
    v = {'t': 0, 'c1': 4, 'c2': 7, 'm1': 35, 'm2': 62}
    out.append(spec('Quadrilatère : 20,7 écrit 20,70 : forme non optimale', 0, v, 'unoptimal_form',
                    ['20.70'], None, ['zeros']))
    return out


# =============================================================================================
# fdd849f5 — 6-201, aire d'un rectangle. P4.
# =============================================================================================

MSG_P4_1 = ('Les deux longueurs ne sont pas dans la même unité : convertis la largeur avant de '
            'multiplier.')
MSG_P4_2 = ('Un centimètre vaut 10 millimètres : pour passer des millimètres aux centimètres, on '
            'divise par 10, pas par 100.')
MSG_P4_3 = ('Ça, c\'est le périmètre (le tour) ; l\'aire est la longueur multipliée par la '
            'largeur.')
MSG_P4_4 = ('Un mètre vaut 100 centimètres : pour passer des centimètres aux mètres, on divise par '
            '100, pas par 10.')

AIRE_CM = '{{eval:(L)*(w)/10;d}}'

REGLE_AIRE_CM = [
    'L\'aire d\'un rectangle est sa longueur multipliée par sa largeur, **dans la même unité**.',
    '${{w}}~\\unit{mm}=' + couleur('{{eval:(w)/10;d}}', 1) + '~\\unit{cm}$ (car $10~\\unit{mm}=1~\\unit{cm}$).',
    '$$\\mathcal{A}={{L}}\\times' + couleur('{{eval:(w)/10;d}}', 1) + '=' + couleur(AIRE_CM)
    + '~\\unit{cm^2}$$',
]

ERREURS_CM = [
    erreur('{{eval:(L)*(w)}}', MSG_P4_1, 'Produit sans conversion'),
    erreur('{{eval:(L)*(w)/100;d}}', MSG_P4_2, 'Millimètres divisés par 100'),
    erreur('{{eval:2*((L)+(w)/10);d}}', MSG_P4_3, 'Périmètre'),
]

# --- v10 : quadrilatère codé (angle droit, côtés opposés égaux) -----------------------------------------

P4_CODE = variation(
    'Calcule l\'aire du quadrilatère $ABCD$ ci-dessous, en $\\unit{cm^2}$.\n\n'
    '```figure\nfenetre: -2.5 ; 15.5 ; -1.5 ; 7\naxes: non\ngrille: non\ntaille: moyenne\n'
    'description: Un quadrilatère ABCD codé : un angle droit en A, deux côtés opposés égaux (un trait) '
    'et les deux autres côtés égaux (deux traits). AB mesure {{L}} cm et BC mesure {{w}} mm.\n---\n'
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(11, 0, etiquette="bas-droite")\n'
    'C = point(11, 5, etiquette="haut-droite")\nD = point(0, 5, etiquette="haut-gauche")\n'
    'polygone(A, B, C, D)\nangle(B, A, D, marque="carre")\n'
    'marque_segment(A, B, traits=1)\nmarque_segment(D, C, traits=1)\n'
    'marque_segment(B, C, traits=2)\nmarque_segment(A, D, traits=2)\n'
    'texte(3, -0.3, "AB = {{L}} cm", ancre="haut")\n'
    'texte(11.3, 2.5, "BC = {{w}} mm", ancre="gauche")\n```\n\n'
    '_La figure n\'est pas en vraie grandeur. Les côtés codés de la même façon ont la même longueur._\n\n'
    '$\\mathcal{A}=?~\\unit{cm^2}$',
    [var('L', '5..12'), var('w', '20..90')],
    [case(AIRE_CM, ERREURS_CM)],
    ['$ABCD$ a un angle droit et ses côtés opposés sont égaux : c\'est un **rectangle**.'] + REGLE_AIRE_CM,
    'Que peux-tu dire d\'un quadrilatère qui a un angle droit et ses côtés opposés égaux ? Les '
    'deux longueurs sont dans deux unités différentes : mets-les dans la même.',
    ['w < 10*L', '20*(L)+2*(w) != (L)*(w)'],
)

# --- v11 : diagonales codées (même milieu, même longueur) -----------------------------------------------

P4_DIAGONALES = variation(
    'Calcule l\'aire du quadrilatère $ABCD$ ci-dessous, en $\\unit{cm^2}$.\n\n'
    '```figure\nfenetre: -2.5 ; 15.5 ; -1.5 ; 7\naxes: non\ngrille: non\ntaille: moyenne\n'
    'description: Un quadrilatère ABCD et ses diagonales qui se coupent en O. Les quatre segments OA, '
    'OB, OC et OD sont codés de la même façon : ils ont la même longueur. AB mesure {{L}} cm et BC '
    'mesure {{w}} mm.\n---\n'
    'A = point(0, 0, etiquette="bas-gauche")\nB = point(11, 0, etiquette="bas-droite")\n'
    'C = point(11, 5, etiquette="haut-droite")\nD = point(0, 5, etiquette="haut-gauche")\n'
    'polygone(A, B, C, D)\nsegment(A, C)\nsegment(B, D)\n'
    'O = milieu(A, C, etiquette="bas")\n'
    'marque_segment(A, O, traits=1)\nmarque_segment(O, C, traits=1)\n'
    'marque_segment(B, O, traits=1)\nmarque_segment(O, D, traits=1)\n'
    'texte(3, -0.3, "AB = {{L}} cm", ancre="haut")\n'
    'texte(11.3, 2.5, "BC = {{w}} mm", ancre="gauche")\n```\n\n'
    '_La figure n\'est pas en vraie grandeur. Les segments codés de la même façon ont la même '
    'longueur._\n\n$\\mathcal{A}=?~\\unit{cm^2}$',
    [var('L', '5..12'), var('w', '20..90')],
    [case(AIRE_CM, ERREURS_CM)],
    ['Les diagonales de $ABCD$ se coupent en leur milieu $O$ (on a $OA=OC$ et $OB=OD$) et ont la même '
     'longueur ($OA=OB$ donc $AC=BD$) : $ABCD$ est un **rectangle**.'] + REGLE_AIRE_CM,
    'Quel quadrilatère a des diagonales de même longueur qui se coupent en leur milieu ? Les deux '
    'longueurs sont dans deux unités différentes : mets-les dans la même.',
    ['w < 10*L', '20*(L)+2*(w) != (L)*(w)'],
)


def specs_p4_cm(vi, nom):
    out = []
    for L, w in [(8, 35), (12, 60), (6, 20)]:
        v = {'L': L, 'w': w}
        bonne = round(L * w / 10, 9)
        out += [
            spec('%s : %d cm sur %d mm : %s cm²' % (nom, L, w, fr(bonne)), vi, v, 'correct', [fr(bonne)]),
            spec('%s : %d cm sur %d mm, erreur produit sans conversion' % (nom, L, w), vi, v,
                 'incorrect', [fr(L * w)], MSG_P4_1),
            spec('%s : %d cm sur %d mm, erreur millimètres divisés par 100' % (nom, L, w), vi, v,
                 'incorrect', [fr(round(L * w / 100, 9))], MSG_P4_2),
            spec('%s : %d cm sur %d mm, erreur périmètre' % (nom, L, w), vi, v, 'incorrect',
                 [fr(round(2 * (L + w / 10), 9))], MSG_P4_3),
        ]
    v = {'L': 8, 'w': 35}
    out.append(spec('%s : 28 saisi 28,0 : forme non optimale' % nom, vi, {'L': 8, 'w': 50},
                    'unoptimal_form', ['40.0'], None, ['zeros']))
    out.append(spec('%s : 28 cm² saisi sans zéro inutile' % nom, vi, {'L': 8, 'w': 35}, 'correct',
                    ['28']))
    return out


# --- v12 : terrain en m et cm ----------------------------------------------------------------------------

P4_TERRAIN = variation(
    'Un terrain rectangulaire mesure ${{L}}~\\unit{m}$ de long et ${{W}}~\\unit{cm}$ de large.\n\n'
    'Calcule son aire, en $\\unit{m^2}$.\n\n$\\mathcal{A}=?~\\unit{m^2}$',
    [var('L', '3..12'), var('w', '2..9'), var('W', 'eval:100*(w)')],
    [case('{{eval:(L)*(w)}}', [
        erreur('{{eval:(L)*(W)}}', MSG_P4_1, 'Produit sans conversion'),
        erreur('{{eval:(L)*(w)*10}}', MSG_P4_4, 'Centimètres divisés par 10'),
        erreur('{{eval:2*((L)+(w))}}', MSG_P4_3, 'Périmètre'),
    ])],
    [
        'L\'aire d\'un rectangle est sa longueur multipliée par sa largeur, **dans la même unité**.',
        '${{W}}~\\unit{cm}=' + couleur('{{w}}', 1) + '~\\unit{m}$ (car $100~\\unit{cm}=1~\\unit{m}$).',
        '$$\\mathcal{A}={{L}}\\times' + couleur('{{w}}', 1) + '=' + couleur('{{eval:(L)*(w)}}')
        + '~\\unit{m^2}$$',
    ],
    'Les deux longueurs sont dans deux unités différentes : combien de centimètres y a-t-il dans un '
    'mètre ? Mets les deux longueurs dans la même unité avant de multiplier.',
    ['w < L', '2*((L)+(w)) != (L)*(w)'],
)


def specs_p4_terrain():
    out = []
    for L, w in [(7, 4), (12, 9), (3, 2)]:
        v = {'L': L, 'w': w}
        out += [
            spec('Terrain : %d m sur %d00 cm : %d m²' % (L, w, L * w), 0, v, 'correct', [str(L * w)]),
            spec('Terrain : %d m sur %d00 cm, erreur produit sans conversion' % (L, w), 0, v,
                 'incorrect', [str(L * w * 100)], MSG_P4_1),
            spec('Terrain : %d m sur %d00 cm, erreur centimètres divisés par 10' % (L, w), 0, v,
                 'incorrect', [str(L * w * 10)], MSG_P4_4),
            spec('Terrain : %d m sur %d00 cm, erreur périmètre' % (L, w), 0, v, 'incorrect',
                 [str(2 * (L + w))], MSG_P4_3),
        ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('a692569a', [P1_CINQ, P1_QUARTS],
        reindexer(specs_p1_cinq(), 0) + reindexer(specs_p1_quarts(), 1))
ajouter('d4f38d30', [P2_FRACTIONS], specs_p2())
ajouter('11bce2bf', [P3_MIXTE], specs_p3())
ajouter('fdd849f5', [P4_CODE, P4_DIAGONALES, P4_TERRAIN],
        reindexer(specs_p4_cm(0, 'Quadrilatère codé'), 0)
        + reindexer(specs_p4_cm(1, 'Diagonales codées'), 1)
        + reindexer(specs_p4_terrain(), 2))
