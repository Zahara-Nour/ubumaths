"""Ajoute les erreurs prévues (et leurs specs) à 6 modèles publiés repris dans les séries du chapitre
« Répéter une expérience : l'indépendance » de 1re générale (chantier series-1gen-independance),
exportés dans scripts/questions/1gen-series-independance-erreurs/.

Liste validée par David (phase 0, journal docs/wip/series-1gen-independance-progress.md). Seules les
cases listées changent : rien d'autre ne change dans les modèles, ni énoncés, ni variables, ni
conditions, ni corrections (les tirages déjà vus restent les mêmes).

Le juge compare la VALEUR. Dans chaque case, la première erreur écrite ne vaut jamais la bonne
réponse ; une erreur suivante qui peut valoir la bonne réponse, ou la valeur d'une autre erreur, sur un
tirage est écrite en chaîne `{{if:garde!=0|erreur|repli}}` : la garde est un produit de différences
(la condition refuse `||`), le repli est la valeur de la première erreur de la case (« doublon
inerte » : la première écrite l'emporte, son message est donné). La fonction `verifier` parcourt tous
les tirages de chaque case (variables et conditions du modèle) : erreur effective jamais égale à la
bonne réponse, erreurs non repliées jamais égales entre elles.

Idempotent : les `expectedErrors` des cases listées sont réécrites, les specs « Erreur prévue : » des
variations traitées sont remplacées ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-1gen-independance-erreurs.py scripts/questions/1gen-series-independance-erreurs
"""
import itertools
import json
import math
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


# --- Outils ----------------------------------------------------------------------------------------

def ev(expr):
    return '{{eval:' + expr + '}}'


def si(garde_, oui, non):
    return '{{if:' + garde_ + '!=0|' + oui + '|' + non + '}}'


def groupe(entier):
    t = str(entier)
    morceaux = []
    while len(t) > 3:
        morceaux.insert(0, t[-3:])
        t = t[:-3]
    morceaux.insert(0, t)
    return '\\,'.join(morceaux)


def nb(x):
    """Nombre tel que l'élève l'écrit : entier, décimal (virgule) ou fraction irréductible"""
    x = Fr(x)
    signe = '-' if x < 0 else ''
    x = abs(x)
    if x.denominator == 1:
        return signe + groupe(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        ent = x.numerator // x.denominator
        dec = f'{float(x - ent):.6f}'.rstrip('0')[2:]
        return f'{signe}{groupe(ent)}{{,}}{dec}'
    return f'{signe}\\frac{{{x.numerator}}}{{{x.denominator}}}'


class Err:
    """Une erreur prévue : `f` la calcule en Python (vérification), `expr` dans le langage des
    modèles ; `garde` (Python, chaîne du modèle) la replie sur la première erreur de la case."""

    def __init__(self, f, expr, message, label, garde=None):
        self.f, self.expr, self.message, self.label, self.garde = f, expr, message, label, garde


class Case:
    def __init__(self, vi, ci, juste, erreurs):
        self.vi, self.ci, self.juste, self.erreurs = vi, ci, juste, erreurs


def domaine(m, vi):
    """Tirages d'une variation : variables `a..b` ou `x|y|…`, conditions du modèle traduites."""
    noms, valeurs = [], []
    for v in m['variations'][vi]['variables']:
        ex = v['expression']
        if '..' in ex:
            a, b = ex.split('..')
            vals = list(range(int(a), int(b) + 1))
        else:
            vals = [Fr(x) for x in ex.split('|')]
        noms.append(v['name'])
        valeurs.append(vals)
    conds = []
    for c in m['variations'][vi].get('conditions') or []:
        py = (c.replace('!=', '§').replace('=', '==').replace('§', '!=')
              .replace('mod(', 'MOD(').replace('gcd(', 'GCD('))
        conds.append(py)
    out = []
    for combo in itertools.product(*valeurs):
        env = {k: Fr(x) for k, x in zip(noms, combo)}
        ctx = dict(env, MOD=lambda x, y: x % y, GCD=lambda x, y: math.gcd(int(x), int(y)))
        if all(eval(c, {}, ctx) for c in conds):
            out.append(env)
    if not out:
        raise SystemExit(f'aucun tirage pour v{vi + 1}')
    return out


def effectives(case, v):
    """Valeurs effectives des erreurs sur un tirage : une erreur gardée repliée prend la valeur de la
    première."""
    vals, repliees = [], []
    for k, x in enumerate(case.erreurs):
        if x.garde is not None and x.garde[0](v) == 0:
            vals.append(case.erreurs[0].f(v))
            repliees.append(True)
        else:
            vals.append(x.f(v))
            repliees.append(False)
    return vals, repliees


def verifier(id8, m, case):
    tirages = domaine(m, case.vi)
    for v in tirages:
        j = case.juste(v)
        vals, repliees = effectives(case, v)
        if j in vals:
            raise SystemExit(f'{id8} v{case.vi + 1} case {case.ci + 1} : erreur = bonne réponse pour {v}')
        actives = [x for x, r in zip(vals, repliees) if not r]
        if len(set(actives)) < len(actives):
            raise SystemExit(f'{id8} v{case.vi + 1} case {case.ci + 1} : deux erreurs égales pour {v}')
    print(f'{id8} v{case.vi + 1} case {case.ci + 1} : {len(tirages)} tirages vérifiés')
    return tirages


def tirage_des_specs(tirages, cases):
    """Premier tirage où aucune garde n'est repliée et dont les nombres restent courts."""
    for v in tirages:
        if all(x.garde is None or x.garde[0](v) != 0 for c in cases for x in c.erreurs):
            if all(len(nb(c.juste(v))) < 14 for c in cases):
                return v
    raise SystemExit('aucun tirage pour les specs')


# id8 → liste de Case
LOT = {}

# --- 22332630 : probabilité lue sur le tableau (v1, somme de deux dés) -----------------------------
M_22_QUATRE = "Tu as divisé par $4$ : le tableau compte $16$ issues, toutes équiprobables."
M_22_SEPT = ("Tu as pris les $7$ sommes possibles comme équiprobables : elles ne le sont pas. Compte les"
             " cases du tableau qui donnent cette somme.")
M_22_UNE = "Tu n'as compté qu'une case : compte toutes les cases du tableau qui donnent cette somme."
LOT['22332630'] = [Case(0, 0, lambda v: (4 - abs(v['d'])) / Fr(16), [
    Err(lambda v: (4 - abs(v['d'])) / Fr(4), ev('(4-abs(d))/4'), M_22_QUATRE, 'Divisé par 4'),
    Err(lambda v: Fr(1, 7), ev('1/7'), M_22_SEPT, 'Sommes équiprobables'),
    Err(lambda v: Fr(1, 16), ev('1/16'), M_22_UNE, 'Une seule case',
        (lambda v: (v['d'] - 3) * (v['d'] + 3), '(d-3)*(d+3)')),
])]

# --- 2f4f4ae0 : probabilité lue sur l'arbre ---------------------------------------------------------
M_2F_SOMME = "Tu as ajouté les probabilités des deux branches : le long d'un chemin, on les multiplie."
M_2F_UNE = ("Tu t'es arrêté à la première branche : multiplie par la probabilité de la branche qui"
            " suit.")
M_2F_MELE = ("Tu as mêlé les boules des deux urnes : chaque tirage se fait dans son urne ; multiplie les"
             " probabilités des deux branches.")
M_2F_CHEMIN = ("Tu n'as compté qu'un chemin : Inès peut réussir le penalty et manquer le lancer franc,"
               " ou l'inverse. Ajoute les deux chemins.")
M_2F_DEUX = "C'est la probabilité de réussir les deux tirs : on demande un seul tir réussi."
M_2F_AJOUT = ("Tu as ajouté les probabilités de réussite : suis les chemins de l'arbre où un seul tir"
              " est réussi.")
LOT['2f4f4ae0'] = [
    Case(0, 0, lambda v: v['r'] * v['b'] / ((v['r'] + v['v']) * (v['b'] + v['k'])), [
        Err(lambda v: v['r'] / (v['r'] + v['v']) + v['b'] / (v['b'] + v['k']),
            ev('r/(r+v)+b/(b+k)'), M_2F_SOMME, 'Somme des branches'),
        Err(lambda v: v['r'] / (v['r'] + v['v']), ev('r/(r+v)'), M_2F_UNE, 'Première branche seule'),
        Err(lambda v: v['r'] * v['b'] / (v['r'] + v['v'] + v['b'] + v['k']),
            ev('r*b/(r+v+b+k)'), M_2F_MELE, 'Urnes mêlées',
            # repli quand elle vaut la branche R seule, ou la somme des branches
            (lambda v: (v['b'] * (v['r'] + v['v']) - (v['r'] + v['v'] + v['b'] + v['k']))
             * (v['r'] * v['b'] * (v['r'] + v['v']) * (v['b'] + v['k'])
                - (v['r'] + v['v'] + v['b'] + v['k']) * (v['r'] * (v['b'] + v['k'])
                                                         + v['b'] * (v['r'] + v['v']))),
             '(b*(r+v)-(r+v+b+k))*(r*b*(r+v)*(b+k)-(r+v+b+k)*(r*(b+k)+b*(r+v)))')),
    ]),
    Case(1, 0, lambda v: (v['a'] * (10 - v['c']) + (10 - v['a']) * v['c']) / Fr(100), [
        Err(lambda v: v['a'] * (10 - v['c']) / Fr(100), ev('a*(10-c)/100'), M_2F_CHEMIN, 'Un seul chemin'),
        Err(lambda v: v['a'] * v['c'] / Fr(100), ev('a*c/100'), M_2F_DEUX, 'Deux tirs réussis',
            (lambda v: v['c'] - 5, '(c-5)')),
        Err(lambda v: (v['a'] + v['c']) / Fr(10), ev('(a+c)/10'), M_2F_AJOUT, 'Somme des réussites'),
    ]),
]

# --- 36010981 : réunion d'évènements indépendants ---------------------------------------------------
M_36_I_SOMME = ("Tu as ajouté les probabilités : pour deux évènements indépendants, la probabilité que"
                " les deux se réalisent est le produit des deux probabilités.")
M_36_I_ZERO = ("Tu as confondu indépendants et incompatibles : $A$ et $B$ peuvent se réaliser ensemble,"
               " la probabilité de $A\\cap B$ est le produit des deux probabilités.")
M_36_I_MIN = ("Tu as pris la plus petite des deux probabilités : la probabilité de $A\\cap B$ est le"
              " produit des deux.")
M_36_U_SOMME = ("Tu as oublié de retirer la probabilité de $A\\cap B$ : elle est comptée deux fois dans la"
                " somme.")
M_36_U_PROD = "C'est la probabilité de $A\\cap B$ : on demande celle de $A\\cup B$."
M_36_U_NI = ("C'est la probabilité que ni $A$ ni $B$ ne se réalise : $A\\cup B$ en est le contraire.")


def cases_36(vi, PA, PB, ea, eb, garde_un):
    """PA, PB : fonctions ; ea, eb : leurs écritures dans le langage des modèles ; garde_un : repli de
    « ni A ni B » quand elle vaut la bonne réponse, la somme ou le produit."""
    return [
        Case(vi, 0, lambda v: PA(v) * PB(v), [
            Err(lambda v: PA(v) + PB(v), ev(f'{ea}+{eb}'), M_36_I_SOMME, 'Somme'),
            Err(lambda v: Fr(0), ev('0'), M_36_I_ZERO, 'Incompatibles'),
            Err(lambda v: min(PA(v), PB(v)), ev(f'min({ea},{eb})'), M_36_I_MIN, 'Plus petite'),
        ]),
        Case(vi, 1, lambda v: PA(v) + PB(v) - PA(v) * PB(v), [
            Err(lambda v: PA(v) + PB(v), ev(f'{ea}+{eb}'), M_36_U_SOMME, 'Intersection pas retirée'),
            Err(lambda v: PA(v) * PB(v), ev(f'({ea})*({eb})'), M_36_U_PROD, 'Intersection'),
            Err(lambda v: (1 - PA(v)) * (1 - PB(v)), ev(f'(1-{ea})*(1-{eb})'), M_36_U_NI, 'Ni A ni B',
                garde_un),
        ]),
    ]


def garde_ni(n, s_, p_, fn, fs, fp):
    """Garde de « ni A ni B », en entiers (tout multiplié par le dénominateur commun) : N = ni A ni
    B, S = somme, P = produit ; N − (S − P), N − S, N − P."""
    return (lambda v: (fn(v) - fs(v) + fp(v)) * (fn(v) - fs(v)) * (fn(v) - fp(v)),
            f'({n}-({s_})+{p_})*({n}-({s_}))*({n}-{p_})')


GARDE_36_V1 = garde_ni('(10-a)*(10-b)', '10*a+10*b', 'a*b',
                       lambda v: (10 - v['a']) * (10 - v['b']), lambda v: 10 * v['a'] + 10 * v['b'],
                       lambda v: v['a'] * v['b'])
GARDE_36_V2 = garde_ni('(q-p)*(s-r)', 'p*s+r*q', 'p*r',
                       lambda v: (v['q'] - v['p']) * (v['s'] - v['r']),
                       lambda v: v['p'] * v['s'] + v['r'] * v['q'], lambda v: v['p'] * v['r'])
LOT['36010981'] = (cases_36(0, lambda v: v['a'] / Fr(10), lambda v: v['b'] / Fr(10), 'a/10', 'b/10',
                            GARDE_36_V1)
                   + cases_36(1, lambda v: v['p'] / v['q'], lambda v: v['r'] / v['s'], 'p/q', 'r/s',
                              GARDE_36_V2))

# --- 4bd92a32 : marche aléatoire --------------------------------------------------------------------
M_4B_3P = ("Tu as multiplié la probabilité par $3$ : le pion avance aux trois étapes, on multiplie trois"
           " fois cette probabilité.")
M_4B_UNE = "C'est la probabilité d'avancer une seule fois : le pion doit avancer aux trois étapes."
M_4B_HUIT = ("Les huit chemins ne sont pas équiprobables : avancer et reculer n'ont pas la même"
             " probabilité. Multiplie le long du chemin.")
M_4B_UN_CHEMIN = ("Tu n'as compté qu'un chemin : le recul peut avoir lieu à la première, à la deuxième ou"
                  " à la troisième étape.")
M_4B_TROIS_HUIT = ("Les chemins ne sont pas équiprobables : multiplie les probabilités le long de chaque"
                   " chemin, puis ajoute.")
M_4B_INVERSE = "Pour arriver en $1$, le pion avance deux fois et recule une fois, pas l'inverse."
M_4B_ALLER = "Tu n'as compté qu'un chemin : avancer puis reculer, ou reculer puis avancer."
M_4B_DEMI = ("Avancer et reculer n'ont pas la même probabilité : multiplie le long de chaque chemin, puis"
             " ajoute.")
M_4B_MEME = ("Deux pas dans le même sens éloignent le pion de $O$ : il faut un pas dans chaque sens.")
K5 = (lambda v: v['k'] - 5, '(k-5)')
q = lambda v: v['k'] / Fr(10)  # noqa: E731
LOT['4bd92a32'] = [
    Case(0, 0, lambda v: q(v) ** 3, [
        Err(lambda v: 3 * q(v), ev('3*k/10'), M_4B_3P, 'Trois fois p'),
        Err(lambda v: q(v), ev('k/10'), M_4B_UNE, 'Une seule étape'),
        Err(lambda v: Fr(1, 8), ev('1/8'), M_4B_HUIT, 'Chemins équiprobables', K5),
    ]),
    Case(1, 0, lambda v: 3 * q(v) ** 2 * (1 - q(v)), [
        Err(lambda v: q(v) ** 2 * (1 - q(v)), ev('k^2*(10-k)/1000'), M_4B_UN_CHEMIN, 'Un seul chemin'),
        Err(lambda v: Fr(3, 8), ev('3/8'), M_4B_TROIS_HUIT, 'Chemins équiprobables', K5),
        Err(lambda v: 3 * q(v) * (1 - q(v)) ** 2, ev('3*k*(10-k)^2/1000'), M_4B_INVERSE,
            'Deux reculs', K5),
    ]),
    Case(2, 0, lambda v: 2 * q(v) * (1 - q(v)), [
        Err(lambda v: q(v) * (1 - q(v)), ev('k*(10-k)/100'), M_4B_ALLER, 'Un seul chemin'),
        Err(lambda v: Fr(1, 2), ev('1/2'), M_4B_DEMI, 'Chemins équiprobables', K5),
        Err(lambda v: q(v) ** 2 + (1 - q(v)) ** 2, ev('(k^2+(10-k)^2)/100'), M_4B_MEME,
            'Même sens', K5),
    ]),
]

# --- 82e6baff : tableau de deux épreuves (v2, quatre cases) -----------------------------------------
M_82_SOMME = ("Tu as ajouté les deux totaux : $A$ et $B$ sont indépendants, la case est le produit du"
              " total de sa ligne et du total de sa colonne.")
M_82_LIGNE = ("Tu as recopié le total de la ligne : la case est ce total multiplié par le total de sa"
              " colonne.")
M_82_MOITIE = ("Tu as partagé le total de la ligne en deux : la case est le produit du total de sa ligne"
               " et du total de sa colonne.")


def case_82(ci, lig, col, el, ec):
    return Case(1, ci, lambda v: lig(v) * col(v), [
        Err(lambda v: lig(v) + col(v), ev(f'{el}+{ec}'), M_82_SOMME, 'Somme des totaux'),
        Err(lig, ev(el), M_82_LIGNE, 'Total de la ligne'),
        Err(lambda v: lig(v) / 2, ev(f'({el})/2'), M_82_MOITIE, 'Moitié de la ligne',
            (lambda v: v['c'] - 5, '(c-5)')),
    ])


A_ = lambda v: v['a'] / Fr(10)  # noqa: E731
NA = lambda v: 1 - v['a'] / Fr(10)  # noqa: E731
B_ = lambda v: v['c'] / Fr(10)  # noqa: E731
NB = lambda v: 1 - v['c'] / Fr(10)  # noqa: E731
LOT['82e6baff'] = [case_82(0, A_, B_, 'a/10', 'c/10'), case_82(1, A_, NB, 'a/10', '1-c/10'),
                   case_82(2, NA, B_, '1-a/10', 'c/10'), case_82(3, NA, NB, '1-a/10', '1-c/10')]

# --- fe6f5606 : arbre de deux épreuves --------------------------------------------------------------
M_FE_EFF = ("Tu as donné un nombre de boules : la branche porte une probabilité, ce nombre divisé par le"
            " nombre de boules de l'urne.")
M_FE_MELE = ("Tu as divisé par le nombre de boules des deux urnes : chaque tirage se fait dans son"
             " urne.")
M_FE_DEMI = ("Les deux couleurs n'ont pas le même nombre de boules : elles ne sont pas"
             " équiprobables.")
M_FE_AUTRE = ("Tu as divisé par le nombre de boules de l'autre couleur : divise par le nombre total de"
              " boules de l'urne $U_2$.")
M_FE_FB_L = ("Tu as pris le complément de la probabilité du lancer franc : la branche du penalty manqué"
             " porte $1$ moins la probabilité de réussir le penalty.")
M_FE_FB_F = ("Tu as recopié la probabilité de réussir le penalty : la branche du penalty manqué porte $1$"
             " moins cette probabilité.")
M_FE_FB_DEMI = ("Réussir et manquer le penalty n'ont pas la même probabilité : la branche du penalty"
                " manqué porte $1$ moins celle de la réussite.")
M_FE_L_DEUX = ("C'est la probabilité de réussir les deux tirs : la branche porte seulement la probabilité"
               " de réussir le lancer franc.")
M_FE_L_F = "C'est la probabilité de réussir le penalty : sur cette branche, on met celle du lancer franc."
M_FE_L_RATE = "C'est la probabilité de manquer le lancer franc : cette branche est celle de la réussite."
M_FE_LB_DEUX = ("C'est la probabilité de manquer les deux tirs : la branche porte seulement la probabilité"
                " de manquer le lancer franc.")
M_FE_LB_F = ("C'est la probabilité de manquer le penalty : sur cette branche, on met celle de manquer le"
             " lancer franc.")
M_FE_LB_OK = "C'est la probabilité de réussir le lancer franc : cette branche est celle de l'échec."
TOT = lambda v: v['r'] + v['v'] + v['b'] + v['k']  # noqa: E731
GARDE_C5 = (lambda v: (v['c'] - 5) * (v['a'] + v['c'] - 10), '(c-5)*(a+c-10)')
LOT['fe6f5606'] = [
    Case(0, 0, lambda v: v['v'] / (v['r'] + v['v']), [
        Err(lambda v: v['v'], ev('v'), M_FE_EFF, 'Effectif'),
        Err(lambda v: v['v'] / TOT(v), ev('v/(r+v+b+k)'), M_FE_MELE, 'Urnes mêlées'),
        Err(lambda v: Fr(1, 2), ev('1/2'), M_FE_DEMI, 'Équiprobables',
            (lambda v: 2 * v['v'] - TOT(v), '2*v-(r+v+b+k)')),
    ]),
    Case(0, 1, lambda v: v['b'] / (v['b'] + v['k']), [
        Err(lambda v: v['b'], ev('b'), M_FE_EFF, 'Effectif'),
        Err(lambda v: v['b'] / TOT(v), ev('b/(r+v+b+k)'), M_FE_MELE, 'Urnes mêlées'),
        Err(lambda v: v['b'] / v['k'], ev('b/k'), M_FE_AUTRE, "Divisé par l'autre couleur",
            (lambda v: v['k'] - 1, '(k-1)')),
    ]),
    Case(0, 2, lambda v: v['k'] / (v['b'] + v['k']), [
        Err(lambda v: v['k'], ev('k'), M_FE_EFF, 'Effectif'),
        Err(lambda v: v['k'] / TOT(v), ev('k/(r+v+b+k)'), M_FE_MELE, 'Urnes mêlées'),
        Err(lambda v: v['k'] / v['b'], ev('k/b'), M_FE_AUTRE, "Divisé par l'autre couleur",
            (lambda v: v['b'] - 1, '(b-1)')),
    ]),
    Case(1, 0, lambda v: 1 - v['a'] / Fr(10), [
        Err(lambda v: 1 - v['c'] / Fr(10), ev('1-c/10'), M_FE_FB_L, 'Complément du lancer franc'),
        Err(lambda v: v['a'] / Fr(10), ev('a/10'), M_FE_FB_F, 'Penalty recopié',
            (lambda v: (v['a'] - 5) * (v['a'] + v['c'] - 10), '(a-5)*(a+c-10)')),
        Err(lambda v: Fr(1, 2), ev('1/2'), M_FE_FB_DEMI, 'Équiprobables',
            (lambda v: (v['a'] - 5) * (v['c'] - 5), '(a-5)*(c-5)')),
    ]),
    Case(1, 1, lambda v: v['c'] / Fr(10), [
        Err(lambda v: v['a'] * v['c'] / Fr(100), ev('a*c/100'), M_FE_L_DEUX, 'Deux tirs réussis'),
        Err(lambda v: v['a'] / Fr(10), ev('a/10'), M_FE_L_F, 'Penalty'),
        Err(lambda v: 1 - v['c'] / Fr(10), ev('1-c/10'), M_FE_L_RATE, 'Lancer franc manqué', GARDE_C5),
    ]),
    Case(1, 2, lambda v: 1 - v['c'] / Fr(10), [
        Err(lambda v: (1 - v['a'] / Fr(10)) * (1 - v['c'] / Fr(10)), ev('(1-a/10)*(1-c/10)'),
            M_FE_LB_DEUX, 'Deux tirs manqués'),
        Err(lambda v: 1 - v['a'] / Fr(10), ev('1-a/10'), M_FE_LB_F, 'Penalty manqué'),
        Err(lambda v: v['c'] / Fr(10), ev('c/10'), M_FE_LB_OK, 'Lancer franc réussi', GARDE_C5),
    ]),
]

# --- Messages des specs tels que le juge les rend --------------------------------------------------
# Recopiés du message « obtenu » de `pnpm question:specs` : (id8, label) → message.
OBTENUS = {}


# --- Écriture ----------------------------------------------------------------------------------------

def ecrire(chemin, m):
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


for id8, cases in LOT.items():
    chemin = os.path.join(DOSSIER, id8 + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    traitees = {c.vi for c in cases}
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp.get('variationIndex', 0) in traitees)]
    nouvelles = []
    total = 0
    par_vi = {}
    for c in cases:
        par_vi.setdefault(c.vi, []).append(c)
    for vi, cs in par_vi.items():
        tirages = None
        for c in cs:
            tirages = verifier(id8, m, c)
        v = tirage_des_specs(tirages, cs)
        nb_cases = len(m['variations'][vi]['blanks'])
        justes = [None] * nb_cases
        for c in cs:
            justes[c.ci] = nb(c.juste(v))
        if None in justes:
            raise SystemExit(f'{id8} v{vi + 1} : toutes les cases doivent être traitées pour les specs')
        variables = {k: (str(x.numerator) if x.denominator == 1 else str(float(x))) for k, x in v.items()}
        for c in cs:
            case = m['variations'][vi]['blanks'][c.ci]
            if 'pool' in case:
                raise SystemExit(f'{id8} v{vi + 1} case {c.ci + 1} : case choix')
            erreurs = []
            for x in c.erreurs:
                ans = x.expr if x.garde is None else si(x.garde[1], x.expr, c.erreurs[0].expr)
                if len(ans) > 500 or len(x.message) > 500 or len(x.label) > 80:
                    raise SystemExit(f'{id8} v{vi + 1} case {c.ci + 1} : erreur trop longue ({x.label})')
                erreurs.append({'answer': ans, 'message': x.message, 'label': x.label})
                answers = list(justes)
                answers[c.ci] = nb(x.f(v))
                message = OBTENUS.get((id8, x.label), x.message)
                nouvelles.append({'description': PREFIXE + x.label + f' (case {c.ci + 1})',
                                  'variationIndex': vi, 'variables': variables, 'answers': answers,
                                  'expected': {'status': 'incorrect', 'expectedErrorMessage': message}})
            case['expectedErrors'] = erreurs
            total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    ecrire(chemin, m)
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
