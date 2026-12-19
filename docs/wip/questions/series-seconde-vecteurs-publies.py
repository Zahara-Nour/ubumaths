"""Ajoute les erreurs prévues (et leurs specs) aux 20 modèles publiés repris dans les séries du
chantier series-seconde-vecteurs, exportés dans scripts/questions/2-series-vecteurs-publies/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-vecteurs-progress.md, section
« Lot des modèles : phase 0 », « Publiés à compléter ». Seules les cases d'écriture en reçoivent
(ni choix, ni étapes à ranger). Le juge compare la valeur : une erreur qui peut valoir la réponse
juste pour un tirage (variables et conditions du modèle publié, qui ne changent pas) est marquée
`collision` et n'est pas retenue, sauf si `GARDER_SI_CASE_VIDE` est vrai et que la case n'aurait
sinon aucune erreur prévue (le juge l'ignore alors sur le tirage où elle tombe juste).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-seconde-vecteurs-publies.py scripts/questions/2-series-vecteurs-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
# Vrai : une case dont toutes les erreurs prévues peuvent tomber juste les garde quand même
GARDER_SI_CASE_VIDE = True


def e(answer, message, label, specs, collision=None):
    """Erreur prévue, ses specs, et (si elle peut valoir la réponse) le tirage où elle le fait"""
    return {'erreur': {'answer': answer, 'message': message, 'label': label},
            'specs': specs, 'collision': collision}


# Le LaTeX des messages est réécrit à la résolution : la spec attend le message obtenu
REECRITURES = [('x_C-x_A', 'x_C - x_A'), ('y_D-y_C', 'y_D - y_C'), ('x^2+y^2', 'x^2 + y^2'),
               ('x_B-x_A', 'x_B - x_A'), ('y_B-y_A', 'y_B - y_A'),
               ('$[AB]$', '$\\left[ AB \\right]$'), ('$[BC]$', '$\\left[ BC \\right]$'),
               ("$[AA']$", "$\\left[ AA' \\right]$")]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': obtenu(message)}}


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- 1422eeb1 : écrire w = x i + y j, lu sur la figure -------------------------------------------
M_14_SIG1 = ("Regarde le sens : la flèche de $\\vec{w}$ part-elle dans le sens de $\\vec{i}$ ou dans"
             " le sens contraire ?")
M_14_SIG2 = ("Regarde le sens : la flèche de $\\vec{w}$ part-elle dans le sens de $\\vec{j}$ ou dans"
             " le sens contraire ?")
M_14_ECH = "Tu as échangé les deux nombres : le premier est le coefficient de $\\vec{i}$, le second celui de $\\vec{j}$."
M_14_QX = ("Tu as compté les carreaux vers la droite : on compte ici en vecteurs $\\vec{i}$ et"
           " $\\vec{j}$, pas en carreaux.")
M_14_QY = ("Tu as compté les carreaux vers le haut : on compte ici en vecteurs $\\vec{i}$ et"
           " $\\vec{j}$, pas en carreaux.")
V_14 = {'p': 2, 'q': 1, 'r': -1, 's': 1, 'x': 2, 'y': -1}
V_14B = {'p': 2, 'q': 1, 'r': -1, 's': 2, 'x': 2, 'y': -1}
LOT['1422eeb1'] = [
    (0, 0, [e('{{eval:-(x)}}', M_14_SIG1, 'Sens de i', [s(0, V_14, ['-2', '-1'], M_14_SIG1, '−x')]),
            e('{{y}}', M_14_ECH, 'Coefficients échangés', [s(0, V_14, ['-1', '-1'], M_14_ECH, 'y')],
              'x = y'),
            e('{{wx}}', M_14_QX, 'Carreaux comptés', [s(0, V_14, ['5', '-1'], M_14_QX, 'w_x')],
              'p = 1, r = 0')]),
    (0, 1, [e('{{eval:-(y)}}', M_14_SIG2, 'Sens de j', [s(0, V_14, ['2', '1'], M_14_SIG2, '−y')]),
            e('{{x}}', M_14_ECH, 'Coefficients échangés', [s(0, V_14, ['2', '2'], M_14_ECH, 'x')],
              'x = y'),
            e('{{wy}}', M_14_QY, 'Carreaux comptés', [s(0, V_14B, ['2', '0'], M_14_QY, 'w_y')],
              'q = 0, s = 1')]),
]

# --- 22e8272e : lire les coordonnées d'un vecteur ------------------------------------------------
M_22_ORD = ("Tu as lu le déplacement de $B$ vers $A$ : les coordonnées de $\\overrightarrow{AB}$ se"
            " lisent en partant de $A$.")
M_22_PTB = ("Tu as donné une coordonnée du point $B$ : celles du vecteur se lisent en comptant le"
            " déplacement de $A$ à $B$.")
M_22_ECH = ("Tu as échangé les coordonnées : la première est le déplacement horizontal, la seconde le"
            " déplacement vertical.")
M_22_SENS = "Regarde où est la pointe de la flèche : le déplacement se compte de l'origine vers la pointe."
M_22_ORI = ("Tu as donné une coordonnée du point de départ de la flèche : celles du vecteur sont le"
            " déplacement, de l'origine à la pointe.")
V_22 = {'a': 3, 'b': -2, 'xa': -2, 'ya': 1}
V_22U = {'a': 3, 'b': -2, 'xa': 1, 'ya': -1}
LOT['22e8272e'] = [
    (0, 0, [e('{{eval:-(a)}}', M_22_ORD, 'Sens inversé (A − B)', [s(0, V_22, ['-3', '-2'], M_22_ORD, '−a')]),
            e('{{b}}', M_22_ECH, 'Coordonnées échangées', [s(0, V_22, ['-2', '-2'], M_22_ECH, 'b')]),
            e('{{eval:(xa)+(a)}}', M_22_PTB, 'Abscisse du point B',
              [s(0, V_22, ['1', '-2'], M_22_PTB, 'x_B')], 'x_A = 0')]),
    (0, 1, [e('{{eval:-(b)}}', M_22_ORD, 'Sens inversé (A − B)', [s(0, V_22, ['3', '2'], M_22_ORD, '−b')]),
            e('{{a}}', M_22_ECH, 'Coordonnées échangées', [s(0, V_22, ['3', '3'], M_22_ECH, 'a')]),
            e('{{eval:(ya)+(b)}}', M_22_PTB, 'Ordonnée du point B',
              [s(0, V_22, ['3', '-1'], M_22_PTB, 'y_B')], 'y_A = 0')]),
    (1, 0, [e('{{eval:-(a)}}', M_22_SENS, 'Sens inversé', [s(1, V_22U, ['-3', '-2'], M_22_SENS, '−a')]),
            e('{{b}}', M_22_ECH, 'Coordonnées échangées', [s(1, V_22U, ['-2', '-2'], M_22_ECH, 'b')]),
            e('{{xa}}', M_22_ORI, "Abscisse de l'origine",
              [s(1, V_22U, ['1', '-2'], M_22_ORI, "x de l'origine")], 'x_origine = a')]),
    (1, 1, [e('{{eval:-(b)}}', M_22_SENS, 'Sens inversé', [s(1, V_22U, ['3', '2'], M_22_SENS, '−b')]),
            e('{{a}}', M_22_ECH, 'Coordonnées échangées', [s(1, V_22U, ['3', '3'], M_22_ECH, 'a')]),
            e('{{ya}}', M_22_ORI, "Ordonnée de l'origine",
              [s(1, V_22U, ['3', '-1'], M_22_ORI, "y de l'origine")], 'y_origine = b')]),
]

# --- 37a1b7ab : milieu d'un segment et vecteurs --------------------------------------------------
M_37_INV = ("{{if:t>0|Le rapport est renversé : $AI$ est plus court que $AB$."
            "|Le rapport est renversé : $AB$ est plus long que $AI$.}}")
M_37_INV0 = "Le rapport est renversé : $AB$ est plus long que $AI$."
M_37_INV1 = "Le rapport est renversé : $AI$ est plus court que $AB$."
M_37_OPP = "Les deux vecteurs ont le même sens : le coefficient est positif."
M_37_OPP2 = ("{{if:t>0|$\\overrightarrow{BA}$ et $\\overrightarrow{IA}$ ont le même sens : le"
             " coefficient est positif.|$\\overrightarrow{IA}$ et $\\overrightarrow{IB}$ sont de sens"
             " contraires : le coefficient est négatif.}}")
M_37_OPP2_1 = "$\\overrightarrow{BA}$ et $\\overrightarrow{IA}$ ont le même sens : le coefficient est positif."
M_37_OPP2_0 = "$\\overrightarrow{IA}$ et $\\overrightarrow{IB}$ sont de sens contraires : le coefficient est négatif."
M_37_DEMI = ("{{if:t>0|Le rapport est renversé : $BA$ est plus long que $IA$."
             "|$I$ est le milieu, mais $IA$ et $IB$ ont la même longueur : il n'y a pas de"
             " moitié entre eux.}}")
M_37_DEMI1 = "Le rapport est renversé : $BA$ est plus long que $IA$."
M_37_DEMI0 = ("$I$ est le milieu, mais $IA$ et $IB$ ont la même longueur : il n'y a pas de moitié"
              " entre eux.")
LOT['37a1b7ab'] = [
    (1, 0, [e('{{eval:2^(2*(t)-1)}}', M_37_INV, 'Rapport renversé',
              [s(1, {'t': 0}, '\\frac{1}{2}', M_37_INV0, '½ (t = 0)'),
               s(1, {'t': 1}, '2', M_37_INV1, '2 (t = 1)')]),
            e('{{eval:-2^(1-2*(t))}}', M_37_OPP, 'Opposé',
              [s(1, {'t': 0}, '-2', M_37_OPP, '−2 (t = 0)'),
               s(1, {'t': 1}, '-\\frac{1}{2}', M_37_OPP, '−½ (t = 1)')])]),
    (2, 0, [e('{{if:t>0|-2|1}}', M_37_OPP2, 'Opposé',
              [s(2, {'t': 1}, '-2', M_37_OPP2_1, '−2 (t = 1)'),
               s(2, {'t': 0}, '1', M_37_OPP2_0, '1 (t = 0)')]),
            e('\\frac{1}{2}', M_37_DEMI, 'Un demi',
              [s(2, {'t': 1}, '\\frac{1}{2}', M_37_DEMI1, '½ (t = 1)'),
               s(2, {'t': 0}, '\\frac{1}{2}', M_37_DEMI0, '½ (t = 0)')])]),
]

# --- 583398f7 : coordonnées d'un vecteur dans une base -------------------------------------------
M_58_SIG1 = "Attention au signe : recopie le coefficient de $\\vec{i}$ avec son signe."
M_58_SIG2 = "Attention au signe : recopie le coefficient de $\\vec{j}$ avec son signe."
M_58_ECH = ("Tu as échangé les coordonnées : la première est le coefficient de $\\vec{i}$, la seconde"
            " celui de $\\vec{j}$.")
M_58_ABS1 = ("{{if:t==0|Le coefficient de $\\vec{i}$ dans l'écriture de $\\vec{u}$ n'est pas nul :"
             " relis-la.|Il n'y a pas de $\\vec{i}$ dans l'écriture de $\\vec{u}$ : quel est alors son"
             " coefficient ?}}")
M_58_ABS1_0 = "Le coefficient de $\\vec{i}$ dans l'écriture de $\\vec{u}$ n'est pas nul : relis-la."
M_58_ABS1_1 = ("Il n'y a pas de $\\vec{i}$ dans l'écriture de $\\vec{u}$ : quel est alors son"
               " coefficient ?")
M_58_ABS2 = ("{{if:t==0|Il n'y a pas de $\\vec{j}$ dans l'écriture de $\\vec{u}$ : quel est alors son"
             " coefficient ?|Le coefficient de $\\vec{j}$ dans l'écriture de $\\vec{u}$ n'est pas nul :"
             " relis-la.}}")
M_58_ABS2_0 = ("Il n'y a pas de $\\vec{j}$ dans l'écriture de $\\vec{u}$ : quel est alors son"
               " coefficient ?")
M_58_ABS2_1 = "Le coefficient de $\\vec{j}$ dans l'écriture de $\\vec{u}$ n'est pas nul : relis-la."
M_58_UN = "Un vecteur qui n'apparaît pas dans l'écriture de $\\vec{u}$ n'a pas le coefficient $1$."
M_58_PQ = "Le coefficient de $\\vec{i}$ est négatif : garde son signe."
M_58_QP = "Tu as renversé la fraction : recopie le coefficient de $\\vec{i}$ tel quel."
M_58_B1 = ("Tu as donné le coefficient de $\\vec{j}$ : la première coordonnée est le coefficient de"
           " $\\vec{i}$.")
M_58_PQ2 = ("Tu as donné le coefficient de $\\vec{i}$ : la seconde coordonnée est le coefficient de"
            " $\\vec{j}$.")
V_58 = {'a': 3, 'b': -2}
V_58_3 = {'p': 1, 'q': 2, 'b': 3}
LOT['583398f7'] = [
    (0, 0, [e('{{eval:-(a)}}', M_58_SIG1, 'Signe', [s(0, V_58, ['-3', '-2'], M_58_SIG1, '−a')]),
            e('{{b}}', M_58_ECH, 'Coordonnées échangées', [s(0, V_58, ['-2', '-2'], M_58_ECH, 'b')],
              'a = b')]),
    (0, 1, [e('{{eval:-(b)}}', M_58_SIG2, 'Signe', [s(0, V_58, ['3', '2'], M_58_SIG2, '−b')]),
            e('{{a}}', M_58_ECH, 'Coordonnées échangées', [s(0, V_58, ['3', '3'], M_58_ECH, 'a')],
              'a = b')]),
    # t = 0 : u = a i, (a ; 0) ; t = 1 : u = a j, (0 ; a). La seconde erreur vaut la première
    # quand la case attend a (même valeur : le message de la première est lu).
    (1, 0, [e('{{if:t==0|0|{{a}}}}', M_58_ABS1, 'Vecteur absent',
              [s(1, {'t': 0, 'a': 4}, ['0', '0'], M_58_ABS1_0, '0 (t = 0)'),
               s(1, {'t': 1, 'a': 4}, ['4', '4'], M_58_ABS1_1, 'a (t = 1)')]),
            e('{{if:t==0|0|1}}', M_58_UN, 'Coefficient 1 pour un vecteur absent',
              [s(1, {'t': 1, 'a': 4}, ['1', '4'], M_58_UN, '1 (t = 1)')])]),
    (1, 1, [e('{{if:t==0|{{a}}|0}}', M_58_ABS2, 'Vecteur absent',
              [s(1, {'t': 0, 'a': 4}, ['4', '4'], M_58_ABS2_0, 'a (t = 0)'),
               s(1, {'t': 1, 'a': 4}, ['0', '0'], M_58_ABS2_1, '0 (t = 1)')]),
            e('{{if:t==0|1|0}}', M_58_UN, 'Coefficient 1 pour un vecteur absent',
              [s(1, {'t': 0, 'a': 4}, ['4', '1'], M_58_UN, '1 (t = 0)')])]),
    (2, 0, [e('{{b}}', M_58_ECH, 'Coefficients échangés', [s(2, V_58, ['-2', '-2'], M_58_ECH, 'b')],
              'a = b')]),
    (2, 1, [e('{{a}}', M_58_ECH, 'Coefficients échangés', [s(2, V_58, ['3', '3'], M_58_ECH, 'a')],
              'a = b')]),
    (3, 0, [e('\\frac{ {{p}} }{ {{q}} }', M_58_PQ, 'Signe perdu',
              [s(3, V_58_3, ['\\frac{1}{2}', '3'], M_58_PQ, 'p/q')]),
            e('-\\frac{ {{q}} }{ {{p}} }', M_58_QP, 'Fraction renversée',
              [s(3, V_58_3, ['-2', '3'], M_58_QP, '−q/p')]),
            e('{{b}}', M_58_B1, 'Coefficient de j', [s(3, V_58_3, ['3', '3'], M_58_B1, 'b')])]),
    (3, 1, [e('-\\frac{ {{p}} }{ {{q}} }', M_58_PQ2, 'Coefficient de i',
              [s(3, V_58_3, ['-\\frac{1}{2}', '-\\frac{1}{2}'], M_58_PQ2, '−p/q')]),
            e('{{eval:-(b)}}', M_58_SIG2, 'Signe', [s(3, V_58_3, ['-\\frac{1}{2}', '-3'], M_58_SIG2, '−b')])]),
]

# --- 5a97d95a : coordonnées du vecteur AB, d'un point ---------------------------------------------
M_5A_ORD = "Tu as calculé les coordonnées de $A$ moins celles de $B$ : c'est l'origine qu'on retranche à l'extrémité."
M_5A_SOM = "Tu as additionné les coordonnées : pour $\\overrightarrow{AB}$, on retranche celles de $A$ à celles de $B$."
M_5A_SOUS = "Tu as soustrait : on ajoute les coordonnées de $\\overrightarrow{AB}$ à celles de $A$ pour avoir $B$."
M_5A_VEC = ("Tu as recopié une coordonnée du vecteur : on cherche le point $B$, ajoute-la à celle de"
            " $A$.")
V_5A0 = {'ax': 2, 'ay': -1, 'bx': -3, 'by': 4}
V_5A1 = {'ax': 2, 'ay': -1, 'u1': 3, 'u2': -5}
V_5A2 = {'ax': 3, 'ay': 2, 'bx': -1, 'by': 5}
LOT['5a97d95a'] = [
    (0, 0, [e('{{eval:(ax)-(bx)}}', M_5A_ORD, 'A − B', [s(0, V_5A0, ['5', '5'], M_5A_ORD, 'x_A − x_B')]),
            e('{{eval:(ax)+(bx)}}', M_5A_SOM, 'Somme', [s(0, V_5A0, ['-1', '5'], M_5A_SOM, 'x_A + x_B')],
              'x_A = 0')]),
    (0, 1, [e('{{eval:(ay)-(by)}}', M_5A_ORD, 'A − B', [s(0, V_5A0, ['-5', '-5'], M_5A_ORD, 'y_A − y_B')]),
            e('{{eval:(ay)+(by)}}', M_5A_SOM, 'Somme', [s(0, V_5A0, ['-5', '3'], M_5A_SOM, 'y_A + y_B')],
              'y_A = 0')]),
    (1, 0, [e('{{eval:(ax)-(u1)}}', M_5A_SOUS, 'Soustraction', [s(1, V_5A1, ['-1', '-6'], M_5A_SOUS, 'x_A − u₁')]),
            e('{{u1}}', M_5A_VEC, 'Coordonnée du vecteur', [s(1, V_5A1, ['3', '-6'], M_5A_VEC, 'u₁')],
              'x_A = 0')]),
    (1, 1, [e('{{eval:(ay)-(u2)}}', M_5A_SOUS, 'Soustraction', [s(1, V_5A1, ['5', '4'], M_5A_SOUS, 'y_A − u₂')]),
            e('{{u2}}', M_5A_VEC, 'Coordonnée du vecteur', [s(1, V_5A1, ['5', '-5'], M_5A_VEC, 'u₂')],
              'y_A = 0')]),
    (2, 0, [e('{{eval:((ax)-(bx))/2}}', M_5A_ORD, 'A − B', [s(2, V_5A2, ['2', '0.5'], M_5A_ORD, 'x_A − x_B')]),
            e('{{eval:((ax)+(bx))/2}}', M_5A_SOM, 'Somme', [s(2, V_5A2, ['1', '0.5'], M_5A_SOM, 'x_A + x_B')])]),
    (2, 1, [e('{{eval:(ay)-(by)/2}}', M_5A_ORD, 'A − B', [s(2, V_5A2, ['-2', '-0.5'], M_5A_ORD, 'y_A − y_B')]),
            e('{{eval:(ay)+(by)/2}}', M_5A_SOM, 'Somme', [s(2, V_5A2, ['-2', '4.5'], M_5A_SOM, 'y_A + y_B')],
              'y_A = 0')]),
]

# --- 6514d084 : trois points alignés --------------------------------------------------------------
M_65_XA = ("Tu as donné l'abscisse du vecteur $\\overrightarrow{AC}$ : ajoute-lui celle de $A$ pour"
           " avoir l'abscisse de $C$.")
M_65_SIG = "$\\overrightarrow{AC}$ se calcule $x_C-x_A$ : on ajoute $x_A$ au déplacement, on ne le retranche pas."
M_65_K = ("Tu as pris $\\overrightarrow{AC}=\\overrightarrow{AB}$ : compare les ordonnées pour trouver"
          " combien de fois $\\overrightarrow{AB}$ il faut.")
V_65 = {'k': 3, 'ax': 1, 'ay': -2, 'r1': 2, 'r2': 2}
LOT['6514d084'] = [
    (1, 0, [e('{{eval:(k)*(r1)}}', M_65_XA, 'x_A oublié', [s(1, V_65, '6', M_65_XA, 'k r₁')]),
            e('{{eval:(ax)-(k)*(r1)}}', M_65_SIG, 'Déplacement retranché', [s(1, V_65, '-5', M_65_SIG, 'x_A − k r₁')]),
            e('{{eval:(ax)+(r1)}}', M_65_K, 'Coefficient oublié', [s(1, V_65, '3', M_65_K, 'x_A + r₁')])]),
]

# --- 84227334 : critère de colinéarité ------------------------------------------------------------
M_84_CROIX = "Les produits en croix se font en diagonale : $m\\times y_{\\vec{v}}=x_{\\vec{v}}\\times y_{\\vec{u}}$."
M_84_DIV = ("Dans $m\\times y_{\\vec{v}}=x_{\\vec{v}}\\times y_{\\vec{u}}$, on isole $m$ en divisant par"
            " le nombre qui le multiplie.")
M_84_SIG = "Le déterminant est nul : $m\\times y_{\\vec{v}}-y_{\\vec{u}}\\times x_{\\vec{v}}=0$, attention au signe en passant de l'autre côté."
V_84 = {'u2': 3, 'v1': 4, 'v2': 6}
LOT['84227334'] = [
    (1, 0, [e('{{eval:(v1)*(v2)/(u2)}}', M_84_DIV, 'Mauvaise division', [s(1, V_84, '8', M_84_DIV, 'v₁ v₂ / u₂')]),
            e('{{eval:-(u2)*(v1)/(v2)}}', M_84_SIG, 'Signe', [s(1, V_84, '-2', M_84_SIG, '−u₂ v₁ / v₂')]),
            e('{{eval:(u2)*(v2)/(v1)}}', M_84_CROIX, 'Produit en croix faux',
              [s(1, V_84, '\\frac{9}{2}', M_84_CROIX, 'u₂ v₂ / v₁')], '|v₁| = |v₂|')]),
]

# --- 8d099a87 : produit d'un vecteur par un réel, lu sur la figure --------------------------------
M_8D_SENS = "Compare le sens des deux flèches : le signe du coefficient en dépend."
M_8D_INV = "Le rapport est renversé : compare la longueur de $\\vec{v}$ à celle de $\\vec{u}$, pas l'inverse."
V_8D = {'a': 1, 'b': -1, 'n': 3, 't': 0, 'sg': -1}
LOT['8d099a87'] = [
    (1, 0, [e('{{eval:-(sg)*(m)/(1+(t))}}', M_8D_SENS, 'Sens oublié', [s(1, V_8D, '3', M_8D_SENS, 'opposé')]),
            e('{{eval:(sg)*(1+(t))/(m)}}', M_8D_INV, 'Rapport renversé',
              [s(1, V_8D, '-\\frac{1}{3}', M_8D_INV, 'inverse')])]),
]

# --- 930711ec : déterminant de deux vecteurs ------------------------------------------------------
M_93_SOM = "Le déterminant est une différence de produits en croix, pas leur somme."
M_93_OPP = "Tu as fait les produits en croix dans l'autre ordre : $\\det(\\vec{u},\\vec{v})=x_{\\vec{u}}y_{\\vec{v}}-y_{\\vec{u}}x_{\\vec{v}}$."
M_93_DROIT = "Les produits se font en croix : abscisse de l'un par ordonnée de l'autre."
M_93_OPP2 = "Tu as fait les produits en croix dans l'autre ordre : l'abscisse de $\\overrightarrow{AB}$ va avec l'ordonnée de $\\overrightarrow{AC}$."
M_93_PTS = ("Tu as utilisé les coordonnées des points $B$ et $C$ : calcule d'abord celles des vecteurs"
            " $\\overrightarrow{AB}$ et $\\overrightarrow{AC}$.")
V_930 = {'u1': 3, 'u2': -2, 'v1': 4, 'v2': 5}
V_931 = {'p': 1, 'q': 2, 'r': 2, 'u2': 3, 'v1': -2}
V_932 = {'ax': 1, 'ay': 2, 'bx': 4, 'by': 3, 'cx': -1, 'cy': 5}
LOT['930711ec'] = [
    (0, 0, [e('{{eval:(u1)*(v2)+(u2)*(v1)}}', M_93_SOM, 'Somme des produits', [s(0, V_930, '7', M_93_SOM, 'somme')]),
            e('{{eval:(u2)*(v1)-(u1)*(v2)}}', M_93_OPP, 'Ordre inversé', [s(0, V_930, '-23', M_93_OPP, 'opposé')]),
            e('{{eval:(u1)*(v1)-(u2)*(v2)}}', M_93_DROIT, 'Produits non croisés',
              [s(0, V_930, '22', M_93_DROIT, 'u₁v₁ − u₂v₂')], 'v₁ = v₂ ou u₁ = −u₂')]),
    (1, 0, [e('{{eval:(p)*(r)+(u2)*(v1)}}', M_93_SOM, 'Somme des produits', [s(1, V_931, '-4', M_93_SOM, 'somme')]),
            e('{{eval:(u2)*(v1)-(p)*(r)}}', M_93_OPP, 'Ordre inversé', [s(1, V_931, '-8', M_93_OPP, 'opposé')]),
            e('{{eval:(p)/(q)*(v1)-(u2)*(q)*(r)}}', M_93_DROIT, 'Produits non croisés',
              [s(1, V_931, '-13', M_93_DROIT, 'u₁v₁ − u₂v₂')],
              'p = 1, q = 3, u₂ = −5, v₁ = −3, r = −1')]),
    (2, 0, [e('{{eval:((by)-(ay))*((cx)-(ax))-((bx)-(ax))*((cy)-(ay))}}', M_93_OPP2, 'Ordre inversé',
              [s(2, V_932, '-11', M_93_OPP2, 'opposé')]),
            e('{{eval:((bx)-(ax))*((cy)-(ay))+((by)-(ay))*((cx)-(ax))}}', M_93_SOM, 'Somme des produits',
              [s(2, V_932, '7', M_93_SOM, 'somme')]),
            e('{{eval:(bx)*(cy)-(by)*(cx)}}', M_93_PTS, 'Coordonnées des points',
              [s(2, V_932, '23', M_93_PTS, 'x_B y_C − y_B x_C')],
              'A(−3 ; 0), B(−6 ; −6), C(3 ; −6)')]),
]

# --- b9f06686 : coordonnées d'une somme de vecteurs -----------------------------------------------
M_B9_DIF = "Tu as soustrait : pour $\\vec{u}+\\vec{v}$, on additionne les coordonnées."
M_B9_U = ("Tu as additionné les deux coordonnées de $\\vec{u}$ : on additionne l'abscisse de $\\vec{u}$"
          " et celle de $\\vec{v}$.")
M_B9_V = ("Tu as additionné les deux coordonnées de $\\vec{v}$ : on additionne l'ordonnée de $\\vec{u}$"
          " et celle de $\\vec{v}$.")
M_B9_PROD = "Tu as multiplié les coordonnées : pour $\\vec{u}+\\vec{v}$, on les additionne."
M_B9_ORD = "Tu as calculé $\\vec{v}-\\vec{u}$ : l'ordre compte, c'est $\\vec{u}-\\vec{v}$."
M_B9_SOM = "Tu as additionné : pour $\\vec{u}-\\vec{v}$, on retranche les coordonnées de $\\vec{v}$."
M_B9_AC = ("Tu as calculé $A$ moins $C$ : par la relation de Chasles, la somme est"
           " $\\overrightarrow{AC}$, extrémité moins origine.")
M_B9_BC = ("Tu as donné les coordonnées de $\\overrightarrow{BC}$ seul : ajoute-leur celles de"
           " $\\overrightarrow{AB}$.")
M_B9_AB = ("Tu as donné les coordonnées de $\\overrightarrow{AB}$ seul : ajoute-leur celles de"
           " $\\overrightarrow{BC}$.")
M_B9_Q = "Tu as oublié de multiplier les coordonnées de $\\vec{v}$ par son coefficient."
M_B9_P = "Tu as oublié de multiplier les coordonnées de $\\vec{u}$ par son coefficient."
M_B9_QS = "Attention au signe du coefficient de $\\vec{v}$ : il compte dans le produit."
V_B9 = {'u1': 3, 'u2': -2, 'v1': -5, 'v2': 4}
V_B92 = {'ax': 1, 'ay': 2, 'bx': -3, 'by': 5, 'cx': 4, 'cy': -1}
V_B92B = {'ax': 1, 'ay': 2, 'bx': -3, 'by': 6, 'cx': 4, 'cy': -1}
V_B93 = {'p': 2, 'q': -3, 'u1': 3, 'u2': -2, 'v1': -1, 'v2': 4}
LOT['b9f06686'] = [
    (0, 0, [e('{{eval:(u1)-(v1)}}', M_B9_DIF, 'Différence', [s(0, V_B9, ['8', '2'], M_B9_DIF, 'u₁ − v₁')], 'v₁ = 0'),
            e('{{eval:(u1)+(u2)}}', M_B9_U, 'Coordonnées de u additionnées',
              [s(0, V_B9, ['1', '2'], M_B9_U, 'u₁ + u₂')], 'v₁ = u₂'),
            e('{{eval:(u1)*(v1)}}', M_B9_PROD, 'Produit', [s(0, V_B9, ['-15', '2'], M_B9_PROD, 'u₁ v₁')],
              'u₁ = v₁ = 0, u₁ = v₁ = 2')]),
    (0, 1, [e('{{eval:(u2)-(v2)}}', M_B9_DIF, 'Différence', [s(0, V_B9, ['-2', '-6'], M_B9_DIF, 'u₂ − v₂')], 'v₂ = 0'),
            e('{{eval:(v1)+(v2)}}', M_B9_V, 'Coordonnées de v additionnées',
              [s(0, V_B9, ['-2', '-1'], M_B9_V, 'v₁ + v₂')], 'v₁ = u₂'),
            e('{{eval:(u2)*(v2)}}', M_B9_PROD, 'Produit', [s(0, V_B9, ['-2', '-8'], M_B9_PROD, 'u₂ v₂')],
              'u₂ = v₂ = 0, u₂ = v₂ = 2')]),
    (1, 0, [e('{{eval:(v1)-(u1)}}', M_B9_ORD, 'v − u', [s(1, V_B9, ['-8', '-6'], M_B9_ORD, 'v₁ − u₁')], 'u₁ = v₁'),
            e('{{eval:(u1)+(v1)}}', M_B9_SOM, 'Somme', [s(1, V_B9, ['-2', '-6'], M_B9_SOM, 'u₁ + v₁')], 'v₁ = 0')]),
    (1, 1, [e('{{eval:(v2)-(u2)}}', M_B9_ORD, 'v − u', [s(1, V_B9, ['8', '6'], M_B9_ORD, 'v₂ − u₂')], 'u₂ = v₂'),
            e('{{eval:(u2)+(v2)}}', M_B9_SOM, 'Somme', [s(1, V_B9, ['8', '2'], M_B9_SOM, 'u₂ + v₂')], 'v₂ = 0')]),
    (2, 0, [e('{{eval:(ax)-(cx)}}', M_B9_AC, 'A − C', [s(2, V_B92, ['-3', '-3'], M_B9_AC, 'x_A − x_C')]),
            e('{{eval:(cx)-(bx)}}', M_B9_BC, 'BC seul', [s(2, V_B92, ['7', '-3'], M_B9_BC, 'x_C − x_B')]),
            e('{{eval:(bx)-(ax)}}', M_B9_AB, 'AB seul', [s(2, V_B92, ['-4', '-3'], M_B9_AB, 'x_B − x_A')])]),
    (2, 1, [e('{{eval:(ay)-(cy)}}', M_B9_AC, 'A − C', [s(2, V_B92, ['3', '3'], M_B9_AC, 'y_A − y_C')]),
            e('{{eval:(cy)-(by)}}', M_B9_BC, 'BC seul', [s(2, V_B92, ['3', '-6'], M_B9_BC, 'y_C − y_B')], 'y_B = y_A'),
            e('{{eval:(by)-(ay)}}', M_B9_AB, 'AB seul', [s(2, V_B92B, ['3', '4'], M_B9_AB, 'y_B − y_A')], 'y_B = y_C')]),
    (3, 0, [e('{{eval:(p)*(u1)+(v1)}}', M_B9_Q, 'Coefficient de v oublié',
              [s(3, V_B93, ['5', '-16'], M_B9_Q, 'p u₁ + v₁')], 'v₁ = 0'),
            e('{{eval:(u1)+(q)*(v1)}}', M_B9_P, 'Coefficient de u oublié',
              [s(3, V_B93, ['6', '-16'], M_B9_P, 'u₁ + q v₁')], 'u₁ = 0'),
            e('{{eval:(p)*(u1)-(q)*(v1)}}', M_B9_QS, 'Signe du coefficient de v',
              [s(3, V_B93, ['3', '-16'], M_B9_QS, 'p u₁ − q v₁')], 'v₁ = 0')]),
    (3, 1, [e('{{eval:(p)*(u2)+(v2)}}', M_B9_Q, 'Coefficient de v oublié',
              [s(3, V_B93, ['9', '0'], M_B9_Q, 'p u₂ + v₂')], 'v₂ = 0'),
            e('{{eval:(u2)+(q)*(v2)}}', M_B9_P, 'Coefficient de u oublié',
              [s(3, V_B93, ['9', '-14'], M_B9_P, 'u₂ + q v₂')], 'u₂ = 0'),
            e('{{eval:(p)*(u2)-(q)*(v2)}}', M_B9_QS, 'Signe du coefficient de v',
              [s(3, V_B93, ['9', '8'], M_B9_QS, 'p u₂ − q v₂')], 'v₂ = 0')]),
]

# --- cf08f061 : norme d'un vecteur ----------------------------------------------------------------
M_CF_SOM = "Tu as ajouté les coordonnées : la norme se calcule avec leurs carrés, sous une racine carrée."
M_CF_RAC = "Tu as calculé $x^2+y^2$ : la norme est la racine carrée de cette somme."
M_CF_CAR = "Les coordonnées s'élèvent au carré avant d'être ajoutées, sous la racine."
V_CF0 = {'c': 25, 'r': 5, 't': 0, 'x': 3, 'y': 4, 'sx': 1, 'sy': -1}
V_CF1 = {'c': 13, 't': 0, 'x': 2, 'y': 3, 'sx': 1, 'sy': -1}
V_CF2 = {'c': 40, 'k': 2, 'm': 10, 't': 0, 'x': 2, 'y': 6, 'sx': 1, 'sy': 1}
V_CF3 = {'r': 10, 't': 0, 'x': 6, 'y': 8, 'sx': 1, 'sy': 1}
V_CF3B = {'r': 5, 't': 2, 'x': 3, 'y': 4, 'sx': 1, 'sy': -1}


def norme(vi, v, somme, carres, racine):
    return [(vi, 0, [
        e('{{eval:(x)+(y)}}', M_CF_SOM, 'Coordonnées ajoutées', [s(vi, v, somme, M_CF_SOM, 'x + y')]),
        e('{{eval:(x)^2+(y)^2}}', M_CF_RAC, 'Racine oubliée', [s(vi, v, carres, M_CF_RAC, 'x² + y²')]),
        e('\\sqrt{ {{eval:(x)+(y)}} }', M_CF_CAR, 'Carrés oubliés', [s(vi, v, racine, M_CF_CAR, '√(x + y)')])])]


LOT['cf08f061'] = (norme(0, V_CF0, '7', '25', '\\sqrt{7}') + norme(1, V_CF1, '5', '13', '\\sqrt{5}')
                   + norme(2, V_CF2, '8', '40', '2\\sqrt{2}') + [
    (3, 0, [e('{{eval:((x)+(y))/10}}', M_CF_SOM, 'Coordonnées ajoutées', [s(3, V_CF3, '1.4', M_CF_SOM, 'x + y')]),
            e('{{eval:((x)^2+(y)^2)/100}}', M_CF_RAC, 'Racine oubliée',
              [s(3, V_CF3B, '0.25', M_CF_RAC, 'x² + y²')], 't = 0 : 0,6² + 0,8² = 1'),
            e('\\sqrt{ {{eval:((x)+(y))/10}} }', M_CF_CAR, 'Carrés oubliés',
              [s(3, V_CF3, '\\sqrt{1.4}', M_CF_CAR, '√(x + y)')])]),
])

# --- f26e24b9 : coordonnées du produit d'un vecteur par un réel ------------------------------------
M_F2_K1 = "Tu as oublié de multiplier l'abscisse de $\\vec{u}$ par le réel."
M_F2_SEUL = "Le réel multiplie les deux coordonnées de $\\vec{u}$, pas seulement la première."
M_F2_ADD = "Tu as ajouté le réel : on multiplie chaque coordonnée de $\\vec{u}$ par lui."
M_F2_OPP = "Attention au signe du réel : il compte dans le produit."
M_F2_Q = "Multiplier par une fraction, c'est multiplier par le numérateur et diviser par le dénominateur."
M_F2_INV = "Le rapport est renversé : on cherche par combien multiplier $\\vec{u}$ pour obtenir $\\vec{v}$."
M_F2_N = "Tu as comparé à $\\vec{u}$ sans tenir compte de ses coordonnées : divise celles de $\\vec{v}$ par celles de $\\vec{u}$."
M_F2_SIG = "Compare les signes des coordonnées de $\\vec{u}$ et de $\\vec{v}$ : le signe de $k$ en dépend."
V_F20 = {'k': -4, 'u1': 3, 'u2': -2}
V_F21 = {'p': 2, 'q': 3, 's': -1, 'r1': 2, 'r2': -1}
V_F22 = {'d': 2, 'n': -3, 'r1': 2, 'r2': -1}
LOT['f26e24b9'] = [
    (0, 0, [e('{{u1}}', M_F2_K1, 'Réel oublié', [s(0, V_F20, ['3', '8'], M_F2_K1, 'u₁')]),
            e('{{eval:(k)+(u1)}}', M_F2_ADD, 'Réel ajouté', [s(0, V_F20, ['-1', '8'], M_F2_ADD, 'k + u₁')],
              'k = u₁ = 2')]),
    (0, 1, [e('{{u2}}', M_F2_SEUL, 'Première coordonnée seule',
              [s(0, V_F20, ['-12', '-2'], M_F2_SEUL, 'u₂')]),
            e('{{eval:(k)+(u2)}}', M_F2_ADD, 'Réel ajouté', [s(0, V_F20, ['-12', '-6'], M_F2_ADD, 'k + u₂')],
              'k = u₂ = 2')]),
    (1, 0, [e('{{eval:-(s)*(p)*(r1)}}', M_F2_OPP, 'Signe', [s(1, V_F21, ['4', '2'], M_F2_OPP, 'opposé')]),
            e('{{eval:(s)*(p)*(q)*(r1)}}', M_F2_Q, 'Dénominateur oublié',
              [s(1, V_F21, ['-12', '2'], M_F2_Q, 'p q r₁')])]),
    (1, 1, [e('{{eval:-(s)*(p)*(r2)}}', M_F2_OPP, 'Signe', [s(1, V_F21, ['-4', '-2'], M_F2_OPP, 'opposé')]),
            e('{{eval:(s)*(p)*(q)*(r2)}}', M_F2_Q, 'Dénominateur oublié',
              [s(1, V_F21, ['-4', '6'], M_F2_Q, 'p q r₂')])]),
    (2, 0, [e('{{eval:-(n)/(d)}}', M_F2_SIG, 'Signe', [s(2, V_F22, '\\frac{3}{2}', M_F2_SIG, '−n/d')]),
            e('{{eval:(d)/(n)}}', M_F2_INV, 'Rapport renversé',
              [s(2, V_F22, '-\\frac{2}{3}', M_F2_INV, 'd/n')], 'd = 1, n = −1'),
            e('{{n}}', M_F2_N, 'Dénominateur oublié', [s(2, V_F22, '-3', M_F2_N, 'n')], 'd = 1')]),
]

# --- f53ad892 : deux droites parallèles -----------------------------------------------------------
M_F5_YC = ("Tu as donné l'ordonnée du vecteur $\\overrightarrow{CD}$ : ajoute-lui celle de $C$ pour"
           " avoir $m$.")
M_F5_SIG = "$\\overrightarrow{CD}$ se calcule $y_D-y_C$ : on ajoute $y_C$ au déplacement, on ne le retranche pas."
M_F5_K = ("Tu as pris $\\overrightarrow{CD}=\\overrightarrow{AB}$ : compare les abscisses pour trouver"
          " combien de fois $\\overrightarrow{AB}$ il faut.")
V_F5 = {'k': 2, 'ax': 0, 'ay': 1, 'cx': 1, 'cy': -2, 'r1': 2, 'r2': 1}
LOT['f53ad892'] = [
    (1, 0, [e('{{eval:(k)*(r2)}}', M_F5_YC, 'y_C oublié', [s(1, V_F5, '2', M_F5_YC, 'k r₂')]),
            e('{{eval:(cy)-(k)*(r2)}}', M_F5_SIG, 'Déplacement retranché', [s(1, V_F5, '-4', M_F5_SIG, 'y_C − k r₂')]),
            e('{{eval:(cy)+(r2)}}', M_F5_K, 'Coefficient oublié', [s(1, V_F5, '-1', M_F5_K, 'y_C + r₂')])]),
]

# --- 835b0d8b : colinéaires si et seulement si det nul (démonstration) ----------------------------
M_83_SIG = "Le déterminant est une différence : les deux produits se retranchent, ils ne s'ajoutent pas."
M_83_UX = "On isole $y$ en divisant les deux membres par le nombre qui multiplie $y$."
M_83_K = "Tu as divisé aussi le coefficient de $k$ : seul le nombre qui multiplie $y$ disparaît."
V_83 = {'ux': 2, 'uy': 3}
LOT['835b0d8b'] = [
    (0, 0, [e('{{eval:2*(ux)*(uy)}}k', M_83_SIG, 'Produits ajoutés', [s(0, V_83, '12k', M_83_SIG, '2 u_x u_y k')])]),
    (1, 0, [e('{{ux}}k', M_83_UX, 'Mauvais coefficient', [s(1, V_83, '2k', M_83_UX, 'u_x k')], 'u_x = u_y'),
            e('k', M_83_K, 'Coefficient perdu', [s(1, V_83, 'k', M_83_K, 'k')])]),
]

# --- bd2b748e : colinéaires si et seulement si coordonnées proportionnelles (démonstration) --------
M_BD_UX = "Tu as oublié $k$ : chaque coordonnée de $\\vec{u}$ est multipliée par $k$."
M_BD_K = "Tu as oublié la coordonnée de $\\vec{u}$ : elle est multipliée par $k$."
M_BD_UY = "Devant $\\vec{i}$, c'est l'abscisse de $\\vec{u}$ qui est multipliée par $k$, pas son ordonnée."
M_BD_UXX = "Les produits en croix associent l'abscisse de l'un à l'ordonnée de l'autre."
M_BD_UYY = "Les produits en croix mélangent les deux vecteurs : l'ordonnée de $\\vec{u}$ va avec l'abscisse de $\\vec{v}$."
LOT['bd2b748e'] = [
    (0, 0, [e('{{ux}}', M_BD_UX, 'k oublié', [s(0, V_83, '2', M_BD_UX, 'u_x')]),
            e('k', M_BD_K, 'Coordonnée oubliée', [s(0, V_83, 'k', M_BD_K, 'k')]),
            e('{{uy}}k', M_BD_UY, 'Ordonnée au lieu de l\'abscisse', [s(0, V_83, '3k', M_BD_UY, 'u_y k')],
              'u_x = u_y')]),
    (2, 0, [e('{{uy}}y', M_BD_UYY, 'Ordonnées ensemble', [s(2, V_83, '3y', M_BD_UYY, 'u_y y')]),
            e('{{ux}}x', M_BD_UXX, 'Abscisses ensemble', [s(2, V_83, '2x', M_BD_UXX, 'u_x x')], 'u_x = u_y')]),
]

# --- 6bd8366f : barycentre ------------------------------------------------------------------------
M_6B_UN = "Tu as pris le coefficient de $A$ : $G$ est plus près du point qui a le plus grand coefficient."
M_6B_K = "$G$ est entre $A$ et $B$ : $\\overrightarrow{AG}$ est une fraction de $\\overrightarrow{AB}$, plus petite que 1."
M_6B_INV = "La fraction est renversée : $G$ est entre $A$ et $B$, donc $AG$ est plus court que $AB$."
M_6B_TIERS = "Tu as pris le tiers de $\\overrightarrow{AB}$ : ici $\\overrightarrow{AG}$ en vaut les deux tiers."
M_6B_MIL = "Tu as donné le milieu de $[AB]$ : $G$ n'est pas au milieu, ses coefficients ne sont pas égaux."
M_6B_SOM = "Tu as ajouté les coordonnées : la moyenne se calcule en divisant la somme par 3."
M_6B_AB = "La moyenne porte sur les trois points : n'oublie pas $C$."
V_6B1 = {'m1': 2, 'm2': -1, 'xa': 1, 'xb': 7, 'ya': 2, 'yb': -1}
V_6B2 = {'a1': 4, 'a2': 0, 'b1': -3, 'b2': 1, 'c1': 2, 'c2': -7, 'g1': 1, 'g2': -2}
LOT['6bd8366f'] = [
    (0, 0, [e('\\frac{1}{ {{eval:k+1}} }', M_6B_UN, 'Coefficient de A', [s(0, {'k': 2}, '\\frac{1}{3}', M_6B_UN, '1/(k+1)')]),
            e('{{k}}', M_6B_K, 'Coefficient de B', [s(0, {'k': 2}, '2', M_6B_K, 'k')]),
            e('\\frac{ {{eval:k+1}} }{ {{k}} }', M_6B_INV, 'Fraction renversée',
              [s(0, {'k': 2}, '\\frac{3}{2}', M_6B_INV, '(k+1)/k')])]),
    (1, 0, [e('{{eval:(xa)+(m1)}}', M_6B_TIERS, 'Un tiers', [s(1, V_6B1, ['3', '0'], M_6B_TIERS, 'x_A + m₁')]),
            e('{{eval:(xa)+3*(m1)/2}}', M_6B_MIL, 'Milieu', [s(1, V_6B1, ['4', '0'], M_6B_MIL, 'milieu')])]),
    (1, 1, [e('{{eval:(ya)+(m2)}}', M_6B_TIERS, 'Un tiers', [s(1, V_6B1, ['5', '1'], M_6B_TIERS, 'y_A + m₂')],
              'm₂ = 0'),
            e('{{eval:(ya)+3*(m2)/2}}', M_6B_MIL, 'Milieu', [s(1, V_6B1, ['5', '0.5'], M_6B_MIL, 'milieu')],
              'm₂ = 0')]),
    (2, 0, [e('{{eval:3*(g1)}}', M_6B_SOM, 'Somme sans diviser', [s(2, V_6B2, ['3', '-2'], M_6B_SOM, 'somme')],
              'g₁ = 0'),
            e('{{eval:((a1)+(b1))/2}}', M_6B_AB, 'Moyenne de A et B', [s(2, V_6B2, ['0.5', '-2'], M_6B_AB, '(a₁ + b₁)/2')],
              'c₁ = g₁')]),
    (2, 1, [e('{{eval:3*(g2)}}', M_6B_SOM, 'Somme sans diviser', [s(2, V_6B2, ['1', '-6'], M_6B_SOM, 'somme')],
              'g₂ = 0'),
            e('{{eval:((a2)+(b2))/2}}', M_6B_AB, 'Moyenne de A et B', [s(2, V_6B2, ['1', '0.5'], M_6B_AB, '(a₂ + b₂)/2')],
              'c₂ = g₂')]),
]

# --- d4db2207 : les médianes concourent (démonstration) --------------------------------------------
M_D4_UN = "$A'$ est le milieu de $[BC]$ : la somme $\\overrightarrow{GB}+\\overrightarrow{GC}$ est plus longue que $\\overrightarrow{GA'}$."
M_D4_DEMI = "Le rapport est renversé : $\\overrightarrow{GA'}$ est la moitié de la somme, pas l'inverse."
M_D4_TIERS = "Tu as pris $GA'$ : $\\overrightarrow{AG}$ va de $A$ à $G$, qui est plus loin de $A$ que de $A'$."
M_D4_MOIT = "$G$ n'est pas au milieu de $[AA']$ : $GA=2\\,GA'$."
M_D4_DEUX = "$G$ est entre $A$ et $A'$ : $\\overrightarrow{AG}$ est une fraction de $\\overrightarrow{AA'}$, plus petite que 1."
LOT['d4db2207'] = [
    (0, 0, [e('1', M_D4_UN, 'Un', [s(0, {}, '1', M_D4_UN, '1')]),
            e('\\frac{1}{2}', M_D4_DEMI, 'Un demi', [s(0, {}, '\\frac{1}{2}', M_D4_DEMI, '½')])]),
    (2, 0, [e('\\frac{1}{3}', M_D4_TIERS, 'Un tiers', [s(2, {}, '\\frac{1}{3}', M_D4_TIERS, '⅓')]),
            e('\\frac{1}{2}', M_D4_MOIT, 'Un demi', [s(2, {}, '\\frac{1}{2}', M_D4_MOIT, '½')]),
            e('2', M_D4_DEUX, 'Deux', [s(2, {}, '2', M_D4_DEUX, '2')])]),
]

# --- 574142b3 : coordonnées du milieu (démonstration) ----------------------------------------------
M_57_UN = "Regroupe les $x_I$ : il y en a un dans chaque membre de l'égalité."
M_57_DEMI = "On cherche le coefficient de $x_I$ une fois les $x_I$ regroupés, pas ce qu'on divise ensuite."
M_57_DIF = "Tu as calculé la moitié de $x_B-x_A$ : c'est la moitié de $\\overrightarrow{AB}$, ajoute-la à $x_A$."
M_57_SOM = "Tu as ajouté les coordonnées sans diviser par 2."
M_57_DIFY = "Tu as calculé la moitié de $y_B-y_A$ : c'est la moitié de $\\overrightarrow{AB}$, ajoute-la à $y_A$."
V_57 = {'m1': 2, 'm2': 2, 'xa': 1, 'xb': 5, 'ya': -3, 'yb': 1}
LOT['574142b3'] = [
    (1, 0, [e('1', M_57_UN, 'Un', [s(1, {}, '1', M_57_UN, '1')]),
            e('\\frac{1}{2}', M_57_DEMI, 'Un demi', [s(1, {}, '\\frac{1}{2}', M_57_DEMI, '½')])]),
    (2, 0, [e('{{m1}}', M_57_DIF, 'Demi-différence', [s(2, V_57, ['2', '-1'], M_57_DIF, '(x_B − x_A)/2')], 'x_A = 0'),
            e('{{eval:2*(xa)+2*(m1)}}', M_57_SOM, 'Somme sans diviser', [s(2, V_57, ['6', '-1'], M_57_SOM, 'x_A + x_B')],
              'x_A + m₁ = 0')]),
    (2, 1, [e('{{m2}}', M_57_DIFY, 'Demi-différence', [s(2, V_57, ['3', '2'], M_57_DIFY, '(y_B − y_A)/2')], 'y_A = 0'),
            e('{{eval:2*(ya)+2*(m2)}}', M_57_SOM, 'Somme sans diviser', [s(2, V_57, ['3', '-2'], M_57_SOM, 'y_A + y_B')],
              'y_A + m₂ = 0')]),
]

# --- b1b7bfc1 : les hauteurs sont concourantes (démonstration) -------------------------------------
M_B1_UN = "$\\overrightarrow{BC}$ et $\\overrightarrow{CB}$ sont de sens contraires : le coefficient est négatif."
M_B1_DEUX = "$\\overrightarrow{AR}$ et $\\overrightarrow{AQ}$ ont la même longueur, celle de $BC$."
LOT['b1b7bfc1'] = [
    (1, 0, [e('1', M_B1_UN, 'Sens oublié', [s(1, {}, '1', M_B1_UN, '1')]),
            e('2', M_B1_DEUX, 'Deux', [s(1, {}, '2', M_B1_DEUX, '2')])]),
]

# --- 31177044 : aire ½ ab sin C --------------------------------------------------------------------
M_31_DEMI = "Tu as oublié un des deux facteurs $\\frac{1}{2}$ : celui de la formule ou $\\sin 30^\\circ$."
M_31_AB = "L'aire est $\\frac{1}{2}ab\\sin\\widehat{C}$ : tu as oublié $\\frac{1}{2}$ et le sinus."
LOT['31177044'] = [
    (2, 0, [e('{{eval:a*b/2}}', M_31_DEMI, 'Un demi oublié', [s(2, {'a': 6, 'b': 5}, '15', M_31_DEMI, 'ab/2')]),
            e('{{eval:a*b}}', M_31_AB, 'Produit seul', [s(2, {'a': 6, 'b': 5}, '30', M_31_AB, 'ab')])]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


def cle(sp):
    return (sp['variationIndex'], tuple(sp['answers']), tuple(sorted(sp['variables'].items())))


def retenues(erreurs):
    """Erreurs gardées d'une case : sans collision ; toutes si GARDER_SI_CASE_VIDE et aucune sinon"""
    sures = [x for x in erreurs if x['collision'] is None]
    if not sures and GARDER_SI_CASE_VIDE:
        return erreurs
    return sures


ecartees = []
for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    gardees = [(vi, ci, retenues(erreurs)) for vi, ci, erreurs in cases]
    for vi, ci, erreurs in cases:
        for x in erreurs:
            if x not in retenues(erreurs):
                ecartees.append(f"{id8} v{vi} case {ci + 1} : {x['erreur']['label']} ({x['collision']})")
    nouvelles = [sp for _, _, erreurs in gardees for x in erreurs for sp in x['specs']]
    # Une ancienne spec « incorrect » de même réponse ET mêmes variables est remplacée
    couverts = {cle(sp) for sp in nouvelles}
    specs = [sp for sp in m.get('testSpecs', [])
             if not sp['description'].startswith(PREFIXE)
             and not (sp['expected']['status'] == 'incorrect'
                      and cle(sp) in couverts)]
    for vi, ci, erreurs in gardees:
        case = m['variations'][vi]['blanks'][ci]
        if erreurs:
            case['expectedErrors'] = [x['erreur'] for x in erreurs]
        else:
            case.pop('expectedErrors', None)
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, sum(len(x) for _, _, x in gardees), 'erreurs prévues')
for ligne in ecartees:
    print('écartée :', ligne)
