"""Ajoute les erreurs prévues (et leurs specs) aux 12 modèles publiés repris dans les séries du chapitre
« Calculer avec les nombres relatifs » de 5e, qui n'en avaient pas. Chantier series-5e-relatifs-calculs,
section « Erreurs prévues des modèles publiés : phase 0 » du journal ; validée par David le 2026-12-19.

Source : l'instantané de prod `scripts/questions/5e-series-relatifs-calculs-publies/` (export du
2026-12-19) ; sortie : `scripts/questions/5e-series-relatifs-calculs-erreurs/`, lot
`relatifs-calculs-erreurs-5` de `scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas et les `testSpecs` (une spec `incorrect`
par erreur prévue, avec son message). Ni énoncés, ni variables, ni conditions, ni réponses, ni corrections,
ni specs existantes.

Une erreur est (réponse écrite, message, étiquette, valeur en Python[, réponse tapée en Python]). Une erreur
qui peut égaler la bonne réponse ou une autre erreur de message différent sur un tirage est gardée par
`{{if}}` : elle reprend alors la réponse et le message d'une autre erreur de la case (« doublon inerte »,
comme au chantier series-5e-relatifs). `verifier()` parcourt TOUS les tirages de chaque variation : aucune
erreur effective n'égale la bonne réponse ; deux erreurs effectives de même valeur sont la même erreur
(même message).

Les variables « expression » des modèles (`(-a)-(-b)`, `-a+b`…) ne sont que l'écriture de a et b : les
erreurs s'écrivent avec a et b, comme celles déjà publiées de 32469cec et 1d41e370.

Usage : python3 docs/wip/questions/series-5e-relatifs-calculs-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-relatifs-calculs-publies'
SORTIE = 'scripts/questions/5e-series-relatifs-calculs-erreurs'


def R(a, b):
    return range(a, b + 1)


def tape(x):
    """Ce que l'élève tape pour la valeur x : entier ou décimal à virgule `{,}`."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
    assert n < 6, x
    texte = f'{float(abs(x)):.{n}f}'.replace('.', '{,}')
    return ('-' if x < 0 else '') + texte


def dec(n10):
    """Valeur d'une variable décimale `eval:N/10;d`, écrite comme dans les specs existantes (`2.5`)."""
    return str(Fr(n10, 10).numerator / Fr(n10, 10).denominator)


def E(rep, msg, label, val, tap=None):
    return {'rep': rep, 'msg': msg, 'label': label, 'val': val, 'tap': tap}


# ---------------------------------------------------------------------------------------------
# Messages (tutoiement ; ceux de 32469cec et 1d41e370 repris mot pour mot quand l'erreur est la même)
# ---------------------------------------------------------------------------------------------

M_DIST_ADD = ('Tu as additionné les distances à zéro : les deux nombres sont de signes contraires, il faut'
              ' les soustraire.')
M_MOINS_OUBLIES = 'Tu as oublié les signes moins : ce sont des nombres négatifs.'
M_SIGNE_LOIN = 'Tu t\'es trompé de signe : le résultat a le signe du nombre le plus éloigné de zéro.'
M_SOUS_NEG = 'Soustraire un nombre négatif revient à ajouter son opposé : « − (−…) » devient « + ».'
M_SOUS_POS = ('Soustraire un nombre revient à ajouter son opposé : « − » suivi d\'un nombre positif devient'
              ' « + (−…) ».')
M_DEUX_NEG = 'Tu t\'es trompé de signe : les deux nombres sont négatifs, la somme aussi.'
M_DEUX_NEG_DIST = 'Les deux nombres sont négatifs : il faut additionner leurs distances à zéro.'

# 0b491d0e : écart de températures
M_ECART_MOINS = ('Tu as oublié le signe moins : la température la plus basse est au-dessous de zéro ; l\'écart'
                 ' va d\'elle jusqu\'à zéro, puis de zéro jusqu\'à l\'autre.')
M_ECART_POSITIF = 'Un écart est toujours positif : c\'est la distance entre les deux températures.'
M_ECART_DIST_ADD = ('Tu as additionné les distances à zéro : les deux températures sont au-dessous de zéro, l\'écart'
                    ' est la différence de leurs distances à zéro.')

# 1b866448 : réécrire en addition
M_PREMIER_MOINS = ('Tu as oublié le signe moins du premier nombre : seul le nombre soustrait est remplacé par son'
                   ' opposé.')
M_PREMIER_CHANGE = ('Tu as changé le signe du premier nombre : seul le nombre soustrait est remplacé par son'
                    ' opposé.')

# 26cfe6ef, 3c0464a3 : dépasser zéro
M_DEPASSE_SIGNE = 'Tu as oublié le signe moins : on enlève plus qu\'on n\'a, le résultat est négatif.'
M_DEPASSE_ADD = 'Tu as additionné les deux nombres : on enlève le second au premier, il faut soustraire.'
M_DIST_ADD_MOINS = ('Tu as additionné les distances à zéro : les deux nombres sont de signes contraires, il faut'
                    ' les soustraire, et le résultat a le signe du plus éloigné de zéro.')

# 31144f5f : deux négatifs
M_DEUX_NEG_SIGNE = 'Tu as oublié le signe moins : la somme de deux nombres négatifs est négative.'

# 347eb0d0, 5b53b1be : droite graduée
M_PREMIER_NEG_OUBLIE = 'Tu as oublié le signe moins du premier nombre : on part à gauche de zéro.'
M_ORDRE_INVERSE = ('Tu as soustrait dans l\'autre sens : on part du premier nombre et on recule du second, on'
                   ' passe sous zéro.')
M_AVANCE = 'Tu as avancé au lieu de reculer : soustraire un nombre positif, c\'est reculer sur la droite graduée.'
M_PREMIER_POS = 'Le premier nombre est positif : on part à droite de zéro, pas à gauche.'

# 469f1c9d : température et altitude
M_T_DEPART_NEG = 'Tu as oublié le signe moins : la température de départ est au-dessous de zéro.'
M_T_MONTE = 'La température monte : on ajoute la hausse, on ne l\'enlève pas.'
M_T_BAISSE = 'La température baisse : on enlève la baisse, on ne l\'ajoute pas.'
M_T_DEPART_POS = 'La température de départ est positive : on part au-dessus de zéro, pas au-dessous.'
M_A_DEPART_NEG = 'Tu as oublié le signe moins : le sous-marin part au-dessous du niveau de la mer.'
M_A_REMONTE = 'Le sous-marin remonte : on ajoute la remontée, on ne l\'enlève pas.'
M_A_DESCEND = 'Le sous-marin descend : on enlève la descente, on ne l\'ajoute pas.'
M_A_NEGATIVE = ('Tu as oublié le signe moins : le sous-marin est au-dessous du niveau de la mer, son altitude'
                ' est négative.')

# abc5d417 : somme algébrique de quatre relatifs
M_SOMME_DIST = 'Tu as additionné les distances à zéro : les nombres négatifs font baisser la somme.'
M_SOMME_SIGNE = ('Tu t\'es trompé de signe : regroupe les nombres positifs, puis les négatifs ; le résultat a le'
                 ' signe du groupe le plus éloigné de zéro.')
M_DERNIER_SIGNE = 'Relis le signe du dernier nombre : tu l\'as pris avec le signe contraire.'

# b896b6ce : deux opposés
M_OPP_DIST_NEG = ('Tu as additionné les distances à zéro : deux nombres opposés ont des signes contraires, leur'
                  ' somme est zéro.')
M_OPP_DIST_POS = 'Tu as oublié le signe moins : deux nombres opposés ont pour somme zéro.'

# d5d1f676 : plusieurs décimaux relatifs
M_D_TOUS_NEG = 'Tu as pris tous les nombres négatifs : seuls ceux écrits avec un signe moins le sont.'
M_D_OPPOSE = ('Tu t\'es trompé de signe : regroupe les nombres positifs, puis les négatifs ; le résultat a le'
              ' signe du groupe le plus éloigné de zéro.')
M_D_DERNIER = 'Tu as oublié le signe moins du dernier nombre : il est négatif.'
M_D_OPPOSES = ('Tu n\'as pas vu les deux nombres opposés : leur somme est zéro, ils s\'annulent.')

# 6661b9ae : addition à trou
M_TROU_ADD = ('Tu as additionné les deux nombres : le nombre manquant est ce qu\'il faut ajouter au premier pour'
              ' obtenir le total, on soustrait.')
M_TROU_TOTAL = 'Tu as recopié le total : le nombre manquant est ce qu\'il faut ajouter au premier pour l\'obtenir.'

# ---------------------------------------------------------------------------------------------
# Cases : (id8, variation, n° de case) → tirages, bonne réponse (Python), erreurs
# Une erreur gardée a `garde` (condition en Python et en syntaxe {{if}}) et `repli` (indice d'une erreur).
# ---------------------------------------------------------------------------------------------

CASES = []


def case(id8, vi, bi, tirages, juste, erreurs, spec_vars=None):
    CASES.append(dict(id8=id8, vi=vi, bi=bi, tirages=tirages, juste=juste, erreurs=erreurs,
                      spec_vars=spec_vars or (lambda t: {k: str(x) for k, x in t.items()})))


def G(err, cond_py, cond_tpl, repli):
    err = dict(err)
    err['garde'] = (cond_py, cond_tpl)
    err['repli'] = repli
    return err


# --- 0b491d0e Calculer un écart ---------------------------------------------------------------
case('0b491d0e', 0, 0, [dict(a=a, b=b) for a in R(2, 15) for b in R(2, 15)], lambda t: t['a'] + t['b'], [
    E('{{eval:b-a}}', M_ECART_MOINS, 'signe moins oublié', lambda t: t['b'] - t['a']),
    E('{{eval:-a-b}}', M_ECART_POSITIF, 'écart négatif', lambda t: -t['a'] - t['b'])])
case('0b491d0e', 1, 0, [dict(a=a, b=b) for a in R(3, 20) for b in R(1, 19) if b < a],
     lambda t: t['a'] - t['b'], [
    E('{{eval:a+b}}', M_ECART_DIST_ADD, 'distances à zéro additionnées', lambda t: t['a'] + t['b']),
    E('{{eval:b-a}}', M_ECART_POSITIF, 'écart négatif', lambda t: t['b'] - t['a'])])
case('0b491d0e', 2, 0, [dict(A=A, B=B) for A in R(11, 99) for B in R(11, 199) if A % 10 and B % 10],
     lambda t: Fr(t['A'] + t['B'], 10), [
    E('{{eval:(B-A)/10;d}}', M_ECART_MOINS, 'signe moins oublié', lambda t: Fr(t['B'] - t['A'], 10)),
    E('{{eval:-(A+B)/10;d}}', M_ECART_POSITIF, 'écart négatif', lambda t: -Fr(t['A'] + t['B'], 10))],
    spec_vars=lambda t: dict(A=str(t['A']), B=str(t['B']), x=dec(t['A']), y=dec(t['B'])))

# --- 1b866448 Transformer une soustraction en addition (forme exigée : addition) ---------------
T_ab9 = [dict(a=a, b=b) for a in R(2, 9) for b in R(2, 9)]
case('1b866448', 0, 0, T_ab9, lambda t: -t['a'] + t['b'], [
    E('-{{a}}+(-{{b}})', M_SOUS_NEG, 'signe du nombre soustrait gardé', lambda t: -t['a'] - t['b'],
      lambda t: '-%d+(-%d)' % (t['a'], t['b'])),
    E('{{a}}+{{b}}', M_PREMIER_MOINS, 'signe du premier nombre oublié', lambda t: t['a'] + t['b'],
      lambda t: '%d+%d' % (t['a'], t['b']))])
case('1b866448', 1, 0, T_ab9, lambda t: t['a'] + t['b'], [
    E('{{a}}+(-{{b}})', M_SOUS_NEG, 'signe du nombre soustrait gardé', lambda t: t['a'] - t['b'],
      lambda t: '%d+(-%d)' % (t['a'], t['b'])),
    G(E('-{{a}}+{{b}}', M_PREMIER_CHANGE, 'signe du premier nombre changé', lambda t: -t['a'] + t['b'],
        lambda t: '-%d+%d' % (t['a'], t['b'])), lambda t: t['a'] != t['b'], 'a!=b', 0)])
case('1b866448', 2, 0, T_ab9, lambda t: t['a'] - t['b'], [
    E('{{a}}+{{b}}', M_SOUS_POS, 'signe du nombre soustrait gardé', lambda t: t['a'] + t['b'],
      lambda t: '%d+%d' % (t['a'], t['b'])),
    G(E('-{{a}}+{{b}}', M_PREMIER_CHANGE, 'signe du premier nombre changé', lambda t: -t['a'] + t['b'],
        lambda t: '-%d+%d' % (t['a'], t['b'])), lambda t: t['a'] != t['b'], 'a!=b', 0)])
case('1b866448', 3, 0, T_ab9, lambda t: -t['a'] - t['b'], [
    E('-{{a}}+{{b}}', M_SOUS_POS, 'signe du nombre soustrait gardé', lambda t: -t['a'] + t['b'],
      lambda t: '-%d+%d' % (t['a'], t['b'])),
    G(E('{{a}}+(-{{b}})', M_PREMIER_MOINS, 'signe du premier nombre oublié', lambda t: t['a'] - t['b'],
        lambda t: '%d+(-%d)' % (t['a'], t['b'])), lambda t: t['a'] != t['b'], 'a!=b', 0)])

# --- 26cfe6ef a − (a + b) ------------------------------------------------------------------------
T_dep = [dict(a=a, b=b) for a in R(1, 8) for b in R(1, 9 - a)]
case('26cfe6ef', 0, 0, T_dep, lambda t: -t['b'], [
    E('{{b}}', M_DEPASSE_SIGNE, 'signe oublié', lambda t: t['b']),
    E('{{eval:2*a+b}}', M_DEPASSE_ADD, 'nombres additionnés', lambda t: 2 * t['a'] + t['b'])])

# --- 31144f5f (−a) + (−b) ------------------------------------------------------------------------
case('31144f5f', 0, 0, [dict(a=a, b=b) for a in R(1, 9) for b in R(1, 9)],
     lambda t: -t['a'] - t['b'], [
    E('{{eval:a+b}}', M_DEUX_NEG_SIGNE, 'signe oublié', lambda t: t['a'] + t['b']),
    E('{{eval:-abs(a-b)}}', M_DEUX_NEG_DIST, 'distances à zéro soustraites', lambda t: -abs(t['a'] - t['b'])),
    G(E('{{eval:abs(a-b)}}', M_DEUX_NEG_DIST, 'distances à zéro soustraites, signe oublié',
        lambda t: abs(t['a'] - t['b'])), lambda t: t['a'] != t['b'], 'a!=b', 0)])

# --- 347eb0d0 droite graduée, entiers ----------------------------------------------------------
case('347eb0d0', 0, 0, [dict(a=a, b=b) for a in R(1, 7) for b in R(1, 8)], lambda t: -t['a'] + t['b'], [
    E('{{eval:-a-b}}', M_DIST_ADD, 'distances à zéro additionnées', lambda t: -t['a'] - t['b']),
    E('{{eval:a+b}}', M_MOINS_OUBLIES, 'signes oubliés', lambda t: t['a'] + t['b']),
    G(E('{{eval:a-b}}', M_SIGNE_LOIN, 'signe', lambda t: t['a'] - t['b']),
      lambda t: t['a'] != t['b'], 'a!=b', 0)])
case('347eb0d0', 1, 0, [dict(a=a, b=b) for a in R(1, 6) for b in R(1, 7 - a)], lambda t: -t['a'] - t['b'], [
    E('{{eval:b-a}}', M_SOUS_POS, 'soustraction changée en addition', lambda t: t['b'] - t['a']),
    E('{{eval:a+b}}', M_DEUX_NEG, 'signe oublié', lambda t: t['a'] + t['b']),
    G(E('{{eval:a-b}}', M_PREMIER_NEG_OUBLIE, 'signe du premier nombre oublié', lambda t: t['a'] - t['b']),
      lambda t: t['a'] != t['b'], 'a!=b', 0)])
case('347eb0d0', 2, 0, [dict(a=a, b=b) for a in R(1, 7) for b in R(a + 1, 8)], lambda t: t['a'] - t['b'], [
    E('{{eval:b-a}}', M_ORDRE_INVERSE, 'soustraction dans l\'autre sens', lambda t: t['b'] - t['a']),
    E('{{eval:a+b}}', M_AVANCE, 'addition au lieu de soustraction', lambda t: t['a'] + t['b']),
    E('{{eval:-a-b}}', M_PREMIER_POS, 'premier nombre pris négatif', lambda t: -t['a'] - t['b'])])

# --- 3c0464a3 (−a) + (a + b) ---------------------------------------------------------------------
case('3c0464a3', 0, 0, T_dep, lambda t: t['b'], [
    E('{{eval:-b}}', M_SIGNE_LOIN, 'signe', lambda t: -t['b']),
    E('{{eval:2*a+b}}', M_DIST_ADD, 'distances à zéro additionnées', lambda t: 2 * t['a'] + t['b']),
    E('{{eval:-2*a-b}}', M_DIST_ADD_MOINS, 'distances à zéro additionnées, signe moins',
      lambda t: -2 * t['a'] - t['b'])])

# --- 469f1c9d température et altitude ------------------------------------------------------------
T_temp = [dict(a=a, b=b) for a in R(2, 12) for b in R(3, 20) if b > a]
case('469f1c9d', 0, 0, T_temp, lambda t: t['b'] - t['a'], [
    E('{{eval:a+b}}', M_T_DEPART_NEG, 'signe de départ oublié', lambda t: t['a'] + t['b']),
    E('{{eval:-a-b}}', M_T_MONTE, 'hausse enlevée', lambda t: -t['a'] - t['b']),
    E('{{eval:a-b}}', M_SIGNE_LOIN, 'signe', lambda t: t['a'] - t['b'])])
case('469f1c9d', 1, 0, T_temp, lambda t: t['a'] - t['b'], [
    E('{{eval:a+b}}', M_T_BAISSE, 'baisse ajoutée', lambda t: t['a'] + t['b']),
    E('{{eval:b-a}}', M_SIGNE_LOIN, 'signe', lambda t: t['b'] - t['a']),
    E('{{eval:-a-b}}', M_T_DEPART_POS, 'départ pris négatif', lambda t: -t['a'] - t['b'])])


def alt(t):
    return dict(A=str(t['A']), B=str(t['B']), a=str(10 * t['A']), b=str(10 * t['B']))


def A_(t):
    return 10 * t['A']


def B_(t):
    return 10 * t['B']


case('469f1c9d', 2, 0, [dict(A=A, B=B) for A in R(5, 30) for B in R(1, 20) if B < A], lambda t: B_(t) - A_(t), [
    E('{{eval:a+b}}', M_A_DEPART_NEG, 'signe de départ oublié', lambda t: A_(t) + B_(t)),
    E('{{eval:-a-b}}', M_A_REMONTE, 'remontée enlevée', lambda t: -A_(t) - B_(t)),
    E('{{eval:a-b}}', M_SIGNE_LOIN, 'signe', lambda t: A_(t) - B_(t))], spec_vars=alt)
case('469f1c9d', 3, 0, [dict(A=A, B=B) for A in R(5, 30) for B in R(1, 20)], lambda t: -A_(t) - B_(t), [
    E('{{eval:b-a}}', M_A_DESCEND, 'descente ajoutée', lambda t: B_(t) - A_(t)),
    G(E('{{eval:a-b}}', M_A_DEPART_NEG, 'signe de départ oublié', lambda t: A_(t) - B_(t)),
      lambda t: t['A'] != t['B'], 'a!=b', 2),
    E('{{eval:a+b}}', M_A_NEGATIVE, 'signe oublié', lambda t: A_(t) + B_(t))], spec_vars=alt)

# --- 5b53b1be droite graduée en demis (premier nombre a,5) ---------------------------------------


def h(t):
    return t['a'] + Fr(1, 2)


case('5b53b1be', 0, 0, [dict(a=a, b=b) for a in R(1, 3) for b in R(1, 4)], lambda t: -h(t) + t['b'], [
    E('{{eval:-a-0.5-b;d}}', M_DIST_ADD, 'distances à zéro additionnées', lambda t: -h(t) - t['b']),
    E('{{eval:a+0.5+b;d}}', M_MOINS_OUBLIES, 'signes oubliés', lambda t: h(t) + t['b']),
    E('{{eval:a+0.5-b;d}}', M_SIGNE_LOIN, 'signe', lambda t: h(t) - t['b'])])
case('5b53b1be', 1, 0, [dict(a=a, b=b) for a in R(1, 2) for b in R(1, 3 - a)], lambda t: -h(t) - t['b'], [
    E('{{eval:b-a-0.5;d}}', M_SOUS_POS, 'soustraction changée en addition', lambda t: t['b'] - h(t)),
    E('{{eval:a+0.5+b;d}}', M_DEUX_NEG, 'signe oublié', lambda t: h(t) + t['b']),
    E('{{eval:a+0.5-b;d}}', M_PREMIER_NEG_OUBLIE, 'signe du premier nombre oublié', lambda t: h(t) - t['b'])])
case('5b53b1be', 2, 0, [dict(a=a, b=b) for a in R(1, 2) for b in R(a + 1, 4)], lambda t: h(t) - t['b'], [
    E('{{eval:b-a-0.5;d}}', M_ORDRE_INVERSE, 'soustraction dans l\'autre sens', lambda t: t['b'] - h(t)),
    E('{{eval:a+0.5+b;d}}', M_AVANCE, 'addition au lieu de soustraction', lambda t: h(t) + t['b']),
    E('{{eval:-a-0.5-b;d}}', M_PREMIER_POS, 'premier nombre pris négatif', lambda t: -h(t) - t['b'])])

# --- abc5d417 somme de quatre relatifs (pas tous du même signe) -----------------------------------
PM = [s * k for k in R(2, 9) for s in (1, -1)]
T_abcd = [dict(a=a, b=b, c=c, d=d) for a in PM for b in PM for c in PM for d in PM
          if -4 < sum(1 if x > 0 else -1 for x in (a, b, c, d)) < 4]


def S(t):
    return t['a'] + t['b'] + t['c'] + t['d']


def SA(t):
    return abs(t['a']) + abs(t['b']) + abs(t['c']) + abs(t['d'])


case('abc5d417', 0, 0, T_abcd, S, [
    E('{{eval:abs(a)+abs(b)+abs(c)+abs(d)}}', M_SOMME_DIST, 'distances à zéro additionnées', SA),
    G(E('{{eval:-a-b-c-d}}', M_SOMME_SIGNE, 'signe', lambda t: -S(t)), lambda t: S(t) != 0, 'a+b+c+d!=0', 0),
    G(E('{{eval:a+b+c-d}}', M_DERNIER_SIGNE, 'dernier nombre avec le signe contraire',
        lambda t: t['a'] + t['b'] + t['c'] - t['d']),
      lambda t: (t['a'] + t['b'] + t['c'] - t['d'] - SA(t)) * (t['a'] + t['b'] + t['c']) != 0,
      '(a+b+c-d-abs(a)-abs(b)-abs(c)-abs(d))*(a+b+c)!=0', 0)])

# --- b896b6ce deux opposés -----------------------------------------------------------------------
T_a15 = [dict(a=a) for a in R(1, 15)]
for vi in (0, 1):
    case('b896b6ce', vi, 0, T_a15, lambda t: 0, [
        E('{{eval:-2*a}}', M_OPP_DIST_NEG, 'distances à zéro additionnées', lambda t: -2 * t['a']),
        E('{{eval:2*a}}', M_OPP_DIST_POS, 'signe moins oublié', lambda t: 2 * t['a'])])

# --- d5d1f676 décimaux relatifs ------------------------------------------------------------------
D2 = [n for n in R(11, 99) if n % 10]


def xyz(t):
    return dict(A=str(t['A']), B=str(t['B']), C=str(t['C']), x=dec(t['A']), y=dec(t['B']), z=dec(t['C']))


T_d0 = [dict(A=A, B=B, C=C) for A in D2 for B in D2 for C in D2]
case('d5d1f676', 0, 0, T_d0, lambda t: Fr(-t['A'] + t['B'] - t['C'], 10), [
    E('{{eval:(A+B+C)/10;d}}', M_MOINS_OUBLIES, 'signes oubliés', lambda t: Fr(t['A'] + t['B'] + t['C'], 10)),
    E('{{eval:-(A+B+C)/10;d}}', M_D_TOUS_NEG, 'tous pris négatifs', lambda t: -Fr(t['A'] + t['B'] + t['C'], 10)),
    G(E('{{eval:(A-B+C)/10;d}}', M_D_OPPOSE, 'signe', lambda t: Fr(t['A'] - t['B'] + t['C'], 10)),
      lambda t: t['B'] - t['A'] - t['C'] != 0, 'B-A-C!=0', 0)], spec_vars=xyz)
T_d1 = [t for t in T_d0 if t['B'] != t['C'] and t['A'] != t['B'] and t['A'] != t['C']]
case('d5d1f676', 1, 0, T_d1, lambda t: Fr(t['B'] - t['C'], 10), [
    E('{{eval:(B+C)/10;d}}', M_D_DERNIER, 'signe du dernier oublié', lambda t: Fr(t['B'] + t['C'], 10)),
    E('{{eval:(C-B)/10;d}}', M_D_OPPOSE, 'signe', lambda t: Fr(t['C'] - t['B'], 10)),
    G(E('{{eval:(2*A+B-C)/10;d}}', M_D_OPPOSES, 'opposés non annulés', lambda t: Fr(2 * t['A'] + t['B'] - t['C'], 10)),
      lambda t: t['A'] + t['B'] - t['C'] != 0, 'A+B-C!=0', 0)], spec_vars=xyz)

# --- 6661b9ae addition à trou n + ? = s ----------------------------------------------------------
T_trou = [dict(a=a, d=d, b=b, f=f, c=c, g=g) for a in R(1, 8) for d in R(1, 9 - a) for b in R(1, 8)
          for f in R(1, 9 - b) for c in R(1, 8) for g in R(1, 9 - c)]


def N(t):
    return 100 * t['a'] + 10 * t['b'] + t['c']


def M(t):
    return 100 * t['d'] + 10 * t['f'] + t['g']


case('6661b9ae', 0, 0, T_trou, M, [
    E('{{eval:2*(a*100 + b*10 + c) + d*100 + f*10 + g}}', M_TROU_ADD, 'addition au lieu de soustraction',
      lambda t: 2 * N(t) + M(t)),
    E('{{eval:a*100 + b*10 + c + d*100 + f*10 + g}}', M_TROU_TOTAL, 'total recopié', lambda t: N(t) + M(t))])


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def effectif(cs, i, t):
    """L'erreur i effective sous le tirage t (après sa garde) : (valeur, message, indice)."""
    e = cs['erreurs'][i]
    if 'garde' in e and not e['garde'][0](t):
        return effectif(cs, e['repli'], t)
    return Fr(e['val'](t)), e['msg'], i


def verifier():
    n = 0
    doublons = {}
    for cs in CASES:
        assert cs['tirages'], cs['id8']
        for t in cs['tirages']:
            juste = Fr(cs['juste'](t))
            vus = {}
            for i in range(len(cs['erreurs'])):
                v, m, j = effectif(cs, i, t)
                assert v != juste, (cs['id8'], cs['vi'], t, i, v)
                if v in vus:
                    # même valeur : seulement le doublon inerte d'une même erreur (même message)
                    assert vus[v] == (m, j), (cs['id8'], cs['vi'], t, i, v)
                    doublons[(cs['id8'], cs['vi'])] = doublons.get((cs['id8'], cs['vi']), 0) + 1
                vus[v] = (m, j)
            n += 1
    print('tirages vérifiés :', n)
    for k, c in sorted(doublons.items()):
        print('  doublons inertes (garde repliée)', k, c, 'tirages')


def gabarit(cs, i, champ):
    e = cs['erreurs'][i]
    texte = e['rep'] if champ == 'rep' else e['msg']
    if 'garde' in e:
        return '{{if:' + e['garde'][1] + '|' + texte + '|' + gabarit(cs, e['repli'], champ) + '}}'
    return texte


def tirage_de_spec(cs, i):
    """Un tirage « ordinaire » où l'erreur i n'est pas repliée : celui du milieu de la liste."""
    e = cs['erreurs'][i]
    ok = [t for t in cs['tirages'] if 'garde' not in e or e['garde'][0](t)]
    assert ok, (cs['id8'], cs['vi'], i)
    return ok[len(ok) // 2]


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    par_modele = {}
    for cs in CASES:
        par_modele.setdefault(cs['id8'], []).append(cs)
    total = 0
    for id8, css in par_modele.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = copy.deepcopy(json.load(f))
        nerr = nspecs = 0
        for cs in css:
            v = m['variations'][cs['vi']]
            blank = v['blanks'][cs['bi']]
            assert len(v['blanks']) == 1, (id8, cs['vi'])
            assert 'expectedErrors' not in blank, (id8, cs['vi'], cs['bi'])
            blank['expectedErrors'] = [
                {'answer': gabarit(cs, i, 'rep'), 'message': gabarit(cs, i, 'msg'),
                 'label': cs['erreurs'][i]['label']} for i in range(len(cs['erreurs']))]
            nerr += len(cs['erreurs'])
            for i, e in enumerate(cs['erreurs']):
                t = tirage_de_spec(cs, i)
                reponse = e['tap'](t) if e['tap'] else tape(e['val'](t))
                spec = {
                    'description': 'Erreur prévue (%s) : %s' % (e['label'], reponse),
                    'variationIndex': cs['vi'],
                    'variables': cs['spec_vars'](t),
                    'answers': [reponse],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e['msg']}}
                if len(m['variations']) == 1 and all('variationIndex' not in s for s in m.get('testSpecs', [])):
                    del spec['variationIndex']
                m.setdefault('testSpecs', []).append(spec)
                nspecs += 1
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        total += nerr
        print(id8, nerr, 'erreurs,', nspecs, 'specs')
    print(len(par_modele), 'modèles écrits dans', SORTIE, ';', total, 'erreurs')


main()
