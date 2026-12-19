"""Ajoute les erreurs prévues (et leurs specs) aux 10 modèles publiés repris dans les séries du chapitre
« Diviser par une fraction : l'inverse » de 4e : 4115768c, 62eae788 (v0, v1), 30a906e7, 2cefbf89, 3527eaae,
9c8d35a9, a395f569, a270c7aa, 05818fa0, 93998734 (v0, v1). Chantier series-4e-inverse, phase 0 du lot
(groupe N), validée par David le 2026-12-19.

Source : l'instantané de prod `scripts/questions/4e-series-inverse-publies/` (export du 2026-12-19) ;
sortie : `scripts/questions/4e-series-inverse-erreurs/`, lot `inverse-erreurs-4` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases ciblées (aucune n'en avait) et les `testSpecs` (une spec
`incorrect` par erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni
specs existantes.

Le juge compare la VALEUR : une erreur qui tombe sur la bonne réponse ou sur une autre erreur de la case
porte une garde : sur ces tirages, elle reprend la première erreur de la case (« doublon inerte »), par
`{{if:garde|erreur|première}}` dans la réponse et dans le message. `verifier()` parcourt TOUS les tirages ;
`2..9!cd(a)` = de 2 à 9, premier avec a.

Écarts à la phase 0, dits à David :
- a270c7aa v3 : « signe oublié » = le résultat sans son signe (comme la spec existante 8/21), pas « −a/b
  lu a/b ».
- a270c7aa v0 à v2 : la phase 0 nommait deux erreurs par variation ; la troisième est « dénominateur
  multiplié par c » (v0), « produit en croix » (v1), « distribué sur le premier terme seul » (v2).
- 93998734 v1 : « reste × somme des fractions dépensées » (ne répond à aucun raisonnement) remplacé par
  « la seconde fraction prise sur tout l'argent » (reste ÷ (1 − a/b − c/d)), déjà dans ses specs (28,8).

Usage : python3 docs/wip/questions/series-4e-inverse-erreurs.py
"""
import copy
import json
import os
import re
from collections import Counter
from fractions import Fraction as Fr
from itertools import product
from math import gcd

SOURCE = 'scripts/questions/4e-series-inverse-publies'
SORTIE = 'scripts/questions/4e-series-inverse-erreurs'


# Tirages (domaines et conditions des modèles, énumérés)

R29 = range(2, 10)
D_SHARED = [{'a': a, 'b': b} for a in range(2, 20) for b in range(2, 20) if gcd(a, b) == 1]
D62_0 = [{'a': a} for a in range(2, 13)]
D62_1 = [{'C': C} for C in (50, 25, 20, 10, 250, 125)]
# `2..9!cd(b),cd(a)` : de 2 à 9, sans diviseur commun avec b ni avec a
D_ABCD = [{'a': a, 'b': b, 'c': c, 'd': d} for a, b, c, d in product(R29, repeat=4)
          if gcd(c, a) == 1 and gcd(c, b) == 1 and gcd(d, a) == 1 and gcd(d, b) == 1]
D_ABC = [{'a': a, 'b': b, 'c': c} for a, b, c in product(R29, repeat=3) if gcd(b, a) == 1 and gcd(c, a) == 1]
D_A395 = [{'a': a, 'b': b, 'c': c} for a, b, c in product(R29, repeat=3) if gcd(c, a) == 1 and gcd(c, b) == 1]
DA2_0 = [{'d': d, 'a': a, 'b': b, 'c': c} for d in range(3, 10) for a in range(1, d) for b in range(1, d)
         for c in range(2, 6) if gcd(a, d) == 1 and gcd(b, d) == 1]
DA2_1 = [{'b': b, 'a': a, 'c': c, 'g': g, 'f': f} for b in R29 for a in range(2, 21) for c in range(1, 10)
         for g in range(2, 9) for f in range(1, 13)
         if gcd(a, b) == 1 and gcd(c, b) == 1 and gcd(f, g) == 1 and a * g > c * f and b * g <= 40 and a > b]
DA2_2 = [{'b': b, 'a': a, 'c': c, 'g': g, 'f': f} for b in R29 for a in range(1, 13) for c in range(1, 13)
         for g in R29 for f in range(1, 10)
         if gcd(a, b) == 1 and gcd(c, b) == 1 and gcd(f, g) == 1 and a != c and a + c <= 12]
DA2_3 = [{'b': b, 'a': a, 'c': c, 'g': g, 'f': f} for b in R29 for a in range(1, 13) for c in range(1, 13)
         for g in R29 for f in range(1, 10)
         if gcd(a, b) == 1 and gcd(c, b) == 1 and gcd(f, g) == 1 and c < a]
D05_0 = [{'p': p, 'q': q} for p in range(2, 6) for q in range(2, 6)]
D05_1 = [{'b': b, 'a': a, 'm': m, 'c': b * m} for b in range(2, 5) for a in range(1, b) for m in (2, 3)
         if gcd(a, b) == 1]
D05_2 = [{'a': a, 'b': b, 'k': k, 'n': a * k} for a in range(2, 5) for b in range(3, 10) for k in range(2, 7)
         if gcd(a, b) == 1 and a < b]
D93_0 = [{'b': b, 'a': a, 'd': d, 'g': g} for b in range(3, 6) for a in (1, 2) for d in range(3, 7)
         for g in range(4, 9)
         if gcd(a, b) == 1 and b < d < g and b * d * g - a * d * g - b * g - b * d > 0]
D93_1 = [{'b': b, 'a': a, 'd': d, 'c': c, 'k': k} for b in range(2, 6) for a in range(1, 5) for d in range(2, 6)
         for c in range(1, 5) for k in range(1, 6)
         if a < b and c < d and gcd(a, b) == 1 and gcd(c, d) == 1 and k * b * d <= 200]


# Gabarits : `{{x}}` et `{{eval:…}}` (entiers), résolus aussi en Python pour la vérification et les specs

def resoudre(texte, t):
    """Message tel que résolu pour les variables d'une spec (entiers seulement)."""
    def ev(m):
        v = Fr(eval(m.group(1), {'gcd': gcd, 'abs': abs}, dict(t))).limit_denominator()
        assert v.denominator == 1, (texte, t)
        return str(v.numerator)
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', ev, texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(t[m.group(1)]), texte)


def garde_ok(garde, t):
    return eval(garde.replace('&&', ' and '), {'gcd': gcd, 'abs': abs}, dict(t))


def fr(n, d):
    """Valeur et écriture tapée par l'élève (fraction telle que calculée, signe devant)."""
    v = Fr(n, d)
    if d == 1 or n % d == 0:
        return v, str(n // d)
    signe = '-' if (n < 0) != (d < 0) else ''
    return v, signe + '\\frac{' + str(abs(n)) + '}{' + str(abs(d)) + '}'


def ent(n):
    return Fr(n), str(n)


def dec(v):
    """Nombre décimal (Fraction à dénominateur 2^a 5^b), tapé avec la virgule."""
    s = format(float(v), 'g') if v.denominator != 1 else str(v.numerator)
    return v, s.replace('.', ',')


def err(answer, calc, msg, garde=None):
    """answer : gabarit de la réponse ; calc(t) -> (valeur, écriture tapée) ; garde : nom de condition."""
    return {'answer': answer, 'calc': calc, 'msg': msg, 'garde': garde}


def F(n, d):
    return '\\frac{{{eval:' + n + '}}}{{{eval:' + d + '}}}'


# Messages
OPPOSE = "Tu as donné l'opposé : l'inverse d'un nombre est le nombre qui, multiplié par lui, donne $1$."
RECOPIE = "Tu as recopié le nombre : son inverse est le nombre qui, multiplié par lui, donne $1$."
INV_OPP = "Tu as changé le signe : un nombre et son inverse ont le même signe."
UN_MOINS = "Tu as calculé $1$ moins le nombre : on cherche le nombre qui, multiplié par lui, donne $1$."
SANS_VIRGULE = ("Tu as enlevé la virgule : pour trouver l'inverse d'un décimal, écris-le en fraction, puis "
                "renverse-la.")
PREM_RENV = ("Tu as renversé la première fraction : diviser par une fraction, c'est multiplier par l'inverse "
             "de la seconde.")
SANS_RENV = "Tu as multiplié sans renverser : diviser par une fraction, c'est multiplier par son inverse."
DEUX_RENV = "Tu as renversé les deux fractions : seule la fraction par laquelle on divise se renverse."
NUM_MULT = ("Tu as multiplié le numérateur : diviser par un nombre entier, c'est multiplier le "
            "dénominateur.")
RES_RENV = "Tu as renversé le résultat : on renverse seulement la fraction par laquelle on divise."
DIV_RECOPIE = "Tu as recopié la fraction : il reste à la diviser."
ENT_RENV = "Tu as divisé dans le mauvais sens : c'est l'entier qu'on divise par la fraction."
ENT_DEN = ("Tu as multiplié le dénominateur : diviser par une fraction, c'est multiplier par son inverse, "
           "qui se renverse.")
G2D = "Tu as calculé de gauche à droite : la multiplication passe avant l'addition et la soustraction."
NUM_DEN_C = ("Tu as multiplié le numérateur et le dénominateur par le même entier : pour multiplier une "
             "fraction par un entier, on ne multiplie que son numérateur.")
DEN_C = "Tu as multiplié le dénominateur : pour multiplier une fraction par un entier, on multiplie son numérateur."
MEME_DEN = ("Tu as gardé le dénominateur commun dans le produit : on multiplie les numérateurs entre eux et "
            "les dénominateurs entre eux.")
CROIX = "Tu as multiplié en croix : on multiplie les numérateurs entre eux et les dénominateurs entre eux."
PAR_IGN = "Tu as ignoré les parenthèses : ce qui est entre parenthèses se calcule en premier."
DISTRIB_1 = ("Tu n'as multiplié que le premier terme : la fraction multiplie toute la parenthèse, calcule-la "
             "d'abord.")
SANS_SIGNE = "Tu as oublié le signe moins : le résultat est négatif."
RESTE_OUBLI = ("Tu as additionné les deux fractions : la seconde se prend sur ce qui reste, pas sur tout "
               "l'argent.")
PRODUIT_FR = ("Tu as multiplié les deux fractions : cela donne seulement la seconde dépense ; ajoute la "
              "première.")
CE_QUI_RESTE = "Tu as calculé ce qui lui reste : la question demande ce qu'elle a dépensé."
VERRE_MULT = ("Tu as multiplié : pour savoir combien de verres on remplit, on divise la quantité de jus par "
              "la contenance d'un verre.")
VERRE_RENV = ("Tu as divisé dans le mauvais sens : on divise la quantité de jus par la contenance d'un "
              "verre.")
VERRE_DEN = "Tu as oublié le dénominateur de la quantité de jus : on divise toute la fraction."
FIC_MULT = ("Tu as pris la fraction de la longueur donnée : c'est cette longueur qui représente la fraction "
            "de la ficelle ; on divise par la fraction.")
FIC_UNE_PART = "Tu as trouvé la longueur d'une part : il faut encore la multiplier par le nombre de parts."
FIC_DEN = "Tu as multiplié par le dénominateur sans diviser par le numérateur : divise par toute la fraction."
SOMME_3 = "Tu as donné la fraction des autres élèves : on cherche ceux qui restent, en troisième."
ADD_ND = ("Tu as additionné les numérateurs entre eux et les dénominateurs entre eux : pour additionner des "
          "fractions, on les met au même dénominateur.")
PREM_SEULE = "Tu n'as enlevé que les élèves de sixième : il faut aussi enlever ceux de cinquième et de quatrième."
RESTE = "Tu as donné ce qui lui reste : on cherche la somme de départ."
UNE_DEP = ("Tu n'as remonté que la seconde dépense : il faut aussi remonter la première, en divisant encore "
           "par la part restée après elle.")
TOUT_ARGENT = ("Tu as pris la seconde fraction sur tout l'argent : elle se prend sur ce qui restait après la "
               "première dépense.")

LABELS = {
    OPPOSE: 'Opposé', RECOPIE: 'Nombre recopié', INV_OPP: 'Signe changé', UN_MOINS: '1 moins le nombre',
    SANS_VIRGULE: 'Virgule enlevée', PREM_RENV: 'Première fraction renversée', SANS_RENV: 'Sans renverser',
    DEUX_RENV: 'Les deux renversées', NUM_MULT: 'Numérateur multiplié', RES_RENV: 'Résultat renversé',
    DIV_RECOPIE: 'Fraction recopiée', ENT_RENV: 'Quotient renversé', ENT_DEN: 'Dénominateur multiplié',
    G2D: 'De gauche à droite', NUM_DEN_C: 'Numérateur et dénominateur multipliés', DEN_C: 'Dénominateur multiplié',
    MEME_DEN: 'Dénominateur commun gardé', CROIX: 'Produit en croix', PAR_IGN: 'Parenthèses ignorées',
    DISTRIB_1: 'Premier terme seul', SANS_SIGNE: 'Signe oublié', RESTE_OUBLI: 'Reste oublié',
    PRODUIT_FR: 'Produit des fractions', CE_QUI_RESTE: 'Ce qui reste', VERRE_MULT: 'Multiplié',
    VERRE_RENV: 'Quotient renversé', VERRE_DEN: 'Dénominateur oublié', FIC_MULT: 'Fraction de la longueur',
    FIC_UNE_PART: 'Une part seule', FIC_DEN: 'Dénominateur seul', SOMME_3: 'Somme au lieu du reste',
    ADD_ND: 'Numérateurs et dénominateurs additionnés', PREM_SEULE: 'Première fraction seule',
    RESTE: 'Le reste', UNE_DEP: 'Une dépense remontée', TOUT_ARGENT: "Fraction de tout l'argent",
}


def quotient_errs():
    """30a906e7, 2cefbf89 : a/c ÷ d/b = ab/(cd)."""
    return [
        err(F('b*c', 'a*d'), lambda t: fr(t['b'] * t['c'], t['a'] * t['d']), PREM_RENV, 'Q_PREM'),
        err(F('a*d', 'b*c'), lambda t: fr(t['a'] * t['d'], t['b'] * t['c']), SANS_RENV, 'Q_SANS'),
        err(F('c*d', 'a*b'), lambda t: fr(t['c'] * t['d'], t['a'] * t['b']), DEUX_RENV, 'Q_DEUX')]


def div_entier_errs():
    """3527eaae, 9c8d35a9 : a/c ÷ b = a/(bc)."""
    return [
        err(F('a*b', 'c'), lambda t: fr(t['a'] * t['b'], t['c']), NUM_MULT, 'E_NUM'),
        err(F('b*c', 'a'), lambda t: fr(t['b'] * t['c'], t['a']), RES_RENV, 'E_RES'),
        err('\\frac{{{a}}}{{{c}}}', lambda t: fr(t['a'], t['c']), DIV_RECOPIE, 'E_REC')]


V62_1 = '{{if:mod(C,10)==0|{{eval:C/10}}|{{C}}}}'

# Pour chaque modèle : {variation: (tirages, valeur juste, [erreurs])}
LOTS = {
    '4115768c': {
        0: (D_SHARED, lambda t: Fr(1, t['a']), [
            err('-{{a}}', lambda t: ent(-t['a']), OPPOSE),
            err('{{a}}', lambda t: ent(t['a']), RECOPIE),
            err('-\\frac{1}{{{a}}}', lambda t: fr(-1, t['a']), INV_OPP)]),
        1: (D_SHARED, lambda t: Fr(t['a']), [
            err('\\frac{1}{{{a}}}', lambda t: fr(1, t['a']), RECOPIE),
            err('-\\frac{1}{{{a}}}', lambda t: fr(-1, t['a']), OPPOSE),
            err('-{{a}}', lambda t: ent(-t['a']), INV_OPP)]),
        2: (D_SHARED, lambda t: Fr(t['b'], t['a']), [
            err('-\\frac{{{a}}}{{{b}}}', lambda t: fr(-t['a'], t['b']), OPPOSE),
            err('\\frac{{{a}}}{{{b}}}', lambda t: fr(t['a'], t['b']), RECOPIE),
            err('-\\frac{{{b}}}{{{a}}}', lambda t: fr(-t['b'], t['a']), INV_OPP)]),
    },
    '62eae788': {
        0: (D62_0, lambda t: Fr(1, t['a']), [
            err('-{{a}}', lambda t: ent(-t['a']), OPPOSE),
            err('{{a}}', lambda t: ent(t['a']), RECOPIE),
            err('{{eval:1-a}}', lambda t: ent(1 - t['a']), UN_MOINS)]),
        1: (D62_1, lambda t: Fr(100, t['C']), [
            err('-{{x}}', lambda t: dec(-Fr(t['C'], 100)), OPPOSE),
            err('{{x}}', lambda t: dec(Fr(t['C'], 100)), RECOPIE),
            err(V62_1, lambda t: ent(t['C'] // 10 if t['C'] % 10 == 0 else t['C']), SANS_VIRGULE)]),
    },
    '30a906e7': {0: (D_ABCD, lambda t: Fr(t['a'] * t['b'], t['c'] * t['d']), quotient_errs())},
    '2cefbf89': {0: (D_ABCD, lambda t: Fr(t['a'] * t['b'], t['c'] * t['d']), quotient_errs())},
    '3527eaae': {0: (D_ABC, lambda t: Fr(t['a'], t['b'] * t['c']), div_entier_errs())},
    '9c8d35a9': {0: (D_ABC, lambda t: Fr(t['a'], t['b'] * t['c']), div_entier_errs())},
    'a395f569': {0: (D_A395, lambda t: Fr(t['a'] * t['b'], t['c']), [
        err(F('a*c', 'b'), lambda t: fr(t['a'] * t['c'], t['b']), SANS_RENV, 'A_SANS'),
        err(F('c', 'a*b'), lambda t: fr(t['c'], t['a'] * t['b']), ENT_RENV, 'A_RENV'),
        err(F('a', 'b*c'), lambda t: fr(t['a'], t['b'] * t['c']), ENT_DEN, 'A_DEN')])},
    'a270c7aa': {
        0: (DA2_0, lambda t: Fr(t['a'] + t['b'] * t['c'], t['d']), [
            err(F('(a+b)*c', 'd'), lambda t: fr((t['a'] + t['b']) * t['c'], t['d']), G2D),
            err(F('a+b', 'd'), lambda t: fr(t['a'] + t['b'], t['d']), NUM_DEN_C),
            err(F('a*c+b', 'd*c'), lambda t: fr(t['a'] * t['c'] + t['b'], t['d'] * t['c']), DEN_C)]),
        1: (DA2_1, lambda t: Fr(t['a'] * t['g'] - t['c'] * t['f'], t['b'] * t['g']), [
            err(F('(a-c)*f', 'b*g'), lambda t: fr((t['a'] - t['c']) * t['f'], t['b'] * t['g']), G2D),
            err(F('a-c*f', 'b'), lambda t: fr(t['a'] - t['c'] * t['f'], t['b']), MEME_DEN, 'T1_MEME'),
            err(F('a*f-c*g', 'b*f'), lambda t: fr(t['a'] * t['f'] - t['c'] * t['g'], t['b'] * t['f']), CROIX,
                'T1_CROIX')]),
        2: (DA2_2, lambda t: Fr((t['a'] + t['c']) * t['f'], t['b'] * t['g']), [
            err(F('a*g+c*f', 'b*g'), lambda t: fr(t['a'] * t['g'] + t['c'] * t['f'], t['b'] * t['g']), PAR_IGN),
            err(F('(a+c)*f', 'b'), lambda t: fr((t['a'] + t['c']) * t['f'], t['b']), MEME_DEN, 'T2_MEME'),
            err(F('a*f+c*g', 'b*g'), lambda t: fr(t['a'] * t['f'] + t['c'] * t['g'], t['b'] * t['g']), DISTRIB_1,
                'T2_DIST')]),
        3: (DA2_3, lambda t: Fr((t['c'] - t['a']) * t['f'], t['b'] * t['g']), [
            err(F('c*f-a*g', 'b*g'), lambda t: fr(t['c'] * t['f'] - t['a'] * t['g'], t['b'] * t['g']), PAR_IGN),
            err(F('(c-a)*f', 'b'), lambda t: fr((t['c'] - t['a']) * t['f'], t['b']), MEME_DEN, 'T3_MEME'),
            err(F('(a-c)*f', 'b*g'), lambda t: fr((t['a'] - t['c']) * t['f'], t['b'] * t['g']), SANS_SIGNE,
                'T3_SIGNE')]),
    },
    '05818fa0': {
        0: (D05_0, lambda t: Fr(t['p'] + t['q'] - 1, t['p'] * t['q']), [
            err(F('p+q', 'p*q'), lambda t: fr(t['p'] + t['q'], t['p'] * t['q']), RESTE_OUBLI),
            err(F('1', 'p*q'), lambda t: fr(1, t['p'] * t['q']), PRODUIT_FR, 'L_PROD'),
            err(F('(p-1)*(q-1)', 'p*q'), lambda t: fr((t['p'] - 1) * (t['q'] - 1), t['p'] * t['q']), CE_QUI_RESTE,
                'L_RESTE')]),
        1: (D05_1, lambda t: Fr(t['a'] * t['m']), [
            err(F('a', 'b*c'), lambda t: fr(t['a'], t['b'] * t['c']), VERRE_MULT),
            err(F('b', 'a*c'), lambda t: fr(t['b'], t['a'] * t['c']), VERRE_RENV),
            err('{{eval:a*c}}', lambda t: ent(t['a'] * t['c']), VERRE_DEN)]),
        2: (D05_2, lambda t: Fr(t['b'] * t['k']), [
            err(F('a*a*k', 'b'), lambda t: fr(t['a'] ** 2 * t['k'], t['b']), FIC_MULT),
            err('{{k}}', lambda t: ent(t['k']), FIC_UNE_PART),
            err('{{eval:a*b*k}}', lambda t: ent(t['a'] * t['b'] * t['k']), FIC_DEN)]),
    },
    '93998734': {
        0: (D93_0, lambda t: Fr(t['b'] * t['d'] * t['g'] - t['a'] * t['d'] * t['g'] - t['b'] * t['g']
                                - t['b'] * t['d'], t['b'] * t['d'] * t['g']), [
            err(F('a*d*g+b*g+b*d', 'b*d*g'),
                lambda t: fr(t['a'] * t['d'] * t['g'] + t['b'] * t['g'] + t['b'] * t['d'], t['b'] * t['d'] * t['g']),
                SOMME_3, 'S_SOMME'),
            err(F('b+d+g-a-2', 'b+d+g'), lambda t: fr(t['b'] + t['d'] + t['g'] - t['a'] - 2, t['b'] + t['d'] + t['g']),
                ADD_ND, 'S_ND'),
            err(F('b-a', 'b'), lambda t: fr(t['b'] - t['a'], t['b']), PREM_SEULE, 'S_PREM')]),
        1: (D93_1, lambda t: Fr(t['k'] * t['b'] * t['d']), [
            err('{{eval:k*(b-a)*(d-c)}}', lambda t: ent(t['k'] * (t['b'] - t['a']) * (t['d'] - t['c'])), RESTE),
            err('{{eval:k*(b-a)*d}}', lambda t: ent(t['k'] * (t['b'] - t['a']) * t['d']), UNE_DEP, 'I_UNE'),
            err(F('k*(b-a)*(d-c)*b*d', 'b*d-a*d-b*c'),
                lambda t: fr(t['k'] * (t['b'] - t['a']) * (t['d'] - t['c']) * t['b'] * t['d'],
                             t['b'] * t['d'] - t['a'] * t['d'] - t['b'] * t['c']), TOUT_ARGENT, 'I_TOUT')]),
    },
}

# Gardes (condition `{{if:…}}`, sans `||`), posées d'après `verifier()` ; 'True' = aucune garde utile
GARDES = {
    'Q_PREM': 'True',
    'Q_SANS': 'a*d!=b*c',
    'Q_DEUX': 'True',
    'E_NUM': 'True',
    'E_RES': 'True',
    'E_REC': 'True',
    'A_SANS': 'True',
    'A_RENV': 'True',
    'A_DEN': 'True',
    'T1_MEME': '(a-c)*f!=(a-c*f)*g',
    'T1_CROIX': '(a-c)*f*f!=(a*f-c*g)*g',
    'T2_MEME': 'True',
    'T2_DIST': 'True',
    'T3_MEME': 'c*f-a*g!=(c-a)*f*g',
    'T3_SIGNE': 'c*f-a*g!=(a-c)*f',
    'L_PROD': 'True',
    'L_RESTE': '(p-1)*(q-1)!=p+q-1 && (p-1)*(q-1)!=p+q && (p-1)*(q-1)!=1',
    'S_SOMME': 'True',
    'S_ND': 'True',
    'S_PREM': 'True',
    'I_UNE': 'True',
    'I_TOUT': 'b*d-a*d-b*c>0',
}


def effectif(errs, t):
    """Valeurs et messages effectifs sur un tirage (garde fausse → première erreur)."""
    out = []
    for e in errs:
        src = e
        if e['garde'] and not garde_ok(GARDES[e['garde']], t):
            src = errs[0]
        out.append((src['calc'](t)[0], src['msg']))
    return out


def verifier(strict=True):
    n_tirages = 0
    soucis = []
    for tid, lot in LOTS.items():
        for vi, (tirages, juste, errs) in lot.items():
            for t in tirages:
                j = Fr(juste(t))
                eff = effectif(errs, t)
                for k, (v, m) in enumerate(eff):
                    if v == j:
                        soucis.append((tid, vi, k, 'juste', t))
                    for k2, (v2, m2) in enumerate(eff):
                        if k2 > k and v2 == v and m2 != m:
                            soucis.append((tid, vi, (k, k2), 'doublon', t))
                n_tirages += 1
    if soucis:
        print(Counter((s[0], s[1], s[2], s[3]) for s in soucis))
        for s in soucis[:40]:
            print(s)
    if strict:
        assert not soucis
    print('tirages vérifiés :', n_tirages)


# Variables des specs ajoutées (toutes les gardes vraies), par modèle puis variation
SPEC_VARS = {
    '4115768c': {vi: {'a': 7, 'b': 3} for vi in range(3)},
    '62eae788': {0: {'a': 4}, 1: {'C': 25}},
    '30a906e7': {0: {'a': 9, 'b': 2, 'c': 5, 'd': 7}},
    '2cefbf89': {0: {'a': 3, 'b': 2, 'c': 5, 'd': 7}},
    '3527eaae': {0: {'a': 3, 'b': 2, 'c': 4}},
    '9c8d35a9': {0: {'a': 5, 'b': 3, 'c': 2}},
    'a395f569': {0: {'a': 2, 'b': 3, 'c': 5}},
    'a270c7aa': {0: {'d': 5, 'a': 1, 'b': 2, 'c': 3}, 1: {'b': 4, 'a': 7, 'c': 3, 'g': 8, 'f': 9},
                 2: {'b': 3, 'a': 1, 'c': 4, 'g': 5, 'f': 2}, 3: {'b': 3, 'a': 5, 'c': 1, 'g': 7, 'f': 2}},
    '05818fa0': {0: {'p': 2, 'q': 5}, 1: {'b': 4, 'a': 3, 'm': 2, 'c': 8},
                 2: {'a': 2, 'b': 5, 'k': 6, 'n': 12}},
    '93998734': {0: {'b': 3, 'a': 1, 'd': 4, 'g': 6}, 1: {'b': 3, 'a': 1, 'd': 4, 'c': 1, 'k': 2}},
}


def expected_error(e, premiere):
    out = {'answer': e['answer'], 'message': e['msg'], 'label': LABELS[e['msg']]}
    if e['garde'] and GARDES[e['garde']] != 'True':
        g = GARDES[e['garde']]
        assert '||' not in g
        out = {'answer': '{{if:' + g + '|' + e['answer'] + '|' + premiere['answer'] + '}}',
               'message': '{{if:' + g + '|' + e['msg'] + '|' + premiere['msg'] + '}}',
               'label': LABELS[e['msg']]}
    assert len(out['answer']) <= 500 and len(out['message']) <= 500, out
    return out


def spec_variables(tid, t):
    v = {k: str(x) for k, x in t.items()}
    if tid == '62eae788' and 'C' in t:
        v['x'] = str(t['C'] / 100)
    return v


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        for vi, (tirages, juste, errs) in lot.items():
            blank = d2['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            blank['expectedErrors'] = [expected_error(e, errs[0]) for e in errs]
            t = SPEC_VARS[tid][vi]
            assert t in tirages, (tid, vi, t)
            for e in errs:
                assert not e['garde'] or garde_ok(GARDES[e['garde']], t), (tid, vi, e['garde'])
                msg = resoudre(e['msg'], t)
                d2['testSpecs'].append({
                    'description': 'Erreur prévue : ' + LABELS[e['msg']].lower(), 'variationIndex': vi,
                    'variables': spec_variables(tid, t),
                    'answers': [e['calc'](t)[1]],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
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
