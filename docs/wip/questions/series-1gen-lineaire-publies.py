"""Ajoute les erreurs prévues (et leurs specs) aux 20 modèles publiés repris dans les séries du
chapitre « variation linéaire » de 1re générale (chantier series-1gen-lineaire), exportés dans
scripts/questions/1gen-series-lineaire-publies/.

Liste validée par David (phase 0, journal docs/wip/series-1gen-lineaire-progress.md) ; 7d6cf480 est
couvert par le lot series-2de-droites. Seules les cases listées changent ; rien d'autre ne change
dans les modèles : ni variables, ni conditions, ni énoncés, ni corrections (les tirages déjà vus
restent les mêmes).

Le juge compare la VALEUR. Une erreur qui peut valoir la bonne réponse, ou la valeur d'une autre
erreur de la case, sur un tirage est écrite en chaîne `{{if:garde!=0|erreur|repli}}` : la garde est
un produit (la condition refuse `||`), le repli est une autre vraie erreur, ou la valeur d'une
erreur écrite AVANT elle (« doublon inerte » : la première écrite l'emporte, son message est donné).
Vérifié sur les tirages (générateur et juge de l'appli) par le script verifier-erreurs.mts du
scratchpad de la session : 0 collision, chaque erreur déclenche son message.

Idempotent : les `expectedErrors` des cases listées sont réécrites, et les specs « Erreur prévue : »
des variations traitées sont remplacées (aucun de ces modèles n'en avait en prod à l'export du
2026-12-15) ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-1gen-lineaire-publies.py scripts/questions/1gen-series-lineaire-publies
"""
import json
import os
import re
import sys
from fractions import Fraction as Fr
from math import floor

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


def nb(x):
    """Nombre rationnel en LaTeX : entier ou fraction irréductible"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def dec(x):
    """Nombre décimal écrit par l'élève (virgule LaTeX)"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f'{float(x):g}'.replace('.', '{,}')


def lin(c0, c1, v='n'):
    """c0 + c1·v en LaTeX (c1 ≠ 0)"""
    c0, c1 = Fr(c0), Fr(c1)
    t = v if c1 == 1 else '-' + v if c1 == -1 else nb(c1) + v
    if c0 == 0:
        return t
    return nb(c0) + ('' if t.startswith('-') else '+') + t


# Les messages s'écrivent sous la forme que leur donne la résolution (formules espacées : `$n = 0$`,
# `$u_0 = u_1 - r$`) ; seul l'indice `u_{ 5 }` (accolades écrites pour la variable) est réécrit à la
# résolution en `u_5`, `u_{50}`
REECRITURES = [(r'u_\{ (\w) \}', r'u_\1'), (r'u_\{ (\w+) \}', r'u_{\1}')]


def resoudre(message, variables):
    """Message tel que l'élève le lit pour ces variables ({{x}} et {{eval:…}} sans option)"""
    env = {}
    for k, v in variables.items():
        try:
            env[k] = Fr(v)
        except ValueError:
            pass

    def val(m):
        expr = m.group(1)
        if expr.startswith('eval:'):
            return nb(eval(expr[5:], {'abs': abs}, env))
        return nb(env[expr])
    message = re.sub(r'\{\{([^{}]+)\}\}', val, message)
    for avant, apres in REECRITURES:
        message = re.sub(avant, apres, message)
    return message


def s(vi, variables, answers, message, desc, aux=None):
    """Spec d'une erreur ; aux = variables calculées (b = a + k…) que lit le message"""
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect',
                         'expectedErrorMessage': resoudre(message, {**variables, **(aux or {})})}}


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- 7703e625 : calculer un terme (v1 bn + c, v2 bn², v4 n² − bn) ---------------------------------
# v1 : b(a + c) vaut la bonne réponse si c = 0 ou b = 1, ba si c = 0 ; b(a + c) et ba retombent sur
# le rang suivant si bc = b + c, ou c = −b → repli en doublon du rang suivant (écrit en premier).
M_77_SUIV = "Tu as calculé le terme suivant : remplace $n$ par ${{a}}$."
M_77_C = "Tu as oublié le terme constant de $u_n$."
M_77_DIST = "Seul $n$ est multiplié par ${{b}}$ : le terme constant s'ajoute après le produit."
V_770 = {'a': 4, 'b': 3, 'c': 2}     # u_4 = 14
SUIV_77 = '{{eval:(b)*((a)+1)+(c)}}'
M_77_CAR = "Le carré ne porte que sur $n$ : ${{b}} n^2$, c'est ${{b}}\\times n^2$ et non $\\left( {{b}} n \\right)^2$."
M_77_DBL = "$n^2$, c'est $n\\times n$ et non $2\\times n$."
M_77_N = "Tu as remplacé $n^2$ par $n$ : $n^2$, c'est $n\\times n$."
V_771 = {'a': 3, 'b': -2}            # u_3 = −18
M_77_SIG = "Vérifie le signe : le terme en $n$ est soustrait."
M_77_BN = "Le second terme dépend aussi de $n$ : remplace $n$ par ${{a}}$ partout."
V_773 = {'a': 4, 'b': 3}             # u_4 = 4
LOT['7703e625'] = [
    (0, 0, [e(SUIV_77, M_77_SUIV, 'Rang suivant', [s(0, V_770, '17', M_77_SUIV, 'b(a + 1) + c')]),
            e(*chaine(('(c)*((c)+(b))', '{{eval:(b)*(a)}}', M_77_C), (None, SUIV_77, None)),
              'Terme constant oublié', [s(0, V_770, '12', M_77_C, 'ba')]),
            e(*chaine(('(c)*((b)-1)*((b)*(c)-(b)-(c))', '{{eval:(b)*((a)+(c))}}', M_77_DIST), (None, SUIV_77, None)),
              'Produit étendu au terme constant', [s(0, V_770, '18', M_77_DIST, 'b(a + c)')])]),
    (1, 0, [e('{{eval:((b)*(a))^2}}', M_77_CAR, 'Carré du produit', [s(1, V_771, '36', M_77_CAR, '(ba)²')]),
            e('{{eval:2*(a)*(b)}}', M_77_DBL, 'Carré pris pour un double', [s(1, V_771, '-12', M_77_DBL, '2ab')]),
            e('{{eval:(b)*(a)}}', M_77_N, 'Carré oublié', [s(1, V_771, '-6', M_77_N, 'ba')])]),
    (3, 0, [e('{{eval:(a)^2+(b)*(a)}}', M_77_SIG, 'Signe du second terme', [s(3, V_773, '28', M_77_SIG, 'a² + ba')]),
            e('{{eval:(a)^2-(b)}}', M_77_BN, 'n oublié dans le second terme', [s(3, V_773, '13', M_77_BN, 'a² − b')]),
            e(*chaine(('(a)-2', '{{eval:2*(a)-(b)*(a)}}', M_77_DBL), (None, '{{eval:(a)^2+(b)*(a)}}', None)),
              'Carré pris pour un double', [s(3, V_773, '-4', M_77_DBL, '2a − ba')])]),
]

# --- 7247dbb0 : terme suivant (raison a, terme b) ---------------------------------------------------
M_72_PREC = "Tu as calculé le terme précédent : pour le suivant, on ajoute la raison."
M_72_MUL = "Tu as multiplié par la raison : dans une suite arithmétique, on ajoute la raison."
M_72_R = "Tu as donné la raison : le terme suivant s'obtient en ajoutant la raison au terme."
V_72 = {'a': 3, 'b': 5}
PREC_72 = '{{eval:(b)-(a)}}'
LOT['7247dbb0'] = [
    (0, 0, [e(PREC_72, M_72_PREC, 'Terme précédent', [s(0, V_72, '2', M_72_PREC, 'b − a')]),
            e(*chaine(('((a)*(b)-(a)-(b))*((a)*(b)-(b)+(a))', '{{eval:(a)*(b)}}', M_72_MUL), (None, PREC_72, None)),
              'Produit au lieu de la somme', [s(0, V_72, '15', M_72_MUL, 'ab')]),
            e(*chaine(('(b)-2*(a)', '{{a}}', M_72_R), (None, PREC_72, None)),
              'Raison donnée', [s(0, V_72, '3', M_72_R, 'a')])]),
]

# --- 337d31c3 : terme précédent (raison a, terme b) -------------------------------------------------
M_33_SUIV = "Tu as calculé le terme suivant : pour le précédent, on retranche la raison."
M_33_ORD = "Tu as soustrait dans l'autre ordre : on retranche la raison au terme."
M_33_B = "Tu as recopié le terme : le précédent s'obtient en retranchant la raison."
V_33 = {'a': 3, 'b': 5}
SUIV_33 = '{{eval:(b)+(a)}}'
LOT['337d31c3'] = [
    (0, 0, [e(SUIV_33, M_33_SUIV, 'Terme suivant', [s(0, V_33, '8', M_33_SUIV, 'b + a')]),
            e(*chaine(('(a)-(b)', '{{eval:(a)-(b)}}', M_33_ORD), (None, SUIV_33, None)),
              'Soustraction dans l’autre ordre', [s(0, V_33, '-2', M_33_ORD, 'a − b')]),
            e(*chaine(('(a)-2*(b)', '{{b}}', M_33_B), (None, SUIV_33, None)),
              'Terme recopié', [s(0, V_33, '5', M_33_B, 'b')])]),
]

# --- 8ed02829 : u(a + k) connaissant u_a = v --------------------------------------------------------
M_8E_MOINS = ("Tu as ajouté la raison une fois de moins qu'il ne faut : de $u_{ {{a}} }$ à"
              " $u_{ {{b}} }$, il y a ${{k}}$ pas.")
M_8E_PLUS = "Tu as ajouté la raison une fois de trop : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a ${{k}}$ pas."
M_8E_UN = "Tu n'as ajouté la raison qu'une fois : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a ${{k}}$ pas."
V_8E = {'a': 2, 'k': 3, 'r': 4, 'v': 7}     # u_5 = 19
MOINS_8E = '{{eval:(v)+((k)-1)*(r)}}'
LOT['8ed02829'] = [
    (0, 0, [e(MOINS_8E, M_8E_MOINS, 'Une raison de moins', [s(0, V_8E, '15', M_8E_MOINS, 'v + (k − 1)r', {'b': 5})]),
            e('{{eval:(v)+((k)+1)*(r)}}', M_8E_PLUS, 'Une raison de trop',
              [s(0, V_8E, '23', M_8E_PLUS, 'v + (k + 1)r', {'b': 5})]),
            e(*chaine(('(k)-2', '{{eval:(v)+(r)}}', M_8E_UN), (None, MOINS_8E, None)),
              'Une seule raison ajoutée', [s(0, V_8E, '11', M_8E_UN, 'v + r', {'b': 5})])]),
]

# --- a8b51d16 : u_b connaissant u_a (v1 b > a, v2 b < a) --------------------------------------------
M_A8_B = ("Tu as multiplié la raison par ${{b}}$ : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a"
          " ${{eval:b-a}}$ pas.")
M_A8_MOINS = ("Tu as ajouté la raison une fois de moins qu'il ne faut : de $u_{ {{a}} }$ à"
              " $u_{ {{b}} }$, il y a ${{eval:b-a}}$ pas.")
M_A8_PLUS = ("Tu as ajouté la raison une fois de trop : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a"
             " ${{eval:b-a}}$ pas.")
V_A80 = {'a': 3, 'b': 50, 'r': 4, 'v': 10}     # u_50 = 198
MOINS_A8 = '{{eval:(v)+((b)-(a)-1)*(r)}}'
M_A8_SENS = ("Tu as avancé au lieu de reculer : $u_{ {{b}} }$ vient avant $u_{ {{a}} }$, on retranche"
             " la raison.")
M_A8_MOINS2 = ("Tu as retranché la raison une fois de moins qu'il ne faut : de $u_{ {{b}} }$ à"
               " $u_{ {{a}} }$, il y a ${{k}}$ pas.")
M_A8_PLUS2 = ("Tu as retranché la raison une fois de trop : de $u_{ {{b}} }$ à $u_{ {{a}} }$, il y a"
              " ${{k}}$ pas.")
V_A81 = {'a': 10, 'k': 4, 'r': -3, 'v': 5}     # u_6 = 17
LOT['a8b51d16'] = [
    (0, 0, [e('{{eval:(v)+(b)*(r)}}', M_A8_B, 'Rang b au lieu de b − a', [s(0, V_A80, '210', M_A8_B, 'v + br')]),
            e(MOINS_A8, M_A8_MOINS, 'Une raison de moins', [s(0, V_A80, '194', M_A8_MOINS, 'v + (b − a − 1)r')]),
            e(*chaine(('(a)-1', '{{eval:(v)+((b)-(a)+1)*(r)}}', M_A8_PLUS), (None, MOINS_A8, None)),
              'Une raison de trop', [s(0, V_A80, '202', M_A8_PLUS, 'v + (b − a + 1)r')])]),
    (1, 0, [e('{{eval:(v)+(k)*(r)}}', M_A8_SENS, 'Raison ajoutée au lieu de retranchée',
              [s(1, V_A81, '-7', M_A8_SENS, 'v + kr', {'b': 6})]),
            e('{{eval:(v)-((k)-1)*(r)}}', M_A8_MOINS2, 'Une raison de moins',
              [s(1, V_A81, '14', M_A8_MOINS2, 'v − (k − 1)r', {'b': 6})]),
            e('{{eval:(v)-((k)+1)*(r)}}', M_A8_PLUS2, 'Une raison de trop',
              [s(1, V_A81, '20', M_A8_PLUS2, 'v − (k + 1)r', {'b': 6})])]),
]

# --- 74333045 : formule du cours (v1 u_0 + ?, v2 u_1 + ?) -------------------------------------------
M_74_N1 = "De $u_0$ à $u_n$, on ajoute $n$ fois la raison, pas $n - 1$ fois."
M_74_SOM = "On ajoute $n$ fois la raison : c'est un produit, pas une somme."
M_74_R0 = "Tu n'as ajouté la raison qu'une fois : de $u_0$ à $u_n$, on l'ajoute $n$ fois."
M_74_N = "De $u_1$ à $u_n$, on ajoute $n - 1$ fois la raison, pas $n$ fois."
M_74_NP1 = "Tu as ajouté la raison $n + 1$ fois : de $u_1$ à $u_n$, il y a $n - 1$ pas."
M_74_R1 = "Tu n'as ajouté la raison qu'une fois : de $u_1$ à $u_n$, on l'ajoute $n - 1$ fois."
LOT['74333045'] = [
    (0, 0, [e('(n-1)r', M_74_N1, 'n − 1 fois la raison', [s(0, {}, '(n-1)r', M_74_N1, '(n − 1)r')]),
            e('n+r', M_74_SOM, 'Somme au lieu du produit', [s(0, {}, 'n+r', M_74_SOM, 'n + r')]),
            e('r', M_74_R0, 'Une seule raison', [s(0, {}, 'r', M_74_R0, 'r')])]),
    (1, 0, [e('nr', M_74_N, 'n fois la raison', [s(1, {}, 'nr', M_74_N, 'nr')]),
            e('(n+1)r', M_74_NP1, 'n + 1 fois la raison', [s(1, {}, '(n+1)r', M_74_NP1, '(n + 1)r')]),
            e('r', M_74_R1, 'Une seule raison', [s(1, {}, 'r', M_74_R1, 'r')])]),
]

# --- 45da9678 : de l'énoncé à l'expression (v1 u_0 = a, v4 u_1 = a) ---------------------------------
# v1 : r + an vaut la bonne réponse si a = r → repli en doublon de a + r + rn.
M_45_ECH = "Tu as échangé les deux nombres : c'est le versement mensuel qui est multiplié par $n$."
M_45_U1 = "Le terme constant est $u_0 = {{a}}$ : tu as compté un versement de trop."
M_45_R = "Tu as oublié de multiplier $n$ par le versement mensuel de ${{r}}~\\unit{€}$."
V_450 = {'a': 120, 'r': 25}
U1_45 = '{{eval:(a)+(r)}}+{{r}}n'
M_45_DEC = "Le premier terme est $u_1$, pas $u_0$ : pour $n = 1$, ta formule doit donner ${{a}}$."
M_45_ECH4 = "Tu as échangé les deux nombres : c'est l'augmentation de chaque semaine qui est multipliée par $n$."
M_45_PLUS = "Tu as ajouté la raison au lieu de la retrancher : $u_0 = u_1 - r$."
V_453 = {'a': 10, 'r': 3}     # 7 + 3n
LOT['45da9678'] = [
    (0, 0, [e(*chaine(('(a)-(r)', '{{r}}+{{a}}n', M_45_ECH), (None, U1_45, M_45_U1)),
              'Nombres échangés', [s(0, V_450, '25+120n', M_45_ECH, 'r + an')]),
            e(U1_45, M_45_U1, 'Départ à u_1', [s(0, V_450, '145+25n', M_45_U1, 'a + r + rn')]),
            e('{{a}}+n', M_45_R, 'Versement oublié', [s(0, V_450, '120+n', M_45_R, 'a + n')])]),
    (3, 0, [e('{{a}}+{{r}}n', M_45_DEC, 'Décalage oublié (u_0 = a)', [s(3, V_453, '10+3n', M_45_DEC, 'a + rn')]),
            e('{{r}}+{{a}}n', M_45_ECH4, 'Nombres échangés', [s(3, V_453, '3+10n', M_45_ECH4, 'r + an')]),
            e('{{eval:(a)+(r)}}+{{r}}n', M_45_PLUS, 'Raison ajoutée au lieu de retranchée',
              [s(3, V_453, '13+3n', M_45_PLUS, 'a + r + rn')])]),
]

# --- c23840b6 : raison par u_a et u_b (b ⩾ a + 2) ---------------------------------------------------
M_C2_DIV = "Tu n'as pas divisé l'écart par le nombre de pas : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a ${{eval:b-a}}$ pas."
M_C2_SIG = "Vérifie le signe : calcule $u_{ {{b}} } - u_{ {{a}} }$, dans le sens des rangs croissants."
M_C2_TER = ("Tu as divisé par le nombre de termes : de $u_{ {{a}} }$ à $u_{ {{b}} }$, il y a"
            " ${{eval:b-a}}$ pas.")
V_C2 = {'a': 2, 'b': 5, 'c': 5, 'd': 7}     # u_5 = 26
LOT['c23840b6'] = [
    (0, 0, [e('{{eval:((b)-(a))*(d)}}', M_C2_DIV, 'Écart non divisé', [s(0, V_C2, '21', M_C2_DIV, '(b − a)d')]),
            e('{{eval:-(d)}}', M_C2_SIG, 'Signe', [s(0, V_C2, '-7', M_C2_SIG, '−d')]),
            e('{{eval:((b)-(a))*(d)/((b)-(a)+1)}}', M_C2_TER, 'Écart divisé par b − a + 1',
              [s(0, V_C2, nb(Fr(21, 4)), M_C2_TER, '(b − a)d/(b − a + 1)')])]),
]

# --- 1315d326 : raison par deux termes consécutifs --------------------------------------------------
M_13_SIG = "Vérifie le signe : la raison est $u_{ {{b}} } - u_{ {{a}} }$, le terme suivant moins le précédent."
M_13_UB = "Tu as donné le terme $u_{ {{b}} }$ : la raison est l'écart entre deux termes consécutifs."
M_13_UA = "Tu as donné le terme $u_{ {{a}} }$ : la raison est l'écart entre deux termes consécutifs."
V_13 = {'a': 3, 'c': 5, 'd': 7}     # u_4 = 12
OPP_13 = '{{eval:-(d)}}'
LOT['1315d326'] = [
    (0, 0, [e(OPP_13, M_13_SIG, 'Signe', [s(0, V_13, '-7', M_13_SIG, '−d', {'b': 4})]),
            e(*chaine(('(c)+2*(d)', '{{eval:(c)+(d)}}', M_13_UB), (None, OPP_13, None)),
              'Terme donné au lieu de la raison', [s(0, V_13, '12', M_13_UB, 'c + d', {'b': 4})]),
            e(*chaine(('((c)-(d))*((c)+(d))', '{{c}}', M_13_UA), (None, OPP_13, None)),
              'Premier terme donné', [s(0, V_13, '5', M_13_UA, 'c', {'b': 4})])]),
]

# --- 0af4bf32 v1 : terme général conjecturé, liste dès u_0 (a + bn) --------------------------------
# b + an vaut la bonne réponse si a = b ; bn si a = 0, et vaut a + b + bn si a = −b → replis en
# doublon de a + b + bn.
M_0A_ECH = "Tu as échangé : le terme constant est $u_0$, et l'écart entre deux termes multiplie $n$."
M_0A_U1 = "Tu es parti de $u_1$ : ici, la liste commence à $u_0$."
M_0A_C = "Tu as oublié le terme constant : pour $n = 0$, ta formule doit donner $u_0$."
V_0A = {'a': 5, 'b': 9}     # 5 + 9n
U1_0A = '{{eval:(a)+(b)}}{{eval:b;+}}n'
LOT['0af4bf32'] = [
    (0, 0, [e(*chaine(('(a)-(b)', '{{b}}{{eval:a;+}}n', M_0A_ECH), (None, U1_0A, M_0A_U1)),
              'Terme constant et raison échangés', [s(0, V_0A, '9+5n', M_0A_ECH, 'b + an')]),
            e(U1_0A, M_0A_U1, 'Départ à u_1', [s(0, V_0A, '14+9n', M_0A_U1, 'a + b + bn')]),
            e(*chaine(('(a)*((a)+(b))', '{{b}}n', M_0A_C), (None, U1_0A, None)),
              'Terme constant oublié', [s(0, V_0A, '9n', M_0A_C, 'bn')])]),
]

# --- 98c3f740 : évolution à accroissement constant --------------------------------------------------
M_98_8 = "Il te manque une année : de $2021$ à $2030$, il y a $9$ ans."
M_98_10 = "Tu as compté une année de trop : de $2021$ à $2030$, il y a $9$ ans."
M_98_9R = "Tu as oublié le nombre d'adhérents de départ."
V_980 = {'a': 500, 'r': 20}     # 680
M_98_TOT = "Tu as donné la variation totale : divise-la par le nombre d'années."
M_98_SIG = "Vérifie le signe : fais la production de $2027$ moins celle de $2022$."
M_98_6 = "De $2022$ à $2027$, il y a $5$ ans d'écart, pas $6$."
V_981 = {'a': 1000, 'r': -12}
M_98_K = ("Tu as ajouté ${{r}}$ sièges une fois de trop : du rang $1$ au rang ${{k}}$, il y a"
          " ${{eval:k-1}}$ pas.")
M_98_A = "Tu as oublié les ${{a}}$ sièges du premier rang."
M_98_AK = "Les rangs n'ont pas tous ${{a}}$ sièges : chacun en compte ${{r}}$ de plus que le précédent."
V_982 = {'a': 12, 'r': 3, 'k': 15}     # 54
LOT['98c3f740'] = [
    (0, 0, [e('{{eval:(a)+8*(r)}}', M_98_8, 'Une année de moins', [s(0, V_980, '660', M_98_8, 'a + 8r')]),
            e('{{eval:(a)+10*(r)}}', M_98_10, 'Une année de trop', [s(0, V_980, '700', M_98_10, 'a + 10r')]),
            e('{{eval:9*(r)}}', M_98_9R, 'Départ oublié', [s(0, V_980, '180', M_98_9R, '9r')])]),
    (1, 0, [e('{{eval:5*(r)}}', M_98_TOT, 'Variation totale', [s(1, V_981, '-60', M_98_TOT, '5r')]),
            e('{{eval:-(r)}}', M_98_SIG, 'Signe', [s(1, V_981, '12', M_98_SIG, '−r')]),
            e('{{eval:5*(r)/6}}', M_98_6, 'Six années comptées', [s(1, V_981, '-10', M_98_6, '5r/6')])]),
    (2, 0, [e('{{eval:(a)+(k)*(r)}}', M_98_K, 'Une raison de trop', [s(2, V_982, '57', M_98_K, 'a + kr')]),
            e('{{eval:((k)-1)*(r)}}', M_98_A, 'Premier rang oublié', [s(2, V_982, '42', M_98_A, '(k − 1)r')]),
            e('{{eval:(a)*(k)}}', M_98_AK, 'Tous les rangs égaux', [s(2, V_982, '180', M_98_AK, 'ak')])]),
]

# --- 8d4e5302 : u_0 et r lus sur un nuage de points -------------------------------------------------
# v1, u_0 : r vaut a + r si a = 0 ; −a vaut a si a = 0, a + r si r = −2a, r si r = −a.
# v1, r : a + r vaut r si a = 0, −r si a = −2r ; 1/r vaut r si r = ±1 → repli : u_0 donné (gardé
# si a = −r). Autres replis en doublon.
M_8D_U1 = "Tu as lu $u_1$ : le premier terme $u_0$ est l'ordonnée du point d'abscisse $0$."
M_8D_R = "Tu as donné la raison : le premier terme $u_0$ est l'ordonnée du point d'abscisse $0$."
M_8D_SA = "Vérifie le signe de l'ordonnée lue pour $u_0$."
M_8D_SR = "Vérifie le signe de la raison : regarde si les points montent ou descendent."
M_8D_TR = "Tu as donné $u_1$ : la raison est l'écart vertical entre deux points consécutifs."
M_8D_U0R = "Tu as donné le premier terme : la raison est l'écart vertical entre deux points consécutifs."
M_8D_INV = "Tu as pris l'inverse de la raison : elle se lit comme l'écart vertical d'un point au suivant."
V_8D0 = {'a': -4, 'r': 3}
U1_8D = '{{eval:(a)+(r)}}'
OPP_8D = '{{eval:-(r)}}'
M_8D_UN = "Un carreau vertical vaut $0{,}5$ : vérifie la graduation de l'axe des ordonnées."
M_8D_DBL = "Tu as multiplié par $2$ au lieu de diviser : un carreau vertical vaut $0{,}5$."
M_8D_U1B = "Tu as lu $u_1$ : le premier terme $u_0$ est l'ordonnée du point d'abscisse $0$."
V_8D1 = {'a': 5, 's': -1}
U1_8DB = '{{eval:(a)+(s)/2}}'
LOT['8d4e5302'] = [
    (0, 0, [e(U1_8D, M_8D_U1, 'u_1 lu', [s(0, V_8D0, ['-1', '3'], M_8D_U1, 'u_0 : a + r')]),
            e(*chaine(('a', '{{r}}', M_8D_R), (None, U1_8D, None)),
              'Raison donnée', [s(0, V_8D0, ['3', '3'], M_8D_R, 'u_0 : r')]),
            e(*chaine(('(a)*(2*(a)+(r))*((a)+(r))', '{{eval:-(a)}}', M_8D_SA), (None, U1_8D, None)),
              'Signe', [s(0, V_8D0, ['4', '3'], M_8D_SA, 'u_0 : −a')])]),
    (0, 1, [e(OPP_8D, M_8D_SR, 'Signe', [s(0, V_8D0, ['-4', '-3'], M_8D_SR, 'r : −r')]),
            e(*chaine(('(a)*((a)+2*(r))', U1_8D, M_8D_TR), (None, OPP_8D, None)),
              'u_1 donné', [s(0, V_8D0, ['-4', '-1'], M_8D_TR, 'r : a + r')]),
            e(*chaine(('(r)*(r)-1', '{{eval:1/(r)}}', M_8D_INV), ('(a)+(r)', '{{a}}', M_8D_U0R), (None, OPP_8D, None)),
              'Inverse (r = ±1 : premier terme donné)',
              [s(0, V_8D0, ['-4', nb(Fr(1, 3))], M_8D_INV, 'r : 1/r'),
               s(0, {'a': 2, 'r': 1}, ['2', '2'], M_8D_U0R, 'r = 1 : a')])]),
    (1, 0, [e(U1_8DB, M_8D_U1B, 'u_1 lu', [s(1, V_8D1, ['4{,}5', '-0{,}5'], M_8D_U1B, 'u_0 : a + s/2')]),
            e(*chaine(('a', '{{eval:(s)/2}}', M_8D_R), (None, U1_8DB, None)),
              'Raison donnée', [s(1, V_8D1, ['-0{,}5', '-0{,}5'], M_8D_R, 'u_0 : s/2')]),
            e(*chaine(('a', '{{eval:-(a)}}', M_8D_SA), (None, U1_8DB, None)),
              'Signe', [s(1, V_8D1, ['-5', '-0{,}5'], M_8D_SA, 'u_0 : −a')])]),
    (1, 1, [e('{{s}}', M_8D_UN, 'Un carreau pour 1', [s(1, V_8D1, ['5', '-1'], M_8D_UN, 'r : s')]),
            e('{{eval:-(s)/2}}', M_8D_SR, 'Signe', [s(1, V_8D1, ['5', '0{,}5'], M_8D_SR, 'r : −s/2')]),
            e('{{eval:2*(s)}}', M_8D_DBL, 'Multiplié par 2', [s(1, V_8D1, ['5', '-2'], M_8D_DBL, 'r : 2s')])]),
]

# --- e17ce5be : lecture graphique d'une fonction affine (v1 image, v2 antécédent, v3 f(x)) ----------
# v1 : b ne vaut jamais ac + b (c ≠ 0) ; l'antécédent et ac sont gardés contre la bonne réponse et
# contre les erreurs écrites avant eux, repli en doublon de b.
# v1 : si a = −1, l'antécédent de c est f(c) → repli : signe de l'image lue, puis doublon de b.
# v2 : y0 = ac + b est le nombre donné ; il ne vaut jamais c (condition) → repli de chaque erreur :
# « nombre donné recopié ».
M_E1_ANT = "Tu as cherché l'antécédent de ${{c}}$ : son image est l'ordonnée du point d'abscisse ${{c}}$."
M_E1_B = "Tu as lu l'ordonnée à l'origine : l'image de ${{c}}$ est l'ordonnée du point d'abscisse ${{c}}$."
M_E1_AC = "Tu as oublié l'ordonnée à l'origine de la droite."
M_E1_SY = "Vérifie le signe de l'ordonnée lue."
V_E10 = {'a': 2, 'b': -1, 'c': 2}     # f(2) = 3
Y_E1 = '((a)*(c)+(b))'
M_E1_IMG = "Tu as lu une image : l'antécédent est l'abscisse du point d'ordonnée ${{eval:a*c+b}}$."
M_E1_OPP = "Vérifie le signe de l'abscisse lue."
M_E1_B2 = "Tu as lu l'ordonnée à l'origine : l'antécédent est l'abscisse du point d'ordonnée ${{eval:a*c+b}}$."
V_E11 = {'a': 2, 'b': -1, 'c': 3}     # antécédent de 5 : 3
V_E11R = {'a': -1, 'b': 0, 'c': 3}    # antécédent de −3 : 3, et f(−3) = 3
REC_E1 = f'{{{{eval:{Y_E1}}}}}'
M_E1_REC = ("Tu as recopié le nombre donné : l'antécédent est l'abscisse du point d'ordonnée"
            " ${{eval:a*c+b}}$.")
IMG_E1 = f'{{{{eval:(a)*{Y_E1}+(b)}}}}'
M_E1_BA = "Tu as échangé : le coefficient directeur multiplie $x$, l'ordonnée à l'origine est le terme constant."
M_E1_SA = "Vérifie le signe du coefficient directeur : regarde si la droite monte ou descend."
M_E1_SB = "Vérifie le signe de l'ordonnée à l'origine : lis où la droite coupe l'axe des ordonnées."
V_E12 = {'a': -2, 'b': 3}      # f(x) = −2x + 3 (x littéral : la variable x n'est pas lue dans une spec)
LOT['e17ce5be'] = [
    (0, 0, [e('{{b}}', M_E1_B, 'Ordonnée à l’origine', [s(0, V_E10, '-1', M_E1_B, 'b')]),
            e(*chaine((f'((c)-(b)-(a)*{Y_E1})*((c)-(b)-(a)*(b))', '{{eval:((c)-(b))/(a)}}', M_E1_ANT),
                      (f'{Y_E1}*({Y_E1}+(b))', f'{{{{eval:-{Y_E1}}}}}', M_E1_SY), (None, '{{b}}', None)),
              'Antécédent lu (a = −1 : signe de l’image)',
              [s(0, V_E10, nb(Fr(3, 2)), M_E1_ANT, '(c − b)/a'),
               s(0, {'a': -1, 'b': 2, 'c': 1}, '-1', M_E1_SY, 'a = −1, antécédent = image : −f(c)')]),
            e(*chaine(('(b)*((a)*(c)-(b))*((a)*(a)*(c)-(c)+(b))*(2*(a)*(c)+(b))', '{{eval:(a)*(c)}}', M_E1_AC),
                      (None, '{{b}}', None)),
              'Ordonnée à l’origine oubliée', [s(0, V_E10, '4', M_E1_AC, 'ac')])]),
    (1, 0, [e(*chaine((f'(a)*{Y_E1}+(b)-(c)', IMG_E1, M_E1_IMG), (None, REC_E1, M_E1_REC)),
              'Image lue (sinon nombre donné recopié)',
              [s(1, V_E11, '9', M_E1_IMG, 'f(y0)'), s(1, V_E11R, '-3', M_E1_REC, 'f(y0) = c : y0')]),
            e(*chaine((f'(c)*((c)+(a)*{Y_E1}+(b))*((c)+{Y_E1})', '{{eval:-(c)}}', M_E1_OPP), (None, REC_E1, M_E1_REC)),
              'Signe (sinon nombre donné recopié)', [s(1, V_E11, '-3', M_E1_OPP, '−c')]),
            e(*chaine((f'((b)-(c))*((b)+(c))*{Y_E1}*(c)', '{{b}}', M_E1_B2), (None, REC_E1, M_E1_REC)),
              'Ordonnée à l’origine (sinon nombre donné recopié)', [s(1, V_E11, '-1', M_E1_B2, 'b')])]),
    (2, 0, [e('{{b}}x{{eval:a;+}}', M_E1_BA, 'a et b échangés', [s(2, V_E12, '3x-2', M_E1_BA, 'bx + a')]),
            e('{{eval:-(a)}}x{{eval:b;+}}', M_E1_SA, 'Signe de a', [s(2, V_E12, '2x+3', M_E1_SA, '−ax + b')]),
            e('{{a}}x{{eval:-(b);+}}', M_E1_SB, 'Signe de b', [s(2, V_E12, '-2x-3', M_E1_SB, 'ax − b')])]),
]

# --- 89594aa7 : nombre d'éléments à l'étape k (v1 allumettes 3k + 1, v2 croix 4k + 1) ---------------
M_89_A1 = "Tu as oublié la première allumette : chaque carré en ajoute $3$, plus $1$ au départ."
M_89_A4 = "Les carrés accolés partagent une allumette : chaque nouveau carré n'en ajoute que $3$."
M_89_SUIV = "Tu as calculé l'étape suivante : vérifie le numéro de l'étape."
M_89_C1 = "Tu as oublié le point central."
M_89_C5 = "Le point central n'est compté qu'une fois : chaque étape ajoute $4$ points."
LOT['89594aa7'] = [
    (0, 0, [e('{{eval:3*(k)}}', M_89_A1, 'Allumette de départ oubliée', [s(0, {'p': 1, 'k': 6}, '18', M_89_A1, '3k')]),
            e(*chaine(('(k)-4', '{{eval:4*(k)}}', M_89_A4), (None, '{{eval:3*(k)}}', None)),
              '4 allumettes par carré', [s(0, {'p': 1, 'k': 6}, '24', M_89_A4, '4k')]),
            e('{{eval:3*(k)+4}}', M_89_SUIV, 'Étape suivante', [s(0, {'p': 1, 'k': 6}, '22', M_89_SUIV, '3k + 4')])]),
    (1, 0, [e('{{eval:4*(k)}}', M_89_C1, 'Point central oublié', [s(1, {'p': 1, 'k': 6}, '24', M_89_C1, '4k')]),
            e(*chaine(('(k)-5', '{{eval:5*(k)}}', M_89_C5), (None, '{{eval:4*(k)}}', None)),
              'Point central compté à chaque étape', [s(1, {'p': 1, 'k': 6}, '30', M_89_C5, '5k')]),
            e('{{eval:4*(k)+5}}', M_89_SUIV, 'Étape suivante', [s(1, {'p': 1, 'k': 6}, '29', M_89_SUIV, '4k + 5')])]),
]

# --- 05edc72b : relation explicite d'un motif (v1 allumettes, v2 croix) -----------------------------
M_05_A0 = "Tu as oublié le terme constant : vérifie ta formule sur la première étape dessinée."
M_05_A4 = "Les carrés accolés partagent une allumette : chaque étape n'en ajoute que $3$."
M_05_DEP_A = "Vérifie le numéro de la première étape : ta formule doit donner $4$ allumettes à l'étape ${{p}}$."
M_05_C4 = "Le point central n'est compté qu'une fois : chaque étape ajoute $4$ points."
M_05_DEP_C = "Vérifie le numéro de la première étape : ta formule doit donner $5$ points à l'étape ${{p}}$."
LOT['05edc72b'] = [
    (0, 0, [e('3n', M_05_A0, 'Terme constant oublié', [s(0, {'p': 0}, '3n', M_05_A0, '3n')]),
            e('4n', M_05_A4, '4 allumettes par étape', [s(0, {'p': 0}, '4n', M_05_A4, '4n')]),
            e('3n{{eval:1+3*p;+}}', M_05_DEP_A, 'Autre étape de départ',
              [s(0, {'p': 0}, '3n+1', M_05_DEP_A, 'dès 0 : 3n + 1'), s(0, {'p': 1}, '3n+4', M_05_DEP_A, 'dès 1 : 3n + 4')])]),
    (1, 0, [e('4n', M_05_A0, 'Terme constant oublié', [s(1, {'p': 0}, '4n', M_05_A0, '4n')]),
            e('5n', M_05_C4, '5 points par étape', [s(1, {'p': 0}, '5n', M_05_C4, '5n')]),
            e('4n{{eval:1+4*p;+}}', M_05_DEP_C, 'Autre étape de départ',
              [s(1, {'p': 0}, '4n+1', M_05_DEP_C, 'dès 0 : 4n + 1'), s(1, {'p': 1}, '4n+5', M_05_DEP_C, 'dès 1 : 4n + 5')])]),
]

# --- eb9517ed : seuil par le calcul (v1 croissante, v2 décroissante) --------------------------------
# Quotient exact : il vaut N − 1 quand il est entier → repli en doublon de N − 1.
# v1, sans le premier terme : floor(A/r) + 1, gardé contre N et N − 1.
# v2 : « sans le premier terme » n'a pas de sens ici (−sn < A est vrai dès n = 1) ; remplacé par le
# rang négatif de l'inégalité non retournée (spec publiée « valeur négative (sens non changé) »).
M_EB_N1 = "Tu as donné le dernier rang où $u_n$ ne dépasse pas ${{A}}$ : on veut le premier rang où il le dépasse."
M_EB_Q = "$n$ est un entier : prends le premier entier qui dépasse ce quotient."
M_EB_A = "Tu as oublié le premier terme : résous ${{a}} + {{r}} n > {{A}}$."
V_EB0 = {'a': 5, 'r': 4, 'A': 300}     # N = 74
M_EB_N1B = ("Tu as donné le dernier rang où $u_n$ n'est pas inférieur à ${{A}}$ : on veut le premier rang"
            " où il l'est.")
M_EB_SENS = ("Un rang est un entier positif : en divisant par un nombre négatif, change le sens de"
             " l'inégalité.")
V_EB1 = {'a': 500, 's': 6, 'A': 100}   # N = 67
LOT['eb9517ed'] = [
    (0, 0, [e('{{eval:(N)-1}}', M_EB_N1, 'Dernier rang qui ne dépasse pas', [s(0, V_EB0, '73', M_EB_N1, 'N − 1')]),
            e(*chaine(('mod((A)-(a),r)', '{{eval:((A)-(a))/(r)}}', M_EB_Q), (None, '{{eval:(N)-1}}', None)),
              'Quotient non arrondi', [s(0, V_EB0, '73{,}75', M_EB_Q, '(A − a)/r')]),
            e(*chaine(('(floor((A)/(r))+1-(N))*(floor((A)/(r))+2-(N))', '{{eval:floor((A)/(r))+1}}', M_EB_A),
                      (None, '{{eval:(N)-1}}', None)),
              'Premier terme oublié', [s(0, V_EB0, '76', M_EB_A, 'floor(A/r) + 1')])]),
    (1, 0, [e('{{eval:(N)-1}}', M_EB_N1B, 'Dernier rang qui ne passe pas sous le seuil',
              [s(1, V_EB1, '66', M_EB_N1B, 'N − 1')]),
            e(*chaine(('mod((a)-(A),s)', '{{eval:((a)-(A))/(s)}}', M_EB_Q), (None, '{{eval:(N)-1}}', None)),
              'Quotient non arrondi', [s(1, V_EB1, nb(Fr(200, 3)), M_EB_Q, '(a − A)/s')]),
            e('{{eval:floor(((A)-(a))/(s))+1}}', M_EB_SENS, 'Sens de l’inégalité non changé',
              [s(1, V_EB1, '-66', M_EB_SENS, 'floor((A − a)/s) + 1')])]),
]

# --- bd27e002 : suite arithmétique et droite (v2 par u_0 et r, v3 par u_2 et u_6) -------------------
M_BD_ECH = "Tu as échangé : la raison est le coefficient directeur, le premier terme l'ordonnée à l'origine."
M_BD_B = "Tu as oublié l'ordonnée à l'origine : pour $x = 0$, $y$ vaut $u_0$."
M_BD_U1 = "Tu as pris $u_1$ pour l'ordonnée à l'origine : c'est $u_0$, la valeur de $y$ pour $x = 0$."
V_BD1 = {'a': -2, 'b': 4}     # y = −2x + 4 ; u_1 = 0 si a = −b → repli en doublon de bx + a
M_BD_4 = "Tu n'as pas divisé l'écart par le nombre de pas : de $u_2$ à $u_6$, il y a $4$ pas."
M_BD_U2 = "Tu as pris $u_2$ pour l'ordonnée à l'origine : c'est $u_0$, la valeur de $y$ pour $x = 0$."
M_BD_ECH3 = "Tu as échangé le coefficient directeur et l'ordonnée à l'origine."
V_BD2 = {'a': 3, 'b': 1}      # u_2 = 7, u_6 = 19 : y = 3x + 1
LOT['bd27e002'] = [
    (1, 0, [e('{{eval:b}}x{{eval:a;+}}', M_BD_ECH, 'u_0 et r échangés', [s(1, V_BD1, '4x-2', M_BD_ECH, 'bx + a')]),
            e('{{eval:a}}x', M_BD_B, 'Ordonnée à l’origine oubliée', [s(1, V_BD1, '-2x', M_BD_B, 'ax')]),
            e(*chaine(('(a)+(b)', '{{eval:a}}x{{eval:a+b;+}}', M_BD_U1), (None, '{{eval:b}}x{{eval:a;+}}', None)),
              'u_1 pris pour l’ordonnée à l’origine',
              [s(1, V_BD1, '-2x+2', M_BD_U1, 'ax + (a + b)')])]),
    (2, 0, [e('{{eval:4*a}}x{{eval:b-6*a;+}}', M_BD_4, 'Écart non divisé', [s(2, V_BD2, '12x-17', M_BD_4, '4ax + b − 6a')]),
            e('{{eval:a}}x{{eval:b+2*a;+}}', M_BD_U2, 'u_2 pris pour l’ordonnée à l’origine',
              [s(2, V_BD2, '3x+7', M_BD_U2, 'ax + u_2')]),
            e('{{eval:b}}x{{eval:a;+}}', M_BD_ECH3, 'a et b échangés', [s(2, V_BD2, 'x+3', M_BD_ECH3, 'bx + a')])]),
]

# --- 65e96f31 v1 : terme général par u_0 = a et r ----------------------------------------------------
# r + an vaut la bonne réponse si a = r ; rn si a = 0, et vaut a − r + rn si a = r → replis en
# doublon de a − r + rn.
M_65_ECH = "Tu as échangé le premier terme et la raison : $u_n=u_0+n\\times r$."
M_65_U1 = "Le premier terme est $u_0$ : $u_n=u_0+n\\times r$, sans retrancher la raison."
M_65_A = "Tu as oublié le premier terme : $u_n=u_0+n\\times r$."
V_65 = {'a': 5, 'r': 3}
U1_65 = '{{eval:(a)-(r)}}{{eval:r;+}}n'
LOT['65e96f31'] = [
    (0, 0, [e(*chaine(('(a)-(r)', '{{r}}{{eval:a;+}}n', M_65_ECH), (None, U1_65, M_65_U1)),
              'u₀ et r échangés', [s(0, V_65, '3+5n', M_65_ECH, 'r + an')]),
            e(U1_65, M_65_U1, 'u₀ pris pour u₁', [s(0, V_65, '2+3n', M_65_U1, 'a − r + rn')]),
            e(*chaine(('(a)*((a)-(r))', '{{r}}n', M_65_A), (None, U1_65, None)),
              'Premier terme oublié', [s(0, V_65, '3n', M_65_A, 'rn')])]),
]

# --- 373fc5b4 : terme général (v1 u_1 = c, v2 u_p = c) ----------------------------------------------
# v1 : r + cn vaut c + rn si c = r → repli en doublon de c + rn.
M_37_DEC = "Le premier terme est $u_1$, pas $u_0$ : pour $n = 1$, ta formule doit donner ${{c}}$."
M_37_PLUS = "Tu as ajouté la raison au lieu de la retrancher : $u_0 = u_1 - r$."
M_37_ECH = "Tu as échangé : c'est la raison qui multiplie $n$."
V_370 = {'c': 4, 'r': 3}      # 1 + 3n
DEC_37 = '{{c}}{{eval:r;+}}n'
M_37_DECP = "${{c}}$ est $u_{ {{p}} }$, pas $u_0$ : pour $n = {{p}}$, ta formule doit donner ${{c}}$."
M_37_PLUSP = "Tu as ajouté la raison ${{p}}$ fois au lieu de la retrancher : $u_0 = u_{ {{p}} } - {{p}} r$."
M_37_PAS = "Tu as retranché la raison ${{eval:p-1}}$ fois : de $u_0$ à $u_{ {{p}} }$, il y a ${{p}}$ pas."
V_371 = {'p': 2, 'c': 5, 'r': 3}      # −1 + 3n
LOT['373fc5b4'] = [
    (0, 0, [e(DEC_37, M_37_DEC, 'Décalage oublié (u_0 = c)', [s(0, V_370, '4+3n', M_37_DEC, 'c + rn')]),
            e('{{eval:(c)+(r)}}{{eval:r;+}}n', M_37_PLUS, 'Raison ajoutée au lieu de retranchée',
              [s(0, V_370, '7+3n', M_37_PLUS, 'c + r + rn')]),
            e(*chaine(('(c)-(r)', '{{r}}{{eval:c;+}}n', M_37_ECH), (None, DEC_37, None)),
              'c et r échangés', [s(0, V_370, '3+4n', M_37_ECH, 'r + cn')])]),
    (1, 0, [e(DEC_37, M_37_DECP, 'Décalage oublié (u_0 = c)', [s(1, V_371, '5+3n', M_37_DECP, 'c + rn')]),
            e('{{eval:(c)+(p)*(r)}}{{eval:r;+}}n', M_37_PLUSP, 'Raison ajoutée au lieu de retranchée',
              [s(1, V_371, '11+3n', M_37_PLUSP, 'c + pr + rn')]),
            e('{{eval:(c)-((p)-1)*(r)}}{{eval:r;+}}n', M_37_PAS, 'Un pas de moins',
              [s(1, V_371, '2+3n', M_37_PAS, 'c − (p − 1)r + rn')])]),
]

# --- 103cf8d9 : capital à intérêts simples ----------------------------------------------------------
# Intérêts composés : arrondis au centime, comme l'élève les écrit.
M_10_INT = "Tu as donné les intérêts seuls : ajoute-les au capital placé."
M_10_COMP = ("Tu as calculé des intérêts composés : ici, les intérêts sont toujours calculés sur le"
             " capital initial.")
M_10_UN = "Tu n'as compté qu'une année d'intérêts : il y en a ${{n}}$."
V_10 = {'k': 20, 't': 3, 'n': 5}     # C = 2000 : 2 300
LOT['103cf8d9'] = [
    (0, 0, [e('{{eval:(C)*(n)*(t)/100}}', M_10_INT, 'Intérêts seuls', [s(0, V_10, '300', M_10_INT, 'Cnt/100')]),
            e('{{eval:round((C)*(1+(t)/100)^(n)*100)/100;d}}', M_10_COMP, 'Intérêts composés',
              [s(0, V_10, '2\\,318{,}55', M_10_COMP, 'C(1 + t/100)ⁿ au centime')]),
            e('{{eval:(C)*(1+(t)/100)}}', M_10_UN, 'Une seule année', [s(0, V_10, '2\\,060', M_10_UN, 'C(1 + t/100)')])]),
]


# --- Écriture ----------------------------------------------------------------------------------------

def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nouvelles = [sp for _, _, erreurs in cases for x in erreurs for sp in x['specs']]
    # Specs « Erreur prévue : » des variations traitées : celles d'un passage précédent, remplacées
    traitees = {vi for vi, _, _ in cases}
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['description'].startswith(PREFIXE) and sp.get('variationIndex', 0) in traitees)]
    total = 0
    for vi, ci, erreurs in cases:
        case = m['variations'][vi]['blanks'][ci]
        case['expectedErrors'] = [{'answer': x['answer'], 'message': x['message'], 'label': x['label']}
                                  for x in erreurs]
        for x in erreurs:
            if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
                raise SystemExit(f"{id8} v{vi + 1} case {ci + 1} : erreur trop longue ({x['label']})")
        total += len(erreurs)
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, total, 'erreurs prévues,', len(nouvelles), 'specs')
