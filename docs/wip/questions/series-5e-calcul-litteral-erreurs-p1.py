"""Ajoute les erreurs prévues (et leurs specs) à 6 des 17 modèles publiés de 5e repris dans les séries du
chapitre « Calcul littéral » de 5e (partie 1) : 9815bed5, 61ffb696, d0e52256, 6f196b0c, 027d1e21, e1f18ff5,
toutes leurs variations. Chantier series-5e-calcul-litteral, table « Erreurs prévues des 17 publiés de 5e »
du journal, validée par David le 2026-12-21.

Source : l'instantané de prod `scripts/questions/5e-series-calcul-litteral-publies/` ; sortie :
`scripts/questions/5e-series-calcul-litteral-erreurs/` (d'autres modèles y sont écrits par la partie 2 :
seuls nos 6 fichiers sont écrits ici).

Seuls changent : `expectedErrors` des cases à écrire, et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message, sous des variables fixées ; une de plus par branche gardée). Ni énoncés, ni
variables, ni réponses, ni corrections, ni specs existantes.

Les réponses sont des nombres ou des expressions littérales (9815bed5, 61ffb696) : le juge compare par
ÉQUIVALENCE. Une valeur est ici le tuple des évaluations de la réponse (texte du modèle résolu sur le
tirage, puis lu comme une expression) en cinq points des lettres. Chaque erreur est écrite une seule fois
(texte du modèle, gardé au besoin par un `{{if}}`) et c'est ce texte même qui est contrôlé : sur TOUS les
tirages (variables et conditions lues dans le fichier), aucune erreur n'égale la bonne réponse et deux
erreurs d'une case n'ont jamais la même valeur.

Écarts à la table (raisons) :
- 9815bed5 v0 et v1 : « 2 + n » et « 3 + n » ont la valeur de « n + 2 » et « n + 3 » (le juge compare les
  valeurs : la seconde ne serait jamais lue) ; remplacées par la moitié n/2 (double) et le tiers n/3
  (triple), confusion de sens.
- 6f196b0c v1 (s + r p) : « r × (q + s) » ne lit pas cet ordre ; l'erreur de priorité y est (s + r) × q.
- d0e52256 v0, v1 : k + v = k × v pour k = v = 2 → l'expression recopiée (« 2a ») ; v2, v3 : k × v = k + v
  pour k = v = 2 → l'expression recopiée.
- 6f196b0c : erreur de priorité égale aux nombres accolés (v0 : 11 tirages, v1 : 4, v2 : 16) ou somme de
  tout égale à la bonne réponse (r = q = 2 ; v2 : tout à 2) → l'expression recopiée.
- 027d1e21 v0, v1 : x = 2 (2ax = ax²) → carré oublié a x, ou a² x si a = 4 (a x = a + x²) ;
  v2 : x = 2 (2ax = ax²) → carré oublié a x − b ; a = x ou a = 2 (a² x égale ax² ou 2ax) → (ax)² + b ;
  v3 : x = 3 (3x = x²) → x + 3 + b ; x³ − b égal à 3x + b ou x² + b ((2, 1), (2, 2), (3, 9)) → b oublié
  (x³), ou x + 3 + b pour x = b = 2.
- e1f18ff5 : X = 2 (2x = X²/10 = 0,4) → carré oublié (x). Dans les messages, x s'écrit à la main
  (`{{x}}` y rendrait « 0.3 »).

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-erreurs-p1.py [--diag]
"""
import copy
import json
import os
import re
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-calcul-litteral-publies'
SORTIE = 'scripts/questions/5e-series-calcul-litteral-erreurs'
DIAG = '--diag' in sys.argv

# Points d'évaluation des lettres (une lettre = un caractère)
LETTRES = 'abcnLlx'
POINTS = [dict(zip(LETTRES, vals)) for vals in [
    (Fr(3), Fr(5), Fr(7), Fr(2), Fr(11), Fr(13), Fr(-3)),
    (Fr(11, 3), Fr(2), Fr(-5), Fr(-3), Fr(4, 7), Fr(9), Fr(5, 2)),
    (Fr(-4), Fr(17, 5), Fr(3, 2), Fr(5, 2), Fr(-6), Fr(1, 3), Fr(7)),
    (Fr(6), Fr(-9), Fr(19), Fr(7), Fr(23, 4), Fr(-2), Fr(-11, 4)),
    (Fr(19, 2), Fr(8), Fr(-13, 3), Fr(-11, 4), Fr(3), Fr(29, 5), Fr(13)),
]]


# ---------------------------------------------------------------------------------------------
# Résolution des textes du modèle ({{v}}, {{eval:…}}, {{if:cond|oui|non}})
# ---------------------------------------------------------------------------------------------

def _num(env):
    return {k: Fr(v) for k, v in env.items() if not isinstance(v, str)}


def _valeur(expr, env):
    return Fr(eval(expr.replace('^', '**'), {}, _num(env)))


def _texte_nombre(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
        assert n < 8, x
    return f'{float(x):.{n}f}'.replace('.', ',')


def _fin_accolades(s, i):
    prof = 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError(s)


def _separer(s):
    morceaux, prof, debut, i = [], 0, 0, 0
    while i < len(s):
        if s.startswith('{{', i):
            prof += 1
            i += 2
        elif s.startswith('}}', i):
            prof -= 1
            i += 2
        elif s[i] == '|' and prof == 0:
            morceaux.append(s[debut:i])
            i += 1
            debut = i
        else:
            i += 1
    morceaux.append(s[debut:])
    assert len(morceaux) == 3, s
    return morceaux


def resoudre(texte, env):
    out, i = '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            j = _fin_accolades(texte, i)
            corps = texte[i + 2:j - 2]
            if corps.startswith('if:'):
                cond, oui, non = _separer(corps[3:])
                out += resoudre(oui if _valeur(resoudre(cond, env), env) else non, env)
            elif corps.startswith('eval:'):
                out += _texte_nombre(_valeur(resoudre(corps[5:].split(';')[0], env), env))
            else:
                v = env[corps]
                out += v if isinstance(v, str) else _texte_nombre(v)
            i = j
        else:
            out += texte[i]
            i += 1
    return out


def lire(latex):
    """Réponse résolue (LaTeX simple) → tuple de ses valeurs aux POINTS."""
    s = latex.replace(' ', '').replace('\\dfrac', '\\frac')
    while '\\frac' in s:
        s2 = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        assert s2 != s, latex
        s = s2
    s = s.replace('\\times', '*').replace('{,}', '.').replace(',', '.')
    s = s.replace('{', '(').replace('}', ')').replace('^', '**')
    assert '\\' not in s, latex
    s = re.sub(r'(?<=[0-9A-Za-z)])(?=[A-Za-z(])', '*', s)
    s = re.sub(r'\d+(?:\.\d+)?', lambda m: "_F('" + m.group(0) + "')", s)
    return tuple(Fr(eval(s, {'_F': Fr}, dict(P))) for P in POINTS)


# ---------------------------------------------------------------------------------------------
# Erreurs
# ---------------------------------------------------------------------------------------------

def E(answer, message, label):
    """Erreur prévue : `answer` = texte du modèle (avec {{…}})."""
    return {'answer': answer, 'message': message, 'label': label}


def G(cond, sinon, sioui):
    """Erreur gardée : `sioui` quand `cond` est vraie, `sinon` sinon (condition sans `||`)."""
    assert '||' not in cond and '|' not in cond
    return {'cond': cond, 'sinon': sinon, 'sioui': sioui}


def ecrire_erreur(e):
    if 'cond' in e:
        oui, non = ecrire_erreur(e['sioui']), ecrire_erreur(e['sinon'])
        return {'label': non['label'],
                'answer': '{{if:' + e['cond'] + '|' + oui['answer'] + '|' + non['answer'] + '}}',
                'message': '{{if:' + e['cond'] + '|' + oui['message'] + '|' + non['message'] + '}}'}
    return {'label': e['label'], 'answer': e['answer'], 'message': e['message']}


def feuilles(e, chemin=()):
    """(feuille, conditions (cond, vraie?) qui y mènent)."""
    if 'cond' in e:
        return feuilles(e['sinon'], chemin + ((e['cond'], False),)) + \
            feuilles(e['sioui'], chemin + ((e['cond'], True),))
    return [(e, chemin)]


# ---------------------------------------------------------------------------------------------
# 9815bed5 : formules en mots (lettre n, aucune variable)
# ---------------------------------------------------------------------------------------------
FOIS2 = 'le double, c’est $n$ multiplié par 2.'
FOIS3 = 'le triple, c’est $n$ multiplié par 3.'
DIV2 = 'la moitié, c’est $n$ divisé par 2.'
LUI = 'le carré, c’est $n$ multiplié par lui-même.'
CAS = {}
CAS['9815bed5'] = {
    0: [E('n^2', 'Tu as écrit le carré de $n$ : ' + FOIS2, 'Carré'),
        E('n+2', 'Tu as ajouté 2 : ' + FOIS2, 'n + 2'),
        E('\\dfrac{n}{2}', 'Tu as écrit la moitié de $n$ : ' + FOIS2, 'Moitié')],
    1: [E('n^3', 'Tu as écrit le cube de $n$ : ' + FOIS3, 'Cube'),
        E('n+3', 'Tu as ajouté 3 : ' + FOIS3, 'n + 3'),
        E('\\dfrac{n}{3}', 'Tu as écrit le tiers de $n$ : ' + FOIS3, 'Tiers')],
    2: [E('2n', 'Tu as écrit le double de $n$ : ' + DIV2, 'Double'),
        E('n-2', 'Tu as retiré 2 : ' + DIV2, 'n − 2'),
        E('\\dfrac{2}{n}', 'Tu as divisé 2 par $n$ : ' + DIV2, '2 divisé par n')],
    3: [E('2n', 'Tu as écrit le double de $n$ : ' + LUI, 'Double'),
        E('n+2', 'Tu as ajouté 2 : ' + LUI, 'n + 2'),
        E('n^3', 'Tu as écrit le cube de $n$ : ' + LUI, 'Cube')],
    4: [E('n-1', 'Tu as écrit le prédécesseur : le successeur vient juste après $n$, on ajoute 1.',
          'Prédécesseur'),
        E('2n', 'Tu as multiplié par 2 : le successeur vient juste après $n$, on ajoute 1.', 'Double'),
        E('n+2', 'Tu as ajouté 2 : le successeur vient juste après $n$, on ajoute seulement 1.', 'n + 2')],
    5: [E('n+1', 'Tu as écrit le successeur : le prédécesseur vient juste avant $n$, on retire 1.',
          'Successeur'),
        E('1-n', 'Tu as calculé 1 moins $n$ : le prédécesseur, c’est $n$ moins 1.', '1 − n'),
        E('n-2', 'Tu as retiré 2 : le prédécesseur vient juste avant $n$, on retire seulement 1.', 'n − 2')],
}

# ---------------------------------------------------------------------------------------------
# 61ffb696 : périmètre et aire (aucune variable)
# ---------------------------------------------------------------------------------------------
CAS['61ffb696'] = {
    0: [E('c+4', 'Tu as ajouté 4 : le périmètre additionne les 4 côtés de longueur $c$.', 'c + 4'),
        E('c^4', 'Tu as écrit $c$ puissance 4 : le périmètre additionne les 4 côtés, il ne les multiplie pas.',
          'c puissance 4'),
        E('2c', 'Tu as compté 2 côtés : un carré en a 4.', '2 côtés')],
    1: [E('4c', 'Tu as écrit le périmètre : l’aire du carré, c’est $c$ multiplié par lui-même.', 'Périmètre'),
        E('2c', 'Tu as multiplié $c$ par 2 : l’aire du carré, c’est $c$ multiplié par lui-même.', '2c'),
        E('c+2', 'Tu as ajouté 2 : l’aire du carré, c’est $c$ multiplié par lui-même.', 'c + 2')],
    2: [E('2(L+l)', 'Tu as écrit le périmètre : l’aire du rectangle, c’est la longueur multipliée par la '
          'largeur.', 'Périmètre'),
        E('L+l', 'Tu as additionné : l’aire du rectangle, c’est la longueur multipliée par la largeur.',
          'L + l'),
        E('2\\times L\\times l', 'Tu as multiplié par 2 de trop : l’aire du rectangle, c’est la longueur '
          'multipliée par la largeur.', '2 × L × l')],
    3: [E('L\\times l', 'Tu as écrit l’aire : le périmètre additionne les 4 côtés, deux longueurs et deux '
          'largeurs.', 'Aire'),
        E('L+l', 'Tu as additionné une longueur et une largeur : le périmètre en compte deux de chaque.',
          'L + l'),
        E('2L+l', 'Tu as doublé seulement la longueur : la largeur compte aussi deux fois.', '2L + l')],
    4: [E('a+3', 'Tu as ajouté 3 : le périmètre additionne les 3 côtés de longueur $a$.', 'a + 3'),
        E('a^3', 'Tu as écrit $a$ puissance 3 : le périmètre additionne les 3 côtés, il ne les multiplie pas.',
          'a puissance 3'),
        E('4a', 'Tu as compté 4 côtés : un triangle en a 3.', '4 côtés')],
}

# ---------------------------------------------------------------------------------------------
# d0e52256 : k × l, l × k, k + l, l + k avec l = v (l lettre, k et v de 2 à 9)
# ---------------------------------------------------------------------------------------------
M_RECOPIE = 'Tu as recopié l’expression : remplace ${{l}}$ par {{v}}, puis calcule.'
CAS['d0e52256'] = {
    0: [E('{{eval:10*k+v}}', 'Tu as écrit {{k}} et {{v}} côte à côte : il faut multiplier {{k}} par {{v}}.',
          'Nombres accolés'),
        # k = v = 2 : k + v = k × v → expression recopiée
        G('k*v==k+v', E('{{eval:k+v}}', 'Tu as additionné : il faut multiplier {{k}} par {{v}}.', 'k + v'),
          E('{{k}}{{l}}', M_RECOPIE, 'Expression recopiée')),
        E('{{k}}', 'Tu as oublié la lettre : remplace ${{l}}$ par {{v}}, puis multiplie.', 'Lettre oubliée')],
    1: [E('{{eval:10*v+k}}', 'Tu as écrit {{v}} et {{k}} côte à côte : il faut multiplier {{v}} par {{k}}.',
          'Nombres accolés'),
        G('k*v==k+v', E('{{eval:k+v}}', 'Tu as additionné : il faut multiplier {{v}} par {{k}}.', 'v + k'),
          E('{{l}}\\times{{k}}', M_RECOPIE, 'Expression recopiée')),
        E('{{k}}', 'Tu as oublié la lettre : remplace ${{l}}$ par {{v}}, puis multiplie.', 'Lettre oubliée')],
    2: [G('k*v==k+v', E('{{eval:k*v}}', 'Tu as multiplié : il faut ajouter {{v}} à {{k}}.', 'k × v'),
          E('{{k}}+{{l}}', M_RECOPIE, 'Expression recopiée')),
        E('{{eval:10*k+v}}', 'Tu as écrit {{k}} et {{v}} côte à côte : il faut ajouter {{v}} à {{k}}.',
          'Nombres accolés'),
        E('{{k}}', 'Tu as oublié la lettre : remplace ${{l}}$ par {{v}}, puis ajoute.', 'Lettre oubliée')],
    3: [G('k*v==k+v', E('{{eval:k*v}}', 'Tu as multiplié : il faut ajouter {{k}} à {{v}}.', 'v × k'),
          E('{{l}}+{{k}}', M_RECOPIE, 'Expression recopiée')),
        E('{{eval:10*v+k}}', 'Tu as écrit {{v}} et {{k}} côte à côte : il faut ajouter {{k}} à {{v}}.',
          'Nombres accolés'),
        E('{{k}}', 'Tu as oublié la lettre : remplace ${{l}}$ par {{v}}, puis ajoute.', 'Lettre oubliée')],
}

# ---------------------------------------------------------------------------------------------
# 6f196b0c : r p + s, s + r p (p = q) ; s t + r p (t = u)
# ---------------------------------------------------------------------------------------------
M_ACC = 'Tu as écrit {{r}} et {{q}} côte à côte : {{r}}{{p}} veut dire {{r}} × {{p}}, multiplie {{r}} par {{q}}.'
M_PLUS = 'Tu as additionné {{r}} et {{q}} : {{r}}{{p}} veut dire {{r}} × {{p}}.'
M_REC1 = 'Tu as recopié l’expression : remplace ${{p}}$ par {{q}}, puis calcule.'
M_REC2 = 'Tu as recopié l’expression : remplace ${{t}}$ par {{u}} et ${{p}}$ par {{q}}, puis calcule.'
CAS['6f196b0c'] = {
    0: [E('{{eval:10*r+q+s}}', M_ACC, 'Nombres accolés'),
        # r (q + s) = nombres accolés (r = 3 ou 6) → expression recopiée
        G('r*(q+s)==10*r+q+s',
          E('{{eval:r*(q+s)}}', 'Tu as additionné avant de multiplier : la multiplication passe avant '
            'l’addition.', 'r × (q + s)'),
          E('{{r}}{{p}}+{{s}}', M_REC1, 'Expression recopiée')),
        # r = q = 2 : r + q + s est juste → expression recopiée
        G('r*q==r+q', E('{{eval:r+q+s}}', M_PLUS, 'r + q + s'),
          E('{{r}}{{p}}+{{s}}', M_REC1, 'Expression recopiée'))],
    1: [E('{{eval:s+10*r+q}}', M_ACC, 'Nombres accolés'),
        G('(s+r)*q==s+10*r+q',
          E('{{eval:(s+r)*q}}', 'Tu as calculé de gauche à droite : la multiplication passe avant '
            'l’addition.', '(s + r) × q'),
          E('{{s}}+{{r}}{{p}}', M_REC1, 'Expression recopiée')),
        G('r*q==r+q', E('{{eval:s+r+q}}', M_PLUS, 's + r + q'),
          E('{{s}}+{{r}}{{p}}', M_REC1, 'Expression recopiée'))],
    2: [E('{{eval:10*s+u+10*r+q}}', 'Tu as écrit chaque nombre à côté de la valeur de sa lettre : '
          '{{s}}{{t}} veut dire {{s}} × {{t}}, et {{r}}{{p}} veut dire {{r}} × {{p}}.', 'Nombres accolés'),
        # tout à 2 : s + u + r + q est juste → expression recopiée
        G('s+u+r+q==s*u+r*q',
          E('{{eval:s+u+r+q}}', 'Tu as tout additionné : {{s}}{{t}} veut dire {{s}} × {{t}}, et {{r}}{{p}} '
            'veut dire {{r}} × {{p}}.', 's + u + r + q'),
          E('{{s}}{{t}}+{{r}}{{p}}', M_REC2, 'Expression recopiée')),
        # (s u + r) q = nombres accolés → expression recopiée
        G('(s*u+r)*q==10*s+u+10*r+q',
          E('{{eval:(s*u+r)*q}}', 'Tu as calculé de gauche à droite : les deux multiplications passent avant '
            'l’addition.', '(s u + r) × q'),
          E('{{s}}{{t}}+{{r}}{{p}}', M_REC2, 'Expression recopiée'))],
}

# ---------------------------------------------------------------------------------------------
# 027d1e21 : a x², a x² − b, (a x)² − b, x³ + b
# ---------------------------------------------------------------------------------------------
M_AX2 = 'Le carré ne porte que sur $x$ : calcule d’abord le carré de {{x}}, puis multiplie par {{a}}.'
M_2X = 'Tu as multiplié {{x}} par 2 : le carré de {{x}} est {{x}} × {{x}}.'
M_APLUS = 'Tu as ajouté {{a}} : {{a}}x² veut dire {{a}} × x², il faut multiplier.'
M_OUBLI = 'Tu as oublié le carré : calcule le carré de {{x}}, puis multiplie par {{a}}.'


M_A2X = 'Le carré ne porte que sur $x$, pas sur {{a}} : calcule le carré de {{x}}, puis multiplie par {{a}}.'


def lot_027(moins):
    mb = '-b' if moins else ''
    lb = ' − b' if moins else ''
    return [E('{{eval:(a*x)^2' + mb + '}}', M_AX2, '(a x)²' + lb),
            # x = 2 : 2 a x = a x² → carré oublié (a x), sauf a = 4 (a x = a + x²) → a² x
            G('x==2', E('{{eval:2*a*x' + mb + '}}', M_2X, '2 a x' + lb),
              G('a==4', E('{{eval:a*x' + mb + '}}', M_OUBLI, 'a x' + lb),
                E('{{eval:a^2*x' + mb + '}}', M_A2X, 'a² x' + lb))),
            E('{{eval:a+x^2' + mb + '}}', M_APLUS, 'a + x²' + lb)]


M_V2_PLUS = 'Tu as ajouté {{b}} au lieu de le soustraire.'
CAS['027d1e21'] = {
    0: lot_027(False),
    1: lot_027(True),
    2: [E('{{eval:a*x^2-b}}', 'Les parenthèses mettent tout le produit au carré : calcule d’abord {{a}} × {{x}}, '
          'puis son carré.', 'a x² − b'),
        # x = 2 : 2 a x = a x² → carré oublié (a x − b)
        G('x==2', E('{{eval:2*a*x-b}}', 'Tu as multiplié par 2 : le carré de {{a}} × {{x}} est ce produit '
                    'multiplié par lui-même.', '2 a x − b'),
          E('{{eval:a*x-b}}', 'Tu as oublié le carré : calcule {{a}} × {{x}}, puis son carré.', 'a x − b')),
        # a = x : a² x = a x² ; a = 2 : a² x = 2 a x → signe de b changé
        G('a==x', G('a==2', E('{{eval:a^2*x-b}}', 'Le carré porte aussi sur $x$ : calcule d’abord {{a}} × {{x}}, '
                              'puis son carré.', 'a² x − b'),
                    E('{{eval:(a*x)^2+b}}', M_V2_PLUS, '(a x)² + b')),
          E('{{eval:(a*x)^2+b}}', M_V2_PLUS, '(a x)² + b'))],
    # x = 3 : 3x + b = x² + b → x + 3 + b ; x³ − b égale 3x + b ou x² + b → b oublié (x³),
    # sauf x = b = 2 (x³ = 3x + b) → x + 3 + b
    3: [E('{{eval:3*x+b}}', 'Tu as multiplié {{x}} par 3 : le cube de {{x}} est {{x}} × {{x}} × {{x}}.', '3x + b'),
        G('x==3', E('{{eval:x^2+b}}', 'Tu as calculé le carré de {{x}} au lieu de son cube.', 'x² + b'),
          E('{{eval:x+3+b}}', 'Tu as ajouté 3 à {{x}} : le cube de {{x}} est {{x}} × {{x}} × {{x}}.', 'x + 3 + b')),
        G('(x*x*x-3*x-2*b)*(x*x*x-x*x-2*b)==0',
          E('{{eval:x^3-b}}', 'Tu as soustrait {{b}} au lieu de l’ajouter.', 'x³ − b'),
          G('(x-2)*(x-2)+(b-2)*(b-2)==0', E('{{eval:x^3}}', 'Tu as oublié d’ajouter {{b}}.', 'x³ (b oublié)'),
            E('{{eval:x+3+b}}', 'Tu as ajouté 3 à {{x}} : le cube de {{x}} est {{x}} × {{x}} × {{x}}.',
              'x + 3 + b')))],
}

# ---------------------------------------------------------------------------------------------
# e1f18ff5 : x², a x², x² + b avec x = X / 10 (X de 1 à 15, sauf 10)
# ---------------------------------------------------------------------------------------------
# {{x}} (eval ;d) s'écrit « 0.3 » dans un message : le nombre est écrit à la main, virgule comprise
XD = '{{if:X<10|0,{{X}}|1,{{eval:X-10}}}}'
M_E2X = 'Tu as multiplié ' + XD + ' par 2 : le carré de ' + XD + ' est ' + XD + ' × ' + XD + '.'
M_EOUBLI = 'Tu as oublié le carré : calcule ' + XD + ' × ' + XD + '.'
M_VIRG = 'Tu as mal placé la virgule : ' + XD + ' a un chiffre après la virgule, son carré en a deux.'
M_SANS = 'Tu as oublié la virgule : ' + XD + ' a un chiffre après la virgule, son carré en a deux.'


def lot_e1(fac, plus, fac_lab, plus_lab):
    """fac : '' ou 'a*' ; plus : '' ou '+b'."""
    return [
        # X = 2 : 2x = X² / 10 (0,4) → carré oublié (x)
        G('X==2', E('{{eval:' + fac + '2*X/10' + plus + ';d}}', M_E2X, fac_lab + '2x' + plus_lab),
          E('{{eval:' + fac + 'X/10' + plus + ';d}}', M_EOUBLI, fac_lab + 'x' + plus_lab + ' (carré oublié)')),
        E('{{eval:' + fac + 'X*X/10' + plus + ';d}}', M_VIRG, 'Virgule mal placée'),
        E('{{eval:' + fac + 'X*X' + plus + '}}', M_SANS, 'Virgule oubliée')]


CAS['e1f18ff5'] = {
    0: lot_e1('', '', '', ''),
    1: lot_e1('a*', '', 'a × ', ''),
    2: lot_e1('', '+b', '', ' + b'),
}

# Tirage préféré des specs (variables tirées), par modèle et variation ; sinon le tiers des tirages
PREFERE = {
    'd0e52256': {vi: dict(l='b', v=7, k=4) for vi in range(4)},
    '6f196b0c': {vi: dict(p='c', q=3, r=4, s=6, t='b', u=7) for vi in range(3)},
    '027d1e21': {0: dict(a=3, x=4), 1: dict(a=3, x=4, b=7), 2: dict(a=3, x=2, b=7), 3: dict(x=3, b=5)},
    'e1f18ff5': {0: dict(X=3), 1: dict(X=12, a=4), 2: dict(X=7, b=5)},
}

# Messages tels que le juge les affiche, relevés par `pnpm question:specs` (« obtenu ») quand ils
# diffèrent du texte résolu ici
OBTENUS = {}


# ---------------------------------------------------------------------------------------------
# Tirages
# ---------------------------------------------------------------------------------------------

def domaines(m, v):
    doms = [(x['name'], x['expression']) for x in (m.get('shared') or {}).get('variables', [])]
    doms += [(x['name'], x['expression']) for x in v.get('variables', [])]
    # les variables « expression… » (écriture de l'énoncé) ne servent ni aux réponses ni aux erreurs
    return [d for d in doms if not d[0].startswith('expression')]


def enumerer(doms, conditions):
    def rec(i, env):
        if i == len(doms):
            if all(_valeur(resoudre(c, env), env) for c in conditions):
                yield dict(env)
            return
        nom, expr = doms[i]
        texte = resoudre(expr, env)
        if '..' in texte:
            lo, hi = texte.split('..')
            vals = list(range(int(lo), int(hi) + 1))
        elif texte.startswith('eval:'):
            vals = [_valeur(texte[5:].split(';')[0], env)]
        elif '|' in texte:
            choix, _, exclu = texte.partition('!')
            vals = [c for c in choix.split('|') if not exclu or c != env[exclu]]
        else:
            raise ValueError((nom, expr))
        for x in vals:
            env[nom] = x
            yield from rec(i + 1, env)
        del env[nom]
    return list(rec(0, {}))


def valeur_spec(x):
    if isinstance(x, str):
        return x + '|' + x
    return _texte_nombre(x).replace(',', '.')


# ---------------------------------------------------------------------------------------------
# Contrôles, specs, écriture
# ---------------------------------------------------------------------------------------------

def main():
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for id8, variations in CAS.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = copy.deepcopy(json.load(f))
        nouvelles = []
        for vi, erreurs in variations.items():
            v = m['variations'][vi]
            assert len(v['blanks']) == 1, (id8, vi)
            blank = v['blanks'][0]
            assert 'expectedErrors' not in blank, (id8, vi)
            ecrites = [ecrire_erreur(e) for e in erreurs]
            tirs = enumerer(domaines(m, v), v.get('conditions', []))
            assert tirs, (id8, vi)
            soucis = 0
            for env in tirs:
                j = lire(resoudre(blank['expectedAnswer'], env))
                vals = [lire(resoudre(w['answer'], env)) for w in ecrites]
                if j in vals or len(set(vals)) != len(vals):
                    soucis += 1
                    if soucis < 15:
                        print('COLLISION', id8, 'v%d' % vi,
                              {k: str(x) for k, x in env.items()}, [resoudre(w['answer'], env) for w in ecrites])
            if not DIAG:
                assert soucis == 0, (id8, vi, soucis)
            total += len(tirs)
            print(f'  {id8} v{vi} : {len(tirs)} tirages, {soucis} collision(s)')
            for w in ecrites:
                assert len(w['answer']) <= 500 and len(w['message']) <= 500, w
                assert '{{e}}' not in w['answer'] + w['message'] and '{{i}}' not in w['answer'] + w['message']
            blank['expectedErrors'] = ecrites

            # specs : une par feuille, sur le tirage préféré si la feuille y est active, sinon le premier
            pref = PREFERE.get(id8, {}).get(vi)
            ordre = sorted(tirs, key=lambda t: 0 if pref and all(t.get(k) == x for k, x in pref.items()) else 1)
            if not pref:
                ordre = [tirs[len(tirs) // 3]] + tirs
            tirees = [nom for nom, expr in domaines(m, v)]
            for e in erreurs:
                for feuille, chemin in feuilles(e):
                    env = next((t for t in ordre
                                if all(bool(_valeur(resoudre(c, t), t)) == oui for c, oui in chemin)), None)
                    assert env is not None, (id8, vi, feuille['label'])
                    rep = resoudre(feuille['answer'], env)
                    msg = resoudre(feuille['message'], env)
                    msg = OBTENUS.get(msg, msg)
                    nouvelles.append({
                        'description': f'Erreur prévue : {feuille["label"]} ({rep})',
                        'variationIndex': vi,
                        'variables': {k: valeur_spec(env[k]) for k in tirees},
                        'answers': [rep],
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
        m.setdefault('testSpecs', []).extend(nouvelles)
        print(f'  {id8} : {len(nouvelles)} specs ajoutées')
        if not DIAG:
            with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
                json.dump(m, f, ensure_ascii=False, indent='\t')
                f.write('\n')
    print('tirages vérifiés :', total)
    if not DIAG:
        print(len(CAS), 'modèles écrits dans', SORTIE)


main()
