"""Ajoute les erreurs prévues aux 11 modèles publiés repris dans les séries du chapitre de statistiques et
probabilités de 6e.

Chantier series-6e-probabilites, phase 0 des erreurs prévues validée par David. Source : l'instantané de prod
`scripts/questions/6e-series-probabilites-publies/` (export du 2026-12-15) ; sortie :
`scripts/questions/6e-series-probabilites-erreurs/`, lot `probabilites-erreurs-6` de
`scripts/update-published-questions.ts`. Modèle suivi : `series-6e-durees-erreurs.py`.

Seuls changent : `expectedErrors` des cases à saisie listées (variations numérotées dès 0 ici, dès 1 dans le
journal) et les `testSpecs` (une spec `incorrect` par branche d'erreur, avec son message). Rien d'autre.

Une erreur d'une case est une chaîne de branches (condition, valeur, message) : la première branche dont la
condition vaut donne la valeur et le message (`{{if}}` imbriqués, conditions en `and` / `or`, jamais `||`). Une
erreur qui tomberait sur la réponse ou sur une autre erreur (message différent) d'un tirage est gardée par une
condition ; hors garde, elle reprend en général la première erreur de la case (doublon sans effet : même valeur,
même message). `verifier()` le contrôle sur les tirages (tous, ou un échantillon quand il y en a trop) : aucune
erreur n'égale la réponse, une valeur répétée porte le même message, aucune valeur négative. Exceptions
voulues : c382e240 v4 (tableau à double entrée, `RESIDUS`), où la garde dépasserait 500 caractères ; c382e240 v1,
deux pays de même population (nombres de 7 à 9 chiffres tirés au hasard, environ une chance sur 10⁸), non gardé.
78dcb478 v7 (case jugée par ses règles seules) : le générateur refuse toute erreur prévue, laissée sans.

Usage : python3 docs/wip/questions/series-6e-probabilites-erreurs.py
"""
import copy
import json
import math
import os
import random
from fractions import Fraction as F
from itertools import product

SOURCE = 'scripts/questions/6e-series-probabilites-publies'
SORTIE = 'scripts/questions/6e-series-probabilites-erreurs'
MAX_TEXTE = 500
ECHANTILLON = 150_000
random.seed(6)

# ---------------------------------------------------------------------------------------------
# Valeurs : chaîne de gabarit et calcul Python de la même expression
# ---------------------------------------------------------------------------------------------


def mod(a, b):
    return a % b


FONCTIONS = {'mod': mod, 'max': max, 'min': min, 'abs': abs, 'floor': math.floor}


def py(expr, t):
    return eval(expr, dict(FONCTIONS), {k: F(v) for k, v in t.items()})


class V:
    """Expression : variable (`{{a}}`), entier écrit tel quel, sinon `{{eval:…}}` (`;d` : écriture décimale)."""

    def __init__(self, expr):
        self.expr = expr

    def tpl(self):
        e = self.expr
        if e.endswith(';d'):
            return '{{eval:' + e + '}}'
        if e.isdigit():
            return e
        if e.isidentifier():
            return '{{' + e + '}}'
        return '{{eval:' + e + '}}'

    def val(self, t):
        e = self.expr[:-2] if self.expr.endswith(';d') else self.expr
        return F(py(e, t))

    def __repr__(self):
        return self.expr


class Fr:
    """Fraction écrite `\\frac{num}{den}` ; num et den sont des valeurs."""

    def __init__(self, num, den):
        self.num = val_de(num)
        self.den = val_de(den)

    def tpl(self):
        return '\\frac{' + self.num.tpl() + '}{' + self.den.tpl() + '}'

    def val(self, t):
        return self.num.val(t) / self.den.val(t)

    def __repr__(self):
        return f'({self.num!r})/({self.den!r})'


class K:
    """Valeur selon une variable entière : [(valeur de la variable, valeur)], la dernière sans condition."""

    def __init__(self, var, cas):
        self.var = var
        self.cas = [(c, val_de(v)) for c, v in cas]

    def tpl(self):
        def rec(i):
            c, v = self.cas[i]
            if i == len(self.cas) - 1:
                return v.tpl()
            return '{{if:' + f'{self.var}=={c}' + '|' + v.tpl() + '|' + rec(i + 1) + '}}'
        return rec(0)

    def val(self, t):
        for i, (c, v) in enumerate(self.cas):
            if i == len(self.cas) - 1 or t[self.var] == c:
                return v.val(t)

    def __repr__(self):
        return 'K(' + self.var + ':' + ','.join(f'{c}={v!r}' for c, v in self.cas) + ')'


def val_de(x):
    return x if isinstance(x, (V, Fr, K)) else V(str(x))


def ou(termes):
    return ' or '.join('(' + x + ')' for x in termes)


# ---------------------------------------------------------------------------------------------
# Écriture d'une erreur : [(condition ou None, valeur, message)], la dernière branche sans condition
# ---------------------------------------------------------------------------------------------


def chaine_valeur(br):
    def rec(i):
        c, v, _ = br[i]
        if c is None:
            return v.tpl()
        return '{{if:' + c + '|' + v.tpl() + '|' + rec(i + 1) + '}}'
    return rec(0)


def chaine_message(br):
    """Même chaîne, branches inutiles ôtées : une branche dont le message est celui de toute la suite."""
    res = None  # (texte, message uniforme ou None)
    for c, _, m in reversed(br):
        if res is None or c is None:
            res = (m, m)
        elif res[1] == m:
            continue
        else:
            res = ('{{if:' + c + '|' + m + '|' + res[0] + '}}', None)
    return res[0]


def etiquette(msg):
    court = msg.replace('$', '').split(' : ')[0].split('. ')[0].rstrip('.')
    return court if len(court) <= 60 else court[:57].rsplit(' ', 1)[0] + '…'


def ecrire(br):
    br = [(c, val_de(v), m) for c, v, m in br]
    assert br[-1][0] is None, 'dernière branche avec condition'
    e = {'answer': chaine_valeur(br), 'message': chaine_message(br), 'label': etiquette(br[0][2])}
    for champ in ('answer', 'message'):
        assert len(e[champ]) <= MAX_TEXTE, (champ, len(e[champ]), e[champ][:120])
    return e, br


def prise(br, t):
    for i, (c, v, m) in enumerate(br):
        if c is None or py(c, t):
            return i, v.val(t), m


# ---------------------------------------------------------------------------------------------
# Les modèles : (id8, variation depuis 0, tirages, réponses des cases, formats, erreurs par case)
# ---------------------------------------------------------------------------------------------

M = []


def modele(id8, vi, tirages, reponses, erreurs, formats=None, residu=False):
    M.append({'id8': id8, 'vi': vi, 'tirages': tirages, 'reponses': reponses, 'erreurs': erreurs,
              'formats': formats or {}, 'residu': residu})


def R(a, b, pas=1):
    return range(a, b + 1, pas)


def echantillon(tirer, n=ECHANTILLON):
    def gen():
        k = 0
        while k < n:
            t = tirer()
            if t is not None:
                k += 1
                yield t
    return gen


def tous(base, derive=lambda t: t, ok=lambda t: True):
    def gen():
        noms = list(base)
        for vals in product(*[base[x] for x in noms]):
            t = derive(dict(zip(noms, vals)))
            if ok(t):
                yield t
    return gen


# ---------------------------------------------------------------------------------------------
# c382e240 — lire un tableau
# ---------------------------------------------------------------------------------------------

DESSUS = 'Tu as lu la ligne du dessus : suis la ligne du pays demandé jusqu\'à la colonne des habitants.'
DESSOUS = 'Tu as lu la ligne du dessous : suis la ligne du pays demandé jusqu\'à la colonne des habitants.'
PLUS_GRAND = 'Tu as pris le plus grand nombre du tableau : cherche d\'abord la ligne du pays demandé.'


DOUBLE_ANNEE = 'Tu as lu la bonne ville, mais une autre année : suis aussi la colonne de l\'année demandée.'
DOUBLE_VILLE = 'Tu as lu la bonne année, mais une autre ville : suis aussi la ligne de la ville demandée.'
DOUBLE_TOTAL = 'Tu as additionné les trois années : on demande la pluie d\'une seule année.'


def tirer_c382_v1():
    t = {f'p{i}': random.randint(1_000_000, 999_999_999) for i in R(1, 5)}
    t['k'] = random.randint(0, 4)
    t['n'] = t[f'p{t["k"] + 1}']
    return t


# Ligne du dessus (du dessous pour le premier pays), ligne du dessous (du dessus pour le dernier), plus grand
# nombre du tableau quand il n'est ni sur la ligne demandée ni sur une ligne voisine (sinon : première erreur)
E_DESSUS = [('k==0', 'p2', DESSOUS), ('k==1', 'p1', DESSUS), ('k==2', 'p2', DESSUS), ('k==3', 'p3', DESSUS),
            (None, 'p4', DESSUS)]
E_DESSOUS = [('k==4', 'p4', DESSUS), ('k==0', 'p2', DESSOUS), ('k==1', 'p3', DESSOUS), ('k==2', 'p4', DESSOUS),
             (None, 'p5', DESSOUS)]
G_MAX = ou(['k==0 and max(p3,p4,p5)>max(p1,p2)', 'k==1 and max(p4,p5)>max(p1,p2,p3)',
            'k==2 and max(p1,p5)>max(p2,p3,p4)', 'k==3 and max(p1,p2)>max(p3,p4,p5)',
            'k==4 and max(p1,p2,p3)>max(p4,p5)'])
modele('c382e240', 0, echantillon(tirer_c382_v1), [lambda t: t['n']],
       {0: [E_DESSUS, E_DESSOUS, [(G_MAX, 'max(p1,p2,p3,p4,p5)', PLUS_GRAND)] + E_DESSUS]})


def tirer_c382_v4():
    t = {f'r{i}{j}': random.randint(400, 1200) for i in R(1, 5) for j in R(0, 2)}
    t['k'] = random.randint(0, 4)
    t['q'] = random.randint(0, 2)
    t['n'] = t[f'r{t["k"] + 1}{t["q"]}']
    return t


def colonne(j, lignes):
    return K('k', [(i, f'r{x}{j}') for i, x in lignes])


modele('c382e240', 3, echantillon(tirer_c382_v4), [lambda t: t['n']], {0: [
    [('q==1', colonne(2, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]), DOUBLE_ANNEE),
     (None, colonne(1, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]), DOUBLE_ANNEE)],
    [('k==4', K('q', [(0, 'r40'), (1, 'r41'), (2, 'r42')]), DOUBLE_VILLE),
     (None, K('k', [(i, K('q', [(j, f'r{i + 2}{j}') for j in R(0, 2)])) for i in R(0, 3)]), DOUBLE_VILLE)],
    [(None, K('k', [(i, f'r{i + 1}0+r{i + 1}1+r{i + 1}2') for i in R(0, 4)]), DOUBLE_TOTAL)],
]}, residu=True)

# ---------------------------------------------------------------------------------------------
# 9d601156 — diagramme en barres
# ---------------------------------------------------------------------------------------------

AVANT_MOIS = 'Tu as lu la barre du mois d\'avant : cherche la barre du mois demandé.'
APRES_MOIS = 'Tu as lu la barre du mois d\'après : cherche la barre du mois demandé.'
VOISIN_MOIS = 'Tu as lu la barre d\'un mois voisin : cherche la barre du mois demandé.'
TRAITS_100 = 'Tu as compté les traits de l\'axe : chaque trait vaut $100$ visiteurs.'
TRAITS_500 = 'Tu as compté les traits de l\'axe : chaque trait vaut $500$ visiteurs.'
PAS_100 = 'Tu as compté $100$ par trait : lis les nombres écrits sur l\'axe.'
TRAIT_BAS = 'Tu as lu le trait juste en dessous : le haut de la barre tombe entre deux traits.'
TRAIT_HAUT = 'Tu as lu le trait juste au-dessus : le haut de la barre tombe entre deux traits.'


def tirer_barres(pas, base, umin, umax):
    def tirer():
        t = {f'u{i}': random.randint(umin, umax) for i in R(1, 5)}
        for i in R(1, 5):
            t[f'a{i}'] = pas * t[f'u{i}'] + base
        t['k'] = random.randint(0, 4)
        t['n'] = t[f'a{t["k"] + 1}']
        return t
    return tirer


VOISINE_K = K('k', [(0, 'a2'), (1, 'a3'), (2, 'a4'), (3, 'a5'), (4, 'a4')])
modele('9d601156', 0, echantillon(tirer_barres(100, 0, 1, 10)), [lambda t: t['n']], {0: [
    [(ou([f'k=={j} and a{j}!=n' for j in R(1, 4)]), K('k', [(j, f'a{j}') for j in R(1, 4)]), AVANT_MOIS),
     (None, 'n/100', TRAITS_100)],
    [(ou(['k==0 and a2!=n'] + [f'k=={j} and a{j + 2}!=n and a{j + 2}!=a{j}' for j in R(1, 3)]),
      K('k', [(j, f'a{j + 2}') for j in R(0, 3)]), APRES_MOIS),
     (None, 'n/100', TRAITS_100)],
    [(None, 'n/100', TRAITS_100)],
]})
E1_500 = [(None, 'n/500', TRAITS_500)]
modele('9d601156', 1, echantillon(tirer_barres(500, 0, 1, 10)), [lambda t: t['n']], {0: [
    E1_500,
    [(None, 'n/5', PAS_100)],
    [(ou([f'k=={j} and a{j + 2}!=n and a{j + 2}!=n/5' for j in R(0, 3)] + ['k==4 and a4!=n and a4!=n/5']),
      VOISINE_K, VOISIN_MOIS)] + E1_500,
]})
E1_200 = [(None, 'n-100', TRAIT_BAS)]
modele('9d601156', 2, echantillon(tirer_barres(200, 100, 0, 9)), [lambda t: t['n']], {0: [
    E1_200,
    [(None, 'n+100', TRAIT_HAUT)],
    [(ou([f'k=={j} and a{j + 2}!=n' for j in R(0, 3)] + ['k==4 and a4!=n']), VOISINE_K, VOISIN_MOIS)] + E1_200,
]})

# ---------------------------------------------------------------------------------------------
# d8a1484c — diagramme circulaire
# ---------------------------------------------------------------------------------------------

AUTRE_PART = 'Tu as lu une autre part du disque : prends celle du moyen de transport demandé.'
TIERS = 'Les trois parts ne sont pas égales : compte en quarts de disque.'
ENVERS_PART = 'Tu as écrit la fraction à l\'envers : le nombre de parts prises va en haut.'
AUTRE_EFF_FR = 'Tu as pris l\'effectif d\'un autre moyen de transport : lis celui qui est demandé.'
ENVERS_EFF = 'Tu as écrit la fraction à l\'envers : le nombre d\'élèves du groupe va en haut.'
AUTRES_ELEVES = 'Tu as divisé par le nombre des autres élèves : on divise par le nombre total d\'élèves.'
AUTRE_EFF = 'Tu as calculé l\'effectif d\'un autre moyen de transport : lis la part de celui qui est demandé.'
NUMERATEUR = 'Tu as recopié le numérateur de la fraction : calcule cette part du nombre total d\'élèves.'
RESTE_ELEVES = 'Tu as compté les autres élèves : cherche ceux qui viennent par le moyen demandé.'


def derive_d8_v1(t):
    q = [2 if j == t['h'] else 1 for j in R(0, 2)]
    t.update({'q0': q[0], 'q1': q[1], 'q2': q[2], 'a': t['m'] * q[0], 'b': t['m'] * q[1], 'c': t['m'] * q[2],
              'r': q[t['k']]})
    return t


modele('d8a1484c', 0, tous({'k': R(0, 2), 'h': R(0, 2), 'm': R(20, 40)}, derive_d8_v1),
       [lambda t: F(t['r'], 4)], {0: [
           [(None, Fr('3-r', '4'), AUTRE_PART)], [(None, Fr('r', '3'), TIERS)], [(None, Fr('4', 'r'), ENVERS_PART)],
       ]}, formats={0: 'frac'})


def derive_d8_v2(t):
    t['p2'] = 10 - t['p0'] - t['p1']
    p = [t['p0'], t['p1'], t['p2']]
    t.update({'a': p[0] * t['t'], 'b': p[1] * t['t'], 'c': p[2] * t['t'], 'p': p[t['k']]})
    t['n'] = t['p'] * t['t']
    t['u'] = t['p'] // math.gcd(t['p'], 10)
    t['w'] = 10 // math.gcd(t['p'], 10)
    return t


SUIVANTE = K('k', [(0, 'b'), (1, 'c'), (2, 'a')])
AUTRE = K('k', [(0, 'c'), (1, 'a'), (2, 'b')])
modele('d8a1484c', 1, tous({'t': R(2, 5), 'p0': R(1, 7), 'p1': R(1, 7), 'k': R(0, 2)}, derive_d8_v2,
                           lambda t: t['p2'] >= 1),
       [lambda t: F(t['n'], 10 * t['t'])], {0: [
           [(ou(['k==0 and b!=n', 'k==1 and c!=n', 'k==2 and a!=n']), Fr(SUIVANTE, '10*t'), AUTRE_EFF_FR),
            (None, Fr(AUTRE, '10*t'), AUTRE_EFF_FR)],
           [(None, Fr('10*t', 'n'), ENVERS_EFF)],
           [(None, Fr('n', '10*t-n'), AUTRES_ELEVES)],
       ]}, formats={0: 'frac'})
E1_D8_V5 = [(None, SUIVANTE, AUTRE_EFF)]
modele('d8a1484c', 4, tous({'t': R(2, 5), 'p0': R(1, 7), 'p1': R(1, 7), 'k': R(0, 2)}, derive_d8_v2,
                           lambda t: t['p2'] >= 1 and len({t['p0'], t['p1'], t['p2']}) == 3),
       [lambda t: t['n']], {0: [
           E1_D8_V5,
           [(ou(['k==0 and u!=b', 'k==1 and u!=c', 'k==2 and u!=a']), 'u', NUMERATEUR)] + E1_D8_V5,
           [('p!=5', '10*t-n', RESTE_ELEVES)] + E1_D8_V5,
       ]})

# ---------------------------------------------------------------------------------------------
# 4e196673 — lire une courbe
# ---------------------------------------------------------------------------------------------

AVANT_H = 'Tu as lu le point de l\'heure d\'avant : pars de l\'heure demandée.'
APRES_H = 'Tu as lu le point de l\'heure d\'après : pars de l\'heure demandée.'
RECOPIE_H = 'Tu as recopié l\'heure : on demande la température, à lire sur l\'axe vertical.'
TRAIT_GRILLE = 'Tu as lu un trait de la grille : le point tombe entre deux traits.'
HEURE_VOISINE = 'Tu as lu l\'heure d\'un point voisin : cherche le point qui est à cette température.'
RECOPIE_T = 'Tu as recopié la température : on demande l\'heure, à lire sur l\'axe horizontal.'
RANG = 'Tu as compté les heures depuis $8$ h : lis l\'heure écrite sous le point.'
DEMI_KG = 'Tu as compté les traits : sur cet axe, un trait vaut une demi-unité.'
MOIS_VOISIN = 'Tu as lu le point d\'un mois voisin : pars du mois demandé sur l\'axe horizontal.'
RECOPIE_MOIS = 'Tu as recopié l\'âge : on demande la masse, à lire sur l\'axe vertical.'
RECOPIE_D = 'Tu as recopié l\'heure : on demande la distance, à lire sur l\'axe vertical.'


def tirer_4e_v1():
    t = {'t0': random.randint(5, 9), 'k': random.randint(0, 10)}
    for j in R(1, 10):
        t[f'd{j}'] = random.randint(0, 3 if j <= 6 else 2)
        t[f't{j}'] = t[f't{j - 1}'] + (t[f'd{j}'] if j <= 6 else -t[f'd{j}'])
    t['n'] = t[f't{t["k"]}']
    if t['n'] % 2 != 1 or t['t10'] < 1:
        return None
    return t


# Heure d'avant, heure d'après, heure recopiée. Repli d'une heure voisine qui égale la réponse (courbe plate) :
# l'heure recopiée si elle est loin de la réponse (à plus de 3 °C : jamais l'une des valeurs voisines), sinon le
# trait de la grille du côté où la courbe ne va pas (n − 1 en montée, n + 1 en descente), que ne prend aucune
# autre erreur.
A1_4E = ou([f'k=={j} and d{j}!=0' for j in R(1, 10)])
AVANT_4E = K('k', [(j, f't{j - 1}') for j in R(1, 10)])
LOIN = 'abs(n-8-k)>3'
modele('4e196673', 0, echantillon(tirer_4e_v1, 300_000), [lambda t: t['n']], {0: [
    [(A1_4E, AVANT_4E, AVANT_H), (LOIN, '8+k', RECOPIE_H), ('k<=5', 'n-1', TRAIT_GRILLE),
     (None, 'n+1', TRAIT_GRILLE)],
    [(ou([f'k=={j} and d{j + 1}!=0' + (' and d7!=d6' if j == 6 else '') for j in R(0, 9)]),
      K('k', [(j, f't{j + 1}') for j in R(0, 9)]), APRES_H), (LOIN, '8+k', RECOPIE_H),
     ('k<=6', 'n+1', TRAIT_GRILLE), (None, 'n-1', TRAIT_GRILLE)],
    [(LOIN, '8+k', RECOPIE_H), (A1_4E, AVANT_4E, AVANT_H), ('k<=5', 'n-1', TRAIT_GRILLE),
     (None, 'n+1', TRAIT_GRILLE)],
]})


def derive_4e_v2(t):
    for j in R(1, 6):
        t[f't{j}'] = t[f't{j - 1}'] + t[f'd{j}']
    t['c'] = t[f't{t["k"]}']
    t['h'] = 8 + t['k']
    return t


E1_4E_V2 = [('k==6', 'h-1', HEURE_VOISINE), (None, 'h+1', HEURE_VOISINE)]
modele('4e196673', 1, tous(dict({'t0': R(4, 8), 'k': R(0, 6)}, **{f'd{j}': R(1, 3) for j in R(1, 6)}),
                           derive_4e_v2), [lambda t: t['h']], {0: [
    E1_4E_V2,
    [('c!=h and c!=h+1 and c!=h-1', 'c', RECOPIE_T)] + E1_4E_V2,
    [('k!=c', 'k', RANG)] + E1_4E_V2,
]})


def derive_4e_v3(t):
    for j in R(2, 6):
        t[f'w{j}'] = t[f'w{j - 1}'] + t[f'g{j}']
    t['n'] = t[f'w{t["k"] + 1}']
    return t


E1_4E_V3 = [(None, 'n', DEMI_KG)]
modele('4e196673', 2, tous(dict({'w1': R(7, 9), 'k': R(0, 5)}, **{f'g{j}': R(1, 2) for j in R(2, 6)}),
                           derive_4e_v3), [lambda t: F(t['n'], 2)], {0: [
    E1_4E_V3,
    [(None, K('k', [(j, f'w{j + 2}/2;d') for j in R(0, 4)] + [(5, 'w5/2;d')]), MOIS_VOISIN)],
    [('abs(n-2*k-2)>2', 'k+1', RECOPIE_MOIS)] + E1_4E_V3,
]}, formats={0: 'dec'})


def derive_4e_v4(t):
    t['t0'] = 0
    for j in R(1, 6):
        t[f't{j}'] = t[f't{j - 1}'] + t[f'v{j}']
    t['n'] = t[f't{t["k"]}']
    return t


E1_4E_V4 = [(None, K('k', [(j, f't{j - 1}') for j in R(1, 6)]), AVANT_H)]
modele('4e196673', 3, tous(dict({'k': R(1, 6)}, **{f'v{j}': R(2, 5) for j in R(1, 6)}), derive_4e_v4),
       [lambda t: t['n']], {0: [
           E1_4E_V4,
           [('k==6', 't5', AVANT_H), (None, K('k', [(j, f't{j + 1}') for j in R(1, 5)]), APRES_H)],
           [(ou([f'k=={j} and ' + ' and '.join(f't{i}!={9 + j}' for i in (j - 1, j, j + 1) if i <= 6)
                 for j in R(1, 6)]), '9+k', RECOPIE_D)] + E1_4E_V4,
       ]})

# ---------------------------------------------------------------------------------------------
# 6cabd2db — compléter un tableau d'effectifs
# ---------------------------------------------------------------------------------------------

MOINS_UN = 'Tu as compté un élève de moins : recompte en barrant chaque prénom compté.'
PLUS_UN = 'Tu as compté un élève de trop : recompte en barrant chaque prénom compté.'
AUTRE_LIGNE = 'Tu as écrit le nombre d\'une autre ligne : vérifie le sport de chaque ligne.'
CATEGORIES = 'Tu as compté les sports : le total compte les élèves.'
TOTAL_MOINS = 'Il manque un élève dans le total : additionne les nombres des quatre lignes.'
TOTAL_PLUS = 'Il y a un élève de trop dans le total : additionne les nombres des quatre lignes.'
AUTRE_JOUR = 'Tu as écrit la pluie d\'un autre jour : cherche la phrase qui parle de ce jour-là.'
MEME_RANG = 'Les phrases ne sont pas dans l\'ordre du tableau : cherche le nom du jour dans les phrases.'
ZERO_PLUIE = 'Ce jour-là, il a plu : relis la phrase qui parle de ce jour.'


def tirer_sports():
    t = {f's{i}': random.randint(1, 4) for i in R(1, 18)}
    for c in R(1, 4):
        t[f'n{c}'] = sum(1 for i in R(1, 18) if t[f's{i}'] == c)
    return t if all(t[f'n{c}'] >= 2 for c in R(1, 4)) else None


VOISINES_SPORT = {1: ['n2'], 2: ['n3', 'n1'], 3: ['n4', 'n2'], 4: ['n3']}


def erreurs_sport(c):
    n = f'n{c}'
    e1 = [(None, f'{n}-1', MOINS_UN)]
    return [e1, [(None, f'{n}+1', PLUS_UN)],
            [(f'abs({x}-{n})>1', x, AUTRE_LIGNE) for x in VOISINES_SPORT[c]] + e1]


ERREURS_TOTAL = [[(None, '4', CATEGORIES)], [(None, '17', TOTAL_MOINS)], [(None, '19', TOTAL_PLUS)]]
modele('6cabd2db', 0, echantillon(tirer_sports), [(lambda c: lambda t: t[f'n{c}'])(c) for c in R(1, 4)],
       {c - 1: erreurs_sport(c) for c in R(1, 4)})
modele('6cabd2db', 1, echantillon(tirer_sports), [(lambda c: lambda t: t[f'n{c}'])(c) for c in R(1, 4)]
       + [lambda t: 18], {**{c - 1: erreurs_sport(c) for c in R(1, 4)}, 4: ERREURS_TOTAL})


def tirer_pluie():
    t = {f'p{i}': random.randint(0, 25) for i in R(1, 5)}
    if random.random() < 0.5:  # jours sans pluie plus fréquents (cas du zéro)
        for i in random.sample(range(1, 6), random.randint(1, 3)):
            t[f'p{i}'] = 0
    ok = sum(t.values()) >= 15 and t['p1'] != t['p4']
    return t if ok else None


# Jours voisins dans le tableau, puis les autres ; phrase de même rang (ordre des phrases : jeudi, lundi,
# vendredi, mardi, mercredi)
VOISINS_JOUR = {1: [2], 2: [3, 1], 3: [4, 2], 4: [5, 3], 5: [4]}
PHRASE = {1: 4, 2: 1, 3: 5, 4: 2, 5: 3}


def erreurs_pluie(i):
    p = f'p{i}'
    ordre = VOISINS_JOUR[i] + [j for j in R(1, 5) if j != i and j not in VOISINS_JOUR[i]]
    e1 = [(f'p{j}!={p}', f'p{j}', AUTRE_JOUR) for j in ordre[:-1]] + [(None, f'p{ordre[-1]}', AUTRE_JOUR)]
    x, v = f'p{PHRASE[i]}', f'p{ordre[0]}'
    return [e1, [(f'{x}!={p} and {v}!={p} and {x}!={v}', x, MEME_RANG)] + e1,
            [(f'{p}!=0 and {v}!=0 and {v}!={p} and {x}!=0', '0', ZERO_PLUIE)] + e1]


modele('6cabd2db', 2, echantillon(tirer_pluie), [(lambda i: lambda t: t[f'p{i}'])(i) for i in R(1, 5)],
       {i - 1: erreurs_pluie(i) for i in R(1, 5)})

# ---------------------------------------------------------------------------------------------
# b371908d v2 — villes d'au moins u °C (S : nombre de villes de plus de u °C)
# ---------------------------------------------------------------------------------------------

STRICT = '« Au moins » compte aussi les villes qui ont tout juste cette température.'
COMPLEMENT = 'Tu as compté les villes où il fait moins chaud : compte celles qui ont au moins cette température.'
AU_PLUS = ('Tu as compté les villes qui ont au plus cette température : « au moins », c\'est cette température'
           ' ou plus.')


def tirer_villes():
    t = {f't{i}': random.randint(14, 28) for i in R(1, 5)}
    t['u'] = random.randint(18, 24)
    if random.random() < 0.7:
        for i in random.sample(range(1, 6), random.randint(1, 3)):
            t[f't{i}'] = t['u']
    for i in R(1, 5):
        t[f'p{i}'] = 10
        t[f'a{i}'] = 1 if t[f't{i}'] >= t['u'] else 0
    s = sum(t[f'a{i}'] for i in R(1, 5))
    ok = 1 <= s <= 4 and any(t[f't{i}'] == t['u'] for i in R(1, 5))
    return t if ok else None


SOMME_A = 'a1+a2+a3+a4+a5'
PLUS_DE = '+'.join(f'min(max(t{i}-u,0),1)' for i in R(1, 5))
E1_VILLES = [(None, PLUS_DE, STRICT)]
modele('b371908d', 1, echantillon(tirer_villes), [lambda t: sum(t[f'a{i}'] for i in R(1, 5))], {0: [
    E1_VILLES,
    [(f'{PLUS_DE}+{SOMME_A}!=5', f'5-({SOMME_A})', COMPLEMENT)] + E1_VILLES,
    [(f'{PLUS_DE}+{SOMME_A}!=5', f'5-({PLUS_DE})', AU_PLUS)] + E1_VILLES,
]})

# ---------------------------------------------------------------------------------------------
# 78dcb478 — une probabilité est entre 0 et 1
# ---------------------------------------------------------------------------------------------

ROUGE_N = 'Tu as donné le nombre de boules : une probabilité ne dépasse jamais $1$.'
ROUGE_1N = 'Tu as compté une seule boule rouge : toutes les boules du sac sont rouges.'
ROUGE_0 = 'Tirer une boule rouge n\'est pas impossible : toutes les boules du sac sont rouges.'
VERTE_1 = 'Tirer une boule verte n\'est pas certain : il n\'y a aucune boule verte dans le sac.'
VERTE_1N = 'Il n\'y a aucune boule verte dans le sac : aucun tirage ne donne une boule verte.'
VERTE_N = 'Tu as donné le nombre de boules : il n\'y a aucune boule verte dans le sac.'

modele('78dcb478', 1, tous({'c': R(0, 1), 'n': R(3, 12)}), [lambda t: 1 if t['c'] == 0 else 0], {0: [
    [('c==0', 'n', ROUGE_N), (None, '1', VERTE_1)],
    [('c==0', Fr('1', 'n'), ROUGE_1N), (None, Fr('1', 'n'), VERTE_1N)],
    [('c==0', '0', ROUGE_0), (None, 'n', VERTE_N)],
]}, formats={0: 'frac'})
# v7 (numérateur d'une probabilité ni certaine ni impossible) : case jugée par ses règles seules
# (`rulesSuffice`), où le générateur refuse toute erreur prévue — laissée sans erreur prévue.

# ---------------------------------------------------------------------------------------------
# 101cd4bd — probabilité simple (dé à a faces)
# ---------------------------------------------------------------------------------------------

NB_FACES = ('Tu as donné le nombre de faces : une probabilité, c\'est le nombre de cas favorables sur le nombre'
            ' de cas possibles.')
NUM_B = 'Tu as mis le nombre cherché en haut : en haut, c\'est le nombre de faces qui le portent.'
SIX = 'Ce dé n\'a pas $6$ faces : compte les cas possibles sur ce dé.'
ABSENT = 'Aucune face ne porte ce nombre : compte les faces qui le portent.'
CERTAIN_DE = 'Une probabilité de $1$, c\'est un évènement certain : ce nombre peut-il sortir sur ce dé ?'
PLUS_QUE_1_DE = 'Une probabilité ne dépasse jamais $1$ : compte les faces qui portent ce nombre.'
COMPTE_PAIRS = 'Tu as compté les faces paires : divise ce nombre par le nombre de faces.'
DEUX_EN_HAUT = 'Tu as mis $2$ en haut : en haut, c\'est le nombre de faces paires.'
UNE_PAIRE = 'Il y a plusieurs faces paires : compte-les toutes.'
COMPTE_MULT = 'Tu as compté les multiples : divise ce nombre par le nombre de faces.'
UN_SUR_B = 'Compte les multiples un par un sur ce dé : combien de faces sur combien ?'
NUM_B4 = 'Tu as mis ce nombre en haut : en haut, c\'est le nombre de faces qui sont des multiples.'
DES = (6, 8, 10, 12, 20)

modele('101cd4bd', 0, tous({'a': DES, 'b': R(1, 20)}, ok=lambda t: t['b'] <= t['a']), [lambda t: F(1, t['a'])],
       {0: [[(None, 'a', NB_FACES)], [('b!=1', Fr('b', 'a'), NUM_B), (None, 'a', NB_FACES)],
            [('a!=6 and a!=6*b', Fr('1', '6'), SIX), (None, 'a', NB_FACES)]]}, formats={0: 'frac'})
modele('101cd4bd', 1, tous({'a': DES, 'j': R(1, 3)}, lambda t: dict(t, b=t['a'] + t['j'])), [lambda t: 0],
       {0: [[(None, Fr('1', 'a'), ABSENT)], [(None, '1', CERTAIN_DE)], [(None, Fr('b', 'a'), PLUS_QUE_1_DE)]]},
       formats={0: 'frac'})
modele('101cd4bd', 2, tous({'a': DES}), [lambda t: F(1, 2)],
       {0: [[(None, Fr('a', '2'), COMPTE_PAIRS)], [(None, Fr('2', 'a'), DEUX_EN_HAUT)],
            [(None, Fr('1', 'a'), UNE_PAIRE)]]}, formats={0: 'frac'})
modele('101cd4bd', 3, tous({'a': DES, 'b': (3, 4, 5)}, lambda t: dict(t, c=(t['a'] - t['a'] % t['b']) // t['b'])),
       [lambda t: F(t['c'], t['a'])],
       {0: [[(None, 'c', COMPTE_MULT)], [('c*b!=a', Fr('1', 'b'), UN_SUR_B), (None, 'c', COMPTE_MULT)],
            [('b!=c', Fr('b', 'a'), NUM_B4), (None, 'c', COMPTE_MULT)]]}, formats={0: 'frac'})

# ---------------------------------------------------------------------------------------------
# 4290259a — fréquence
# ---------------------------------------------------------------------------------------------

ENVERS_F = 'Tu as écrit la fraction à l\'envers : le nombre de fois où le nombre sort va en haut.'
NB_FOIS = 'Tu as donné le nombre de fois où le nombre sort : divise-le par le nombre de lancers.'
PAR_FACES = 'Tu as divisé par le nombre de faces : la fréquence se calcule sur le nombre de lancers.'
ENVERS_FACE = 'Tu as écrit la fraction à l\'envers : le nombre de « face » va en haut.'
NB_FACE = 'Tu as donné le nombre de « face » : divise-le par le nombre de lancers.'
CHANCE = 'Une chance sur deux, c\'est la probabilité : la fréquence se calcule à partir des lancers.'
FACE_PAS_PILE = 'Tu as calculé la fréquence de « face » : on demande celle de « pile ».'
NB_PILE = 'Tu as donné le nombre de « pile » : divise-le par le nombre de lancers.'
ENVERS_PILE = 'Tu as écrit la fraction à l\'envers : le nombre de « pile » va en haut.'

E1_FREQ1 = [('c!=a', Fr('a', 'c'), ENVERS_F), (None, 'c', NB_FOIS)]
modele('4290259a', 0, tous({'a': R(4, 9), 'b': DES, 'c': R(1, 9), 'd': (1,)}, ok=lambda t: t['c'] <= t['a']),
       [lambda t: F(t['c'], t['a'])],
       {0: [E1_FREQ1, [('c*c!=a', 'c', NB_FOIS)] + E1_FREQ1, [('a!=b', Fr('c', 'b'), PAR_FACES)] + E1_FREQ1]},
       formats={0: 'frac'})
E1_FREQ2 = [('b!=a', Fr('a', 'b'), ENVERS_FACE), (None, 'b', NB_FACE)]
modele('4290259a', 1, tous({'a': R(4, 9), 'b': R(1, 9)}, ok=lambda t: t['b'] <= t['a']),
       [lambda t: F(t['b'], t['a'])],
       {0: [E1_FREQ2, [('b*b!=a', 'b', NB_FACE)] + E1_FREQ2, [('a!=2*b', Fr('1', '2'), CHANCE)] + E1_FREQ2]},
       formats={0: 'frac'})
E1_FREQ3 = [('a!=2*b', Fr('b', 'a'), FACE_PAS_PILE), (None, 'a-b', NB_PILE)]
modele('4290259a', 2, tous({'a': R(4, 9), 'b': R(1, 8)}, ok=lambda t: t['b'] <= t['a'] - 1),
       [lambda t: F(t['a'] - t['b'], t['a'])],
       {0: [E1_FREQ3, [(None, 'a-b', NB_PILE)], [('(a-b)*(a-b)!=a', Fr('a', 'a-b'), ENVERS_PILE)] + E1_FREQ3]},
       formats={0: 'frac'})

# ---------------------------------------------------------------------------------------------
# Préparation — 5081e180 (nombre d'issues), 07fdaf1b (… chances sur …)
# ---------------------------------------------------------------------------------------------

DE_5 = 'Tu as oublié une face : compte toutes les faces du dé.'
PIECE_1 = 'Tu as oublié une issue : la pièce peut tomber sur chacune de ses faces.'
SAC_BOULES = 'Tu as compté les boules : on note la couleur, une issue, c\'est une couleur.'
AUTRES_FACES = 'Tu as compté les faces qui ne conviennent pas : compte celles qui conviennent.'
UNE_DE_TROP = 'Tu as compté une face de trop : reprends les faces une par une.'
SUR_A = 'Tu as recopié le nombre de chances : « sur » compte toutes les faces du dé.'
SUR_5 = 'Tu as oublié une face : « sur » compte toutes les faces du dé.'
AUTRES_BOULES = 'Tu as compté les boules des autres couleurs : compte celles de la couleur demandée.'
AUTRE_COULEUR = 'Tu as compté les boules d\'une autre couleur : compte celles de la couleur demandée.'
COULEURS = 'Tu as compté les couleurs : « sur » compte toutes les boules du sac.'
SUR_AUTRES = 'Tu as oublié les boules de la couleur demandée : « sur » compte toutes les boules du sac.'

modele('5081e180', 0, tous({'k': R(0, 2), 'a': R(2, 5), 'b': R(2, 5), 'c': R(2, 5)},
                           lambda t: dict(t, n=(6, 2, 3)[t['k']])), [lambda t: t['n']],
       {0: [[('k==0', '5', DE_5), ('k==1', '1', PIECE_1), (None, 'a+b+c', SAC_BOULES)]]})
modele('07fdaf1b', 0, tous({'k': R(0, 2), 'N': R(2, 4)}, lambda t: dict(t, a=(3, 2, 6 - t['N'])[t['k']])),
       [lambda t: t['a'], lambda t: 6], {
           0: [[('a!=3', '6-a', AUTRES_FACES), (None, 'a+1', UNE_DE_TROP)], [(None, 'a+1', UNE_DE_TROP)]],
           1: [[(None, 'a', SUR_A)], [(None, '5', SUR_5)]]})
E1_SAC = [('T!=2*a', 'T-a', AUTRES_BOULES), (None, K('k', [(0, 'b'), (1, 'g'), (2, 'r')]), AUTRE_COULEUR)]
modele('07fdaf1b', 1, tous({'r': R(2, 8), 'b': R(2, 8), 'g': R(1, 6), 'k': R(0, 2)},
                           lambda t: dict(t, a=(t['r'], t['b'], t['g'])[t['k']], T=t['r'] + t['b'] + t['g']),
                           lambda t: t['T'] <= 20),
       [lambda t: t['a'], lambda t: t['T']], {
           0: [E1_SAC,
               [(ou(['k==0 and b!=a', 'k==1 and g!=a', 'k==2 and r!=a']), K('k', [(0, 'b'), (1, 'g'), (2, 'r')]),
                 AUTRE_COULEUR),
                (ou(['k==0 and g!=a', 'k==1 and r!=a', 'k==2 and b!=a']), K('k', [(0, 'g'), (1, 'r'), (2, 'b')]),
                 AUTRE_COULEUR)] + E1_SAC],
           1: [[(None, '3', COULEURS)], [('T-a!=3', 'T-a', SUR_AUTRES), (None, '3', COULEURS)]]})

# Écarts à la phase 0 où une coïncidence reste possible (garde trop longue) : dits dans le journal
RESIDUS = {('c382e240', 3): 'double entrée : deux cases de pluie égales (1 chance sur 801), garde > 500 caractères'}

# ---------------------------------------------------------------------------------------------
# Vérification et specs
# ---------------------------------------------------------------------------------------------


def juste(rep, v):
    return v in rep if isinstance(rep, set) else v == rep


def verifier():
    """Par tirage : aucune erreur n'égale la réponse, valeur répétée = même message, aucune valeur négative.
    Rend, par (modèle, variation, case, message, valeur), un tirage où la branche est prise."""
    temoins = {}
    total = 0
    for m in M:
        m['br'] = {ci: [ecrire(br)[1] for br in erreurs] for ci, erreurs in m['erreurs'].items()}
        n = ecarts = 0
        for t in m['tirages']():
            n += 1
            for ci, erreurs in m['br'].items():
                rep = m['reponses'][ci](t)
                vus = {}
                for ei, br in enumerate(erreurs):
                    i, v, msg = prise(br, t)
                    faute = None
                    if juste(rep, v):
                        faute = 'erreur = réponse'
                    elif v < 0:
                        faute = 'négatif'
                    elif v in vus and vus[v] != msg:
                        faute = 'doublon de message différent'
                    if faute:
                        assert m['residu'], (m['id8'], m['vi'] + 1, ci + 1, ei + 1, i, faute, t)
                        ecarts += 1
                        continue
                    if v not in vus:
                        temoins.setdefault((m['id8'], m['vi'], ci, msg, repr(br[i][1])), (t, v))
                    vus[v] = msg
        total += n
        extra = f' ; {ecarts} coïncidences ({ecarts / n:.2%})' if m['residu'] else ''
        print(f'{m["id8"]} v{m["vi"] + 1} : {n} tirages{extra}')
    print('erreurs vérifiées sur', total, 'tirages ;', len(temoins), 'branches à prouver')
    return temoins, total


def fr(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while x.denominator != 1:
        x *= 10
        n += 1
    s = str(x.numerator).rjust(n + 1, '0')
    return s[:-n] + '{,}' + s[-n:]


def ecrit(v, fmt):
    v = F(v)
    if fmt == 'frac' and v.denominator != 1:
        return f'\\frac{{{v.numerator}}}{{{v.denominator}}}'
    if fmt == 'dec':
        return fr(v)
    assert v.denominator == 1 or fmt == 'dec', v
    return str(v.numerator) if v.denominator == 1 else fr(v)


def specs(temoins):
    out = {}
    for (id8, vi, ci, msg, _), (t, v) in temoins.items():
        m = next(x for x in M if x['id8'] == id8 and x['vi'] == vi)
        reps = []
        for cj, r in enumerate(m['reponses']):
            fmt = m['formats'].get(cj, 'int')
            if cj == ci:
                reps.append(ecrit(v, fmt))
            else:
                rep = r(t)
                reps.append(ecrit(min(rep) if isinstance(rep, set) else rep, fmt))
        out.setdefault(id8, []).append({
            'description': 'Erreur prévue : ' + msg, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in t.items()},
            'answers': reps, 'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
    return out


temoins, total = verifier()
SPECS = specs(temoins)
os.makedirs(SORTIE, exist_ok=True)
ids = sorted({m['id8'] for m in M})
n_err = 0
for id8 in ids:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        source = json.load(f)
    mod_json = copy.deepcopy(source)
    for m in [x for x in M if x['id8'] == id8]:
        for ci, erreurs in m['erreurs'].items():
            blank = mod_json['variations'][m['vi']]['blanks'][ci]
            assert not blank.get('expectedErrors'), f'{id8} v{m["vi"] + 1} case {ci + 1} a déjà des erreurs'
            assert 'choices' not in blank, f'{id8} v{m["vi"] + 1} case {ci + 1} : case à choix'
            blank['expectedErrors'] = [ecrire(br)[0] for br in erreurs]
            n_err += len(erreurs)
    mod_json['testSpecs'] = mod_json.get('testSpecs', []) + SPECS.get(id8, [])
    # Contrôle : seuls `expectedErrors` des cases visées et les specs ajoutées changent
    temoin = copy.deepcopy(mod_json)
    temoin['testSpecs'] = temoin['testSpecs'][:len(source.get('testSpecs', []))]
    if 'testSpecs' not in source:
        del temoin['testSpecs']
    for m in [x for x in M if x['id8'] == id8]:
        for ci in m['erreurs']:
            del temoin['variations'][m['vi']]['blanks'][ci]['expectedErrors']
    assert temoin == source, f'{id8} : un autre champ a changé'
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(mod_json, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ids), 'modèles,', n_err, 'erreurs,', sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
