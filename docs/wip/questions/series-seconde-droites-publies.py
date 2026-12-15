"""Ajoute les erreurs prévues (et leurs specs) aux 13 modèles publiés repris dans les séries du
chantier series-seconde-droites, exportés dans scripts/questions/2-series-droites-publies/.

Seules les cases d'écriture en reçoivent (ni choix, ni ranger, ni associer). Rien d'autre ne change
dans les modèles : ni variables, ni conditions, ni énoncés (les tirages déjà vus restent les mêmes).

Le juge compare la VALEUR (une équation : la même droite ; un vecteur en mode colinéaire : tout
vecteur colinéaire). Une erreur qui peut valoir la bonne réponse sur un tirage est écrite en chaîne
`{{if:garde!=0|erreur|repli}}` : la garde est un produit (la condition refuse `||`), le repli est une
autre vraie erreur, ou la valeur d'une erreur écrite AVANT elle (« doublon inerte » : la première
écrite l'emporte, son message est donné). Chaque chaîne finit par une erreur qui ne vaut jamais la
bonne réponse. Vérifié sur les tirages du modèle (générateur et juge de l'appli) par
/private/…/verifier-erreurs.mts : 0 collision, chaque erreur déclenche son message.

Idempotent : les `expectedErrors` des cases listées sont réécrites, et seules ses propres specs d'un
passage précédent sont remplacées (préfixe « Erreur prévue : », même variation, mêmes réponses, mêmes
variables) ; les specs déjà publiées restent, celles « Erreur prévue : » de 7d6cf480 et 7f308eb4
comprises.

Usage : python3 docs/wip/questions/series-seconde-droites-publies.py scripts/questions/2-series-droites-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr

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


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def nb(x):
    """Nombre rationnel en LaTeX : entier ou fraction irréductible"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def dec(x):
    """Nombre décimal écrit par l'élève (virgule)"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f'{float(x):g}'.replace('.', ',')


def coef(c, lettre):
    c = Fr(c)
    if c == 1:
        return lettre
    if c == -1:
        return '-' + lettre
    return nb(c) + lettre


def signe(c, lettre=''):
    """Terme précédé de son signe, vide si nul"""
    c = Fr(c)
    if c == 0:
        return ''
    t = coef(c, lettre) if lettre else nb(c)
    return t if t.startswith('-') else '+' + t


def reduite(m, p):
    return 'y=' + coef(m, 'x') + signe(p)


def vec(a, b):
    return f'({nb(a)};{nb(b)})'


# Messages réécrits par le juge (formules espacées) : la spec attend le message obtenu
REECRITURES = [('$y = mx + p$', '$y = m x + p$'), ('$(AB)$', '$\\left( AB \\right)$')]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- 2540ca82 : vecteur directeur lu sur un graphique (mode colinéaire) ----------------------------
# Aucune erreur n'est colinéaire à la bonne réponse : (m ; 1) l'est si m = ±1, un point de la droite
# l'est si la droite passe par l'origine (p = 0) → repli en doublon du signe, toujours faux.
M_25_SIG = ("Vérifie le signe de la seconde coordonnée : regarde si la droite monte ou descend quand"
            " on avance vers la droite.")
M_25_ECH = ("Tu as échangé les coordonnées : la première est le déplacement horizontal, la seconde le"
            " déplacement vertical.")
M_25_PT = ("Tu as donné les coordonnées d'un point de la droite : un vecteur directeur donne le"
           " déplacement d'un point de la droite à un autre.")
V_250 = {'m': 2, 'p': 1}
V_251 = {'q': 3, 'n': 2, 'p': 1}
LOT['2540ca82'] = [
    (0, 0, [e('(1;{{eval:-(m)}})', M_25_SIG, 'Signe de la seconde coordonnée',
              [s(0, V_250, vec(1, -2), M_25_SIG, '(1 ; −m)')]),
            e(*chaine(('m*m-1', '({{m}};1)', M_25_ECH), (None, '(1;{{eval:-(m)}})', None)),
              'Coordonnées échangées', [s(0, V_250, vec(2, 1), M_25_ECH, '(m ; 1)')]),
            e(*chaine(('p', '(0;{{p}})', M_25_PT), (None, '(1;{{eval:-(m)}})', None)),
              'Coordonnées d’un point de la droite', [s(0, V_250, vec(0, 1), M_25_PT, '(0 ; p)')])]),
    (1, 0, [e('({{n}};{{q}})', M_25_ECH, 'Coordonnées échangées',
              [s(1, V_251, vec(2, 3), M_25_ECH, '(n ; q)')]),
            e('({{q}};{{eval:-(n)}})', M_25_SIG, 'Signe de la seconde coordonnée',
              [s(1, V_251, vec(3, -2), M_25_SIG, '(q ; −n)')]),
            e(*chaine(('p', '(0;{{p}})', M_25_PT), (None, '({{n}};{{q}})', None)),
              'Coordonnées du point A', [s(1, V_251, vec(0, 1), M_25_PT, '(0 ; p)')])]),
]

# --- 49df6491 : pente lue sur une équation ---------------------------------------------------------
M_49_P = "Tu as donné le nombre seul : la pente est le coefficient de $x$, même s'il est écrit en second."
M_49_OPP0 = "Vérifie le signe : la pente est le coefficient de $x$, avec son signe."
M_49_INV0 = "Tu as pris l'inverse : la pente est le coefficient de $x$ lui-même."
M_49_SIG1 = "Vérifie le signe : en isolant $y$, le terme en $x$ change de membre, donc de signe."
M_49_INV1 = "Tu as inversé le quotient : c'est le coefficient de $y$ qui va au dénominateur."
M_49_A = ("Tu as lu le coefficient de $x$ : la pente se lit sur l'équation réduite, une fois $y$ isolé"
          " dans un membre.")
V_490 = {'m': 2, 'p': 3}
V_491 = {'a': 3, 'b': 2, 'c': 1}
LOT['49df6491'] = [
    (0, 0, [e('{{p}}', M_49_P, 'Nombre seul pris pour la pente', [s(0, V_490, '3', M_49_P, 'p')]),
            e('{{eval:-(m)}}', M_49_OPP0, 'Signe', [s(0, V_490, '-2', M_49_OPP0, '−m')]),
            e(*chaine(('m*m-1', '{{eval:1/(m)}}', M_49_INV0), (None, '{{eval:-(m)}}', None)),
              'Inverse de la pente', [s(0, V_490, nb(Fr(1, 2)), M_49_INV0, '1/m')])]),
    (1, 0, [e('{{eval:(a)/(b)}}', M_49_SIG1, 'Signe (a/b)', [s(1, V_491, nb(Fr(3, 2)), M_49_SIG1, 'a/b')]),
            e('{{eval:-(b)/(a)}}', M_49_INV1, 'Quotient inversé (−b/a)',
              [s(1, V_491, nb(Fr(-2, 3)), M_49_INV1, '−b/a')]),
            e('{{a}}', M_49_A, 'Coefficient de x', [s(1, V_491, '3', M_49_A, 'a')])]),
]

# --- 6564c2bf v0 : valeur de det -------------------------------------------------------------------
# det = ux·o·p : nul une fois sur deux (points alignés). L'opposé ne se trompe que si det ≠ 0 ; sinon
# la première erreur devient la somme des produits (uy ≠ 0) ou les différences croisées (uy = 0),
# qui ne valent pas 0 dans ce cas. Les autres se replient en doublon de la première.
B_65 = '(xb)*(yc)-(yb)*(xc)'
C_65 = '(ux)*(dx)-(uy)*(dy)'
D_65 = '(ux)*(dy)+(uy)*(dx)'
M_65_OPP = ("Respecte l'ordre de la soustraction : le programme calcule le premier produit moins le"
            " second, pas l'inverse.")
M_65_SOM = "Le programme soustrait les deux produits : ne les additionne pas."
M_65_CRO = ("Tu as multiplié les mauvaises différences : chaque produit associe une différence"
            " d'abscisses à une différence d'ordonnées.")
M_65_PTS = ("Tu as utilisé les coordonnées de $B$ et de $C$ sans leur soustraire celles de $A$ :"
            " calcule d'abord chaque différence.")
R_65, MSG_65 = chaine(('o', '{{eval:-(det)}}', M_65_OPP), ('uy', f'{{{{eval:{D_65}}}}}', M_65_SOM),
                      (None, f'{{{{eval:{C_65}}}}}', M_65_CRO))
V_65 = {'xa': 1, 'ya': 2, 'ux': 2, 'uy': 1, 'k': 2, 'o': 1, 'p': 1}   # det = 2, B(3;3), C(5;5)
V_65A = {**V_65, 'o': 0}                                              # alignés : det = 0, C(5;4)
V_65H = {**V_65A, 'uy': 0}                                            # alignés, horizontale
LOT['6564c2bf'] = [
    (0, 0, [e(R_65, MSG_65, 'Ordre de la soustraction (alignés : somme, ou différences croisées)',
              [s(0, V_65, '-2', M_65_OPP, 'opposé'), s(0, V_65A, '8', M_65_SOM, 'alignés : somme'),
               s(0, V_65H, '8', M_65_CRO, 'alignés, uy = 0 : différences croisées')]),
            e(*chaine((f'{B_65}-(det)', f'{{{{eval:{B_65}}}}}', M_65_PTS), (None, R_65, None)),
              'Coordonnées sans soustraire celles de A', [s(0, V_65, '0', M_65_PTS, 'xB·yC − yB·xC')]),
            e(*chaine((f'{C_65}-(det)', f'{{{{eval:{C_65}}}}}', M_65_CRO), (None, R_65, None)),
              'Différences croisées', [s(0, V_65, '5', M_65_CRO, 'différences croisées')]),
            e(*chaine((f'{D_65}-(det)', f'{{{{eval:{D_65}}}}}', M_65_SOM), (None, R_65, None)),
              'Somme des produits', [s(0, V_65, '10', M_65_SOM, 'somme')])]),
]

# --- 6e074f0e : équation de (AB), forme libre (v0, v1) ; droite verticale (v2) ---------------------
M_6E_SIGM = "Vérifie le signe de la pente : fais les deux différences dans le même ordre."
M_6E_INV = ("Tu as inversé le quotient : la pente est l'écart des ordonnées divisé par l'écart des"
            " abscisses.")
M_6E_PYA = ("L'ordonnée à l'origine n'est pas l'ordonnée de $A$ : écris que les coordonnées de $A$"
            " vérifient l'équation.")
M_6E_SIGP = ("Vérifie le signe du terme constant : remplace $x$ et $y$ par les coordonnées de $A$"
             " pour le contrôler.")
V_6E0 = {'ax': 1, 'ay': 2, 'dx': 1, 'k': 2}          # A(1;2), B(2;4) : y = 2x
V_6E0B = {'ax': 1, 'ay': 3, 'dx': 1, 'k': 2}         # y = 2x + 1
S_6E0 = 'y={{eval:-(k)}}x{{eval:(ay)+(k)*(ax);+}}'
S_6E1 = '{{dy}}x{{dx;+}}y{{eval:-(dx)*(ay)-(dy)*(ax);+}}=0'
V_6E1 = {'ax': 1, 'ay': 2, 'dx': 2, 'dy': 3}         # A(1;2), B(3;5) : 3x − 2y + 1 = 0
M_6E_HOR = ("Tu as écrit l'équation d'une droite horizontale : ici, $A$ et $B$ ont la même abscisse,"
            " la droite est parallèle à l'axe des ordonnées.")
M_6E_XYA = "Tu as pris une ordonnée : dans une équation $x = c$, le nombre $c$ est une abscisse."
V_6E2 = {'ax': 2, 'ay': 3, 'dy': 1}
V_6E2E = {'ax': 2, 'ay': 2, 'dy': 1}                 # abscisse = ordonnée de A : replis
LOT['6e074f0e'] = [
    (0, 0, [e(S_6E0, M_6E_SIGM, 'Signe de la pente', [s(0, V_6E0, reduite(-2, 4), M_6E_SIGM, 'pente −k')]),
            e(*chaine(('k*k-1', 'y={{eval:1/(k)}}x{{eval:(ay)-(ax)/(k);+}}', M_6E_INV), (None, S_6E0, None)),
              'Pente Δx/Δy', [s(0, V_6E0, reduite(Fr(1, 2), Fr(3, 2)), M_6E_INV, 'pente 1/k')]),
            e(*chaine(('ax', 'y={{k}}x{{ay;+}}', M_6E_PYA), (None, S_6E0, None)),
              'p = y_A', [s(0, V_6E0, reduite(2, 2), M_6E_PYA, 'p = y_A')]),
            e(*chaine(('p0*(2*(ay)-(k)*(ax))', 'y={{k}}x{{eval:-(p0);+}}', M_6E_SIGP), (None, S_6E0, None)),
              'Signe de p', [s(0, V_6E0B, reduite(2, -1), M_6E_SIGP, 'signe de p')])]),
    (1, 0, [e(S_6E1, M_6E_SIGM, 'Signe de la pente', [s(1, V_6E1, reduite(Fr(-3, 2), Fr(7, 2)), M_6E_SIGM, 'pente −dy/dx')]),
            e('{{dx}}x{{eval:-(dy);+}}y{{eval:(dy)*(ay)-(dx)*(ax);+}}=0', M_6E_INV, 'Pente Δx/Δy',
              [s(1, V_6E1, reduite(Fr(2, 3), Fr(4, 3)), M_6E_INV, 'pente dx/dy')]),
            e('{{dy}}x{{eval:-(dx);+}}y{{eval:(dx)*(ay);+}}=0', M_6E_PYA, 'p = y_A',
              [s(1, V_6E1, reduite(Fr(3, 2), 2), M_6E_PYA, 'p = y_A')]),
            e(*chaine(('c0*(2*(dx)*(ay)-(dy)*(ax))', '{{dy}}x{{eval:-(dx);+}}y{{eval:-(c0);+}}=0', M_6E_SIGP),
                      (None, S_6E1, None)),
              'Signe du terme constant', [s(1, V_6E1, '3x-2y-1=0', M_6E_SIGP, 'signe de c')])]),
    (2, 0, [e('y={{ax}}', M_6E_HOR, 'y = x_A', [s(2, V_6E2, 'y=2', M_6E_HOR, 'y = x_A')]),
            e(*chaine(('(ax)-(ay)', 'y={{ay}}', M_6E_HOR), (None, 'y={{eval:(ay)+(dy)}}', M_6E_HOR)),
              'y = y_A (y = y_B si x_A = y_A)',
              [s(2, V_6E2, 'y=3', M_6E_HOR, 'y = y_A'), s(2, V_6E2E, 'y=3', M_6E_HOR, 'x_A = y_A : y = y_B')]),
            e(*chaine(('(ax)-(ay)', 'x={{ay}}', M_6E_XYA), (None, 'x={{eval:(ay)+(dy)}}', M_6E_XYA)),
              'x = y_A (x = y_B si x_A = y_A)',
              [s(2, V_6E2, 'x=3', M_6E_XYA, 'x = y_A'), s(2, V_6E2E, 'x=3', M_6E_XYA, 'x_A = y_A : x = y_B')])]),
]

# --- 7a3b209d v1 : ordonnée de C pour l'alignement -------------------------------------------------
# Repli universel : l'ordonnée de A ou de B (C n'a ni l'abscisse de A ni celle de B).
M_7A_P = ("Tu as oublié l'ordonnée à l'origine de la droite $(AB)$ : $C$ doit vérifier son équation"
          " complète.")
M_7A_SP = ("Vérifie le signe de l'ordonnée à l'origine de $(AB)$ : remplace $x$ et $y$ par les"
           " coordonnées de $A$ pour la calculer.")
M_7A_XC = ("Tu as recopié l'abscisse de $C$ : on cherche son ordonnée, avec l'équation de la"
           " droite $(AB)$.")
M_7A_SPR = "Vérifie le signe du produit de la pente par l'abscisse de $C$."
M_7A_YA = ("Tu as donné l'ordonnée de $A$ : $C$ n'a pas la même abscisse que $A$, son ordonnée se"
           " calcule avec l'équation de $(AB)$.")
M_7A_YB = ("Tu as donné l'ordonnée de $B$ : $C$ n'a pas la même abscisse que $B$, son ordonnée se"
           " calcule avec l'équation de $(AB)$.")
Y_A = '{{eval:(k)*(ax)+(p)}}'
Y_B = '{{eval:(k)*((ax)+(dx))+(p)}}'
V_7A = {'ax': 0, 'dx': 1, 'k': 2, 'p': 1, 'xc': 3}       # y = 2x + 1, C(3 ; 7)
V_7A0 = {'ax': 1, 'dx': 1, 'k': 2, 'p': 0, 'xc': 3}      # p = 0 : replis A(1;2), B(2;4)
LOT['7a3b209d'] = [
    (1, 0, [e(*chaine(('p', '{{eval:(k)*(xc)}}', M_7A_P), (None, Y_A, M_7A_YA)),
              'Ordonnée à l’origine oubliée (p = 0 : ordonnée de A)',
              [s(1, V_7A, '6', obtenu(M_7A_P), 'k·x_C'), s(1, V_7A0, '2', obtenu(M_7A_YA), 'p = 0 : y_A')]),
            e(*chaine(('p', '{{eval:(k)*(xc)-(p)}}', M_7A_SP), (None, Y_B, M_7A_YB)),
              'Signe de p (p = 0 : ordonnée de B)',
              [s(1, V_7A, '5', obtenu(M_7A_SP), 'k·x_C − p'), s(1, V_7A0, '4', obtenu(M_7A_YB), 'p = 0 : y_B')]),
            e(*chaine(('((k)-1)*(xc)+(p)', '{{xc}}', M_7A_XC), ('xc', '{{eval:-(k)*(xc)+(p)}}', M_7A_SPR),
                      (None, Y_A, M_7A_YA)),
              'Abscisse de C recopiée',
              [s(1, V_7A, '3', obtenu(M_7A_XC), 'x_C'),
               s(1, {'ax': 0, 'dx': 1, 'k': 2, 'p': -3, 'xc': 3}, '-9', obtenu(M_7A_SPR), 'x_C = y : signe du produit')])]),
]

# --- 7d6cf480 v1 : pente fractionnaire par deux points ---------------------------------------------
M_7D_INV = ("Tu as inversé le quotient : la pente est l'écart des ordonnées divisé par l'écart des"
            " abscisses.")
M_7D_ORD = "Tu as fait les deux différences dans des ordres différents : garde le même ordre en haut et en bas."
M_7D_LES2 = ("Tu as inversé le quotient et fait les différences dans deux ordres : la pente est l'écart"
             " des ordonnées sur l'écart des abscisses, dans le même ordre.")
V_7D = {'ax': 1, 'ay': 2, 'dx': 2, 'dy': 3}
LOT['7d6cf480'] = [
    (1, 0, [e('{{eval:(dx)/(dy)}}', M_7D_INV, 'Δx/Δy', [s(1, V_7D, nb(Fr(2, 3)), M_7D_INV, 'dx/dy')]),
            e('{{eval:-(dy)/(dx)}}', M_7D_ORD, 'Signe (différences dans deux ordres)',
              [s(1, V_7D, nb(Fr(-3, 2)), M_7D_ORD, '−dy/dx')]),
            e('{{eval:-(dx)/(dy)}}', M_7D_LES2, 'Δx/Δy, différences dans deux ordres',
              [s(1, V_7D, nb(Fr(-2, 3)), M_7D_LES2, '−dx/dy')])]),
]

# --- 7f308eb4 v2 (cartésienne → réduite) et v3 (parallèle à l'axe des ordonnées) -------------------
# v2 : équation −mb·x + b·y − pb = 0. Sans diviser par b : y = mb·x + pb, faux seulement si |b| ≠ 1
# (b = −1 : ce sont les deux signes) → repli en doublon des deux signes.
M_7F_SP = "Vérifie le signe de l'ordonnée à l'origine : un terme qui change de membre change de signe."
M_7F_SM = "Vérifie le signe de la pente : un terme qui change de membre change de signe."
M_7F_S2 = "Les termes qui changent de membre changent de signe : vérifie les deux signes."
M_7F_DIV = ("Tu n'as pas divisé par le coefficient de $y$ : pour isoler $y$, divise tous les termes par"
            " ce coefficient.")
V_7F2 = {'m': 2, 'p': 3, 'b': 2}       # −4x + 2y − 6 = 0 : y = 2x + 3
M_7F_Y = ("Une droite parallèle à l'axe des ordonnées est verticale : son équation est de la forme"
          " $x = c$.")
M_7F_AXE = ("Tu as donné l'équation de l'axe des ordonnées : la droite $d$ lui est parallèle, mais elle"
            " passe par $A$.")
M_7F_XYA = "Tu as pris l'ordonnée de $A$ : dans l'équation $x = c$, le nombre $c$ est une abscisse."
M_7F_YXA = ("Tu as bien pris l'abscisse de $A$, mais l'équation $y = c$ décrit une droite horizontale :"
            " ici, la droite est verticale.")
V_7F3 = {'xa': 2, 'ya': 3}
LOT['7f308eb4'] = [
    (2, 0, [e('y={{m}}x{{eval:-(p);+}}', M_7F_SP, 'Signe de p', [s(2, V_7F2, reduite(2, -3), M_7F_SP, 'y = mx − p')]),
            e('y={{eval:-(m)}}x{{p;+}}', M_7F_SM, 'Signe de m', [s(2, V_7F2, reduite(-2, 3), M_7F_SM, 'y = −mx + p')]),
            e('y={{eval:-(m)}}x{{eval:-(p);+}}', M_7F_S2, 'Signes non changés (m = a/b)',
              [s(2, V_7F2, reduite(-2, -3), M_7F_S2, 'y = −mx − p')]),
            e(*chaine(('b*b-1', 'y={{eval:(m)*(b)}}x{{eval:(p)*(b);+}}', M_7F_DIV),
                      (None, 'y={{eval:-(m)}}x{{eval:-(p);+}}', None)),
              'Sans diviser par b', [s(2, V_7F2, reduite(4, 6), M_7F_DIV, 'y = mb·x + pb')])]),
    (3, 0, [e('y={{ya}}', M_7F_Y, 'y = y_A', [s(3, V_7F3, 'y=3', M_7F_Y, 'y = y_A')]),
            e('x=0', M_7F_AXE, 'Axe des ordonnées', [s(3, V_7F3, 'x=0', M_7F_AXE, 'x = 0')]),
            e(*chaine(('(xa)-(ya)', 'x={{ya}}', M_7F_XYA), (None, 'x=0', None)),
              'x = y_A', [s(3, V_7F3, 'x=3', M_7F_XYA, 'x = y_A')]),
            e(*chaine(('(xa)-(ya)', 'y={{xa}}', M_7F_YXA), (None, 'y={{ya}}', None)),
              'y = x_A', [s(3, V_7F3, 'y=2', M_7F_YXA, 'y = x_A')])]),
]

# --- 8009fb19 v0 (x + y ⩽ ?) et v1 (rectangle : a1 ⩽ x ⩽ a2, 0 ⩽ y ⩽ b) ---------------------------
M_80_LEC = ("Relis le point où la droite coupe un axe : en ce point, une coordonnée est nulle et"
            " $x + y$ vaut l'autre.")
M_80_SOM = ("Tu as additionné les deux points d'intersection avec les axes : un seul point de la"
            " droite suffit pour trouver la valeur de $x + y$.")
M_80_ECH1 = "Tu as échangé les bornes : la plus petite abscisse de la partie colorée se met à gauche."
M_80_ECH2 = "Tu as échangé les bornes : la plus grande abscisse de la partie colorée se met à droite."
M_80_SIG = "Vérifie le signe de la borne lue sur l'axe des abscisses."
M_80_ORD = "Tu as lu une ordonnée : les bornes de $x$ se lisent sur l'axe des abscisses."
M_80_LARG = ("Tu as donné la largeur de la partie colorée : la borne se lit sur l'axe des abscisses,"
             " au bord droit.")
M_80_ABS = "Tu as lu une abscisse : la hauteur de la partie colorée se lit sur l'axe des ordonnées."
M_80_LARGB = "Tu as donné la largeur de la partie colorée : on demande sa hauteur, lue sur l'axe des ordonnées."
V_80 = {'a1': -2, 'w': 3, 'b': 2}          # −2 ⩽ x ⩽ 1, 0 ⩽ y ⩽ 2
J_80 = ['-2', '1', '2']


def r80(i, v):
    t = list(J_80)
    t[i] = v
    return t


R_80_1 = '{{eval:a2}}'
R_80_2 = '{{eval:a1}}'
R_80_3, MSG_80_3 = chaine(('(b)-(a2)', '{{eval:a2}}', M_80_ABS), ('(b)-(w)', '{{eval:w}}', M_80_LARGB),
                          (None, '{{eval:a1}}', M_80_ABS))
LOT['8009fb19'] = [
    (0, 0, [e('{{eval:(k)-1}}', M_80_LEC, 'Un carreau de moins', [s(0, {'k': 3}, '2', M_80_LEC, 'k − 1')]),
            e('{{eval:2*(k)}}', M_80_SOM, 'Somme des deux intersections', [s(0, {'k': 3}, '6', M_80_SOM, '2k')]),
            e('{{eval:(k)+1}}', M_80_LEC, 'Un carreau de trop', [s(0, {'k': 3}, '4', M_80_LEC, 'k + 1')])]),
    (1, 0, [e(R_80_1, M_80_ECH1, 'Bornes échangées', [s(1, V_80, r80(0, '1'), M_80_ECH1, 'a1 : a2')]),
            e(*chaine(('a1', '{{eval:-(a1)}}', M_80_SIG), ('(b)-(a2)', '{{eval:b}}', M_80_ORD), (None, R_80_1, None)),
              'Signe de la borne (a1 = 0 : hauteur lue)',
              [s(1, V_80, r80(0, '2'), M_80_SIG, 'a1 : −a1'),
               s(1, {'a1': 0, 'w': 2, 'b': 3}, ['3', '2', '3'], M_80_ORD, 'a1 = 0 : b')]),
            e(*chaine(('((b)-(a1))*((b)-(a2))*((b)+(a1))', '{{eval:b}}', M_80_ORD), (None, R_80_1, None)),
              'Hauteur au lieu de la borne', [s(1, {'a1': -3, 'w': 2, 'b': 2}, ['2', '-1', '2'], M_80_ORD, 'a1 : b')])]),
    (1, 1, [e(R_80_2, M_80_ECH2, 'Bornes échangées', [s(1, V_80, r80(1, '-2'), M_80_ECH2, 'a2 : a1')]),
            e(*chaine(('(a1)*((w)-(a1))', '{{eval:w}}', M_80_LARG), (None, R_80_2, None)),
              'Largeur au lieu de la borne', [s(1, V_80, r80(1, '3'), M_80_LARG, 'a2 : w')]),
            e(*chaine(('((b)-(a2))*((b)-(a1))*((b)-(w))', '{{eval:b}}', M_80_ORD),
                      ('a2', '{{eval:-(a2)}}', M_80_SIG), (None, R_80_2, None)),
              'Hauteur au lieu de la borne (sinon signe)',
              [s(1, V_80, r80(1, '2'), M_80_ORD, 'a2 : b'),
               s(1, {'a1': -2, 'w': 3, 'b': 1}, ['-2', '-1', '1'], M_80_SIG, 'b = a2 : −a2')])]),
    (1, 2, [e(R_80_3, MSG_80_3, 'Abscisse ou largeur au lieu de la hauteur',
              [s(1, V_80, r80(2, '1'), M_80_ABS, 'b : a2'),
               s(1, {'a1': 0, 'w': 2, 'b': 2}, ['0', '2', '0'], M_80_ABS, 'b = a2 = w : a1')]),
            e(*chaine(('((b)-(w))*((b)-(a2))', '{{eval:w}}', M_80_LARGB), (None, R_80_3, None)),
              'Largeur au lieu de la hauteur', [s(1, V_80, r80(2, '3'), M_80_LARGB, 'b : w')]),
            e(*chaine(('((b)-(a1))*((b)-(a2))*((a1)-(w))', '{{eval:a1}}', M_80_ABS), (None, R_80_3, None)),
              'Borne gauche au lieu de la hauteur',
              [s(1, {'a1': -3, 'w': 1, 'b': 2}, ['-3', '-2', '-3'], M_80_ABS, 'b : a1')])]),
]

# --- 9a05a09f v0 : m et p renvoyés (réponses décimales, comme Python) --------------------------------
# dx/dy n'est gardé que s'il est décimal (dy non multiple de 3), non nul et différent de m.
M_9A_SIG = "Vérifie le signe : le programme calcule yB − yA, puis divise par xB − xA."
M_9A_DX = "Tu as donné xB − xA : le programme divise yB − yA par ce nombre."
M_9A_INV = "Tu as inversé le quotient : le programme divise yB − yA par xB − xA, pas l'inverse."
M_9A_PM = "Tu as donné la valeur de p : la fonction renvoie d'abord m, puis p."
M_9A_YA = "Tu as oublié de retrancher m × xA : le programme calcule yA − m × xA."
M_9A_SP = "Vérifie le signe : le programme retranche m × xA à yA, il ne l'ajoute pas."
M_9A_MP = "Tu as donné la valeur de m : la fonction renvoie d'abord m, puis p."
M_9A_OPP = "Tu as fait la soustraction dans l'autre ordre : le programme calcule yA − m × xA."
M_9A_XA = "Tu as oublié de multiplier xA par m : le programme calcule yA − m × xA."
M_9A_XB = "Tu as donné l'abscisse de B : p se calcule avec les coordonnées de A et la pente m."
R_9AM, MSG_9AM = chaine(('dy', '{{eval:-(m);d}}', M_9A_SIG), (None, '{{dx}}', M_9A_DX))
R_9AP, MSG_9AP = chaine(('(m)*(xa)', '{{eval:(ya)+(m)*(xa);d}}', M_9A_SP), ('(m)-(p)', '{{eval:m;d}}', M_9A_MP),
                        ('p', '{{eval:-(p);d}}', M_9A_OPP), ('xa', '{{eval:(ya)-(xa)}}', M_9A_XA),
                        (None, '{{xb}}', M_9A_XB))
V_9A = {'xa': 1, 'ya': 2, 'dx': 2, 'dy': 1}      # A(1;2), B(3;3) : m = 0,5 ; p = 1,5
LOT['9a05a09f'] = [
    (0, 0, [e(R_9AM, MSG_9AM, 'Signe de m (m = 0 : xB − xA)',
              [s(0, V_9A, ['-0,5', '1,5'], M_9A_SIG, 'm : −m'),
               s(0, {'xa': 1, 'ya': 2, 'dx': 2, 'dy': 0}, ['2', '2'], M_9A_DX, 'm = 0 : xB − xA')]),
            e(*chaine(('(dy)*mod(dy,3)*((dy)*(dy)-(dx)*(dx))', '{{eval:(dx)/(dy);d}}', M_9A_INV), (None, R_9AM, None)),
              'Quotient inversé', [s(0, V_9A, ['2', '1,5'], M_9A_INV, 'm : dx/dy')]),
            e(*chaine(('(p)-(m)', '{{eval:p;d}}', M_9A_PM), (None, R_9AM, None)),
              'Valeur de p donnée pour m', [s(0, V_9A, ['1,5', '1,5'], M_9A_PM, 'm : p')])]),
    (0, 1, [e(R_9AP, MSG_9AP, 'Signe de m × xA (m × xA = 0 : autre confusion)',
              [s(0, V_9A, ['0,5', '2,5'], M_9A_SP, 'p : yA + m·xA'),
               s(0, {'xa': 0, 'ya': 2, 'dx': 2, 'dy': 1}, ['0,5', '0,5'], M_9A_MP, 'xA = 0 : m'),
               s(0, {'xa': 0, 'ya': 2, 'dx': 2, 'dy': 4}, ['2', '-2'], M_9A_OPP, 'xA = 0, m = p : −p'),
               s(0, {'xa': 1, 'ya': 0, 'dx': 1, 'dy': 0}, ['0', '-1'], M_9A_XA, 'm = 0, p = 0 : yA − xA'),
               s(0, {'xa': 0, 'ya': 0, 'dx': 1, 'dy': 0}, ['0', '1'], M_9A_XB, 'A(0;0), m = 0 : xB')]),
            e(*chaine(('(m)*(xa)', '{{eval:ya;d}}', M_9A_YA), (None, R_9AP, None)),
              'p = yA', [s(0, V_9A, ['0,5', '2'], M_9A_YA, 'p : yA')]),
            e(*chaine(('(m)-(p)', '{{eval:m;d}}', M_9A_MP), (None, R_9AP, None)),
              'Valeur de m donnée pour p', [s(0, V_9A, ['0,5', '0,5'], M_9A_MP, 'p : m')]),
            e(*chaine(('p', '{{eval:-(p);d}}', M_9A_OPP), (None, R_9AP, None)),
              'Soustraction dans l’autre ordre (m × xA − yA)', [s(0, V_9A, ['0,5', '-1,5'], M_9A_OPP, 'p : −p')])]),
]

# --- c23f5a94 v2 : m pour que d : mx + βy − 1 = 0 soit parallèle à d' : ax + by + c = 0 -----------
M_C2_SIG = ("Vérifie le signe : les coefficients de $x$ et de $y$ de $d$ doivent être proportionnels à"
            " ceux de $d'$, dans le même rapport.")
M_C2_BETA = "Tu as oublié de tenir compte du coefficient de $y$ dans l'équation de $d$."
M_C2_A = ("Tu as recopié le coefficient de $x$ de $d'$ : les coefficients de $y$ des deux droites ne"
          " sont pas les mêmes, il faut en tenir compte.")
M_C2_INV = ("Tu as inversé le rapport : compare le coefficient de $x$ au coefficient de $y$ dans les"
            " deux équations, dans le même ordre.")
V_C2 = {'beta': 2, 'a': 3, 'b': 4, 'c': 1}       # m = 3/2
LOT['c23f5a94'] = [
    (2, 0, [e('{{eval:-(a)*(beta)/(b)}}', M_C2_SIG, 'Signe opposé',
              [s(2, V_C2, nb(Fr(-3, 2)), M_C2_SIG, '−aβ/b')]),
            e('{{eval:(a)/(b)}}', M_C2_BETA, 'Coefficient β oublié', [s(2, V_C2, nb(Fr(3, 4)), M_C2_BETA, 'a/b')]),
            e(*chaine(('((beta)-(b))*((b)-1)', '{{a}}', M_C2_A), (None, '{{eval:-(a)*(beta)/(b)}}', None)),
              'm = a', [s(2, V_C2, '3', M_C2_A, 'a')]),
            e(*chaine(('((a)*(a)-(b)*(b))*((b)*(b)*(beta)-(a)*(a))*((b)*(beta)-(a)*(a))',
                       '{{eval:(b)*(beta)/(a)}}', M_C2_INV), (None, '{{eval:-(a)*(beta)/(b)}}', None)),
              'Rapport renversé', [s(2, V_C2, nb(Fr(8, 3)), M_C2_INV, 'bβ/a')])]),
]

# --- c6a96fbf v0 (2e coordonnée de AM) et v2 (constante du déterminant développé) ------------------
M_C6_SIG = "Vérifie le signe : on retranche l'ordonnée de $A$ à celle de $M$."
M_C6_ORD = ("Tu as fait la différence dans l'autre ordre : pour $\\overrightarrow{AM}$, c'est la"
            " coordonnée de $M$ moins celle de $A$.")
M_C6_X = ("Tu as recopié la première coordonnée : la seconde se calcule avec les ordonnées de $M$ et"
          " de $A$.")
V_C60 = {'xa': 2, 'ya': 3, 'al': 2, 'be': 4}
M_C6_SIGS = ("Vérifie les signes : développe chaque produit terme à terme, puis regroupe les deux"
             " nombres sans $x$ ni $y$.")
M_C6_UN = ("Il manque un terme : chaque produit développé donne un nombre sans $x$ ni $y$, il faut"
           " les regrouper tous les deux.")
M_C6_OPP = ("Tu as changé le signe des deux nombres : développe chaque produit avec son signe, le"
            " signe $-$ devant le second compris.")
V_C62 = {'xa': 1, 'ya': 2, 'al': 3, 'be': 2}      # c = 6 − 2 = 4
LOT['c6a96fbf'] = [
    (0, 0, [e('y+{{ya}}', M_C6_SIG, 'y + y_A', [s(0, V_C60, 'y+3', M_C6_SIG, 'y + y_A')]),
            e('{{ya}}-y', M_C6_ORD, 'y_A − y', [s(0, V_C60, '3-y', M_C6_ORD, 'y_A − y')]),
            e('x-{{xa}}', M_C6_X, 'x − x_A', [s(0, V_C60, 'x-2', M_C6_X, 'x − x_A')])]),
    (2, 0, [e('{{eval:(al)*(ya)+(be)*(xa)}}', M_C6_SIGS, 'α y_A + β x_A', [s(2, V_C62, '8', M_C6_SIGS, 'αy_A + βx_A')]),
            e('{{eval:(al)*(ya)}}', M_C6_UN, 'Un seul terme (α y_A)', [s(2, V_C62, '6', M_C6_UN, 'αy_A')]),
            e('{{eval:-(be)*(xa)}}', M_C6_UN, 'Un seul terme (−β x_A)', [s(2, V_C62, '-2', M_C6_UN, '−βx_A')]),
            e(*chaine(('(c)*((be)*(xa)-2*(al)*(ya))*(2*(be)*(xa)-(al)*(ya))', '{{eval:-(c)}}', M_C6_OPP),
                      (None, '{{eval:(al)*(ya)+(be)*(xa)}}', None)),
              'Signe de c', [s(2, V_C62, '-4', M_C6_OPP, '−c')])]),
]

# --- e6552232 v0, v1 : équation par un point et la pente -------------------------------------------
# Messages des deux premières erreurs repris de v2/v3 (déjà publiés). Coordonnées de A échangées :
# p = x_A − m·y_A, gardée quand elle ne vaut ni la bonne réponse ni une des deux premières.
M_E6_PYA = ("L'ordonnée à l'origine n'est pas l'ordonnée de $A$ : remplace $x$ et $y$ par les"
            " coordonnées de $A$ dans $y = mx + p$.")
M_E6_SIG = "Attention au signe : $p = y_A - m x_A$."
M_E6_ECH = ("Tu as échangé l'abscisse et l'ordonnée de $A$ en les remplaçant dans $y = mx + p$ :"
            " $x$ reçoit l'abscisse, $y$ l'ordonnée.")
V_E60 = {'m': 2, 'xa': 1, 'ya': 3}       # y = 2x + 1
V_E61 = {'q': 2, 'n': 1, 't': 1, 'ya': 3}  # A(2;3), pente 1/2 : y = x/2 + 2
LOT['e6552232'] = [
    (0, 0, [e('y={{m}}x{{ya;+}}', M_E6_PYA, 'p = y_A', [s(0, V_E60, reduite(2, 3), obtenu(M_E6_PYA), 'p = y_A')]),
            e('y={{m}}x{{eval:(ya)+(m)*(xa);+}}', M_E6_SIG, 'p = y_A + m x_A',
              [s(0, V_E60, reduite(2, 5), obtenu(M_E6_SIG), 'p = y_A + m x_A')]),
            e(*chaine(('((xa)-(ya))*(1+(m))*((xa)-(1+(m))*(ya))*((xa)*(1-(m))-(ya)*(1+(m)))',
                       'y={{m}}x{{eval:(xa)-(m)*(ya);+}}', M_E6_ECH), (None, 'y={{m}}x{{ya;+}}', None)),
              'Coordonnées de A échangées', [s(0, V_E60, reduite(2, -5), obtenu(M_E6_ECH), 'p = x_A − m y_A')])]),
    (1, 0, [e('y={{eval:(n)/(q)}}x{{ya;+}}', M_E6_PYA, 'p = y_A',
              [s(1, V_E61, reduite(Fr(1, 2), 3), obtenu(M_E6_PYA), 'p = y_A')]),
            e('y={{eval:(n)/(q)}}x{{eval:(ya)+(n)*(t);+}}', M_E6_SIG, 'p = y_A + m x_A',
              [s(1, V_E61, reduite(Fr(1, 2), 4), obtenu(M_E6_SIG), 'p = y_A + m x_A')]),
            e(*chaine(('((q)*(t)-(ya))*((q)*(q)*(t)-(ya)*((q)+(n)))*((q)*(t)*((q)-(n))-(ya)*((q)+(n)))',
                       'y={{eval:(n)/(q)}}x{{eval:(q)*(t)-(n)*(ya)/(q);+}}', M_E6_ECH),
                      (None, 'y={{eval:(n)/(q)}}x{{ya;+}}', None)),
              'Coordonnées de A échangées', [s(1, V_E61, reduite(Fr(1, 2), Fr(1, 2)), obtenu(M_E6_ECH), 'p = x_A − m y_A')])]),
]

# --- f381c646 v0, v1 : pente lue sur un graphique --------------------------------------------------
M_F3_OPP = ("Vérifie le signe : une droite qui monte a une pente positive, une droite qui descend une"
            " pente négative.")
M_F3_INV = "Tu as inversé le quotient : la pente est l'écart vertical divisé par l'écart horizontal."
M_F3_ORD = ("Tu as donné l'ordonnée à l'origine : la pente est l'écart vertical quand on avance de $1$"
            " horizontalement.")
LOT['f381c646'] = [
    (0, 0, [e('{{eval:-(m)}}', M_F3_OPP, 'Signe', [s(0, {'m': 2, 'p': 1}, '-2', M_F3_OPP, '−m')]),
            e(*chaine(('(m)*(m)-1', '{{eval:1/(m)}}', M_F3_INV), (None, '{{eval:-(m)}}', None)),
              'Inverse', [s(0, {'m': 2, 'p': 1}, nb(Fr(1, 2)), M_F3_INV, '1/m')]),
            e(*chaine(('((p)-(m))*((p)+(m))', '{{p}}', M_F3_ORD), (None, '{{eval:-(m)}}', None)),
              'Ordonnée à l’origine', [s(0, {'m': 2, 'p': 1}, '1', M_F3_ORD, 'p')])]),
    (1, 0, [e('{{eval:(q)/(n)}}', M_F3_INV, 'Inverse', [s(1, {'q': 3, 'n': 2, 'p': 1}, nb(Fr(3, 2)), M_F3_INV, 'q/n')]),
            e('{{eval:-(n)/(q)}}', M_F3_OPP, 'Signe', [s(1, {'q': 3, 'n': 2, 'p': 1}, nb(Fr(-2, 3)), M_F3_OPP, '−n/q')]),
            e(*chaine(('(p)*(n)-(q)', '{{p}}', M_F3_ORD), (None, '{{eval:(q)/(n)}}', None)),
              'Ordonnée à l’origine', [s(1, {'q': 3, 'n': 2, 'p': 1}, '1', M_F3_ORD, 'p')])]),
]


# --- Écriture ----------------------------------------------------------------------------------------

def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


def cle(sp):
    return (sp['variationIndex'], tuple(sp['answers']), tuple(sorted(sp['variables'].items())))


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = [sp for _, _, erreurs in cases for x in erreurs for sp in x['specs']]
    # Seules les specs d'un passage précédent sont remplacées (même variation, mêmes réponses, mêmes
    # variables) : les specs « Erreur prévue : » déjà publiées (7d6cf480, 7f308eb4) restent
    couvertes = {cle(sp) for sp in nouvelles}
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and cle(sp) in couvertes)]
    total = 0
    for vi, ci, erreurs in cases:
        case = m['variations'][vi]['blanks'][ci]
        case['expectedErrors'] = [{'answer': x['answer'], 'message': x['message'], 'label': x['label']}
                                  for x in erreurs]
        for x in erreurs:
            if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                raise SystemExit(f"{id8} v{vi} case {ci + 1} : erreur trop longue ({x['label']})")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
