"""Ajoute les erreurs prévues (et leurs specs) aux 9 modèles publiés repris dans les séries du chantier
series-seconde-probabilites, exportés dans scripts/questions/2-series-probabilites-publies/.

Phase 0 : docs/archive/wip/series-seconde-probabilites-progress.md, « Erreurs prévues de 9 modèles publiés ».
Seules les cases d'écriture en reçoivent (994437aa v1 est un choix : inchangée). Rien d'autre ne
change : ni variables, ni conditions, ni énoncés (les tirages déjà vus restent les mêmes).

Chaque erreur est écrite avec une garde : quand, sur un tirage, elle vaudrait la bonne réponse ou une
erreur écrite avant elle dans la même case, la garde l'éteint (elle vaut alors la bonne réponse, que
le juge ignore). Le parcours de TOUS les tirages (`verifier`) le contrôle : aucune erreur active ne
vaut la réponse, deux erreurs actives d'une case jamais égales, chaque erreur active sur au moins un
tirage (celui de sa spec). Le script s'arrête sinon.

Idempotent : les `expectedErrors` des cases listées sont réécrites, et seules ses propres specs d'un
passage précédent sont remplacées (préfixe « Erreur prévue : ») ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-seconde-probabilites-publies.py \
          scripts/questions/2-series-probabilites-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


# --- Écritures ---------------------------------------------------------------------------------------

def ens(xs):
    """Ensemble en LaTeX, éléments croissants (réponse d'élève de la spec)"""
    xs = sorted(xs)
    return '\\varnothing' if not xs else '\\{' + ';'.join(str(x) for x in xs) + '\\}'


def ens_t(noms):
    """Ensemble du juge à partir de noms de variables ({{w1}};{{w3}}…)"""
    return '\\{ ' + ';'.join('{{' + n + '}}' for n in noms) + ' \\}'


def nombre(x):
    """Nombre de la spec : entier, décimal exact (point), sinon \\frac"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return f'{x.numerator / x.denominator:g}'
    sgn = '-' if x < 0 else ''
    return f'{sgn}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def garde(g, rep, att):
    """Réponse gardée : l'erreur quand g ≠ 0, sinon la bonne réponse (éteinte)"""
    if g is None:
        return rep
    return '{{if:' + g + '!=0|' + rep + '|' + att + '}}'


# --- Modèle d'une erreur -----------------------------------------------------------------------------
# E(réponse du juge, garde du juge ou None, valeur(v), garde(v) ou None, message, libellé)

class E:
    def __init__(self, rep, g, val, gpy, message, label):
        self.rep, self.g, self.val, self.gpy, self.message, self.label = rep, g, val, gpy, message, label

    def active(self, v):
        return self.gpy is None or self.gpy(v) != 0


class Case:
    """Une case : réponse du juge, valeur juste(v), erreurs, écriture de la spec"""

    def __init__(self, att, juste, erreurs, ecrit=nombre):
        self.att, self.juste, self.erreurs, self.ecrit = att, juste, erreurs, ecrit


# --- Parcours des tirages ----------------------------------------------------------------------------

def verifier(nom, vi, cases, tirages):
    """Contrôle sur tous les tirages ; renvoie un tirage témoin par erreur (case, k) → v"""
    temoins = {}
    fautes = {}
    n = 0
    for v in tirages:
        n += 1
        for ci, c in enumerate(cases):
            juste = c.juste(v)
            vus = []
            for k, e in enumerate(c.erreurs):
                if not e.active(v):
                    continue
                x = e.val(v)
                if x == juste or x in vus:
                    cle = (ci + 1, e.label, 'réponse' if x == juste else 'autre erreur')
                    fautes.setdefault(cle, [0, v])[0] += 1
                    continue
                vus.append(x)
                temoins.setdefault((ci, k), v)
    if fautes:
        for (ci, lab, quoi), (nb, ex) in fautes.items():
            print(f'  ⛔ {nom} v{vi} case {ci} « {lab} » = {quoi} sur {nb}/{n} tirages, ex. {ex}')
        raise SystemExit(1)
    for ci, c in enumerate(cases):
        for k, e in enumerate(c.erreurs):
            if (ci, k) not in temoins:
                raise SystemExit(f'{nom} v{vi} case {ci + 1} « {e.label} » : jamais active')
    print(f'  {nom} v{vi} : {n} tirages, {sum(len(c.erreurs) for c in cases)} erreurs, aucune coïncidence')
    return temoins


def specs(vi, cases, temoins, base):
    out = []
    for (ci, k), v in sorted(temoins.items()):
        e = cases[ci].erreurs[k]
        rep = [c.ecrit(c.juste(v)) for c in cases]
        rep[ci] = cases[ci].ecrit(e.val(v))
        out.append({'description': PREFIXE + e.label + (f' (case {ci + 1})' if len(cases) > 1 else ''),
                    'variationIndex': vi,
                    'variables': {b: str(v[b]) for b in base},
                    'answers': rep,
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e.message}})
    return out


# --- Lecture et écriture des fichiers ----------------------------------------------------------------

LOT = {}   # id8 → [(vi, cases, tirages, variables de base)]


def ajouter(id8, vi, cases, tirages, base):
    LOT.setdefault(id8, []).append((vi, cases, tirages, base))


def ecrire(id8, variations):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = []
    for vi, cases, tirages, base in variations:
        blanks = m['variations'][vi]['blanks']
        if len(blanks) != len(cases):
            raise SystemExit(f'{id8} v{vi} : {len(blanks)} cases, {len(cases)} décrites')
        for b, c in zip(blanks, cases):
            if b['expectedAnswer'] != c.att:
                raise SystemExit(f'{id8} v{vi} : attendu {b["expectedAnswer"]!r} ≠ {c.att!r}')
            errs = [{'answer': garde(e.g, e.rep, c.att), 'message': e.message, 'label': e.label}
                    for e in c.erreurs]
            for x in errs:
                if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                    raise SystemExit(f'{id8} : erreur trop longue ({x["label"]})')
            b['expectedErrors'] = errs
        temoins = verifier(id8, vi, cases, tirages())
        nouvelles += specs(vi, cases, temoins, base)
    anciennes = [sp for sp in m.get('testSpecs', []) if not sp['description'].startswith(PREFIXE)]
    m['testSpecs'] = anciennes + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(id8, len(nouvelles), 'specs ajoutées')


# =====================================================================================================
# 994437aa — Notations Ā et E \ A (v0 ; v1 est un choix)
# =====================================================================================================

A_DE = {0: {2, 4, 6}, 1: {3, 6}, 2: {5, 6}, 3: {2, 3, 5}, 4: {1, 2}}
BORD = {2: {1, 2, 3}, 3: {4, 6}, 4: {4, 5, 6}}   # Ā privé de 4 (≥ 5), de 1 (premier), de 3 (< 3)
OMEGA = {1, 2, 3, 4, 5, 6}
ATT_994 = ('{{if:t==0|\\{1;3;5\\}|{{if:t==1|\\{1;2;4;5\\}|{{if:t==2|\\{1;2;3;4\\}|{{if:t==3|'
           '\\{1;4;6\\}|\\{3;4;5;6\\}}}}}}}}}')


def si_t(valeurs):
    """{{if:t==0|…|{{if:t==1|…}}}} à partir d'un dict t → ensemble (5 valeurs)"""
    out = ens(valeurs[4])
    for t in (3, 2, 1, 0):
        out = '{{if:t==' + str(t) + '|' + ens(valeurs[t]) + '|' + out + '}}'
    return out


def comp(s):
    return OMEGA - s


ajouter('994437aa', 0, [Case(ATT_994, lambda v: frozenset(comp(A_DE[v['t']])), [
    E(si_t(A_DE), None, lambda v: frozenset(A_DE[v['t']]),
      None, "Tu as écrit $A$ lui-même : $\\overline{A}$ contient les issues qui ne réalisent pas $A$.",
      'A recopié'),
    E(ens(OMEGA), None, lambda v: frozenset(OMEGA), None,
      "Tu as écrit tout l'univers : retire les issues qui réalisent $A$.", 'Univers entier'),
    E(si_t({t: BORD.get(t, comp(A_DE[t])) for t in range(5)}), 't*(t-1)',
      lambda v: frozenset(BORD.get(v['t'], comp(A_DE[v['t']]))), lambda v: v['t'] * (v['t'] - 1),
      "Il manque une issue : vérifie chaque face, celles du bord comprises ($1$ n'est pas premier ;"
      " « supérieur ou égal » comprend la borne ; « strictement inférieur » ne la comprend pas).",
      'Issue du bord oubliée')],
    ecrit=ens)], lambda: ({'t': t} for t in range(5)), ['t'])

# =====================================================================================================
# 5676627b — Complémentaire d'un ensemble fini (v0, v1, v2)
# =====================================================================================================

M_RECOPIE = "Tu as recopié l'ensemble : son complémentaire contient les éléments de $E$ qui n'y sont pas."
M_AUTRE = "Tu as pris le complémentaire de l'autre ensemble : relis de quel ensemble on parle."
M_B = ("Tu as écrit l'autre ensemble : le complémentaire n'est pas « l'autre partie », ce sont les"
       " éléments de $E$ qui ne sont pas dans l'ensemble.")


def w_tirages(n, k):
    for ks in product(range(1, k + 1), repeat=n):
        w1s = range(1, k + 1)
        for w1 in w1s:
            v = {'w1': w1}
            for j, kk in enumerate(ks, start=1):
                v[f'k{j}'] = kk
                v[f'w{j + 1}'] = v[f'w{j}'] + kk
            yield v


def W(v, idx):
    return frozenset(v[f'w{j}'] for j in idx)


# v0 : E = w1..w9, A = {1,3,4,7,8}, B = {2,3,6,8}, Ā = {2,5,6,9}
ajouter('5676627b', 0, [Case('\\{ {{w2}};{{w5}};{{w6}};{{w9}} \\}', lambda v: W(v, [2, 5, 6, 9]), [
    E(ens_t(['w1', 'w3', 'w4', 'w7', 'w8']), None, lambda v: W(v, [1, 3, 4, 7, 8]), None, M_RECOPIE,
      'A recopié'),
    E(ens_t(['w1', 'w4', 'w5', 'w7', 'w9']), None, lambda v: W(v, [1, 4, 5, 7, 9]), None, M_AUTRE,
      'Complémentaire de B'),
    E(ens_t(['w2', 'w3', 'w6', 'w8']), None, lambda v: W(v, [2, 3, 6, 8]), None, M_B, 'B au lieu de Ā')],
    ecrit=ens)], lambda: w_tirages(8, 3), ['w1'] + [f'k{j}' for j in range(1, 9)])


# v1 : diviseurs ; A = div(pq) = {1,p,q,pq}, B = div(pr) = {1,p,r,pr}, Ā = {r,pr,qr,pqr}
def div_tirages():
    for p, s, t, f in product((2, 3), (3, 5), (5, 7), (0, 1)):
        if p < s < t < p * s:
            yield {'p': p, 's': s, 't': t, 'f': f, 'q': f * s + (1 - f) * t, 'r': f * t + (1 - f) * s}


ajouter('5676627b', 1, [Case('\\{ {{r}};{{eval:p*r}};{{eval:q*r}};{{eval:p*q*r}} \\}',
                             lambda v: frozenset({v['r'], v['p'] * v['r'], v['q'] * v['r'],
                                                  v['p'] * v['q'] * v['r']}), [
    E('\\{ 1;{{p}};{{q}};{{eval:p*q}} \\}', None,
      lambda v: frozenset({1, v['p'], v['q'], v['p'] * v['q']}), None, M_RECOPIE, 'A recopié'),
    E('\\{ {{q}};{{eval:p*q}};{{eval:q*r}};{{eval:p*q*r}} \\}', None,
      lambda v: frozenset({v['q'], v['p'] * v['q'], v['q'] * v['r'], v['p'] * v['q'] * v['r']}), None,
      M_AUTRE, 'Complémentaire de B'),
    E('\\{ 1;{{p}};{{r}};{{eval:p*r}} \\}', None,
      lambda v: frozenset({1, v['p'], v['r'], v['p'] * v['r']}), None, M_B, 'B au lieu de Ā')],
    ecrit=ens)], div_tirages, ['p', 's', 't', 'f'])

# v2 : E = w1..w8, A = {2,4,5,7}, B = {1,4,6,7}, B̄ = {2,3,5,8}
ajouter('5676627b', 2, [Case('\\{ {{w2}};{{w3}};{{w5}};{{w8}} \\}', lambda v: W(v, [2, 3, 5, 8]), [
    E(ens_t(['w1', 'w4', 'w6', 'w7']), None, lambda v: W(v, [1, 4, 6, 7]), None, M_RECOPIE,
      'B recopié'),
    E(ens_t(['w1', 'w3', 'w6', 'w8']), None, lambda v: W(v, [1, 3, 6, 8]), None, M_AUTRE,
      'Complémentaire de A'),
    E(ens_t(['w2', 'w4', 'w5', 'w7']), None, lambda v: W(v, [2, 4, 5, 7]), None,
      M_B.replace("l'ensemble.", "l'ensemble $B$."), 'A au lieu de B̄')],
    ecrit=ens)], lambda: w_tirages(7, 4), ['w1'] + [f'k{j}' for j in range(1, 8)])


# =====================================================================================================
# 776c4918 — A privé de B
# =====================================================================================================

def pq_tirages():
    for p, h in product(range(1, 6), range(1, 4)):
        q = p + h
        r = q + h
        s = r + h
        u = s + h + 1
        yield {'p': p, 'h': h, 'q': q, 'r': r, 's': s, 'u': u, 'v': u + h}


def S(v, noms):
    return frozenset(v[n] for n in noms)


M_INTER = "Tu as gardé les éléments communs : c'est $A\\cap B$. On garde ceux de $A$ qui ne sont PAS dans $B$."
M_INTER_B = "Tu as gardé les éléments communs : c'est $A\\cap B$. On garde ceux de $B$ qui ne sont PAS dans $A$."
ajouter('776c4918', 0, [Case('\\{ {{p}};{{q}} \\}', lambda v: S(v, 'pq'), [
    E(ens_t('rs'), None, lambda v: S(v, 'rs'), None, M_INTER, 'Intersection'),
    E(ens_t('uv'), None, lambda v: S(v, 'uv'), None,
      "Tu as calculé $B\\setminus A$ : $A\\setminus B$ part de $A$ et en retire les éléments de $B$.",
      'B privé de A'),
    E(ens_t('pqrs'), None, lambda v: S(v, 'pqrs'), None,
      "Tu as recopié $A$ : il faut en retirer les éléments qui sont aussi dans $B$.", 'A entier')],
    ecrit=ens)], pq_tirages, ['p', 'h'])
ajouter('776c4918', 1, [Case('\\{ {{u}};{{v}} \\}', lambda v: S(v, 'uv'), [
    E(ens_t('rs'), None, lambda v: S(v, 'rs'), None, M_INTER_B, 'Intersection'),
    E(ens_t('pq'), None, lambda v: S(v, 'pq'), None,
      "Tu as calculé $A\\setminus B$ : $B\\setminus A$ part de $B$ et en retire les éléments de $A$.",
      'A privé de B'),
    E(ens_t('rsuv'), None, lambda v: S(v, 'rsuv'), None,
      "Tu as recopié $B$ : il faut en retirer les éléments qui sont aussi dans $A$.", 'B entier')],
    ecrit=ens)], pq_tirages, ['p', 'h'])
ajouter('776c4918', 2, [Case('\\varnothing', lambda v: frozenset(), [
    E(ens_t('rs'), None, lambda v: S(v, 'rs'), None,
      "Tu as recopié $A$ : tous ses éléments sont aussi dans $B$, il n'en reste aucun.", 'A entier'),
    E(ens_t('pu'), None, lambda v: S(v, 'pu'), None,
      "Tu as calculé $B\\setminus A$ : $A\\setminus B$ part de $A$ et en retire les éléments de $B$.",
      'B privé de A'),
    E(ens_t('prsu'), None, lambda v: S(v, 'prsu'), None,
      "Tu as écrit $B$ : $A\\setminus B$ garde les éléments de $A$ qui ne sont pas dans $B$.",
      'B entier')],
    ecrit=ens)], pq_tirages, ['p', 'h'])


# =====================================================================================================
# 0a1ff14f — Cardinal d'une réunion
# =====================================================================================================

def card_tirages(avec_z=True):
    for c, ga, gb in product(range(2, 9), range(3, 13), range(2, 11)):
        for z in (range(1, 7) if avec_z else [0]):
            a, b = c + ga, c + gb
            yield {'c': c, 'ga': ga, 'gb': gb, 'z': z, 'a': a, 'b': b, 'n': a + b - c + z}


M_DEUX_FOIS = ("Tu as additionné les deux effectifs : les élèves qui font les deux sont comptés deux fois."
               " Retire-les une fois.")
ajouter('0a1ff14f', 0, [
    Case('{{eval:a+b-c}}', lambda v: v['a'] + v['b'] - v['c'], [
        E('{{eval:a+b}}', None, lambda v: v['a'] + v['b'], None, M_DEUX_FOIS, 'Intersection comptée deux fois'),
        E('{{eval:a+b-2*c}}', None, lambda v: v['a'] + v['b'] - 2 * v['c'], None,
          "Tu as retiré deux fois les élèves qui font les deux : ils ont été comptés deux fois, on ne les"
          " retire qu'une fois.", 'Intersection retirée deux fois'),
        E('{{c}}', '(ga+gb-c)', lambda v: v['c'], lambda v: v['ga'] + v['gb'] - v['c'],
          "Tu as compté les élèves qui font les deux activités : « au moins une » compte aussi ceux qui"
          " n'en font qu'une.", 'Les deux au lieu d\'au moins une')]),
    Case('{{z}}', lambda v: v['z'], [
        E('{{eval:n-a-b}}', None, lambda v: v['n'] - v['a'] - v['b'], None,
          "Tu as retiré les deux effectifs : les élèves qui font les deux ont été retirés deux fois."
          " Pars du nombre d'élèves qui pratiquent au moins une activité.", 'Intersection retirée deux fois'),
        E('{{eval:n-c}}', None, lambda v: v['n'] - v['c'], None,
          "Tu as retiré seulement les élèves qui font les deux : retire tous ceux qui pratiquent au moins"
          " une activité.", 'Seule l\'intersection retirée'),
        E('{{eval:a+b-c}}', '(z-c)', lambda v: v['a'] + v['b'] - v['c'], lambda v: v['z'] - v['c'],
          "C'est le nombre d'élèves qui pratiquent au moins une activité : ceux qui n'en pratiquent aucune"
          " sont les autres élèves de la classe.", 'Au moins une au lieu d\'aucune')])],
    card_tirages, ['c', 'z', 'ga', 'gb'])


def cas_inter(union):
    """Card(A ∩ B) = a + b − Card(A ∪ B) ; erreurs Card(A ∪ B) − a, − b, a + b (gardées)"""
    return [Case('{{c}}', lambda v: v['c'], [
        E('{{gb}}', '(gb-c)', lambda v: v['gb'], lambda v: v['gb'] - v['c'],
          "Tu as calculé " + union + " moins $\\mathrm{Card}(A)$ : c'est le nombre d'éléments de $B$ qui"
          " ne sont pas dans $A$.", 'Réunion moins A'),
        E('{{ga}}', '(ga-c)*(ga-gb)', lambda v: v['ga'], lambda v: (v['ga'] - v['c']) * (v['ga'] - v['gb']),
          "Tu as calculé " + union + " moins $\\mathrm{Card}(B)$ : c'est le nombre d'éléments de $A$ qui"
          " ne sont pas dans $B$.", 'Réunion moins B'),
        E('{{eval:a+b}}', None, lambda v: v['a'] + v['b'], None,
          "Tu as additionné les deux cardinaux : retire ensuite " + union + ", car les éléments communs y"
          " sont comptés une seule fois.", 'Somme des cardinaux')])]


ajouter('0a1ff14f', 1, cas_inter("le nombre d'élèves qui apprennent au moins une langue"), card_tirages,
        ['c', 'z', 'ga', 'gb'])
ajouter('0a1ff14f', 2, cas_inter("$\\mathrm{Card}(A\\cup B)$"), lambda: card_tirages(False),
        ['c', 'ga', 'gb'])


# =====================================================================================================
# cf548ea1 — Tableau croisé : intersection et probabilité d'un événement
# =====================================================================================================

def abcd_tirages(cond):
    for a, b, c, d in product(range(4, 61), repeat=4):
        v = {'a': a, 'b': b, 'c': c, 'd': d, 'N': a + b + c + d}
        if cond(v):
            yield v


def F(x, y):
    return Fr(x, y)


M_COND = ("Tu as divisé par l'effectif d'une ligne ou d'une colonne : c'est une probabilité"
          " conditionnelle. Pour une intersection, on divise par l'effectif total.")
ajouter('cf548ea1', 0, [
    Case('{{eval:a/(a+b+c+d)}}', lambda v: F(v['a'], v['N']), [
        E('{{eval:a/(a+b)}}', None, lambda v: F(v['a'], v['a'] + v['b']), None, M_COND,
          'Divisé par la ligne A'),
        E('{{eval:a/(a+c)}}', '(b-c)', lambda v: F(v['a'], v['a'] + v['c']), lambda v: v['b'] - v['c'],
          M_COND, 'Divisé par la colonne B'),
        E('{{a}}', None, lambda v: Fr(v['a']), None,
          "C'est l'effectif de la case : une probabilité s'obtient en le divisant par l'effectif total.",
          'Effectif sans division')]),
    Case('{{eval:(a+b)/(a+b+c+d)}}', lambda v: F(v['a'] + v['b'], v['N']), [
        E('{{eval:a/(a+b+c+d)}}', None, lambda v: F(v['a'], v['N']), None,
          "Tu as pris la seule case $A\\cap B$ : $A$ compte toute la ligne, $B$ et $\\overline{B}$.",
          'Une seule case'),
        E('{{eval:a+b}}', None, lambda v: Fr(v['a'] + v['b']), None,
          "C'est l'effectif de $A$ : divise-le par l'effectif total.", 'Effectif sans division'),
        E('{{eval:(a+b)/(c+d)}}', None, lambda v: F(v['a'] + v['b'], v['c'] + v['d']), None,
          "Tu as divisé par l'effectif de $\\overline{A}$ : on divise par l'effectif total.",
          'Divisé par le contraire')])],
    lambda: abcd_tirages(lambda v: gcd(v['a'], v['N']) > 1 and gcd(v['a'] + v['b'], v['N']) > 1),
    ['a', 'b', 'c', 'd'])

ajouter('cf548ea1', 1, [
    Case('{{eval:c/(a+b+c+d)}}', lambda v: F(v['c'], v['N']), [
        E('{{eval:c/(c+d)}}', None, lambda v: F(v['c'], v['c'] + v['d']), None, M_COND,
          'Divisé par la ligne contraire de A'),
        E('{{eval:c/(a+c)}}', '(a-d)', lambda v: F(v['c'], v['a'] + v['c']), lambda v: v['a'] - v['d'],
          M_COND, 'Divisé par la colonne B'),
        E('{{c}}', None, lambda v: Fr(v['c']), None,
          "C'est l'effectif de la case : une probabilité s'obtient en le divisant par l'effectif total.",
          'Effectif sans division')]),
    Case('{{eval:(a+c)/(a+b+c+d)}}', lambda v: F(v['a'] + v['c'], v['N']), [
        E('{{eval:c/(a+b+c+d)}}', None, lambda v: F(v['c'], v['N']), None,
          "Tu as pris la seule case $\\overline{A}\\cap B$ : $B$ compte toute la colonne, $A$ et"
          " $\\overline{A}$.", 'Une seule case'),
        E('{{eval:a+c}}', None, lambda v: Fr(v['a'] + v['c']), None,
          "C'est l'effectif de $B$ : divise-le par l'effectif total.", 'Effectif sans division'),
        E('{{eval:(a+c)/(b+d)}}', None, lambda v: F(v['a'] + v['c'], v['b'] + v['d']), None,
          "Tu as divisé par l'effectif de $\\overline{B}$ : on divise par l'effectif total.",
          'Divisé par le contraire')])],
    lambda: abcd_tirages(lambda v: gcd(v['c'], v['N']) > 1 and gcd(v['a'] + v['c'], v['N']) > 1),
    ['a', 'b', 'c', 'd'])


# =====================================================================================================
# 23ceafb0 — Construire un tableau croisé d'effectifs
# =====================================================================================================

def club_tirages():
    for a, b, r, s in product(range(4, 9), range(4, 9), range(2, 13), range(2, 13)):
        p, q = 5 * r, 5 * s
        if p == q:
            continue
        tf, tg = 20 * a, 20 * b
        fc, gc = Fr(tf * p, 100), Fr(tg * q, 100)
        yield {'a': a, 'b': b, 'r': r, 's': s, 'tf': tf, 'tg': tg, 'nt': tf + tg, 'p': p, 'q': q,
               'fc': fc, 'gc': gc, 'tc': fc + gc}


ajouter('23ceafb0', 0, [
    Case('{{fc}}', lambda v: v['fc'], [
        E('{{eval:nt*p/100}}', None, lambda v: Fr(v['nt'] * v['p'], 100), None,
          "Tu as appliqué le pourcentage à tous les élèves : il porte sur les filles seulement.",
          'Pourcentage pris sur l\'effectif total'),
        E('{{p}}', '(p-fc)', lambda v: Fr(v['p']), lambda v: v['p'] - v['fc'],
          "Tu as recopié le pourcentage : on cherche un nombre de filles.", 'Pourcentage recopié'),
        E('{{tf}}', '(100*tf-nt*p)', lambda v: Fr(v['tf']), lambda v: 100 * v['tf'] - v['nt'] * v['p'],
          "C'est le nombre de filles : prends-en le pourcentage de celles qui sont en club.",
          'Effectif de la ligne')]),
    Case('{{gc}}', lambda v: v['gc'], [
        E('{{eval:nt*q/100}}', None, lambda v: Fr(v['nt'] * v['q'], 100), None,
          "Tu as appliqué le pourcentage à tous les élèves : il porte sur les garçons seulement.",
          'Pourcentage pris sur l\'effectif total'),
        E('{{q}}', '(q-gc)*(q-nt*q/100)', lambda v: Fr(v['q']),
          lambda v: (v['q'] - v['gc']) * (v['q'] - Fr(v['nt'] * v['q'], 100)),
          "Tu as recopié le pourcentage : on cherche un nombre de garçons.", 'Pourcentage recopié'),
        E('{{tg}}', '(100*tg-nt*q)', lambda v: Fr(v['tg']), lambda v: 100 * v['tg'] - v['nt'] * v['q'],
          "C'est le nombre de garçons : prends-en le pourcentage de ceux qui sont en club.",
          'Effectif de la ligne')]),
    Case('{{tc}}', lambda v: v['tc'], [
        E('{{eval:(p+q)*nt/100}}', None, lambda v: Fr((v['p'] + v['q']) * v['nt'], 100), None,
          "Tu as additionné les deux pourcentages : ils portent sur deux groupes différents. Ajoute les"
          " filles en club et les garçons en club.", 'Pourcentages additionnés'),
        E('{{eval:(p+q)*nt/200}}', '(a-b)',
          lambda v: Fr((v['p'] + v['q']) * v['nt'], 200), lambda v: v['a'] - v['b'],
          "Tu as pris la moyenne des deux pourcentages : elle ne vaut que si filles et garçons sont aussi"
          " nombreux. Ajoute les filles en club et les garçons en club.", 'Moyenne des pourcentages'),
        E('{{fc}}', '(100*fc-(p+q)*nt)*(200*fc-(p+q)*nt)', lambda v: v['fc'],
          lambda v: (100 * v['fc'] - (v['p'] + v['q']) * v['nt']) * (200 * v['fc'] - (v['p'] + v['q']) * v['nt']),
          "Tu n'as compté que les filles en club : ajoute les garçons en club.", 'Garçons oubliés')]),
    Case('{{eval:(tc)/(nt)}}', lambda v: v['tc'] / v['nt'], [
        E('{{tc}}', None, lambda v: v['tc'], None,
          "C'est le nombre d'élèves en club : la probabilité s'obtient en le divisant par l'effectif"
          " total.", 'Effectif sans division'),
        E('{{eval:fc/nt}}', None, lambda v: v['fc'] / v['nt'], None,
          "Tu n'as compté que les filles en club : un élève choisi au hasard peut aussi être un garçon.",
          'Filles seules'),
        E('{{eval:(p+q)/200}}', '(a-b)*(200*fc-(p+q)*nt)', lambda v: Fr(v['p'] + v['q'], 200),
          lambda v: (v['a'] - v['b']) * (200 * v['fc'] - (v['p'] + v['q']) * v['nt']),
          "Tu as pris la moyenne des deux pourcentages : filles et garçons ne sont pas aussi nombreux."
          " Divise le nombre d'élèves en club par l'effectif total.", 'Moyenne des pourcentages')])],
    club_tirages, ['a', 'b', 'r', 's'])


# =====================================================================================================
# d7507e78 — Probabilité conditionnelle sur un arbre (v0, v1 ; v2 a déjà ses erreurs)
# =====================================================================================================

def arbre_tirages(cond):
    for a, b, c in product(range(2, 9), range(1, 10), range(1, 10)):
        v = {'a': a, 'b': b, 'c': c, 'na': 10 - a, 'nb': 10 - b, 'nc': 10 - c, 'ab': a * b}
        if cond(v):
            yield v


ajouter('d7507e78', 0, [Case('{{eval:(c)/10}}', lambda v: Fr(v['c'], 10), [
    E('{{eval:b/10}}', None, lambda v: Fr(v['b'], 10), None,
      "Tu as lu la branche qui part de $A$ : sachant $\\overline{A}$, on lit la branche qui part de"
      " $\\overline{A}$ vers $B$.", 'Branche de A'),
    E('{{eval:na/10}}', '(na-b)', lambda v: Fr(v['na'], 10), lambda v: v['na'] - v['b'],
      "C'est la probabilité de $\\overline{A}$, au premier niveau : on cherche la branche du second"
      " niveau qui va de $\\overline{A}$ vers $B$.", 'Probabilité de la condition'),
    E('{{eval:nc/10}}', '(nc-c)*(nc-b)*(nc-na)', lambda v: Fr(v['nc'], 10),
      lambda v: (v['nc'] - v['c']) * (v['nc'] - v['b']) * (v['nc'] - v['na']),
      "Tu as lu la branche vers $\\overline{B}$ : on cherche celle qui va vers $B$.", 'Branche de B̄')])],
    lambda: arbre_tirages(lambda v: v['b'] != v['c'] and v['c'] != v['na']), ['a', 'b', 'c'])

ajouter('d7507e78', 1, [Case('{{eval:(b)/10}}', lambda v: Fr(v['b'], 10), [
    E('{{eval:ab*a/1000}}', None, lambda v: Fr(v['ab'] * v['a'], 1000), None,
      "Tu as multiplié $P(A\\cap B)$ par la probabilité de $A$ : comme"
      " $P(A\\cap B)=P(A)\\times P_A(B)$, on divise par la probabilité de $A$.", 'Multiplié au lieu de divisé'),
    E('{{eval:ab/100}}', None, lambda v: Fr(v['ab'], 100), None,
      "Tu as recopié $P(A\\cap B)$ : c'est la probabilité du chemin, pas celle de la branche. Divise-la"
      " par la probabilité de $A$.", 'Intersection recopiée'),
    E('{{eval:ab/(10*na)}}', '(a-5)', lambda v: Fr(v['ab'], 10 * v['na']), lambda v: v['a'] - 5,
      "Tu as divisé par $P(\\overline{A})$ : le chemin $A\\cap B$ passe par $A$, on divise par la probabilité de"
      " $A$.", 'Divisé par la probabilité du contraire')])],
    lambda: arbre_tirages(lambda v: v['b'] != v['a']), ['a', 'b', 'c'])


# =====================================================================================================
# b28f4a68 — Construire un arbre pondéré (6 cases)
# =====================================================================================================

def club_arbre():
    for a, b, c in product(range(2, 9), range(1, 10), range(1, 10)):
        if b != c:
            yield {'a': a, 'b': b, 'c': c, 'ga': 10 - a, 'nb': 10 - b, 'nc': 10 - c}


def non_converti(x):
    return E('{{eval:10*' + x + '}}', None, lambda v: Fr(10 * v[x]), None,
             "Tu as écrit le pourcentage : sur une branche, on écrit une probabilité, entre $0$ et $1$"
             " ($30\\,\\%$ s'écrit $0{,}3$).", 'Pourcentage non converti')


def chemin(x, y):
    return E('{{eval:' + x + '*' + y + '/100}}', None, lambda v: Fr(v[x] * v[y], 100), None,
             "Tu as calculé la probabilité du chemin : sur la branche du second niveau, on écrit la"
             " probabilité conditionnelle, sans multiplier.", 'Probabilité du chemin')


def dixieme(x):
    return lambda v: Fr(v[x], 10)


def autre(x, garde_juge, garde_py, message, label):
    return E('{{eval:' + x + '/10}}', garde_juge, dixieme(x), garde_py, message, label)


M_NOEUD = ("Tu as recopié l'autre branche du même nœud : les branches d'un nœud ont pour somme $1$,"
           " celle-ci vaut $1$ moins l'autre.")
ajouter('b28f4a68', 0, [
    Case('{{eval:(a)/10}}', dixieme('a'), [
        non_converti('a'),
        autre('ga', '(ga-a)', lambda v: v['ga'] - v['a'],
              "Tu as écrit la part des garçons : la branche $F$ porte la probabilité de choisir une fille.",
              'Filles et garçons échangés'),
        E('{{eval:a/100}}', None, lambda v: Fr(v['a'], 100), None,
          "Tu as divisé deux fois par $10$ : $30\\,\\%$ s'écrit $0{,}3$, pas $0{,}03$.", 'Trop divisé')]),
    Case('{{eval:(ga)/10}}', dixieme('ga'), [
        non_converti('ga'),
        autre('a', '(a-ga)', lambda v: v['a'] - v['ga'], M_NOEUD, 'Complément oublié'),
        E('{{eval:ga/100}}', None, lambda v: Fr(v['ga'], 100), None,
          "Tu as divisé deux fois par $10$ : $30\\,\\%$ s'écrit $0{,}3$, pas $0{,}03$.", 'Trop divisé')]),
    Case('{{eval:(b)/10}}', dixieme('b'), [
        non_converti('b'), chemin('a', 'b'),
        autre('c', '(10*c-a*b)', lambda v: 10 * v['c'] - v['a'] * v['b'],
              "Tu as pris le pourcentage des garçons : la branche part de $F$, on lit celui des filles.",
              'Branche des garçons')]),
    Case('{{eval:(nb)/10}}', dixieme('nb'), [
        non_converti('nb'), chemin('a', 'nb'),
        autre('b', '(b-nb)', lambda v: v['b'] - v['nb'], M_NOEUD, 'Complément oublié')]),
    Case('{{eval:(c)/10}}', dixieme('c'), [
        non_converti('c'), chemin('ga', 'c'),
        autre('b', '(10*b-ga*c)', lambda v: 10 * v['b'] - v['ga'] * v['c'],
              "Tu as pris le pourcentage des filles : la branche part de $G$, on lit celui des garçons.",
              'Branche des filles')]),
    Case('{{eval:(nc)/10}}', dixieme('nc'), [
        non_converti('nc'), chemin('ga', 'nc'),
        autre('c', '(c-nc)', lambda v: v['c'] - v['nc'], M_NOEUD, 'Complément oublié')])],
    club_arbre, ['a', 'b', 'c'])


# =====================================================================================================
# 38fe4cd5 — Arbre de deux épreuves indépendantes
# =====================================================================================================

def urne_tirages():
    for n, r in product((5, 7), range(2, 6)):
        if n - r >= 2:
            yield {'n': n, 'r': r, 'bl': n - r}


for vi, (x, y) in enumerate((('r', 'bl'), ('bl', 'r'))):
    ajouter('38fe4cd5', vi, [Case('{{eval:(' + x + ')/(2*(n))}}', lambda v, x=x: Fr(v[x], 2 * v['n']), [
        E('{{eval:1/2+' + x + '/n}}', None, lambda v, x=x: Fr(1, 2) + Fr(v[x], v['n']), None,
          "Tu as additionné les probabilités des deux branches : la probabilité d'un chemin est leur"
          " produit.", 'Branches additionnées'),
        E('{{eval:' + x + '/n}}', None, lambda v, x=x: Fr(v[x], v['n']), None,
          "Tu n'as pris que la branche de la boule : le chemin passe aussi par la pièce, multiplie par"
          " $\\dfrac{1}{2}$.", 'Une seule branche'),
        E('{{eval:' + y + '/(2*n)}}', None, lambda v, y=y: Fr(v[y], 2 * v['n']), None,
          "Tu as suivi le chemin de l'autre couleur : relis la couleur demandée.", 'Autre couleur')])],
        urne_tirages, ['n', 'r'])


SEUL = sys.argv[2:]
for id8, variations in LOT.items():
    if SEUL and id8 not in SEUL:
        continue
    ecrire(id8, variations)
