"""Ajoute les erreurs prévues (et leurs specs) aux 11 modèles publiés de 5e repris dans les séries du chapitre
de statistiques et probabilités de 5e. Chantier series-5e-statistiques, tableau « Erreurs prévues des 11 publiés
de 5e » du journal ; phase 0 du lot validée par David le 2026-12-21.

Source : l'instantané de prod `scripts/questions/5e-series-statistiques-publies/` (export du 2026-12-21) ;
sortie : `scripts/questions/5e-series-statistiques-erreurs/`, lot `statistiques-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas et les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message, sous les variables de la première spec de la variation).

Une erreur prévue est reconnue par sa VALEUR (expected-errors.ts). Chaque erreur est une liste de candidats
(valeur, message) : le premier qui, sur un tirage, ne vaut ni la bonne réponse, ni une erreur déjà écrite de la
case (ni 0 ou moins pour un compte), est retenu ; le générateur écrit les gardes `{{if}}` qu'il faut, et rien
de plus (une garde qui ne sert sur aucun tirage n'est pas écrite). Les conditions ne portent que sur des
variables tirées (pas de `{{if}}` dans une condition, pas de `||` : un produit `(x-y)*(x-z)!=0`).

Tirages parcourus : tous (plages et conditions du modèle), sauf trois modèles où l'on parcourt, par
construction, toutes les valeurs que peuvent prendre les variables dont dépendent les erreurs :
273050b8 (n de 2 à l'effectif total), d85ade81 (toutes les compositions de 16 ou 15 en quatre effectifs ≥ 1),
06c07f43 (v0 : les trois valeurs autour de l'année demandée ; v1 : la valeur de l'année demandée).
Puis chaque réponse et chaque message écrits sont relus par un évaluateur indépendant des gabarits, sur tous ces
tirages.

Usage : python3 docs/wip/questions/series-5e-statistiques-erreurs.py
"""
import copy
import itertools
import json
import os
import re
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-statistiques-publies'
SORTIE = 'scripts/questions/5e-series-statistiques-erreurs'

R = lambda a, b: list(range(a, b + 1))
FUNCS = {'min': min, 'max': max, 'abs': abs, '__builtins__': {}}
_CODE = {}


def ev(expr, env):
    """eval d'une expression des modèles, compilée une fois."""
    if expr not in _CODE:
        _CODE[expr] = compile(expr.replace('&&', ' and '), '<expr>', 'eval')
    return eval(_CODE[expr], FUNCS, env)


# ---------------------------------------------------------------------------------------------
# Candidats et arbres de gardes
# ---------------------------------------------------------------------------------------------

class C:
    """Candidat : valeur num/den (expressions en variables tirées), forme écrite, message, validité."""

    def __init__(self, kind, num, msg, den='1', valid=None, positive=False):
        self.kind, self.num, self.den, self.msg, self.valid, self.positive = kind, num, den, msg, valid, positive

    def val(self, env):
        return Fr(ev(self.num, env)) / Fr(ev(self.den, env))

    def ok(self, env):
        if self.valid and not ev(self.valid, env):
            return False
        return not (self.positive and self.val(env) <= 0)

    def tpl(self):
        def part(x):
            if re.fullmatch(r'\d+', x):
                return x
            if re.fullmatch(r'[a-zA-Z]\w*', x):
                return '{{' + x + '}}'
            return '{{eval:' + x + '}}'

        def par(x):
            return x if re.fullmatch(r'\w+', x) else '(' + x + ')'
        if self.kind == 'int':
            return part(self.num)
        if self.kind == 'dec':
            return '{{eval:' + par(self.num) + ('' if self.den == '1' else '/' + par(self.den)) + ';d}}'
        return r'\dfrac{' + part(self.num) + '}{' + part(self.den) + '}'


def I(num, msg, **kw):
    return C('int', num, msg, **kw)


def D(num, den, msg, **kw):
    return C('dec', num, msg, den=den, **kw)


def Q(num, den, msg, **kw):
    return C('frac', num, msg, den=den, **kw)


class If:
    def __init__(self, cond, oui, non):
        self.cond, self.oui, self.non = cond, oui, non


def evalcond(cond, env):
    return bool(ev(cond, env))


def leaf_of(tree, env):
    while isinstance(tree, If):
        tree = tree.oui if evalcond(tree.cond, env) else tree.non
    return tree


def _par(x):
    return x if re.fullmatch(r'[\w.]+', x) else '(' + x + ')'


def diff(a, b):
    """Expression nulle si et seulement si a et b ont la même valeur (produit en croix)."""
    def m(x, y):
        if y == '1':
            return x
        if x == '1':
            return y
        return _par(x) + '*' + _par(y)
    gauche, droite = m(a.num, b.den), m(b.num, a.den)
    return gauche + '-' + _par(droite)


def feuilles(tree, ts):
    """Feuilles d'un arbre atteintes sur au moins un des tirages."""
    vues = []
    for t in ts:
        f = leaf_of(tree, t)
        if all(f is not g for g in vues):
            vues.append(f)
    return vues


def build(cands, forbidden, ts):
    """Arbre d'une erreur : premier candidat valide et distinct des valeurs interdites, tirage par tirage.

    Garde prudente : le candidat est écarté dès qu'il vaut une des valeurs que peut prendre, sur ces tirages,
    une erreur déjà écrite (toutes ses feuilles atteintes), ce qui garde les conditions courtes."""
    if not ts:
        return None
    assert cands, ('aucun candidat ne convient', ts[:3])
    c, reste = cands[0], cands[1:]
    interdites = [f for tree in forbidden for f in feuilles(tree, ts)]
    facteurs = []
    for f in interdites:
        if any(c.val(t) == f.val(t) for t in ts):
            d = diff(c, f)
            if d not in facteurs:
                facteurs.append(d)
    morceaux = []
    if c.valid and any(not ev(c.valid, t) for t in ts):
        morceaux.append(c.valid)
    if c.positive and any(c.val(t) <= 0 for t in ts):
        morceaux.append(_par(c.num) + '>0')
    if facteurs:
        morceaux.append('*'.join('(' + x + ')' for x in facteurs) + '!=0')
    if not morceaux:
        return c
    cond = ' && '.join(morceaux)
    masque = [evalcond(cond, t) for t in ts]
    for t, b in zip(ts, masque):
        if b:
            assert c.ok(t) and all(c.val(t) != leaf_of(f, t).val(t) for f in forbidden), (cond, t)
    if all(masque):
        return c
    if not any(masque):
        return build(reste, forbidden, ts)
    return If(cond, c, build(reste, forbidden, [t for t, b in zip(ts, masque) if not b]))


def les_feuilles(tree):
    return [tree] if not isinstance(tree, If) else les_feuilles(tree.oui) + les_feuilles(tree.non)


def render(tree, what):
    if what == 'msg':
        msgs = {f.msg for f in les_feuilles(tree)}
        if len(msgs) == 1:
            return msgs.pop()
    if isinstance(tree, If):
        return '{{if:' + tree.cond + '|' + render(tree.oui, what) + '|' + render(tree.non, what) + '}}'
    return tree.tpl() if what == 'answer' else tree.msg


def dispatch(var, branches):
    """branches : [(valeur, arbre)] → If(var==v1, …, dernier)."""
    (v, t), reste = branches[0], branches[1:]
    if not reste:
        return t
    return If(var + '==' + str(v), t, dispatch(var, reste))


class Par:
    """Erreur aiguillée sur la valeur de `var` : `fab(v)` donne les candidats de la branche."""

    def __init__(self, var, valeurs, fab):
        self.var, self.valeurs, self.fab = var, valeurs, fab


def IND(j, kmin, kmax, var='k'):
    """1 si var = j, 0 sinon (var entier de kmin à kmax)."""
    if j == kmin:
        return 'max(0,%d-%s)' % (kmin + 1, var)
    if j == kmax:
        return 'max(0,%s-%d)' % (var, kmax - 1)
    return 'max(0,1-abs(%s-%d))' % (var, j)


def SEL(choix, kmin, kmax, var='k'):
    """Valeur choisie selon var : choix = {j: expression}."""
    groupes = {}
    for j, x in choix.items():
        groupes.setdefault(x, []).append(IND(j, kmin, kmax, var))
    return '+'.join(_par(x) + '*' + (ind[0] if len(ind) == 1 else '(' + '+'.join(ind) + ')')
                    for x, ind in groupes.items())



# ---------------------------------------------------------------------------------------------
# Évaluateur indépendant des gabarits (relecture)
# ---------------------------------------------------------------------------------------------

def nombre(q):
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = ('%.10f' % float(q)).rstrip('0')
    assert Fr(s) == q, ('décimal illimité', q)
    return s


def resoudre(texte, env):
    out, k = '', 0
    while k < len(texte):
        if texte.startswith('{{if:', k):
            prof, j = 0, k
            while True:
                if texte[j] == '{':
                    prof += 1
                elif texte[j] == '}':
                    prof -= 1
                    if prof == 0:
                        j += 1
                        break
                j += 1
            corps = texte[k + 5:j - 2]
            parts, p, k0 = [], 0, 0
            for i, ch in enumerate(corps):
                if ch == '{':
                    p += 1
                elif ch == '}':
                    p -= 1
                elif ch == '|' and p == 0:
                    parts.append(corps[k0:i])
                    k0 = i + 1
            parts.append(corps[k0:])
            cond, oui, non = parts
            assert '{' not in cond and '||' not in cond, cond
            out += resoudre(oui if evalcond(cond, env) else non, env)
            k = j
        else:
            out += texte[k]
            k += 1
    out = re.sub(r'\{\{eval:([^{}]*?)(;d)?\}\}', lambda m: nombre(ev(m.group(1), env)), out)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: nombre(env[m.group(1)]), out)


def valeur_ecrite(s):
    m = re.fullmatch(r'\\dfrac\{(\d+)\}\{(\d+)\}', s)
    if m:
        return Fr(int(m.group(1)), int(m.group(2)))
    return Fr(s)


def tape(s):
    """Ce que l'élève tape : \\frac{a}{b} ou 0,24."""
    m = re.fullmatch(r'\\dfrac\{(\d+)\}\{(\d+)\}', s)
    if m:
        return r'\frac{' + m.group(1) + '}{' + m.group(2) + '}'
    return s.replace('.', ',')


# ---------------------------------------------------------------------------------------------
# Les modèles : CIBLES[id8] = [(variation, case, tirages, réponse(t) arbre, [(label, arbre)])]
# ---------------------------------------------------------------------------------------------

CIBLES = {}


def tirages(**dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: Fr(v)} for t in out for v in vals]
    return out


def erreurs(listes, reponse, ts, ordre=None):
    """listes : [(label, [candidats] ou Par)] ; arbres construits dans `ordre` (indices), rendus dans l'ordre
    donné. Chaque erreur évite la bonne réponse et les erreurs déjà construites."""
    ordre = ordre or list(range(len(listes)))
    arbres = {}
    for i in ordre:
        interdits = [reponse] + [arbres[j] for j in arbres]
        spec = listes[i][1]
        if isinstance(spec, Par):
            arbres[i] = dispatch(spec.var, [(v, build(spec.fab(v), interdits, [t for t in ts if t[spec.var] == v]))
                                            for v in spec.valeurs])
        else:
            arbres[i] = build(spec, interdits, ts)
    return [(listes[i][0], arbres[i]) for i in range(len(listes))]



# --- 273050b8 : compter des effectifs (n de 2 à N) -------------------------------------------
M_OUBLI = "Il t'en manque une : barre chaque valeur comptée pour n'en oublier aucune."
M_DEUX = "Tu en as compté une deux fois : barre chaque valeur comptée pour ne pas la recompter."
M_OUBLI2 = "Il t'en manque : barre chaque valeur comptée pour n'en oublier aucune."
lots = []
for vi, N, quoi in ((0, 20, "ont cet âge"), (1, 18, "ont eu cette note")):
    ts = tirages(n=R(2, N))
    rep = I('n', '')
    errs = erreurs([
        ('une donnée oubliée', [I('n-1', M_OUBLI)]),
        ('une donnée comptée deux fois', [I('n+1', M_DEUX)]),
        ("l'effectif total", [I(str(N), "C'est le nombre total d'élèves : on demande seulement ceux qui " + quoi + '.'),
                              I('n-2', M_OUBLI2, positive=True)]),
    ], rep, ts)
    lots.append((vi, 0, ts, rep, errs))
CIBLES['273050b8'] = lots

# --- d85ade81 : ranger dans un tableau (chaque case) ------------------------------------------


def compositions(total, parts=4):
    return [c for c in itertools.product(R(1, total), repeat=parts) if sum(c) == total]


lots = []
for vi, N in ((0, 16), (1, 15)):
    ts = [{('n%d' % (i + 1)): Fr(x) for i, x in enumerate(c)} for c in compositions(N)]
    for bi in range(4):
        n = 'n%d' % (bi + 1)
        rep = I(n, '')
        errs = erreurs([
            ('une donnée oubliée', [I(n + '-1', "Il t'en manque une dans cette case : barre chaque donnée comptée"
                                               " pour n'en oublier aucune.", positive=True),
                                    I(n + '+2', "Tu en as compté deux de trop dans cette case : barre chaque donnée"
                                               " comptée pour ne pas la recompter.")]),
            ('une donnée comptée deux fois', [I(n + '+1', "Tu en as compté une de trop dans cette case : barre chaque"
                                                         " donnée comptée pour ne pas la recompter.")]),
            ("l'effectif total", [I(str(N), "C'est l'effectif total : dans chaque case, on compte seulement les"
                                            " élèves de cette colonne.")]),
        ], rep, ts)
        lots.append((vi, bi, ts, rep, [('case %d, %s' % (bi + 1, l), a) for l, a in errs]))
CIBLES['d85ade81'] = lots

# --- 21ebfb57 v1 : fréquence décimale c / n ---------------------------------------------------
ts = [t for t in tirages(n=[20, 25, 50], a=R(2, 12), b=R(2, 12), c=R(2, 12))
      if t['n'] - t['a'] - t['b'] - t['c'] >= 2 and t['a'] != t['b'] and t['a'] != t['c']]
for t in ts:
    t['d'] = t['n'] - t['a'] - t['b'] - t['c']
rep = D('c', 'n', '')
CIBLES['21ebfb57'] = [(1, 0, ts, rep, erreurs([
    ("l'effectif", [I('c', "C'est l'effectif : la fréquence est l'effectif divisé par l'effectif total.")]),
    ('le pourcentage', [D('100*c', 'n', "C'est le pourcentage : en nombre décimal, la fréquence est l'effectif"
                                        " divisé par l'effectif total, sans multiplier par 100.")]),
    ("l'effectif divisé par 100", [D('c', '100', "Tu as divisé par 100 : la fréquence est l'effectif divisé par"
                                                 " l'effectif total, ici le nombre d'élèves de la classe.")]),
], rep, ts))]

# --- c5aa0dd9 : lire un tableau (colonnes a, b, c, d ; âge 10 + k) -----------------------------
ts_c5 = [t for t in tirages(a=R(2, 15), b=R(2, 15), c=R(2, 15), d=R(2, 15), k=R(1, 4))
         if len({t['a'], t['b'], t['c'], t['d']}) == 4]
S4 = SEL({1: 'a', 2: 'b', 3: 'c', 4: 'd'}, 1, 4)        # effectif de la colonne k
NB4 = SEL({1: 'b', 2: 'c', 3: 'd', 4: 'c'}, 1, 4)       # colonne voisine (à droite, à gauche pour la dernière)
OB4 = SEL({1: 'c', 2: 'a', 3: 'b', 4: 'b'}, 1, 4)       # l'autre colonne proche (repli)
M_COL = "Tu as lu l'effectif d'une autre colonne : prends celui qui est sous l'âge demandé."
rep0 = I(S4, '')
e0 = erreurs([
    ('effectif de la colonne voisine', [I(NB4, M_COL)]),
    ("l'âge", [I('10+k', "C'est l'âge : on demande l'effectif, le nombre d'élèves écrit sous cet âge."),
               I(OB4, M_COL)]),
    ('le total', [I('a+b+c+d', "C'est le nombre total d'élèves : on demande seulement ceux qui ont cet âge.")]),
], rep0, ts_c5, ordre=[0, 2, 1])
M_AGE = "Tu as lu l'âge d'une autre colonne : prends celui qui est au-dessus de cet effectif."
rep1 = I('10+k', '')
e1 = erreurs([
    ("l'âge voisin", [I('11+k-2*max(0,k-3)', M_AGE)]),
    ('le rang de la colonne', [I('k', "C'est le numéro de la colonne : on demande l'âge écrit au-dessus de cet"
                                      " effectif.")]),
    ("l'effectif lu", [I(S4, "C'est l'effectif : on demande l'âge, écrit au-dessus dans la même colonne."),
                       I(SEL({1: '13', 2: '11', 3: '12', 4: '12'}, 1, 4), M_AGE)]),
], rep1, ts_c5)
CIBLES['c5aa0dd9'] = [(0, 0, ts_c5, rep0, e0), (1, 0, ts_c5, rep1, e1)]

# --- eeba38c7 : diagramme en barres gradué de 2 en 2 (v0) ou de 5 en 5 (v1) --------------------
# Aiguillé sur k (colonne s, voisine nb) : des conditions courtes, en lettres.
COL = ['a', 'b', 'c', 'd']
VOISINE = {1: 'b', 2: 'c', 3: 'd', 4: 'c'}
lots = []
for vi, pas, top, quoi in ((0, 2, 12, "de l'âge demandé"), (1, 5, 10, 'du sport demandé')):
    ts = [t for t in tirages(a=R(1, top), b=R(1, top), c=R(1, top), d=R(1, top), k=R(1, 4))
          if len({t['a'], t['b'], t['c'], t['d']}) == 4]
    p = str(pas)
    m_un = "Tu as compté les graduations de 1 en 1 : l'axe est gradué de %d en %d." % (pas, pas)
    m_grad = "Tu t'es trompé d'une graduation : suis le haut de la barre jusqu'à l'axe, gradué de %d en %d." % (
        pas, pas)
    m_barre = ("Tu n'as pas lu la hauteur de la barre " + quoi + " : suis le haut de cette barre jusqu'à"
               " l'axe.")
    # graduation voisine : au-dessus, ou au-dessous pour la plus haute barre possible ;
    # repli : deux graduations plus haut, ou plus bas en haut de l'axe
    grad = lambda s, p=p, pas=pas, top=top: '%s*%s+%s-%d*max(0,%s-%d)' % (p, s, p, 2 * pas, s, top - 1)
    deux = lambda s, p=p, pas=pas, top=top: '%s*%s+%d-%d*max(0,min(1,%s-%d))' % (p, s, 2 * pas, 4 * pas, s, top - 2)
    rep = dispatch('k', [(k, I(p + '*' + COL[k - 1], '')) for k in R(1, 4)])
    e = erreurs([
        ('graduations comptées de 1 en 1', Par('k', R(1, 4), lambda k: [I(COL[k - 1], m_un)])),
        ('graduation voisine', Par('k', R(1, 4), lambda k, grad=grad, m_grad=m_grad: [I(grad(COL[k - 1]), m_grad)])),
        ('barre voisine', Par('k', R(1, 4), lambda k, p=p, deux=deux, m_barre=m_barre: [
            I(p + '*' + VOISINE[k], m_barre), I(deux(COL[k - 1]), m_barre)])),
    ], rep, ts)
    lots.append((vi, 0, ts, rep, e))
CIBLES['eeba38c7'] = lots

# --- 593cb70b v0 (quarts), v1 (huitièmes) ----------------------------------------------------
ts0 = []
for t in tirages(a=R(1, 2), b=R(1, 2), k=R(1, 3)):
    t['c'] = 4 - t['a'] - t['b']
    if t['c'] >= 1:
        t['p'] = [t['a'], t['b'], t['c']][int(t['k']) - 1]
        ts0.append(t)
ts1 = []
for t in tirages(a=R(1, 4), b=R(1, 4), c=R(1, 4), k=R(1, 4)):
    t['d'] = 8 - t['a'] - t['b'] - t['c']
    if 1 <= t['d'] <= 4:
        t['p'] = [t['a'], t['b'], t['c'], t['d']][int(t['k']) - 1]
        ts1.append(t)
lots = []
for vi, ts, P, ncat in ((0, ts0, 4, 3), (1, ts1, 8, 4)):
    rep = Q('p', str(P), '')
    lots.append((vi, 0, ts, rep, erreurs([
        ('part divisée par les autres', [Q('p', str(P) + '-p', "Tu as comparé cette part aux autres parts : on la"
                                                              " compare au disque entier, partagé en %d parts"
                                                              " égales." % P)]),
        ('fraction renversée', [Q(str(P), 'p', "Tu as renversé la fraction : en haut le nombre de parts de cette"
                                               " catégorie, en bas le nombre de parts du disque.")]),
        ('sur le nombre de catégories', [
            Q('p', str(ncat), "Tu as divisé par le nombre de catégories : le disque est partagé en %d parts"
                              " égales." % P),
            I('p', "C'est le nombre de parts : la fraction est ce nombre de parts sur les %d parts du disque." % P)]),
    ], rep, ts)))
CIBLES['593cb70b'] = lots

# --- 06c07f43 : lire un graphique (valeur de l'année 2015 + k = y(k-1)) ----------------------
Y = ['y%d' % i for i in range(7)]
ts_v0 = []
for k in R(2, 7):
    for trio in itertools.product(R(2, 13), repeat=3 if k <= 6 else 2):
        t = {y: Fr(2) for y in Y}
        t['k'] = Fr(k)
        t[Y[k - 2]], t[Y[k - 1]] = Fr(trio[0]), Fr(trio[1])
        if k <= 6:
            t[Y[k]] = Fr(trio[2])
        t['v'] = t[Y[k - 1]]
        ts_v0.append(t)
# v0 : une erreur « année voisine » (la précédente ; la suivante si elle a la même valeur ; sinon la
# graduation au-dessus), puis l'année (phase 0 : « valeur de l'année voisine (± 1), l'année »)
M_VOISINE0 = ("Ce n'est pas la valeur de l'année demandée : prends le point juste au-dessus de cette année, puis"
              " suis la ligne jusqu'à l'axe vertical.")
rep0 = I('v', '')
e0 = erreurs([
    ("valeur de l'année voisine", Par('k', R(2, 7), lambda k: [I(Y[k - 2], M_VOISINE0)]
                                      + ([I(Y[k], M_VOISINE0)] if k <= 6 else [])
                                      + [I('v+1', M_VOISINE0)])),
    ("l'année", [I('2015+k', "C'est l'année : on demande le nombre de visiteurs, lu sur l'axe vertical.")]),
], rep0, ts_v0)

ts_v1 = []
for k in R(1, 7):
    for x in R(2, 13):
        autres = [y for y in R(2, 13) if y != x][:6]
        t = {}
        j = 0
        for i, y in enumerate(Y):
            if i == k - 1:
                t[y] = Fr(x)
            else:
                t[y] = Fr(autres[j])
                j += 1
        t['k'] = Fr(k)
        ts_v1.append(t)
M_VOIS = "C'est une année voisine : prends l'année juste en dessous du point."
rep1 = I('2015+k', '')
e1 = erreurs([
    ("l'année voisine", [I('2016+k', M_VOIS)]),
    ("le rang de l'année", [I('k', "C'est le rang du point sur le graphique : on demande l'année, lue sur l'axe"
                                   " horizontal.")]),
    ('la valeur', [I(SEL({j: Y[j - 1] for j in R(1, 7)}, 1, 7), "C'est le nombre de visiteurs : on demande"
                                                                " l'année, lue sur l'axe horizontal sous le"
                                                                " point."),
                   I('2014+k', M_VOIS)]),
], rep1, ts_v1)
CIBLES['06c07f43'] = [(0, 0, ts_v0, rep0, e0), (1, 0, ts_v1, rep1, e1)]

# --- 446c1b41 v1 (plus de 12 ans : c + d), v2 (total) ----------------------------------------
ts = tirages(a=R(2, 15), b=R(2, 15), c=R(2, 15), d=R(2, 15))
rep = I('c+d', '')
v1 = erreurs([
    ('12 ans compté', [I('b+c+d', "Tu as compté les élèves de 12 ans : « plus de 12 ans », ce sont ceux de 13 et"
                                  " de 14 ans.")]),
    ('13 ans seul', [I('c', "Tu n'as compté que les élèves de 13 ans : ceux de 14 ans ont aussi plus de 12 ans.")]),
    ('moins de 12 ans', [I('a', "Tu as compté les élèves de moins de 12 ans : on demande ceux qui ont plus de"
                                " 12 ans."),
                         I('a+b+c+d', "Tu as compté tous les élèves : on demande seulement ceux qui ont plus de"
                                      " 12 ans.")]),
], rep, ts)
rep2 = I('a+b+c+d', '')
M_OUBLI_COL = "Tu as oublié une colonne : additionne les effectifs des quatre âges."
OUBLIS = [I('a+b+c', M_OUBLI_COL), I('b+c+d', M_OUBLI_COL), I('a+c+d', M_OUBLI_COL), I('a+b+d', M_OUBLI_COL)]
v2 = erreurs([
    ('les âges additionnés', [I('50', "Tu as additionné les âges : on additionne les effectifs, les nombres"
                                      " d'élèves.")] + OUBLIS[1:]),
    ('le nombre de colonnes', [I('4', "C'est le nombre de colonnes : on additionne les effectifs de toutes les"
                                      " colonnes.")]),
    ('trois colonnes', OUBLIS[:1]),
], rep2, ts, ordre=[1, 2, 0])
CIBLES['446c1b41'] = [(1, 0, ts, rep, v1), (2, 0, ts, rep2, v2)]

# --- 0d7dca16 v1 : nombre d'issues n ---------------------------------------------------------
ts = tirages(n=R(5, 12))
rep = I('n', '')
CIBLES['0d7dca16'] = [(1, 0, ts, rep, erreurs([
    ('une seule issue', [I('1', "Une issue est un résultat possible : chaque numéro de la roue en est une.")]),
    ('une issue oubliée', [I('n-1', "Il t'en manque une : chaque numéro, du premier au dernier, est une issue.")]),
    ('une issue de trop', [I('n+1', "Tu en as compté une de trop : il y a une issue par numéro de la roue.")]),
], rep, ts))]

# --- 5d0dc0e5 v0 (dé), v1 (jetons), v2 (voyelles) --------------------------------------------
M_DEF = "Tu as divisé par le nombre d'issues défavorables : on divise par le nombre total d'issues."
M_REN = "Tu as renversé la fraction : en haut le nombre d'issues favorables, en bas le nombre total d'issues."
M_CONTR = "C'est la probabilité de l'évènement contraire : compte les issues favorables, pas les autres."
ts0 = []
for t in tirages(n=[6, 8, 10, 12], k=[0, 1]):
    t['f'] = t['n'] / 2 if t['k'] == 0 else Fr(int(t['n']) // 3)
    ts0.append(t)
rep0 = Q('f', 'n', '')
e0 = erreurs([
    ('favorables sur défavorables', [Q('f', 'n-f', M_DEF)]),
    ('fraction renversée', [Q('n', 'f', M_REN)]),
    ('probabilité du contraire', [Q('n-f', 'n', M_CONTR),
                                  Q('1', 'n', "C'est la probabilité d'une seule issue : compte toutes les issues"
                                              " favorables.")]),
], rep0, ts0)
ts1 = []
for t in tirages(r=R(1, 9), v=R(1, 9), j=R(1, 9), k=[0, 1]):
    if len({t['r'], t['v'], t['j']}) == 3:
        t['x'] = t['r'] if t['k'] == 0 else t['v']
        t['t'] = t['r'] + t['v'] + t['j']
        ts1.append(t)
rep1 = Q('x', 't', '')
e1 = erreurs([
    ('favorables sur défavorables', [Q('x', 't-x', M_DEF)]),
    ('fraction renversée', [Q('t', 'x', M_REN)]),
    ('probabilité du contraire', [Q('t-x', 't', M_CONTR),
                                  Q('1', '3', "Tu as compté une chance sur trois couleurs : les couleurs n'ont pas"
                                              " le même nombre de jetons, compte les jetons.")]),
], rep1, ts1)
ts2 = []
for k, (tt, ff) in enumerate(((13, 6), (11, 5), (8, 4))):
    ts2.append({'k': Fr(k), 't': Fr(tt), 'f': Fr(ff)})
rep2 = Q('f', 't', '')
e2 = erreurs([
    ('favorables sur défavorables', [Q('f', 't-f', M_DEF)]),
    ('fraction renversée', [Q('t', 'f', M_REN)]),
    ('probabilité du contraire', [Q('t-f', 't', M_CONTR),
                                  Q('2', '8', "Tu as compté chaque voyelle une seule fois : chaque carton compte,"
                                              " même si sa lettre se répète.", valid='k==2')]),
], rep2, ts2)
CIBLES['5d0dc0e5'] = [(0, 0, ts0, rep0, e0), (1, 0, ts1, rep1, e1), (2, 0, ts2, rep2, e2)]

# --- f4f0d076 v0 (décimal r / n), v1 (pourcentage 100 g / n) ---------------------------------
ts0 = [t for t in tirages(n=[10, 20, 25, 50], r=R(1, 49)) if t['r'] < t['n']]
rep0 = D('r', 'n', '')
e0 = erreurs([
    ('le pourcentage', [D('100*r', 'n', "C'est la probabilité en pourcentage : on la demande sous forme de nombre"
                                        " décimal.")]),
    ("l'effectif", [I('r', "C'est le nombre de billes rouges : la probabilité est ce nombre divisé par le nombre"
                           " total de billes.")]),
    ("l'effectif divisé par 100", [D('r', '100', "Tu as divisé par 100 : on divise le nombre de billes rouges par"
                                                 " le nombre total de billes.")]),
], rep0, ts0)
ts1 = [t for t in tirages(n=[4, 5, 10, 20, 25], g=R(1, 24)) if t['g'] < t['n']]
rep1 = D('100*g', 'n', '')
e1 = erreurs([
    ('la fréquence décimale', [D('g', 'n', "C'est la probabilité en nombre décimal : multiplie-la par 100 pour"
                                           " l'avoir en pourcentage.")]),
    ('le nombre de secteurs gagnants', [I('g', "C'est le nombre de secteurs gagnants : divise-le par le nombre"
                                               " total de secteurs, puis multiplie par 100.")]),
    ('perdre en pourcentage', [D('100*n-100*g', 'n', "C'est la probabilité de perdre : on demande celle de"
                                                     " gagner."),
                               D('100', 'n', "C'est la probabilité d'un seul secteur : compte tous les secteurs"
                                             " gagnants.")]),
], rep1, ts1)
CIBLES['f4f0d076'] = [(0, 0, ts0, rep0, e0), (1, 0, ts1, rep1, e1)]


# ---------------------------------------------------------------------------------------------
# Relecture, puis écriture
# ---------------------------------------------------------------------------------------------

def gardes(tree):
    return 0 if not isinstance(tree, If) else 1 + gardes(tree.oui) + gardes(tree.non)


def relire(tid, m, vi, bi, ts, rep, errs):
    b = m['variations'][vi]['blanks'][bi]
    for label, arbre in errs:
        for quoi in ('answer', 'msg'):
            assert len(render(arbre, quoi)) <= 500, (tid, vi, label, quoi, len(render(arbre, quoi)))
    for t in ts:
        juste = leaf_of(rep, t).val(t)
        # la bonne réponse du modèle, relue dans son gabarit, est celle du générateur
        assert valeur_ecrite(resoudre(b['expectedAnswer'], t)) == juste, (tid, vi, bi, t)
        vals = []
        for label, arbre in errs:
            ecrit = resoudre(render(arbre, 'answer'), t)
            v = valeur_ecrite(ecrit)
            assert v == leaf_of(arbre, t).val(t), (tid, vi, label, t)
            assert resoudre(render(arbre, 'msg'), t) == leaf_of(arbre, t).msg, (tid, vi, label, t)
            assert v != juste, ('= bonne réponse', tid, vi, bi, label, t)
            assert v not in vals, ('= autre erreur', tid, vi, bi, label, t)
            assert v > 0, ('<= 0', tid, vi, label, t)
            assert '{' not in resoudre(render(arbre, 'msg'), t)
            vals.append(v)
    return len(ts)


def base_variables(m, vi):
    return next(s['variables'] for s in m['testSpecs'] if s['variationIndex'] == vi)


def main():
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for tid, lots in CIBLES.items():
        fichier = next(f for f in os.listdir(SOURCE) if f.startswith(tid))
        m = json.load(open(os.path.join(SOURCE, fichier), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        for vi, bi, ts, rep, errs in lots:
            n = relire(tid, m, vi, bi, ts, rep, errs)
            total += n
            b = neuf['variations'][vi]['blanks'][bi]
            assert 'expectedErrors' not in b, (tid, vi, bi)
            b['expectedErrors'] = [{'label': l[0].upper() + l[1:], 'answer': render(a, 'answer'),
                                    'message': render(a, 'msg')} for l, a in errs]
            base = base_variables(m, vi)
            env = {k: Fr(x) for k, x in base.items()}
            justes = []
            for bj, bb in enumerate(m['variations'][vi]['blanks']):
                justes.append(tape(resoudre(bb['expectedAnswer'], env)))
            for l, a in errs:
                rep_err = tape(resoudre(render(a, 'answer'), env))
                answers = list(justes)
                answers[bi] = rep_err
                neuf['testSpecs'].append({
                    'answers': answers,
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(render(a, 'msg'), env)},
                    'variables': base, 'description': 'Erreur prévue : ' + l, 'variationIndex': vi})
            print(f'  {tid} v{vi} case {bi + 1} : {n} tirages ; longueurs (réponse/message) : '
                  + ', '.join('%d/%d' % (len(render(a, 'answer')), len(render(a, 'msg'))) for _, a in errs))
        with open(os.path.join(SORTIE, fichier), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print('tirages vérifiés :', total)


if __name__ == '__main__':
    main()
