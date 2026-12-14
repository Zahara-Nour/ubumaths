"""Ajoute les erreurs prévues (et leurs specs) aux 14 modèles publiés repris dans les séries du
chantier series-seconde-statistiques, exportés dans scripts/questions/2-series-statistiques-publies/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-seconde-statistiques-progress.md, tableau
« Erreurs prévues de 14 modèles publiés » (pistes ; erreurs fixées en lisant les cases). Seules les
cases d'écriture sans erreur prévue en reçoivent ; variables, énoncés, réponses et autres
variations ne changent pas.

Le juge compare la valeur : une erreur qui vaut la bonne réponse sur un tirage est soit gardée
par `{{if:…}}` (sur ces tirages, elle prend la valeur d'une erreur ÉCRITE AVANT elle dans la case,
que `checkTemplate` accepte : « ou celui d'une erreur prévue de même valeur écrite avant elle »),
soit écartée. `--tirages` parcourt les tirages de chaque case visée (exhaustif quand l'espace
compte au plus 1 500 000 tirages, sinon 200 000 tirages valides au hasard) et compte, pour chaque
erreur, les tirages où elle vaut la bonne réponse (tout doit être à 0) et ceux où sa garde joue.

Les specs sont calculées ici : variables dérivées, réponse fausse et message résolus par le même
évaluateur (rationnels exacts) ; une spec qui tomberait sur la bonne réponse ou sur une erreur
écrite avant la sienne arrête le script.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (préfixe
« Erreur prévue : » sur une variation visée ; l'export n'en porte aucune sur ces variations).

Usage :
  python3 docs/wip/questions/series-seconde-statistiques-publies.py scripts/questions/2-series-statistiques-publies
  python3 docs/wip/questions/series-seconde-statistiques-publies.py scripts/questions/2-series-statistiques-publies --tirages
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
REECRITURES = []


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


# --- Évaluateur (rationnels exacts) ----------------------------------------------------------------
ENV = {'F': F, 'min': min, 'max': max, 'abs': abs,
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


def fermante(t, i):
    """Indice juste après le `}}` qui ferme le `{{` ouvert en i"""
    prof, j = 0, i
    while j < len(t):
        if t.startswith('{{', j):
            prof, j = prof + 1, j + 2
        elif t.startswith('}}', j):
            prof, j = prof - 1, j + 2
            if prof == 0:
                return j
        else:
            j += 1
    raise ValueError('accolades : ' + t)


def morceaux(t):
    """Texte → liste de str et de nœuds ('if', cond, alors, sinon) / ('eval', expr, d) / ('var', nom)"""
    out, i = [], 0
    while i < len(t):
        k = t.find('{{', i)
        if k < 0:
            out.append(t[i:])
            break
        if k > i:
            out.append(t[i:k])
        fin = fermante(t, k)
        dedans = t[k + 2:fin - 2]
        if dedans.startswith('if:'):
            parts, prof, debut = [], 0, 3
            for j in range(3, len(dedans)):
                if dedans.startswith('{{', j):
                    prof += 1
                elif dedans.startswith('}}', j):
                    prof -= 1
                elif dedans[j] == '|' and prof == 0:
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


def valeur(t, vals):
    """Valeur d'une réponse : un seul nœud, ou un nombre écrit"""
    parts = arbre(t)
    while True:
        parts = [p for p in parts if not (isinstance(p, str) and p.strip() == '')]
        assert len(parts) == 1, t
        p = parts[0]
        if isinstance(p, str):
            return F(p.strip())
        if p[0] == 'if':
            parts = p[2] if ev(p[1], vals) else p[3]
        elif p[0] == 'eval':
            return F(ev(p[1], vals))
        else:
            return F(vals[p[1]])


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


def texte(t, vals):
    out = []
    for p in arbre(t):
        if isinstance(p, str):
            out.append(p)
        elif p[0] == 'if':
            out.append(texte_parts(p[2] if ev(p[1], vals) else p[3], vals))
        elif p[0] == 'eval':
            out.append(nb(ev(p[1], vals)))
        else:
            out.append(nb(vals[p[1]]))
    return ''.join(out)


def texte_parts(parts, vals):
    out = []
    for p in parts:
        if isinstance(p, str):
            out.append(p)
        elif p[0] == 'if':
            out.append(texte_parts(p[2] if ev(p[1], vals) else p[3], vals))
        elif p[0] == 'eval':
            out.append(nb(ev(p[1], vals)))
        else:
            out.append(nb(vals[p[1]]))
    return ''.join(out)


def domaine(expr):
    """Tirage d'une variable : liste de valeurs (None si calculée)"""
    if expr.startswith('eval:'):
        return None
    if '|' in expr:
        return [F(x) for x in expr.split('|')]
    m = re.fullmatch(r'(-?\d+)\.\.(-?\d+)((?:!-?\d+)*)', expr)
    if m:
        exclus = {int(x) for x in m.group(3).split('!') if x}
        return [F(x) for x in range(int(m.group(1)), int(m.group(2)) + 1) if x not in exclus]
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
def e(answer, message, label, specs, gardes=()):
    """Erreur prévue, les variables (sans les calculées) de ses specs, et celles d'un tirage où sa
    garde joue (la spec y attend le message de l'erreur d'avant de même valeur)"""
    return {'erreur': {'answer': answer, 'message': message, 'label': label}, 'specs': specs,
            'gardes': list(gardes)}


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- ba0925ce : linéarité de la moyenne (v1 changement de barème, v2 Celsius → Fahrenheit) ------
M_BA_INV = ("Tu as multiplié par le rapport inversé : pour passer d'une note sur ${{s}}$ à une note sur"
            " ${{t}}$, chaque note est multipliée par ${{t}}$ puis divisée par ${{s}}$, et la moyenne aussi.")
M_BA_SAME = ("Chaque note change de barème, donc la moyenne aussi : elle est transformée comme chaque"
             " note.")
M_BA_SUR1 = ("Tu as divisé par ${{s}}$ sans multiplier par ${{t}}$ : la nouvelle moyenne est une note"
             " sur ${{t}}$.")
M_BA_F_SAME = ("La moyenne change d'unité comme chaque température : applique-lui la même"
               " transformation, $1{,}8x+32$.")
M_BA_F_32 = "Tu as oublié d'ajouter $32$ : chaque température devient $1{,}8x+32$, la moyenne aussi."
M_BA_F_ORD = ("Tu as ajouté $32$ avant de multiplier : on multiplie d'abord par $1{,}8$, puis on ajoute"
              " $32$.")
V_BA1 = {'s': 20, 't': 10, 'm': 126}
V_BA2 = {'m': 15}
LOT['ba0925ce'] = [
    (1, 0, [e('{{eval:(m)/10*(s)/(t);d}}', M_BA_INV, 'Rapport inversé', [V_BA1]),
            e('{{eval:(m)/10;d}}', M_BA_SAME, 'Moyenne inchangée', [V_BA1]),
            e('{{eval:(m)/10/(s)}}', M_BA_SUR1, 'Divisée par l’ancien barème seulement', [V_BA1])]),
    (2, 0, [e('{{m}}', M_BA_F_SAME, 'Moyenne inchangée', [V_BA2]),
            e('{{eval:1.8*(m);d}}', M_BA_F_32, '+ 32 oublié', [V_BA2]),
            e('{{eval:1.8*((m)+32);d}}', M_BA_F_ORD, '32 ajouté avant de multiplier', [V_BA2])]),
]

# --- a4de4154 v1 : moyenne après le retrait d'une valeur -------------------------------------------
M_A4_N = "Après le retrait, la série compte une valeur de moins : divise par le nouvel effectif."
M_A4_MV = ("Tu as retiré la valeur à la moyenne : la moyenne n'est pas une somme. Repars de la somme"
           " des valeurs, la moyenne multipliée par leur nombre.")
M_A4_SOM = ("La moyenne ne remplace pas la somme : multiplie d'abord la moyenne par le nombre de valeurs"
            " pour retrouver leur somme.")
V_A4 = {'n': 6, 'm': 12, 'v': 2}
LOT['a4de4154'] = [
    (1, 0, [e('{{eval:((n)*(m)-(v))/(n)}}', M_A4_N, 'Ancien effectif', [V_A4]),
            e('{{eval:(m)-(v)}}', M_A4_MV, 'Valeur retirée de la moyenne', [V_A4]),
            e('{{eval:((m)-(v))/((n)-1)}}', M_A4_SOM, 'Moyenne prise pour la somme', [V_A4])]),
]

# --- 7bb351d0 (4e) : v0 note à obtenir, v2 moyenne de deux groupes ---------------------------------
M_7B_Q = ("Avoir ${{q}}$ au cinquième contrôle ne change pas assez la moyenne : la somme des cinq notes"
          " doit valoir $5 \\times {{q}}$.")
M_7B_QW = ("Il ne suffit pas de dépasser la moyenne voulue de l'écart : la somme des cinq notes doit"
           " valoir $5 \\times {{q}}$, retire la somme des quatre premières.")
M_7B_W = ("Tu as donné l'écart entre les deux moyennes : on demande la note du cinquième contrôle. La"
          " somme des cinq notes doit valoir $5 \\times {{q}}$.")
M_7B_MM = ("Les deux groupes n'ont pas le même effectif : la moyenne de la classe n'est pas la moyenne"
           " des deux moyennes. Repars de la somme des notes de chaque groupe.")
M_7B_INV = ("Tu as échangé les effectifs : la moyenne ${{a}}$ est celle des ${{p}}$ élèves du premier"
            " groupe.")
M_7B_DEUX = ("Tu as divisé par le nombre de groupes : on divise la somme de toutes les notes par le"
             " nombre d'élèves de la classe.")
V_7B0 = {'m': 12, 'w': 1}
V_7B2 = {'p': 10, 'q': 15, 'a': 12, 'b': 14}
LOT['7bb351d0'] = [
    (0, 0, [e('{{q}}', M_7B_Q, 'Moyenne visée', [V_7B0]),
            e('{{eval:(q)+(w)}}', M_7B_QW, 'Écart ajouté une seule fois', [V_7B0]),
            e('{{w}}', M_7B_W, 'Écart des moyennes', [V_7B0])]),
    (2, 0, [e('{{eval:((a)+(b))/2;d}}', M_7B_MM, 'Moyenne des deux moyennes', [V_7B2]),
            e('{{eval:((q)*(a)+(p)*(b))/((p)+(q))}}', M_7B_INV, 'Effectifs échangés', [V_7B2]),
            e('{{eval:((p)*(a)+(q)*(b))/2;d}}', M_7B_DEUX, 'Division par 2', [V_7B2])]),
]

# --- 3c411c3b : médiane après l'ajout (v0 grande valeur, v1 petite) ou le retrait (v2) -------------
M_3C_OLD = "C'est la médiane de l'ancienne série : la série a changé, range-la de nouveau."
M_3C_UNE8 = ("La nouvelle série a $8$ valeurs, un nombre pair : la médiane est la moyenne des deux"
             " valeurs du milieu, la $4^{\\text{e}}$ et la $5^{\\text{e}}$.")
M_3C_UNE6 = ("La nouvelle série a $6$ valeurs, un nombre pair : la médiane est la moyenne des deux"
             " valeurs du milieu, la $3^{\\text{e}}$ et la $4^{\\text{e}}$.")
M_3C_NR = "Tu as pris le milieu de la liste sans la ranger : range d'abord les valeurs dans l'ordre croissant."
M_3C_FIN = ("Tu as placé la valeur ajoutée à la fin : elle est plus petite que toutes les autres, range-la"
            " en premier.")
V_3C = {'x1': 3, 'd2': 2, 'd3': 1, 'd4': 3, 'd5': 2, 'd6': 1, 'd7': 4, 'w': 5}
V_3C_NR = {'x1': 3, 'd2': 2, 'd3': 1, 'd4': 3, 'd5': 3, 'd6': 1, 'd7': 4}
LOT['3c411c3b'] = [
    (0, 0, [e('{{x4}}', M_3C_OLD, 'Ancienne médiane', [V_3C]),
            e('{{x5}}', M_3C_UNE8, 'Une seule valeur centrale', [V_3C]),
            e('{{eval:((x2)+(x5))/2;d}}', M_3C_NR, 'Liste non rangée', [V_3C])]),
    (1, 0, [e('{{x4}}', M_3C_OLD, 'Ancienne médiane', [V_3C]),
            e('{{x3}}', M_3C_UNE8, 'Une seule valeur centrale', [V_3C]),
            e('{{eval:((x4)+(x5))/2;d}}', M_3C_FIN, 'Valeur ajoutée placée à la fin', [V_3C])]),
    # Liste non rangée : (x2 + x5)/2 vaut la médiane quand d5 = d3 ; elle y prend la valeur de
    # l'ancienne médiane, erreur écrite avant elle
    (2, 0, [e('{{x4}}', M_3C_OLD, 'Ancienne médiane', [V_3C]),
            e('{{x3}}', M_3C_UNE6, 'Une seule valeur centrale', [V_3C]),
            e('{{if:d5==d3|{{x4}}|{{eval:((x2)+(x5))/2;d}}}}', M_3C_NR, 'Liste non rangée',
              [V_3C_NR], [{**V_3C_NR, 'd5': 1}])]),
]

# --- e8990535 v1 (4e) : au moins combien au-dessus de la médiane ----------------------------------
M_E8_P = ("La médiane elle-même compte : les sportifs qui mesurent ${{m}}$ cm ou plus sont la"
          " moitié des autres, plus celui du milieu.")
M_E8_N2 = "Un nombre de sportifs est un entier : avec ${{N}}$ sportifs, celui du milieu est compté avec les plus grands."
M_E8_M = ("Tu as recopié la taille médiane : on demande un nombre de sportifs, pas une taille.")
V_E8 = {'p': 10, 'm': 150}
LOT['e8990535'] = [
    (1, 0, [e('{{p}}', M_E8_P, 'Médiane non comptée', [V_E8]),
            e('{{eval:(N)/2;d}}', M_E8_N2, 'Moitié de l’effectif, non entière', [V_E8]),
            e('{{m}}', M_E8_M, 'Taille médiane recopiée', [V_E8])]),
]

# --- ef92701a : écart type d'une série (v0 5 valeurs, v1 8 valeurs) --------------------------------
M_EF_VAR = "Tu as donné la variance, la moyenne des carrés des écarts : l'écart type est sa racine carrée."
M_EF_ETE = ("Tu as donné l'étendue, plus grande valeur moins plus petite : l'écart type est la racine de"
            " la moyenne des carrés des écarts à la moyenne.")
M_EF_ABS = ("Tu as fait la moyenne des écarts sans les élever au carré : l'écart type est la racine de"
            " la moyenne des carrés des écarts.")
LOT['ef92701a'] = [
    (0, 0, [e('{{eval:4*(k)^2}}', M_EF_VAR, 'Variance au lieu de l’écart type', [{'m': 15, 'k': 2}]),
            e('{{eval:5*(k)}}', M_EF_ETE, 'Étendue', [{'m': 15, 'k': 2}]),
            e('{{eval:8*(k)/5;d}}', M_EF_ABS, 'Moyenne des écarts, sans carré', [{'m': 15, 'k': 2}])]),
    (1, 0, [e('{{eval:4*(k)^2}}', M_EF_VAR, 'Variance au lieu de l’écart type', [{'m': 12, 'k': 2}]),
            e('{{eval:7*(k)}}', M_EF_ETE, 'Étendue', [{'m': 12, 'k': 2}]),
            e('{{eval:3*(k)/2;d}}', M_EF_ABS, 'Moyenne des écarts, sans carré', [{'m': 12, 'k': 2}])]),
]

# --- 4ce02817 : fonction Python qui renvoie une moyenne (v0 simple, v2 coefficients) ---------------
M_4C_S = "Tu as donné `s`, la somme : la fonction renvoie `s / 4`, la somme divisée par $4$."
M_4C_3 = "Il y a quatre valeurs `a`, `b`, `c`, `d` : la fonction divise leur somme par $4$."
M_4C_ENT = ("En Python, `/` donne le quotient décimal, pas le quotient entier : `s / 4` garde ses"
            " décimales.")
M_4C_SANS = ("Tu as fait la moyenne des deux notes sans les coefficients : la fonction multiplie chaque"
             " note par son coefficient avant d'ajouter.")
M_4C_NUM = ("Tu as calculé le numérateur seulement : la fonction divise ensuite par la somme des"
            " coefficients, `c1 + c2`.")
M_4C_DEUX = ("Tu as divisé par le nombre de notes : la fonction divise par la somme des coefficients,"
             " `c1 + c2`.")
V_4C0 = {'a': 12, 'b': 9, 'c': 15, 'd': 11}
V_4C2 = {'t': 1, 'x': 12, 'y': 16}
LOT['4ce02817'] = [
    # Quotient entier : vaut la réponse quand s est multiple de 4 ; y prend la valeur de la somme
    (0, 0, [e('{{s}}', M_4C_S, 'Somme sans division', [V_4C0]),
            e('{{eval:(s)/3}}', M_4C_3, 'Division par 3', [V_4C0]),
            e('{{if:mod(s,4)==0|{{s}}|{{eval:floor((s)/4)}}}}', M_4C_ENT, 'Quotient entier',
              [V_4C0], [{**V_4C0, 'd': 12}])]),
    (2, 0, [e('{{eval:((x)+(y))/2;d}}', M_4C_SANS, 'Moyenne sans les coefficients', [V_4C2]),
            e('{{num}}', M_4C_NUM, 'Somme pondérée sans division', [V_4C2]),
            e('{{eval:(num)/2;d}}', M_4C_DEUX, 'Division par 2', [V_4C2])]),
]

# --- f77e86cf v1 : fonction Python qui renvoie un écart type ---------------------------------------
M_F7_M = "Tu as donné `m`, la moyenne : la fonction renvoie `sqrt(v)`, l'écart type."
M_F7_V = "Tu as donné `v`, la variance : la fonction renvoie sa racine carrée, `sqrt(v)`."
M_F7_2D = ("Tu as donné l'écart entre la plus grande et la plus petite valeur : chaque valeur est à"
           " ${{d}}$ de la moyenne, l'écart type vaut ${{d}}$.")
V_F7 = {'m': 10, 'd': 3}
LOT['f77e86cf'] = [
    # Variance d² : vaut d quand d = 1 ; y prend la valeur de la moyenne, écrite avant elle
    (1, 0, [e('{{m}}', M_F7_M, 'Moyenne', [V_F7]),
            e('{{if:d==1|{{m}}|{{eval:(d)^2}}}}', M_F7_V, 'Variance au lieu de l’écart type', [V_F7],
              [{'m': 10, 'd': 1}]),
            e('{{eval:2*(d)}}', M_F7_2D, 'Étendue', [V_F7])]),
]

# --- 6b2b7055 v0 : écart interquartile de deux lycées ----------------------------------------------
M_6B_HAUT = "Tu as calculé $Q_3$ moins la médiane : l'écart interquartile est $Q_3 - Q_1$."
M_6B_BAS = "Tu as calculé la médiane moins $Q_1$ : l'écart interquartile est $Q_3 - Q_1$."
M_6B_SOM = "Tu as additionné $Q_1$ et $Q_3$ : l'écart interquartile est leur différence $Q_3 - Q_1$."
V_6B = {'qa': 8, 'ga': 4, 'ha': 3, 'qb': 6, 'gb': 4, 'hb': 8}
LOT['6b2b7055'] = [
    (0, 0, [e('{{ha}}', M_6B_HAUT, 'Q3 − médiane', [V_6B]),
            e('{{ga}}', M_6B_BAS, 'Médiane − Q1', [V_6B]),
            e('{{eval:(ra)+(qa)}}', M_6B_SOM, 'Somme des quartiles', [V_6B])]),
    (0, 1, [e('{{hb}}', M_6B_HAUT, 'Q3 − médiane', [V_6B]),
            e('{{gb}}', M_6B_BAS, 'Médiane − Q1', [V_6B]),
            e('{{eval:(rb)+(qb)}}', M_6B_SOM, 'Somme des quartiles', [V_6B])]),
]

# --- 7ca1d2da : lire un histogramme (v0 effectif d'une classe, v1 effectif total) -----------------
def ind(var, k):
    return f'(1-min(1,abs(({var})-{k})))'


# Classe voisine : celle de gauche, celle de droite pour la première classe
VOISINE = '+'.join(f'(n{v})*{ind("c", c)}' for c, v in [(1, 2), (2, 1), (3, 2), (4, 3), (5, 4)])
BORNE = '(x0)+((c)-1)*(h)'
NP = '+'.join(f'(n{i})*{ind("p", i)}' for i in range(1, 6))
M_7C_AIRE = ("Ici l'axe vertical donne directement l'effectif : lis la hauteur du rectangle, sans la"
             " multiplier par la largeur de la classe.")
M_7C_VOIS = "Tu as lu la hauteur d'un rectangle voisin : repère sur l'axe horizontal la classe demandée."
M_7C_BORNE = ("Tu as donné une borne de la classe, lue sur l'axe horizontal : l'effectif se lit sur l'axe"
              " vertical, à la hauteur du rectangle.")
M_7C_SANS = "Il manque une classe : ajoute les effectifs de tous les rectangles."
M_7C_CINQ = ("Tu as compté les rectangles : chacun représente une classe, et sa hauteur le nombre de"
             " plantes de cette classe. Ajoute ces hauteurs.")
M_7C_MAX = ("Tu as lu le plus haut rectangle seulement : le nombre total de plantes est la somme des"
            " effectifs de toutes les classes.")
V_7C0 = {'x0': 20, 'h': 10, 'p': 3, 's1': 2, 's2': 4, 's3': 3, 's4': 5, 's5': 1, 'c': 4}
V_7C1 = {k: v for k, v in V_7C0.items() if k != 'c'}
LOT['7ca1d2da'] = [
    # Classe voisine et borne : elles peuvent valoir l'effectif cherché ; elles prennent alors la
    # valeur de l'aire du rectangle, écrite avant elles
    (0, 0, [e('{{eval:(h)*(nc)}}', M_7C_AIRE, 'Aire du rectangle', [V_7C0]),
            e(f'{{{{if:{VOISINE}==nc|{{{{eval:(h)*(nc)}}}}|{{{{eval:{VOISINE}}}}}}}}}',
              M_7C_VOIS, 'Classe voisine', [V_7C0], [{**V_7C0, 'p': 1, 's4': 3}]),
            e(f'{{{{if:{BORNE}==nc|{{{{eval:(h)*(nc)}}}}|{{{{eval:{BORNE}}}}}}}}}',
              M_7C_BORNE, 'Borne de la classe', [V_7C0],
              [{**V_7C0, 'x0': 0, 'h': 5, 'p': 1, 's3': 5, 'c': 3}])]),
    (1, 0, [e('{{eval:(n1)+(n2)+(n3)+(n4)}}', M_7C_SANS, 'Dernière classe oubliée', [V_7C1]),
            e('5', M_7C_CINQ, 'Nombre de classes', [V_7C1]),
            e(f'{{{{eval:{NP}}}}}', M_7C_MAX, 'Plus grand effectif', [V_7C1])]),
]

# --- 7a56029d : polygone des fréquences cumulées (v0 pourcentage, v1 médiane) ---------------------
NCLASSE = '+'.join(f'(n{i})*{ind("c", i)}' for i in (1, 3, 4))
DUREE = '(x0)+(c)*(h)'
M_7A_COMP = ("Tu as donné le pourcentage des appels plus longs : le polygone des fréquences cumulées"
             " croissantes donne directement le pourcentage de ceux qui durent moins.")
M_7A_CLASSE = ("Tu as donné le pourcentage d'une seule classe : la fréquence cumulée compte tous les"
               " appels de moins de ${{eval:(x0)+(c)*(h)}}$ minutes, classes précédentes comprises.")
M_7A_DUREE = ("Tu as recopié la durée : on demande un pourcentage, lu sur l'axe vertical à la hauteur du"
              " point d'abscisse ${{eval:(x0)+(c)*(h)}}$.")
M_7A_50 = ("Tu as donné $50$, la fréquence cumulée : la médiane est une durée, lue sur l'axe horizontal"
           " sous le point d'ordonnée $50$.")
M_7A_MIL = ("Tu as pris le milieu des durées : la médiane partage les appels, pas l'axe, en deux. Lis-la"
            " sous le point d'ordonnée $50$.")
M_7A_VOIS = ("Tu as lu l'abscisse d'un point voisin : descends à la verticale du point du polygone"
             " d'ordonnée $50$.")
V_7A0 = {'x0': 0, 'h': 5, 'a1': 2, 'a3': 2, 'a4': 1, 'c': 3}
V_7A1 = {'x0': 0, 'h': 5, 'a1': 2, 'a3': 2, 'a4': 1}
LOT['7a56029d'] = [
    # Classe seule : vaut la fréquence cumulée pour c = 1 ; durée : peut valoir le pourcentage ; elles
    # prennent alors la valeur du complément à 100, écrit avant elles
    (0, 0, [e('{{eval:100-(fc)}}', M_7A_COMP, 'Complément à 100', [V_7A0]),
            e(f'{{{{if:c==1|{{{{eval:100-(fc)}}}}|{{{{eval:{NCLASSE}}}}}}}}}', M_7A_CLASSE,
              'Fréquence de la classe seule', [V_7A0], [{**V_7A0, 'c': 1}]),
            e(f'{{{{if:{DUREE}==fc|{{{{eval:100-(fc)}}}}|{{{{eval:{DUREE}}}}}}}}}', M_7A_DUREE,
              'Durée recopiée', [V_7A0], [{**V_7A0, 'x0': 10, 'h': 10, 'c': 1}])]),
    # 50 : vaut la médiane quand x0 + 2h = 50 ; prend alors la valeur du milieu des durées
    (1, 0, [e('{{eval:(x0)+5*(h)/2;d}}', M_7A_MIL, 'Milieu des durées', [V_7A1]),
            e('{{eval:(x0)+3*(h)}}', M_7A_VOIS, 'Point voisin', [V_7A1]),
            e('{{if:(x0)+2*(h)==50|{{eval:(x0)+5*(h)/2;d}}|50}}', M_7A_50, 'Fréquence 50 au lieu de la durée',
              [V_7A1], [{**V_7A1, 'x0': 30, 'h': 10}])]),
]

# --- 03d8f171 v0 : moyenne à partir des moyennes des classes ---------------------------------------
SOMME_03 = '(n1)*((x0)+(u1))+(n2)*((x0)+(h)+(u2))+(n3)*((x0)+2*(h)+(u3))'
N_03 = '((n1)+(n2)+(n3))'
MM_03 = '(3*(x0)+3*(h)+(u1)+(u2)+(u3))/3'
CENTRES_03 = '((n1)*((x0)+(h)/2)+(n2)*((x0)+3*(h)/2)+(n3)*((x0)+5*(h)/2))'
M_03_TROIS = ("Tu as divisé par le nombre de classes : on divise la somme des âges par le nombre"
              " d'adhérents, la somme des effectifs.")
M_03_MM = ("Les classes n'ont pas le même effectif : la moyenne du club n'est pas la moyenne des trois"
           " moyennes. Multiplie chaque moyenne par l'effectif de sa classe.")
M_03_CENTRES = ("Tu as pris le centre de chaque classe : on connaît ici la moyenne des âges de chaque"
                " classe, c'est elle qu'on multiplie par l'effectif.")
V_03 = {'x0': 20, 'h': 10, 'n1': 30, 'n2': 10, 'n3': 10, 'u1': 4, 'u2': 5, 'u3': 6}
V_03_C = {'x0': 20, 'h': 10, 'n1': 30, 'n2': 10, 'n3': 10, 'u1': 3, 'u2': 5, 'u3': 7}
LOT['03d8f171'] = [
    # Moyenne des moyennes et centres : peuvent valoir la réponse ; ils prennent alors la valeur de
    # la division par 3, écrite avant eux
    (0, 0, [e(f'{{{{eval:({SOMME_03})/3}}}}', M_03_TROIS, 'Division par le nombre de classes', [V_03]),
            e(f'{{{{if:3*({SOMME_03})=={N_03}*(3*{MM_03})|{{{{eval:({SOMME_03})/3}}}}|{{{{eval:{MM_03}}}}}}}}}',
              M_03_MM, 'Moyenne des moyennes', [V_03],
              [{**V_03, 'n1': 5, 'n2': 6, 'n3': 5, 'u1': 2, 'u2': 2, 'u3': 2}]),
            e(f'{{{{if:{CENTRES_03}==({SOMME_03})|{{{{eval:({SOMME_03})/3}}}}|{{{{eval:{CENTRES_03}/{N_03}}}}}}}}}',
              M_03_CENTRES, 'Centres des classes au lieu des moyennes', [V_03_C],
              [{**V_03, 'n1': 5, 'n2': 6, 'n3': 9, 'u1': 2, 'u2': 3, 'u3': 8}])]),
]

# --- 90e2e7d8 v0 : moyenne d'une série regroupée en classes ----------------------------------------
N_90 = '((n1)+(n2)+(n3)+(n4)+(n5))'
SOMME_90 = ('((n1)*((x0)+(h)/2)+(n2)*((x0)+3*(h)/2)+(n3)*((x0)+5*(h)/2)+(n4)*((x0)+7*(h)/2)'
            '+(n5)*((x0)+9*(h)/2))')
M_90_BORNES = ("Tu as pris la borne inférieure de chaque classe : les valeurs étant réparties"
               " uniformément, chaque classe est représentée par son centre.")
M_90_CENTRES = ("Tu as fait la moyenne des centres sans les effectifs : multiplie chaque centre par"
                " l'effectif de sa classe, puis divise par l'effectif total.")
M_90_CINQ = ("Tu as divisé par le nombre de classes : on divise par l'effectif total, la somme des"
             " effectifs.")
V_90 = {'x0': 20, 'h': 10, 'n1': 2, 'n2': 3, 'n3': 5, 'n4': 6, 'n5': 4}
LOT['90e2e7d8'] = [
    # Centres sans effectifs et division par 5 : peuvent valoir la réponse ; ils prennent alors la
    # valeur des bornes inférieures, écrite avant eux
    (0, 0, [e(f'{{{{eval:{SOMME_90}/{N_90}-(h)/2;d}}}}', M_90_BORNES, 'Bornes inférieures au lieu des centres',
              [V_90]),
            e(f'{{{{if:{SOMME_90}=={N_90}*((x0)+5*(h)/2)|{{{{eval:{SOMME_90}/{N_90}-(h)/2;d}}}}|{{{{eval:(x0)+5*(h)/2;d}}}}}}}}',
              M_90_CENTRES, 'Centres sans les effectifs', [V_90],
              [{**V_90, 'n1': 2, 'n2': 3, 'n3': 5, 'n4': 3, 'n5': 2}]),
            e(f'{{{{if:{N_90}==5|{{{{eval:{SOMME_90}/{N_90}-(h)/2;d}}}}|{{{{eval:{SOMME_90}/5;d}}}}}}}}',
              M_90_CINQ, 'Division par 5', [V_90],
              [{**V_90, 'n1': 1, 'n2': 1, 'n3': 1, 'n4': 1, 'n5': 1}])]),
]

# --- 8d94fd69 v0 : estimer la médiane d'une série regroupée en classes -----------------------------
M_8D_BORNE = ("Tu as donné la borne inférieure de la classe médiane : il faut encore avancer dans la"
              " classe pour atteindre le 50e trajet.")
M_8D_CENTRE = ("Tu as pris le centre de la classe médiane : la médiane y est placée selon le nombre de"
               " trajets qu'il manque pour atteindre $50$.")
M_8D_INV = ("Tu as inversé le rapport : la part de l'amplitude à ajouter est le nombre de trajets qu'il"
            " manque pour atteindre $50$, divisé par l'effectif de la classe médiane.")
V_8D = {'x0': 10, 'h': 10, 'n1': 15, 'n2': 20, 'n3': 25, 'n4': 10}
LOT['8d94fd69'] = [
    # Centre : vaut la médiane quand 2(50 − cb) = n3 ; il prend alors la valeur de la borne inférieure
    (0, 0, [e('{{eval:(x0)+2*(h)}}', M_8D_BORNE, 'Borne inférieure de la classe médiane', [V_8D]),
            e('{{if:2*(50-(cb))==n3|{{eval:(x0)+2*(h)}}|{{eval:(x0)+5*(h)/2;d}}}}', M_8D_CENTRE,
              'Centre de la classe médiane', [V_8D],
              [{**V_8D, 'n1': 20, 'n2': 20, 'n3': 20, 'n4': 10}]),
            e('{{eval:(x0)+2*(h)+(n3)*(h)/(50-(cb))}}', M_8D_INV, 'Rapport inversé', [V_8D])]),
]


# --- Écriture --------------------------------------------------------------------------------------
def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + id8)
    return chemin


def reponses(variation, vals):
    return [valeur(b['expectedAnswer'], vals) for b in variation['blanks']]


def spec(variation, vi, ci, erreurs, k, base, garde=False):
    """Spec d'une erreur : réponse fausse dans sa case, les autres cases justes"""
    vals = completer(variation, base)
    if not valide(variation, vals):
        raise SystemExit(f'spec v{vi} case {ci + 1} : tirage refusé par les conditions {base}')
    justes = reponses(variation, vals)
    x = erreurs[k]['erreur']
    fausse = valeur(x['answer'], vals)
    if fausse == justes[ci]:
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']} vaut la réponse sur {base}")
    avant = [y['erreur'] for y in erreurs[:k] if valeur(y['erreur']['answer'], vals) == fausse]
    if bool(avant) != garde:
        raise SystemExit(f"spec v{vi} case {ci + 1} : {x['label']}, garde attendue {garde} sur {base}")
    message = avant[0]['message'] if garde else x['message']
    answers = [nb(v) for v in justes]
    answers[ci] = nb(fausse)
    suffixe = ' (garde : valeur d’une erreur d’avant)' if garde else ''
    return {'description': f"{PREFIXE}{x['label']}{suffixe}", 'variationIndex': vi,
            'variables': {n: nb(v) for n, v in vals.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': obtenu(texte(message, vals))}}


def verifier_tirages(id8, m):
    for vi, ci, erreurs in LOT[id8]:
        variation = m['variations'][vi]
        mode, gen = tirages(variation)
        collisions = [0] * len(erreurs)
        gardes = [0] * len(erreurs)
        n = 0
        for vals in gen:
            n += 1
            juste = valeur(variation['blanks'][ci]['expectedAnswer'], vals)
            for k, x in enumerate(erreurs):
                if valeur(x['erreur']['answer'], vals) == juste:
                    collisions[k] += 1
                tete = arbre(x['erreur']['answer'])[0]
                if not isinstance(tete, str) and tete[0] == 'if' and ev(tete[1], vals):
                    gardes[k] += 1
        etat = ', '.join(f"{x['erreur']['label']} {c}" + (f' (garde {g})' if g else '')
                         for x, c, g in zip(erreurs, collisions, gardes))
        print(f'{id8} v{vi} case {ci + 1} — {mode}, {n} valides — collisions : {etat}')


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    if TIRAGES:
        verifier_tirages(id8, m)
        continue
    visees = {vi for vi, _, _ in cases}
    nouvelles = []
    for vi, ci, erreurs in cases:
        variation = m['variations'][vi]
        variation['blanks'][ci]['expectedErrors'] = [x['erreur'] for x in erreurs]
        for k, x in enumerate(erreurs):
            for base in x['specs']:
                nouvelles.append(spec(variation, vi, ci, erreurs, k, base))
            for base in x['gardes']:
                nouvelles.append(spec(variation, vi, ci, erreurs, k, base, garde=True))
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp['variationIndex'] in visees)]
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(id8, sum(len(x) for _, _, x in cases), 'erreurs prévues,', len(nouvelles), 'specs')
