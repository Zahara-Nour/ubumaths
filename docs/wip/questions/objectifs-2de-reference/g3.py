"""Écrit les 8 modèles neufs du groupe « Équations » (objectifs 11 à 14 ; x² = k vient d'un autre chapitre).

Usage : python3 docs/wip/questions/objectifs-2de-reference/g3.py scripts/questions/2de-objectifs-reference-equations
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], ABS + ' > équations et inéquations', N)
R = {'consigne': 'Résous.'}
FR = [var('p', '1..9'), var('q', '2..9')]
IRR = ['gcd(p,q) == 1']


def un(*v):
    return ensemble(*v)


# --- Objectif 11 : |x| = k ----------------------------------------------------------------------------------------------
H11 = 'La valeur absolue de $x$ est sa distance à $0$ : quels nombres sont à cette distance de $0$ ?'
OUBLI = 'Un nombre et son opposé ont la même valeur absolue : il manque une solution.'


def abs_positive(k, kd, variables, cond=None):
    return equation(AX + '=' + kd, variables, un('-' + k, k), [err(un(k), 'Solution négative oubliée', OUBLI), err(un('-' + k), 'Solution positive oubliée', OUBLI), err(VIDE, 'Aucune solution', 'Le second membre est positif : il existe des nombres à cette distance de 0.')],
                    [f'On cherche les nombres situés à la distance ${kd}$ de $0$ : il y en a deux, opposés.', f'$S=\\left\\{{-{kd}\\,;{kd}\\right\\}}$'], H11, cond)


def abs_negative(k, kd, variables, cond=None):
    return equation(AX + '=-' + kd, variables, VIDE, [err(un('-' + k, k), 'Signe du second membre oublié', 'Une valeur absolue peut-elle être égale à un nombre négatif ?'), err(un('-' + k), 'Valeur absolue retirée', 'La valeur absolue de ce nombre est positive : vérifie en remplaçant.')],
                    ['Une valeur absolue est une distance : elle n\'est jamais négative.', '$S=\\varnothing$'], 'Une distance peut-elle être négative ?', cond)


T = 'Résoudre |x| = k : cas '
K11 = [var('k', '1..15')]
D11 = [var('n', '11..99')]
modele('O11a-valeur-absolue-positif', T + '1', 'k positif : deux solutions.', '2-458',
       [abs_positive('{{k}}', '{{k}}', K11), abs_positive('\\frac{ {{p}} }{ {{q}} }', '\\dfrac{ {{p}} }{ {{q}} }', FR, IRR), abs_positive('{{eval:n/10;d}}', '{{eval:n/10;d}}', D11, ['mod(n,10) != 0'])],
       [{'k': 6}, {'p': 2, 'q': 3}, {'n': 25}], delay=30, **R)
modele('O11b-valeur-absolue-negatif-ou-nul', T + '2', 'k négatif ou nul.', '2-458',
       [abs_negative('{{k}}', '{{k}}', K11), abs_negative('\\frac{ {{p}} }{ {{q}} }', '\\dfrac{ {{p}} }{ {{q}} }', FR, IRR),
        equation(AX + '=0', [], un('0'), [err(VIDE, 'Aucune solution', 'Quel nombre est à la distance 0 de 0 ?'), err('\\mathbb{R}', 'Tous les réels', 'Essaie avec x = 1 : sa valeur absolue est-elle égale à 0 ?')], ['Le seul nombre situé à la distance $0$ de $0$ est $0$.', '$S=\\{ 0 \\}$'], H11)],
       [{'k': 6}, {'p': 2, 'q': 3}, {}], delay=30, **R)

# --- Objectif 12 : 1/x = k ----------------------------------------------------------------------------------------------
NI = INV + ' > 1/x = k, 1/x < k'
H12 = 'Quel nombre a pour inverse le second membre ?'
MI = 'Un nombre et son inverse ont le même signe.'


def inverse(k, s, kd, sol, sold, variables, cond=None):
    m = '' if s else '-'
    return equation(f'{IX}={s}{kd}', variables, un(s + sol), [err(un(m + sol), 'Signe', MI), err(un('-' + sol, sol), 'Deux solutions', 'Contrairement au carré, un nombre et son opposé n\'ont pas le même inverse : il y a une seule solution.'), err(un(m + k), 'Opposé', 'L\'inverse n\'est pas l\'opposé : cherche le nombre qui, multiplié par le second membre, donne 1.')],
                    [f'Un nombre et son inverse sont inverses l\'un de l\'autre : $x$ est l\'inverse de ${s}{kd}$.', f'$S=\\left\\{{{s}{sold}\\right\\}}$'], H12, cond)


F, FD, G, GD = '\\frac{ {{p}} }{ {{q}} }', '\\dfrac{ {{p}} }{ {{q}} }', '\\frac{ {{q}} }{ {{p}} }', '\\dfrac{ {{q}} }{ {{p}} }'
VK, VP = [var('k', '2..9')], [var('p', '2..9'), var('q', '2..9')]
VD = [var('d', '0.1|0.2|0.25|0.4|0.5|2.5')]
modele('O12a-inverse-non-nul', 'Résoudre 1/x = k : cas 1', 'k non nul : entier, décimal ou fraction, négatifs compris.', '2-464',
       [inverse('{{k}}', s, '{{k}}', '\\frac{1}{ {{k}} }', '\\dfrac{1}{ {{k}} }', VK) for s in ('', '-')] + [inverse(F, s, FD, G, GD, VP, IRR) for s in ('', '-')]
       + [inverse('{{d;d}}', s, '{{d;d}}', '{{eval:1/d;d}}', '{{eval:1/d;d}}', VD) for s in ('', '-')],
       [{'k': 4}] * 2 + [{'p': 3, 'q': 5}] * 2 + [{'d': 0.2}] * 2, noeud=NI, delay=30, **R)


def inverse_nul(haut, variables):
    return equation(f'\\dfrac{{{haut}}}{{x}}=0', variables, VIDE, [err(un('0'), '0', '0 n\'a pas d\'inverse : on ne peut pas diviser par 0.'), err('\\mathbb{R}\\setminus\\{ 0 \\}', 'Tous les réels non nuls', 'Essaie avec x = 1 : le quotient est-il égal à 0 ?')],
                    ['Un quotient est nul seulement si son numérateur est nul. Ici, le numérateur ne l\'est pas.', '$S=\\varnothing$'], 'À quelle condition un quotient est-il égal à $0$ ?')


modele('O12b-inverse-nul', 'Résoudre 1/x = k : cas 2', 'k = 0 : aucune solution.', '2-464', [inverse_nul('1', []), inverse_nul(' {{a}} ', [var('a', '2..9')])], [{}, {'a': 3}], noeud=NI, delay=30, **R)

# --- Objectif 13 : √x = k -----------------------------------------------------------------------------------------------
NR = RAC + ' > √x = k, √x < k'
H13 = 'Quel nombre a pour racine carrée le second membre ? Vérifie en remplaçant.'
RR = 'Tu as pris la racine carrée du second membre : quel nombre a cette racine carrée ? C\'est l\'opération inverse.'
UNE = 'Un nombre négatif n\'a pas de racine carrée : il y a une seule solution.'


def racine(k, carre, carred, faux, variables, cond=None):
    return equation(RX + '=' + k.replace('\\frac', '\\dfrac'), variables, un(carre), [err(un(faux[0]), faux[1], faux[2]), err(un('-' + carre, carre), 'Deux solutions', UNE)],
                    [f'$x$ est le nombre positif dont la racine carrée est ${k}$ : c\'est le carré de ${k}$.'.replace('\\frac', '\\dfrac'), f'$S=\\left\\{{{carred}\\right\\}}$'], H13, cond)


modele('O13a-racine-positif', 'Résoudre √x = k : cas 1', 'k positif.', '2-467',
       [racine('{{k}}', '{{eval:k^2}}', '{{eval:k^2}}', ('\\sqrt{ {{k}} }', 'Racine au lieu du carré', RR), [var('k', '2..12')]),
        racine('{{eval:n/10;d}}', '{{eval:n^2/100;d}}', '{{eval:n^2/100;d}}', ('{{eval:n^2/10;d}}', 'Virgule mal placée', 'Vérifie le carré : pose la multiplication du nombre par lui-même.'), [var('n', '2..15!10')]),
        racine(F, '\\frac{ {{eval:p^2}} }{ {{eval:q^2}} }', '\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }', ('\\frac{ {{eval:p^2}} }{ {{q}} }', 'Dénominateur oublié', 'Le carré porte sur toute la fraction, dénominateur compris.'), VP, IRR)],
       [{'k': 5}, {'n': 7}, {'p': 2, 'q': 3}], noeud=NR, delay=30, **R)


def racine_negative(k, carre, variables, cond=None):
    return equation(RX + '=-' + k.replace('\\frac', '\\dfrac'), variables, VIDE, [err(un(carre), 'Carré du second membre', 'Vérifie : la racine carrée de ce nombre est positive, elle n\'est pas égale au second membre.'), err(un('-' + carre), 'Opposé du carré', 'Un nombre négatif n\'a pas de racine carrée.')],
                    ['Une racine carrée est toujours positive ou nulle : elle n\'est jamais égale à un nombre négatif.', '$S=\\varnothing$'], 'Une racine carrée peut-elle être négative ?', cond)


modele('O13b-racine-negatif-ou-nul', 'Résoudre √x = k : cas 2', 'k négatif ou nul.', '2-467',
       [racine_negative('{{k}}', '{{eval:k^2}}', [var('k', '2..12')]), racine_negative(F, '\\frac{ {{eval:p^2}} }{ {{eval:q^2}} }', VP, IRR),
        equation(RX + '=0', [], un('0'), [err(VIDE, 'Aucune solution', 'La racine carrée de 0 existe : combien vaut-elle ?'), err('[0;+\\infty[', 'Ensemble de définition', 'Tu as donné tous les nombres qui ont une racine carrée : pour lesquels est-elle égale à 0 ?')], ['Le seul nombre dont la racine carrée est $0$ est $0^2=0$.', '$S=\\{ 0 \\}$'], H13)],
       [{'k': 5}, {'p': 2, 'q': 3}, {}], noeud=NR, delay=30, **R)

# --- Objectif 14 : x³ = k -----------------------------------------------------------------------------------------------
NC = CUBE + ' > x³ = k, x³ < k'
H14 = 'Quel nombre, multiplié trois fois par lui-même, donne le second membre ? Quel est son signe ?'
TIERS = 'Tu as divisé par 3 : cherche le nombre dont le cube est le second membre.'


def cube(s, k, kd, a, ad, tiers, variables, cond=None):
    m = '' if s else '-'
    faux = [err(un('-' + a, a), 'Deux solutions', 'Contrairement au carré, deux nombres opposés n\'ont pas le même cube : il y a une seule solution.'), err(un(m + a), 'Signe', 'Le cube d\'un nombre a le même signe que ce nombre.')]
    base = f'\\left({s}{ad}\\right)' if s or 'frac' in ad else ad  # pas de parenthèses autour d'un nombre positif
    faux += [err(VIDE, 'Aucune solution', 'Contrairement au carré, un cube peut être négatif.')] if s else [err(un(tiers), 'Division par 3', TIERS)]
    return equation(f'x^3={s}{kd}', variables, un(s + a), faux, [f'La fonction cube est croissante sur $\\mathbb{{R}}$ : il y a une seule solution. Or ${base}^3={s}{kd}$.', f'$S=\\left\\{{{s}{ad}\\right\\}}$'], H14, cond)


def cubes(s):
    return [cube(s, '', '{{eval:a^3}}', '{{a}}', '{{a}}', '{{eval:a^3/3}}', [var('a', '1..5|10')]),
            cube(s, '', '\\dfrac{ {{eval:p^3}} }{ {{eval:q^3}} }', F, FD, '\\frac{ {{eval:p^3}} }{ {{eval:3*q^3}} }', [var('p', '1..5'), var('q', '2..5')], IRR),
            cube(s, '', '{{eval:n^3/1000;d}}', '{{eval:n/10;d}}', '{{eval:n/10;d}}', '{{eval:n/100;d}}', [var('n', '1..5')])]


J14 = [{'a': 2}, {'p': 2, 'q': 5}, {'n': 2}]
modele('O14a-cube-positif', 'Résoudre x³ = k : cas 1', 'k positif.', '2-470', cubes(''), J14, noeud=NC, delay=45, **R)
modele('O14b-cube-negatif', 'Résoudre x³ = k : cas 2', 'k négatif.', '2-470', cubes('-'), J14, noeud=NC, delay=45, **R)
