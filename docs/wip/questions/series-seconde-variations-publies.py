"""Ajoute les erreurs prévues (et leurs specs) aux 16 modèles publiés repris dans les séries du
chantier series-seconde-variations, exportés dans scripts/questions/2-series-variations-publies/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-seconde-variations-progress.md, tableau
« Erreurs prévues de 16 modèles publiés ». Seules les cases d'écriture en reçoivent (ni choix, ni
vrai/faux, ni flèche de tableau). Le juge compare la valeur : une erreur qui peut valoir la réponse
juste pour un tirage (variables et conditions du modèle publié, qui ne changent pas) est marquée
`collision` (mesurée sur les tirages, exhaustive quand l'espace est petit) et n'est PAS retenue
(`GARDER_SI_CASE_VIDE` faux : une case peut rester avec moins de trois erreurs, ou aucune).

Tableau à compléter (7f82d15a v1) : les cases viennent du bloc `variation` ; la variation reçoit
une liste `blanks` de cases vides (`expectedAnswer: ""`, comme 7c0ee046), seules les cases valeur
portent des erreurs prévues (le générateur refuse celles d'une flèche : `instance-generator.ts`,
case d'un tableau de signes).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (même variation,
mêmes réponses, mêmes variables) ; les specs « Erreur prévue : » déjà publiées restent.

Usage : python3 docs/wip/questions/series-seconde-variations-publies.py scripts/questions/2-series-variations-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
GARDER_SI_CASE_VIDE = False


def e(answer, message, label, specs, collision=None):
    """Erreur prévue, ses specs, et (si elle peut valoir la réponse) le tirage où elle le fait"""
    return {'erreur': {'answer': answer, 'message': message, 'label': label},
            'specs': specs, 'collision': collision}


# Le LaTeX des messages est réécrit à la résolution : la spec attend le message obtenu
REECRITURES = [('$f(x)=0$', '$f\\left( x \\right) = 0$'), ('$f(b)$', '$f\\left( b \\right)$'),
               ('$f(a)$', '$f\\left( a \\right)$'), ('$b-a$', '$b - a$'),
               ('$f(x+1)$', '$f\\left( x+1 \\right)$'),
               ('$f(x)$', '$f\\left( x \\right)$'), ('$n=2$', '$n = 2$')]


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


def dec(x):
    txt = f'{float(x):.2f}'.rstrip('0').rstrip('.')
    return txt.replace('.', '{,}')


def ens(*valeurs):
    return '\\{' + ';'.join(valeurs) + '\\}'


# Intervalles d'une inéquation selon son symbole (s : 0 <, 1 ⩽, 2 >, 3 ⩾)
def iv(genre, v):
    return {'Lo': f']-\\infty;{v}[', 'Lf': f']-\\infty;{v}]',
            'Ro': f']{v};+\\infty[', 'Rf': f'[{v};+\\infty['}[genre]


DIRECT = ['Lo', 'Lf', 'Ro', 'Rf']          # solutions à gauche pour < (fonction croissante)
INVERSE = ['Ro', 'Rf', 'Lo', 'Lf']         # côté opposé
CROCHET_DIRECT = ['Lf', 'Lo', 'Rf', 'Ro']  # bon côté, crochets faux
CROCHET_INVERSE = ['Rf', 'Ro', 'Lf', 'Lo']  # côté opposé, crochets faux


def quatre(genres, v, var='s'):
    a, b, c, d = (iv(g, v) for g in genres)
    return f'{{{{if:{var}==0|{a}|{{{{if:{var}==1|{b}|{{{{if:{var}==2|{c}|{d}}}}}}}}}}}}}'


# id8 → [(variation, case, [erreurs])]
LOT = {}
# id8 → {variation: nombre de cases} : variation sans `blanks` (cases portées par un bloc)
CASES_DE_BLOC = {}

# --- 9e35f8ba : lire un tableau de variations ----------------------------------------------------
M_9E_VOIS_D = "Sur cet intervalle, la flèche monte : $f$ y est croissante. Cherche la flèche qui descend."
M_9E_VOIS_C = "Sur cet intervalle, la flèche descend : $f$ y est décroissante. Cherche la flèche qui monte."
M_9E_IMG = ("Tu as écrit des valeurs de $f$ : l'intervalle se lit sur la ligne des $x$, sous les"
            " extrémités de la flèche.")
M_9E_CRO = "On demande les bornes comprises : l'intervalle est fermé, avec des crochets tournés vers l'intérieur."
M_9E_AUTRE = "Tu as lu l'image d'un autre nombre : l'image se lit sur la ligne de $f$, juste sous ce nombre."
M_9E_ABS = "Tu as recopié la valeur de $x$ : son image se lit sur la ligne de $f$, au bout de la flèche."
V_9E = {'x0': -5, 'x1': -2, 'x2': 2, 'x3': 5, 'y0': 1, 'y1': 4, 'y2': -3, 'y3': 2}
LOT['9e35f8ba'] = [
    (0, 0, [e('[{{x0}};{{x1}}]', M_9E_VOIS_D, 'Intervalle voisin (f croissante)',
              [s(0, V_9E, ['[-5;-2]', '4'], M_9E_VOIS_D, 'intervalle voisin')]),
            e('[{{y2}};{{y1}}]', M_9E_IMG, 'Intervalle écrit avec les images',
              [s(0, V_9E, ['[-3;4]', '4'], M_9E_IMG, 'images')], 'x1 = y2 = −3, x2 = y1 = 3'),
            e(']{{x1}};{{x2}}[', M_9E_CRO, 'Bornes exclues',
              [s(0, V_9E, [']-2;2[', '4'], M_9E_CRO, 'crochets')])]),
    (0, 1, [e('{{y2}}', M_9E_AUTRE, 'Image lue à l’autre bout de la flèche',
              [s(0, V_9E, ['[-2;2]', '-3'], M_9E_AUTRE, 'f(x2)')]),
            e('{{x1}}', M_9E_ABS, 'Abscisse recopiée',
              [s(0, V_9E, ['[-2;2]', '-2'], M_9E_ABS, 'x1')]),
            e('{{y0}}', M_9E_AUTRE, 'Image lue à la borne précédente',
              [s(0, V_9E, ['[-2;2]', '1'], M_9E_AUTRE, 'f(x0)')])]),
    (1, 0, [e('[{{x1}};{{x2}}]', M_9E_VOIS_C, 'Intervalle voisin (f décroissante)',
              [s(1, V_9E, ['[-2;2]', '-3'], M_9E_VOIS_C, 'intervalle voisin')]),
            e('[{{y2}};{{y3}}]', M_9E_IMG, 'Intervalle écrit avec les images',
              [s(1, V_9E, ['[-3;2]', '-3'], M_9E_IMG, 'images')]),
            e(']{{x2}};{{x3}}[', M_9E_CRO, 'Bornes exclues',
              [s(1, V_9E, [']2;5[', '-3'], M_9E_CRO, 'crochets')])]),
    (1, 1, [e('{{y3}}', M_9E_AUTRE, 'Image lue à l’autre bout de la flèche',
              [s(1, V_9E, ['[2;5]', '2'], M_9E_AUTRE, 'f(x3)')]),
            e('{{x2}}', M_9E_ABS, 'Abscisse recopiée',
              [s(1, {**V_9E, 'y3': 1}, ['[2;5]', '2'], M_9E_ABS, 'x2')]),
            e('{{y1}}', M_9E_AUTRE, 'Image lue à la borne précédente',
              [s(1, V_9E, ['[2;5]', '4'], M_9E_AUTRE, 'f(x1)')])]),
]

# --- 7f82d15a v1 : compléter le tableau de variations lu sur la courbe ---------------------------
# Cases : 1 et 2 abscisses des extremums, 3, 5, 7, 9 ordonnées, 4, 6, 8 flèches (sans erreur prévue)
M_7F_ECH_X = "Tu as échangé les deux extremums : lis de gauche à droite où la courbe change de sens."
M_7F_SIG_X = "Vérifie le signe de l'abscisse lue : à gauche de l'axe des ordonnées, elle est négative."
M_7F_ECH_Y = ("Tu as échangé les valeurs du haut et du bas : sous une flèche qui monte, la valeur de"
              " droite est la plus grande.")
M_7F_SIG_Y = "Vérifie le signe de l'ordonnée lue : sous l'axe des abscisses, elle est négative."


def tab7f(a, h, k):
    fl = ['↗', '↘', '↗'] if a > 0 else ['↘', '↗', '↘']
    return [str(h - 2), str(h + 2), str(k - 4 * a), fl[0], str(k + 4 * a), fl[1],
            str(k - 4 * a), fl[2], str(k + 4 * a)]


def r7f(i, v, a=1, h=0, k=1):
    t = tab7f(a, h, k)
    t[i] = v
    return t


V_7F = {'a': 1, 'h': 0, 'k': 1}
V_7F1 = {'a': 1, 'h': 1, 'k': 1}
CASES_DE_BLOC['7f82d15a'] = {1: 9}
LOT['7f82d15a'] = [
    (1, 0, [e('{{eval:(h)+2}}', M_7F_ECH_X, 'Abscisses des extremums échangées',
              [s(1, V_7F, r7f(0, '2'), M_7F_ECH_X, 'h + 2')]),
            e('{{eval:2-(h)}}', M_7F_SIG_X, 'Signe de l’abscisse',
              [s(1, V_7F1, r7f(0, '1', h=1), M_7F_SIG_X, '2 − h')]),
            e('{{eval:(k)+4*(a)}}', M_7F_ECH_X, 'Ordonnée au lieu de l’abscisse',
              [s(1, V_7F, r7f(0, '5'), M_7F_ECH_X, 'k + 4a')], 'a = −1, k = h + 2')]),
    (1, 1, [e('{{eval:(h)-2}}', M_7F_ECH_X, 'Abscisses des extremums échangées',
              [s(1, V_7F, r7f(1, '-2'), M_7F_ECH_X, 'h − 2')]),
            e('{{eval:-(h)-2}}', M_7F_SIG_X, 'Signe de l’abscisse',
              [s(1, V_7F1, r7f(1, '-3', h=1), M_7F_SIG_X, '−h − 2')])]),
    (1, 2, [e('{{eval:(k)+4*(a)}}', M_7F_ECH_Y, 'Valeurs du haut et du bas échangées',
              [s(1, V_7F, r7f(2, '5'), M_7F_ECH_Y, 'k + 4a')]),
            e('{{eval:4*(a)-(k)}}', M_7F_SIG_Y, 'Signe de l’ordonnée',
              [s(1, V_7F, r7f(2, '3'), M_7F_SIG_Y, '4a − k')])]),
    (1, 4, [e('{{eval:(k)-4*(a)}}', M_7F_ECH_Y, 'Valeurs du haut et du bas échangées',
              [s(1, V_7F, r7f(4, '-3'), M_7F_ECH_Y, 'k − 4a')]),
            e('{{eval:-(k)-4*(a)}}', M_7F_SIG_Y, 'Signe de l’ordonnée',
              [s(1, V_7F, r7f(4, '-5'), M_7F_SIG_Y, '−k − 4a')])]),
    (1, 6, [e('{{eval:(k)+4*(a)}}', M_7F_ECH_Y, 'Valeurs du haut et du bas échangées',
              [s(1, V_7F, r7f(6, '5'), M_7F_ECH_Y, 'k + 4a')]),
            e('{{eval:4*(a)-(k)}}', M_7F_SIG_Y, 'Signe de l’ordonnée',
              [s(1, V_7F, r7f(6, '3'), M_7F_SIG_Y, '4a − k')])]),
    (1, 8, [e('{{eval:(k)-4*(a)}}', M_7F_ECH_Y, 'Valeurs du haut et du bas échangées',
              [s(1, V_7F, r7f(8, '-3'), M_7F_ECH_Y, 'k − 4a')]),
            e('{{eval:-(k)-4*(a)}}', M_7F_SIG_Y, 'Signe de l’ordonnée',
              [s(1, V_7F, r7f(8, '-5'), M_7F_SIG_Y, '−k − 4a')])]),
]

# --- 39154ac5 : extremums lus sur une courbe (v0 parabole vers le haut, v1 vers le bas) ----------
M_39_ABS = "Tu as donné une abscisse : on demande la valeur de $f$, une ordonnée."
M_39_VAL = "Tu as donné la valeur de $f$ : on demande l'abscisse du point, lue sur l'axe horizontal."
M_39_ECH = ("Tu as échangé le maximum et le minimum : le maximum vient du point le plus haut de la"
            " courbe, le minimum du point le plus bas.")
M_39_EXT_H = ("Ce n'est pas le point le plus haut de la courbe : compare tous ses points, sommet et"
              " extrémités compris.")
M_39_EXT_B = ("Ce n'est pas le point le plus bas de la courbe : compare tous ses points, sommet et"
              " extrémités compris.")
V_39 = {'h': 1, 'k': -2}


def r39(vi, i, v, h=1, k=-2):
    t = [str(k + 8), str(h + 4), str(k), str(h)] if vi == 0 else [str(k), str(h), str(k - 8), str(h + 4)]
    t[i] = v
    return t


LOT['39154ac5'] = [
    (0, 0, [e('{{k}}', M_39_ECH, 'Maximum et minimum échangés',
              [s(0, V_39, r39(0, 0, '-2'), M_39_ECH, 'k')]),
            e('{{eval:(k)+2}}', M_39_EXT_H, 'Point de l’extrémité gauche',
              [s(0, V_39, r39(0, 0, '0'), M_39_EXT_H, 'f(h − 2)')]),
            e('{{eval:(h)+4}}', M_39_ABS, 'Abscisse donnée pour le maximum',
              [s(0, V_39, r39(0, 0, '5'), M_39_ABS, 'h + 4')], 'h = k + 4')]),
    (0, 1, [e('{{h}}', M_39_ECH, 'Abscisse du minimum',
              [s(0, V_39, r39(0, 1, '1'), M_39_ECH, 'h')]),
            e('{{eval:(h)-2}}', M_39_EXT_H, 'Abscisse de l’extrémité gauche',
              [s(0, V_39, r39(0, 1, '-1'), M_39_EXT_H, 'h − 2')]),
            e('{{eval:(k)+8}}', M_39_VAL, 'Valeur donnée pour l’abscisse',
              [s(0, V_39, r39(0, 1, '6'), M_39_VAL, 'k + 8')], 'h = k + 4')]),
    (0, 2, [e('{{eval:(k)+8}}', M_39_ECH, 'Maximum et minimum échangés',
              [s(0, V_39, r39(0, 2, '6'), M_39_ECH, 'k + 8')]),
            e('{{eval:(k)+2}}', M_39_EXT_B, 'Plus basse des extrémités',
              [s(0, V_39, r39(0, 2, '0'), M_39_EXT_B, 'f(h − 2)')]),
            e('{{h}}', M_39_ABS, 'Abscisse donnée pour le minimum',
              [s(0, V_39, r39(0, 2, '1'), M_39_ABS, 'h')], 'h = k')]),
    (0, 3, [e('{{eval:(h)+4}}', M_39_ECH, 'Abscisse du maximum',
              [s(0, V_39, r39(0, 3, '5'), M_39_ECH, 'h + 4')]),
            e('{{eval:(h)-2}}', M_39_EXT_B, 'Abscisse de l’extrémité gauche',
              [s(0, V_39, r39(0, 3, '-1'), M_39_EXT_B, 'h − 2')]),
            e('{{k}}', M_39_VAL, 'Valeur donnée pour l’abscisse',
              [s(0, V_39, r39(0, 3, '-2'), M_39_VAL, 'k')], 'h = k')]),
    (1, 0, [e('{{eval:(k)-8}}', M_39_ECH, 'Maximum et minimum échangés',
              [s(1, V_39, r39(1, 0, '-10'), M_39_ECH, 'k − 8')]),
            e('{{eval:(k)-2}}', M_39_EXT_H, 'Plus haute des extrémités',
              [s(1, V_39, r39(1, 0, '-4'), M_39_EXT_H, 'f(h − 2)')]),
            e('{{h}}', M_39_ABS, 'Abscisse donnée pour le maximum',
              [s(1, V_39, r39(1, 0, '1'), M_39_ABS, 'h')], 'h = k')]),
    (1, 1, [e('{{eval:(h)+4}}', M_39_ECH, 'Abscisse du minimum',
              [s(1, V_39, r39(1, 1, '5'), M_39_ECH, 'h + 4')]),
            e('{{eval:(h)-2}}', M_39_EXT_H, 'Abscisse de l’extrémité gauche',
              [s(1, V_39, r39(1, 1, '-1'), M_39_EXT_H, 'h − 2')]),
            e('{{k}}', M_39_VAL, 'Valeur donnée pour l’abscisse',
              [s(1, V_39, r39(1, 1, '-2'), M_39_VAL, 'k')], 'h = k')]),
    (1, 2, [e('{{k}}', M_39_ECH, 'Maximum et minimum échangés',
              [s(1, V_39, r39(1, 2, '-2'), M_39_ECH, 'k')]),
            e('{{eval:(k)-2}}', M_39_EXT_B, 'Point de l’extrémité gauche',
              [s(1, V_39, r39(1, 2, '-4'), M_39_EXT_B, 'f(h − 2)')]),
            e('{{eval:(h)+4}}', M_39_ABS, 'Abscisse donnée pour le minimum',
              [s(1, V_39, r39(1, 2, '5'), M_39_ABS, 'h + 4')])]),
    (1, 3, [e('{{h}}', M_39_ECH, 'Abscisse du maximum',
              [s(1, V_39, r39(1, 3, '1'), M_39_ECH, 'h')]),
            e('{{eval:(h)-2}}', M_39_EXT_B, 'Abscisse de l’extrémité gauche',
              [s(1, V_39, r39(1, 3, '-1'), M_39_EXT_B, 'h − 2')]),
            e('{{eval:(k)-8}}', M_39_VAL, 'Valeur donnée pour l’abscisse',
              [s(1, V_39, r39(1, 3, '-10'), M_39_VAL, 'k − 8')])]),
]

# --- e372112e : maximum et minimum sur un intervalle (tableau de variations) ---------------------
M_E3_ABS = "Tu as donné une valeur de $x$ : le maximum et le minimum se lisent sur la ligne de $f$."
M_E3_VAL = "Tu as donné la valeur de $f$ : on demande la valeur de $x$ où elle est atteinte, sur la ligne des $x$."
M_E3_ECH = "Tu as échangé le maximum et le minimum : le maximum est la plus grande valeur de la ligne de $f$."
M_E3_BORNE_M = ("Cette valeur n'est pas la plus grande : compare toutes les valeurs au bout des flèches,"
                " pas seulement celle d'une borne.")
M_E3_BORNE_m = ("Cette valeur n'est pas la plus petite : compare toutes les valeurs au bout des flèches,"
                " pas seulement celle d'une borne.")
M_E3_AUTRE_X = "C'est là qu'est atteinte une autre valeur : regarde au-dessus de quel $x$ se trouve le maximum."
M_E3_TOUT = ("C'est le maximum sur tout l'intervalle de définition : on ne regarde que la partie"
             " demandée, où $f$ est croissante.")
M_E3_HORS = ("Ce nombre n'est pas dans l'intervalle demandé : le maximum sur cette partie est atteint"
             " en l'une de ses valeurs de $x$.")
M_E3_MIN = "C'est la plus petite valeur sur cette partie : $f$ y est croissante, son maximum est au bout de la flèche."
M_E3_BORNE_G = "C'est l'autre borne : $f$ est croissante sur cette partie, son maximum est atteint à droite."
V_E3 = {'x0': -5, 'x1': -2, 'x2': 2, 'x3': 5, 'y0': 1, 'y1': 4, 'y2': -3, 'y3': 2}


def re3(vi, i, v):
    t = ['4', '-2', '-3'] if vi == 0 else ['2', '5']
    t[i] = v
    return t


LOT['e372112e'] = [
    (0, 0, [e('{{x1}}', M_E3_ABS, 'Abscisse au lieu de la valeur',
              [s(0, V_E3, re3(0, 0, '-2'), M_E3_ABS, 'x1')]),
            e('{{y3}}', M_E3_BORNE_M, 'Valeur à la borne droite',
              [s(0, V_E3, re3(0, 0, '2'), M_E3_BORNE_M, 'y3')]),
            e('{{y2}}', M_E3_ECH, 'Minimum donné pour le maximum',
              [s(0, V_E3, re3(0, 0, '-3'), M_E3_ECH, 'y2')])]),
    (0, 1, [e('{{y1}}', M_E3_VAL, 'Valeur au lieu de l’abscisse',
              [s(0, V_E3, re3(0, 1, '4'), M_E3_VAL, 'y1')]),
            e('{{x3}}', M_E3_AUTRE_X, 'Abscisse de l’autre sommet haut',
              [s(0, V_E3, re3(0, 1, '5'), M_E3_AUTRE_X, 'x3')]),
            e('{{x2}}', M_E3_AUTRE_X, 'Abscisse du minimum',
              [s(0, V_E3, re3(0, 1, '2'), M_E3_AUTRE_X, 'x2')])]),
    (0, 2, [e('{{y0}}', M_E3_BORNE_m, 'Valeur à la borne gauche',
              [s(0, V_E3, re3(0, 2, '1'), M_E3_BORNE_m, 'y0')]),
            e('{{x2}}', M_E3_ABS, 'Abscisse au lieu de la valeur',
              [s(0, V_E3, re3(0, 2, '2'), M_E3_ABS, 'x2')]),
            e('{{y1}}', M_E3_ECH, 'Maximum donné pour le minimum',
              [s(0, V_E3, re3(0, 2, '4'), M_E3_ECH, 'y1')])]),
    (1, 0, [e('{{y1}}', M_E3_TOUT, 'Maximum sur tout l’intervalle',
              [s(1, V_E3, re3(1, 0, '4'), M_E3_TOUT, 'y1')]),
            e('{{x3}}', M_E3_ABS, 'Abscisse au lieu de la valeur',
              [s(1, V_E3, re3(1, 0, '5'), M_E3_ABS, 'x3')]),
            e('{{y2}}', M_E3_MIN, 'Valeur à l’autre borne',
              [s(1, V_E3, re3(1, 0, '-3'), M_E3_MIN, 'y2')])]),
    (1, 1, [e('{{x1}}', M_E3_HORS, 'Sommet hors de l’intervalle',
              [s(1, V_E3, re3(1, 1, '-2'), M_E3_HORS, 'x1')]),
            e('{{y3}}', M_E3_VAL, 'Valeur au lieu de l’abscisse',
              [s(1, V_E3, re3(1, 1, '2'), M_E3_VAL, 'y3')]),
            e('{{x2}}', M_E3_BORNE_G, 'Autre borne',
              [s(1, {**V_E3, 'y3': 1}, ['1', '2'], M_E3_BORNE_G, 'x2')])]),
]

# --- c64028b0 : lire l'ordonnée à l'origine ------------------------------------------------------
M_C6_ABS = ("Tu as lu où la droite coupe l'axe des abscisses : l'ordonnée à l'origine se lit où elle"
            " coupe l'axe des ordonnées.")
M_C6_OPP = "Vérifie le signe : regarde si la droite coupe l'axe des ordonnées au-dessus ou au-dessous de l'origine."
M_C6_UN = "Tu as lu l'ordonnée du point d'abscisse $1$ : l'ordonnée à l'origine est celle du point d'abscisse $0$."
M_C6_COEF = ("Tu as donné le coefficient directeur : l'ordonnée à l'origine est l'ordonnée du point où"
             " la droite coupe l'axe des ordonnées.")
LOT['c64028b0'] = [
    (0, 0, [e('{{eval:-(p)/(m)}}', M_C6_ABS, 'Abscisse à l’origine',
              [s(0, {'m': 2, 'p': 3}, nb(Fr(-3, 2)), M_C6_ABS, '−p/m')]),
            e('{{eval:-(p)}}', M_C6_OPP, 'Opposé',
              [s(0, {'m': 2, 'p': 3}, '-3', M_C6_OPP, '−p')]),
            e('{{eval:(m)+(p)}}', M_C6_UN, 'Ordonnée du point d’abscisse 1',
              [s(0, {'m': 2, 'p': 3}, '5', M_C6_UN, 'm + p')]),
            e('{{m}}', M_C6_COEF, 'Coefficient directeur',
              [s(0, {'m': 2, 'p': -3}, '2', M_C6_COEF, 'm')], 'p = m')]),
    (1, 0, [e('{{eval:-(p)/(m)}}', M_C6_ABS, 'Abscisse à l’origine',
              [s(1, {'m': -2, 'p': 3}, nb(Fr(3, 2)), M_C6_ABS, '−p/m')], 'm = −1'),
            e('{{eval:-(p)}}', M_C6_OPP, 'Opposé',
              [s(1, {'m': -2, 'p': 3}, '-3', M_C6_OPP, '−p')]),
            e('{{eval:(m)+(p)}}', M_C6_UN, 'Ordonnée du point d’abscisse 1',
              [s(1, {'m': -2, 'p': 3}, '1', M_C6_UN, 'm + p')]),
            e('{{m}}', M_C6_COEF, 'Coefficient directeur',
              [s(1, {'m': -2, 'p': 3}, '-2', M_C6_COEF, 'm')], 'p = m')]),
    (2, 0, [e('{{m}}', M_C6_COEF, 'Coefficient directeur',
              [s(2, {'m': 2, 'p': 0}, '2', M_C6_COEF, 'm')]),
            e('{{eval:-(p)/(m)}}', M_C6_ABS, 'Abscisse à l’origine',
              [s(2, {'m': 2, 'p': 0}, '0', M_C6_ABS, '−p/m')], 'p = 0 : toujours'),
            e('{{eval:-(p)}}', M_C6_OPP, 'Opposé',
              [s(2, {'m': 2, 'p': 0}, '0', M_C6_OPP, '−p')], 'p = 0 : toujours')]),
]

# --- 0d0e88f5 : lire un coefficient directeur entier ---------------------------------------------
M_0D_OPP = ("Vérifie le signe : une droite qui monte a un coefficient directeur positif, une droite"
            " qui descend un coefficient négatif.")
M_0D_INV = ("Tu as inversé le quotient : le coefficient directeur est l'écart vertical divisé par"
            " l'écart horizontal.")
M_0D_ORD = ("Tu as donné l'ordonnée à l'origine : le coefficient directeur est l'écart vertical quand"
            " on avance de $1$ horizontalement.")
LOT['0d0e88f5'] = [
    (0, 0, [e('{{eval:-(m)}}', M_0D_OPP, 'Opposé', [s(0, {'m': 2, 'p': 1}, '-2', M_0D_OPP, '−m')]),
            e('{{eval:1/(m)}}', M_0D_INV, 'Inverse',
              [s(0, {'m': 2, 'p': 1}, nb(Fr(1, 2)), M_0D_INV, '1/m')], 'm = 1'),
            e('{{p}}', M_0D_ORD, 'Ordonnée à l’origine',
              [s(0, {'m': 2, 'p': 1}, '1', M_0D_ORD, 'p')], 'p = m')]),
    (1, 0, [e('{{eval:-(m)}}', M_0D_OPP, 'Opposé', [s(1, {'m': -2, 'p': 1}, '2', M_0D_OPP, '−m')]),
            e('{{eval:1/(m)}}', M_0D_INV, 'Inverse',
              [s(1, {'m': -2, 'p': 1}, nb(Fr(-1, 2)), M_0D_INV, '1/m')], 'm = −1'),
            e('{{p}}', M_0D_ORD, 'Ordonnée à l’origine',
              [s(1, {'m': -2, 'p': 1}, '1', M_0D_ORD, 'p')], 'p = m')]),
]

# --- b9771108 : lire un coefficient directeur fractionnaire --------------------------------------
M_B9_INV = M_0D_INV
M_B9_OPP = M_0D_OPP
M_B9_NUM = "Tu as donné l'écart vertical seulement : divise-le par l'écart horizontal correspondant."
LOT['b9771108'] = [
    (0, 0, [e('{{eval:(q)/(n)}}', M_B9_INV, 'Quotient inversé',
              [s(0, {'n': 2, 'q': 3, 'p': 1}, nb(Fr(3, 2)), M_B9_INV, 'q/n')]),
            e('{{eval:-(n)/(q)}}', M_B9_OPP, 'Opposé',
              [s(0, {'n': 2, 'q': 3, 'p': 1}, nb(Fr(-2, 3)), M_B9_OPP, '−n/q')]),
            e('{{n}}', M_B9_NUM, 'Numérateur seul',
              [s(0, {'n': 2, 'q': 3, 'p': 1}, '2', M_B9_NUM, 'n')])]),
    (1, 0, [e('{{eval:(q)/(n)}}', M_B9_INV, 'Quotient inversé',
              [s(1, {'n': -2, 'q': 3, 'p': 1}, nb(Fr(-3, 2)), M_B9_INV, 'q/n')]),
            e('{{eval:-(n)/(q)}}', M_B9_OPP, 'Opposé',
              [s(1, {'n': -2, 'q': 3, 'p': 1}, nb(Fr(2, 3)), M_B9_OPP, '−n/q')]),
            e('{{n}}', M_B9_NUM, 'Numérateur seul',
              [s(1, {'n': -2, 'q': 3, 'p': 1}, '-2', M_B9_NUM, 'n')])]),
]

# --- 6670b161 : fonction affine, case « x = ? » --------------------------------------------------
M_66_SIG0 = ("En faisant passer le nombre de l'autre côté, change son signe : remplace $x$ par ta"
             " valeur pour vérifier.")
M_66_SIG1 = "Vérifie le signe : lis l'abscisse du point où la droite coupe l'axe des abscisses."
M_66_ZERO = "Tu as donné la valeur de $f(x)$ : on demande la valeur de $x$ pour laquelle $f(x)=0$."
M_66_INV = "Tu as inversé la division : c'est le nombre seul qu'on divise par le coefficient de $x$."
M_66_P = "Pour isoler $x$, il faut aussi diviser par le coefficient de $x$."
V_660 = {'m': 2, 'p': -6, 'r': 3}
V_661 = {'m': -2, 'p': 4, 'r': 2}
LOT['6670b161'] = [
    (0, 1, [e('{{eval:(p)/(m)}}', M_66_SIG0, 'Signe changé',
              [s(0, V_660, ['0', '-3', '1'], M_66_SIG0, 'p/m')]),
            e('0', M_66_ZERO, 'Valeur de f(x) au lieu de x',
              [s(0, V_660, ['0', '0', '1'], M_66_ZERO, '0')]),
            e('{{eval:-(m)/(p)}}', M_66_INV, 'Quotient inversé',
              [s(0, V_660, ['0', nb(Fr(1, 3)), '1'], M_66_INV, '−m/p')], 'r = ±1'),
            e('{{eval:-(p)}}', M_66_P, 'Division oubliée',
              [s(0, V_660, ['0', '6', '1'], M_66_P, '−p')], 'm = 1')]),
    (1, 1, [e('{{eval:(p)/(m)}}', M_66_SIG1, 'Signe changé',
              [s(1, V_661, ['1', '-2', '1'], M_66_SIG1, 'p/m')]),
            e('0', M_66_ZERO, 'Valeur de f(x) au lieu de x',
              [s(1, V_661, ['1', '0', '1'], M_66_ZERO, '0')]),
            e('{{eval:-(m)/(p)}}', M_66_INV, 'Quotient inversé',
              [s(1, V_661, ['1', nb(Fr(1, 2)), '1'], M_66_INV, '−m/p')], 'r = ±1'),
            e('{{eval:-(p)}}', M_66_P, 'Division oubliée',
              [s(1, V_661, ['1', '-4', '1'], M_66_P, '−p')], 'm = 1')]),
]

# --- 6fc38e87 v0 : f(b) − f(a) = m(?) ------------------------------------------------------------
M_6F_ORD = "L'ordre compte : on calcule $f(b)$ moins $f(a)$, donc le facteur est $b$ moins $a$."
M_6F_SIG = "Le signe $-$ devant la deuxième parenthèse change le signe de tous ses termes, le terme en $a$ compris."
M_6F_FAC = "Le facteur ${{m}}$ est déjà écrit devant la parenthèse : ne le répète pas dedans."
M_6F_P = "Les deux nombres ${{p}}$ s'éliminent dans la différence : il ne reste que les termes en $a$ et en $b$."
V_6F = {'m': 3, 'p': 2}
LOT['6fc38e87'] = [
    (0, 0, [e('a-b', M_6F_ORD, 'a − b', [s(0, V_6F, 'a-b', M_6F_ORD, 'a − b')]),
            e('b+a', M_6F_SIG, 'b + a', [s(0, V_6F, 'b+a', M_6F_SIG, 'b + a')]),
            e('{{m}}b-{{m}}a', M_6F_FAC, 'Facteur répété dans la parenthèse',
              [s(0, V_6F, '3b-3a', M_6F_FAC.replace('{{m}}', '3'), 'mb − ma')]),
            e('b-a+{{p}}', M_6F_P, 'Terme constant gardé',
              [s(0, V_6F, 'b-a+2', M_6F_P.replace('{{p}}', '2'), 'b − a + p')])]),
]

# --- 75fe996a : f(x) = k sur une image fixe (v0 : −3x, v1 : 3x + 2, v2 : −2x) -------------------
M_75_K = ("Tu as recopié le nombre ${{a}}$ : c'est l'image. On cherche l'abscisse du point de la"
          " droite qui a pour ordonnée ${{a}}$.")
M_75_OPP = "Vérifie le signe de l'abscisse lue : à gauche de l'axe des ordonnées, elle est négative."
M_75_IMG = ("Tu as placé ${{a}}$ sur l'axe des abscisses et lu son image : on cherche au contraire"
            " l'abscisse du point d'ordonnée ${{a}}$.")
M_75_ORD = ("Tu as lu où la droite coupe l'axe des ordonnées : on cherche le point de la droite qui a"
            " pour ordonnée ${{a}}$.")
LOT['75fe996a'] = [
    (0, 0, [e('{{a}}', M_75_K, 'Image recopiée', [s(0, {'a': -3}, '-3', M_75_K.replace('{{a}}', '-3'), 'k')]),
            e('-1', M_75_OPP, 'Opposé', [s(0, {'a': -3}, '-1', M_75_OPP, '−1')])]),
    (1, 0, [e('1', M_75_OPP, 'Opposé', [s(1, {'a': -1}, '1', M_75_OPP, '1')]),
            e('2', M_75_ORD, 'Ordonnée à l’origine',
              [s(1, {'a': -1}, '2', M_75_ORD.replace('{{a}}', '-1'), '2')]),
            e('{{a}}', M_75_K, 'Image recopiée',
              [s(1, {'a': -1}, '-1', M_75_K.replace('{{a}}', '-1'), 'k')], 'k = −1 = solution')]),
    (2, 0, [e('{{a}}', M_75_K, 'Image recopiée', [s(2, {'a': 2}, '2', M_75_K.replace('{{a}}', '2'), 'k')]),
            e('1', M_75_OPP, 'Opposé', [s(2, {'a': 2}, '1', M_75_OPP, '1')]),
            e('-4', M_75_IMG, 'Image de k (mauvais axe)',
              [s(2, {'a': 2}, '-4', M_75_IMG.replace('{{a}}', '2'), 'f(2)')])]),
]

# --- d49de3f3 : f(x) = k, fonction affine ---------------------------------------------------------
M_D4_SIG = ("En faisant passer le terme constant de l'autre côté, change son signe : remplace $x$ par"
            " ta valeur pour vérifier.")
M_D4_MUL = "Le coefficient multiplie $x$ : pour isoler $x$, divise par lui, ne multiplie pas."
M_D4_ORD = ("Tu as divisé avant de soustraire : enlève d'abord le terme constant des deux membres,"
            " puis divise tout le second membre par le coefficient de $x$.")
V_D40 = {'m': 3, 'p': -2, 'r': 4, 'k': 10}
V_D41 = {'m': 3, 'p': 2, 'k': 7}
V_D42 = {'m': 2, 'p': 3, 'k': 8}
LOT['d49de3f3'] = [
    (0, 0, [e('\\{ {{eval:((k)+(p))/(m)}} \\}', M_D4_SIG, 'Signe du terme constant',
              [s(0, V_D40, ens(nb(Fr(8, 3))), M_D4_SIG, '(k + p)/m')]),
            e('\\{ {{eval:((k)-(p))*(m)}} \\}', M_D4_MUL, 'Multiplié au lieu de divisé',
              [s(0, V_D40, ens('36'), M_D4_MUL, '(k − p)m')]),
            e('\\{ {{eval:(k)/(m)-(p)}} \\}', M_D4_ORD, 'Divisé avant de soustraire',
              [s(0, V_D40, ens(nb(Fr(16, 3))), M_D4_ORD, 'k/m − p')])]),
    (1, 0, [e('\\{ {{eval:((k)+(p))/(m)}} \\}', M_D4_SIG, 'Signe du terme constant',
              [s(1, V_D41, ens('3'), M_D4_SIG, '(k + p)/m')]),
            e('\\{ {{eval:((k)-(p))*(m)}} \\}', M_D4_MUL, 'Multiplié au lieu de divisé',
              [s(1, V_D41, ens('15'), M_D4_MUL, '(k − p)m')]),
            e('\\{ {{eval:(k)/(m)-(p)}} \\}', M_D4_ORD, 'Divisé avant de soustraire',
              [s(1, V_D41, ens(nb(Fr(1, 3))), M_D4_ORD, 'k/m − p')])]),
    (2, 0, [e('{{eval:((k)+(p))/(m)}}', M_D4_SIG, 'Signe du terme constant',
              [s(2, V_D42, nb(Fr(11, 2)), M_D4_SIG, '(k + p)/m')]),
            e('{{eval:((k)-(p))*(m)}}', M_D4_MUL, 'Multiplié au lieu de divisé',
              [s(2, V_D42, '10', M_D4_MUL, '(k − p)m')]),
            e('{{eval:(k)/(m)-(p)}}', M_D4_ORD, 'Divisé avant de soustraire',
              [s(2, V_D42, '1', M_D4_ORD, 'k/m − p')])]),
]

# --- a55ad3b4 : résoudre graphiquement f(x) < k ---------------------------------------------------
M_A5_SENS = ("Regarde le sens : les solutions sont les abscisses des points de la droite situés"
             " {{if:s<2|au-dessous|au-dessus}} de la hauteur ${{k}}$.")
M_A5_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
M_A5_K = ("Tu as écrit l'intervalle avec ${{k}}$, une ordonnée : la borne est l'abscisse du point de"
          " la droite qui a pour ordonnée ${{k}}$.")
V_A50 = {'k': 1, 'm': 2, 'p': -1, 's': 0, 'z': 1}
V_A51 = {'k': -3, 'm': -2, 'p': 1, 's': 3, 'z': 2}
LOT['a55ad3b4'] = [
    (0, 0, [e(quatre(INVERSE, '{{z}}'), M_A5_SENS, 'Sens inversé',
              [s(0, V_A50, iv('Ro', '1'), M_A5_SENS.replace('{{if:s<2|au-dessous|au-dessus}}', 'au-dessous')
                 .replace('{{k}}', '1'), 'sens')]),
            e(quatre(CROCHET_DIRECT, '{{z}}'), M_A5_CRO, 'Crochet',
              [s(0, V_A50, iv('Lf', '1'), M_A5_CRO, 'crochet')]),
            e(quatre(DIRECT, '{{k}}'), M_A5_K, 'Ordonnée au lieu de l’antécédent',
              [s(0, {**V_A50, 'p': 1, 'k': 3}, iv('Lo', '3'), M_A5_K.replace('{{k}}', '3'), 'k')],
              'm = 1, p = 0')]),
    (1, 0, [e(quatre(DIRECT, '{{z}}'), M_A5_SENS, 'Sens inversé',
              [s(1, V_A51, iv('Rf', '2'), M_A5_SENS.replace('{{if:s<2|au-dessous|au-dessus}}', 'au-dessus')
                 .replace('{{k}}', '-3'), 'sens')]),
            e(quatre(CROCHET_INVERSE, '{{z}}'), M_A5_CRO, 'Crochet',
              [s(1, V_A51, iv('Lo', '2'), M_A5_CRO, 'crochet')]),
            e(quatre(INVERSE, '{{k}}'), M_A5_K, 'Ordonnée au lieu de l’antécédent',
              [s(1, V_A51, iv('Lf', '-3'), M_A5_K.replace('{{k}}', '-3'), 'k')], 'm = −1, p = 2z')]),
]

# --- aeaff491 : f(x) < k, fonction affine ---------------------------------------------------------
M_AE_CHG = "Tu as changé le sens de l'inégalité : on ne le change que si on divise par un nombre négatif."
M_AE_GARDE = "Tu divises par un nombre négatif : le sens de l'inégalité change."
M_AE_SIG = "Le nombre qui change de membre change de signe : vérifie la borne."
M_AE_CRO = "Regarde si l'inégalité est stricte ou large : la borne est-elle solution ?"
V_AE0 = {'k': 1, 'm': 2, 'p': -5, 'r': 3, 's': 0}
V_AE1 = {'k': 1, 'm': -2, 'p': 7, 'r': 3, 's': 3}
LOT['aeaff491'] = [
    (0, 0, [e(quatre(INVERSE, '{{r}}'), M_AE_CHG, 'Sens changé à tort',
              [s(0, V_AE0, iv('Ro', '3'), M_AE_CHG, 'sens changé')]),
            e(quatre(DIRECT, '{{eval:((k)+(p))/(m)}}'), M_AE_SIG, 'Signe du nombre déplacé',
              [s(0, V_AE0, iv('Lo', '-2'), M_AE_SIG, '(k + p)/m')]),
            e(quatre(CROCHET_DIRECT, '{{r}}'), M_AE_CRO, 'Crochet',
              [s(0, V_AE0, iv('Lf', '3'), M_AE_CRO, 'crochet')])]),
    (1, 0, [e(quatre(DIRECT, '{{r}}'), M_AE_GARDE, 'Sens gardé en divisant par un négatif',
              [s(1, V_AE1, iv('Rf', '3'), M_AE_GARDE, 'sens gardé')]),
            e(quatre(INVERSE, '{{eval:((k)+(p))/(m)}}'), M_AE_SIG, 'Signe du nombre déplacé',
              [s(1, V_AE1, iv('Lf', '-4'), M_AE_SIG, '(k + p)/m')]),
            e(quatre(CROCHET_INVERSE, '{{r}}'), M_AE_CRO, 'Crochet',
              [s(1, V_AE1, iv('Lo', '3'), M_AE_CRO, 'crochet')])]),
]

# --- d01cf16b v0 : maximum(0, 1) -----------------------------------------------------------------
M_D0_VAL = "Tu as donné la valeur de $f$ : la fonction `maximum` renvoie $x$, une abscisse."
M_D0_PLUS = "Un pas de trop : la boucle s'arrête dès que $f$ cesse d'augmenter, et $x$ n'avance plus."
M_D0_MOINS = "Un pas de moins : tant que $f$ augmente encore, $x$ avance d'un pas."
M_D0_EXACT = ("Le programme avance de $1$ en $1$ à partir de $0$ : il renvoie un nombre entier, pas"
              " l'abscisse exacte du maximum.")
V_D0 = {'q': 4, 'u': 6, 's': '23/5', 'r': 2}
LOT['d01cf16b'] = [
    (0, 0, [e('{{eval:-(r)^2+(s)*(r);d}}', M_D0_VAL, 'Valeur du maximum au lieu de l’abscisse',
              [s(0, V_D0, dec(Fr(26, 5)), M_D0_VAL, 'f(r)')]),
            e('{{eval:(r)+1}}', M_D0_PLUS, 'Un pas de trop', [s(0, V_D0, '3', M_D0_PLUS, 'r + 1')]),
            e('{{eval:(r)-1}}', M_D0_MOINS, 'Un pas de moins', [s(0, V_D0, '1', M_D0_MOINS, 'r − 1')]),
            e('{{eval:(s)/2;d}}', M_D0_EXACT, 'Abscisse exacte',
              [s(0, V_D0, dec(Fr(23, 10)), M_D0_EXACT, 's/2')])]),
]

# --- f34d0f5f v0 : longueur(a, b, 2) -------------------------------------------------------------
M_F3_H = ("Tu as donné $b-a$, la longueur horizontale : chaque segment monte ou descend aussi, sa"
          " longueur vient du théorème de Pythagore.")
M_F3_UN = "La boucle fait deux tours ($n=2$) : il y a deux segments, et leurs longueurs s'additionnent."
M_F3_RAC = ("Tu as oublié la racine carrée : chaque segment mesure la racine de la somme des carrés"
            " de ses écarts horizontal et vertical.")
V_F3 = {'L': 5, 'a': -2, 'b': 4, 'c': 1, 'h': 3, 'j': 1, 'w': 4, 'z': 2}
LOT['f34d0f5f'] = [
    (0, 0, [e('{{eval:2*(h)}}', M_F3_H, 'Longueur horizontale b − a', [s(0, V_F3, '6', M_F3_H, '2h')]),
            e('{{L}}', M_F3_UN, 'Un seul segment', [s(0, V_F3, '5', M_F3_UN, 'L')]),
            e('{{eval:2*(L)^2}}', M_F3_RAC, 'Somme sans la racine', [s(0, V_F3, '50', M_F3_RAC, '2L²')])]),
]

# --- 3cacefc5 v0 : while s < A -------------------------------------------------------------------
M_3C_MOINS = "Un tour de moins : la boucle tourne tant que $s$ est strictement inférieur au seuil."
M_3C_PLUS = "Un tour de trop : la boucle s'arrête dès que $s$ atteint ou dépasse le seuil."
M_3C_S = "Tu as donné la valeur de $s$ : on demande $n$, le nombre de tours."
M_3C_STROP = "Un terme de trop : la boucle s'arrête dès que $s$ atteint ou dépasse le seuil, sans ajouter le terme suivant."
M_3C_SMOINS = "Il manque le dernier terme : au dernier tour, $n$ augmente puis est ajouté à $s$."
M_3C_N = "Tu as donné $n$ : on demande la valeur de $s$, la somme $1+2+\\cdots+n$."
M_3C_A = "Tu as donné le seuil : $s$ est une somme $1+2+\\cdots+n$, qui peut dépasser le seuil."
V_3C = {'A': 20, 'N': 6, 'S': 21, 'Sp': 15}
LOT['3cacefc5'] = [
    (0, 0, [e('{{eval:(N)-1}}', M_3C_MOINS, 'Un tour de moins', [s(0, V_3C, ['5', '21'], M_3C_MOINS, 'N − 1')]),
            e('{{eval:(N)+1}}', M_3C_PLUS, 'Un tour de trop', [s(0, V_3C, ['7', '21'], M_3C_PLUS, 'N + 1')]),
            e('{{S}}', M_3C_S, 'Valeur de s au lieu de n', [s(0, V_3C, ['21', '21'], M_3C_S, 'S')])]),
    (0, 1, [e('{{eval:(S)+(N)+1}}', M_3C_STROP, 'Un terme de trop',
              [s(0, V_3C, ['6', '28'], M_3C_STROP, 'S + N + 1')]),
            e('{{Sp}}', M_3C_SMOINS, 'Un terme de moins', [s(0, V_3C, ['6', '15'], M_3C_SMOINS, 'S − N')]),
            e('{{N}}', M_3C_N, 'Valeur de n au lieu de s', [s(0, V_3C, ['6', '6'], M_3C_N, 'N')]),
            e('{{A}}', M_3C_A, 'Seuil donné pour s',
              [s(0, V_3C, ['6', '20'], M_3C_A, 'A')], 'A triangulaire (10, 15, 21, 28, 36)')]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


def cle(sp):
    return (sp['variationIndex'], tuple(sp['answers']), tuple(sorted(sp['variables'].items())))


def retenues(erreurs):
    """Erreurs gardées d'une case : sans collision. TOUTES=1 : toutes, pour mesurer les collisions."""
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
    couverts = {cle(sp) for sp in nouvelles}
    # Une ancienne spec « incorrect » de même réponse ET mêmes variables est remplacée (les
    # siennes d'un passage précédent comprises) ; les specs « Erreur prévue : » déjà publiées
    # (3cacefc5 v1) restent
    specs = [sp for sp in m.get('testSpecs', [])
             if not (sp['expected']['status'] == 'incorrect' and cle(sp) in couverts)]
    for vi, n in CASES_DE_BLOC.get(id8, {}).items():
        variation = m['variations'][vi]
        if 'blanks' not in variation:
            variation['blanks'] = [{'expectedAnswer': ''} for _ in range(n)]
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
