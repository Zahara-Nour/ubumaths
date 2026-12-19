"""Ajoute les erreurs prévues aux 22 modèles publiés repris dans les séries du chapitre « Organiser son temps :
horaires et durées » (6e).

Chantier series-6e-durees, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0 validée
par David le 2026-12-15. Source : l'instantané de prod `scripts/questions/6e-series-durees-publies/` (export du
2026-12-15) ; sortie : `scripts/questions/6e-series-durees-erreurs/`, lot `durees-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases sans erreur prévue et les `testSpecs` (une spec `incorrect` par
branche d'erreur, avec son message). Rien d'autre.

Une erreur d'une case est une chaîne de branches (condition, valeur, message) : la première branche dont la
condition vaut donne la valeur et le message (`{{if}}` imbriqués). La dernière branche d'une erreur est sans
condition : pour la première erreur d'une case, c'est une vraie erreur ; pour les suivantes, c'est souvent la
première erreur reprise (doublon sans effet : même valeur, même message). `verifier()` le contrôle sur tous les
tirages : aucune erreur n'égale la réponse, une valeur répétée porte le même message, aucune valeur négative.

Usage : python3 docs/wip/questions/series-6e-durees-erreurs.py
"""
import copy
import json
import math
import os
from fractions import Fraction as F
from itertools import product

SOURCE = 'scripts/questions/6e-series-durees-publies'
SORTIE = 'scripts/questions/6e-series-durees-erreurs'

# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

CENT = 'Une heure fait $60$ min, pas $100$.'
CENT_S = 'Une minute fait $60$ s, pas $100$.'
FOIS_100 = 'Les durées se comptent par $60$, pas par $100$ : une heure, c\'est $60$ min.'
FOIS_100_S = 'Les durées se comptent par $60$, pas par $100$ : une minute, c\'est $60$ s.'
RECOPIE_H = 'Tu as recopié le nombre d\'heures : convertis-le en minutes.'
RECOPIE_MIN = 'Tu as recopié le nombre de minutes : convertis-le en secondes.'
FOIS_10 = 'Une heure, c\'est $60$ min : multiplie par $60$.'
FOIS_10_S = 'Une minute, c\'est $60$ s : multiplie par $60$.'
DIV_100 = 'Pour passer des minutes aux heures, on divise par $60$, pas par $100$.'
DIV_100_S = 'Pour passer des secondes aux minutes, on divise par $60$, pas par $100$.'
RECOPIE_MIN_H = 'Tu as recopié le nombre de minutes : cherche combien d\'heures il contient.'
RECOPIE_S_MIN = 'Tu as recopié le nombre de secondes : cherche combien de minutes il contient.'
FOIS_60 = 'Tu as multiplié : on passe à une unité plus grande, le nombre doit devenir plus petit. Divise par $60$.'
H_PLUS_MIN = 'Tu as ajouté les heures et les minutes sans convertir les heures : une heure, c\'est $60$ min.'
H_SEULES = 'Tu n\'as converti que les heures : ajoute aussi les minutes.'
RESTE_HEURE = 'Il reste plus de $60$ min : il y a encore une heure dedans.'
RESTE_MIN = 'Il reste plus de $60$ s : il y a encore une minute dedans.'
RECOPIE_N = 'Tu as recopié les minutes : il y a des heures dedans.'
RECOPIE_T = 'Tu as recopié les secondes : il y a des minutes dedans.'
CHIFFRES = 'Les chiffres après la virgule ne sont pas des minutes : multiplie la partie décimale par $60$.'
DEC_100 = 'Une heure fait $60$ min, pas $100$ : multiplie la partie décimale par $60$.'
H_SANS_DEC = 'Tu as oublié la partie décimale : elle fait aussi des minutes.'
SIECLE_10 = 'Un siècle, c\'est cent ans.'
MILL_100 = 'Un millénaire, c\'est mille ans, soit dix siècles.'
RECOPIE_K = 'Tu as recopié le nombre : change d\'unité.'
BISS_365 = 'Une année bissextile a un jour de plus : le 29 février.'
NON_BISS_366 = 'Une année non bissextile n\'a pas de 29 février.'
JOURS_360 = 'Une année compte plus de $360$ jours : $365$, ou $366$ si elle est bissextile.'
JOURS_364 = 'Compte les jours mois par mois : une année compte $365$ jours, ou $366$.'
DEUX_BISS = 'Les deux années ne sont pas bissextiles : deux années bissextiles ne se suivent jamais.'
UNE_ANNEE = 'Il y a deux années : ajoute les jours des deux.'
DEUX_700 = 'Une année compte $365$ jours, pas $350$.'
RETENUE_OUBLIEE = 'Plus de $60$ min : n\'oublie pas l\'heure de retenue.'
RETENUE_INVENTEE = 'Les minutes ne dépassent pas $60$ : il n\'y a pas d\'heure de retenue.'
NON_CONV = 'Plus de $60$ min : $60$ min font $1$ h, garde le reste en minutes.'
SOUSTRAIT = 'Tu as soustrait les minutes : on ajoute les deux durées.'
MIN_PAS_H = 'Ce sont des minutes, pas des heures.'
CENT_DUREE = 'Tu as calculé comme si une heure faisait $100$ min : compte par bonds jusqu\'à l\'heure pile.'
FIN_RECOPIEE = 'Tu as recopié l\'heure de fin : la durée, c\'est l\'heure de fin moins l\'heure de début.'
ENVERS_DUREE = ('Tu as soustrait les minutes à l\'envers : compte jusqu\'à l\'heure pile, puis ajoute les'
                ' minutes de la fin.')
UNE_SEANCE = 'Tu n\'as compté qu\'une séance : multiplie par le nombre de séances.'
ARRET = 'Tu as oublié l\'arrêt : il allonge le trajet.'
PUBS = 'Tu as oublié les publicités : le film commence après elles.'
HEURE_SUIVANTE = ('La petite aiguille n\'a pas encore atteint le chiffre suivant : lis le chiffre qu\'elle vient'
                  ' de dépasser.')
CHIFFRE_LU = 'Tu as lu le chiffre montré par l\'aiguille : compte les minutes, $5$ par chiffre.'
CHIFFRE_LU_S = 'Tu as lu le chiffre montré par l\'aiguille : compte les secondes, $5$ par chiffre.'
CONFONDUES = ('Tu as confondu la grande aiguille et la trotteuse : la grande donne les minutes, la trotteuse les'
              ' secondes.')
MATIN = 'C\'est l\'après-midi : ajoute $12$ aux heures du cadran.'
GRADUATIONS = 'Compte aussi les petites graduations après le chiffre.'
HEURES_ENTIERES = ('Tu n\'as soustrait que les heures : regarde aussi les minutes, le début n\'est pas à l\'heure'
                   ' pile.')
BOND_OUBLIE = 'Compte les heures pleines entre l\'heure pile qui suit le début et l\'heure de fin.'
MIN_FIN = 'Tu as recopié les minutes de l\'heure de fin : compte les minutes écoulées depuis le début.'
DERNIER_BOND = 'Tu t\'es arrêté à l\'heure pile : ajoute aussi les minutes après elle.'
DUREE_RECOPIEE = 'Tu as recopié les minutes du trajet : ajoute-les à l\'heure de départ.'
SOUSTRAIT_DEP = 'Tu as soustrait : pour l\'heure d\'arrivée, on ajoute la durée du trajet.'
HEURE_EN_TROP = 'Tu as ajouté une heure de trop en minutes.'
SEANCE_1H = 'Une séance ne dure pas une heure : calcule la durée totale en minutes, puis convertis.'
ARRONDI = 'Tu as arrondi au-dessus : on garde le nombre de minutes entières, le reste en secondes.'


# ---------------------------------------------------------------------------------------------
# Écriture : une erreur = [(condition ou None, expression, message)], expression en syntaxe du gabarit
# (`floor`, `mod((…),n)`), valeur entière ; `unite` : la valeur est un nombre de minutes, écrite
# `(expr)[min]`. Une expression précédée de « = » est écrite telle quelle (pas d'eval).
# ---------------------------------------------------------------------------------------------


def tpl_val(expr, unite):
    if expr.endswith(';d'):
        return '{{eval:' + expr + '}}'
    if unite:
        return '{{eval:(' + expr + ')[min]}}'
    if expr.startswith('='):
        return expr[1:]
    if expr.isdigit():
        return expr
    if expr.isidentifier():
        return '{{' + expr + '}}'
    return '{{eval:' + expr + '}}'


def chaine(branches, champ):
    """Gabarit d'un champ (0 = valeur, 1 = message) : {{if:c1|x1|{{if:c2|x2|x3}}}}."""
    cond, expr, msg = branches[0]
    x = expr if champ == 0 else msg
    if cond is None:
        return x
    return '{{if:' + cond + '|' + x + '|' + chaine(branches[1:], champ) + '}}'


def E(branches, label, unite=False):
    vals = [(c, tpl_val(e, unite), m) for c, e, m in branches]
    return {'answer': chaine(vals, 0), 'message': chaine(vals, 1), 'label': label}


# Python : même syntaxe d'expression
def floor(x):
    return math.floor(x)


def mod(a, b):
    return a % b


def fractions(t):
    return {k: F(v) for k, v in t.items()}


def py(expr, t):
    if expr.endswith(';d'):
        expr = expr[:-2]
    return F(eval(expr, {'floor': floor, 'mod': mod}, fractions(t)))


def py_cond(cond, t):
    return eval(cond, {'floor': floor, 'mod': mod}, fractions(t))


def branche(branches, t):
    for c, e, m in branches:
        if c is None or py_cond(c, t):
            return e, m, c
    raise AssertionError('aucune branche')


# ---------------------------------------------------------------------------------------------
# Les modèles : variations (indice depuis 0), plages des variables (dérivées comprises), réponses
# des cases, erreurs des cases sans erreur prévue
# ---------------------------------------------------------------------------------------------


def R(a, b, pas=1):
    return range(a, b + 1, pas)


def derive(base, derives):
    """Produit cartésien des plages de `base`, puis variables dérivées (lambdas), puis filtre `ok`."""
    def tirages():
        noms = list(base)
        for vals in product(*[base[n] for n in noms]):
            t = dict(zip(noms, vals))
            for n, f in derives:
                t[n] = f(t)
            yield t
    return tirages


M = []  # (id8, vi, tirages, ok, reponses, erreurs_par_case {case: [E…]}, unite_par_case)


def modele(id8, vi, base, derives=(), ok=lambda t: True, reponses=(), erreurs=None, unites=None):
    M.append({'id8': id8, 'vi': vi, 'tirages': derive(base, derives), 'ok': ok, 'reponses': reponses,
              'erreurs': erreurs, 'unites': unites or {}})


# ffca5b4a — années, siècles, millénaires
modele('ffca5b4a', 0, {'k': R(2, 9)}, reponses=['100*k'],
       erreurs={0: [[(None, '10*k', SIECLE_10)], [(None, '1000*k', SIECLE_10)], [(None, 'k', RECOPIE_K)]]})
modele('ffca5b4a', 1, {'u': R(0, 1), 'k': R(2, 9)}, reponses=['1000*k if u==0 else 10*k'],
       erreurs={0: [[('u==0', '100*k', MILL_100), (None, '100*k', MILL_100)],
                    [('u==0', '10000*k', MILL_100), (None, '1000*k', MILL_100)],
                    [(None, 'k', RECOPIE_K)]]})
modele('ffca5b4a', 2, {'b': R(0, 2)}, reponses=['366 if b==0 else (365 if b==1 else 730)'],
       erreurs={0: [[('b==0', '365', BISS_365), ('b==1', '366', NON_BISS_366), (None, '732', DEUX_BISS)],
                    [('b==2', '365', UNE_ANNEE), (None, '360', JOURS_360)],
                    [('b==2', '700', DEUX_700), (None, '364', JOURS_364)]]})

# h → min, min → s (a de 1 à 10, réponse 60a)
for id8, f100, rec, f10 in (('0d7faf05', FOIS_100, RECOPIE_H, FOIS_10),
                            ('ed61b1c5', FOIS_100_S, RECOPIE_MIN, FOIS_10_S)):
    modele(id8, 0, {'a': R(1, 10)}, reponses=['a*60'],
           erreurs={0: [[(None, '100*a', f100)], [(None, 'a', rec)], [(None, '10*a', f10)]]})

# 60a min → h, 60a s → min (réponse a)
for id8, d100, rec in (('018c28a6', DIV_100, RECOPIE_MIN_H), ('4c1139bc', DIV_100_S, RECOPIE_S_MIN)):
    modele(id8, 0, {'a': R(1, 10)}, reponses=['a'],
           erreurs={0: [[(None, '60*a/100;d', d100)], [(None, '60*a', rec)], [(None, '3600*a', FOIS_60)]]})

# b409c04c — a h b min → min
modele('b409c04c', 0, {'a': R(1, 2), 'b': R(1, 59)}, reponses=['a*60+b'],
       erreurs={0: [[(None, '100*a+b', FOIS_100)], [(None, 'a+b', H_PLUS_MIN)],
                    [('a+b!=60*a', '60*a', H_SEULES), (None, '100*a+b', FOIS_100)]]})

# ebdc9d34 — n = 60a + b min → a h b min
modele('ebdc9d34', 0, {'a': R(1, 2), 'b': R(1, 59)}, reponses=['a', 'b'],
       erreurs={0: [[(None, 'a-1', RESTE_HEURE)]],
                1: [[(None, '60*a+b', RECOPIE_N)],
                    [('a==2', '60+b', RESTE_HEURE), (None, '60*a+b', RECOPIE_N)],
                    [('60*a+b>=100', '60*a+b-100', CENT), (None, '60*a+b', RECOPIE_N)]]})

# 65c32979 — a,b h → min
modele('65c32979', 0, {'a': R(1, 2), 'b': R(1, 9)}, reponses=['a*60+6*b'],
       erreurs={0: [[(None, '60*a+10*b', CHIFFRES)], [(None, '100*a+10*b', DEC_100)],
                    [(None, '60*a+b', CHIFFRES)]]})

# 35ce2472 — a + k/60 h (k = 6, 30, 15 : a,1 ; a,5 ; a,25) → min
modele('35ce2472', 0, {'a': R(1, 5), 'k': (6, 30, 15)}, reponses=['a*60+k'],
       erreurs={0: [[('k==6', '60*a+10', CHIFFRES), ('k==30', '60*a+50', CHIFFRES), (None, '60*a+25', CHIFFRES)],
                    [('k==6', '100*a+10', DEC_100), ('k==30', '100*a+50', DEC_100), (None, '100*a+25', DEC_100)],
                    [(None, '60*a', H_SANS_DEC)]]})

# 38ba3458 — a,b h → a h 6b min (case des heures : aucune erreur réelle)
modele('38ba3458', 0, {'a': R(1, 2), 'b': R(1, 9)}, reponses=['a', '6*b'],
       erreurs={1: [[(None, 'b', CHIFFRES)], [(None, '10*b', CHIFFRES)]]})

# 311bf024 v1 — a + k/60 h → a h k min (case des heures : aucune erreur réelle)
modele('311bf024', 0, {'a': R(1, 5), 'k': (6, 30, 15)}, reponses=['a', 'k'],
       erreurs={1: [[('k==6', '1', CHIFFRES), ('k==30', '5', CHIFFRES), (None, '25', CHIFFRES)],
                    [('k==6', '10', DEC_100), ('k==30', '50', DEC_100), (None, '25', CHIFFRES)]]})


# Additions : heures H, minutes x + y
def addition(id8, base, derives, ok, h, x, y):
    s = x + '+' + y
    modele(id8, 0, base, derives, ok, reponses=['q', 'r'],
           erreurs={0: [[(s + '>=60', h, RETENUE_OUBLIEE), (None, h + '+1', RETENUE_INVENTEE)]],
                    1: [[(s + '>=60', s, NON_CONV), (x + '>' + y, x + '-' + y, SOUSTRAIT),
                         (None, y + '-' + x, SOUSTRAIT)],
                        [(s + '>=100', s + '-100', CENT), (s + '>=60', s, NON_CONV),
                         (x + '>' + y, x + '-' + y, SOUSTRAIT), (None, y + '-' + x, SOUSTRAIT)]]})


addition('de806bd6', {'a': R(1, 4), 'b': R(1, 59), 'c': R(1, 59)},
         [('q', lambda t: t['a'] + (t['b'] + t['c']) // 60), ('r', lambda t: (t['b'] + t['c']) % 60)],
         lambda t: True, 'a', 'b', 'c')
addition('7a1bce0f', {'a': R(1, 4), 'b': R(1, 4), 'c': R(1, 5), 'd': R(1, 5)},
         [('q', lambda t: t['a'] + t['b'] + (10 * t['c'] + 10 * t['d']) // 60),
          ('r', lambda t: (10 * t['c'] + 10 * t['d']) % 60)],
         lambda t: t['d'] != 6 - t['c'], '(a+b)', '(c*10)', '(d*10)')
addition('66348f97', {'a': R(1, 4), 'b': R(1, 4), 'c': R(1, 59), 'd': R(1, 59)},
         [('q', lambda t: t['a'] + t['b'] + (t['c'] + t['d']) // 60), ('r', lambda t: (t['c'] + t['d']) % 60)],
         lambda t: t['d'] != 60 - t['c'], '(a+b)', 'c', 'd')

# 663fafd3 — durée d'un épisode, réponse c min (avec l'unité)
modele('663fafd3', 0, {'a': R(1, 4), 'b': R(1, 59), 'c': R(1, 59)}, reponses=['c'],
       erreurs={0: [[(None, '60*c', MIN_PAS_H)],
                    [('b+c>=60', 'c+40', CENT_DUREE), (None, '60*c', MIN_PAS_H)],
                    [(None, 'c+60', HEURE_EN_TROP)]]},
       unites={0: True})

# 0bb7a4ca — durée de a h c à q h r : b h d min (avec l'unité)
modele('0bb7a4ca', 0, {'a': R(1, 4), 'b': R(1, 2), 'c': R(1, 59), 'd': R(1, 59)},
       [('q', lambda t: t['a'] + t['b'] + (t['c'] + t['d']) // 60), ('r', lambda t: (t['c'] + t['d']) % 60)],
       lambda t: t['d'] != 60 - t['c'], reponses=['60*b+d'],
       erreurs={0: [[(None, '60*q+r', FIN_RECOPIEE)],
                    [('c+d>=60', '60*b+120-d', ENVERS_DUREE), (None, '60*q+r', FIN_RECOPIEE)],
                    [('d==40', '60*q+r', FIN_RECOPIEE), ('c+d>=60', '60*b+d+40', CENT_DUREE),
                     (None, '60*q+r', FIN_RECOPIEE)]]},
       unites={0: True})

# ee82f057 v1 — n séances de d min : q h m min
modele('ee82f057', 0, {'p': (0,), 'a': (0,), 'n': R(2, 4), 'd': (30, 40, 45, 50)},
       [('t', lambda t: t['n'] * t['d']), ('q', lambda t: t['t'] // 60), ('m', lambda t: t['t'] % 60)],
       reponses=['q', 'm'],
       erreurs={0: [[(None, 'n', SEANCE_1H)],
                    [('(floor(t/100)-q)*(floor(t/100)-n)!=0', 'floor(t/100)', CENT), (None, 'n', SEANCE_1H)]],
                1: [[(None, 't', NON_CONV)],
                    [('(mod(t,100)-m)*(mod(t,100)-t)!=0', 'mod(t,100)', CENT), (None, 't', NON_CONV)],
                    [('(d-m)*(d-mod(t,100))!=0', 'd', UNE_SEANCE), (None, 't', NON_CONV)]]})

# ee82f057 v2 — car : h h m + a h b + arrêt s → H h M
modele('ee82f057', 1, {'h': R(6, 9), 'm': R(5, 55, 5), 'a': R(1, 3), 'b': R(5, 55, 5), 's': (10, 15, 20, 30)},
       [('t', lambda t: 60 * t['h'] + t['m'] + 60 * t['a'] + t['b'] + t['s']), ('H', lambda t: t['t'] // 60),
        ('M', lambda t: t['t'] % 60)], reponses=['H', 'M'],
       erreurs={0: [[('m+b+s>=60', 'H-floor((m+b+s)/60)', RETENUE_OUBLIEE), (None, 'H+1', RETENUE_INVENTEE)]],
                1: [[(None, 'mod((t-s),60)', ARRET)],
                    [('m+b+s>=60', 'm+b+s', NON_CONV), (None, 'mod((t-s),60)', ARRET)]]})

# ee82f057 v3 — cinéma, publicités : durée du film a h b (case des heures : aucune erreur sur tous les tirages)
modele('ee82f057', 2, {'h': R(14, 19), 'm': R(5, 55, 5), 'p': (10, 15, 20), 'a': R(1, 2), 'b': R(5, 55, 5)},
       reponses=['a', 'b'], erreurs={1: [[(None, 'mod((b+p),60)', PUBS)]]})

# Préparation — 16d78592 v1 : lire h min s
modele('16d78592', 0, {'h': R(1, 12), 'm': R(0, 59), 's': R(1, 59)},
       [('q', lambda t: t['m'] // 5), ('qs', lambda t: t['s'] // 5)], reponses=['h', 'm', 's'],
       erreurs={0: [[('h==12', '1', HEURE_SUIVANTE), (None, 'h+1', HEURE_SUIVANTE)]],
                1: [[('q==0', '12', CHIFFRE_LU), (None, 'q', CHIFFRE_LU)],
                    [('(s-m)*(s-q)*(s-12)!=0', 's', CONFONDUES), ('q==0', '12', CHIFFRE_LU), (None, 'q', CHIFFRE_LU)]],
                2: [[('qs==0', '12', CHIFFRE_LU_S), (None, 'qs', CHIFFRE_LU_S)],
                    [('(m-s)*(m-qs)*(m-12)!=0', 'm', CONFONDUES), ('qs==0', '12', CHIFFRE_LU_S),
                     (None, 'qs', CHIFFRE_LU_S)]]})

# 9e655e1a v3 : après-midi, h + 12 et m = 5q + r
modele('9e655e1a', 2, {'h': R(1, 11), 'q': R(0, 11), 'r': R(0, 4)}, [('m', lambda t: 5 * t['q'] + t['r'])],
       reponses=['h+12', 'm'],
       erreurs={0: [[(None, 'h', MATIN)], [('h==11', '0', HEURE_SUIVANTE), (None, 'h+13', HEURE_SUIVANTE)]],
                1: [[('q==0', '12', CHIFFRE_LU), (None, 'q', CHIFFRE_LU)],
                    [('r!=0', '5*q', GRADUATIONS), ('q==0', '12', CHIFFRE_LU), (None, 'q', CHIFFRE_LU)]]})

# f3f00294 v2 : durée entre deux horloges, n h c min (début h h a)
modele('f3f00294', 1, {'k': (1,), 'h': R(7, 14), 'a': R(1, 59), 'n': R(1, 3), 'c': R(1, 59)},
       [('d', lambda t: 60 * t['n'] + t['c']), ('t1', lambda t: 60 * t['h'] + t['a'] + t['d']),
        ('hf', lambda t: t['t1'] // 60), ('mf', lambda t: t['t1'] % 60)], reponses=['n', 'c'],
       erreurs={0: [[('a+c>=60', 'hf-h', HEURES_ENTIERES), (None, 'n-1', BOND_OUBLIE)]],
                1: [[(None, 'mf', MIN_FIN)],
                    [('a+c>=60', 'c+40', CENT_DUREE), ('c+2*a!=60', '60-a', DERNIER_BOND), (None, 'mf', MIN_FIN)]]})

# 2fda6db8 v2 : t = 60n + y s → n min y s
modele('2fda6db8', 1, {'k': (1,), 'n': R(1, 4), 'y': R(1, 59)}, [('t', lambda t: 60 * t['n'] + t['y'])],
       reponses=['n', 'y'],
       erreurs={0: [[(None, 'n-1', RESTE_MIN)],
                    [('(floor(t/100)-n)*(floor(t/100)-n+1)!=0', 'floor(t/100)', CENT_S),
                     (None, 'n+1', ARRONDI)]],
                1: [[(None, 't', RECOPIE_T)],
                    [('t>=100', 'mod(t,100)', CENT_S), (None, 't', RECOPIE_T)],
                    [('n>=2', 'y+60', RESTE_MIN), (None, 't', RECOPIE_T)]]})

# 68134013 v1 : départ h h a, trajet n h c → hf h mf
modele('68134013', 0, {'k': (1,), 'h': R(6, 15), 'a': R(0, 59), 'n': R(0, 2), 'c': R(1, 59)},
       [('t1', lambda t: 60 * t['h'] + t['a'] + 60 * t['n'] + t['c']), ('hf', lambda t: t['t1'] // 60),
        ('mf', lambda t: t['t1'] % 60)], reponses=['hf', 'mf'],
       erreurs={0: [[('a+c>=60', 'h+n', RETENUE_OUBLIEE), (None, 'h+n+1', RETENUE_INVENTEE)]],
                1: [[('a+c>=60', 'a+c', NON_CONV), ('a>c', 'a-c', SOUSTRAIT_DEP), ('a>0', 'c', DUREE_RECOPIEE),
                     (None, 'c+60', HEURE_EN_TROP)]]})


# ---------------------------------------------------------------------------------------------
# Vérification et specs
# ---------------------------------------------------------------------------------------------


def valeur_rep(expr, t):
    return F(eval(expr, {'floor': floor, 'mod': mod}, fractions(t)))


def verifier():
    """Par tirage : aucune erreur n'égale la réponse, valeur répétée = même message, aucune valeur négative.
    Rend, par (modèle, variation, case, erreur, message), un tirage où la branche est prise."""
    temoins = {}
    n = 0
    for m in M:
        for t in m['tirages']():
            if not m['ok'](t):
                continue
            n += 1
            for ci, erreurs in m['erreurs'].items():
                rep = valeur_rep(m['reponses'][ci], t)
                vus = {}
                for ei, br in enumerate(erreurs):
                    e, msg, c = branche(br, t)
                    v = py(e, t)
                    assert v != rep, (m['id8'], m['vi'], ci, ei, t, 'erreur = réponse')
                    assert v >= 0, (m['id8'], m['vi'], ci, ei, t, 'négatif')
                    if v in vus:
                        assert vus[v] == msg, (m['id8'], m['vi'], ci, ei, t, 'doublon de message différent')
                    else:
                        cle = (m['id8'], m['vi'], ci, msg, e)
                        temoins.setdefault(cle, t)
                    vus[v] = msg
    print('erreurs vérifiées sur', n, 'tirages ;', len(temoins), 'branches à prouver')
    return temoins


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


def en_minutes(v):
    v = int(v)
    if v < 60:
        return f'{v}\\unit{{min}}'
    return f'{v // 60}\\,h\\,{v % 60}\\,\\min' if v % 60 else f'{v // 60}\\,h'


BASES = {}


def etiquette(msg):
    """Étiquette courte d'une erreur : la première proposition de son message, sans formule."""
    court = msg.replace('$', '').split(' : ')[0].split('. ')[0].rstrip('.')
    return court if len(court) <= 60 else court[:57].rsplit(' ', 1)[0] + '…'


def specs(temoins):
    out = {}
    for (id8, vi, ci, msg, e), t in temoins.items():
        m = next(x for x in M if x['id8'] == id8 and x['vi'] == vi)
        unite = m['unites'].get(ci, False)
        reps = []
        for cj, r in enumerate(m['reponses']):
            v = py(e, t) if cj == ci else valeur_rep(r, t)
            reps.append(en_minutes(v) if m['unites'].get(cj) else fr(v))
        variables = {k: str(v) for k, v in t.items() if k in BASES[(id8, vi)]}
        out.setdefault(id8, []).append({
            'description': 'Erreur prévue : ' + msg, 'variationIndex': vi, 'variables': variables,
            'answers': reps, 'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
    return out


def noms_de_base(id8, vi):
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        v = json.load(f)['variations'][vi]
    return {x['name'] for x in v.get('variables', []) if not x['expression'].startswith('eval:')}


for m in M:
    BASES[(m['id8'], m['vi'])] = noms_de_base(m['id8'], m['vi'])

temoins = verifier()
SPECS = specs(temoins)
os.makedirs(SORTIE, exist_ok=True)
ids = sorted({m['id8'] for m in M})
n_err = 0
for id8 in ids:
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        mod_json = copy.deepcopy(json.load(f))
    for m in [x for x in M if x['id8'] == id8]:
        for ci, erreurs in m['erreurs'].items():
            blank = mod_json['variations'][m['vi']]['blanks'][ci]
            assert not blank.get('expectedErrors'), f'{id8} v{m["vi"] + 1} case {ci + 1} a déjà des erreurs'
            blank['expectedErrors'] = [E(br, etiquette(br[0][2]), m['unites'].get(ci, False))
                                       for br in erreurs]
            n_err += len(erreurs)
    mod_json['testSpecs'] = mod_json.get('testSpecs', []) + SPECS.get(id8, [])
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(mod_json, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ids), 'modèles,', n_err, 'erreurs,', sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
