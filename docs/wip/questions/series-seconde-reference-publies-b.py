"""Ajoute les erreurs prévues (et leurs specs) à 17 modèles publiés repris dans les séries du chantier
series-seconde-reference (fonctions de référence : valeur absolue, racine carrée, cube), exportés dans
scripts/questions/2-series-reference-publies/. Les 14 autres modèles du dossier sont traités par un autre
générateur : ce script n'y touche pas.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-seconde-reference-progress.md, tableau
« Erreurs prévues de 31 modèles publiés » (pistes ; erreurs fixées en lisant les cases). Seules les
cases d'écriture sans erreur prévue en reçoivent ; variables, énoncés, réponses et autres variations
ne changent pas.

Fait sur le modèle de series-seconde-statistiques-publies.py, avec deux ajouts :
- la plupart des cases attendent un ENSEMBLE (`answerKind: intervalles`) : la valeur d'une réponse
  est l'ensemble qu'elle décrit (intervalles fusionnés, singletons, ℝ, ℝ \\ {0}, ∅), comparé à
  1e-9 près (racines carrées) ;
- une garde se déclare (`garde=` condition, `vaut=` erreur écrite avant) : la réponse devient
  `{{if:garde|vaut|réponse}}`. `--tirages` compte, par erreur, les tirages où elle vaut la bonne
  réponse et ceux où, sans garde, elle vaut une erreur écrite avant elle : tout doit être à 0.

Le juge compare la valeur : une erreur qui vaut la bonne réponse sur un tirage est gardée (elle y
prend la valeur d'une erreur ÉCRITE AVANT elle dans la case, que `checkTemplate` accepte), ou écartée.
`--tirages` parcourt les tirages de chaque case visée (tous ici : espaces de moins de 1 500 000).

Les specs sont calculées ici, sur un tirage du milieu de la liste : une par erreur, plus une sur un
tirage où sa garde joue (la spec y attend le message de l'erreur d'avant de même valeur).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (préfixe
« Erreur prévue : » sur une variation visée ; l'export n'en porte aucune).

Cases visées sans erreur prévue, ou avec moins de trois erreurs sur certains tirages (raison) :
- 752c6c5e v2 (minimum de |x| et abscisse où il est atteint) : les deux réponses valent 0, sans
  variable ; « minimum et abscisse échangés » (piste d'a1cd5403) y donne la bonne réponse, et aucune
  autre valeur n'est une erreur d'élève prévisible (pas de −a ni de a² sans a). Avertissement gardé.

Usage :
  python3 docs/wip/questions/series-seconde-reference-publies-b.py scripts/questions/2-series-reference-publies
  python3 docs/wip/questions/series-seconde-reference-publies-b.py scripts/questions/2-series-reference-publies --tirages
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

# Le LaTeX des messages est réécrit à la résolution : la spec attend le message obtenu
# (relevé sur `question:specs`, 2026-12-15 : le juge espace certaines égalités et les produits)
REECRITURES = [('$y=', '$y = '), ('$\\sqrt{0}=0$', '$\\sqrt{0} = 0$'), ('$x^3=', '$x^3 = '),
               ('$x^2=', '$x^2 = '), ('$3x$', '$3 x$')]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


# --- Évaluateur (rationnels exacts) ----------------------------------------------------------------
ENV = {'F': F, 'min': min, 'max': max, 'abs': abs,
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


def profondeurs(t, debut=0):
    """Accolades une à une (`\\{` et `\\}` exclues) : (indice, profondeur après le caractère)"""
    prof, j = 0, debut
    while j < len(t):
        if t[j] == '\\' and j + 1 < len(t) and t[j + 1] in '{}':
            yield j + 1, prof
            j += 2
            continue
        if t[j] == '{':
            prof += 1
        elif t[j] == '}':
            prof -= 1
        yield j, prof
        j += 1


def fermante(t, i):
    """Indice juste après le `}}` qui ferme le `{{` ouvert en i (accolades simples comptées :
    `\\mathbb{R}}}` ferme bien le `{{if`)"""
    for j, prof in profondeurs(t, i):
        if prof == 0 and j > i + 1:
            assert t[j - 1:j + 1] == '}}', t
            return j + 1
    raise ValueError('accolades : ' + t)


def morceaux(t):
    """Texte → liste de str et de nœuds ('if', cond, alors, sinon) / ('eval', expr, d) / ('var', nom)"""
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
        fin = fermante(t, k)
        dedans = t[k + 2:fin - 2]
        if dedans.startswith('if:'):
            parts, debut = [], 3
            for j, prof in profondeurs(dedans, 3):
                if dedans[j] == '|' and prof == 0:
                    parts.append(dedans[debut:j])
                    debut = j + 1
            parts.append(dedans[debut:])
            assert len(parts) == 3, t
            out.append(('if', parts[0], morceaux(parts[1]), morceaux(parts[2])))
        elif dedans.startswith('eval:'):
            corps = dedans[5:]
            out.append(('eval', corps[:-2], True) if corps.endswith(';d') else ('eval', corps, False))
        else:
            out.append(('var', dedans))
        i = fin
    return out


_ARBRES = {}


def arbre(t):
    if t not in _ARBRES:
        _ARBRES[t] = morceaux(t)
    return _ARBRES[t]


def nb(x):
    """Nombre en LaTeX : entier, décimal fini, sinon fraction"""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        txt = f'{x.numerator / x.denominator:.10f}'.rstrip('0').rstrip('.')
        return txt
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def nb_message(x, d):
    """Nombre d'un message : `{{eval:…}}` sans `;d` rend une fraction en `\\dfrac`"""
    x = F(x)
    if d or x.denominator == 1:
        return nb(x)
    signe = '-' if x < 0 else ''
    return f'{signe}\\dfrac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def texte_parts(parts, vals, message=False):
    out = []
    for p in parts:
        if isinstance(p, str):
            out.append(p)
        elif p[0] == 'if':
            out.append(texte_parts(p[2] if ev(p[1], vals) else p[3], vals, message))
        elif p[0] == 'eval':
            out.append(nb_message(ev(p[1], vals), p[2]) if message else nb(ev(p[1], vals)))
        else:
            out.append(nb(vals[p[1]]))
    return ''.join(out)


def texte(t, vals, message=False):
    return texte_parts(arbre(t), vals, message)


# --- Valeur d'une réponse : nombre, ou ensemble de réels -------------------------------------------
INF = float('inf')


def accolade(s, i):
    """s[i] == '{' : indice de l'accolade fermante"""
    prof = 0
    for j in range(i, len(s)):
        if s[j] == '{':
            prof += 1
        elif s[j] == '}':
            prof -= 1
            if prof == 0:
                return j
    raise ValueError(s)


def nombre(s):
    """LaTeX d'un nombre (−, \\frac, \\sqrt, décimal, \\infty) → flottant"""
    s = s.strip()
    if s.startswith('-'):
        return -nombre(s[1:])
    if s.startswith('+'):
        return nombre(s[1:])
    if s == '\\infty':
        return INF
    for cmd in ('\\frac', '\\dfrac'):
        if s.startswith(cmd + '{'):
            i = len(cmd)
            j = accolade(s, i)
            k = accolade(s, j + 1)
            assert k == len(s) - 1, s
            return nombre(s[i + 1:j]) / nombre(s[j + 2:k])
    if s.startswith('\\sqrt{'):
        j = accolade(s, 5)
        assert j == len(s) - 1, s
        return math.sqrt(nombre(s[6:j]))
    return float(F(s))


def arrondi(x):
    return x if math.isinf(x) else round(x, 9)


def intervalle(s):
    """]a;b[, [a;b]… → (a, a fermé, b, b fermé)"""
    assert s[0] in '[]' and s[-1] in '[]', s
    a, b = s[1:-1].split(';')
    return (arrondi(nombre(a)), s[0] == '[', arrondi(nombre(b)), s[-1] == ']')


def normaliser(morceaux_):
    """Intervalles → tuple trié, fusionné, sans intervalle vide"""
    l = sorted((m for m in morceaux_ if m[0] < m[2] or (m[0] == m[2] and m[1] and m[3])),
               key=lambda m: (m[0], not m[1]))
    out = []
    for m in l:
        if out:
            a, af, b, bf = out[-1]
            if m[0] < b or (m[0] == b and (bf or m[1])):
                if m[2] > b or (m[2] == b and m[3]):
                    out[-1] = (a, af, m[2], m[3])
                continue
        out.append(m)
    return tuple(out)


def ensemble(latex):
    """LaTeX d'un ensemble de réels → forme canonique (intervalles disjoints)"""
    s = latex.replace(' ', '').replace('\\left', '').replace('\\right', '').replace('\\,', '')
    if s == '\\varnothing':
        return ()
    morceaux_ = []
    for part in s.split('\\cup'):
        if part.startswith('\\mathbb{R}\\setminus\\{'):
            pts = sorted(arrondi(nombre(x)) for x in part[len('\\mathbb{R}\\setminus\\{'):-2].split(';'))
            bornes = [-INF] + pts + [INF]
            morceaux_ += [(bornes[i], False, bornes[i + 1], False) for i in range(len(bornes) - 1)]
        elif part == '\\mathbb{R}':
            morceaux_.append((-INF, False, INF, False))
        elif part.startswith('\\{'):
            assert part.endswith('\\}'), part
            for x in part[2:-2].split(';'):
                v = arrondi(nombre(x))
                morceaux_.append((v, True, v, True))
        else:
            morceaux_.append(intervalle(part))
    return normaliser(morceaux_)


def est_ensemble(m, blank):
    kind = blank.get('answerKind', m.get('shared', {}).get('blankDefaults', {}).get('answerKind'))
    return kind == 'intervalles'


def valeur(m, blank, t, vals):
    latex = texte(t, vals)
    return ensemble(latex) if est_ensemble(m, blank) else arrondi(nombre(latex))


# --- Tirages ---------------------------------------------------------------------------------------
def domaine(expr):
    """Tirage d'une variable : liste de valeurs (None si calculée)"""
    if expr.startswith('eval:'):
        return None
    if '|' in expr:
        return [F(x) for x in expr.split('|')]
    m = re.fullmatch(r'(-?\d+)\.\.(-?\d+)((?:!-?\d+)*)(;±)?', expr)
    if m:
        exclus = {int(x) for x in m.group(3).split('!') if x}
        vals = [x for x in range(int(m.group(1)), int(m.group(2)) + 1) if x not in exclus]
        if m.group(4):
            vals = sorted({x * sg for x in vals for sg in (1, -1)})
        return [F(x) for x in vals]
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


# --- Erreurs : écriture --------------------------------------------------------------------------
def si(cond, alors, sinon):
    # `\}}}` serait ambigu : une espace sépare l'accolade de l'ensemble de la fermeture du `{{if`
    return '{{if:' + cond + '|' + alors + '|' + sinon + (' ' if sinon.endswith('\\}') else '') + '}}'


def selon_s(a0, a1, a2, a3):
    """Une valeur par sens : s = 0 (<), 1 (⩽), 2 (>), 3 (⩾)"""
    return si('s==0', a0, si('s==1', a1, si('s==2', a2, a3)))


def gauche(b, ferme):
    return ']-\\infty;' + b + (']' if ferme else '[')


def droite(b, ferme):
    return ('[' if ferme else ']') + b + ';+\\infty['


def entre(a, b, ferme):
    return ('[' if ferme else ']') + a + ';' + b + (']' if ferme else '[')


def dehors(a, b, ferme):
    return gauche(a, ferme) + '\\cup' + droite(b, ferme)


def pt(*xs):
    return '\\{ ' + ' ; '.join(xs) + ' \\}'


VIDE = '\\varnothing'
R = '\\mathbb{R}'
R_ETOILE = '\\mathbb{R}\\setminus\\{0\\}'
R_PLUS = '[0;+\\infty['


def e(answer, message, label, garde=None, vaut=None):
    """Erreur prévue ; `garde` : condition où elle prend la valeur `vaut` d'une erreur écrite avant"""
    if garde is not None:
        answer = si(garde, vaut['answer'], answer)
    return {'erreur': {'answer': answer, 'message': message, 'label': label}, 'garde': garde}


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- b44e582b v2 : image de −a par la valeur absolue ---------------------------------------------
B44_1 = e('{{eval:0-(a)}}', "Tu as gardé le signe : la valeur absolue d'un nombre est sa distance à $0$,"
          " elle n'est jamais négative.", 'Signe gardé')
LOT['b44e582b'] = [
    (2, 0, [B44_1,
            e('0', "La valeur absolue est la distance à $0$ : seul $0$ a une valeur absolue nulle.",
              'Zéro'),
            # a² vaut a pour a = 1 : y prend la valeur du signe gardé
            e('{{eval:(a)^2}}', "Tu as élevé au carré : la valeur absolue d'un nombre, c'est ce nombre"
              " sans son signe.", 'Carré', garde='a==1', vaut=B44_1['erreur'])]),
]

# --- 23908ef7 v1 : |x| > 0 -------------------------------------------------------------------------
LOT['23908ef7'] = [
    (1, 0, [e(R, "La valeur absolue de $0$ est $0$, qui n'est pas strictement positif : $0$ n'est pas"
              " solution.", 'ℝ, 0 gardé'),
            e(']0;+\\infty[', "Un nombre négatif a aussi une valeur absolue strictement positive : les"
              " négatifs sont solutions.", 'Positifs seulement'),
            e(R_PLUS, "Les négatifs sont aussi solutions, et $0$ ne l'est pas : sa valeur absolue est"
              " nulle.", 'Positifs ou nul')]),
]

# --- 752c6c5e : variations de |x| (v0 décroissante, v1 croissante) --------------------------------
# v2 (minimum 0 atteint en 0) : sans erreur prévue, raison dans l'en-tête
LOT['752c6c5e'] = [
    (0, 0, [e(R_PLUS, "C'est l'intervalle où $f$ est croissante : à gauche de $0$, la courbe en V"
              " descend.", 'Intervalles échangés'),
            e(R, "La fonction valeur absolue n'est pas décroissante sur $\\mathbb{R}$ : elle croît à"
              " droite de $0$.", 'ℝ'),
            e(']-\\infty;0[', "On demande le plus grand intervalle, bornes comprises : $0$ en fait"
              " partie.", 'Borne ouverte')]),
    (1, 0, [e(']-\\infty;0]', "C'est l'intervalle où $f$ est décroissante : à droite de $0$, la courbe"
              " en V monte.", 'Intervalles échangés'),
            e(R, "La fonction valeur absolue n'est pas croissante sur $\\mathbb{R}$ : elle décroît à"
              " gauche de $0$.", 'ℝ'),
            e(']0;+\\infty[', "On demande le plus grand intervalle, bornes comprises : $0$ en fait"
              " partie.", 'Borne ouverte')]),
]

# --- b807cc6c : |x| = k lu sur la courbe (v0 k > 0, v1 k = 0 ou k < 0) ----------------------------
B80_1 = e(si('t==0', VIDE, pt('0')),
          si('t==0', "La courbe touche l'axe des abscisses à l'origine : $0$ a pour valeur absolue $0$,"
             " l'équation a une solution.",
             "Tu as donné $0$, mais la valeur absolue de $0$ est $0$ : aucun point de la courbe n'a pour"
             " ordonnée ${{k}}$, une valeur absolue n'est jamais négative."),
          '∅ et {0} échangés')
LOT['b807cc6c'] = [
    (0, 0, [e(pt('{{r}}'), "Tu as oublié la solution négative : $-{{r}}$ a aussi pour valeur absolue"
              " ${{r}}$.", 'Solution négative oubliée'),
            e(entre('-{{r}}', '{{r}}', True), "Tu as donné un intervalle : la droite d'équation"
              " $y={{k}}$ coupe la courbe en deux points seulement, leurs abscisses sont les"
              " solutions.", 'Intervalle au lieu de deux solutions'),
            e(pt('-{{r}}'), "Tu as oublié la solution positive : ${{r}}$ a aussi pour valeur absolue"
              " ${{r}}$.", 'Solution positive oubliée')]),
    # Pour k = 0, les deux erreurs suivantes vaudraient {0}, la réponse : elles y prennent ∅
    (1, 0, [B80_1,
            e(pt('{{k}}', '{{u}}'), "Une valeur absolue n'est jamais négative : aucun réel n'a pour"
              " valeur absolue ${{k}}$.", '{k ; −k} pour k < 0', garde='t==0', vaut=B80_1['erreur']),
            e(pt('{{k}}'), "Tu as recopié ${{k}}$ : on cherche les abscisses des points de la courbe"
              " d'ordonnée ${{k}}$, et la courbe ne descend jamais sous l'axe des abscisses.",
              'k recopié', garde='t==0', vaut=B80_1['erreur'])]),
]


# --- |x| < k : erreurs communes à cbf00ce7 (lu sur la courbe) et 80a87e34 (algébrique) ------------
def abs_k_positif(b):
    """|x| ? b, b > 0 : moitié, entre ↔ dehors, crochets"""
    return [
        e(selon_s(gauche(b, False), gauche(b, True), droite(b, False), droite(b, True)),
          si('s<2', "Les nombres plus petits que $-" + b + "$ ont une valeur absolue plus grande que $" + b
             + "$ : les solutions commencent à $-" + b + "$.",
             "Tu as oublié les solutions négatives : les nombres plus petits que $-" + b + "$ ont aussi une"
             " valeur absolue plus grande que $" + b + "$."),
          'Moitié des solutions'),
        e(selon_s(dehors('-' + b, b, False), dehors('-' + b, b, True), entre('-' + b, b, False),
                  entre('-' + b, b, True)),
          si('s<2', "Tu as pris les nombres loin de $0$ : une valeur absolue plus petite que $" + b
             + "$, ce sont les nombres à moins de $" + b + "$ de $0$, entre $-" + b + "$ et $" + b + "$.",
             "Tu as pris les nombres proches de $0$ : une valeur absolue plus grande que $" + b
             + "$, ce sont les nombres à plus de $" + b + "$ de $0$."),
          'Entre et en dehors échangés'),
        e(selon_s(entre('-' + b, b, True), entre('-' + b, b, False), dehors('-' + b, b, True),
                  dehors('-' + b, b, False)),
          si('s==0', "L'inégalité est stricte : $-" + b + "$ et $" + b + "$ ne sont pas solutions.",
             si('s==2', "L'inégalité est stricte : $-" + b + "$ et $" + b + "$ ne sont pas solutions.",
                "L'inégalité est large : $-" + b + "$ et $" + b + "$ sont solutions.")),
          'Crochets'),
    ]


def abs_k_negatif():
    """|x| ? k, k < 0 : ∅ ↔ ℝ, x comparé à k, k pris positif"""
    return [
        e(si('s<2', R, VIDE),
          si('s<2', "Une valeur absolue n'est jamais négative : elle ne peut pas être plus petite que"
             " ${{k}}$.",
             "Tu as donné $\\varnothing$, mais une valeur absolue est toujours positive ou nulle, donc plus"
             " grande que ${{k}}$ : tous les réels sont solutions."),
          '∅ et ℝ échangés'),
        e(selon_s(gauche('{{k}}', False), gauche('{{k}}', True), droite('{{k}}', False),
                  droite('{{k}}', True)),
          "Tu as comparé $x$ à ${{k}}$ au lieu de sa valeur absolue : une valeur absolue n'est jamais"
          " négative.", 'x comparé à k'),
        e(selon_s(entre('{{k}}', '{{eval:0-(k)}}', False), entre('{{k}}', '{{eval:0-(k)}}', True),
                  dehors('{{k}}', '{{eval:0-(k)}}', False), dehors('{{k}}', '{{eval:0-(k)}}', True)),
          "Tu as résolu comme si ${{k}}$ était positif : une valeur absolue n'est jamais négative,"
          " compare-la à ${{k}}$ avant de chercher des bornes.", 'k pris positif'),
    ]


LOT['cbf00ce7'] = [(0, 0, abs_k_positif('{{r}}')), (1, 0, abs_k_negatif())]

LOT['80a87e34'] = [
    (0, 0, abs_k_positif('{{k}}')),
    (1, 0, abs_k_negatif()),
    # |x| ? 0 : 0 mal placé, x comparé à 0, sens inversé
    (2, 0, [e(selon_s(pt('0'), VIDE, R, R_ETOILE),
              selon_s("L'inégalité est stricte : la valeur absolue de $0$ est $0$, qui n'est pas"
                      " strictement négatif. Aucun réel n'est solution.",
                      "La valeur absolue de $0$ est $0$, et $0\\leqslant 0$ : $0$ est solution.",
                      "La valeur absolue de $0$ est $0$, qui n'est pas strictement positif : $0$ n'est"
                      " pas solution.",
                      "L'inégalité est large : la valeur absolue de $0$ est $0$, et $0\\geqslant 0$ : $0$"
                      " est solution."),
              '0 mal placé'),
            e(selon_s(gauche('0', False), gauche('0', True), droite('0', False), droite('0', True)),
              "Tu as comparé $x$ à $0$ au lieu de sa valeur absolue : un nombre négatif a une valeur"
              " absolue positive.", 'x comparé à 0'),
            e(selon_s(R_ETOILE, R, VIDE, pt('0')),
              "Tu as inversé le sens de l'inégalité : relis le symbole, en pensant qu'une valeur absolue"
              " est une distance, toujours positive ou nulle.", 'Sens inversé')]),
]

# --- 1ac09759 : √x = k lu sur la courbe (v0 k > 0, v1 k = 0 ou k < 0) -----------------------------
A1_1 = e(pt('-{{r}}', '{{r}}'), "$\\sqrt{x}$ n'est défini que pour $x\\geqslant 0$ : la courbe n'a qu'un"
         " point d'ordonnée ${{k}}$.", '{−k² ; k²}')
A1_V1 = e(si('t==0', VIDE, pt('0')),
          si('t==0', "La courbe part de l'origine du repère : $\\sqrt{0}=0$, l'équation a une solution.",
             "Tu as donné $0$, mais $\\sqrt{0}=0$ : une racine carrée n'est jamais négative, aucun point de"
             " la courbe n'a pour ordonnée ${{k}}$."),
          '∅ et {0} échangés')
LOT['1ac09759'] = [
    # k = 1 : {k} et {√k} valent {1}, la réponse ; ils y prennent {−1 ; 1}
    (0, 0, [A1_1,
            e(pt('{{k}}'), "Tu as recopié ${{k}}$, l'ordonnée du point : la solution est son abscisse, lue"
              " sur l'axe horizontal.", 'k recopié', garde='k==1', vaut=A1_1['erreur']),
            e(pt('\\sqrt{ {{k}} }'), "Tu as pris la racine de ${{k}}$ : on cherche le nombre dont la racine"
              " vaut ${{k}}$, c'est son carré.", '{√k}', garde='k==1', vaut=A1_1['erreur'])]),
    (1, 0, [A1_V1,
            e(pt('{{eval:(u)^2}}'), "Tu as élevé ${{k}}$ au carré, mais la racine de ${{eval:(u)^2}}$ est"
              " ${{u}}$ : une racine carrée n'est jamais négative.", '{k²}', garde='t==0',
              vaut=A1_V1['erreur']),
            e(pt('{{k}}'), "Tu as recopié ${{k}}$ : on cherche l'abscisse d'un point de la courbe"
              " d'ordonnée ${{k}}$, et la courbe ne descend jamais sous l'axe des abscisses.",
              'k recopié', garde='t==0', vaut=A1_V1['erreur'])]),
]


# --- √x < k : erreurs communes à a371b402 (lu sur la courbe) et cd8f96ba (algébrique) -------------
def racine_k_positif(carre, k, guard_k, carre_msg=None, k_msg=None):
    """√x ? k, k > 0, borne `carre` = k² : sens inversé, crochets, x ⩾ 0 oublié, k au lieu de k²"""
    # Nombres des messages : `{{eval:…;d}}` y rendrait « 1.44 » ; écrits chiffre par chiffre
    cm = carre if carre_msg is None else carre_msg
    km = k if k_msg is None else k_msg
    inv = e(selon_s(droite(carre, False), droite(carre, True), entre('0', carre, True),
                    entre('0', carre, False)),
            si('s<2', "Tu as inversé le sens : la fonction racine carrée est croissante, ses valeurs plus"
               " petites que $" + km + "$ sont prises avant $" + cm + "$.",
               "Tu as inversé le sens : la fonction racine carrée est croissante, ses valeurs plus grandes"
               " que $" + km + "$ sont prises après $" + cm + "$."),
            'Sens inversé')
    return [
        inv,
        e(selon_s(entre('0', carre, True), entre('0', carre, False), droite(carre, True),
                  droite(carre, False)),
          si('s==0', "L'inégalité est stricte : $" + cm + "$ n'est pas solution.",
             si('s==2', "L'inégalité est stricte : $" + cm + "$ n'est pas solution.",
                "L'inégalité est large : $" + cm + "$ est solution.")),
          'Crochet'),
        # Pour s ⩾ 2, oublier x ⩾ 0 ne change rien : l'erreur y prend la valeur du sens inversé
        e(si('s==0', gauche(carre, False), gauche(carre, True)),
          "La racine carrée n'est définie que pour $x\\geqslant 0$ : les solutions commencent à $0$.",
          'x ⩾ 0 oublié', garde='s>1', vaut=inv['erreur']),
        # k = 1 : k vaut k² ; l'erreur y prend la valeur du sens inversé
        e(selon_s(entre('0', k, False), entre('0', k, True), droite(k, False), droite(k, True)),
          "Tu as pris $" + km + "$ pour borne : si $\\sqrt{x}=" + km + "$, alors $x$ est le carré de $" + km
          + "$.", 'k au lieu de k²', garde=guard_k, vaut=inv['erreur'] if guard_k else None),
    ]


def racine_k_negatif():
    """√x ? k, k < 0 : ∅ ↔ [0 ; +∞[, k² comme si k > 0, x comparé à k, ℝ"""
    ech = e(si('s<2', R_PLUS, VIDE),
            si('s<2', "Une racine carrée n'est jamais négative : elle ne peut pas être plus petite que"
               " ${{k}}$.",
               "Tu as donné $\\varnothing$, mais une racine carrée est toujours positive ou nulle, donc plus"
               " grande que ${{k}}$ : tout $x\\geqslant 0$ est solution."),
            '∅ et [0 ; +∞[ échangés')
    return [
        ech,
        e(selon_s(entre('0', '{{eval:(k)^2}}', False), entre('0', '{{eval:(k)^2}}', True),
                  droite('{{eval:(k)^2}}', False), droite('{{eval:(k)^2}}', True)),
          "Tu as élevé ${{k}}$ au carré comme un nombre positif : une racine carrée n'est jamais négative,"
          " compare-la directement à ${{k}}$.", 'k² comme si k > 0'),
        e(selon_s(gauche('{{k}}', False), gauche('{{k}}', True), droite('{{k}}', False),
                  droite('{{k}}', True)),
          "Tu as comparé $x$ à ${{k}}$ au lieu de sa racine carrée : une racine carrée n'est jamais"
          " négative.", 'x comparé à k'),
        # s < 2 : sans objet (la réponse est ∅) ; l'erreur y prend la valeur de l'échange
        e(R, "La racine carrée n'est définie que pour $x\\geqslant 0$ : les réels négatifs ne sont pas"
             " solutions.", 'ℝ (x ⩾ 0 oublié)', garde='s<2', vaut=ech['erreur']),
    ]


LOT['a371b402'] = [(0, 0, racine_k_positif('{{r}}', '{{k}}', 'k==1')), (1, 0, racine_k_negatif())]

LOT['cd8f96ba'] = [
    (0, 0, racine_k_positif('{{eval:(k)^2}}', '{{k}}', 'k==1')),
    # n/10 ≠ n²/100 pour n ≠ 10 (exclu) : la garde ne joue jamais
    (1, 0, racine_k_positif('{{eval:(n)^2/100;d}}', '{{eval:(n)/10;d}}', None,
                            carre_msg='{{eval:floor((n)^2/100)}}{,}{{if:mod((n)^2,100)<10|0|}}'
                                      '{{eval:mod((n)^2,100)}}',
                            k_msg='{{eval:floor((n)/10)}}{,}{{eval:mod(n,10)}}')),
    (2, 0, racine_k_negatif()),
    # √x ? 0 : 0 mal placé, x ⩾ 0 oublié, sens inversé
    (3, 0, [e(selon_s(pt('0'), VIDE, R_PLUS, ']0;+\\infty['),
              selon_s("L'inégalité est stricte : $\\sqrt{0}=0$ n'est pas strictement négatif. Aucun réel"
                      " n'est solution.",
                      "$\\sqrt{0}=0$ et $0\\leqslant 0$ : $0$ est solution.",
                      "$\\sqrt{0}=0$ n'est pas strictement positif : $0$ n'est pas solution.",
                      "L'inégalité est large : $\\sqrt{0}=0$ et $0\\geqslant 0$ : $0$ est solution."),
              '0 mal placé'),
            e(selon_s(gauche('0', False), gauche('0', True), R_ETOILE, R),
              si('s<2', "Tu as comparé $x$ à $0$ au lieu de $\\sqrt{x}$ : la racine carrée n'est définie"
                 " que pour $x\\geqslant 0$, et elle n'est jamais négative.",
                 "La racine carrée n'est définie que pour $x\\geqslant 0$ : les réels négatifs ne sont pas"
                 " solutions."),
              'x ⩾ 0 oublié'),
            e(selon_s(R_PLUS, ']0;+\\infty[', pt('0'), VIDE),
              "Tu as inversé le sens de l'inégalité : relis le symbole, en pensant qu'une racine carrée"
              " est toujours positive ou nulle.", 'Sens inversé')]),
]

# --- 05e8453d : √x = k (v0 entier, v1 décimal, v2 fraction, v3 k < 0) -----------------------------
O5_0 = e(pt('-{{eval:(k)^2}}', '{{eval:(k)^2}}'), "$\\sqrt{x}$ n'est défini que pour $x\\geqslant 0$ :"
         " l'équation n'a qu'une solution, positive.", '{−k² ; k²}')
O5_2 = e(pt('\\frac{ {{eval:(p)^2}} }{ {{q}} }'), "Tu n'as élevé au carré que le numérateur : le carré"
         " d'un quotient est le quotient des carrés.", 'Numérateur seul au carré')
O5_3 = e(pt('{{eval:(k)^2}}'), "Tu as élevé ${{k}}$ au carré, mais la racine de ${{eval:(k)^2}}$ est"
         " ${{eval:0-(k)}}$ : une racine carrée n'est jamais négative.", '{k²}')
LOT['05e8453d'] = [
    # k = 1 : {√k}, {k} valent {1}, la réponse ; k = 2 : {2k} vaut {4} ; ils y prennent {−k² ; k²}
    (0, 0, [O5_0,
            e(pt('\\sqrt{ {{k}} }'), "Tu as pris la racine de ${{k}}$ : si $\\sqrt{x}={{k}}$, alors $x$ est"
              " le carré de ${{k}}$.", '{√k}', garde='k==1', vaut=O5_0['erreur']),
            e(pt('{{eval:2*(k)}}'), "Tu as multiplié par $2$ : le carré de ${{k}}$ est ${{k}}\\times {{k}}$,"
              " pas $2\\times {{k}}$.", '{2k}', garde='k==2', vaut=O5_0['erreur']),
            e(pt('{{k}}'), "Tu as recopié ${{k}}$ : c'est la racine de la solution, pas la solution.",
              '{k}', garde='k==1', vaut=O5_0['erreur'])]),
    # n²/1000, 2n/10, n/10 ne valent jamais n²/100 (n ≠ 10, n ≠ 20)
    (1, 0, [e(pt('{{eval:(n)^2/1000;d}}'), "Attention à la virgule : le carré d'un nombre à un chiffre"
              " après la virgule en a deux.", 'Virgule mal placée'),
            e(pt('{{eval:2*(n)/10;d}}'), "Tu as multiplié par $2$ : élever au carré, c'est multiplier le"
              " nombre par lui-même.", 'Double'),
            e(pt('{{eval:(n)/10;d}}'), "Tu as recopié le nombre : c'est la racine de la solution, pas la"
              " solution. Élève-le au carré.", 'Nombre recopié')]),
    # p = 1 : p/q² vaut p²/q², la réponse ; il y prend la valeur du numérateur seul au carré.
    # p = 2 : 2p/q vaut p²/q, le numérateur seul au carré ; il y prend sa valeur
    (2, 0, [O5_2,
            e(pt('\\frac{ {{p}} }{ {{eval:(q)^2}} }'), "Tu n'as élevé au carré que le dénominateur : le"
              " carré d'un quotient est le quotient des carrés.", 'Dénominateur seul au carré',
              garde='p==1', vaut=O5_2['erreur']),
            e(pt('\\frac{ {{eval:2*(p)}} }{ {{q}} }'), "Tu as multiplié par $2$ : élever au carré, c'est"
              " multiplier le nombre par lui-même.", 'Double', garde='p==2', vaut=O5_2['erreur'])]),
    # k = −1 : {−k²} vaut {k} ; il y prend la valeur de {k²}
    (3, 0, [O5_3,
            e(pt('{{k}}'), "Tu as recopié ${{k}}$ : on cherche $x$ tel que $\\sqrt{x}={{k}}$, et une racine"
              " carrée n'est jamais négative.", 'k recopié'),
            e(pt('{{eval:0-(k)^2}}'), "La racine carrée n'est définie que pour $x\\geqslant 0$, et elle"
              " n'est jamais négative : aucun réel n'a pour racine ${{k}}$.", '{−k²}',
              garde='k==-1', vaut=O5_3['erreur'])]),
]

# --- 98892db9 v0 : x³ = k lu sur la courbe --------------------------------------------------------
N98_1 = e(pt('-{{eval:abs(r)}}', '{{eval:abs(r)}}'), "La fonction cube est croissante sur $\\mathbb{R}$ :"
          " sa courbe ne coupe la droite d'équation $y={{k}}$ qu'en un point.", '{−r ; r}')
LOT['98892db9'] = [
    # r = ±1 : k vaut r ; {k} y prend la valeur de {−r ; r}
    (0, 0, [N98_1,
            e(pt('{{k}}'), "Tu as recopié ${{k}}$, l'ordonnée : la solution est l'abscisse du point de la"
              " courbe d'ordonnée ${{k}}$.", 'k recopié', garde='abs(r)==1', vaut=N98_1['erreur']),
            e(pt('{{eval:(k)/3}}'), "Tu as divisé par $3$ : $x^3$ n'est pas $3x$. On cherche le nombre dont"
              " le cube vaut ${{k}}$.", '{k/3}')]),
]


# --- x³ < k : erreurs communes à 52e58bd6, 811f6004, d86c9577 v2 -----------------------------------
def cube_k(r, borne_k, guard_k, abs_r, guard_carre=None, msg_k=None, label_k='k pour borne'):
    """x³ ? k, solution r : sens inversé, k pour borne, comme pour x²"""
    inv = e(selon_s(droite(r, False), droite(r, True), gauche(r, False), gauche(r, True)),
            si('s<2', "Tu as inversé le sens : la fonction cube est croissante, ses valeurs plus petites"
               " sont prises à gauche de $" + r + "$.",
               "Tu as inversé le sens : la fonction cube est croissante, ses valeurs plus grandes sont prises"
               " à droite de $" + r + "$."),
            'Sens inversé')
    return [
        inv,
        e(selon_s(gauche(borne_k, False), gauche(borne_k, True), droite(borne_k, False),
                  droite(borne_k, True)),
          msg_k, label_k, garde=guard_k, vaut=inv['erreur'] if guard_k else None),
        e(selon_s(entre('-' + abs_r, abs_r, False), entre('-' + abs_r, abs_r, True),
                  dehors('-' + abs_r, abs_r, False), dehors('-' + abs_r, abs_r, True)),
          "Tu as fait comme pour la fonction carré : la fonction cube est croissante sur $\\mathbb{R}$,"
          " les solutions sont toutes d'un même côté de $" + r + "$.", 'Comme pour x²',
          garde=guard_carre, vaut=inv['erreur'] if guard_carre else None),
    ]


M_K_GRAPHE = ("Tu as lu ${{k}}$, l'ordonnée, pour borne : la borne est l'abscisse du point de la courbe"
              " d'ordonnée ${{k}}$.")
M_K_ALGEBRE = ("Tu as pris ${{k}}$ pour borne : c'est $x^3$ qu'on compare à ${{k}}$, la borne est le nombre"
               " dont le cube vaut ${{k}}$.")
LOT['52e58bd6'] = [
    # r = ±1 : k vaut r ; la borne k y prend la valeur du sens inversé
    (0, 0, cube_k('{{r}}', '{{k}}', 'abs(r)==1', '{{eval:abs(r)}}', msg_k=M_K_GRAPHE)),
]

# --- e7b37987 : x³ = k (v0 entier, v1 fraction, v2 décimal) ---------------------------------------
E7_0 = e(pt('-{{eval:abs(r)}}', '{{eval:abs(r)}}'), "La fonction cube est croissante sur $\\mathbb{R}$ :"
         " l'équation $x^3={{k}}$ a une seule solution.", '{−r ; r}')
E7_1 = e(pt('-{{eval:abs(p)/(q)}}', '{{eval:abs(p)/(q)}}'), "La fonction cube est croissante sur"
         " $\\mathbb{R}$ : l'équation a une seule solution.", '{−p/q ; p/q}')
M_SIGNE3 = "Vérifie le signe : le cube d'un nombre a le même signe que ce nombre."
LOT['e7b37987'] = [
    (0, 0, [E7_0,
            e(pt('{{eval:(k)/3}}'), "Tu as divisé par $3$ : $x^3$ n'est pas $3x$, c'est $x\\times x\\times"
              " x$.", '{k/3}'),
            # r < 0 : ∅ (un cube serait positif) ; r > 0 : racine carrée ; r = 1 : {√1} = {1}, la
            # réponse : y prend {−1 ; 1}
            e(si('r<0', VIDE, pt('\\sqrt{ {{k}} }')),
              si('r<0', "Un cube peut être négatif : le cube d'un nombre négatif est négatif, l'équation a"
                 " une solution.",
                 "Tu as pris la racine carrée : on cherche le nombre dont le cube, pas le carré, vaut"
                 " ${{k}}$."),
              '∅ ou {√k}', garde='r==1', vaut=E7_0['erreur']),
            e(pt('{{eval:0-(r)}}'), M_SIGNE3, 'Signe')]),
    (1, 0, [E7_1,
            e(pt('{{eval:(p)^3/(3*(q)^3)}}'), "Tu as divisé par $3$ : $x^3$ n'est pas $3x$, c'est"
              " $x\\times x\\times x$.", '{k/3}'),
            e(pt('\\frac{ {{p}} }{ {{eval:(q)^3}} }'), "Tu n'as pris la racine cubique que du numérateur :"
              " le cube d'un quotient est le quotient des cubes.", 'Numérateur seul')]),
    (2, 0, [e(pt('{{eval:(n)/100;d}}'), "Attention à la virgule : le cube d'un nombre à un chiffre après"
              " la virgule en a trois.", 'Virgule mal placée'),
            e(pt('{{eval:0-(n)/10;d}}'), M_SIGNE3, 'Signe'),
            e(pt('{{eval:0-abs(n)/10;d}}', '{{eval:abs(n)/10;d}}'), "La fonction cube est croissante sur"
              " $\\mathbb{R}$ : l'équation a une seule solution.", 'Deux solutions opposées')]),
]

# --- 811f6004 : x³ < k (v0 r entier, v1 fraction) -------------------------------------------------
# v0 : r ∈ {−1, 0, 1} : k vaut r ; r = 0 : « comme pour x² » donne ]0 ; 0[ : gardés (sens inversé)
# v1 : p³/q³ ≠ p/q (q ⩾ 2, p et q premiers entre eux) : la garde ne joue jamais
LOT['811f6004'] = [
    (0, 0, cube_k('{{r}}', '{{k}}', 'abs(r)<2', '{{eval:abs(r)}}', guard_carre='r==0',
                  msg_k=M_K_ALGEBRE)),
    (1, 0, cube_k('{{eval:(p)/(q)}}', '{{eval:(p)^3/(q)^3}}', None, '{{eval:abs(p)/(q)}}',
                  msg_k=M_K_ALGEBRE.replace('{{k}}', '{{eval:(p)^3/(q)^3}}'))),
]

# --- 4014a007 v0 : symétrique de A(a ; a²) par rapport à y = x ------------------------------------
M_40_GARDE = ("Tu as gardé les coordonnées de $A$ : la symétrie par rapport à la droite d'équation $y=x$"
              " échange l'abscisse et l'ordonnée.")
M_40_OPP = ("Tu as échangé les coordonnées en changeant leur signe : c'est la symétrie par rapport à la"
            " droite d'équation $y=-x$. Par rapport à $y=x$, les signes restent.")
LOT['4014a007'] = [
    (0, 0, [e('{{eval:a}}', M_40_GARDE, 'Coordonnées non échangées'),
            e('{{eval:0-a}}', "Tu as fait la symétrie par rapport à l'axe des ordonnées : celle par rapport"
              " à la droite d'équation $y=x$ échange les deux coordonnées.", 'Symétrie d’axe (Oy)'),
            e('{{eval:0-a^2}}', M_40_OPP, 'Symétrie d’axe y = −x')]),
    (0, 1, [e('{{eval:a^2}}', M_40_GARDE, 'Coordonnées non échangées'),
            e('{{eval:0-a^2}}', "Tu as fait la symétrie par rapport à l'axe des abscisses : celle par"
              " rapport à la droite d'équation $y=x$ échange les deux coordonnées.", 'Symétrie d’axe (Ox)'),
            e('{{eval:0-a}}', M_40_OPP, 'Symétrie d’axe y = −x')]),
]

# --- 2a249385 : f(x) = k ramené à une fonction de référence ---------------------------------------
# v0 : a x² + c = k, solutions ±r
A2_0 = e(pt('{{r}}'), "Tu as oublié une solution : un nombre et son opposé ont le même carré.",
         'Solution positive seule')
# v1 : a/x + c = k, solution a/(k − c) ; c du mauvais côté : a/(k + c), ∅ si k + c = 0
A2_1 = e(si('(k)+(c)==0', VIDE, pt('{{eval:(a)/((k)+(c))}}')),
         "Tu as fait passer ${{c}}$ de l'autre côté sans changer son signe : pour isoler $\\dfrac{ {{a}} }{x}$,"
         " on retranche ${{c}}$ aux deux membres.", 'c du mauvais côté')
# v2 : a √x + c = k, solution m²
A2_2 = e(pt('{{eval:((k)-(c))^2}}'), "Tu as oublié de diviser par ${{a}}$ : isole $\\sqrt{x}$ avant"
         " d'élever au carré.", 'Pas divisé par a')
# v3 : a x³ + c = k, solution r
A2_3 = e(pt('{{eval:0-(r)}}'), M_SIGNE3, 'Signe')
LOT['2a249385'] = [
    # r = 1 : {−r² ; r²} vaut la réponse ; a = r² (a = 4, r = 2) : il vaut {±√(k − c)} ; il y prend {r}
    (0, 0, [A2_0,
            e(pt('-\\sqrt{ {{eval:(k)-(c)}} }', '\\sqrt{ {{eval:(k)-(c)}} }'), "Tu as oublié de diviser par"
              " ${{a}}$ : isole $x^2$ avant de prendre la racine carrée.", 'Pas divisé par a'),
            e(pt('-{{eval:(r)^2}}', '{{eval:(r)^2}}'), "Tu as trouvé $x^2={{eval:(r)^2}}$ : il reste à prendre"
              " la racine carrée.", 'Pas de racine carrée', garde='((r)-1)*((a)-(r)^2)==0',
              vaut=A2_0['erreur'])]),
    # (k − c)/a inversé : vaut la réponse si (k − c)² = a², c du mauvais côté si k² − c² = a² ;
    # (a + c)/k (c non multiplié par x) : k = 0, ou vaut la réponse (k = a + c), ou une erreur
    # d'avant (k + c = −a, a(a + c) = k(k − c)) ; ils y prennent la valeur de c du mauvais côté
    (1, 0, [A2_1,
            e(pt('{{eval:((k)-(c))/(a)}}'), "Tu as inversé le quotient : si $\\dfrac{ {{a}} }{x}$ vaut"
              " ${{eval:(k)-(c)}}$, alors $x$ vaut ${{a}}$ divisé par ${{eval:(k)-(c)}}$.", 'Quotient inversé',
              garde='(((k)-(c))^2-(a)^2)*((k)^2-(c)^2-(a)^2)==0', vaut=A2_1['erreur']),
            e(pt('{{eval:((a)+(c))/(k)}}'), "Tu as multiplié par $x$ sans multiplier ${{c}}$ : isole"
              " d'abord $\\dfrac{ {{a}} }{x}$ en retranchant ${{c}}$ aux deux membres.", 'c non multiplié par x',
              garde='(k)*((k)-(a)-(c))*((a)+(k)+(c))*((a)*((a)+(c))-(k)*((k)-(c)))==0',
              vaut=A2_1['erreur'])]),
    # m = 1 : {m}, {√m} valent {1}, la réponse ; ils y prennent {(k − c)²}
    (2, 0, [A2_2,
            e(pt('{{m}}'), "Tu as trouvé $\\sqrt{x}={{m}}$ : il reste à élever au carré pour trouver $x$.",
              'Pas élevé au carré', garde='m==1', vaut=A2_2['erreur']),
            e(pt('\\sqrt{ {{m}} }'), "Tu as pris la racine : si $\\sqrt{x}={{m}}$, alors $x$ est le carré de"
              " ${{m}}$.", 'Racine au lieu du carré', garde='m==1', vaut=A2_2['erreur'])]),
    # r = ±1 : {r³} vaut la réponse ; il y prend {−r}
    (3, 0, [A2_3,
            e(pt('{{eval:(r)^3}}'), "Tu as trouvé $x^3={{eval:(r)^3}}$ : il reste à trouver le nombre dont le"
              " cube vaut ${{eval:(r)^3}}$.", 'Pas de racine cubique', garde='abs(r)==1',
              vaut=A2_3['erreur']),
            e(si('r<0', VIDE, pt('-{{r}}', '{{r}}')),
              si('r<0', "Un cube peut être négatif : le cube d'un nombre négatif est négatif, l'équation a"
                 " une solution.",
                 "La fonction cube est croissante sur $\\mathbb{R}$ : l'équation a une seule solution."),
              '∅ ou deux solutions')]),
]

# --- d86c9577 : f(x) < k ramené à une fonction de référence ---------------------------------------
D8_0 = [
    e(selon_s(gauche('{{r}}', False), gauche('{{r}}', True), droite('{{r}}', False), droite('{{r}}', True)),
      si('s<2', "Les nombres plus petits que $-{{r}}$ ont un carré plus grand que ${{eval:(r)^2}}$ : ils ne"
         " sont pas solutions.",
         "Tu as oublié les solutions négatives : les nombres plus petits que $-{{r}}$ ont aussi un carré"
         " plus grand que ${{eval:(r)^2}}$."),
      'Moitié des solutions'),
    e(selon_s(dehors('-{{r}}', '{{r}}', False), dehors('-{{r}}', '{{r}}', True), entre('-{{r}}', '{{r}}', False),
              entre('-{{r}}', '{{r}}', True)),
      si('s<2', "Tu as inversé : les nombres dont le carré est plus petit que ${{eval:(r)^2}}$ sont entre"
         " $-{{r}}$ et ${{r}}$.",
         "Tu as inversé : les nombres dont le carré est plus grand que ${{eval:(r)^2}}$ sont en dehors de"
         " l'intervalle entre $-{{r}}$ et ${{r}}$."),
      'Entre et en dehors échangés'),
]
D8_0.append(
    # r = 1 : r² vaut r ; l'erreur y prend la valeur de la moitié des solutions
    e(selon_s(entre('-{{eval:(r)^2}}', '{{eval:(r)^2}}', False), entre('-{{eval:(r)^2}}', '{{eval:(r)^2}}', True),
              dehors('-{{eval:(r)^2}}', '{{eval:(r)^2}}', False), dehors('-{{eval:(r)^2}}', '{{eval:(r)^2}}', True)),
      "Tu as comparé $x$ à ${{eval:(r)^2}}$ : c'est $x^2$ qu'on compare à ${{eval:(r)^2}}$, donc $x$ à sa"
      " racine carrée.", 'Pas de racine carrée', garde='r==1', vaut=D8_0[0]['erreur']))
D8_1 = racine_k_positif('{{eval:(m)^2}}', '{{m}}', 'm==1')
D8_1[3]['erreur']['message'] = ("Tu as trouvé $\\sqrt{x}$ comparé à ${{m}}$ : il reste à élever au carré,"
                                " la borne est le carré de ${{m}}$.")
D8_1[3]['erreur']['label'] = 'Pas élevé au carré'
D8_1 = [D8_1[0], D8_1[2], D8_1[3],
        # Pas divisé par a : borne (k − c)² = a²m², jamais m² (a ⩾ 2)
        e(selon_s(entre('0', '{{eval:((k)-(c))^2}}', False), entre('0', '{{eval:((k)-(c))^2}}', True),
                  droite('{{eval:((k)-(c))^2}}', False), droite('{{eval:((k)-(c))^2}}', True)),
          "Tu as oublié de diviser par ${{a}}$ : isole $\\sqrt{x}$ avant d'élever au carré.",
          'Pas divisé par a')]
LOT['d86c9577'] = [
    (0, 0, D8_0),
    (1, 0, D8_1),
    # r = ±1 : r³ vaut r ; la borne r³ y prend la valeur du sens inversé
    (2, 0, cube_k('{{r}}', '{{eval:(r)^3}}', 'abs(r)==1', '{{eval:abs(r)}}',
                  msg_k="Tu as trouvé $x^3$ comparé à ${{eval:(r)^3}}$ : il reste à trouver le nombre dont"
                        " le cube vaut ${{eval:(r)^3}}$.", label_k='Pas de racine cubique')),
]


# --- Écriture --------------------------------------------------------------------------------------
def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + id8)
    return chemin


def liste_tirages(variation):
    return list(tirages(variation)[1])


def spec(m, variation, vi, ci, erreurs, k, vals, garde=False):
    """Spec d'une erreur : réponse fausse dans sa case, les autres cases justes"""
    blanks = variation['blanks']
    justes = [texte(b['expectedAnswer'], vals) for b in blanks]
    x = erreurs[k]['erreur']
    fausse = valeur(m, blanks[ci], x['answer'], vals)
    if fausse == valeur(m, blanks[ci], blanks[ci]['expectedAnswer'], vals):
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']} vaut la réponse")
    avant = [y['erreur'] for y in erreurs[:k] if valeur(m, blanks[ci], y['erreur']['answer'], vals) == fausse]
    if bool(avant) != garde:
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']}, garde attendue {garde}")
    message = avant[0]['message'] if garde else x['message']
    answers = list(justes)
    answers[ci] = texte(x['answer'], vals).strip()
    suffixe = ' (garde : valeur d’une erreur d’avant)' if garde else ''
    message = obtenu(texte(message, vals, message=True))
    if len(message) > 500:
        raise SystemExit(f"message de plus de 500 caractères : {message}")
    return {'description': f"{PREFIXE}{x['label']}{suffixe}", 'variationIndex': vi,
            'variables': {n: nb(v) for n, v in vals.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def verifier_tirages(id8, m):
    ok = True
    for vi, ci, erreurs in LOT[id8]:
        variation = m['variations'][vi]
        blank = variation['blanks'][ci]
        mode, gen = tirages(variation)
        collisions = [0] * len(erreurs)
        doublons = [0] * len(erreurs)
        gardes = [0] * len(erreurs)
        n = 0
        for vals in gen:
            n += 1
            juste = valeur(m, blank, blank['expectedAnswer'], vals)
            vus = []
            for k, x in enumerate(erreurs):
                v = valeur(m, blank, x['erreur']['answer'], vals)
                if v == juste:
                    collisions[k] += 1
                garde = x['garde'] is not None and ev(x['garde'], vals)
                if garde:
                    gardes[k] += 1
                    if v not in vus:
                        doublons[k] += 1  # garde sans erreur d'avant de même valeur
                elif v in vus:
                    doublons[k] += 1
                vus.append(v)
        ok = ok and not any(collisions) and not any(doublons)
        etat = ', '.join(f"{x['erreur']['label']} {c}/{d}" + (f' (garde {g})' if g else '')
                         for x, c, d, g in zip(erreurs, collisions, doublons, gardes))
        print(f'{id8} v{vi} case {ci + 1} — {mode}, {n} valides — collisions réponse/erreur d’avant : {etat}')
    return ok


tout_ok = True
for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    if TIRAGES:
        tout_ok = verifier_tirages(id8, m) and tout_ok
        continue
    visees = {vi for vi, _, _ in cases}
    nouvelles = []
    for vi, ci, erreurs in cases:
        variation = m['variations'][vi]
        tous = liste_tirages(variation)
        for k, x in enumerate(erreurs):
            libres = [v for v in tous if x['garde'] is None or not ev(x['garde'], v)]
            nouvelles.append(spec(m, variation, vi, ci, erreurs, k, libres[len(libres) // 2]))
            if x['garde'] is not None:
                gardes = [v for v in tous if ev(x['garde'], v)]
                if gardes:
                    nouvelles.append(spec(m, variation, vi, ci, erreurs, k, gardes[len(gardes) // 2],
                                          garde=True))
    for vi, ci, erreurs in cases:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = [x['erreur'] for x in erreurs]
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp['variationIndex'] in visees)]
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(id8, sum(len(x) for _, _, x in cases), 'erreurs prévues,', len(nouvelles), 'specs')

if TIRAGES and not tout_ok:
    raise SystemExit('collisions non nulles')
