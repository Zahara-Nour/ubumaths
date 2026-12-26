"""Ajoute les erreurs prévues (et leurs specs) à 14 des 31 modèles publiés repris dans les séries du
chantier series-seconde-reference, exportés dans scripts/questions/2-series-reference-publies/
(les 17 autres sont traités par un autre générateur, sur des ids disjoints).

Pistes validées par David : docs/wip/series-seconde-reference-progress.md, tableau « Erreurs prévues de
31 modèles publiés » (erreurs fixées en lisant les cases). Seules les cases d'écriture sans erreur
prévue en reçoivent ; variables, énoncés, réponses et autres variations ne changent pas.

Trois sortes de cases : nombre (valeur exacte), ensemble (réunion d'intervalles et de points, comparée
comme ensemble : ]-∞;0[ ∪ [0;+∞[ = ℝ) et expression littérale (a, b, x : comparée en plusieurs points).

Le juge compare la valeur : une erreur qui vaut la bonne réponse sur un tirage, ou une erreur écrite
avant elle, est gardée par `{{if:…}}` (sur ces tirages, elle prend la valeur d'une erreur ÉCRITE AVANT
elle dans la case, que `checkTemplate` accepte) ; la condition d'une garde n'a jamais de `||` (un
produit nul la remplace). `--tirages` parcourt les tirages de chaque case visée (exhaustif jusqu'à
1 500 000 tirages, sinon 200 000 tirages valides au hasard) et compte, pour chaque erreur, les tirages
où elle vaut la bonne réponse, ceux où elle vaut une erreur d'avant sans que sa garde joue (tout doit
être à 0), et ceux où sa garde joue.

Écarts aux pistes, avec leur raison :
- a1cd5403 v2 : aucune erreur prévue (avertissement gardé). Les deux réponses valent 0 : échanger le
  minimum et son abscisse ne change rien, et aucune autre erreur d'élève ne se prévoit sur « le
  minimum de x² est 0, atteint en 0 ».
- b0a94f05 v0 : la piste 1/(a − b) ne tient pas dans la case (numérateur d'une fraction de
  dénominateur ab) ; remplacée par 0, l'élève qui soustrait les numérateurs sans réduire au même
  dénominateur (1 − 1).
- 9c4f6b4f v1, 08c059b8 v1, 8bc8159f v2, 2d4c0b35, 214f91c0 : une erreur qui n'a de sens que sur une
  partie des tirages (k négatif, un seul sens d'inégalité) y est gardée par la valeur d'une erreur
  d'avant ; ailleurs elle porte son propre message.
- 8bc8159f v0, v1 et 214f91c0 v0, v1 : une quatrième erreur, k au lieu de √k (ou de 1/k), fréquente.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (préfixe
« Erreur prévue : » sur une variation visée ; l'export n'en porte aucune sur ces variations).

Usage :
  python3 docs/wip/questions/series-seconde-reference-publies-a.py scripts/questions/2-series-reference-publies
  python3 docs/wip/questions/series-seconde-reference-publies-a.py scripts/questions/2-series-reference-publies --tirages
"""
import itertools
import json
import math
import os
import random
import re
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]
TIRAGES = '--tirages' in sys.argv
PREFIXE = 'Erreur prévue : '
EXHAUSTIF_MAX = 1_500_000
ECHANTILLON = 200_000

# Le LaTeX des messages est réécrit à la résolution (espaces autour de =, <, >, des signes binaires ;
# parenthèses en \left( \right) ; ab → a b) : la spec attend le message obtenu, relevé par
# question:specs (expressions régulières, appliquées au message résolu)
REECRITURES = [
    (r'\$y=', '$y = '),
    (r'\$x=0\$', '$x = 0$'),
    (r'\$0\^2=0\$', '$0^2 = 0$'),
    (r'\$x([<>])0\$', r'$x \1 0$'),
    (r'\$x\^2=(-?\d+)\$', r'$x^2 = \1$'),
    (r'\$ab\$', '$a b$'),
    (r'\$x([+-])(\d+)=0\$', r'$x \1 \2 = 0$'),
    (r'\$b\^2-a\^2=\(b-a\)\(b\+a\)\$', r'$b^2 - a^2 = \\left( b - a \\right) \\left( b + a \\right)$'),
    (r'\$\(b-a\)\(a-b\)\$ n\'est pas \$b\^2-a\^2\$',
     r"$\\left( b - a \\right) \\left( a - b \\right)$ n'est pas $b^2 - a^2$"),
    (r'\$x\(x\+1\)=x\^2\+x\$, pas \$x\^2-x\$', r'$x \\left( x + 1 \\right) = x^2 + x$, pas $x^2 - x$'),
    (r'\$x\(1-x\)=x-x\^2\$, l\'opposé de \$x\^2-x\$',
     r"$x \\left( 1 - x \\right) = x - x^2$, l'opposé de $x^2 - x$"),
]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = re.sub(avant, apres, message)
    return message


# --- Évaluateur (rationnels exacts) ----------------------------------------------------------------
def _sqrt(x):
    x = F(x)
    n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if x >= 0 and n * n == x.numerator and d * d == x.denominator:
        return F(n, d)
    return math.sqrt(x)


ENV = {'F': F, 'min': min, 'max': max, 'abs': abs, 'sqrt': _sqrt,
       'gcd': lambda a, b: F(math.gcd(int(a), int(b))),
       'mod': lambda a, b: F(a) % F(b), 'floor': lambda x: F(math.floor(x))}
_CODES = {}


def code(expr):
    """Expression du modèle → code Python compilé (nombres en rationnels)"""
    if expr not in _CODES:
        py = expr.replace('^', '**')
        py = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)(?![\w.])', r'F("\1")', py)
        _CODES[expr] = compile(py, expr, 'eval')
    return _CODES[expr]


def ev(expr, vals):
    return eval(code(expr), ENV, vals)


def balayer(t, i):
    """Parcourt t depuis i (juste après un `{{`) jusqu'au `}}` qui le ferme ; renvoie (fin, positions
    des `|` de premier niveau). `\\{` `\\}` sont des accolades de LaTeX ; une accolade simple `{` se
    ferme par une `}` simple."""
    pile, j, barres = ['D'], i, []
    while j < len(t):
        if t[j] == '\\' and j + 1 < len(t) and t[j + 1] in '{}':
            j += 2
        elif t.startswith('{{', j):
            pile.append('D')
            j += 2
        elif t[j] == '{':
            pile.append('S')
            j += 1
        elif t[j] == '}' and pile[-1] == 'S':
            pile.pop()
            j += 1
        elif t.startswith('}}', j):
            pile.pop()
            j += 2
            if not pile:
                return j, barres
        else:
            if t[j] == '|' and pile == ['D']:
                barres.append(j)
            j += 1
    raise ValueError('accolades : ' + t)


def morceaux(t):
    """Texte → liste de str et de nœuds ('if', cond, alors, sinon) / ('eval', expr, suf) / ('var', nom, suf)"""
    out, i = [], 0
    while i < len(t):
        k = t.find('{{', i)
        while k > 0 and t[k - 1] == '\\':
            k = t.find('{{', k + 1)
        if k < 0:
            out.append(t[i:])
            break
        if k > i:
            out.append(t[i:k])
        fin, barres = balayer(t, k + 2)
        dedans = t[k + 2:fin - 2]
        if dedans.startswith('if:'):
            bs = [b - (k + 2) for b in barres]
            assert len(bs) == 2, t
            out.append(('if', dedans[3:bs[0]], morceaux(dedans[bs[0] + 1:bs[1]]),
                        morceaux(dedans[bs[1] + 1:])))
        else:
            corps, suf = dedans, ''
            m = re.fullmatch(r'(.*);([d+])', dedans, re.S)
            if m:
                corps, suf = m.group(1), m.group(2)
            if corps.startswith('eval:'):
                out.append(('eval', corps[5:], suf))
            else:
                out.append(('var', corps, suf))
        i = fin
    return out


_ARBRES = {}


def arbre(t):
    if t not in _ARBRES:
        _ARBRES[t] = morceaux(t)
    return _ARBRES[t]


def nb(x, suf=''):
    """Nombre en LaTeX : entier, décimal fini, sinon fraction"""
    x = F(x)
    signe = '+' if suf == '+' and x >= 0 else ''
    if x.denominator == 1:
        return signe + str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return signe + f'{x.numerator / x.denominator:.10f}'.rstrip('0').rstrip('.')
    moins = '-' if x < 0 else signe
    return f'{moins}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def rendre(parts, vals):
    out = []
    for p in parts:
        if isinstance(p, str):
            out.append(p)
        elif p[0] == 'if':
            out.append(rendre(p[2] if ev(p[1], vals) else p[3], vals))
        elif p[0] == 'eval':
            out.append(nb(ev(p[1], vals), p[2]))
        else:
            out.append(nb(vals[p[1]], p[2]))
    return ''.join(out)


def texte(t, vals):
    return rendre(arbre(t), vals)


# --- Valeurs comparées par le juge -----------------------------------------------------------------
INF = float('inf')


def nombre_latex(s):
    s = s.replace(' ', '')
    signe = 1
    if s.startswith('+'):
        s = s[1:]
    if s.startswith('-'):
        signe, s = -1, s[1:]
    if s == '\\infty':
        return signe * INF
    m = re.fullmatch(r'\\frac\{(\d+)\}\{(\d+)\}', s)
    if m:
        return signe * float(F(int(m.group(1)), int(m.group(2))))
    m = re.fullmatch(r'\\sqrt\{(\d+)\}', s)
    if m:
        return signe * math.sqrt(int(m.group(1)))
    return signe * float(F(s))


def arrondi(x):
    return x if math.isinf(x) else round(x, 9)


def ensemble(s):
    """LaTeX d'un ensemble de réels → réunion normalisée d'intervalles (lo, lo fermé, hi, hi fermé)"""
    s = s.replace(' ', '')
    morceaux_ = []
    for part in s.split('\\cup'):
        if part == '\\varnothing':
            continue
        m = re.fullmatch(r'\\mathbb\{R\}\\setminus\\\{(.*)\\\}', part)
        if m:
            pts = sorted(arrondi(nombre_latex(x)) for x in m.group(1).split(';'))
            bornes = [-INF] + pts + [INF]
            morceaux_ += [(bornes[i], False, bornes[i + 1], False) for i in range(len(bornes) - 1)]
        elif part == '\\mathbb{R}':
            morceaux_.append((-INF, False, INF, False))
        elif part.startswith('\\{'):
            assert part.endswith('\\}'), s
            for x in part[2:-2].split(';'):
                v = arrondi(nombre_latex(x))
                morceaux_.append((v, True, v, True))
        else:
            assert part[0] in '[]' and part[-1] in '[]', s
            lo, hi = part[1:-1].split(';')
            morceaux_.append((arrondi(nombre_latex(lo)), part[0] == '[', arrondi(nombre_latex(hi)),
                              part[-1] == ']'))
    morceaux_ = [p for p in morceaux_ if p[0] < p[2] or (p[0] == p[2] and p[1] and p[3])]
    morceaux_.sort(key=lambda p: (p[0], not p[1]))
    fusion = []
    for p in morceaux_:
        if fusion:
            q = fusion[-1]
            if q[2] > p[0] or (q[2] == p[0] and (q[3] or p[1])):
                if p[2] > q[2]:
                    fusion[-1] = (q[0], q[1], p[2], p[3])
                elif p[2] == q[2]:
                    fusion[-1] = (q[0], q[1], q[2], q[3] or p[3])
                continue
        fusion.append(p)
    return tuple(fusion)


POINTS = [{'a': F(3), 'b': F(7), 'x': F(5)}, {'a': F(-2), 'b': F(11), 'x': F(-4)},
          {'a': F(1, 2), 'b': F(13, 3), 'x': F(7, 5)}]


def expression(s):
    py = s.replace(' ', '').replace('^', '**')
    return tuple(eval(code(py), ENV, dict(p)) for p in POINTS)


def valeur(kind, t, vals):
    s = texte(t, vals)
    if kind == 'nombre':
        return F(s) if '\\' not in s else F(nombre_latex(s))
    if kind == 'ensemble':
        return ensemble(s)
    return expression(s)


def domaine(expr):
    """Tirage d'une variable : liste de valeurs (None si calculée)"""
    if expr.startswith('eval:'):
        return None
    if '|' in expr:
        return [F(x) for x in expr.split('|')]
    m = re.fullmatch(r'(-?\d+)\.\.(-?\d+)((?:!-?\d+)*)(;±)?', expr)
    if m:
        exclus = {int(x) for x in m.group(3).split('!') if x}
        vs = [F(x) for x in range(int(m.group(1)), int(m.group(2)) + 1) if x not in exclus]
        if m.group(4):
            vs = sorted(set(vs + [-v for v in vs]))
        return vs
    return [F(expr)]


def completer(variation, base):
    """Variables du tirage : celles données, puis les calculées dans l'ordre de déclaration"""
    vals = {}
    for v in variation['variables']:
        if v['expression'].startswith('eval:'):
            vals[v['name']] = F(ev(v['expression'][5:], vals))
        else:
            vals[v['name']] = F(base[v['name']])
    return vals


def valide(variation, vals):
    return all(ev(c, vals) for c in variation.get('conditions', []))


def tirages(variation):
    tires = [(v['name'], domaine(v['expression'])) for v in variation['variables']
             if domaine(v['expression']) is not None]
    taille = math.prod(len(d) for _, d in tires)
    if taille <= EXHAUSTIF_MAX:
        combos = itertools.product(*(d for _, d in tires))
        mode = f'exhaustif ({taille})'
    else:
        rnd = random.Random(2026)
        combos = (tuple(rnd.choice(d) for _, d in tires) for _ in itertools.count())
        mode = f'{ECHANTILLON} valides au hasard sur {taille}'
    noms = [n for n, _ in tires]

    def gen():
        valides = 0
        for combo in combos:
            vals = completer(variation, dict(zip(noms, combo)))
            if valide(variation, vals):
                valides += 1
                yield vals
                if taille > EXHAUSTIF_MAX and valides >= ECHANTILLON:
                    return
    return mode, gen()


# --- Erreurs et specs ------------------------------------------------------------------------------
def e(answer, message, label, specs, garde=None, gardes=()):
    """Erreur prévue, les variables (sans les calculées) de ses specs ; `garde` = (condition, réponse
    d'une erreur écrite avant) : sur ces tirages l'erreur prend cette valeur, et `gardes` sont des
    tirages où elle joue (la spec y attend le message de l'erreur d'avant)"""
    if garde:
        answer = f'{{{{if:{garde[0]}|{garde[1]}|{answer}}}}}'
    return {'erreur': {'answer': answer, 'message': message, 'label': label}, 'specs': specs,
            'garde': garde[0] if garde else None, 'gardes': list(gardes)}


def quatre(a, b, c, d):
    """Réponse selon le sens de l'inégalité : s = 0 (<), 1 (⩽), 2 (>), 3 (⩾)"""
    return f'{{{{if:s==0|{a}|{{{{if:s==1|{b}|{{{{if:s==2|{c}|{d}}}}}}}}}}}}}'


R = '\\mathbb{R}'
VIDE = '\\varnothing'
INFINI = '\\infty'

# (id8) → [(variation, case, sorte, [erreurs])]
LOT = {}

# --- 602bd8d7 : image par la fonction carré (v1 nombre négatif, v2 décimal) ------------------------
M_60_SIGNE = ("Le carré porte sur tout le nombre, signe compris : $({{eval:-(a)}})^2=({{eval:-(a)}})"
              "\\times({{eval:-(a)}})$, un produit de deux nombres négatifs.")
M_60_2A = ("Élever au carré, c'est multiplier le nombre par lui-même, pas par $2$ : $x^2=x\\times x$.")
M_60_M2A = ("Tu as calculé $2\\times({{eval:-(a)}})$ : élever au carré, c'est multiplier le nombre par"
            " lui-même.")
M_60_VIRG = ("Il y a deux fois plus de chiffres après la virgule dans le carré que dans le nombre :"
             " compte-les.")
M_60_DBL = "Élever au carré, c'est multiplier le nombre par lui-même, pas par $2$."
M_60_SG = "Un carré n'est jamais négatif : le produit de deux nombres négatifs est positif."
V_60_1 = {'a': 3}
V_60_2 = {'n': 3, 'd': 10, 'sg': -1}
LOT['602bd8d7'] = [
    # Double : 2a vaut a² pour a = 2, −2a y vaut −a² ; ils y prennent la valeur de −a², écrite avant
    (1, 0, 'nombre', [
        e('{{eval:-(a)^2}}', M_60_SIGNE, 'Signe hors du carré', [V_60_1]),
        e('{{eval:2*(a)}}', M_60_2A, 'Double au lieu du carré', [V_60_1],
          ('a==2', '{{eval:-(a)^2}}'), [{'a': 2}]),
        e('{{eval:-2*(a)}}', M_60_M2A, 'Double, signe gardé', [V_60_1],
          ('a==2', '{{eval:-(a)^2}}'), [{'a': 2}])]),
    # Double : vaut n²/d pour n = 2 et x positif ; signe gardé : vaut la réponse pour x positif ;
    # ils prennent alors la valeur de la virgule mal placée, écrite avant eux
    (2, 0, 'nombre', [
        e('{{eval:(n)^2/(d);d}}', M_60_VIRG, 'Virgule mal placée', [V_60_2]),
        e('{{eval:2*(x0);d}}', M_60_DBL, 'Double au lieu du carré', [V_60_2],
          ('(n-2)*(n-2)+(sg-1)*(sg-1)==0', '{{eval:(n)^2/(d);d}}'), [{'n': 2, 'd': 10, 'sg': 1}]),
        e('{{eval:-(n)^2/(d)^2;d}}', M_60_SG, 'Signe gardé', [V_60_2],
          ('sg==1', '{{eval:(n)^2/(d);d}}'), [{'n': 3, 'd': 10, 'sg': 1}])]),
]

# --- a1cd5403 : variations de la fonction carré (v0 décroissante, v1 croissante) ------------------
# v2 (minimum 0 atteint en 0) : aucune erreur prévue, voir l'en-tête
LOT['a1cd5403'] = [
    (0, 0, 'ensemble', [
        e(f'[0;+{INFINI}[', "Tu as donné l'intervalle où $f$ croît : elle décroît avant $0$, sur les"
          " nombres négatifs.", 'Intervalles échangés', [{}]),
        e(R, "$f$ n'est pas décroissante sur $\\mathbb{R}$ : elle décroît jusqu'en $0$, puis croît.",
          'ℝ entier', [{}]),
        e(f']-{INFINI};0[', "La consigne demande les bornes comprises : $0$ est dans l'intervalle,"
          " crochet fermé en $0$.", 'Borne 0 exclue', [{}])]),
    (1, 0, 'ensemble', [
        e(f']-{INFINI};0]', "Tu as donné l'intervalle où $f$ décroît : elle croît après $0$, sur les"
          " nombres positifs.", 'Intervalles échangés', [{}]),
        e(R, "$f$ n'est pas croissante sur $\\mathbb{R}$ : elle décroît jusqu'en $0$, puis croît.",
          'ℝ entier', [{}]),
        e(f']0;+{INFINI}[', "La consigne demande les bornes comprises : $0$ est dans l'intervalle,"
          " crochet fermé en $0$.", 'Borne 0 exclue', [{}])]),
]

# --- 71c7933f v2 case 2 : (x − a)² nul pour x = a -------------------------------------------------
LOT['71c7933f'] = [
    # a² : vaut a pour a = 1, vaut −a pour a = −1 ; il prend la valeur de −a, écrite avant lui
    (2, 1, 'nombre', [
        e('{{eval:-(a)}}', "Le carré est nul quand $x{{eval:-(a);+}}=0$ : attention au signe en"
          " isolant $x$.", 'Signe de la racine', [{'a': 3}]),
        e('0', "Tu as donné la valeur du carré : on demande la valeur de $x$ qui l'annule.",
          '0 au lieu de x', [{'a': 3}]),
        e('{{eval:(a)^2}}', "Tu as élevé le nombre au carré : on cherche le $x$ tel que"
          " $x{{eval:-(a);+}}=0$.", 'a²', [{'a': -4}],
          ('(a-1)*(a+1)==0', '{{eval:-(a)}}'), [{'a': 1}])]),
]

# --- a3f25691 v0 : b² − a² = (b − a)(?) -----------------------------------------------------------
LOT['a3f25691'] = [
    (0, 0, 'expr', [
        e('b-a', "Tu as recopié le premier facteur : $b^2-a^2=(b-a)(b+a)$, le second facteur est la"
          " somme.", 'Premier facteur recopié', [{}]),
        e('a-b', "Vérifie en développant : $(b-a)(a-b)$ n'est pas $b^2-a^2$, le second facteur est la"
          " somme.", 'Différence inversée', [{}]),
        e('b^2+a^2', "Les facteurs ne contiennent pas de carré : vérifie en développant le produit.",
          'Carrés gardés', [{}])]),
]

# --- d28706b9 v0 : x² − x = x(?) ------------------------------------------------------------------
LOT['d28706b9'] = [
    (0, 0, 'expr', [
        e('x+1', "Vérifie en développant : $x(x+1)=x^2+x$, pas $x^2-x$.", 'Signe changé', [{}]),
        e('1-x', "Vérifie en développant : $x(1-x)=x-x^2$, l'opposé de $x^2-x$.", 'Termes inversés',
          [{}]),
        e('x', "Il manque un terme : $x\\times x=x^2$, et $-x=x\\times(-1)$.", '−1 oublié', [{}])]),
]

# --- 9c4f6b4f : résoudre graphiquement x² = k (v0 k carré, v1 k ⩽ 0) -------------------------------
M_9C_POS = ("Il y a deux points de la courbe d'ordonnée ${{k}}$ : la courbe est symétrique, $-{{r}}$"
            " convient aussi.")
M_9C_K = ("Tu as donné ${{k}}$, l'ordonnée : les solutions sont les abscisses des points de la courbe"
          " d'ordonnée ${{k}}$.")
M_9C_PMK = ("Les solutions sont des abscisses : descends des deux points de la courbe d'ordonnée"
            " ${{k}}$ jusqu'à l'axe horizontal.")
M_9C_ECH = ("{{if:t==0|La droite d'équation $y=0$ touche la courbe en un point : $x=0$ est solution.|"
            "Aucun point de la courbe n'a une ordonnée négative : la droite d'équation $y={{k}}$ ne la"
            " coupe pas.}}")
M_9C_KN = ("Tu as donné ${{k}}$, l'ordonnée : aucun point de la courbe n'a une ordonnée négative, la"
           " droite d'équation $y={{k}}$ ne la coupe pas.")
M_9C_U = "Tu as résolu $x^2={{u}}$ : ici $x^2={{k}}$, et un carré n'est jamais négatif."
UN_R = '\\{ {{r}} \\}'
LOT['9c4f6b4f'] = [
    # {k} et {−k ; k} : valent {r} ou la réponse pour k = 1 ; ils prennent la valeur de {r}
    (0, 0, 'ensemble', [
        e(UN_R, M_9C_POS, 'Solution négative oubliée', [{'k': 4}]),
        e('\\{ {{k}} \\}', M_9C_K, 'Ordonnée au lieu des abscisses', [{'k': 4}], ('k==1', UN_R),
          [{'k': 1}]),
        e('\\{ -{{k}} ; {{k}} \\}', M_9C_PMK, '±k au lieu de ±√k', [{'k': 9}], ('k==1', UN_R),
          [{'k': 1}])]),
    # {k} et {−√u ; √u} n'ont de sens que pour k < 0 ; pour k = 0, ils prennent la valeur de ∅
    (1, 0, 'ensemble', [
        e(f'{{{{if:t==0|{VIDE}|\\{{ 0 \\}}}}}}', M_9C_ECH, '∅ et {0} échangés',
          [{'t': 0, 'u': 1}, {'t': 1, 'u': 3}]),
        e('\\{ {{k}} \\}', M_9C_KN, 'Ordonnée au lieu des abscisses', [{'t': 1, 'u': 2}],
          ('t==0', VIDE), [{'t': 0, 'u': 2}]),
        e('\\{ -\\sqrt{ {{u}} } ; \\sqrt{ {{u}} } \\}', M_9C_U, 'Signe de k oublié', [{'t': 1, 'u': 4}],
          ('t==0', VIDE), [{'t': 0, 'u': 4}])]),
]


# --- 08c059b8 et 8bc8159f : x² < k, quatre sens ---------------------------------------------------
def inequations_carre(b, k_tex, graphique):
    """Trois erreurs d'une inéquation x² ⋚ k, k > 0, de solutions ±b"""
    m_pos = ("Les nombres négatifs comptent aussi : leur carré est positif. "
             + ("Lis toutes les abscisses, la courbe est symétrique par rapport à l'axe des ordonnées."
                if graphique else "Les solutions se placent de part et d'autre de $0$."))
    if graphique:
        m_sens = ("Tu as pris l'autre partie de la courbe : les solutions sont les abscisses des points"
                  " {{if:s<2|situés sous|situés au-dessus de}} la droite d'équation $y=" + k_tex + "$.")
    else:
        m_sens = ("{{if:s<2|$x^2$ est petit quand $x$ est proche de $0$ : les solutions sont entre"
                  " les deux bornes.|$x^2$ est grand quand $x$ est loin de $0$ : les solutions sont en"
                  " dehors de l'intervalle entre les deux bornes.}}")
    m_croch = ("{{if:s*(s-2)==0|L'inégalité est stricte : les bornes ne sont pas solutions, crochets"
               " ouverts.|L'inégalité est large : les bornes sont solutions, crochets fermés.}}")
    return [
        (quatre(f']-{INFINI};{b}[', f']-{INFINI};{b}]', f']{b};+{INFINI}[', f'[{b};+{INFINI}['),
         m_pos, 'Solutions positives seules'),
        (quatre(f']-{INFINI};-{b}[\\cup]{b};+{INFINI}[', f']-{INFINI};-{b}]\\cup[{b};+{INFINI}[',
                f']-{b};{b}[', f'[-{b};{b}]'), m_sens, 'Entre et en dehors échangés'),
        (quatre(f'[-{b};{b}]', f']-{b};{b}[', f']-{INFINI};-{b}]\\cup[{b};+{INFINI}[',
                f']-{INFINI};-{b}[\\cup]{b};+{INFINI}['), m_croch, 'Crochets inversés'),
    ]


def inequations_carre_negatif(graphique):
    """Trois erreurs d'une inéquation x² ⋚ k, k < 0"""
    rac = '\\sqrt{ {{eval:-(k)}} }'
    m_ech = ("La courbe est entièrement au-dessus de la droite d'équation $y={{k}}$ : un carré est"
             " toujours plus grand qu'un nombre négatif." if graphique else
             "Un carré est positif ou nul, donc toujours plus grand qu'un nombre négatif.")
    return [
        e(f'{{{{if:s<2|{R}|{VIDE}}}}}', m_ech, '∅ et ℝ échangés', [{'k': -3, 's': 0}, {'k': -2, 's': 3}]),
        e(quatre(f']-{rac};{rac}[', f'[-{rac};{rac}]', f']-{INFINI};-{rac}[\\cup]{rac};+{INFINI}[',
                 f']-{INFINI};-{rac}]\\cup[{rac};+{INFINI}['),
          "Tu as résolu avec ${{eval:-(k)}}$ : ici le second membre est ${{k}}$, négatif, et un carré"
          " n'est jamais négatif.", 'Signe de k oublié', [{'k': -3, 's': 1}, {'k': -4, 's': 2}]),
        e(f'{{{{if:s==2|]0;+{INFINI}[|[0;+{INFINI}[}}}}',
          "Un carré est positif pour tout réel $x$, négatif compris : $x^2\\geqslant 0>{{k}}$.",
          'x positif au lieu de x² positif', [{'k': -2, 's': 2}], ('s<2', R), [{'k': -2, 's': 1}]),
    ]


R_08 = inequations_carre('{{r}}', '{{k}}', True)
LOT['08c059b8'] = [
    (0, 0, 'ensemble', [e(a, m, l, [{'k': 4, 's': i}, {'k': 9, 's': 3 - i}]) for i, (a, m, l) in enumerate(R_08)]),
    # x positif : n'a de sens que pour > et ⩾ ; pour < et ⩽, il prend la valeur de ℝ, écrite avant
    (1, 0, 'ensemble', inequations_carre_negatif(True)),
]

R_8B0 = inequations_carre('{{n}}', '{{k}}', False)
R_8B1 = inequations_carre('\\sqrt{ {{k}} }', '{{k}}', False)
M_8B_K = ("Les bornes sont les nombres dont le carré vaut ${{k}}$ : prends la racine carrée de"
          " ${{k}}$.")
LOT['8bc8159f'] = [
    # k au lieu de √k : vaut la réponse pour n = 1 ; il prend la valeur des solutions positives seules
    (0, 0, 'ensemble', [e(a, m, l, [{'n': 3, 's': i}, {'n': 5, 's': 3 - i}]) for i, (a, m, l) in enumerate(R_8B0)]
     + [e(quatre(']-{{k}};{{k}}[', '[-{{k}};{{k}}]', f']-{INFINI};-{{{{k}}}}[\\cup]{{{{k}}}};+{INFINI}[',
                 f']-{INFINI};-{{{{k}}}}]\\cup[{{{{k}}}};+{INFINI}['),
            M_8B_K, 'k au lieu de √k', [{'n': 2, 's': 0}, {'n': 4, 's': 3}],
            ('n==1', R_8B0[0][0]), [{'n': 1, 's': 2}])]),
    (1, 0, 'ensemble', [e(a, m, l, [{'k': 5, 's': i}, {'k': 7, 's': 3 - i}]) for i, (a, m, l) in enumerate(R_8B1)]
     + [e(quatre(']-{{k}};{{k}}[', '[-{{k}};{{k}}]', f']-{INFINI};-{{{{k}}}}[\\cup]{{{{k}}}};+{INFINI}[',
                 f']-{INFINI};-{{{{k}}}}]\\cup[{{{{k}}}};+{INFINI}['),
            M_8B_K, 'k au lieu de √k', [{'k': 3, 's': 1}, {'k': 6, 's': 2}])]),
    (2, 0, 'ensemble', inequations_carre_negatif(False)),
    (3, 0, 'ensemble', [
        e(quatre('\\{ 0 \\}', VIDE, R, f'{R}\\setminus\\{{ 0 \\}}'),
          "{{if:s*(s-2)==0|L'inégalité est stricte : $0^2=0$, donc $x=0$ ne convient pas.|"
          "L'inégalité est large : $0^2=0$, donc $x=0$ convient.}}",
          'Large et stricte confondues', [{'s': 0}, {'s': 1}, {'s': 2}, {'s': 3}]),
        e(quatre(f'{R}\\setminus\\{{ 0 \\}}', R, VIDE, '\\{ 0 \\}'),
          "Un carré est toujours positif ou nul, et nul seulement pour $x=0$.", 'Sens inversé',
          [{'s': 0}, {'s': 1}, {'s': 2}, {'s': 3}]),
        e(quatre(f']-{INFINI};0[', f']-{INFINI};0]', f']0;+{INFINI}[', f'[0;+{INFINI}['),
          "Tu as résolu sur $x$ au lieu de $x^2$ : un nombre négatif a un carré positif.",
          'x positif au lieu de x² positif', [{'s': 0}, {'s': 1}, {'s': 2}, {'s': 3}])]),
]

# --- 37f39db3 : antécédents par la fonction carré (v0 p²/q², v1 décimal n²/100) --------------------
M_37_POS = ("Un nombre et son opposé ont le même carré : l'équation a deux solutions, opposées.")
M_37_CAR = ("Tu as donné le nombre lui-même : les solutions sont les nombres dont le carré vaut ce"
            " nombre, ses racines carrées.")
M_37_NUM = "La racine carrée porte sur le numérateur et sur le dénominateur."
M_37_VIRG = ("Vérifie en élevant au carré : le carré a deux fois plus de chiffres après la virgule que"
             " le nombre.")
V_37 = {'p': 2, 'q': 3}
CAR_37 = '\\{ {{eval:-(p)^2/(q)^2}} ; {{eval:(p)^2/(q)^2}} \\}'
LOT['37f39db3'] = [
    # Numérateur seul raciné : vaut les carrés non racinés pour p = 1 ; il en prend la valeur
    (0, 0, 'ensemble', [
        e('\\{ {{eval:(p)/(q)}} \\}', M_37_POS, 'Solution négative oubliée', [V_37]),
        e(CAR_37, M_37_CAR, 'Nombre non raciné', [V_37]),
        e('\\{ {{eval:-(p)/(q)^2}} ; {{eval:(p)/(q)^2}} \\}', M_37_NUM, 'Numérateur seul raciné',
          [{'p': 3, 'q': 4}], ('p==1', CAR_37), [{'p': 1, 'q': 3}])]),
    (1, 0, 'ensemble', [
        e('\\{ {{eval:(n)/10}} \\}', M_37_POS, 'Solution négative oubliée', [{'n': 12}]),
        e('\\{ {{eval:-(n)^2/100}} ; {{eval:(n)^2/100}} \\}', M_37_CAR, 'Nombre non raciné', [{'n': 7}]),
        e('\\{ {{eval:-(n)/100}} ; {{eval:(n)/100}} \\}', M_37_VIRG, 'Virgule mal placée',
          [{'n': 12}])]),
]

# --- 1048e462 : la fonction inverse (v1 ensemble de définition, v2 image de ±p/q) ------------------
V_10 = {'p': 2, 'q': 5, 'sg': -1}
LOT['1048e462'] = [
    (1, 0, 'ensemble', [
        e(R, "$0$ n'a pas d'inverse : $\\dfrac{1}{0}$ n'existe pas, il faut retirer $0$.", 'ℝ entier',
          [{}]),
        e(f']0;+{INFINI}[', "Les nombres négatifs ont aussi un inverse : $\\dfrac{1}{-2}=-\\dfrac{1}{2}$."
          " Seul $0$ est exclu.", 'Nombres positifs seuls', [{}]),
        e('\\{ 0 \\}', "$0$ est la valeur interdite : c'est le seul réel à retirer de $\\mathbb{R}$.",
          'Valeur interdite au lieu de l’ensemble', [{}])]),
    (2, 0, 'nombre', [
        e('{{eval:-(sg)*(q)/(p)}}', "L'inverse d'un nombre a le même signe que lui.", 'Signe changé',
          [V_10]),
        e('{{eval:(sg)*(p)/(q)}}', "Tu as recopié le nombre : pour l'inverse d'une fraction, on échange"
          " le numérateur et le dénominateur.", 'Nombre recopié', [V_10]),
        e('{{eval:-(sg)*(p)/(q)}}', "Tu as donné l'opposé : l'inverse de $x$ est le nombre qui,"
          " multiplié par $x$, donne $1$.", 'Opposé au lieu de l’inverse', [V_10])]),
]

# --- b0a94f05 v0 : 1/b − 1/a = ?/(ab) ---------------------------------------------------------------
LOT['b0a94f05'] = [
    (0, 0, 'expr', [
        e('b-a', "Vérifie : $\\dfrac{1}{b}=\\dfrac{a}{ab}$ et $\\dfrac{1}{a}=\\dfrac{b}{ab}$, on garde"
          " l'ordre de la soustraction.", 'Ordre de la soustraction inversé', [{}]),
        e('a+b', "C'est une différence : on soustrait les numérateurs, on ne les ajoute pas.",
          'Somme au lieu de la différence', [{}]),
        e('0', "Avant de soustraire, on réduit au même dénominateur $ab$ : $\\dfrac{1}{b}=\\dfrac{a}{ab}$.",
          'Numérateurs soustraits sans réduire', [{}])]),
]

# --- 60207cfd v0 : résoudre graphiquement 1/x = k ---------------------------------------------------
MOINS_R = '\\{ {{eval:-(r)}} \\}'
LOT['60207cfd'] = [
    # {k} : vaut {r} pour r = ±1 ; il prend la valeur de {−r}, écrite avant lui
    (0, 0, 'ensemble', [
        e(MOINS_R, "Vérifie le signe : l'inverse d'un nombre a le même signe que lui.", 'Signe changé',
          [{'r': 2}]),
        e('\\{ {{k}} \\}', "Tu as donné l'ordonnée : la solution est l'abscisse du point de la courbe,"
          " lue sur l'axe horizontal.", 'Ordonnée au lieu de l’abscisse', [{'r': -2}],
          ('(r-1)*(r+1)==0', MOINS_R), [{'r': 1}]),
        e('\\{ {{eval:-(r)}} ; {{r}} \\}', "La courbe de la fonction inverse ne coupe une droite"
          " horizontale qu'en un seul point : une seule solution.", 'Deux solutions opposées',
          [{'r': 0.5}])]),
]


# --- 2d4c0b35 et 214f91c0 : 1/x < k, quatre sens ---------------------------------------------------
def inequations_inverse(b, positif, graphique, k_tex=None, gardes_k=None):
    """Erreurs d'une inéquation 1/x ⋚ k de borne b (b > 0 si positif)"""
    if graphique:
        m_sens = ("{{if:s<2|Tu as pris les points de la courbe au-dessus de la droite : on cherche ceux"
                  " situés en dessous.|Tu as pris les points de la courbe sous la droite : on cherche"
                  " ceux situés au-dessus.}}")
    else:
        m_sens = ("La fonction inverse est décroissante sur $]-\\infty;0[$ et sur $]0;+\\infty[$ :"
                  " passer à l'inverse change le sens de l'inégalité.")
    m_zero = "$0$ n'a pas d'inverse : il n'est jamais solution, crochet ouvert en $0$."
    if positif:
        sens = quatre(f']0;{b}[', f']0;{b}]', f']-{INFINI};0[\\cup]{b};+{INFINI}[',
                      f']-{INFINI};0[\\cup[{b};+{INFINI}[')
        zero = quatre(f']-{INFINI};0]\\cup]{b};+{INFINI}[', f']-{INFINI};0]\\cup[{b};+{INFINI}[',
                      f'[0;{b}[', f'[0;{b}]')
        branche = (f'{{{{if:s==0|]{b};+{INFINI}[|[{b};+{INFINI}[}}}}',
                   "Pour $x<0$, $\\dfrac{1}{x}$ est négatif, donc plus petit que le second membre,"
                   " positif : les nombres négatifs sont aussi solutions.", 'Branche négative oubliée',
                   's>1')
        k_rep = quatre(f']-{INFINI};0[\\cup]{k_tex};+{INFINI}[', f']-{INFINI};0[\\cup[{k_tex};+{INFINI}[',
                       f']0;{k_tex}[', f']0;{k_tex}]') if k_tex else None
    else:
        sens = quatre(f']-{INFINI};{b}[\\cup]0;+{INFINI}[', f']-{INFINI};{b}]\\cup]0;+{INFINI}[',
                      f']{b};0[', f'[{b};0[')
        zero = quatre(f']{b};0]', f'[{b};0]', f']-{INFINI};{b}[\\cup[0;+{INFINI}[',
                      f']-{INFINI};{b}]\\cup[0;+{INFINI}[')
        branche = (f'{{{{if:s==2|]-{INFINI};{b}[|]-{INFINI};{b}]}}}}',
                   "Pour $x>0$, $\\dfrac{1}{x}$ est positif, donc plus grand que le second membre,"
                   " négatif : les nombres positifs sont aussi solutions.", 'Branche positive oubliée',
                   's<2')
        k_rep = quatre(f']{k_tex};0[', f'[{k_tex};0[', f']-{INFINI};{k_tex}[\\cup]0;+{INFINI}[',
                       f']-{INFINI};{k_tex}]\\cup]0;+{INFINI}[') if k_tex else None
    return sens, m_sens, zero, m_zero, branche, k_rep


def lot_inverse(b, positif, graphique, nom, specs, garde_specs, k_tex=None, k_garde=None, k_specs=()):
    sens, m_sens, zero, m_zero, branche, k_rep = inequations_inverse(b, positif, graphique, k_tex)
    erreurs = [
        e(sens, m_sens, 'Sens inversé', [{**specs[0], 's': 0}, {**specs[1], 's': 2}]),
        e(zero, m_zero, '0 inclus', [{**specs[0], 's': 1}, {**specs[1], 's': 3}]),
        e(branche[0], branche[1], branche[2],
          [{**specs[0], 's': 0 if positif else 2}, {**specs[1], 's': 1 if positif else 3}],
          (branche[3], sens), [{**garde_specs, 's': 2 if positif else 0}]),
    ]
    if k_tex:
        erreurs.append(e(k_rep, "La borne vient de l'équation $\\dfrac{1}{x}=k$ : c'est l'inverse du"
                         " nombre du second membre, pas ce nombre.", 'k au lieu de 1/k',
                         list(k_specs), (k_garde[0], sens), [k_garde[1]]))
    return erreurs


LOT['2d4c0b35'] = [
    # Branche oubliée : n'a de sens que d'un côté (> et ⩾ pour r > 0, < et ⩽ pour r < 0) ; de l'autre,
    # elle prend la valeur du sens inversé, écrit avant elle
    (0, 0, 'ensemble', lot_inverse('{{r}}', True, True, '2d4c0b35',
                                   [{'r': 2}, {'r': 0.5}], {'r': 1})),
    (1, 0, 'ensemble', lot_inverse('{{r}}', False, True, '2d4c0b35',
                                   [{'r': -2}, {'r': -0.5}], {'r': -1})),
]

UN_K = '{{eval:1/(k)}}'
LOT['214f91c0'] = [
    # Même chose, et k au lieu de 1/k : vaut la réponse pour k = ±1 ; il y prend la valeur du sens
    # inversé, écrit avant lui
    (0, 0, 'ensemble', lot_inverse(UN_K, True, False, '214f91c0', [{'k': 2}, {'k': 4}], {'k': 3},
                                   '{{k}}', ('k==1', {'k': 1, 's': 1}),
                                   [{'k': 3, 's': 0}, {'k': 0.5, 's': 3}])),
    (1, 0, 'ensemble', lot_inverse(UN_K, False, False, '214f91c0', [{'k': -2}, {'k': -4}], {'k': -3},
                                   '{{k}}', ('k==-1', {'k': -1, 's': 2}),
                                   [{'k': -3, 's': 1}, {'k': -0.5, 's': 2}])),
]


# --- Écriture --------------------------------------------------------------------------------------
def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + id8)
    return chemin


def spec(variation, vi, ci, kind, erreurs, k, base, garde=False):
    """Spec d'une erreur : réponse fausse dans sa case, les autres cases justes"""
    base = {n: F(str(v)) for n, v in base.items()}
    vals = completer(variation, base)
    if not valide(variation, vals):
        raise SystemExit(f'spec v{vi} case {ci + 1} : tirage refusé par les conditions {base}')
    x = erreurs[k]['erreur']
    juste = valeur(kind, variation['blanks'][ci]['expectedAnswer'], vals)
    fausse = valeur(kind, x['answer'], vals)
    if fausse == juste:
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']} vaut la réponse sur {base}")
    avant = [y['erreur'] for y in erreurs[:k] if valeur(kind, y['erreur']['answer'], vals) == fausse]
    if bool(avant) != garde:
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']}, garde attendue {garde} sur {base}")
    message = avant[0]['message'] if garde else x['message']
    answers = [texte(b['expectedAnswer'], vals) for b in variation['blanks']]
    answers[ci] = texte(x['answer'], vals)
    suffixe = ' (garde : valeur d’une erreur d’avant)' if garde else ''
    return {'description': f"{PREFIXE}{x['label']}{suffixe}", 'variationIndex': vi,
            'variables': {n: nb(v) for n, v in vals.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': obtenu(texte(message, vals))}}


def verifier_tirages(id8, m):
    for vi, ci, kind, erreurs in LOT[id8]:
        variation = m['variations'][vi]
        mode, gen = tirages(variation)
        collisions = [0] * len(erreurs)
        doublons = [0] * len(erreurs)
        gardes = [0] * len(erreurs)
        n = 0
        for vals in gen:
            n += 1
            juste = valeur(kind, variation['blanks'][ci]['expectedAnswer'], vals)
            vus = []
            for k, x in enumerate(erreurs):
                v = valeur(kind, x['erreur']['answer'], vals)
                joue = x['garde'] is not None and ev(x['garde'], vals)
                if v == juste:
                    collisions[k] += 1
                if joue:
                    gardes[k] += 1
                elif v in vus:
                    doublons[k] += 1
                vus.append(v)
        etat = ', '.join(f"{x['erreur']['label']} {c}/{d}" + (f' (garde {g})' if g else '')
                         for x, c, d, g in zip(erreurs, collisions, doublons, gardes))
        print(f'{id8} v{vi} case {ci + 1} — {mode}, {n} valides — réponse/erreur d’avant : {etat}')


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    if TIRAGES:
        verifier_tirages(id8, m)
        continue
    visees = {vi for vi, _, _, _ in cases}
    nouvelles = []
    for vi, ci, kind, erreurs in cases:
        variation = m['variations'][vi]
        variation['blanks'][ci]['expectedErrors'] = [x['erreur'] for x in erreurs]
        for k, x in enumerate(erreurs):
            for base in x['specs']:
                nouvelles.append(spec(variation, vi, ci, kind, erreurs, k, base))
            for base in x['gardes']:
                nouvelles.append(spec(variation, vi, ci, kind, erreurs, k, base, garde=True))
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp['variationIndex'] in visees)]
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(id8, sum(len(x) for _, _, _, x in cases), 'erreurs prévues,', len(nouvelles), 'specs')
