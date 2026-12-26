"""Ajoute les erreurs prévues (et leurs specs) aux 14 modèles publiés repris dans les séries du
chantier series-seconde-equations, exportés dans scripts/questions/2-series-equations-publies/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-seconde-equations-progress.md, section
« Lot des modèles : phase 0 », tableau « Erreurs prévues de 14 modèles publiés ». Seules les cases
d'écriture en reçoivent (ni choix, ni étapes à ranger, ni résolution ligne à ligne). Le juge compare
la valeur : une erreur qui peut valoir la réponse juste pour un tirage (variables et conditions du
modèle publié, qui ne changent pas) est marquée `collision` (mesurée sur 1 500 tirages par
variation) et n'est pas retenue, sauf si `GARDER_SI_CASE_VIDE` est vrai et que la case n'aurait
sinon aucune erreur prévue (le juge l'ignore alors sur le tirage où elle tombe juste).

Variations à plusieurs cas (t, m : ∅, {0}, deux solutions) : l'erreur prévue suit le cas par
`{{if}}` ; une branche sans erreur propre reprend la valeur d'une erreur écrite plus tôt (la
première écrite l'emporte, le QCM écarte les doublons : `expected-errors.ts`,
`choice-from-errors.ts`) ; ses specs ne portent que sur ses branches propres.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-seconde-equations-publies.py scripts/questions/2-series-equations-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
# Vrai : une case dont toutes les erreurs prévues peuvent tomber juste les garde quand même
GARDER_SI_CASE_VIDE = True


def e(answer, message, label, specs, collision=None):
    """Erreur prévue, ses specs, et (si elle peut valoir la réponse) le tirage où elle le fait"""
    return {'erreur': {'answer': answer, 'message': message, 'label': label},
            'specs': specs, 'collision': collision}


# Le LaTeX des messages est réécrit à la résolution : la spec attend le message obtenu
REECRITURES = [('$a-b$', '$a - b$'), ('$2x$', '$2 x$'), ('$x^2=0$', '$x^2 = 0$'), ('$ab$', '$a b$')]


def obtenu(message):
    for avant, apres in REECRITURES:
        message = message.replace(avant, apres)
    return message


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': obtenu(message)}}


# --- Écriture LaTeX des réponses des specs -------------------------------------------------------
def nb(x):
    """Nombre rationnel en LaTeX : entier ou fraction irréductible"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def dec(x):
    """Décimal à virgule (dixièmes)"""
    txt = f'{float(x):.1f}'.rstrip('0').rstrip('.')
    return txt.replace('.', '{,}')


def ens(*valeurs):
    return '\\{' + ';'.join(valeurs) + '\\}'


# Intervalles d'une inéquation selon son symbole (s : 0 <, 1 ⩽, 2 >, 3 ⩾)
def iv(genre, v):
    return {'Lo': f']-\\infty;{v}[', 'Lf': f']-\\infty;{v}]',
            'Ro': f']{v};+\\infty[', 'Rf': f'[{v};+\\infty['}[genre]


DIRECT = ['Lo', 'Lf', 'Ro', 'Rf']          # sens gardé
INVERSE = ['Ro', 'Rf', 'Lo', 'Lf']         # sens changé
CROCHET_DIRECT = ['Lf', 'Lo', 'Rf', 'Ro']  # sens gardé, crochets faux
CROCHET_INVERSE = ['Rf', 'Ro', 'Lf', 'Lo']  # sens changé, crochets faux


def quatre(genres, v, var='s'):
    """Réponse d'un modèle : l'intervalle selon le symbole tiré"""
    a, b, c, d = (iv(g, v) for g in genres)
    return f'{{{{if:{var}==0|{a}|{{{{if:{var}==1|{b}|{{{{if:{var}==2|{c}|{d}}}}}}}}}}}}}'


def spec_iv(genres, s_val, v):
    """Réponse LaTeX d'une spec, pour la valeur tirée du symbole"""
    return iv(genres[s_val], v)


# id8 → [(variation, case, [erreurs])]
LOT = {}

# --- 58984eff : x + a = b ------------------------------------------------------------------------
M_58_AJ = ("Pour isoler $x$, fais aux deux membres l'opération contraire de celle qui accompagne $x$ :"
           " tu as fait la même.")
M_58_ORD = "Tu as soustrait dans le mauvais ordre : remplace $x$ par ta valeur dans l'équation pour vérifier."
M_58_OUB = "Tu as oublié le nombre qui accompagne $x$ : il faut l'enlever des deux membres."
V_58 = {'a': 7, 'b': -3}
V_58D = {'A': -23, 'B': 15, 'a': '-2.3', 'b': '1.5'}
LOT['58984eff'] = [
    (0, 0, [e('\\{ {{eval:(b)+(a)}} \\}', M_58_AJ, 'Même opération au lieu de la contraire',
              [s(0, V_58, ens('4'), M_58_AJ, 'b + a')]),
            e('\\{ {{eval:(a)-(b)}} \\}', M_58_ORD, 'Soustraction dans le mauvais ordre',
              [s(0, V_58, ens('10'), M_58_ORD, 'a − b')]),
            e('\\{ {{b}} \\}', M_58_OUB, 'Nombre qui accompagne x oublié',
              [s(0, V_58, ens('-3'), M_58_OUB, 'b')])]),
    (1, 0, [e('\\{ {{eval:((B)+(A))/10;d}} \\}', M_58_AJ, 'Même opération au lieu de la contraire',
              [s(1, V_58D, ens(dec(-0.8)), M_58_AJ, 'b + a')]),
            e('\\{ {{eval:((A)-(B))/10;d}} \\}', M_58_ORD, 'Soustraction dans le mauvais ordre',
              [s(1, V_58D, ens(dec(-3.8)), M_58_ORD, 'a − b')]),
            e('\\{ {{b}} \\}', M_58_OUB, 'Nombre qui accompagne x oublié',
              [s(1, V_58D, ens(dec(1.5)), M_58_OUB, 'b')])]),
]

# --- 4563f7c5 : ax = b ---------------------------------------------------------------------------
M_45_SIG = ("Tu as changé le signe : on divise les deux membres par le coefficient de $x$, sans le"
            " faire « passer de l'autre côté ».")
M_45_MUL = "Tu as multiplié par le coefficient de $x$ : pour isoler $x$, il faut diviser."
M_45_SOU = "Le coefficient multiplie $x$ : on divise les deux membres par lui, on ne le soustrait pas."
M_45_INV = "Tu as inversé la division : c'est le second membre qu'on divise par le coefficient de $x$."
M_45_OUBP = "Tu as multiplié par le numérateur seulement : divise par la fraction entière, c'est-à-dire multiplie par son inverse."
M_45_FMUL = "Tu as multiplié par la fraction : pour isoler $x$, il faut diviser par elle, donc multiplier par son inverse."
LOT['4563f7c5'] = [
    (0, 0, [e('\\{ {{eval:-(k)}} \\}', M_45_SIG, 'Signe changé',
              [s(0, {'a': -4, 'k': 3}, ens('-3'), M_45_SIG, '−b/a')]),
            e('\\{ {{eval:(a)*(a)*(k)}} \\}', M_45_MUL, 'Multiplié au lieu de divisé',
              [s(0, {'a': -4, 'k': 3}, ens('48'), M_45_MUL, 'ab')]),
            e('\\{ {{eval:(a)*(k)-(a)}} \\}', M_45_SOU, 'Soustrait au lieu de divisé',
              [s(0, {'a': -4, 'k': 3}, ens('-8'), M_45_SOU, 'b − a')], 'a = 2, k = 2'),
            e('\\{ {{eval:1/(k)}} \\}', M_45_INV, 'Quotient inversé',
              [s(0, {'a': -4, 'k': 3}, ens(nb(Fr(1, 3))), M_45_INV, 'a/b')], 'k = ±1')]),
    (1, 0, [e('\\{ {{eval:-(b)/(a)}} \\}', M_45_SIG, 'Signe changé',
              [s(1, {'a': 6, 'b': -4}, ens(nb(Fr(2, 3))), M_45_SIG, '−b/a')]),
            e('\\{ {{eval:(a)/(b)}} \\}', M_45_INV, 'Quotient inversé',
              [s(1, {'a': 6, 'b': -4}, ens(nb(Fr(-3, 2))), M_45_INV, 'a/b')]),
            e('\\{ {{eval:(b)-(a)}} \\}', M_45_SOU, 'Soustrait au lieu de divisé',
              [s(1, {'a': 6, 'b': -4}, ens('-10'), M_45_SOU, 'b − a')])]),
    (2, 0, [e('\\{ {{eval:(r)*(p)/(q)}} \\}', M_45_FMUL, 'Multiplié par la fraction',
              [s(2, {'p': 2, 'q': 3, 'r': 4}, ens(nb(Fr(8, 3))), M_45_FMUL, 'rp/q')]),
            e('\\{ {{eval:-(r)*(q)/(p)}} \\}', M_45_SIG, 'Signe changé',
              [s(2, {'p': 2, 'q': 3, 'r': 4}, ens('-6'), M_45_SIG, '−rq/p')]),
            e('\\{ {{eval:(r)*(q)}} \\}', M_45_OUBP, 'Division par le numérateur oubliée',
              [s(2, {'p': 2, 'q': 3, 'r': 4}, ens('12'), M_45_OUBP, 'rq')], 'p = 1')]),
]

# --- e8ce1278 : ax + b = 0 -----------------------------------------------------------------------
M_E8_SIG = ("En passant le nombre de l'autre côté, change son signe ; puis divise par le coefficient"
            " de $x$ sans changer de signe.")
M_E8_DIV = "Tu as isolé le terme en $x$ : il reste à diviser les deux membres par le coefficient de $x$."
M_E8_INV = "Tu as inversé la division : c'est le second membre qu'on divise par le coefficient de $x$."
M_E8_SOU = "Le coefficient multiplie $x$ : on divise les deux membres par lui, on ne le soustrait pas."
V_E8 = {'a': 3, 'b': 12, 'k': -4}
V_E8B = {'a': 4, 'b': -6}
LOT['e8ce1278'] = [
    (0, 0, [e('\\{ {{eval:(b)/(a)}} \\}', M_E8_SIG, 'Signe oublié en changeant de membre',
              [s(0, V_E8, ens('4'), M_E8_SIG, 'b/a')]),
            e('\\{ {{eval:-(b)}} \\}', M_E8_DIV, 'Division par a oubliée',
              [s(0, V_E8, ens('-12'), M_E8_DIV, '−b')]),
            e('\\{ {{eval:-(a)/(b)}} \\}', M_E8_INV, 'Quotient inversé',
              [s(0, V_E8, ens(nb(Fr(-1, 4))), M_E8_INV, '−a/b')], 'k = ±1'),
            e('\\{ {{eval:-(b)-(a)}} \\}', M_E8_SOU, 'Soustrait au lieu de divisé',
              [s(0, V_E8, ens('-15'), M_E8_SOU, '−b − a')], 'a = 2, k = 2')]),
    (1, 0, [e('\\{ {{eval:(b)/(a)}} \\}', M_E8_SIG, 'Signe oublié en changeant de membre',
              [s(1, V_E8B, ens(nb(Fr(-3, 2))), M_E8_SIG, 'b/a')]),
            e('\\{ {{eval:-(a)/(b)}} \\}', M_E8_INV, 'Quotient inversé',
              [s(1, V_E8B, ens(nb(Fr(2, 3))), M_E8_INV, '−a/b')]),
            e('\\{ {{eval:-(b)-(a)}} \\}', M_E8_SOU, 'Soustrait au lieu de divisé',
              [s(1, V_E8B, ens('2'), M_E8_SOU, '−b − a')])]),
]

# --- 834c734f : ax + b = cx + d ------------------------------------------------------------------
M_83_CST = "Le nombre qui change de membre change de signe : vérifie celui que tu as fait passer à droite."
M_83_SIG = ("Vérifie les signes de ton regroupement : chaque terme qui change de membre change de"
            " signe, les termes en $x$ comme les nombres.")
M_83_INV = "Tu as inversé la division : c'est le nombre seul qu'on divise par le coefficient de $x$."
M_83_DIV = "Tu as regroupé les termes : il reste à diviser les deux membres par le coefficient de $x$."
M_83_ECH = "Les $x$ s'éliminent : regarde si l'égalité entre nombres qui reste est vraie ou fausse."
M_83_ZERO = ("Les $x$ s'éliminent : il ne reste pas une valeur de $x$ mais une égalité entre deux"
             " nombres, vraie ou fausse.")
M_83_PAR = "Un signe $-$ devant une parenthèse change le signe de chacun de ses termes, le nombre compris."
M_83_CARRE = ("Le carré d'une somme n'est pas la somme des carrés : développe-le avec l'identité"
              " remarquable, double produit compris.")
M_83_DOUBLE = "Le double produit de l'identité remarquable vaut deux fois le produit des deux termes."
V_83 = {'a': 5, 'b': 4, 'c': 2, 'd': -5, 'k': -3}
V_83B = {'a': 2, 'b': 3, 'c': -2, 'd': -4}
V_83T0 = {'a': 2, 'g': 4, 't': 0, 'u': 3, 'v': -1}
V_83T1 = {'a': 2, 'g': 4, 't': 1, 'u': 3, 'v': -1}
V_83P = {'a': 3, 'b': -2, 'c': 2, 'd': 5, 'k': 4}
V_83C = {'a': 5, 'b': 2}
LOT['834c734f'] = [
    (0, 0, [e('\\{ {{eval:((d)+(b))/((a)-(c))}} \\}', M_83_CST, 'Signe du nombre déplacé',
              [s(0, V_83, ens(nb(Fr(-1, 3))), M_83_CST, '(d + b)/(a − c)')]),
            e('\\{ {{eval:((b)-(d))/((a)-(c))}} \\}', M_83_SIG, 'Signes du regroupement',
              [s(0, V_83, ens('3'), M_83_SIG, '(b − d)/(a − c)')]),
            e('\\{ {{eval:((a)-(c))/((d)-(b))}} \\}', M_83_INV, 'Quotient inversé',
              [s(0, V_83, ens(nb(Fr(-1, 3))), M_83_INV, '(a − c)/(d − b)')], 'k = ±1'),
            e('\\{ {{eval:(d)-(b)}} \\}', M_83_DIV, 'Division oubliée',
              [s(0, V_83, ens('-9'), M_83_DIV, 'd − b')], 'a − c = 1')]),
    (1, 0, [e('\\{ {{eval:((d)+(b))/((a)-(c))}} \\}', M_83_CST, 'Signe du nombre déplacé',
              [s(1, V_83B, ens(nb(Fr(-1, 4))), M_83_CST, '(d + b)/(a − c)')]),
            e('\\{ {{eval:((b)-(d))/((a)-(c))}} \\}', M_83_SIG, 'Signes du regroupement',
              [s(1, V_83B, ens(nb(Fr(7, 4))), M_83_SIG, '(b − d)/(a − c)')]),
            e('\\{ {{eval:((a)-(c))/((d)-(b))}} \\}', M_83_INV, 'Quotient inversé',
              [s(1, V_83B, ens(nb(Fr(-4, 7))), M_83_INV, '(a − c)/(d − b)')])]),
    (2, 0, [e('{{if:t==0|\\mathbb{R}|\\varnothing}}', M_83_ECH, '∅ et ℝ confondus',
              [s(2, V_83T0, '\\mathbb{R}', M_83_ECH, 'ℝ (t = 0)'),
               s(2, V_83T1, '\\varnothing', M_83_ECH, '∅ (t = 1)')]),
            e('\\{ 0 \\}', M_83_ZERO, 'x = 0 quand les x s’éliminent',
              [s(2, V_83T0, ens('0'), M_83_ZERO, '{0} (t = 0)'),
               s(2, V_83T1, ens('0'), M_83_ZERO, '{0} (t = 1)')])]),
    (3, 0, [e('\\{ {{eval:((k)+(b)-(d))/((a)+(c))}} \\}', M_83_PAR, 'Parenthèse : signe du nombre',
              [s(3, V_83P, ens(nb(Fr(-3, 5))), M_83_PAR, '(k + b − d)/(a + c)')]),
            e('\\{ {{eval:((k)-(b)+(d))/((a)+(c))}} \\}', M_83_CST, 'Signe du nombre déplacé',
              [s(3, V_83P, ens(nb(Fr(11, 5))), M_83_CST, '(k − b + d)/(a + c)')]),
            e('\\{ {{eval:((b)+(d)-(k))/((a)+(c))}} \\}', M_83_SIG, 'Signes du regroupement',
              [s(3, V_83P, ens(nb(Fr(-1, 5))), M_83_SIG, '−s')])]),
    (5, 0, [e('\\varnothing', M_83_CARRE, 'Double produit oublié',
              [s(5, V_83C, '\\varnothing', M_83_CARRE, '∅')]),
            e('\\{ {{eval:((a)-(b)^2)/(b)}} \\}', M_83_DOUBLE, 'Double produit sans le 2',
              [s(5, V_83C, ens(nb(Fr(1, 2))), M_83_DOUBLE, '(a − b²)/b')]),
            e('\\{ {{eval:((b)^2-(a))/(2*(b))}} \\}', M_83_CST, 'Signe du nombre déplacé',
              [s(5, V_83C, ens(nb(Fr(-1, 4))), M_83_CST, '(b² − a)/(2b)')])]),
]

# --- bb3b8e76 : produit nul ----------------------------------------------------------------------
M_BB_SIG = "Vérifie les signes : remplace $x$ par chacune de tes valeurs, chaque facteur doit s'annuler."
M_BB_UNE = "Un produit est nul si l'un ou l'autre de ses facteurs est nul : chaque facteur donne une solution."
M_BB_DIV = "Tu as écrit que le facteur vaut $0$ : il reste à diviser par le coefficient de $x$ pour trouver $x$."
M_BB_INV = "Tu as inversé la division : c'est le nombre qu'on divise par le coefficient de $x$."
M_BB_ZERO = ("Tu as divisé par $x$ ou oublié un facteur : $x$ peut valoir $0$, et alors le produit est"
             " nul aussi.")
M_BB_COEF = "Le facteur $x$ multiplié par un nombre s'annule quand $x$ vaut $0$, pas quand $x$ vaut ce nombre."
M_BB_COMM = ("Ne divise pas par le facteur commun : il peut lui-même valoir $0$, et chaque facteur donne une"
             " solution.")
M_BB_RAC = ("Deux nombres opposés ont le même carré : la quantité au carré peut valoir le nombre ou son"
            " opposé.")
M_BB_PAR = "Tu as trouvé les valeurs de la parenthèse : il reste à en déduire celles de $x$."
V_BB0 = {'p': 3, 'q': -5}
V_BB1 = {'a': 2, 'b': -3, 'c': 3, 'd': 1}
V_BB2 = {'a': 3, 'b': 2, 'c': -5}
V_BB3 = {'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}
V_BB4 = {'t': 1, 'u': 2, 'b': 5}
V_BB5 = {'a': 2, 'b': 1, 'c': 3}
V_BB6 = {'a': 3, 'b': -5, 'c': -4}
LOT['bb3b8e76'] = [
    (0, 0, [e('\\{ {{eval:-(p)}} ; {{eval:-(q)}} \\}', M_BB_SIG, 'Signes des solutions inversés',
              [s(0, V_BB0, ens('-3', '5'), M_BB_SIG, '{−p ; −q}')]),
            e('\\{ {{p}} \\}', M_BB_UNE, 'Second facteur oublié',
              [s(0, V_BB0, ens('3'), M_BB_UNE, '{p}')]),
            e('\\{ {{q}} \\}', M_BB_UNE, 'Premier facteur oublié',
              [s(0, V_BB0, ens('-5'), M_BB_UNE, '{q}')])]),
    (1, 0, [e('\\{ {{eval:(b)/(a)}} ; {{eval:(d)/(c)}} \\}', M_BB_SIG, 'Signes des solutions inversés',
              [s(1, V_BB1, ens(nb(Fr(-3, 2)), nb(Fr(1, 3))), M_BB_SIG, '{b/a ; d/c}')], 'bc = −ad'),
            e('\\{ {{eval:-(b)}} ; {{eval:-(d)}} \\}', M_BB_DIV, 'Division par le coefficient oubliée',
              [s(1, V_BB1, ens('3', '-1'), M_BB_DIV, '{−b ; −d}')]),
            e('\\{ {{eval:-(a)/(b)}} ; {{eval:-(c)/(d)}} \\}', M_BB_INV, 'Quotients inversés',
              [s(1, V_BB1, ens(nb(Fr(2, 3)), '-3'), M_BB_INV, '{−a/b ; −c/d}')], 'ac = bd'),
            e('\\{ {{eval:-(b)/(a)}} \\}', M_BB_UNE, 'Second facteur oublié',
              [s(1, V_BB1, ens(nb(Fr(3, 2))), M_BB_UNE, '{−b/a}')])]),
    (2, 0, [e('\\{ {{eval:-(c)/(b)}} \\}', M_BB_ZERO, 'Solution 0 oubliée',
              [s(2, V_BB2, ens(nb(Fr(5, 2))), M_BB_ZERO, '{−c/b}')]),
            e('\\{ 0 ; {{eval:(c)/(b)}} \\}', M_BB_SIG, 'Signe de la seconde solution',
              [s(2, V_BB2, ens('0', nb(Fr(-5, 2))), M_BB_SIG, '{0 ; c/b}')]),
            e('\\{ {{a}} ; {{eval:-(c)/(b)}} \\}', M_BB_COEF, 'Coefficient de x pris pour solution',
              [s(2, V_BB2, ens('3', nb(Fr(5, 2))), M_BB_COEF, '{a ; −c/b}')]),
            e('\\{ 0 ; {{eval:-(b)/(c)}} \\}', M_BB_INV, 'Quotient inversé',
              [s(2, V_BB2, ens('0', nb(Fr(2, 5))), M_BB_INV, '{0 ; −b/c}')], 'c = ±b')]),
    (3, 0, [e('\\{ {{eval:-(h)/(g)}} \\}', M_BB_COMM, 'Division par le facteur commun',
              [s(3, V_BB3, ens(nb(Fr(-1, 2))), M_BB_COMM, '{−h/g}')]),
            e('\\{ {{eval:-(b)/(a)}} \\}', M_BB_UNE, 'Second facteur oublié',
              [s(3, V_BB3, ens(nb(Fr(-3, 2))), M_BB_UNE, '{−b/a}')]),
            e('\\{ {{eval:(b)/(a)}} ; {{eval:(h)/(g)}} \\}', M_BB_SIG, 'Signes des solutions inversés',
              [s(3, V_BB3, ens(nb(Fr(3, 2)), nb(Fr(1, 2))), M_BB_SIG, '{b/a ; h/g}')], 'b/a = −h/g')]),
    (4, 0, [e('\\{ {{eval:(b)/(a)}} \\}', M_BB_ZERO, 'Solution 0 oubliée (division par x)',
              [s(4, V_BB4, ens(nb(Fr(5, 3))), M_BB_ZERO, '{b/a}')]),
            e('\\{ 0 ; {{eval:-(b)/(a)}} \\}', M_BB_SIG, 'Signe de la seconde solution',
              [s(4, V_BB4, ens('0', nb(Fr(-5, 3))), M_BB_SIG, '{0 ; −b/a}')]),
            e('\\{ 0 ; {{eval:(a)/(b)}} \\}', M_BB_INV, 'Quotient inversé',
              [s(4, V_BB4, ens('0', nb(Fr(3, 5))), M_BB_INV, '{0 ; a/b}')], 'a = b')]),
    (5, 0, [e('\\{ {{eval:(-(b)+(c))/(a)}} \\}', M_BB_RAC, 'Solution négative de A² = c² oubliée',
              [s(5, V_BB5, ens('1'), M_BB_RAC, '{(c − b)/a}')]),
            e('\\{ {{eval:((b)-(c))/(a)}} ; {{eval:((b)+(c))/(a)}} \\}', M_BB_SIG, 'Signes des solutions',
              [s(5, V_BB5, ens('-1', '2'), M_BB_SIG, '{(b − c)/a ; (b + c)/a}')]),
            e('\\{ {{eval:-(c)}} ; {{c}} \\}', M_BB_PAR, 'Valeurs de la parenthèse données pour x',
              [s(5, V_BB5, ens('-3', '3'), M_BB_PAR, '{−c ; c}')])]),
    (6, 0, [e('\\{ {{eval:-(b)/(a)}} \\}', M_BB_ZERO, 'Solution 0 oubliée (division par x)',
              [s(6, V_BB6, ens(nb(Fr(5, 3))), M_BB_ZERO, '{−b/a}')]),
            e('\\{ 0 ; {{eval:(b)/(a)}} \\}', M_BB_SIG, 'Signe de la seconde solution',
              [s(6, V_BB6, ens('0', nb(Fr(-5, 3))), M_BB_SIG, '{0 ; b/a}')]),
            e('\\{ 0 ; {{eval:-(a)/(b)}} \\}', M_BB_INV, 'Quotient inversé',
              [s(6, V_BB6, ens('0', nb(Fr(3, 5))), M_BB_INV, '{0 ; −a/b}')])]),
]

# --- ac9579d6 : x² = a ---------------------------------------------------------------------------
M_AC_UNE = "Deux nombres opposés ont le même carré : il y a une autre solution."
M_AC_DEMI = "$x^2$ n'est pas $2x$ : pour retrouver $x$ à partir de $x^2$, on prend une racine carrée."
M_AC_RAC = "Tu as gardé le nombre tel quel : pour retrouver $x$ à partir de $x^2$, on prend une racine carrée."
M_AC_SQ = "Simplifie la racine en sortant le carré parfait : $\\sqrt{k^2m}=k\\sqrt{m}$, la racine reste sur $m$."
M_AC_NEG = "Un carré n'est jamais négatif : regarde le signe du nombre auquel $x^2$ est égal."
M_AC_T = ("{{if:t==0|$x^2=0$ a une solution : le nombre dont le carré est $0$."
          "|Un carré n'est jamais négatif : regarde le signe du nombre auquel $x^2$ est égal.}}")
M_AC_T0 = "$x^2=0$ a une solution : le nombre dont le carré est $0$."
M_AC_ISOL = "Vérifie le signe : quand le nombre change de membre, il change de signe."
M_AC_M = ("{{if:m==0|Deux nombres opposés ont le même carré : il y a une autre solution."
          "|{{if:m==1|$x^2=0$ a une solution : le nombre dont le carré est $0$."
          "|Un carré n'est jamais négatif : regarde le signe du nombre auquel $x^2$ est égal.}}}}")
M_AC_C = ("{{if:m==0|Deux nombres opposés ont le même carré : la parenthèse peut valoir deux nombres."
          "|{{if:m==1|Un carré peut valoir $0$ : la parenthèse est alors nulle."
          "|Un carré n'est jamais négatif : regarde le signe du nombre auquel il est égal.}}}}")
M_AC_C0 = "Deux nombres opposés ont le même carré : la parenthèse peut valoir deux nombres."
M_AC_C1 = "Un carré peut valoir $0$ : la parenthèse est alors nulle."
M_AC_C2 = "Un carré n'est jamais négatif : regarde le signe du nombre auquel il est égal."
M_AC_SIGC = ("Tu as trouvé les valeurs de la parenthèse : vérifie le signe quand tu en déduis $x$,"
             " en remplaçant $x$ par ta valeur.")
LOT['ac9579d6'] = [
    (0, 0, [e('\\{ {{n}} \\}', M_AC_UNE, 'Solution négative oubliée',
              [s(0, {'n': 7}, ens('7'), M_AC_UNE, '{n}')]),
            e('\\{ {{eval:(n)^2/2}} \\}', M_AC_DEMI, 'Divisé par 2',
              [s(0, {'n': 7}, ens(nb(Fr(49, 2))), M_AC_DEMI, '{n²/2}')]),
            e('\\{ {{eval:-(n)^2}} ; {{eval:(n)^2}} \\}', M_AC_RAC, 'Racine oubliée',
              [s(0, {'n': 7}, ens('-49', '49'), M_AC_RAC, '{−n² ; n²}')], 'n = 1')]),
    (1, 0, [e('\\{ \\sqrt{ {{a}} } \\}', M_AC_UNE, 'Solution négative oubliée',
              [s(1, {'a': 11}, ens('\\sqrt{11}'), M_AC_UNE, '{√a}')]),
            e('\\{ {{eval:(a)/2}} \\}', M_AC_DEMI, 'Divisé par 2',
              [s(1, {'a': 11}, ens(nb(Fr(11, 2))), M_AC_DEMI, '{a/2}')]),
            e('\\{ -{{a}} ; {{a}} \\}', M_AC_RAC, 'Racine oubliée',
              [s(1, {'a': 11}, ens('-11', '11'), M_AC_RAC, '{−a ; a}')])]),
    (2, 0, [e('{{if:t==0|\\varnothing|\\{ -\\sqrt{ {{n}} } ; \\sqrt{ {{n}} } \\}}}', M_AC_T,
              'Cas x² = 0 ou x² négatif mal traité',
              [s(2, {'n': 5, 't': 0}, '\\varnothing', M_AC_T0, '∅ (t = 0)'),
               s(2, {'n': 5, 't': 1}, ens('-\\sqrt{5}', '\\sqrt{5}'), M_AC_NEG, '{±√n} (t = 1)')]),
            e('{{if:t==0|\\varnothing|\\{ -\\sqrt{ {{n}} } \\}}}', M_AC_NEG, 'Racine d’un nombre négatif',
              [s(2, {'n': 5, 't': 1}, ens('-\\sqrt{5}'), M_AC_NEG, '{−√n} (t = 1)')])]),
    (3, 0, [e('\\{ {{k}}\\sqrt{ {{m}} } \\}', M_AC_UNE, 'Solution négative oubliée',
              [s(3, {'k': 2, 'm': 3}, ens('2\\sqrt{3}'), M_AC_UNE, '{k√m}')]),
            e('\\{ {{eval:-(k)*(m)}} ; {{eval:(k)*(m)}} \\}', M_AC_SQ, 'Racine de m oubliée',
              [s(3, {'k': 2, 'm': 3}, ens('-6', '6'), M_AC_SQ, '{−km ; km}')]),
            e('\\{ {{eval:(k)^2*(m)/2}} \\}', M_AC_DEMI, 'Divisé par 2',
              [s(3, {'k': 2, 'm': 3}, ens('6'), M_AC_DEMI, '{k²m/2}')])]),
    (4, 0, [e('\\{ {{p}} \\}', M_AC_UNE, 'Solution négative oubliée',
              [s(4, {'a': 2, 'p': 3}, ens('3'), M_AC_UNE, '{p}')]),
            e('\\varnothing', M_AC_ISOL, 'Signe du nombre déplacé',
              [s(4, {'a': 2, 'p': 3}, '\\varnothing', M_AC_ISOL, '∅')]),
            e('\\{ -\\sqrt{ {{b}} } ; \\sqrt{ {{b}} } \\}', "Tu as isolé $x^2$ trop tôt : divise d'abord par le coefficient de $x^2$.",
              'Division par a oubliée',
              [s(4, {'a': 2, 'p': 3}, ens('-3\\sqrt{2}', '3\\sqrt{2}'),
                 "Tu as isolé $x^2$ trop tôt : divise d'abord par le coefficient de $x^2$.", '{±√b}')],
              'a = 1'),
            e('\\{ {{eval:-(p)^2}} ; {{eval:(p)^2}} \\}', M_AC_RAC, 'Racine oubliée',
              [s(4, {'a': 2, 'p': 3}, ens('-9', '9'), M_AC_RAC, '{−p² ; p²}')], 'p = 1')]),
    (5, 0, [e('{{if:m==0|\\{ {{p}} \\}|{{if:m==1|\\varnothing|\\{ -\\sqrt{\\frac{ {{r}} }{ {{a}} }} ; '
              '\\sqrt{\\frac{ {{r}} }{ {{a}} }} \\}}}}}', M_AC_M, 'Cas mal traité (deux, une ou aucune solution)',
              [s(5, {'a': 3, 'm': 0, 'p': 2, 'r': 1}, ens('2'), M_AC_UNE, '{p} (m = 0)'),
               s(5, {'a': 4, 'm': 1, 'p': 2, 'r': 1}, '\\varnothing', M_AC_T0, '∅ (m = 1)'),
               s(5, {'a': 2, 'm': 2, 'p': 2, 'r': 8}, ens('-2', '2'), M_AC_NEG, '{±√(r/a)} (m = 2)')]),
            e('{{if:m==0|\\varnothing|{{if:m==1|\\varnothing|\\{ -\\sqrt{\\frac{ {{r}} }{ {{a}} }} ; '
              '\\sqrt{\\frac{ {{r}} }{ {{a}} }} \\}}}}}', M_AC_ISOL, 'Signe du nombre déplacé',
              [s(5, {'a': 3, 'm': 0, 'p': 2, 'r': 1}, '\\varnothing', M_AC_ISOL, '∅ (m = 0)')])]),
    (6, 0, [e('{{if:m==0|\\{ {{eval:(c)+(p)}} \\}|{{if:m==1|\\varnothing|\\{ {{c}}-\\sqrt{ {{r}} } ; '
              '{{c}}+\\sqrt{ {{r}} } \\}}}}}', M_AC_C, 'Cas mal traité (deux, une ou aucune solution)',
              [s(6, {'c': 3, 'm': 0, 'p': 2, 'r': 1}, ens('5'), M_AC_C0, '{c + p} (m = 0)'),
               s(6, {'c': 5, 'm': 1, 'p': 2, 'r': 1}, '\\varnothing', M_AC_C1, '∅ (m = 1)'),
               s(6, {'c': 2, 'm': 2, 'p': 2, 'r': 4}, ens('0', '4'), M_AC_C2, '{c ± √r} (m = 2)')]),
            e('{{if:m==0|\\{ {{eval:-(c)-(p)}} ; {{eval:-(c)+(p)}} \\}|{{if:m==1|\\{ {{eval:-(c)}} \\}'
              '|\\{ {{c}}-\\sqrt{ {{r}} } ; {{c}}+\\sqrt{ {{r}} } \\}}}}}', M_AC_SIGC, 'Signe de c',
              [s(6, {'c': 3, 'm': 0, 'p': 2, 'r': 1}, ens('-5', '-1'), M_AC_SIGC, '{−c ± p} (m = 0)'),
               s(6, {'c': 5, 'm': 1, 'p': 2, 'r': 1}, ens('-5'), M_AC_SIGC, '{−c} (m = 1)')])]),
]

# --- 57585d68 : ajouter des inégalités -----------------------------------------------------------
M_57_CRS = "Pour une somme, on ajoute les petits côtés ensemble et les grands côtés ensemble."
M_57_ECH = "Tu as échangé les bornes : celle de gauche est la plus petite."
M_57_SIG = "Vérifie ton calcul avec les nombres négatifs : ajouter un nombre négatif, c'est soustraire sa distance à zéro."
M_57_NC = ("Pour $a-b$, encadre d'abord $-b$ : multiplier par $-1$ change le sens, donc les bornes"
           " de $b$ s'échangent.")
M_57_AJ = "On encadre une différence : écris $a-b=a+(-b)$ et encadre $-b$, au lieu d'ajouter les bornes de $b$."
V_57 = {'p': 2, 'q': 5, 'r': -1, 's': 3, 'dq': 3, 'ds': 4}
LOT['57585d68'] = [
    (0, 0, [e('{{eval:(p)+(s)}}', M_57_CRS, 'Bornes croisées',
              [s(0, V_57, ['5', '8'], M_57_CRS, 'p + s')]),
            e('{{eval:(q)+(s)}}', M_57_ECH, 'Bornes échangées',
              [s(0, V_57, ['8', '8'], M_57_ECH, 'q + s')]),
            e('{{eval:(p)-(r)}}', M_57_SIG, 'Signe de r', [s(0, V_57, ['3', '8'], M_57_SIG, 'p − r')],
              'r = 0')]),
    (0, 1, [e('{{eval:(q)+(r)}}', M_57_CRS, 'Bornes croisées',
              [s(0, V_57, ['1', '4'], M_57_CRS, 'q + r')]),
            e('{{eval:(p)+(r)}}', M_57_ECH, 'Bornes échangées',
              [s(0, V_57, ['1', '1'], M_57_ECH, 'p + r')]),
            e('{{eval:(q)-(s)}}', M_57_SIG, 'Signe de s', [s(0, V_57, ['1', '2'], M_57_SIG, 'q − s')],
              's = 0')]),
    (1, 0, [e('{{eval:(p)-(r)}}', M_57_NC, 'Bornes non croisées',
              [s(1, V_57, ['3', '6'], M_57_NC, 'p − r')]),
            e('{{eval:(q)-(r)}}', M_57_ECH, 'Bornes échangées',
              [s(1, V_57, ['6', '6'], M_57_ECH, 'q − r')]),
            e('{{eval:(p)+(r)}}', M_57_AJ, 'Bornes ajoutées',
              [s(1, V_57, ['1', '6'], M_57_AJ, 'p + r')], 'r = −s')]),
    (1, 1, [e('{{eval:(q)-(s)}}', M_57_NC, 'Bornes non croisées',
              [s(1, V_57, ['-1', '2'], M_57_NC, 'q − s')]),
            e('{{eval:(p)-(s)}}', M_57_ECH, 'Bornes échangées',
              [s(1, V_57, ['-1', '-1'], M_57_ECH, 'p − s')]),
            e('{{eval:(q)+(s)}}', M_57_AJ, 'Bornes ajoutées',
              [s(1, V_57, ['-1', '8'], M_57_AJ, 'q + s')], 's = −r')]),
]

# --- d15b096f : multiplier une inégalité par un réel ---------------------------------------------
M_D1_GARDE = "Tu multiplies par un nombre négatif : le sens des inégalités change, les bornes s'échangent."
M_D1_CHG = "Tu multiplies par un nombre positif : le sens des inégalités ne change pas."
M_D1_P = "Tu as multiplié les bornes : il reste à ajouter le nombre qui suit, de chaque côté."
M_D1_SIGM = "Tu as oublié le signe du coefficient de $x$ : multiplie les bornes par ce nombre négatif."
V_D1 = {'a': -1, 'b': 4, 'd': 5, 'm': -3, 'p': 1}
V_D2 = {'a': -1, 'b': 4, 'd': 5, 'm': 2, 'p': -3}
LOT['d15b096f'] = [
    (1, 0, [e('{{eval:(m)*(a)+(p)}}', M_D1_GARDE, 'Bornes non échangées',
              [s(1, V_D1, ['4', '4'], M_D1_GARDE, 'ma + p')]),
            e('{{eval:(m)*(b)}}', M_D1_P, 'Nombre ajouté oublié',
              [s(1, V_D1, ['-12', '4'], M_D1_P, 'mb')]),
            e('{{eval:-(m)*(b)+(p)}}', M_D1_SIGM, 'Signe du coefficient oublié',
              [s(1, V_D1, ['13', '4'], M_D1_SIGM, '−mb + p')], 'b = 0')]),
    (1, 1, [e('{{eval:(m)*(b)+(p)}}', M_D1_GARDE, 'Bornes non échangées',
              [s(1, V_D1, ['-11', '-11'], M_D1_GARDE, 'mb + p')]),
            e('{{eval:(m)*(a)}}', M_D1_P, 'Nombre ajouté oublié',
              [s(1, V_D1, ['-11', '3'], M_D1_P, 'ma')]),
            e('{{eval:-(m)*(a)+(p)}}', M_D1_SIGM, 'Signe du coefficient oublié',
              [s(1, V_D1, ['-11', '-2'], M_D1_SIGM, '−ma + p')], 'a = 0')]),
    (2, 0, [e('{{eval:(m)*(b)+(p)}}', M_D1_CHG, 'Bornes échangées à tort',
              [s(2, V_D2, ['5', '5'], M_D1_CHG, 'mb + p')]),
            e('{{eval:(m)*(a)}}', M_D1_P, 'Nombre ajouté oublié',
              [s(2, V_D2, ['-2', '5'], M_D1_P, 'ma')])]),
    (2, 1, [e('{{eval:(m)*(a)+(p)}}', M_D1_CHG, 'Bornes échangées à tort',
              [s(2, V_D2, ['-5', '-5'], M_D1_CHG, 'ma + p')]),
            e('{{eval:(m)*(b)}}', M_D1_P, 'Nombre ajouté oublié',
              [s(2, V_D2, ['-5', '8'], M_D1_P, 'mb')])]),
]

# --- 29d74cf6 : x + a ⩾ b ------------------------------------------------------------------------
M_29_AJ = ("Pour isoler $x$, fais aux deux membres l'opération contraire de celle qui accompagne $x$ :"
           " tu as fait la même.")
M_29_SENS = "Ajouter ou soustraire un même nombre aux deux membres ne change pas le sens de l'inégalité."
M_29_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
V_29 = {'a': 4, 'b': -2, 's': 3}
V_29D = {'A': -15, 'B': 22, 'a': '-1.5', 'b': '2.2', 's': 1}
LOT['29d74cf6'] = [
    (0, 0, [e(quatre(DIRECT, '{{eval:(b)+(a)}}'), M_29_AJ, 'Même opération au lieu de la contraire',
              [s(0, V_29, spec_iv(DIRECT, 3, '2'), M_29_AJ, 'b + a')]),
            e(quatre(INVERSE, '{{eval:(b)-(a)}}'), M_29_SENS, 'Sens changé à tort',
              [s(0, V_29, spec_iv(INVERSE, 3, '-6'), M_29_SENS, 'sens changé')]),
            e(quatre(CROCHET_DIRECT, '{{eval:(b)-(a)}}'), M_29_CRO, 'Crochet faux',
              [s(0, V_29, spec_iv(CROCHET_DIRECT, 3, '-6'), M_29_CRO, 'crochet')])]),
    (1, 0, [e(quatre(DIRECT, '{{eval:((B)+(A))/10;d}}'), M_29_AJ, 'Même opération au lieu de la contraire',
              [s(1, V_29D, spec_iv(DIRECT, 1, dec(0.7)), M_29_AJ, 'b + a')]),
            e(quatre(INVERSE, '{{eval:((B)-(A))/10;d}}'), M_29_SENS, 'Sens changé à tort',
              [s(1, V_29D, spec_iv(INVERSE, 1, dec(3.7)), M_29_SENS, 'sens changé')]),
            e(quatre(CROCHET_DIRECT, '{{eval:((B)-(A))/10;d}}'), M_29_CRO, 'Crochet faux',
              [s(1, V_29D, spec_iv(CROCHET_DIRECT, 1, dec(3.7)), M_29_CRO, 'crochet')])]),
]

# --- cf796fab : ax ⩾ b ---------------------------------------------------------------------------
M_CF_CHG = "Tu as changé le sens de l'inégalité : on ne le change que si on divise par un nombre négatif."
M_CF_GARDE = "Tu divises par un nombre négatif : le sens de l'inégalité change."
M_CF_SOU = "Le coefficient multiplie $x$ : on divise les deux membres par lui, on ne le soustrait pas."
M_CF_INV = "Tu as inversé la division : c'est le second membre qu'on divise par le coefficient de $x$."
M_CF_SIG = ("Tu as changé le signe du quotient : on divise par le coefficient, signe compris, et on"
            " change seulement le sens de l'inégalité.")
M_CF_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
V_CF = {'a': 3, 'b': 12, 's': 2}
V_CF1 = {'a': -2, 'b': 5, 's': 3}
LOT['cf796fab'] = [
    (0, 0, [e(quatre(INVERSE, '{{eval:(b)/(a)}}'), M_CF_CHG, 'Sens changé à tort',
              [s(0, V_CF, spec_iv(INVERSE, 2, '4'), M_CF_CHG, 'sens changé')]),
            e(quatre(CROCHET_DIRECT, '{{eval:(b)/(a)}}'), M_CF_CRO, 'Crochet faux',
              [s(0, V_CF, spec_iv(CROCHET_DIRECT, 2, '4'), M_CF_CRO, 'crochet')]),
            e(quatre(DIRECT, '{{eval:(b)-(a)}}'), M_CF_SOU, 'Soustrait au lieu de divisé',
              [s(0, V_CF, spec_iv(DIRECT, 2, '9'), M_CF_SOU, 'b − a')], 'a = 2, b = 4'),
            e(quatre(DIRECT, '{{eval:(a)/(b)}}'), M_CF_INV, 'Quotient inversé',
              [s(0, V_CF, spec_iv(DIRECT, 2, nb(Fr(1, 4))), M_CF_INV, 'a/b')], 'b = a')]),
    (1, 0, [e(quatre(DIRECT, '{{eval:(b)/(a)}}'), M_CF_GARDE, 'Sens gardé en divisant par un négatif',
              [s(1, V_CF1, spec_iv(DIRECT, 3, nb(Fr(-5, 2))), M_CF_GARDE, 'sens gardé')]),
            e(quatre(INVERSE, '{{eval:-(b)/(a)}}'), M_CF_SIG, 'Signe du quotient',
              [s(1, V_CF1, spec_iv(INVERSE, 3, nb(Fr(5, 2))), M_CF_SIG, '−b/a')]),
            e(quatre(INVERSE, '{{eval:(b)-(a)}}'), M_CF_SOU, 'Soustrait au lieu de divisé',
              [s(1, V_CF1, spec_iv(INVERSE, 3, '7'), M_CF_SOU, 'b − a')]),
            e(quatre(CROCHET_INVERSE, '{{eval:(b)/(a)}}'), M_CF_CRO, 'Crochet faux',
              [s(1, V_CF1, spec_iv(CROCHET_INVERSE, 3, nb(Fr(-5, 2))), M_CF_CRO, 'crochet')])]),
]

# --- 75439740 : ax + b > 0 -----------------------------------------------------------------------
M_75_SIG = "Le nombre qui change de membre change de signe : vérifie la borne."
M_75_CHG = "Tu as changé le sens de l'inégalité : on ne le change que si on divise par un nombre négatif."
M_75_GARDE = "Tu divises par un nombre négatif : le sens de l'inégalité change."
M_75_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
V_75 = {'a': 2, 'b': -7, 's': 2}
V_751 = {'a': -3, 'b': 6, 's': 1}
LOT['75439740'] = [
    (0, 0, [e(quatre(DIRECT, '{{eval:(b)/(a)}}'), M_75_SIG, 'Signe du nombre déplacé',
              [s(0, V_75, spec_iv(DIRECT, 2, nb(Fr(-7, 2))), M_75_SIG, 'b/a')]),
            e(quatre(INVERSE, '{{eval:-(b)/(a)}}'), M_75_CHG, 'Sens changé à tort',
              [s(0, V_75, spec_iv(INVERSE, 2, nb(Fr(7, 2))), M_75_CHG, 'sens changé')]),
            e(quatre(CROCHET_DIRECT, '{{eval:-(b)/(a)}}'), M_75_CRO, 'Crochet faux',
              [s(0, V_75, spec_iv(CROCHET_DIRECT, 2, nb(Fr(7, 2))), M_75_CRO, 'crochet')])]),
    (1, 0, [e(quatre(DIRECT, '{{eval:-(b)/(a)}}'), M_75_GARDE, 'Sens gardé en divisant par un négatif',
              [s(1, V_751, spec_iv(DIRECT, 1, '2'), M_75_GARDE, 'sens gardé')]),
            e(quatre(INVERSE, '{{eval:(b)/(a)}}'), M_75_SIG, 'Signe du nombre déplacé',
              [s(1, V_751, spec_iv(INVERSE, 1, '-2'), M_75_SIG, 'b/a')]),
            e(quatre(CROCHET_INVERSE, '{{eval:-(b)/(a)}}'), M_75_CRO, 'Crochet faux',
              [s(1, V_751, spec_iv(CROCHET_INVERSE, 1, '2'), M_75_CRO, 'crochet')])]),
]

# --- bb5fa6ef : ax + b ⩾ cx + d ------------------------------------------------------------------
M_B5_CHG = ("Tu as changé le sens de l'inégalité : on ne le change que si on divise par un nombre"
            " négatif.")
M_B5_GARDE = "Tu divises par un nombre négatif : le sens de l'inégalité change."
M_B5_CST = "Le nombre qui change de membre change de signe : vérifie celui que tu as déplacé."
M_B5_INV = "Tu as inversé la division : c'est le nombre seul qu'on divise par le coefficient de $x$."
M_B5_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
M_B5_ECH = "Les $x$ s'éliminent : regarde si l'inégalité entre nombres qui reste est vraie ou fausse."
M_B5_H = ("{{if:h==1|Tu divises par un nombre négatif : le sens de l'inégalité change."
          "|Tu as changé le sens de l'inégalité : on ne le change que si on divise par un nombre négatif.}}")
M_B5_DEV = "Développe toute la parenthèse : le nombre devant multiplie aussi le second terme."
M_B5_DEN = "En multipliant par le dénominateur, multiplie tout l'autre membre, pas seulement le premier."
M_B5_SENS4 = ("Chaque fois que tu multiplies ou divises par un nombre négatif, le sens de l'inégalité"
              " change : compte-les.")
V_B50 = {'a': 5, 'b': -4, 'c': 2, 'd': 8, 's': 3}
V_B51 = {'a': 1, 'b': 3, 'c': 4, 'd': -6, 's': 0}
V_B52T0 = {'a': 3, 'b': 2, 'g': 5, 's': 0, 't': 0}
V_B52T1 = {'a': 3, 'b': 2, 'g': 5, 's': 3, 't': 1}
V_B53 = {'a': 2, 'b': 3, 'c': -1, 'd': 4, 'g': 5, 'h': 0, 's': 1}
V_B53H = {'a': 2, 'b': 1, 'c': 5, 'd': 6, 'g': 1, 'h': 1, 's': 0}
V_B54 = {'b': 1, 'd': 2, 'k': 3, 'm': 2, 's': 3, 'ha': 1, 'hc': 0}
Q_B5 = '{{eval:((d)-(b))/((a)-(c))}}'
Q_B53 = '{{eval:((g)-(a)*(c))/((a)*(b)-(d))}}'
Q_B54 = '{{eval:((c)*(d)-(b))/(a)}}'
LOT['bb5fa6ef'] = [
    (0, 0, [e(quatre(INVERSE, Q_B5), M_B5_CHG, 'Sens changé à tort',
              [s(0, V_B50, spec_iv(INVERSE, 3, '4'), M_B5_CHG, 'sens changé')]),
            e(quatre(DIRECT, '{{eval:((d)+(b))/((a)-(c))}}'), M_B5_CST, 'Signe du nombre déplacé',
              [s(0, V_B50, spec_iv(DIRECT, 3, nb(Fr(4, 3))), M_B5_CST, '(d + b)/(a − c)')]),
            e(quatre(DIRECT, '{{eval:((a)-(c))/((d)-(b))}}'), M_B5_INV, 'Quotient inversé',
              [s(0, V_B50, spec_iv(DIRECT, 3, nb(Fr(1, 4))), M_B5_INV, '(a − c)/(d − b)')],
              '|d − b| = |a − c|'),
            e(quatre(CROCHET_DIRECT, Q_B5), M_B5_CRO, 'Crochet faux',
              [s(0, V_B50, spec_iv(CROCHET_DIRECT, 3, '4'), M_B5_CRO, 'crochet')])]),
    (1, 0, [e(quatre(DIRECT, Q_B5), M_B5_GARDE, 'Sens gardé en divisant par un négatif',
              [s(1, V_B51, spec_iv(DIRECT, 0, '3'), M_B5_GARDE, 'sens gardé')]),
            e(quatre(INVERSE, '{{eval:((d)+(b))/((a)-(c))}}'), M_B5_CST, 'Signe du nombre déplacé',
              [s(1, V_B51, spec_iv(INVERSE, 0, '1'), M_B5_CST, '(d + b)/(a − c)')]),
            e(quatre(INVERSE, '{{eval:((a)-(c))/((d)-(b))}}'), M_B5_INV, 'Quotient inversé',
              [s(1, V_B51, spec_iv(INVERSE, 0, nb(Fr(1, 3))), M_B5_INV, '(a − c)/(d − b)')],
              '|d − b| = |a − c|'),
            e(quatre(CROCHET_INVERSE, Q_B5), M_B5_CRO, 'Crochet faux',
              [s(1, V_B51, spec_iv(CROCHET_INVERSE, 0, '3'), M_B5_CRO, 'crochet')])]),
    (2, 0, [e('{{if:t==0|\\mathbb{R}|\\varnothing}}', M_B5_ECH, '∅ et ℝ confondus',
              [s(2, V_B52T0, '\\mathbb{R}', M_B5_ECH, 'ℝ (t = 0)'),
               s(2, V_B52T1, '\\varnothing', M_B5_ECH, '∅ (t = 1)')])]),
    (3, 0, [e(quatre(INVERSE, Q_B53, 'sp'), M_B5_H, 'Sens de l’inégalité',
              [s(3, V_B53, spec_iv(INVERSE, 1, nb(Fr(7, 2))), M_B5_CHG, 'sens changé (h = 0)'),
               s(3, V_B53H, spec_iv(INVERSE, 2, nb(Fr(9, 4))), M_B5_GARDE, 'sens gardé (h = 1)')]),
            e(quatre(DIRECT, '{{eval:((g)-(c))/((a)*(b)-(d))}}', 'sp'), M_B5_DEV, 'Parenthèse à moitié développée',
              [s(3, V_B53, spec_iv(DIRECT, 1, '3'), M_B5_DEV, '(g − c)/u')]),
            e(quatre(CROCHET_DIRECT, Q_B53, 'sp'), M_B5_CRO, 'Crochet faux',
              [s(3, V_B53, spec_iv(CROCHET_DIRECT, 1, nb(Fr(7, 2))), M_B5_CRO, 'crochet')]),
            e(quatre(DIRECT, '{{eval:((g)+(a)*(c))/((a)*(b)-(d))}}', 'sp'), M_B5_CST, 'Signe du nombre déplacé',
              [s(3, V_B53, spec_iv(DIRECT, 1, nb(Fr(3, 2))), M_B5_CST, '(g + ac)/u')])]),
    (4, 0, [e(quatre(INVERSE, Q_B54, 'sp'), M_B5_SENS4, 'Sens de l’inégalité',
              [s(4, V_B54, spec_iv(INVERSE, 1, nb(Fr(-5, 2))), M_B5_SENS4, 'sens')]),
            e(quatre(DIRECT, '{{eval:((d)-(b))/(a)}}', 'sp'), M_B5_DEN, 'Un seul membre multiplié',
              [s(4, V_B54, spec_iv(DIRECT, 1, nb(Fr(-1, 2))), M_B5_DEN, '(d − b)/a')]),
            e(quatre(DIRECT, '{{eval:((c)*(d)+(b))/(a)}}', 'sp'), M_B5_CST, 'Signe du nombre déplacé',
              [s(4, V_B54, spec_iv(DIRECT, 1, nb(Fr(-7, 2))), M_B5_CST, '(cd + b)/a')]),
            e(quatre(CROCHET_DIRECT, Q_B54, 'sp'), M_B5_CRO, 'Crochet faux',
              [s(4, V_B54, spec_iv(CROCHET_DIRECT, 1, nb(Fr(-5, 2))), M_B5_CRO, 'crochet')])]),
]

# --- ab668c94 : mettre un problème en inéquation (case 2) ----------------------------------------
M_AB_AJ = "La prise en charge s'ajoute au prix des kilomètres : elle se retranche de la somme disponible."
M_AB_DIV = ("Pour isoler $x$, enlève d'abord la prise en charge des deux membres, puis divise tout le"
            " membre par le prix au kilomètre.")
M_AB_SUP = "Tu as arrondi du mauvais côté : la distance doit vérifier l'inéquation."
M_AB_INF = "Tu as arrondi du mauvais côté : le nombre de billets doit vérifier l'inéquation."
M_AB_SOU = "Le coût de la salle se retranche des recettes : il faut le compenser, donc l'ajouter au bénéfice voulu."
M_AB_OUB = "Tu as oublié le coût de la salle : le bénéfice, c'est les recettes moins ce coût."
V_AB0 = {'a': 3, 'f': 5, 'm': 40}
V_AB1 = {'a': 8, 'f': 100, 'm': 150}
LOT['ab668c94'] = [
    (0, 1, [e('{{eval:floor(((m)+(f))/(a))}}', M_AB_AJ, 'Prise en charge ajoutée',
              [s(0, V_AB0, ['0', '15'], M_AB_AJ, '(m + f)/a')]),
            e('{{eval:floor((m)/(a)-(f))}}', M_AB_DIV, 'Seule la somme divisée',
              [s(0, V_AB0, ['0', '8'], M_AB_DIV, 'm/a − f')]),
            e('{{eval:-floor(-((m)-(f))/(a))}}', M_AB_SUP, 'Arrondi supérieur',
              [s(0, V_AB0, ['0', '12'], M_AB_SUP, 'arrondi supérieur')], 'a divise m − f')]),
    (1, 1, [e('{{eval:floor(((m)+(f))/(a))}}', M_AB_INF, 'Arrondi inférieur',
              [s(1, V_AB1, ['0', '31'], M_AB_INF, 'arrondi inférieur')]),
            e('{{eval:-floor(-((m)-(f))/(a))}}', M_AB_SOU, 'Coût retranché',
              [s(1, V_AB1, ['0', '7'], M_AB_SOU, '(m − f)/a')]),
            e('{{eval:-floor(-(m)/(a))}}', M_AB_OUB, 'Coût de la salle oublié',
              [s(1, V_AB1, ['0', '19'], M_AB_OUB, 'm/a')])]),
]

# --- ea999fe0 : √(ab) ⩽ (a + b)/2 ----------------------------------------------------------------
M_EA_ZERO = "$(\\sqrt{a}-\\sqrt{b})^2$ n'est pas $a-b$ : le carré d'une différence a un double produit."
M_EA_UN = "Le double produit vaut deux fois le produit $\\sqrt{a}\\sqrt{b}$."
M_EA_AB = "Tu as calculé le produit $ab$ : la moyenne géométrique est sa racine carrée."
M_EA_ARI = "Tu as donné la moyenne arithmétique : la moyenne géométrique est $\\sqrt{ab}$."
M_EA_SOM = "$\\sqrt{ab}$ est le produit des racines, pas leur somme : $\\sqrt{ab}=\\sqrt{a}\\times\\sqrt{b}$."
V_EA = {'p': 2, 'q': 5}
LOT['ea999fe0'] = [
    (0, 0, [e('0', M_EA_ZERO, 'Double produit oublié', [s(0, {}, '0', M_EA_ZERO, '0')]),
            e('1', M_EA_UN, 'Double produit sans le 2', [s(0, {}, '1', M_EA_UN, '1')])]),
    (2, 0, [e('{{eval:(p)^2*(q)^2}}', M_EA_AB, 'Racine oubliée', [s(2, V_EA, '100', M_EA_AB, 'ab')]),
            e('{{eval:((p)^2+(q)^2)/2;d}}', M_EA_ARI, 'Moyenne arithmétique',
              [s(2, V_EA, '14{,}5', M_EA_ARI, '(a + b)/2')]),
            e('{{eval:(p)+(q)}}', M_EA_SOM, 'Somme des racines', [s(2, V_EA, '7', M_EA_SOM, '√a + √b')])]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


def cle(sp):
    return (sp['variationIndex'], tuple(sp['answers']), tuple(sorted(sp['variables'].items())))


def retenues(erreurs):
    """Erreurs gardées d'une case : sans collision ; toutes si GARDER_SI_CASE_VIDE et aucune sinon.
    TOUTES=1 dans l'environnement : toutes, pour mesurer les collisions."""
    if os.environ.get('TOUTES') == '1':
        return erreurs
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
