"""Ajoute les erreurs prévues (et leurs specs) aux 8 modèles publiés repris dans les séries du
chantier series-seconde-signe, exportés dans scripts/questions/2-series-signe-publies/.

Seules les variations listées par le professeur en reçoivent, et seulement sur les cases d'écriture :
cases `S = ?`, valeur interdite, et valeurs de x des tableaux de signes à compléter (`?{{ra}}` dans la
ligne `domain:` d'un bloc ```variation). Les cases de signe et de marque (`?+`, `?z`, `?||`, `?rien`)
n'en reçoivent pas (le générateur les refuse). Rien d'autre ne change : ni variables, ni conditions, ni
énoncés (les tirages déjà vus restent les mêmes).

Tableau de signes : une variation dont toutes les cases viennent du tableau n'a pas de `blanks`. Pour
porter une erreur prévue, elle reçoit `blanks` de la longueur du tableau (une entrée par case, dans
l'ordre de lecture), chaque entrée `expectedAnswer: ''` (la réponse vient du tableau ; le générateur
refuse une autre valeur) ; seules les cases valeur portent `expectedErrors`.

Ensembles de solutions (inéquations) : chaque erreur est calculée par branche du tirage (signe du
coefficient dominant, symbole, ordre des racines) sur un modèle des ensembles (intervalles ouverts et
points), puis écrite en `{{if:…}}` imbriqués. Dans chaque branche, une erreur qui ne s'applique pas
(« un seul intervalle » quand S n'en a qu'un) ou qui vaudrait la réponse ou une erreur écrite avant elle
prend la suivante de sa liste de repli ; à défaut, la première qui ne vaut pas la réponse (doublon
inerte : la première écrite l'emporte, son message est donné ; le script les compte).

Valeurs isolées (cases de valeur, ensembles finis) : chaîne `{{if:garde!=0|erreur|repli}}`, la garde
est un produit (la condition refuse `||`).

Vérifié sur les tirages du modèle (générateur et juge de l'appli) par le script de parcours du
chantier : 0 collision, chaque erreur déclenche son message ou est un doublon de repli.

Idempotent : les `expectedErrors` des cases listées sont réécrites, et seules ses propres specs d'un
passage précédent sont remplacées (préfixe « Erreur prévue : ») ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-seconde-signe-publies.py scripts/questions/2-series-signe-publies
"""
import json
import os
import re
import sys
from fractions import Fraction as Fr
from itertools import product

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


# --- Outils ----------------------------------------------------------------------------------------

def e(answer, message, label, specs):
    return {'answer': answer, 'message': message, 'label': label, 'specs': specs}


def chaine(*options):
    """Erreur gardée : options (garde, réponse, message), la dernière sans garde ; message None =
    celui de l'option précédente (repli en doublon inerte, son message n'est jamais lu)"""
    *gardees, (_, rep, msg) = options
    for garde, r, m in reversed(gardees):
        rep = f'{{{{if:{garde}!=0|{r}|{rep}}}}}'
        if msg is None or msg == m:
            msg = m
        else:
            msg = f'{{{{if:{garde}!=0|{m}|{msg}}}}}'
    return rep, msg


# Messages réécrits par le juge (formules espacées) : la spec attend le message obtenu
REECRITURES = [('$A(x)$', '$A \\left( x \\right)$'), ('$B(x)$', '$B \\left( x \\right)$'),
               ('$A(0)=0$', '$A \\left( 0 \\right) = 0$'), ('$a=bx$', '$a = b x$'), ('$x=ab$', '$x = a b$')]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': obtenu(message)}}


def nb(x):
    """Nombre rationnel en LaTeX : entier ou fraction irréductible"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def ens(*valeurs):
    return '\\{' + ';'.join(nb(v) for v in valeurs) + '\\}'


def sg(x):
    return 1 if x > 0 else -1


# --- Tableaux de signes : réponses complètes d'une spec ----------------------------------------------

def ligne(points, signe, marques):
    """Cases d'une ligne `sign:` dans l'ordre de lecture : intervalle, point, intervalle…
    signe(x) → ±1 ; marques : point → 'z', '||' ou 'rien'"""
    cases = []
    bornes = [points[0] - 1] + [(points[k] + points[k + 1]) / 2 for k in range(len(points) - 1)] \
        + [points[-1] + 1]
    for k, milieu in enumerate(bornes):
        cases.append('+' if signe(milieu) > 0 else '-')
        if k < len(points):
            cases.append(marques.get(points[k], 'rien'))
    return cases


def affine(a, r):
    return lambda x: sg(a * (x - r))


def tableau_produit(lignes_facteurs, quotient=False):
    """lignes_facteurs : [(a, r)] facteurs a(x − r) ; la dernière ligne est le produit (ou le quotient
    du premier par le second). Rend (valeurs triées, cases)."""
    points = sorted({r for _, r in lignes_facteurs})
    cases = [nb(p) for p in points]
    for a, r in lignes_facteurs:
        cases += ligne(points, affine(a, r), {r: 'z'})

    def total(x):
        v = 1
        for a, r in lignes_facteurs:
            v *= sg(a * (x - r))
        return v
    marques = {r: 'z' for _, r in lignes_facteurs}
    if quotient:
        marques[lignes_facteurs[1][1]] = '||'
    cases += ligne(points, total, marques)
    return cases


def avec(cases, k, reponse):
    c = list(cases)
    c[k] = reponse
    return c


# --- Ensembles de solutions : modèle par branches ---------------------------------------------------
# Un ensemble est un vecteur de booléens [I0, P1, I1, P2, I2, …] (intervalles ouverts et points, dans
# l'ordre), écrit avec les noms des points ('{{ra}}') ou leurs valeurs (specs).

STRICT = {'<': True, '<=': False, '>': True, '>=': False}
OPPOSE = {'<': '>', '>': '<', '<=': '>=', '>=': '<='}
AUTRE_LARGEUR = {'<': '<=', '<=': '<', '>': '>=', '>=': '>'}
SYMBOLES = ['<', '<=', '>', '>=']   # s = 0, 1, 2, 3 dans les modèles


def motif(n, facteurs, signe_dominant):
    """Signes sur les n + 1 intervalles : à droite, le signe dominant ; à gauche de chaque point, on
    change de signe s'il est de multiplicité impaire. facteurs : {indice du point: multiplicité}"""
    signes = [0] * (n + 1)
    signes[n] = signe_dominant
    for k in range(n - 1, -1, -1):
        signes[k] = signes[k + 1] * (-1 if facteurs[k] % 2 else 1)
    return signes


def solution(n, signes, zeros, symbole):
    """zeros : indices des points où l'expression vaut 0 (les autres sont interdits)"""
    v = []
    for k in range(n + 1):
        bon = signes[k] < 0 if symbole in ('<', '<=') else signes[k] > 0
        v.append(bon)
        if k < n:
            v.append((not STRICT[symbole]) and k in zeros)
    return v


def composantes(v):
    """[(début, fin)] des suites de cases retenues"""
    res, debut = [], None
    for i, x in enumerate(v + [False]):
        if x and debut is None:
            debut = i
        if not x and debut is not None:
            res.append((debut, i - 1))
            debut = None
    return res


def ecrire(v, noms):
    """Ensemble en LaTeX, à la façon des réponses attendues des modèles"""
    comp = composantes(v)
    if not comp:
        return '\\varnothing'
    if comp == [(0, len(v) - 1)]:
        return ']-\\infty;+\\infty['
    morceaux = []
    for d, f in comp:
        if d == f and d % 2 == 1:
            morceaux.append(f'\\{{ {noms[d // 2]} \\}}')
            continue
        gauche = ']-\\infty' if d == 0 else (f']{noms[d // 2 - 1]}' if d % 2 == 0 else f'[{noms[d // 2]}')
        droite = '+\\infty[' if f == len(v) - 1 else (f'{noms[f // 2]}[' if f % 2 == 0 else f'{noms[f // 2]}]')
        morceaux.append(f'{gauche};{droite}')
    return '\\cup'.join(morceaux)


def ecrire_spec(v, valeurs):
    """Même écriture, avec les nombres (réponse tapée par l'élève : sans espaces)"""
    return ecrire(v, [nb(x) for x in valeurs]).replace('\\{ ', '\\{').replace(' \\}', '\\}')


# Générateurs d'erreurs : contexte → vecteur, ou None quand l'erreur ne s'applique pas à la branche.
# ctx : n, signes, zeros, interdits, symbole, juste, et selon le modèle carre (point d'un facteur
# carré au numérateur), signes_sans_carre (le carré lu comme un facteur ordinaire), interdit_double.

def g_oppose(c):
    return solution(c['n'], c['signes'], c['zeros'], OPPOSE[c['symbole']])


def g_largeur(c):
    return solution(c['n'], c['signes'], c['zeros'], AUTRE_LARGEUR[c['symbole']])


def g_interdite_fermee(c):
    """Large : valeur interdite gardée ; stricte : tous les crochets fermés"""
    v = list(c['juste'])
    pts = c['interdits'] if not STRICT[c['symbole']] else list(range(c['n']))
    for k in pts:
        if v[2 * k] or v[2 * k + 2]:
            v[2 * k + 1] = True
    return v


def g_un_intervalle(c):
    comp = composantes(c['juste'])
    if len(comp) < 2:
        return None
    d, f = comp[0]
    return [d <= i <= f for i in range(len(c['juste']))]


def g_complementaire(c):
    return [not x for x in c['juste']]


def g_point_isole(c):
    """Point du carré : oublié s'il est isolé (large), gardé dans l'intervalle (stricte)"""
    k = c['carre']
    v = list(c['juste'])
    voisins = v[2 * k] or v[2 * k + 2]
    if v[2 * k + 1] and not voisins:
        v[2 * k + 1] = False
        return v
    if not v[2 * k + 1] and v[2 * k] and v[2 * k + 2]:
        v[2 * k + 1] = True
        return v
    return None


def g_interdite_gardee(c):
    """Valeur interdite (carré au dénominateur) laissée dans l'intervalle"""
    k = c['interdit_double']
    v = list(c['juste'])
    if not v[2 * k + 1] and v[2 * k] and v[2 * k + 2]:
        v[2 * k + 1] = True
        return v
    return None


def arbre(dims, feuille, choisi=None):
    """`{{if:…}}` imbriqués sur les dimensions [(conditions, valeurs)] ; feuille(branche) → texte.
    conditions[i] : la condition vraie pour valeurs[i] (la dernière valeur n'en a pas besoin)."""
    choisi = choisi or {}
    if not dims:
        return feuille(choisi)
    (nom, conds, valeurs), reste = dims[0], dims[1:]
    textes = [arbre(reste, feuille, {**choisi, nom: val}) for val in valeurs]
    if len(set(textes)) == 1:
        return textes[0]
    res = textes[-1]
    for cond, t in reversed(list(zip(conds, textes[:-1]))):
        res = t if t == res else f'{{{{if:{cond}|{t}|{res}}}}}'
    return res


DOUBLONS = []   # (modèle, variation, erreur, part des branches) — doublons inertes


def erreurs_ensemble(id8, vi, dims, contexte, slots):
    """slots : [(label, [(générateur, message), …])], message = texte ou fonction du contexte.
    Rend, par slot : (label, réponse en `{{if}}`, message en `{{if}}`, choix par branche)."""
    noms_dims = [d[0] for d in dims]
    branches = [dict(zip(noms_dims, vals)) for vals in product(*[d[2] for d in dims])]
    choix = {}   # (slot, branche) → ((vecteur, message, rang de l'option, doublon), contexte)
    for b in branches:
        c = contexte(b)
        c['juste'] = solution(c['n'], c['signes'], c['zeros'], c['symbole'])
        deja = [c['juste']]
        for i, (label, options) in enumerate(slots):
            retenu = None
            # 1er passage : une option distincte de la réponse et des erreurs déjà écrites ;
            # 2e : distincte de la réponse seulement (doublon inerte)
            for passe in (0, 1):
                for rang, (gen, msg) in enumerate(options):
                    v = gen(c)
                    if v is None or v == c['juste'] or (passe == 0 and v in deja):
                        continue
                    retenu = (v, msg(c) if callable(msg) else msg, rang, passe == 1)
                    break
                if retenu:
                    break
            if retenu is None:
                raise SystemExit(f'{id8} v{vi} : aucune option pour « {label} » dans {b}')
            deja.append(retenu[0])
            choix[(i, tuple(sorted(b.items())))] = (retenu, c)
    res = []
    for i, (label, _) in enumerate(slots):
        def rep(b, i=i):
            (v, _, _, _), c = choix[(i, tuple(sorted(b.items())))]
            return ecrire(v, c['noms'])

        def msg(b, i=i):
            return choix[(i, tuple(sorted(b.items())))][0][1]
        doublons = [b for b in branches if choix[(i, tuple(sorted(b.items())))][0][3]]
        if doublons:
            DOUBLONS.append((id8, f'v{vi}', label, f'{len(doublons)}/{len(branches)} branches'))
        res.append((label, arbre(dims, rep), arbre(dims, msg), choix, i, branches))
    return res


def specs_ensemble(vi, err, echantillon, valeurs_points):
    """Une spec par (option, message) retenus, à la première branche où ils le sont hors doublon"""
    label, _, _, choix, i, branches = err
    vues, specs = set(), []
    for b in branches:
        (v, m, rang, doublon), c = choix[(i, tuple(sorted(b.items())))]
        if doublon or (rang, m) in vues:
            continue
        vues.add((rang, m))
        variables = echantillon(b)
        rep = ecrire_spec(v, valeurs_points(b, variables))
        desc = label + ' — ' + ', '.join(f'{k}={x}' for k, x in sorted(b.items()))
        specs.append(s(vi, variables, rep, m, desc))
    return specs


def ensemble(id8, vi, dims, contexte, slots, echantillon, valeurs_points, messages=None):
    """messages : {slot: (message en `{{if}}` écrit à la main, plus court, fonction branche → message
    qu'il donne)} ; vérifié égal, branche par branche, au message retenu"""
    out = []
    for err in erreurs_ensemble(id8, vi, dims, contexte, slots):
        label, rep, msg, choix, i, branches = err
        if messages and i in messages:
            msg, donne = messages[i]
            for b in branches:
                attendu = choix[(i, tuple(sorted(b.items())))][0][1]
                if donne(b) != attendu:
                    raise SystemExit(f'{id8} v{vi} slot {i} : message écrit à la main faux pour {b}')
        out.append(e(rep, msg, label, specs_ensemble(vi, err, echantillon, valeurs_points)))
    return out


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- Messages communs : valeur qui annule une expression du premier degré ---------------------------
M_SIG = ("Vérifie le signe : résous l'équation « expression $=0$ » ; le terme constant change de signe"
         " en passant dans l'autre membre.")
M_INV = ("Tu as inversé le quotient : on divise l'opposé du terme constant par le coefficient de $x$,"
         " pas l'inverse.")
M_INVS = ("Tu as inversé le quotient et oublié le signe : la valeur qui annule est l'opposé du terme"
          " constant divisé par le coefficient de $x$.")
M_ORD = "Range les valeurs dans l'ordre croissant : de gauche à droite, la plus petite d'abord."


def racine(r, vi, variables, cases, k):
    """Trois erreurs sur la case k (valeur qui annule {{r}}) ; si r = ±1, 1/r vaut ±r : repli sur −r"""
    rv = int(variables[r]) if r in variables else None
    return [
        e(f'{{{{eval:-({r})}}}}', M_SIG, 'Signe (b/a)',
          [s(vi, variables, avec(cases, k, nb(-rv)), M_SIG, f'{r} : b/a')]),
        e(*chaine((f'({r})*({r})-1', f'{{{{eval:1/({r})}}}}', M_INV), (None, f'{{{{eval:-({r})}}}}', None)),
          'Quotient inversé (−a/b)', [s(vi, variables, avec(cases, k, nb(Fr(1, rv))), M_INV, f'{r} : −a/b')]),
        e(*chaine((f'({r})*({r})-1', f'{{{{eval:-1/({r})}}}}', M_INVS), (None, f'{{{{eval:-({r})}}}}', None)),
          'Quotient inversé et signe (a/b)',
          [s(vi, variables, avec(cases, k, nb(Fr(-1, rv))), M_INVS, f'{r} : a/b')]),
    ]


# --- 0f673c27 : tableau de signes de ax + b (v0) et b + ax (v1) --------------------------------------
def cases_affine(a, r):
    return [nb(r)] + ligne([r], affine(a, r), {r: 'z'})


V_0F0 = {'a': 2, 'r': 3}
V_0F1 = {'a': -3, 'r': 2}
LOT['0f673c27'] = [
    (0, 0, racine('r', 0, V_0F0, cases_affine(2, 3), 0)),
    (1, 0, racine('r', 1, V_0F1, cases_affine(-3, 2), 0)),
]


# --- f0163416 : tableau de signes d'un produit ------------------------------------------------------
# v0 (ra < rb) et v1 (rb < ra) : case de chaque valeur ; v3 : k(ax + b) ; v4, v5 : x(cx + d) ;
# v6 : droites lues sur un graphique.
def cases_prod(a, ra, c, rb):
    return tableau_produit([(a, ra), (c, rb)])


V_F00 = {'a': 2, 'ra': -2, 'c': -1, 'rb': 3}
V_F01 = {'a': 2, 'ra': 3, 'c': -1, 'rb': -2}
C_F00 = cases_prod(2, -2, -1, 3)
C_F01 = cases_prod(2, 3, -1, -2)
V_F03 = {'k': -3, 'a': 2, 'ra': 2}
C_F03 = [nb(2)] + ligne([2], lambda x: -1, {}) + ligne([2], affine(2, 2), {2: 'z'}) \
    + ligne([2], affine(-6, 2), {2: 'z'})
V_F04 = {'c': -1, 'rb': 3}
C_F04 = tableau_produit([(1, 0), (-1, 3)])
V_F05 = {'c': 2, 'rb': -3}
C_F05 = tableau_produit([(1, 0), (2, -3)])


# v6 : g(x) = ag(x − rg), h(x) = ah(x − rh) ; la droite qui s'annule en ra a pour pente
# sa = ag si w = 0, ah si w = 1 ; son ordonnée à l'origine vaut −sa·ra.
M_F6_OO = ("Tu as lu l'ordonnée à l'origine : la valeur qui annule se lit là où la droite coupe l'axe"
           " des abscisses.")
M_F6_SIG = ("Vérifie le signe : lis la graduation de l'axe des abscisses sous le point où la droite le"
            " coupe.")
SA = '((ag)*(1-(w))+(ah)*(w))'
SB = '((ag)*(w)+(ah)*(1-(w)))'
V_F06 = {'w': 0, 'ag': 2, 'ah': -2, 'ra': -1, 'rb': 3}


def cases_f6(w, ag, ah, ra, rb):
    rg, rh = (ra, rb) if w == 0 else (rb, ra)
    pts = [ra, rb]
    cases = [nb(ra), nb(rb)]
    cases += ligne(pts, affine(ag, rg), {rg: 'z'})
    cases += ligne(pts, affine(ah, rh), {rh: 'z'})
    cases += ligne(pts, lambda x: affine(ag, rg)(x) * affine(ah, rh)(x), {ra: 'z', rb: 'z'})
    return cases


C_F06 = cases_f6(0, 2, -2, -1, 3)
# ra = 0 (la droite passe par l'origine) : ordonnée à l'origine = valeur et signe sans effet → rb
V_F06Z = {'w': 1, 'ag': 2, 'ah': 1, 'ra': 0, 'rb': 2}


def f6(r, autre, pente, vi, variables, cases, k, oo, sig, ordre):
    """Signe (sinon, droite passant par l'origine : ordre), ordre, ordonnée à l'origine (pente ±2 et
    valeur distincte de l'autre valeur ; sinon doublon inerte de l'ordre)"""
    return [
        e(*chaine((r, f'{{{{eval:-({r})}}}}', M_F6_SIG), (None, f'{{{{{autre}}}}}', M_ORD)),
          'Signe (sinon : ordre)', [s(vi, variables, avec(cases, k, nb(sig)), M_F6_SIG, 'signe')]),
        e(f'{{{{{autre}}}}}', M_ORD, 'Valeurs dans le désordre',
          [s(vi, variables, avec(cases, k, nb(ordre)), M_ORD, 'ordre')]),
        e(*chaine((f'({r})*({pente}+1)*({pente}-1)*(-{pente}*({r})-({autre}))', f'{{{{eval:-{pente}*({r})}}}}',
                   M_F6_OO), (None, f'{{{{{autre}}}}}', None)),
          'Ordonnée à l’origine', [s(vi, variables, avec(cases, k, nb(oo)), M_F6_OO, 'ordonnée à l’origine')]),
    ]


LOT['f0163416'] = [
    (0, 0, racine('ra', 0, V_F00, C_F00, 0)),
    (0, 1, racine('rb', 0, V_F00, C_F00, 1)),
    (1, 0, racine('rb', 1, V_F01, C_F01, 0)),
    (1, 1, racine('ra', 1, V_F01, C_F01, 1)),
    (3, 0, racine('ra', 3, V_F03, C_F03, 0)),
    (4, 0, [e('{{rb}}', M_ORD, 'Valeurs dans le désordre', [s(4, V_F04, avec(C_F04, 0, '3'), M_ORD, 'ordre')])]),
    (4, 1, racine('rb', 4, V_F04, C_F04, 1)),
    (5, 0, racine('rb', 5, V_F05, C_F05, 0)),
    (5, 1, [e('{{rb}}', M_ORD, 'Valeurs dans le désordre', [s(5, V_F05, avec(C_F05, 1, '-3'), M_ORD, 'ordre')])]),
    (6, 0, f6('ra', 'rb', SA, 6, V_F06, C_F06, 0, 2, 1, 3)),
    (6, 1, f6('rb', 'ra', SB, 6, V_F06, C_F06, 1, 6, -3, -1)),
]
# Spec du repli de v6 (ra = 0) : le signe devient l'ordre
LOT['f0163416'][9][2][0]['specs'].append(
    s(6, V_F06Z, avec(cases_f6(1, 2, 1, 0, 2), 0, '2'), M_ORD, 'ra = 0 : ordre'))


# --- 9c7ab1c7 : tableau de signes d'un quotient (v0 : ra < rb, v1 : rb < ra) ------------------------
V_9C0 = {'a': 2, 'ra': -2, 'c': -1, 'rb': 3}
V_9C1 = {'a': 2, 'ra': 3, 'c': -1, 'rb': -2}
C_9C0 = tableau_produit([(2, -2), (-1, 3)], quotient=True)
C_9C1 = tableau_produit([(2, 3), (-1, -2)], quotient=True)
LOT['9c7ab1c7'] = [
    (0, 0, racine('ra', 0, V_9C0, C_9C0, 0)),
    (0, 1, racine('rb', 0, V_9C0, C_9C0, 1)),
    (1, 0, racine('rb', 1, V_9C1, C_9C1, 0)),
    (1, 1, racine('ra', 1, V_9C1, C_9C1, 1)),
]


# --- d80a7d42 : résoudre A(x) = 0, tableau donné ----------------------------------------------------
M_D8_UNE = ("Il manque une solution : un produit est nul dès que l'un de ses facteurs l'est ; la ligne"
            " de $A(x)$ porte deux $0$.")
M_D8_SIG = ("Vérifie les signes : les solutions sont les valeurs de $x$ placées au-dessus des $0$ de la"
            " ligne de $A(x)$, recopiées telles quelles.")
M_D8_VIDE = ("L'équation a des solutions : ce sont les valeurs de $x$ où la ligne de $A(x)$ porte"
             " un $0$.")
M_D8_X = "Tu as oublié le facteur $x$ : il s'annule en $0$, donc $A(0)=0$ et $0$ est solution."
V_D80 = {'a': 2, 'ra': -2, 'c': -1, 'rb': 3}
V_D81 = {'a': 2, 'ra': 3, 'c': -1, 'rb': -2}
V_D82 = {'c': -1, 'rb': 3}


def d8(vi, v, ra, rb):
    """{ra ; rb} (ra et rb : valeurs de la case dans l'ordre affiché)"""
    return [
        e('\\{ {{ra}} \\}', M_D8_UNE, 'Une seule des deux valeurs (ra)', [s(vi, v, ens(v['ra']), M_D8_UNE, '{ra}')]),
        e('\\{ {{rb}} \\}', M_D8_UNE, 'Une seule des deux valeurs (rb)', [s(vi, v, ens(v['rb']), M_D8_UNE, '{rb}')]),
        e(*chaine(('(ra)+(rb)', '\\{ {{eval:-(ra)}} ; {{eval:-(rb)}} \\}', M_D8_SIG), (None, '\\{ {{ra}} \\}', None)),
          'Valeurs de signe opposé', [s(vi, v, ens(-v['ra'], -v['rb']), M_D8_SIG, '{−ra ; −rb}')]),
        e('\\varnothing', M_D8_VIDE, 'Ensemble vide', [s(vi, v, '\\varnothing', M_D8_VIDE, '∅')]),
    ]


LOT['d80a7d42'] = [
    (0, 0, d8(0, V_D80, -2, 3)),
    (1, 0, d8(1, V_D81, -2, 3)),
    (2, 0, [
        e('\\{ {{rb}} \\}', M_D8_X, 'Facteur x oublié', [s(2, V_D82, ens(3), M_D8_X, '{rb}')]),
        e('\\{ 0 \\}', M_D8_UNE, 'Une seule des deux valeurs (0)', [s(2, V_D82, ens(0), M_D8_UNE, '{0}')]),
        e('\\{ 0 ; {{eval:-(rb)}} \\}', M_D8_SIG, 'Valeur de signe opposé', [s(2, V_D82, ens(0, -3), M_D8_SIG, '{0 ; −rb}')]),
        e('\\varnothing', M_D8_VIDE, 'Ensemble vide', [s(2, V_D82, '\\varnothing', M_D8_VIDE, '∅')]),
    ]),
]


# --- 71174c9c : résoudre A(x) > 0 (produit), tableau donné (v0 à v3) ou à faire (v4 à v6) -----------
M_71_OPP = "Relis le symbole : tu as pris les intervalles où $A(x)$ est de signe contraire."
M_71_LARG = ("Vérifie les crochets : l'inégalité est stricte, les valeurs où $A(x)$ s'annule ne sont pas"
             " solutions (crochets ouverts).")
M_71_STR = ("Vérifie les crochets : l'inégalité est large, les valeurs où $A(x)$ s'annule sont solutions"
            " (crochets fermés).")
M_71_UN = "Il manque un intervalle : réunis avec $\\cup$ tous ceux où $A(x)$ a le signe demandé."
M_71_COMP = "Relis le symbole : tu as donné les $x$ pour lesquels l'inégalité est fausse."
M_71_ISOLE = ("Il manque une solution isolée : là où le carré s'annule, le produit vaut $0$ ; ajoute"
              " cette valeur, écrite entre accolades.")
M_71_TROU = ("L'inégalité est stricte : là où le carré s'annule, le produit vaut $0$ ; retire cette"
             " valeur de l'intervalle.")

def largeur(c):
    return M_71_LARG if STRICT[c['symbole']] else M_71_STR


def isole(c):
    return M_71_TROU if STRICT[c['symbole']] else M_71_ISOLE


def slots_produit():
    return [
        ('Signe contraire', [(g_oppose, M_71_OPP)]),
        ('Crochets inversés', [(g_largeur, largeur)]),
        ('Un seul intervalle (sinon : complémentaire)', [(g_un_intervalle, M_71_UN), (g_complementaire, M_71_COMP)]),
    ]


def dims_ac():
    return ('ac', ['ac>0'], [True, False])


# Symbole tiré s (0 <, 1 ⩽, 2 >, 3 ⩾) et signe du coefficient dominant k : seul compte le côté
# cherché (k·(2s − 3) > 0 : là où l'expression a le signe de k… autrement dit, à coefficient
# dominant positif, le symbole > ou ⩾) et la largeur. Deux dimensions au lieu de huit branches.
def dims_cote(k):
    return ('cote', [f'({k})*(2*(s)-3)>0'], [True, False])


DIM_STRICT = ('strict', ['(s)*((s)-2)==0'], [True, False])


def symb(b):
    """Symbole équivalent, coefficient dominant positif"""
    return ('>' if b['strict'] else '>=') if b['cote'] else ('<' if b['strict'] else '<=')


def s_de(b):
    """Valeur de s qui donne ce symbole avec un coefficient dominant positif"""
    return SYMBOLES.index(symb(b))


def ctx_deux(symbole, signe_dominant, noms):
    return {'n': 2, 'signes': motif(2, {0: 1, 1: 1}, signe_dominant), 'zeros': {0, 1},
            'interdits': [], 'symbole': symbole, 'noms': noms}


NOMS2 = ['{{ra}}', '{{rb}}']
NOMS2B = ['{{rb}}', '{{ra}}']
NOMS_LH = ['{{rl}}', '{{rh}}']


def ech_ac(b):
    return {'a': 2, 'ra': -1, 'c': 1 if b['ac'] else -1, 'rb': 3}


def pts_ab(b, v):
    return [v['ra'], v['rb']]


def produit_fixe(id8, vi, symbole):
    return ensemble(id8, vi, [dims_ac()],
                        lambda b: ctx_deux(symbole, 1 if b['ac'] else -1, NOMS2),
                        slots_produit(), ech_ac, pts_ab)


def ech_cote_s(b):
    return {'a': 2, 'ra': -1, 'c': 1, 'rb': 3, 'sw': 0, 's': s_de(b)}


def ctx_trois(b):
    n = 3
    return {'n': n, 'signes': motif(n, {0: 1, 1: 1, 2: 1}, 1), 'zeros': {0, 1, 2},
            'interdits': [], 'symbole': symb(b), 'noms': ['{{ra}}', '{{rb}}', '{{rc}}']}


def ech_pf_s(b):
    return {'a': 1, 'ra': -2, 'c': 1, 'rb': 1, 'g': 1, 'rc': 3, 'sw': 0, 's': s_de(b)}


def ctx_carre(b):
    """(ax + b)²(cx + d) : carré en ra, ra = rl si oo = 0, rh sinon ; signe dominant celui de c"""
    n = 2
    k = 0 if b['oo'] == 0 else 1
    return {'n': n, 'signes': motif(n, {k: 2, 1 - k: 1}, 1), 'zeros': {0, 1}, 'interdits': [],
            'symbole': symb(b), 'noms': NOMS_LH, 'carre': k}


def ech_oo_c_s(b):
    return {'a': 1, 'rl': -1, 'rh': 2, 'oo': b['oo'], 'c': 1, 's': s_de(b)}


def pts_lh(b, v):
    return [v['rl'], v['rh']]


# v6, erreur 3 : le message ne dépend que de la place du carré (ra dans le côté cherché ?) et de la
# largeur : écrit à la main (l'arbre sur oo, côté, largeur dépasserait 500 caractères)
DEDANS_71 = '(c)*((ra)-(rb))*(2*(s)-3)>0'
STRICT_S = '(s)*((s)-2)==0'
MSG_71_V6 = (f'{{{{if:{DEDANS_71}|{{{{if:{STRICT_S}|{M_71_TROU}|{M_71_COMP}}}}}'
             f'|{{{{if:{STRICT_S}|{M_71_COMP}|{M_71_ISOLE}}}}}}}}}')


def msg_71_v6(b):
    v = ech_oo_c_s(b)
    ra, rb = (v['rl'], v['rh']) if v['oo'] == 0 else (v['rh'], v['rl'])
    dedans = v['c'] * (ra - rb) * (2 * v['s'] - 3) > 0
    strict = v['s'] in (0, 2)
    if dedans:
        return M_71_TROU if strict else M_71_COMP
    return M_71_COMP if strict else M_71_ISOLE


LOT['71174c9c'] = [
    (0, 0, produit_fixe('71174c9c', 0, '>')),
    (1, 0, produit_fixe('71174c9c', 1, '>=')),
    (2, 0, produit_fixe('71174c9c', 2, '<')),
    (3, 0, produit_fixe('71174c9c', 3, '<=')),
    (4, 0, ensemble('71174c9c', 4, [dims_cote('ac'), DIM_STRICT],
                    lambda b: ctx_deux(symb(b), 1, NOMS2), slots_produit(), ech_cote_s, pts_ab)),
    (5, 0, ensemble('71174c9c', 5, [dims_cote('pf'), DIM_STRICT], ctx_trois,
                        slots_produit(), ech_pf_s, lambda b, v: [v['ra'], v['rb'], v['rc']])),
    (6, 0, ensemble('71174c9c', 6, [('oo', ['oo==0'], [0, 1]), dims_cote('c'), DIM_STRICT],
                        ctx_carre, [
                            ('Signe contraire', [(g_oppose, M_71_OPP)]),
                            ('Crochets inversés', [(g_largeur, largeur)]),
                            ('Point isolé oublié (sinon : complémentaire)',
                             [(g_point_isole, isole), (g_complementaire, M_71_COMP)]),
                        ], ech_oo_c_s, pts_lh, {2: (MSG_71_V6, msg_71_v6)})),
]


# --- 284bc012 : résoudre B(x) = 0 (quotient), tableau donné ------------------------------------------
M_28_VI = ("La valeur interdite n'est jamais solution : $B(x)$ n'y est pas défini (double barre). Un"
           " quotient est nul quand son numérateur l'est.")
M_28_DEUX = ("Seul le numérateur doit s'annuler : la valeur sous la double barre est interdite, ce n'est"
             " pas une solution.")
M_28_VIDE = "L'équation a une solution : la valeur de $x$ où la ligne de $B(x)$ porte un $0$."
V_280 = {'a': 2, 'ra': -2, 'c': -1, 'rb': 3}
V_281 = {'a': 2, 'ra': 3, 'c': -1, 'rb': -2}


def b28(vi, v):
    return [
        e('\\{ {{rb}} \\}', M_28_VI, 'Valeur interdite', [s(vi, v, ens(v['rb']), M_28_VI, '{rb}')]),
        e('\\{ {{ra}} ; {{rb}} \\}', M_28_DEUX, 'Les deux valeurs', [s(vi, v, ens(v['ra'], v['rb']), M_28_DEUX, '{ra ; rb}')]),
        e('\\varnothing', M_28_VIDE, 'Ensemble vide', [s(vi, v, '\\varnothing', M_28_VIDE, '∅')]),
    ]


LOT['284bc012'] = [(0, 0, b28(0, V_280)), (1, 0, b28(1, V_281))]


# --- 118c4696 : résoudre B(x) > 0 (quotient) ---------------------------------------------------------
M_11_OPP = "Relis le symbole : tu as pris les intervalles où $B(x)$ est de signe contraire."
M_11_VI = ("La valeur interdite n'est jamais solution : $B(x)$ n'y est pas défini, le crochet reste"
           " ouvert de son côté.")
M_11_FERME = ("Vérifie les crochets : l'inégalité est stricte (la valeur qui annule est exclue), et la"
              " valeur interdite est toujours exclue.")
M_11_UN = "Il manque un intervalle : réunis avec $\\cup$ tous ceux où $B(x)$ a le signe demandé."
M_11_COMP = "Relis le symbole : tu as donné les $x$ pour lesquels l'inégalité est fausse ou sans valeur."
M_11_LARG = ("Vérifie les crochets : l'inégalité est stricte, la valeur où $B(x)$ s'annule n'est pas"
             " solution.")
M_11_STR = ("Vérifie les crochets : l'inégalité est large, la valeur où $B(x)$ s'annule est solution"
            " (crochet fermé).")
M_11_GARDEE = ("La valeur interdite n'est jamais solution, même quand le signe ne change pas autour"
               " d'elle : retire-la de l'intervalle.")

def g_vi(c):
    return g_interdite_fermee(c)


def msg_vi(c):
    return M_11_FERME if STRICT[c['symbole']] else M_11_VI


SLOTS_QUOT = [
    ('Signe contraire', [(g_oppose, M_11_OPP)]),
    ('Valeur interdite fermée (stricte : crochets fermés)', [(g_vi, msg_vi)]),
    ('Un seul intervalle (sinon : complémentaire)', [(g_un_intervalle, M_11_UN), (g_complementaire, M_11_COMP)]),
]


def ctx_quot(b, symbole, dom, ordre_zero_premier):
    """Zéro du numérateur ra, valeur interdite rb ; ordre_zero_premier : ra < rb"""
    k_zero = 0 if ordre_zero_premier else 1
    noms = NOMS2 if ordre_zero_premier else NOMS2B
    return {'n': 2, 'signes': motif(2, {0: 1, 1: 1}, dom), 'zeros': {k_zero}, 'interdits': [1 - k_zero],
            'symbole': symbole, 'noms': noms}


def quot_fixe(vi, symbole, zero_premier):
    def ech(b):
        if zero_premier:
            return {'a': 2, 'ra': -1, 'c': 1 if b['ac'] else -1, 'rb': 3}
        return {'a': 2, 'ra': 3, 'c': 1 if b['ac'] else -1, 'rb': -1}

    def pts(b, v):
        return sorted([v['ra'], v['rb']])
    return ensemble('118c4696', vi, [dims_ac()],
                    lambda b: ctx_quot(b, symbole, 1 if b['ac'] else -1, zero_premier), SLOTS_QUOT, ech, pts)


def ctx_q8(b):
    """v8 : zéro en ra, interdite en rb ; ra = rl si oo = 0"""
    c = ctx_quot(b, symb(b), 1, b['oo'] == 0)
    c['noms'] = NOMS_LH
    return c


def ech_q8(b):
    return {'a': 2, 'rl': -1, 'rh': 3, 'oo': b['oo'], 'c': 1, 's': s_de(b)}


def ctx_q9(b):
    """v9 : (ax + b)/(cx + d)² ; zéro en ra (simple), interdite en rb (double) ; signe dominant de a"""
    k_zero = 0 if b['oo'] == 0 else 1
    return {'n': 2, 'signes': motif(2, {k_zero: 1, 1 - k_zero: 2}, 1), 'zeros': {k_zero},
            'interdits': [1 - k_zero], 'interdit_double': 1 - k_zero, 'symbole': symb(b),
            'noms': NOMS_LH}


def ech_q9(b):
    return {'a': 1, 'rl': -1, 'rh': 2, 'oo': b['oo'], 'c': 1, 's': s_de(b)}


# v9, erreur 2 : le message ne dépend que de la place de la valeur interdite (dans le côté cherché ?)
# et de la largeur : écrit à la main (l'arbre sur oo, côté, largeur dépasserait 500 caractères)
DEDANS_11 = '(a)*((rb)-(ra))*(2*(s)-3)>0'
MSG_11_V9 = f'{{{{if:{DEDANS_11}|{M_11_GARDEE}|{{{{if:{STRICT_S}|{M_11_FERME}|{M_11_COMP}}}}}}}}}'


def msg_11_v9(b):
    v = ech_q9(b)
    ra, rb = (v['rl'], v['rh']) if v['oo'] == 0 else (v['rh'], v['rl'])
    if v['a'] * (rb - ra) * (2 * v['s'] - 3) > 0:
        return M_11_GARDEE
    return M_11_FERME if v['s'] in (0, 2) else M_11_COMP


# v9, erreur 3 : valeur interdite dans le côté cherché → deux intervalles ; sinon complémentaire
# (stricte) ou crochets inversés (large : le complémentaire est déjà l'erreur 2)
MSG_11_V9B = f'{{{{if:{DEDANS_11}|{M_11_UN}|{{{{if:{STRICT_S}|{M_11_COMP}|{M_11_STR}}}}}}}}}'


def msg_11_v9b(b):
    v = ech_q9(b)
    ra, rb = (v['rl'], v['rh']) if v['oo'] == 0 else (v['rh'], v['rl'])
    if v['a'] * (rb - ra) * (2 * v['s'] - 3) > 0:
        return M_11_UN
    return M_11_COMP if v['s'] in (0, 2) else M_11_STR


LOT['118c4696'] = [
    (0, 0, quot_fixe(0, '>', True)),
    (1, 0, quot_fixe(1, '>=', True)),
    (2, 0, quot_fixe(2, '<', True)),
    (3, 0, quot_fixe(3, '<=', True)),
    (4, 0, quot_fixe(4, '>', False)),
    (5, 0, quot_fixe(5, '>=', False)),
    (6, 0, quot_fixe(6, '<', False)),
    (7, 0, quot_fixe(7, '<=', False)),
    (8, 0, ensemble('118c4696', 8, [('oo', ['oo==0'], [0, 1]), dims_cote('ac'), DIM_STRICT], ctx_q8, SLOTS_QUOT,
                    ech_q8, pts_lh)),
    (9, 0, ensemble('118c4696', 9, [('oo', ['oo==0'], [0, 1]), dims_cote('a'), DIM_STRICT],
                    ctx_q9, [
                        ('Signe contraire', [(g_oppose, M_11_OPP)]),
                        ('Valeur interdite gardée (sinon : fermée, ou complémentaire)',
                         [(g_interdite_gardee, M_11_GARDEE), (g_vi, msg_vi), (g_complementaire, M_11_COMP)]),
                        ('Un seul intervalle (sinon : complémentaire, ou crochets inversés)',
                         [(g_un_intervalle, M_11_UN), (g_complementaire, M_11_COMP),
                          (g_largeur, lambda c: M_11_LARG if STRICT[c['symbole']] else M_11_STR)]),
                    ], ech_q9, pts_lh, {1: (MSG_11_V9, msg_11_v9), 2: (MSG_11_V9B, msg_11_v9b)})),
]


# --- 9ed8c72e : résoudre une équation quotient -------------------------------------------------------
M_9E_PROD = "Pour isoler $x$, divise : de $a=bx$ on tire $x=\\dfrac{a}{b}$, pas $x=ab$."
M_9E_INV = "Tu as inversé le quotient : de $a=bx$ on tire $x=\\dfrac{a}{b}$."
M_9E_SIG = "Vérifie le signe de ta solution : remplace $x$ par ta valeur dans l'équation."
V_9E0 = {'a': 3, 'b': -4}

M_9E_VISIG = ("Vérifie le signe : la valeur interdite annule le dénominateur ; résous « dénominateur"
              " $=0$ ».")
M_9E_VI0 = ("La valeur interdite n'est pas toujours $0$ : c'est la valeur qui annule le dénominateur.")
M_9E_VINUM = ("Tu as annulé le numérateur : la valeur interdite est celle qui annule le dénominateur.")
M_9E_CROIX1 = ("Le produit en croix est faux : multiplie tout le dénominateur par le second membre,"
               " les deux termes.")
M_9E_CROIX2 = ("Le produit en croix est à l'envers : chaque numérateur se multiplie par le dénominateur"
               " de l'autre membre.")
M_9E_GARDEE = ("La solution trouvée est la valeur interdite : elle annule le dénominateur, donc elle"
               " n'est pas solution.")
M_9E_DEN = ("Tu as annulé le dénominateur : un quotient est nul quand son numérateur l'est, et la"
            " valeur qui annule le dénominateur est interdite.")

M_9E_UNEVI = "Il manque une valeur interdite : chaque dénominateur en a une."
M_9E_GARDEES = ("Les valeurs interdites ne sont jamais solutions : elles annulent un dénominateur ;"
                " garde seulement la solution du produit en croix.")
UA_VC = '(u)*(a)-(v)*(c)'
UC_VA = '(u)*(c)-(v)*(a)'
X1N = '(v)*(d)-(u)*(b)'
SN = '(v)*(b)-(u)*(d)'   # s = SN / UC_VA

V_9E1 = {'p': -4, 'q': 1, 'k': -2}            # (x − 4)/(x + 1) = −2 : x ≠ −1, S = {2/3}
V_9E2 = {'a': 2, 'q': 3, 'k': 5}              # (2x + 6)/(x + 3) = 5 : x ≠ −3, S = ∅
V_9E3 = {'p': 2, 'q': -5}                     # (x + 2)(x − 5)/(x + 2) = 0 : x ≠ −2, S = {5}
V_9E4 = {'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}   # E = {−1 ; 2}, S = {8}
V_9E5A = {'t': 0, 'a': 2, 'b': -6, 'c': 1, 'd': 1, 'k': 2}  # (2x − 6)/(x + 1) = 0 : x ≠ −1, S = {3}
V_9E5B = {'t': 1, 'a': 1, 'b': 1, 'c': 2, 'd': 3, 'k': 2}   # (4x + 6)/(2x + 3) = 0 : x ≠ −3/2, S = ∅


def sol1(p, q, k):
    return Fr(k * q - p, 1 - k)


LOT['9ed8c72e'] = [
    # v0 : a/x = b, S = {a/b}
    (0, 0, [
        e('\\{ {{eval:(a)*(b)}} \\}', M_9E_PROD, 'a·b au lieu de a/b', [s(0, V_9E0, ens(-12), M_9E_PROD, '{ab}')]),
        # a = ±1 : b/a vaut ab (doublon inerte de la première)
        e(*chaine(('(a)*(a)-1', '\\{ {{eval:(b)/(a)}} \\}', M_9E_INV), (None, '\\{ {{eval:(a)*(b)}} \\}', None)),
          'b/a', [s(0, V_9E0, ens(Fr(-4, 3)), M_9E_INV, '{b/a}')]),
        e('\\{ {{eval:-(a)/(b)}} \\}', M_9E_SIG, 'Signe', [s(0, V_9E0, ens(Fr(3, 4)), M_9E_SIG, '{−a/b}')]),
    ]),
    # v1 : (x + p)/(x + q) = k
    (1, 0, [
        e('{{eval:q}}', M_9E_VISIG, 'Signe de la valeur interdite', [s(1, V_9E1, '1', M_9E_VISIG, 'q')]),
        e('0', M_9E_VI0, 'Valeur interdite 0', [s(1, V_9E1, '0', M_9E_VI0, '0')]),
        e(*chaine(('(p)+(q)', '{{eval:-(p)}}', M_9E_VINUM), (None, '{{eval:q}}', None)),
          'Racine du numérateur', [s(1, V_9E1, '4', M_9E_VINUM, '−p')]),
    ]),
    (1, 1, [
        # x + p = kx + q : x = (q − p)/(1 − k) ; vaut la croix à l'envers si 2q = p(k + 1)
        e('\\{ {{eval:((q)-(p))/(1-(k))}} \\}', M_9E_CROIX1, 'Produit en croix faux (q non multiplié)',
          [s(1, V_9E1, ens(Fr(1 + 4, 3)), M_9E_CROIX1, 'x + p = kx + q')]),
        # k(x + p) = x + q : x = (q − kp)/(k − 1)
        e(*chaine(('2*(q)-(p)*((k)+1)', '\\{ {{eval:((q)-(k)*(p))/((k)-1)}} \\}', M_9E_CROIX2),
                  (None, '\\{ {{eval:((q)-(p))/(1-(k))}} \\}', None)),
          'Produit en croix à l’envers', [s(1, V_9E1, ens(Fr(1 - 8, -3)), M_9E_CROIX2, 'k(x + p) = x + q')]),
        e(*chaine(('((k)*(q)-(p))*((p)+(q))*(2*(p)-(q)*((k)+1))', '\\{ {{eval:-((k)*(q)-(p))/(1-(k))}} \\}', M_9E_SIG),
                  (None, '\\{ {{eval:((q)-(p))/(1-(k))}} \\}', None)),
          'Signe', [s(1, V_9E1, ens(-sol1(-4, 1, -2)), M_9E_SIG, '−s')]),
    ]),
    # v2 : (ax + aq)/(x + q) = k, k ≠ a : S = ∅
    (2, 0, [
        e('{{eval:q}}', M_9E_VISIG, 'Signe de la valeur interdite', [s(2, V_9E2, '3', M_9E_VISIG, 'q')]),
        e('0', M_9E_VI0, 'Valeur interdite 0', [s(2, V_9E2, '0', M_9E_VI0, '0')]),
    ]),
    (2, 1, [
        e('\\{ {{eval:-(q)}} \\}', M_9E_GARDEE, 'Valeur interdite gardée', [s(2, V_9E2, ens(-3), M_9E_GARDEE, '{−q}')]),
        # ax + aq = kx + q : x = q(1 − a)/(a − k)
        e('\\{ {{eval:(q)*(1-(a))/((a)-(k))}} \\}', M_9E_CROIX1, 'Produit en croix faux (q non multiplié)',
          [s(2, V_9E2, ens(Fr(3 * (1 - 2), 2 - 5)), M_9E_CROIX1, 'ax + aq = kx + q')]),
        # (a − k)x = (k − a)q résolu avec une erreur de signe : x = q ; vaut l'erreur 2 si k = 2a − 1
        e(*chaine(('(k)-2*(a)+1', '\\{ {{q}} \\}', M_9E_SIG), (None, '\\{ {{eval:-(q)}} \\}', None)),
          'Signe', [s(2, V_9E2, ens(3), M_9E_SIG, '{q}')]),
    ]),
    # v3 : (x + p)(x + q)/(x + p) = 0 : x ≠ −p, S = {−q}
    (3, 0, [
        e('{{eval:p}}', M_9E_VISIG, 'Signe de la valeur interdite', [s(3, V_9E3, '2', M_9E_VISIG, 'p')]),
        e('0', M_9E_VI0, 'Valeur interdite 0', [s(3, V_9E3, '0', M_9E_VI0, '0')]),
        e(*chaine(('(p)+(q)', '{{eval:-(q)}}', M_9E_VINUM), (None, '{{eval:p}}', None)),
          'Racine de l’autre facteur', [s(3, V_9E3, '5', M_9E_VINUM, '−q')]),
    ]),
    (3, 1, [
        e('\\{ {{eval:-(p)}} ; {{eval:-(q)}} \\}', M_9E_GARDEE, 'Valeur interdite gardée',
          [s(3, V_9E3, ens(-2, 5), M_9E_GARDEE, '{−p ; −q}')]),
        e(*chaine(('(p)+(q)', '\\{ {{eval:q}} \\}', M_9E_SIG), (None, '\\{ {{eval:-(p)}} ; {{eval:-(q)}} \\}', None)),
          'Signe', [s(3, V_9E3, ens(-5), M_9E_SIG, '{q}')]),
        e('\\{ {{eval:-(p)}} \\}', M_9E_GARDEE, 'Valeur interdite seule', [s(3, V_9E3, ens(-2), M_9E_GARDEE, '{−p}')]),
    ]),
    # v4 : u/(ax + b) = v/(cx + d) : E = {−b/a ; −d/c}, S = {s}
    (4, 0, [
        e(*chaine(('(b)*(c)+(a)*(d)', '\\{ {{eval:(b)/(a)}} ; {{eval:(d)/(c)}} \\}', M_9E_VISIG),
                  (None, '\\{ {{eval:-(d)/(c)}} \\}', M_9E_UNEVI)),
          'Signes des valeurs interdites', [s(4, V_9E4, ens(1, -2), M_9E_VISIG, '{b/a ; d/c}')]),
        e(*chaine(('((a)*(c)-(b)*(d))*((a)*(c)+(b)*(d))'
                   '*(((a)*(a)-(b)*(b))*((a)*(a)-(b)*(b))+((c)*(c)-(d)*(d))*((c)*(c)-(d)*(d)))',
                   '\\{ {{eval:-(a)/(b)}} ; {{eval:-(c)/(d)}} \\}', M_INV),
                  (None, '\\{ {{eval:-(d)/(c)}} \\}', M_9E_UNEVI)),
          'Quotients inversés', [s(4, {**V_9E4, 'b': 3}, ens(Fr(-1, 3), Fr(1, 2)), M_INV, '{−a/b ; −c/d}')]),
        e('\\{ {{eval:-(b)/(a)}} \\}', M_9E_UNEVI, 'Une seule valeur interdite',
          [s(4, V_9E4, ens(-1), M_9E_UNEVI, '{−b/a}')]),
    ]),
    (4, 1, [
        # u(ax + b) = v(cx + d) : x1 = (vd − ub)/(ua − vc), gardée si ua ≠ vc et x1 ≠ s
        e(*chaine((f'({UA_VC})*(({X1N})*({UC_VA})-({SN})*({UA_VC}))',
                   f'\\{{ {{{{eval:({X1N})/({UA_VC})}}}} \\}}', M_9E_CROIX2),
                  (None, f'\\{{ {{{{s}}}} ; {{{{eval:-(b)/(a)}}}} \\}}', M_9E_GARDEES)),
          'Produit en croix à l’envers (sinon : valeur interdite ajoutée)',
          [s(4, V_9E4, ens(Fr(2 * -2 - 3 * 1, 3 * 1 - 2 * 1)), M_9E_CROIX2, 'u(ax + b) = v(cx + d)')]),
        # ucx + d = vax + b (produit non développé) : x2 = (b − d)/(uc − va), gardée si x2 ≠ s
        e(*chaine((f'((b)-(d)-({SN}))*(((b)-(d))*({UA_VC})-({X1N})*({UC_VA}))',
                   f'\\{{ {{{{eval:((b)-(d))/({UC_VA})}}}} \\}}', M_9E_CROIX1),
                  (None, f'\\{{ {{{{s}}}} ; {{{{eval:-(b)/(a)}}}} \\}}', M_9E_GARDEES)),
          'Produit en croix non développé (sinon : valeur interdite ajoutée)',
          [s(4, V_9E4, ens(Fr(1 + 2, 3 - 2)), M_9E_CROIX1, 'ucx + d = vax + b')]),
        e(*chaine((f'({SN})*(({X1N})*({UC_VA})+({SN})*({UA_VC}))*((b)-(d)+({SN}))', '\\{ {{eval:-(s)}} \\}', M_9E_SIG),
                  (None, f'\\{{ {{{{s}}}} ; {{{{eval:-(b)/(a)}}}} \\}}', M_9E_GARDEES)),
          'Signe (sinon : valeur interdite ajoutée)', [s(4, V_9E4, ens(-8), M_9E_SIG, '−s')]),
    ]),
    # v5 : t = 0 : (ax + b)/(cx + d) = 0, S = {−b/a} ; t = 1 : k(cx + d)/(cx + d) = 0, S = ∅
    (5, 0, [
        e('{{eval:(d)/(c)}}', M_9E_VISIG, 'Signe de la valeur interdite', [s(5, V_9E5A, '1', M_9E_VISIG, 'd/c')]),
        e('0', M_9E_VI0, 'Valeur interdite 0', [s(5, V_9E5A, '0', M_9E_VI0, '0')]),
        e(*chaine(('(c)*(c)-(d)*(d)', '{{eval:-(c)/(d)}}', M_INV), (None, '{{eval:(d)/(c)}}', None)),
          'Quotient inversé', [s(5, V_9E5B, nb(Fr(-2, 3)), M_INV, '−c/d')]),
    ]),
    (5, 1, [
        e('\\{ {{eval:-(d)/(c)}} \\}', '{{if:t==0|' + M_9E_DEN + '|' + M_9E_GARDEE + '}}',
          'Valeur interdite prise pour solution',
          [s(5, V_9E5A, ens(-1), M_9E_DEN, 't = 0'), s(5, V_9E5B, ens(Fr(-3, 2)), M_9E_GARDEE, 't = 1')]),
        # t = 0 et b/a = −d/c : quotient inversé −a/b, sinon (a = ±b) doublon inerte de la première
        e('{{if:t==0|' + chaine(('(b)*(c)+(a)*(d)', '\\{ {{eval:(b)/(a)}} \\}', ''),
                                ('((a)*(a)-(b)*(b))*((a)*(c)-(b)*(d))', '\\{ {{eval:-(a)/(b)}} \\}', ''),
                                (None, '\\{ {{eval:-(d)/(c)}} \\}', ''))[0] + '|\\{ {{eval:(d)/(c)}} \\}}}',
          '{{if:t==0|' + chaine(('(b)*(c)+(a)*(d)', M_9E_SIG, M_9E_SIG), (None, M_INV, M_INV))[0] + '|' + M_9E_SIG + '}}',
          'Signe (t = 0 et b/a = −d/c : quotient inversé)',
          [s(5, V_9E5A, ens(-3), M_9E_SIG, 't = 0 : {b/a}'), s(5, V_9E5B, ens(Fr(3, 2)), M_9E_SIG, 't = 1 : {d/c}')]),
        e('{{if:t==0|' + chaine(('((a)*(a)-(b)*(b))*((a)*(c)-(b)*(d))', '\\{ {{eval:-(a)/(b)}} \\}', ''), (None, '\\{ {{eval:(b)/(a)}} \\}', ''))[0]
          + '|' + chaine(('(c)*(c)-(d)*(d)', '\\{ {{eval:-(c)/(d)}} \\}', ''), (None, '\\{ {{eval:(d)/(c)}} \\}', ''))[0] + '}}',
          M_INV, 'Quotient inversé',
          [s(5, V_9E5A, ens(Fr(1, 3)), M_INV, 't = 0 : {−a/b}'),
           s(5, V_9E5B, ens(Fr(-2, 3)), M_INV, 't = 1 : {−c/d}')]),
    ]),
]




def justes_9e(vi, v):
    """Réponses justes des deux cases (valeur interdite, S) de 9ed8c72e v1 à v5"""
    g = {k: int(x) for k, x in v.items()}
    if vi == 1:
        return [nb(-g['q']), ens(sol1(g['p'], g['q'], g['k']))]
    if vi == 2:
        return [nb(-g['q']), '\\varnothing']
    if vi == 3:
        return [nb(-g['p']), ens(-g['q'])]
    if vi == 4:
        a, b, c, d, u, w = (g[k] for k in 'abcduv')
        return [ens(*sorted([Fr(-b, a), Fr(-d, c)])), ens(Fr(w * b - u * d, u * c - w * a))]
    if g['t'] == 0:
        return [nb(Fr(-g['d'], g['c'])), ens(Fr(-g['b'], g['a']))]
    return [nb(Fr(-g['d'], g['c'])), '\\varnothing']


# Specs à deux cases : la case sans erreur reçoit la bonne réponse
for vi, ci, erreurs in LOT['9ed8c72e']:
    if vi == 0:
        continue
    for x in erreurs:
        for sp in x['specs']:
            justes = justes_9e(vi, sp['variables'])
            sp['answers'] = avec(justes, ci, sp['answers'][0])


# --- Écriture ----------------------------------------------------------------------------------------

def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


def cases_du_tableau(statement):
    """Nombre de cases `?` des blocs ```variation de l'énoncé"""
    n = 0
    for bloc in re.findall(r'```variation\n(.*?)```', statement, re.S):
        n += len(re.findall(r'(?:^|[\s,:])\?', bloc))
    return n


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = [sp for _, _, erreurs in cases for x in erreurs for sp in x['specs']]
    specs = [sp for sp in m.get('testSpecs', []) if not sp['description'].startswith(PREFIXE)]
    total = 0
    for vi, ci, erreurs in cases:
        variation = m['variations'][vi]
        if 'blanks' not in variation:
            n = cases_du_tableau(variation['statement'])
            variation['blanks'] = [{'expectedAnswer': ''} for _ in range(n)]
        case = variation['blanks'][ci]
        case['expectedErrors'] = [{'answer': x['answer'], 'message': x['message'], 'label': x['label']}
                                  for x in erreurs]
        for x in erreurs:
            if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                raise SystemExit(f"{id8} v{vi} case {ci + 1} : erreur trop longue ({x['label']},"
                                 f" {len(x['answer'])}/{len(x['message'])}/{len(x['label'])})")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
for d in DOUBLONS:
    print('doublon inerte :', *d)
