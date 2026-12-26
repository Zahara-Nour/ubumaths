"""Ajoute les erreurs prévues à 5 modèles publiés repris dans les séries du chapitre Lois à densité (Tle compl.),
partie 1.

Chantier series-tcomp-densite. Pistes validées par David (journal, « Erreurs prévues des publiés »). Source :
l'instantané de prod `scripts/questions/tcomp-series-densite-publies/` ; sortie :
`scripts/questions/tcomp-series-densite-erreurs/` (même dossier que les autres parties, ids disjoints).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre : contrôlé à la fin
du script face à la source.

Chaque erreur est écrite comme une expression (`{{eval:…}}`, `{{if:…|…|…}}`, ou une écriture exacte à racine),
évaluée ici sur TOUS les tirages (énumération complète des variables et des conditions) : aucune ne vaut la bonne
réponse ni une autre erreur de la même case sur un tirage. D'où, sur quelques cases, moins de trois erreurs.

Usage : python3 docs/wip/questions/series-tcomp-densite-erreurs-p1.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tcomp-series-densite-publies'
SORTIE = 'scripts/questions/tcomp-series-densite-erreurs'


# ---------------------------------------------------------------------------------------------
# Écriture des erreurs : X = calcul, G = calcul gardé par une condition (deux branches, même message),
# L = écriture exacte (racine) où les `{{…}}` sont des calculs
# ---------------------------------------------------------------------------------------------

def X(expr, message, label):
    return {'answer': '{{eval:' + expr + '}}', 'message': message, 'label': label}


def G(cond, expr_vrai, expr_faux, message, label):
    return {'answer': '{{if:' + cond + '|{{eval:' + expr_vrai + '}}|{{eval:' + expr_faux + '}}}}',
            'message': message, 'label': label}


def L(latex, message, label):
    return {'answer': latex, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Évaluateur des gabarits (même syntaxe que le moteur, pour les cas présents ici)
# ---------------------------------------------------------------------------------------------

def _racine(x):
    """Racine exacte si x est le carré d'un rationnel, sinon flottante."""
    x = Fraction(x)
    if x >= 0:
        n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
        if n * n == x.numerator and d * d == x.denominator:
            return Fraction(n, d)
    return math.sqrt(x)


FONCTIONS = {'abs': abs, 'max': max, 'min': min, 'F': Fraction, 'sqrt': _racine, 'round': round,
             'mod': lambda a, b: a % b, 'gcd': lambda a, b: Fraction(math.gcd(int(a), int(b)))}


def _py(expr):
    expr = expr.replace('^', '**').replace('&&', ' and ').replace('||', ' or ')
    return re.sub(r'(?<![\w.])(\d+)\b', r'F(\1)', expr)  # calcul exact, sans toucher x1, d2…


def _valeur(expr, env):
    v = eval(_py(expr), dict(FONCTIONS), dict(env))
    return Fraction(v) if isinstance(v, int) else v


def _fermante(s, i):
    """Indice de la fin du `{{…}}` ouvert en i."""
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separe(corps):
    """Découpe le corps d'un `{{if:…}}` sur les `|` de premier niveau (hors `||`)."""
    parts, prof, cur, i = [], 0, '', 0
    while i < len(corps):
        if corps.startswith('{{', i):
            prof += 1
            cur += '{{'
            i += 2
        elif corps.startswith('}}', i):
            prof -= 1
            cur += '}}'
            i += 2
        elif corps.startswith('||', i):
            cur += '||'
            i += 2
        elif corps[i] == '|' and prof == 0:
            parts.append(cur)
            cur = ''
            i += 1
        else:
            cur += corps[i]
            i += 1
    parts.append(cur)
    return parts


def _gabarit(g, env):
    """Valeur d'un gabarit fait d'un seul `{{eval}}` / `{{if}}` / `{{variable}}`."""
    corps = g[2:-2]
    if corps.startswith('eval:'):
        return _valeur(corps[5:].split(';')[0], env)
    if corps.startswith('if:'):
        cond, vrai, faux = _separe(corps[3:])
        return evalue(vrai if _valeur(cond, env) else faux, env)
    return env[corps.strip()]


def _morceaux(s):
    """Découpe une écriture en morceaux : texte, ou gabarit `{{…}}` de premier niveau."""
    out, i = [], 0
    while i < len(s):
        if s.startswith('{{', i):
            j = _fermante(s, i)
            out.append((True, s[i:j]))
            i = j
        else:
            j = s.find('{{', i)
            j = len(s) if j < 0 else j
            out.append((False, s[i:j]))
            i = j
    return out


def evalue(gabarit, env):
    """Valeur numérique d'un gabarit, ou d'une écriture LaTeX à `\\frac` et `\\sqrt` dont les nombres sont des
    gabarits."""
    g = gabarit.strip()
    if g.startswith('{{') and _fermante(g, 0) == len(g):
        return _gabarit(g, env)
    expr = ''.join('(' + repr(_gabarit(t, env)) + ')' if est else t for est, t in _morceaux(g))
    expr = expr.replace(' ', '')
    while '\\frac' in expr or '\\sqrt' in expr:
        expr = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', expr)
        expr = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', expr)
    return eval(expr, {'Fraction': Fraction, 'sqrt': _racine})


# ---------------------------------------------------------------------------------------------
# Tirages : énumération complète des variables d'une variation (intervalles `lo..hi`, bornes calculées,
# variables calculées `{{eval:…}}`), filtrée par les conditions
# ---------------------------------------------------------------------------------------------

def tirages(variation):
    variables = variation.get('variables', [])
    conditions = variation.get('conditions') or []
    out = []

    def borne(e, env):
        return re.sub(r'\{\{eval:([^}]*)\}\}', lambda m: str(_valeur(m.group(1), env)), e)

    def rec(i, env):
        if i == len(variables):
            if all(_valeur(c, env) for c in conditions):
                out.append(env)
            return
        nom, e = variables[i]['name'], variables[i]['expression']
        if '..' not in e:
            assert e.startswith('{{eval:') and _fermante(e, 0) == len(e), e
            rec(i + 1, {**env, nom: _valeur(e[7:-2], env)})
            return
        lo, hi = borne(e, env).split('..')
        for x in range(int(Fraction(lo)), int(Fraction(hi)) + 1):
            rec(i + 1, {**env, nom: Fraction(x)})

    rec(0, {})
    return out


def egal(x, y):
    return abs(float(x) - float(y)) < 1e-9


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# 3cfcc718 — constante de normalisation
M_K_LONGUEUR_INV = 'Tu as donné la longueur de l\'intervalle : k fois cette longueur vaut 1, donc k en est l\'inverse.'
M_K_UN = 'Ce n\'est pas k qui vaut 1, c\'est l\'aire sous la courbe : k fois la longueur de l\'intervalle.'
M_K_LONGUEUR = 'Relis la longueur de l\'intervalle : c\'est la borne de droite moins la borne de gauche.'
M_K_DEMI = 'Une primitive de kx est kx²/2 : n\'oublie pas de diviser par 2.'
M_K_HAUTEUR = 'Le domaine est un triangle : sa hauteur est la valeur de f à la borne de droite, pas k.'
M_K_INVERSE = 'Pour résoudre k fois un nombre égal à 1, on divise 1 par ce nombre : tu as donné l\'inverse de k.'

# 6b26aba3 — probabilité = aire
M_P_PROP = 'La probabilité n\'est pas proportionnelle à t : la densité n\'est pas constante, calcule l\'aire du' \
           ' triangle colorié.'
M_P_COMPL = 'Tu as calculé l\'aire à droite de t : P(X ≤ t) est l\'aire colorée, à gauche de t.'

# df88eea9 — espérance par une intégrale
M_E_PRODUIT = 'L\'espérance est l\'intégrale du produit x f(x), pas de f seule ni de x seul.'
M_E_MILIEU = 'La densité n\'est pas constante : l\'espérance n\'est pas le milieu de l\'intervalle, calcule' \
             ' l\'intégrale de x f(x).'
M_E_PRIMITIVE = 'Vérifie ta primitive : quand l\'exposant augmente de 1, on divise par le nouvel exposant.'

# 2af6296f — variance à partir de la loi
M_V_ORDRE = 'Une variance est positive : V(X) = E(X²) − E(X)², dans cet ordre.'
M_V_KONIG = 'La variance est E(X²) − E(X)² : calcule les deux termes, puis leur différence.'
M_V_PROBA = 'Chaque carré d\'écart se multiplie par sa probabilité : V(X) est la somme des pₖ (xₖ − E(X))².'

# bad86bec — écart-type
M_S_VARIANCE = 'Tu as donné la variance : l\'écart-type est sa racine carrée.'
M_S_DEMI = 'Prendre la racine carrée, ce n\'est pas diviser par 2 : σ(X) = √V(X).'
M_S_NUMERATEUR = 'La racine d\'un quotient porte sur le numérateur et sur le dénominateur.'
M_S_KONIG = 'V(X) = E(X²) − E(X)² : retranche le carré de l\'espérance avant de prendre la racine.'
M_S_PROBA = 'Chaque carré d\'écart se multiplie par sa probabilité : V(X) est la somme des pₖ (xₖ − E(X))², puis' \
            ' σ(X) = √V(X).'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

SANS_P3 = '(x1-E)^2+(x2-E)^2+(x3-E)^2'
SANS_P4 = '(x1-E)^2+(x2-E)^2+(x3-E)^2+(x4-E)^2'


def variance(vi, n, sans_p, nb_valeurs):
    """2af6296f : E(X)² − E(X²) ; E(X²) seul (E(X)² seul quand E(X) = 0, où E(X²) est la variance) ;
    écarts au carré sans les probabilités (leur moyenne simple quand la somme vaut E(X²))."""
    return (vi, 0, [X('-W', M_V_ORDRE, 'Ordre inversé'),
                    G('S==0', 'E^2', f'Q/{n}', M_V_KONIG, 'Un seul terme'),
                    G(f'{sans_p}==Q/{n}', f'({sans_p})/{nb_valeurs}', sans_p, M_V_PROBA, 'Sans les probabilités')])


def ecart_type(vi, n, avec_numerateur):
    """bad86bec : variance ; variance / 2 ; racine du numérateur seul (si un dénominateur) ; √E(X²), ou sans
    les probabilités quand il n'y a pas de dénominateur."""
    erreurs = [X('N/D', M_S_VARIANCE, 'Variance'),
               X('N/(2*D)', M_S_DEMI, 'Variance / 2')]
    if avec_numerateur:
        erreurs += [L('\\frac{\\sqrt{ {{N}} }}{ {{D}} }', M_S_NUMERATEUR, 'Racine du numérateur seul'),
                    L('\\sqrt{ {{eval:Q/%d}} }' % n, M_S_KONIG, 'E(X²) sans retrancher E(X)²')]
    else:
        erreurs += [L('\\sqrt{ {{eval:' + SANS_P3 + '}} }', M_S_PROBA, 'Sans les probabilités')]
    return (vi, 0, erreurs)


ERREURS = {
    '3cfcc718': [
        (0, 0, [X('b-a', M_K_LONGUEUR_INV, 'Longueur'),
                X('1', M_K_UN, 'k = 1'),
                G('a==0', '1/(b+1)', '1/b', M_K_LONGUEUR, 'Longueur mal lue')]),
        (1, 0, [X('1/a^2', M_K_DEMI, 'Oubli du ½'),
                X('2/a', M_K_HAUTEUR, 'Hauteur k'),
                X('a^2/2', M_K_INVERSE, 'Inverse')]),
    ],
    '6b26aba3': [
        (0, 0, [X('t/a', M_P_PROP, 'Proportionnalité'),
                X('1-t^2/a^2', M_P_COMPL, 'Aire à droite')]),
    ],
    'df88eea9': [
        (0, 0, [G('a==2', 'a^2/2', '1', M_E_PRODUIT, 'Intégrale de f'),
                X('a/2', M_E_MILIEU, 'Milieu'),
                X('2*a', M_E_PRIMITIVE, 'Primitive sans diviseur')]),
        (1, 0, [X('1', M_E_PRODUIT, 'Intégrale de f'),
                X('1/2', M_E_MILIEU, 'Milieu'),
                X('k+1', M_E_PRIMITIVE, 'Primitive sans diviseur')]),
        (2, 0, [G('a==2', 'a^2/2', '1', M_E_PRODUIT, 'Intégrale de f'),
                X('a/2', M_E_MILIEU, 'Milieu'),
                X('3*a', M_E_PRIMITIVE, 'Primitive sans diviseur')]),
    ],
    '2af6296f': [variance(0, 10, SANS_P3, 3), variance(1, 10, SANS_P4, 4), variance(2, 8, SANS_P3, 3)],
    'bad86bec': [ecart_type(0, 4, True), ecart_type(1, 6, False), ecart_type(2, 6, True)],
}

# Cases à moins de trois erreurs, et pourquoi (dit au rapport)
MOINS_DE_TROIS = {
    ('6b26aba3', 0, 0): 'sur a = 2 et t = 1, puis a = 4 et t = 2, l\'aire sans le ½ et f(t) valent t/a ou la bonne'
                        ' réponse : aucune troisième vraie erreur distincte sur ces tirages',
}


# ---------------------------------------------------------------------------------------------
# Balayage des tirages : aucune erreur ne vaut la bonne réponse ni une autre erreur de la case
# ---------------------------------------------------------------------------------------------

def balaye(id8, m):
    nb = 0
    for vi, ci, erreurs in ERREURS[id8]:
        variation = m['variations'][vi]
        bonne = variation['blanks'][ci]['expectedAnswer']
        tous = tirages(variation)
        assert tous, f'{id8} v{vi}: aucun tirage'
        for env in tous:
            vals = [evalue(bonne, env)] + [evalue(e['answer'], env) for e in erreurs]
            for i, j in itertools.combinations(range(len(vals)), 2):
                assert not egal(vals[i], vals[j]), \
                    f'{id8} v{vi} case {ci}: {"bonne" if i == 0 else erreurs[i - 1]["label"]} = ' \
                    f'{erreurs[j - 1]["label"]} pour {dict((k, str(v)) for k, v in env.items())}'
            nb += 1
        for e in erreurs:
            assert len(e['answer']) <= 500, e
        assert 3 <= len(erreurs) <= 5 or (id8, vi, ci) in MOINS_DE_TROIS, (id8, vi, ci)
        print(f'  {id8} v{vi} case {ci} : {len(erreurs)} erreurs, {len(tous)} tirages')
    return nb


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, sur un tirage choisi
# ---------------------------------------------------------------------------------------------

def latex(v):
    if isinstance(v, float):
        raise ValueError(v)
    v = Fraction(v)
    signe = '-' if v < 0 else ''
    v = abs(v)
    if v.denominator == 1:
        return signe + str(v.numerator)
    return signe + '\\frac{%d}{%d}' % (v.numerator, v.denominator)


def rend(gabarit, env):
    """Écriture LaTeX d'une réponse sur un tirage : un nombre, ou les gabarits remplacés par leurs valeurs."""
    g = gabarit.strip()
    if g.startswith('{{') and _fermante(g, 0) == len(g):
        return latex(_gabarit(g, env))
    return ''.join(latex(_gabarit(t, env)) if est else t for est, t in _morceaux(g))


SPEC_VARIABLES = {
    ('3cfcc718', 0): {'a': 2, 'b': 7},
    ('3cfcc718', 1): {'a': 4},
    ('6b26aba3', 0): {'a': 5, 't': 2},
    ('df88eea9', 0): {'a': 3},
    ('df88eea9', 1): {'k': 2},
    ('df88eea9', 2): {'a': 4},
    ('2af6296f', 0): {'x1': -1, 'd1': 2, 'd2': 2, 'a': 3, 'b': 4, 'c': 3},
    ('2af6296f', 1): {'x1': -2, 'd1': 1, 'd2': 2, 'd3': 1, 'a': 3, 'b': 2, 'c': 2, 'd': 3},
    ('2af6296f', 2): {'x1': 1, 'd1': 1, 'd2': 3, 'a': 3, 'b': 4, 'c': 1},
    ('bad86bec', 0): {'x1': -2, 'd1': 1, 'd2': 2, 'a': 1, 'b': 2, 'c': 1},
    ('bad86bec', 1): {'x1': -2, 'd1': 2, 'd2': 3, 'a': 3, 'b': 1, 'c': 2},
    ('bad86bec', 2): {'x1': -2, 'd1': 1, 'd2': 1, 'a': 1, 'b': 2, 'c': 3},
}

# Branches gardées : une spec de plus sur un tirage qui prend l'autre branche, (id8, variation, label) → variables
GARDES = {
    ('3cfcc718', 0, 'Longueur mal lue'): {'a': 0, 'b': 5},
    ('df88eea9', 0, 'Intégrale de f'): {'a': 2},
    ('df88eea9', 2, 'Intégrale de f'): {'a': 2},
    ('2af6296f', 0, 'Un seul terme'): {'x1': -4, 'd1': 2, 'd2': 4, 'a': 2, 'b': 2, 'c': 6},
    ('2af6296f', 1, 'Un seul terme'): {'x1': -4, 'd1': 1, 'd2': 2, 'd3': 3, 'a': 1, 'b': 1, 'c': 3, 'd': 5},
    ('2af6296f', 1, 'Sans les probabilités'): {'x1': 1, 'd1': 2, 'd2': 1, 'd3': 3, 'a': 1, 'b': 3, 'c': 4, 'd': 2},
    ('2af6296f', 2, 'Un seul terme'): {'x1': -4, 'd1': 2, 'd2': 3, 'a': 1, 'b': 1, 'c': 6},
    ('2af6296f', 2, 'Sans les probabilités'): {'x1': -4, 'd1': 2, 'd2': 2, 'a': 5, 'b': 2, 'c': 1},
}

# Message tel que le juge le rend (`question:specs` réécrit les formules) : aucun ici, les messages sont sans `$`
REECRIT = {}


def env_de(variation, base):
    """Tirage de l'énumération qui a ces variables de base."""
    for env in tirages(variation):
        if all(env[k] == v for k, v in base.items()):
            return env
    raise ValueError(base)


def specs(id8, m):
    out = []
    for vi, ci, erreurs in ERREURS[id8]:
        variation = m['variations'][vi]
        bonnes = [b['expectedAnswer'] for b in variation['blanks']]
        cas = [(e, SPEC_VARIABLES[(id8, vi)]) for e in erreurs]
        cas += [(e, GARDES[(id8, vi, e['label'])]) for e in erreurs if (id8, vi, e['label']) in GARDES]
        for e, base in cas:
            env = env_de(variation, base)
            reponses = [rend(b, env) if j != ci else rend(e['answer'], env) for j, b in enumerate(bonnes)]
            out.append({'description': 'Erreur prévue : ' + e['message'], 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in base.items()}, 'answers': reponses,
                        'expected': {'status': 'incorrect',
                                     'expectedErrorMessage': REECRIT.get(e['message'], e['message'])}})
    return out


# ---------------------------------------------------------------------------------------------
# Contrôle : rien d'autre ne change que les expectedErrors ajoutées et les specs ajoutées à la fin
# ---------------------------------------------------------------------------------------------

def controle(source, sortie, id8):
    s = copy.deepcopy(sortie)
    for vi, ci, _ in ERREURS[id8]:
        assert not source['variations'][vi]['blanks'][ci].get('expectedErrors'), (id8, vi, ci)
        del s['variations'][vi]['blanks'][ci]['expectedErrors']
    n = len(source.get('testSpecs', []))
    assert s['testSpecs'][:n] == source.get('testSpecs', []), id8
    assert all(t['expected']['status'] == 'incorrect' and t['expected']['expectedErrorMessage']
               for t in s['testSpecs'][n:]), id8
    s['testSpecs'] = s['testSpecs'][:n]
    if 'testSpecs' not in source:
        del s['testSpecs']
    assert s == source, f'{id8} : autre chose a changé'


os.makedirs(SORTIE, exist_ok=True)
total = 0
for id8 in ERREURS:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        source = json.load(f)
    m = copy.deepcopy(source)
    total += balaye(id8, m)
    for vi, ci, erreurs in ERREURS[id8]:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + specs(id8, m)
    controle(source, m, id8)
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE, '—', total, 'tirages balayés')
