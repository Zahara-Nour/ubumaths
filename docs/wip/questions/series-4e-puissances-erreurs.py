"""Ajoute les erreurs prévues (et leurs specs) aux 10 modèles publiés repris dans les séries du chapitre
« Puissances » de 4e : 3fe98dd9 (v0 à v5), d9f2003b (v0 à v5), 9f660581 (v0, v1), 2d8e7948, ac0e5b62,
ae8ad17a, 27d0361f, de2cd6a1, 2e9b26b0 (v0 à v2), 0fe6015f (v0 à v3). Chantier series-4e-puissances,
phase 0 du lot validée par David le 2026-12-19.

Source : l'instantané de prod `scripts/questions/4e-series-puissances-publies/` ; sortie :
`scripts/questions/4e-series-puissances-erreurs/`, lot `puissances-erreurs-4` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.
Variations à choix (2e9b26b0 v3, 0fe6015f v4) et 3fe98dd9 v6, v7 (déjà deux erreurs) : rien.

Le juge compare la VALEUR : une erreur qui tombe sur la bonne réponse ou sur une autre erreur de la case
porte une garde : sur ces tirages, elle reprend une autre erreur de la case (« doublon inerte »), par
`{{if:garde|erreur|autre}}` dans la réponse et dans le message. `verifier()` parcourt TOUS les tirages.
Base littérale (3fe98dd9, d9f2003b : `a` vaut une lettre ou un nombre) : la valeur est un monôme
(coefficient, exposant), `a × 2` ≠ `a²` ; la condition `a!=2` vaut vrai pour une lettre (jugée par le
moteur, vérifié).

Écarts à la phase 0, dits à David :
- 27d0361f, de2cd6a1 : « bases multipliées » ne s'écrit pas dans une case d'exposant (l'exposant reste
  juste) ; troisième erreur = « exposants soustraits » (|b − c|, confusion avec la règle du quotient).
- 2e9b26b0 v0 : sur n = 2, l'erreur « n² » devient « n + 1 » (n² = 2n), avec son message ; le nom court
  est donc « Exposant au carré ou + 1 » (un nom court ne porte pas de condition).

Usage : python3 docs/wip/questions/series-4e-puissances-erreurs.py [--soucis]
"""
import copy
import json
import os
import re
from collections import Counter
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-puissances-publies'
SORTIE = 'scripts/questions/4e-series-puissances-erreurs'


# Tirages (domaines et conditions des modèles, énumérés)

LETTRES = ['a', 'b', 'c', 'x', 'y']
A_BASE = LETTRES + list(range(2, 11))
D_BASE = [{'a': a} for a in A_BASE]
D9F_0 = [{'a': a} for a in range(-9, 0)]
D9F_1 = [{'a': a} for a in range(1, 10)]
D2D8 = [{'a': a} for a in range(0, 6)]
DAC0 = [{'a': a, 'b': b} for a in range(0, 6) for b in range(2, 10)]
DAE8 = [{'a': a, 'b': b} for a in range(1, 6) for b in range(2, 10)]
D27D = [{'a': a, 'b': b, 'c': c} for a in A_BASE for b in range(2, 6) for c in range(2, 6)]
DDE2 = [{'b': b, 'c': c} for b in range(1, 10) for c in range(1, 10)]
D2E9 = [{'a': a, 'b': b, 'n': n} for a in range(2, 6) for b in range(2, 6) for n in range(2, 7) if a != b]
D2E9_2 = [{'n': n} for n in range(2, 7)]
D0FE_0 = [{'n': n} for n in range(3, 11)]
D0FE_1 = [{'n': n} for n in range(3, 7)]
D0FE_2 = [{'k': k} for k in range(3, 7)]
D0FE_3 = [{'k': k} for k in range(1, 4)]


# Valeurs et écritures tapées

def ent(n):
    return Fr(n), espaces(n)


def espaces(n):
    """Entier tapé avec l'espace des milliers (`10\\,000`), comme dans les specs existantes."""
    s = str(abs(n))
    if abs(n) >= 1000:
        groupes = []
        while s:
            groupes.insert(0, s[-3:])
            s = s[:-3]
        s = '\\,'.join(groupes)
    return ('-' if n < 0 else '') + s


def mono(a, coef, puiss):
    """coef × a^puiss : nombre si `a` est un nombre, monôme (coefficient, exposant) si c'est une lettre."""
    if isinstance(a, str):
        return ('L', coef, puiss)
    return Fr(coef * a ** puiss)


def tape_facteurs(a, k):
    return '\\times '.join([str(a)] * k) if isinstance(a, str) else '\\times'.join([str(a)] * k)


def tape_puiss(a, k):
    return str(a) if k == 1 else f'{a}^{{{k}}}'


def resoudre(texte, t):
    """Message tel que résolu pour les variables d'une spec (entiers seulement)."""
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(t[m.group(1)]), texte)


def garde_ok(garde, t):
    return eval(garde.replace('&&', ' and '), {}, dict(t))


def err(answer, calc, msg, label, garde=None, repli=0):
    """answer : gabarit ; calc(t) -> (valeur, écriture tapée) ; garde : condition `{{if:…}}` (sans `||`) ;
    repli : indice de l'erreur reprise quand la garde est fausse, ou une autre erreur (dict)."""
    return {'answer': answer, 'calc': calc, 'msg': msg, 'label': label, 'garde': garde, 'repli': repli}


# Messages

BASE_X_EXP = ("Tu as multiplié la base par l'exposant : l'exposant compte les facteurs égaux à la "
              "base.")
FACT_MOINS = "Tu as écrit un facteur de moins : l'exposant donne le nombre de facteurs."
FACT_PLUS = "Tu as écrit un facteur de trop : l'exposant donne le nombre de facteurs."
SOMME = ("Tu as calculé comme pour une somme : un produit de facteurs égaux s'écrit avec un exposant, qui "
         "compte les facteurs.")
SIGNES_X = "Tu as compté les signes $\\times$ : l'exposant compte les facteurs, pas les multiplications."
PUISS_PLUS = "Tu as compté un facteur de trop : l'exposant est le nombre de facteurs."
CARRE_SIGNE = ("Tu as gardé le signe moins : le carré d'un nombre négatif est positif, car moins par moins "
               "donne plus.")
CARRE_DOUBLE = ("Tu as multiplié par $2$ : le carré d'un nombre, c'est ce nombre multiplié par "
                "lui-même.")
CARRE_DOUBLE_POS = ("Tu as pris le double, sans son signe : le carré d'un nombre, c'est ce nombre multiplié "
                    "par lui-même.")
SIGNE_SOUS = ("Tu as mis le signe sous le carré : sans parenthèses, le carré ne porte que sur le nombre, le "
              "moins reste devant.")
DOUBLE_SIGNE = ("Tu as pris le double et perdu le signe moins : le carré d'un nombre, c'est ce nombre "
                "multiplié par lui-même.")
DIX_X_EXP = ("Tu as multiplié $10$ par l'exposant : une puissance de $10$ s'écrit avec un $1$ suivi "
             "d'autant de zéros que l'exposant.")
ZERO_PLUS = "Tu as écrit un zéro de trop : l'exposant donne le nombre de zéros après le $1$."
ZERO_MOINS = "Tu as oublié un zéro : l'exposant donne le nombre de zéros après le $1$."
ZERO_PLUS_B = "Tu as écrit un zéro de trop : l'exposant de $10$ donne le nombre de zéros."
ZERO_MOINS_B = "Tu as oublié un zéro : l'exposant de $10$ donne le nombre de zéros."
B_10_A = ("Tu as multiplié par $10$ puis par l'exposant : $10$ élevé à une puissance, c'est un $1$ suivi "
          "d'autant de zéros que l'exposant.")
EXP_CHIFFRES = ("Tu as pris le nombre de chiffres pour exposant : l'exposant compte seulement les "
                "zéros.")
EXP_ZERO_OUBLI = "Tu as oublié un zéro : l'exposant compte tous les zéros du nombre."
B_OUBLI = ("Tu as oublié le chiffre ${{b}}$ : le nombre s'écrit ${{b}}$ multiplié par une puissance "
           "de $10$.")
EXP_MULT = ("Tu as multiplié les exposants : pour multiplier deux puissances d'un même nombre, on "
            "additionne les exposants.")
EXP_MAX = ("Tu as gardé le plus grand exposant : pour multiplier deux puissances d'un même nombre, on "
           "additionne les exposants.")
EXP_SOUS = ("Tu as soustrait les exposants : on les soustrait pour diviser deux puissances ; pour les "
            "multiplier, on les additionne.")
EXP_MULT_10 = ("Tu as multiplié les exposants : pour multiplier deux puissances de $10$, on additionne "
               "les exposants.")
EXP_MAX_10 = ("Tu as gardé le plus grand exposant : pour multiplier deux puissances de $10$, on "
              "additionne les exposants.")
EXP_SOUS_10 = ("Tu as soustrait les exposants : on les soustrait pour diviser deux puissances de $10$ ; "
               "pour les multiplier, on les additionne.")
PROD_UN = "Tu as gardé l'exposant $1$ : chaque facteur du produit est élevé à la puissance ${{n}}$."
PROD_DOUBLE = ("Tu as doublé l'exposant : chaque facteur du produit est élevé à la même puissance, "
               "${{n}}$.")
PROD_CARRE = ("Tu as élevé l'exposant au carré : chaque facteur du produit est élevé à la même "
              "puissance, ${{n}}$.")
PROD_PLUS_UN = ("Tu as ajouté $1$ à l'exposant : chaque facteur du produit est élevé à la même "
                "puissance, ${{n}}$.")
MEME_EXP_ADD = ("Tu as additionné les exposants : pour multiplier deux puissances de même exposant, on "
                "multiplie les bases et l'exposant reste le même.")
MEME_EXP_BASES = "Tu as additionné les bases : on les multiplie, et l'exposant reste le même."
DEUX_CINQ_ADD = ("Tu as additionné les exposants : on multiplie les bases, $2 \\times 5 = 10$, et "
                 "l'exposant reste le même.")
DEUX_CINQ_BASES = ("Tu as additionné les bases : on les multiplie, $2 \\times 5 = 10$, et l'exposant "
                   "reste le même.")
BACT_PLUS = ("Tu as compté une heure de trop : au bout de ${{n}}$ heures, le nombre de bactéries a doublé "
             "${{n}}$ fois.")
BACT_MOINS = ("Tu as compté une heure de moins : au bout de ${{n}}$ heures, le nombre de bactéries a "
              "doublé ${{n}}$ fois.")
BACT_2 = "Tu as mis $2$ en exposant : $2$ est la base ; l'exposant compte les doublements, un par heure."
BACT_2N = ("Tu as multiplié $2$ par l'exposant : une puissance est un produit de facteurs égaux, ici des "
           "$2$.")
BACT_N2 = ("Tu as inversé la base et l'exposant : on multiplie des $2$ entre eux, autant de fois que "
           "l'exposant.")
BACT_2N1 = ("Tu as doublé une fois de trop : on part d'une seule bactérie, qui double une fois par "
            "heure.")
MSG_PLUS = ("Tu as compté un envoi de trop : au {{n}}e envoi, le nombre a été multiplié ${{n}}$ fois "
            "par $3$.")
MSG_MOINS = ("Tu as compté un envoi de moins : au {{n}}e envoi, le nombre a été multiplié ${{n}}$ fois "
             "par $3$.")
MSG_3 = "Tu as mis $3$ en exposant : $3$ est la base ; l'exposant compte les envois."
MSG_3N = ("Tu as multiplié $3$ par l'exposant : à chaque envoi, le nombre de personnes est multiplié "
          "par $3$.")
MSG_N3 = ("Tu as inversé la base et l'exposant : on multiplie des $3$ entre eux, autant de fois que "
          "l'exposant.")
MSG_3N1 = ("Tu as compté un envoi de trop : au 1er envoi, $3$ personnes reçoivent déjà le "
           "message.")
CAD_10 = ("Tu as mis $10$ en exposant : $10$ est la base, le nombre de chiffres d'une molette ; "
          "l'exposant compte les molettes.")
CAD_PLUS = "Tu as compté une molette de trop : il y a un facteur $10$ par molette."
CAD_MOINS = "Tu as compté une molette de moins : il y a un facteur $10$ par molette."
CAD_10K = ("Tu as multiplié $10$ par le nombre de molettes : chaque molette multiplie le nombre de codes "
           "par $10$.")
CAD_9 = "Tu as compté $9$ chiffres par molette : de $0$ à $9$, il y en a $10$."
CAD_ZERO = ("Tu as oublié un zéro : une puissance de $10$ s'écrit avec un $1$ suivi d'autant de zéros "
            "que l'exposant.")
VOL_PLUS3 = ("Tu as ajouté $3$ à l'exposant : le volume est le produit de trois facteurs égaux à "
             "l'arête, l'exposant est donc multiplié par $3$.")
VOL_K = ("Tu as recopié l'exposant de l'arête : le volume est le produit de trois facteurs égaux à "
         "l'arête.")
VOL_K3 = ("Tu as élevé l'exposant au cube : le volume est le produit de trois facteurs égaux à l'arête, "
          "l'exposant est donc multiplié par $3$.")


# Erreurs des modèles à base littérale

def produit_errs(n):
    """3fe98dd9 : aⁿ → produit de n facteurs."""
    gardes = {2: 'a!=2', 3: 'a!=3', 4: 'a!=2'}
    facteurs = lambda k: '*'.join(['{{a}}'] * k)
    return [
        err('{{a}}*' + str(n), lambda t: (mono(t['a'], n, 1), f"{t['a']}\\times{n}"), BASE_X_EXP,
            'Base × exposant', gardes.get(n), 1),
        err(facteurs(n - 1), lambda t: (mono(t['a'], 1, n - 1), tape_facteurs(t['a'], n - 1)), FACT_MOINS,
            'Un facteur de moins'),
        err(facteurs(n + 1), lambda t: (mono(t['a'], 1, n + 1), tape_facteurs(t['a'], n + 1)), FACT_PLUS,
            'Un facteur de trop')]


def puissance_errs(n):
    """d9f2003b : produit de n facteurs → aⁿ."""
    gardes = {2: 'a!=2', 3: 'a!=3', 4: 'a!=2'}
    return [
        err(str(n) + '*{{a}}', lambda t: (mono(t['a'], n, 1), f"{n}{t['a']}" if isinstance(t['a'], str)
                                         else f"{n}\\times{t['a']}"), SOMME, 'Confusion avec une somme',
            gardes.get(n), 1),
        err('{{a}}' if n == 2 else '{{a}}^{' + str(n - 1) + '}',
            lambda t: (mono(t['a'], 1, n - 1), tape_puiss(t['a'], n - 1)), SIGNES_X, 'Signes × comptés'),
        err('{{a}}^{' + str(n + 1) + '}', lambda t: (mono(t['a'], 1, n + 1), tape_puiss(t['a'], n + 1)),
            PUISS_PLUS, 'Un facteur de trop')]


MAXBC = '{{if:b>=c|{{b}}|{{c}}}}'
ECART = '{{if:b>=c|{{eval:b-c}}|{{eval:c-b}}}}'


def exposants_errs(dix):
    """27d0361f (dix = False), de2cd6a1 (dix = True) : case exposant de aᵇ × aᶜ."""
    garde = 'b*c!=b+c && b!=1 && c!=1' if dix else 'b*c!=b+c'
    return [
        err('{{eval:b*c}}', lambda t: ent(t['b'] * t['c']), EXP_MULT_10 if dix else EXP_MULT,
            'Exposants multipliés', garde, 1),
        err(MAXBC, lambda t: ent(max(t['b'], t['c'])), EXP_MAX_10 if dix else EXP_MAX, 'Plus grand exposant'),
        err(ECART, lambda t: ent(abs(t['b'] - t['c'])), EXP_SOUS_10 if dix else EXP_SOUS,
            'Exposants soustraits')]


def produit_puissance_errs():
    """2e9b26b0 v0, chaque case : (a × b)ⁿ = a^? × b^?."""
    plus_un = err('{{eval:n+1}}', lambda t: ent(t['n'] + 1), PROD_PLUS_UN, 'Exposant au carré ou + 1')
    return [
        err('1', lambda t: ent(1), PROD_UN, 'Exposant 1'),
        err('{{eval:2*n}}', lambda t: ent(2 * t['n']), PROD_DOUBLE, 'Exposant doublé'),
        err('{{eval:n*n}}', lambda t: ent(t['n'] ** 2), PROD_CARRE, 'Exposant au carré ou + 1', 'n!=2',
            plus_un)]


def puiss10(b, k):
    return f'{b}\\times10^{{{k}}}'


# Pour chaque modèle : {variation: (tirages, [(case, valeur juste, [erreurs])])}
LOTS = {
    '3fe98dd9': {vi: (D_BASE, [(0, (lambda n: lambda t: mono(t['a'], 1, n))(vi + 2), produit_errs(vi + 2))])
                 for vi in range(6)},
    'd9f2003b': {vi: (D_BASE, [(0, (lambda n: lambda t: mono(t['a'], 1, n))(vi + 2), puissance_errs(vi + 2))])
                 for vi in range(6)},
    '9f660581': {
        0: (D9F_0, [(0, lambda t: Fr(t['a'] ** 2), [
            err('{{eval:-a*a}}', lambda t: ent(-t['a'] ** 2), CARRE_SIGNE, 'Signe gardé'),
            err('{{eval:2*a}}', lambda t: ent(2 * t['a']), CARRE_DOUBLE, 'Double', 'a+2!=0'),
            err('{{eval:-2*a}}', lambda t: ent(-2 * t['a']), CARRE_DOUBLE_POS, 'Double sans signe', 'a+2!=0')])]),
        1: (D9F_1, [(0, lambda t: Fr(-t['a'] ** 2), [
            err('{{eval:a*a}}', lambda t: ent(t['a'] ** 2), SIGNE_SOUS, 'Signe sous le carré'),
            err('{{eval:-2*a}}', lambda t: ent(-2 * t['a']), CARRE_DOUBLE, 'Double', 'a!=2'),
            err('{{eval:2*a}}', lambda t: ent(2 * t['a']), DOUBLE_SIGNE, 'Double sans signe', 'a!=2')])]),
    },
    '2d8e7948': {0: (D2D8, [(0, lambda t: Fr(10 ** t['a']), [
        err('{{eval:10*a}}', lambda t: ent(10 * t['a']), DIX_X_EXP, '10 × exposant', 'a!=1', 1),
        err('{{eval:10^(a+1)}}', lambda t: ent(10 ** (t['a'] + 1)), ZERO_PLUS, 'Un zéro de trop'),
        err('{{eval:10^(a-1)}}', lambda t: ent(10 ** (t['a'] - 1)) if t['a'] > 0 else None, ZERO_MOINS,
            'Un zéro de moins', 'a>0')])])},
    'ac0e5b62': {0: (DAC0, [(0, lambda t: Fr(t['b'] * 10 ** t['a']), [
        err('{{eval:b*10^(a+1)}}', lambda t: ent(t['b'] * 10 ** (t['a'] + 1)), ZERO_PLUS_B, 'Un zéro de trop'),
        err('{{eval:b*10^(a-1)}}', lambda t: ent(t['b'] * 10 ** (t['a'] - 1)) if t['a'] > 0 else None,
            ZERO_MOINS_B, 'Un zéro de moins', 'a>0'),
        err('{{eval:b*10*a}}', lambda t: ent(t['b'] * 10 * t['a']), B_10_A, 'b × 10 × exposant', 'a>1')])])},
    'ae8ad17a': {0: (DAE8, [(0, lambda t: Fr(t['b'] * 10 ** t['a']), [
        err('{{b}}*10^{ {{eval:a+1}} }', lambda t: (Fr(t['b'] * 10 ** (t['a'] + 1)), puiss10(t['b'], t['a'] + 1)),
            EXP_CHIFFRES, 'Exposant = nombre de chiffres'),
        err('{{b}}*10^{ {{eval:a-1}} }', lambda t: (Fr(t['b'] * 10 ** (t['a'] - 1)), puiss10(t['b'], t['a'] - 1)),
            EXP_ZERO_OUBLI, 'Un zéro oublié'),
        err('10^{ {{a}} }', lambda t: (Fr(10 ** t['a']), f"10^{{{t['a']}}}"), B_OUBLI, 'Chiffre oublié')])])},
    '27d0361f': {0: (D27D, [(0, lambda t: Fr(t['b'] + t['c']), exposants_errs(False))])},
    'de2cd6a1': {0: (DDE2, [(0, lambda t: Fr(t['b'] + t['c']), exposants_errs(True))])},
    '2e9b26b0': {
        0: (D2E9, [(0, lambda t: Fr(t['n']), produit_puissance_errs()),
                   (1, lambda t: Fr(t['n']), produit_puissance_errs())]),
        1: (D2E9, [(0, lambda t: Fr((t['a'] * t['b']) ** t['n']), [
            err('{{eval:a*b}}^{ {{eval:2*n}} }',
                lambda t: (Fr((t['a'] * t['b']) ** (2 * t['n']), 1), f"{t['a'] * t['b']}^{{{2 * t['n']}}}"),
                MEME_EXP_ADD, 'Exposants additionnés'),
            err('{{eval:a+b}}^{ {{n}} }',
                lambda t: (Fr((t['a'] + t['b']) ** t['n']), f"{t['a'] + t['b']}^{{{t['n']}}}"),
                MEME_EXP_BASES, 'Bases additionnées')])]),
        2: (D2E9_2, [(0, lambda t: Fr(10 ** t['n']), [
            err('{{eval:10^(2*n)}}', lambda t: ent(10 ** (2 * t['n'])), DEUX_CINQ_ADD, 'Exposants additionnés'),
            err('{{eval:7^n}}', lambda t: ent(7 ** t['n']), DEUX_CINQ_BASES, 'Bases additionnées'),
            err('{{eval:10*n}}', lambda t: ent(10 * t['n']), DIX_X_EXP, '10 × exposant')])]),
    },
    '0fe6015f': {
        0: (D0FE_0, [
            (0, lambda t: Fr(t['n']), [
                err('{{eval:n+1}}', lambda t: ent(t['n'] + 1), BACT_PLUS, 'Exposant + 1'),
                err('{{eval:n-1}}', lambda t: ent(t['n'] - 1), BACT_MOINS, 'Exposant − 1'),
                err('2', lambda t: ent(2), BACT_2, 'Exposant 2', 'n!=3')]),
            (1, lambda t: Fr(2 ** t['n']), [
                err('{{eval:2*n}}', lambda t: ent(2 * t['n']), BACT_2N, '2 × exposant'),
                err('{{eval:n^2}}', lambda t: ent(t['n'] ** 2), BACT_N2, 'Base et exposant inversés', 'n!=4'),
                err('{{eval:2^(n+1)}}', lambda t: ent(2 ** (t['n'] + 1)), BACT_2N1, 'Un doublement de trop')])]),
        1: (D0FE_1, [
            (0, lambda t: Fr(t['n']), [
                err('{{eval:n+1}}', lambda t: ent(t['n'] + 1), MSG_PLUS, 'Exposant + 1'),
                err('{{eval:n-1}}', lambda t: ent(t['n'] - 1), MSG_MOINS, 'Exposant − 1'),
                err('3', lambda t: ent(3), MSG_3, 'Exposant 3', 'n>4')]),
            (1, lambda t: Fr(3 ** t['n']), [
                err('{{eval:3*n}}', lambda t: ent(3 * t['n']), MSG_3N, '3 × exposant'),
                err('{{eval:n^3}}', lambda t: ent(t['n'] ** 3), MSG_N3, 'Base et exposant inversés', 'n!=3'),
                err('{{eval:3^(n+1)}}', lambda t: ent(3 ** (t['n'] + 1)), MSG_3N1, 'Un envoi de trop')])]),
        2: (D0FE_2, [
            (0, lambda t: Fr(t['k']), [
                err('10', lambda t: ent(10), CAD_10, 'Exposant 10'),
                err('{{eval:k+1}}', lambda t: ent(t['k'] + 1), CAD_PLUS, 'Exposant + 1'),
                err('{{eval:k-1}}', lambda t: ent(t['k'] - 1), CAD_MOINS, 'Exposant − 1')]),
            (1, lambda t: Fr(10 ** t['k']), [
                err('{{eval:10*k}}', lambda t: ent(10 * t['k']), CAD_10K, '10 × molettes'),
                err('{{eval:9^k}}', lambda t: ent(9 ** t['k']), CAD_9, '9 chiffres'),
                err('{{eval:10^(k-1)}}', lambda t: ent(10 ** (t['k'] - 1)), CAD_ZERO, 'Un zéro de moins')])]),
        3: (D0FE_3, [(0, lambda t: Fr(3 * t['k']), [
            err('{{eval:k+3}}', lambda t: ent(t['k'] + 3), VOL_PLUS3, 'Exposant + 3'),
            err('{{k}}', lambda t: ent(t['k']), VOL_K, "Exposant de l'arête"),
            err('{{eval:k^3}}', lambda t: ent(t['k'] ** 3), VOL_K3, 'Exposant au cube', 'k!=1')])]),
    },
}


def repli_de(e, errs):
    return errs[e['repli']] if isinstance(e['repli'], int) else e['repli']


def effectif(e, errs, t):
    """Valeur et message effectifs d'une erreur sur un tirage (garde fausse → son repli)."""
    if e['garde'] and not garde_ok(e['garde'], t):
        return effectif(repli_de(e, errs), errs, t)
    v = e['calc'](t)
    assert v is not None, (e['msg'], t)
    return v[0], e['msg']


def verifier(strict=True):
    n_tirages = 0
    soucis = []
    for tid, lot in LOTS.items():
        for vi, (tirages, cases) in lot.items():
            for t in tirages:
                for ci, juste, errs in cases:
                    j = juste(t)
                    eff = [effectif(e, errs, t) for e in errs]
                    for k, (v, m) in enumerate(eff):
                        if v == j:
                            soucis.append((tid, vi, ci, k, 'juste', t))
                        for k2, (v2, m2) in enumerate(eff):
                            if k2 > k and v2 == v and m2 != m:
                                soucis.append((tid, vi, ci, (k, k2), 'doublon', t))
                n_tirages += 1
    if soucis:
        print(Counter(s[:5] for s in soucis))
        for s in soucis[:40]:
            print(s)
    if strict:
        assert not soucis
    print('tirages vérifiés :', n_tirages)
    return n_tirages


# Variables des specs ajoutées (toutes les gardes vraies), par modèle puis variation ; `x|x` = la lettre x
SPEC_VARS = {
    '3fe98dd9': {0: {'a': 5}, 1: {'a': 5}, 2: {'a': 'x'}, 3: {'a': 5}, 4: {'a': 'y'}, 5: {'a': 4}},
    'd9f2003b': {0: {'a': 5}, 1: {'a': 5}, 2: {'a': 'x'}, 3: {'a': 5}, 4: {'a': 'y'}, 5: {'a': 4}},
    '9f660581': {0: {'a': -7}, 1: {'a': 7}},
    '2d8e7948': {0: {'a': 3}},
    'ac0e5b62': {0: {'a': 3, 'b': 7}},
    'ae8ad17a': {0: {'a': 3, 'b': 7}},
    '27d0361f': {0: {'a': 6, 'b': 5, 'c': 3}},
    'de2cd6a1': {0: {'b': 7, 'c': 4}},
    '2e9b26b0': {0: {'a': 2, 'b': 3, 'n': 5}, 1: {'a': 2, 'b': 5, 'n': 3}, 2: {'n': 4}},
    '0fe6015f': {0: {'n': 6}, 1: {'n': 5}, 2: {'k': 4}, 3: {'k': 2}},
}


def construire(e, errs):
    """Réponse et message de l'erreur, gardes comprises (repli résolu récursivement)."""
    if not e['garde']:
        return e['answer'], e['msg']
    assert '||' not in e['garde']
    r_ans, r_msg = construire(repli_de(e, errs), errs)
    return ('{{if:' + e['garde'] + '|' + e['answer'] + '|' + r_ans + '}}',
            '{{if:' + e['garde'] + '|' + e['msg'] + '|' + r_msg + '}}')


def expected_error(e, errs):
    ans, msg = construire(e, errs)
    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
    return {'answer': ans, 'message': msg, 'label': e['label']}


def spec_variables(t):
    return {k: (f'{x}|{x}' if isinstance(x, str) else str(x)) for k, x in t.items()}


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        for vi, (tirages, cases) in lot.items():
            t = SPEC_VARS[tid][vi]
            assert t in tirages, (tid, vi, t)
            # Réponses justes des cases, pour les specs à plusieurs cases
            justes = {ci: espaces(int(juste(t))) for ci, juste, _ in cases if isinstance(juste(t), Fr)}
            for ci, juste, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                assert not blank.get('expectedErrors'), (tid, vi, ci)
                blank['expectedErrors'] = [expected_error(e, errs) for e in errs]
                for e in errs:
                    assert not e['garde'] or garde_ok(e['garde'], t), (tid, vi, e['garde'])
                    answers = [justes.get(c) for c in range(len(cases))]
                    answers[ci] = e['calc'](t)[1]
                    d2['testSpecs'].append({
                        'description': 'Erreur prévue : ' + e['label'][0].lower() + e['label'][1:]
                        + (f' (case {ci + 1})' if len(cases) > 1 else ''),
                        'variationIndex': vi,
                        'variables': spec_variables(t),
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(e['msg'], t)}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    import sys
    if '--soucis' in sys.argv:
        verifier(strict=False)
    else:
        main()
