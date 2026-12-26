"""Ajoute les erreurs prévues aux 31 modèles publiés repris dans les séries des chapitres « fractions » et
« pourcentages » (6e), et des modèles de préparation (CM).

Chantier series-6e-pourcentages ; cases et erreurs validées par David le 2026-12-14. Source : l'instantané de prod
`scripts/questions/6e-series-pourcentages-publies/` (export du 2026-12-14) ; sortie :
`scripts/questions/6e-series-pourcentages-erreurs/`, lot `pourcentages-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases listées, et les `testSpecs` (une spec `incorrect` par erreur, avec son
message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution ; les nombres et fractions des
messages sont écrits en mots.

Erreurs validées mais écartées, parce qu'elles tombent sur la bonne réponse sur certains tirages (on ne change pas les
tirages d'un modèle publié) : voir ECARTEES en bas du fichier.

Usage : python3 docs/wip/questions/series-6e-pourcentages-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/6e-series-pourcentages-publies'
SORTIE = 'scripts/questions/6e-series-pourcentages-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Fraction d'un nombre, fraction fois entier
M_DIV_SEUL = ('Tu as seulement divisé par le dénominateur : il faut encore multiplier le résultat par le'
              ' numérateur.')
M_SANS_DIV = 'Tu as multiplié par le numérateur sans diviser par le dénominateur.'
M_RENVERSE = ('Tu as renversé la fraction : on divise par le dénominateur, puis on multiplie par le'
              ' numérateur.')
M_DEN_MULT = 'Tu as multiplié le dénominateur par le nombre entier : on multiplie seulement le numérateur.'
M_DEUX_MULT = ('Tu as multiplié le numérateur et le dénominateur par le nombre entier : la fraction n\'a pas changé'
               ' de valeur. On multiplie seulement le numérateur.')
M_SIMPLIFIE_SEUL = ('Tu as seulement simplifié la fraction : il faut encore multiplier le résultat par l\'autre'
                    ' nombre.')
M_ENTIER_RECOPIE = 'Tu as recopié le nombre entier : il faut encore le multiplier par la fraction.'
M_FRACTION_RECOPIEE = 'Tu as recopié la fraction : il faut encore la multiplier par le nombre entier.'

# Échanger les facteurs
M_FACTEUR_RENVERSE = ('Tu as renversé la fraction : quand on échange les deux facteurs, chacun reste le même.')
M_PRODUIT = 'Tu as calculé le produit : la case attend seulement le facteur qui a changé de place.'
M_N_RECOPIE = 'Tu as recopié le nombre entier : il est déjà écrit, la case attend l\'autre facteur.'

# Sommes et différences de fractions
M_DEN_ADD = ('Tu as additionné les dénominateurs : quand ils sont égaux, on garde ce dénominateur et on additionne'
             ' seulement les numérateurs.')
M_DEN_CARRE = 'Tu as multiplié les dénominateurs : quand ils sont égaux, on garde ce dénominateur.'
M_TOUT_ADD = ('Tu as additionné les numérateurs entre eux et les dénominateurs entre eux : écris d\'abord les deux'
              ' fractions avec le même dénominateur.')
M_TOUT_SOUS = ('Tu as soustrait les numérateurs entre eux et les dénominateurs entre eux : écris d\'abord les deux'
               ' fractions avec le même dénominateur.')
M_NUM_PAS_CHANGE = ('Tu as changé le dénominateur d\'une fraction sans changer son numérateur : on les multiplie tous'
                    ' les deux par le même nombre.')
M_DEN_PRODUIT = ('Tu as bien changé les numérateurs, mais le dénominateur commun est le plus grand des deux'
                 ' dénominateurs, pas leur produit.')
M_ADD_NUM = 'Tu as additionné les numérateurs au lieu de les soustraire.'
M_ENTIER_MOINS_NUM = ('Tu as soustrait le numérateur à l\'entier : écris d\'abord l\'entier sous la forme d\'une'
                      ' fraction de même dénominateur.')
M_ADD_ENTIER = 'Tu as additionné au lieu de soustraire.'

# Problèmes de fractions
M_COMPLEMENT_ELEVES = ('Tu as compté les élèves qui ne sont pas demi-pensionnaires : la question porte sur les'
                       ' demi-pensionnaires.')
M_NUM_ENLEVE = ('Tu as enlevé le numérateur de la fraction : il faut enlever la somme dépensée, calculée en'
                ' euros.')
M_NON_PEINT = ('Tu as calculé la fraction du mur qui n\'est pas peinte : la question porte sur la partie'
               ' peinte.')

# Sens d'un pourcentage
M_DECIMAL_SUR_CENT = ('Tu as écrit la proportion en nombre décimal : un pourcentage dit combien il y en a sur'
                      ' cent.')
M_TOUS_UN = ('Tu as écrit la proportion comme un nombre : un pourcentage dit combien il y en a sur cent, et tous'
             ' les élèves, c\'est cent sur cent.')
M_MOITIE_DECIMAL = ('Tu as écrit la proportion en nombre décimal : un pourcentage dit combien il y en a sur cent,'
                    ' et la moitié, c\'est cinquante sur cent.')
M_MOITIE_DEUX = ('Tu as écrit en combien de parts on partage : la moitié, c\'est cinquante sur cent.')
M_SUR_DIX = 'Tu as écrit la fraction sur dix : un pourcentage, c\'est une fraction de dénominateur cent.'
M_DECIMAL_POURCENT = ('Tu as divisé par cent avant d\'écrire le symbole pour cent : une fraction sur cent se lit'
                      ' directement en pourcentage.')
M_CHIFFRES_DEN = ('Tu as mis les chiffres après la virgule au dénominateur : ils vont au numérateur, sur dix ou sur'
                  ' cent.')
M_SUR_DIX_SIMPLIFIER = ('Tu as écrit le pourcentage sur dix : un pourcentage, c\'est une fraction de dénominateur'
                        ' cent, à simplifier ensuite.')

# Pourcentage d'une quantité
M_50_FOIS = 'Tu as multiplié par deux : cinquante pour cent, c\'est la moitié, on divise par deux.'
M_50_DIV = 'Tu as divisé par cinquante : cinquante pour cent, c\'est la moitié, on divise par deux.'
M_25_MOITIE = 'Tu as pris la moitié : vingt-cinq pour cent, c\'est le quart, on divise par quatre.'
M_25_MOINS = 'Tu as soustrait vingt-cinq : vingt-cinq pour cent, c\'est le quart, on divise par quatre.'
M_25_DIV = 'Tu as divisé par vingt-cinq : vingt-cinq pour cent, c\'est le quart, on divise par quatre.'
M_10_FOIS = 'Tu as multiplié par dix : dix pour cent, c\'est un dixième, on divise par dix.'
M_10_MOINS = 'Tu as soustrait dix : dix pour cent, c\'est un dixième, on divise par dix.'
M_10_CENT = 'Tu as divisé par cent : dix pour cent, c\'est un dixième, on divise seulement par dix.'
M_75_QUART = ('Tu as pris le quart : soixante-quinze pour cent, ce sont trois quarts, il faut encore multiplier'
              ' par trois.')
M_75_MOINS = ('Tu as soustrait soixante-quinze : soixante-quinze pour cent, ce sont trois quarts, on divise par'
              ' quatre puis on multiplie par trois.')
M_75_DIV = ('Tu as divisé par soixante-quinze : soixante-quinze pour cent, ce sont trois quarts, on divise par'
            ' quatre puis on multiplie par trois.')
M_POURCENT_MOINS = ('Tu as soustrait le pourcentage : prendre un pourcentage d\'un nombre, c\'est le multiplier par'
                    ' une fraction sur cent.')
M_POURCENT_SANS_CENT = 'Tu as multiplié par le pourcentage sans diviser par cent.'
M_DIX_POURCENT = ('Tu as seulement calculé dix pour cent du nombre : multiplie encore ce résultat pour obtenir le'
                  ' pourcentage demandé.')

# Proportion en pourcentage
M_PARTIE_RECOPIEE = ('Tu as recopié la partie : un pourcentage dit combien il y en a sur cent, pas sur le total de'
                     ' l\'énoncé.')
M_MULTIPLIE_PARTIE = ('Tu as multiplié au lieu de diviser : le total est plus grand que cent, on divise la partie'
                      ' pour se ramener à cent.')

# Préparation (CM)
M_PART_MULTIPLIE = 'Tu as multiplié au lieu de diviser : prendre une part, c\'est partager en parts égales.'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variations depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    # v1 : p/q de n, n = q·k → p·k ; v2 : p/q de n → p·n/q en fraction.
    'c9c3a8a3': [
        (0, 0, [E('{{k}}', M_DIV_SEUL, 'Numérateur oublié'), E('{{eval:n*p}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('{{eval:n*q/p}}', M_RENVERSE, 'Fraction renversée')]),
        (1, 0, [E('\\frac{{{p}}}{{{eval:q*n}}}', M_DEN_MULT, 'Dénominateur multiplié'),
                E('\\frac{{{eval:p*n}}}{{{eval:q*n}}}', M_DEUX_MULT, 'Numérateur et dénominateur multipliés')]),
    ],
    # v1 : b/c de a·c → a·b.
    '0be55013': [
        (0, 0, [E('{{a}}', M_DIV_SEUL, 'Numérateur oublié'), E('{{eval:a*c*b}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('{{eval:a*c*c/b}}', M_RENVERSE, 'Fraction renversée')]),
    ],
    # v1 : (b·c)/c × a → a·b.
    '8ffdbdb1': [
        (0, 0, [E('{{eval:b*c*a}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('{{b}}', M_SIMPLIFIE_SEUL, 'Produit oublié')]),
    ],
    # v1 et v2 : (b/c) × a·c, dans les deux ordres → a·b.
    '9293eb9a': [
        (vi, 0, [E('{{eval:a*b*c}}', M_SANS_DIV, 'Dénominateur oublié'), E('{{a}}', M_DIV_SEUL, 'Numérateur oublié'),
                 E('{{eval:a*c}}', M_ENTIER_RECOPIE, 'Entier recopié')]) for vi in (0, 1)
    ],
    # v1 et v2 : a/b × n → a·n/b.
    '378aa770': [
        (vi, 0, [E('\\frac{{{eval:a*n}}}{{{eval:b*n}}}', M_DEUX_MULT, 'Numérateur et dénominateur multipliés'),
                 E('\\frac{{{a}}}{{{eval:b*n}}}', M_DEN_MULT, 'Dénominateur multiplié')]) for vi in (0, 1)
    ],
    # v1 : a/b × n = n × ? → a/b.
    '53045ec4': [
        (0, 0, [E('\\frac{{{b}}}{{{a}}}', M_FACTEUR_RENVERSE, 'Fraction renversée'),
                E('\\frac{{{eval:a*n}}}{{{b}}}', M_PRODUIT, 'Produit calculé'),
                E('{{n}}', M_N_RECOPIE, 'Entier recopié')]),
    ],
    # v1 : a/b × n, n = b·k → a·k.
    '5af91ef2': [
        (0, 0, [E('{{eval:a*n}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('\\frac{{{a}}}{{{b}}}', M_FRACTION_RECOPIEE, 'Fraction recopiée')]),
    ],
    # v1 : a/c + b/c → (a + b)/c.
    '58bbee5d': [
        (0, 0, [E('\\frac{{{eval:a+b}}}{{{eval:2*c}}}', M_DEN_ADD, 'Dénominateurs additionnés'),
                E('\\frac{{{eval:a+b}}}{{{eval:c*c}}}', M_DEN_CARRE, 'Dénominateurs multipliés')]),
    ],
    # v1 : a/b + c/d, d = b·m → (a·m + c)/d simplifiée.
    'c99be374': [
        (0, 0, [E('\\frac{{{eval:a+c}}}{{{eval:b+d}}}', M_TOUT_ADD, 'Tout additionné'),
                E('\\frac{{{eval:a+c}}}{{{d}}}', M_NUM_PAS_CHANGE, 'Numérateur inchangé'),
                E('\\frac{{{eval:a*m+c}}}{{{eval:b*d}}}', M_DEN_PRODUIT, 'Produit des dénominateurs')]),
    ],
    # v1 : a/b − c/b ; v2 : a/b − c/d, d = b·m, la plus grande d'abord.
    'ddf5d292': [
        (0, 0, [E('\\frac{{{eval:a+c}}}{{{b}}}', M_ADD_NUM, 'Numérateurs additionnés'),
                E('\\frac{{{eval:a-c}}}{{{eval:b*b}}}', M_DEN_CARRE, 'Dénominateurs multipliés')]),
        (1, 0, [E('\\frac{{{eval:abs(a-c)}}}{{{eval:d-b}}}', M_TOUT_SOUS, 'Tout soustrait'),
                E('\\frac{{{eval:abs(a*m-c)}}}{{{eval:b*d}}}', M_DEN_PRODUIT, 'Produit des dénominateurs')]),
    ],
    # v1 : n − c/d → (n·d − c)/d.
    '2ff6e717': [
        (0, 0, [E('\\frac{{{eval:n-c}}}{{{d}}}', M_ENTIER_MOINS_NUM, 'Entier non converti'),
                E('\\frac{{{eval:n*d+c}}}{{{d}}}', M_ADD_ENTIER, 'Addition')]),
    ],
    # v2 : les p/q de N élèves → p·k ; v3 : Inès dépense p/q de S € → S − p·k ; v4 : mur, a/b + c/d.
    '5cd25c2b': [
        (1, 0, [E('{{k}}', M_DIV_SEUL, 'Numérateur oublié'), E('{{eval:N*p}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('{{eval:N-p*k}}', M_COMPLEMENT_ELEVES, 'Complément')]),
        (2, 0, [E('{{eval:S-p}}', M_NUM_ENLEVE, 'Numérateur enlevé')]),
        (3, 0, [E('\\frac{{{eval:a+c}}}{{{eval:b+d}}}', M_TOUT_ADD, 'Tout additionné'),
                E('\\frac{{{eval:a+c}}}{{{d}}}', M_NUM_PAS_CHANGE, 'Numérateur inchangé')]),
    ],
    # v1 : p % → p sur 100 ; v2 : n sur 100 → n % ; v3 : tous, la moitié, aucun → 100, 50, 0.
    'f9e9637c': [
        (0, 0, [E('{{eval:p/100;d}}', M_DECIMAL_SUR_CENT, 'Écriture décimale')]),
        (1, 0, [E('{{eval:n/100;d}}', M_DECIMAL_SUR_CENT, 'Écriture décimale')]),
        (2, 0, [E('1', M_TOUS_UN, 'Tous écrit 1'), E('{{eval:1/2;d}}', M_MOITIE_DECIMAL, 'Moitié écrite 0,5'),
                E('2', M_MOITIE_DEUX, 'Moitié écrite 2')]),
    ],
    # v1 : a % → a/100.
    '62590cd3': [
        (0, 0, [E('\\dfrac{{{a}}}{10}', M_SUR_DIX, 'Sur dix')]),
    ],
    # v1 : a/100 → a %.
    '8fd459da': [
        (0, 0, [E('{{eval:a/100;d}}%', M_DECIMAL_POURCENT, 'Décimal suivi de %')]),
    ],
    # v1 : décimal b/a → fraction simplifiée.
    'c1a83c8f': [
        (0, 0, [E('\\frac{1}{{{if:mod(100*b/a,10)==0|{{eval:10*b/a}}|{{eval:100*b/a}}}}}', M_CHIFFRES_DEN,
                  'Chiffres au dénominateur')]),
    ],
    # v1 : a % → fraction simplifiée.
    '5d7726eb': [
        (0, 0, [E('\\frac{{{a}}}{10}', M_SUR_DIX_SIMPLIFIER, 'Sur dix')]),
    ],
    # 50 % de 2a → a.
    '0e4284e3': [
        (0, 0, [E('{{eval:4*a}}', M_50_FOIS, 'Multiplié par deux'), E('{{eval:2*a/50;d}}', M_50_DIV,
                                                                       'Divisé par cinquante')]),
    ],
    # 25 % de 4a → a.
    '625ef069': [
        (0, 0, [E('{{eval:2*a}}', M_25_MOITIE, 'Moitié'), E('{{eval:4*a-25}}', M_25_MOINS, 'Soustrait 25'),
                E('{{eval:4*a/25;d}}', M_25_DIV, 'Divisé par vingt-cinq')]),
    ],
    # 10 % de 10a → a.
    'fc34853f': [
        (0, 0, [E('{{eval:100*a}}', M_10_FOIS, 'Multiplié par dix'), E('{{eval:10*a-10}}', M_10_MOINS, 'Soustrait 10'),
                E('{{eval:a/10;d}}', M_10_CENT, 'Divisé par cent')]),
    ],
    # 10 % de a → a/10 (décimal).
    '892540a1': [
        (0, 0, [E('{{eval:a/100;d}}', M_10_CENT, 'Divisé par cent'), E('{{eval:a-10}}', M_10_MOINS, 'Soustrait 10'),
                E('{{eval:10*a}}', M_10_FOIS, 'Multiplié par dix')]),
    ],
    # 75 % de 4a → 3a.
    'ab9fa42c': [
        (0, 0, [E('{{a}}', M_75_QUART, 'Quart'), E('{{eval:4*a-75}}', M_75_MOINS, 'Soustrait 75'),
                E('{{eval:4*a/75}}', M_75_DIV, 'Divisé par soixante-quinze')]),
    ],
    # a % de 10b → a·b/10.
    '75b46e1c': [
        (0, 0, [E('{{eval:10*b-a}}', M_POURCENT_MOINS, 'Pourcentage soustrait'),
                E('{{eval:a*b*10}}', M_POURCENT_SANS_CENT, 'Division par cent oubliée'),
                E('{{b}}', M_DIX_POURCENT, 'Dix pour cent')]),
    ],
    # v1 : a sur d, d diviseur de 100 → a·k %.
    '35754c24': [
        (0, 0, [E('{{a}}', M_PARTIE_RECOPIEE, 'Partie recopiée')]),
    ],
    # v1 : a sur d, d multiple de 100 → a ÷ m %.
    '5c8a6da6': [
        (0, 0, [E('{{a}}', M_PARTIE_RECOPIEE, 'Partie recopiée'),
                E('{{eval:a*m}}', M_MULTIPLIE_PARTIE, 'Multiplié au lieu de divisé')]),
    ],
    # v1 : 1/k de n → p.
    'ef1ed0ce': [
        (0, 0, [E('{{eval:n*k}}', M_PART_MULTIPLIE, 'Multiplié')]),
    ],
    # v1 : m/k de n, n = k·p → m·p.
    'cf85bd1b': [
        (0, 0, [E('{{p}}', M_DIV_SEUL, 'Numérateur oublié'), E('{{eval:n*m}}', M_SANS_DIV, 'Dénominateur oublié'),
                E('{{eval:n*k/m}}', M_RENVERSE, 'Fraction renversée')]),
    ],
    # v1 : n × a/d → n·a/d.
    'c257a672': [
        (0, 0, [E('\\frac{{{eval:n*a}}}{{{eval:n*d}}}', M_DEUX_MULT, 'Numérateur et dénominateur multipliés'),
                E('\\frac{{{a}}}{{{eval:n*d}}}', M_DEN_MULT, 'Dénominateur multiplié')]),
    ],
    # v1 : a/d + c/d.
    '13ccf7b1': [
        (0, 0, [E('\\frac{{{eval:a+c}}}{{{eval:2*d}}}', M_DEN_ADD, 'Dénominateurs additionnés'),
                E('\\frac{{{eval:a+c}}}{{{eval:d*d}}}', M_DEN_CARRE, 'Dénominateurs multipliés')]),
    ],
    # v1 : a/d − c/d.
    'a14767bc': [
        (0, 0, [E('\\frac{{{eval:a+c}}}{{{d}}}', M_ADD_NUM, 'Numérateurs additionnés')]),
    ],
    # v1 : a/b + c/d, d = b·k, dans un ordre ou l'autre → (a·k + c)/d.
    '1170d061': [
        (0, 0, [E('\\frac{{{eval:a+c}}}{{{eval:b+d}}}', M_TOUT_ADD, 'Tout additionné'),
                E('\\frac{{{eval:a+c}}}{{{d}}}', M_NUM_PAS_CHANGE, 'Numérateur inchangé')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponses saisies, message)
# ---------------------------------------------------------------------------------------------

VC9 = {'k': 12, 'n': 60, 'p': 2, 'q': 5}
VC9b = {'n': 3, 'p': 5, 'q': 4}
V0B = {'a': 6, 'b': 3, 'c': 2}
V8F = {'a': 3, 'b': 6, 'c': 4}
V92 = {'a': 8, 'b': 6, 'c': 5}
V92b = {'a': 7, 'b': 9, 'c': 4}
V37 = {'a': 3, 'b': 7, 'n': 4}
V37b = {'a': 2, 'b': 9, 'n': 5}
V53 = {'a': 3, 'b': 4, 'n': 7}
V5A = {'a': 5, 'b': 6, 'k': 2, 'n': 12}
V58 = {'a': 4, 'b': 5, 'c': 7}
VC99 = {'L': 6, 'N': 5, 'a': 2, 'b': 3, 'c': 1, 'd': 6, 'm': 2}
VDD = {'a': 8, 'b': 9, 'c': 3}
VDDb = {'L': 6, 'N': 3, 'a': 2, 'b': 3, 'c': 1, 'd': 6, 'm': 2}
V2F = {'c': 1, 'd': 8, 'n': 2}
V5C2 = {'N': 30, 'k': 6, 'p': 2, 'q': 5}
V5C3 = {'S': 24, 'k': 8, 'p': 1, 'q': 3}
V5C4 = {'N': 7, 'a': 2, 'b': 5, 'c': 3, 'd': 10, 'm': 2}
V75 = {'a': 40, 'b': 38}
V5C8 = {'a': 120, 'c': 0, 'd': 400, 'm': 4, 'p': 30}
VCF = {'k': 3, 'm': 2, 'n': 12, 'o': 0, 'p': 4}
VC25 = {'a': 5, 'd': 4, 'n': 3}
V13 = {'a': 7, 'c': 8, 'd': 12}
V11 = {'a': 3, 'b': 2, 'c': 7, 'd': 8, 'k': 4, 's': 0, 'ak': 12, 'dd': 8, 'dn': 7, 'gd': 2, 'gn': 3}

SPECS = {
    'c9c3a8a3': [
        (0, VC9, ['12'], M_DIV_SEUL), (0, VC9, ['120'], M_SANS_DIV), (0, VC9, ['150'], M_RENVERSE),
        (1, VC9b, ['\\frac{5}{12}'], M_DEN_MULT), (1, VC9b, ['\\frac{15}{12}'], M_DEUX_MULT),
    ],
    '0be55013': [(0, V0B, ['6'], M_DIV_SEUL), (0, V0B, ['36'], M_SANS_DIV), (0, V0B, ['8'], M_RENVERSE)],
    '8ffdbdb1': [(0, V8F, ['72'], M_SANS_DIV), (0, V8F, ['6'], M_SIMPLIFIE_SEUL)],
    '9293eb9a': [
        (0, V92, ['240'], M_SANS_DIV), (0, V92, ['8'], M_DIV_SEUL), (0, V92, ['40'], M_ENTIER_RECOPIE),
        (1, V92b, ['252'], M_SANS_DIV), (1, V92b, ['7'], M_DIV_SEUL), (1, V92b, ['28'], M_ENTIER_RECOPIE),
    ],
    '378aa770': [
        (0, V37, ['\\frac{12}{28}'], M_DEUX_MULT), (0, V37, ['\\frac{3}{28}'], M_DEN_MULT),
        (1, V37b, ['\\frac{10}{45}'], M_DEUX_MULT), (1, V37b, ['\\frac{2}{45}'], M_DEN_MULT),
    ],
    '53045ec4': [
        (0, V53, ['\\frac{4}{3}'], M_FACTEUR_RENVERSE), (0, V53, ['\\frac{21}{4}'], M_PRODUIT),
        (0, V53, ['7'], M_N_RECOPIE),
    ],
    '5af91ef2': [(0, V5A, ['60'], M_SANS_DIV), (0, V5A, ['\\frac{5}{6}'], M_FRACTION_RECOPIEE)],
    '58bbee5d': [(0, V58, ['\\frac{9}{14}'], M_DEN_ADD), (0, V58, ['\\frac{9}{49}'], M_DEN_CARRE)],
    'c99be374': [
        (0, VC99, ['\\frac{3}{9}'], M_TOUT_ADD), (0, VC99, ['\\frac{3}{6}'], M_NUM_PAS_CHANGE),
        (0, VC99, ['\\frac{5}{18}'], M_DEN_PRODUIT),
    ],
    'ddf5d292': [
        (0, VDD, ['\\frac{11}{9}'], M_ADD_NUM), (0, VDD, ['\\frac{5}{81}'], M_DEN_CARRE),
        (1, VDDb, ['\\frac{1}{3}'], M_TOUT_SOUS), (1, VDDb, ['\\frac{3}{18}'], M_DEN_PRODUIT),
    ],
    '2ff6e717': [(0, V2F, ['\\frac{1}{8}'], M_ENTIER_MOINS_NUM), (0, V2F, ['\\frac{17}{8}'], M_ADD_ENTIER)],
    '5cd25c2b': [
        (1, V5C2, ['6'], M_DIV_SEUL), (1, V5C2, ['60'], M_SANS_DIV), (1, V5C2, ['18'], M_COMPLEMENT_ELEVES),
        (2, V5C3, ['23'], M_NUM_ENLEVE),
        (3, V5C4, ['\\frac{5}{15}'], M_TOUT_ADD), (3, V5C4, ['\\frac{5}{10}'], M_NUM_PAS_CHANGE),
    ],
    'f9e9637c': [
        (0, {'c': 0, 'p': 35}, ['0{,}35'], M_DECIMAL_SUR_CENT),
        (1, {'n': 23}, ['0{,}23'], M_DECIMAL_SUR_CENT),
        (2, {'t': 0}, ['1'], M_TOUS_UN), (2, {'t': 1}, ['0{,}5'], M_MOITIE_DECIMAL), (2, {'t': 1}, ['2'], M_MOITIE_DEUX),
    ],
    '62590cd3': [(0, {'a': 71}, ['\\frac{71}{10}'], M_SUR_DIX)],
    '8fd459da': [(0, {'a': 71}, ['0{,}71\\%'], M_DECIMAL_POURCENT)],
    'c1a83c8f': [(0, {'a': 4, 'b': 3}, ['\\frac{1}{75}'], M_CHIFFRES_DEN)],
    '5d7726eb': [(0, {'a': 25, 'b': 25}, ['\\frac{25}{10}'], M_SUR_DIX_SIMPLIFIER)],
    '0e4284e3': [(0, {'a': 36}, ['144'], M_50_FOIS), (0, {'a': 36}, ['1{,}44'], M_50_DIV)],
    '625ef069': [
        (0, {'a': 11}, ['22'], M_25_MOITIE), (0, {'a': 11}, ['19'], M_25_MOINS), (0, {'a': 11}, ['1{,}76'], M_25_DIV),
    ],
    'fc34853f': [
        (0, {'a': 36}, ['3\\,600'], M_10_FOIS), (0, {'a': 36}, ['350'], M_10_MOINS), (0, {'a': 36}, ['3{,}6'], M_10_CENT),
    ],
    '892540a1': [
        (0, {'a': 71}, ['0{,}71'], M_10_CENT), (0, {'a': 71}, ['61'], M_10_MOINS), (0, {'a': 71}, ['710'], M_10_FOIS),
    ],
    'ab9fa42c': [
        (0, {'a': 9}, ['9'], M_75_QUART), (0, {'a': 9}, ['-39'], M_75_MOINS), (0, {'a': 9}, ['0{,}48'], M_75_DIV),
    ],
    '75b46e1c': [
        (0, V75, ['340'], M_POURCENT_MOINS), (0, V75, ['15\\,200'], M_POURCENT_SANS_CENT), (0, V75, ['38'], M_DIX_POURCENT),
    ],
    '35754c24': [(0, {'a': 7, 'c': 0, 'd': 20, 'k': 5}, ['7'], M_PARTIE_RECOPIEE)],
    '5c8a6da6': [(0, V5C8, ['120'], M_PARTIE_RECOPIEE), (0, V5C8, ['480'], M_MULTIPLIE_PARTIE)],
    'ef1ed0ce': [(0, {'k': 3, 'n': 12, 'o': 0, 'p': 4}, ['36'], M_PART_MULTIPLIE)],
    'cf85bd1b': [(0, VCF, ['4'], M_DIV_SEUL), (0, VCF, ['24'], M_SANS_DIV), (0, VCF, ['18'], M_RENVERSE)],
    'c257a672': [(0, VC25, ['\\frac{15}{12}'], M_DEUX_MULT), (0, VC25, ['\\frac{5}{12}'], M_DEN_MULT)],
    '13ccf7b1': [(0, V13, ['\\frac{15}{24}'], M_DEN_ADD), (0, V13, ['\\frac{15}{144}'], M_DEN_CARRE)],
    'a14767bc': [(0, {'a': 37, 'c': 12, 'd': 40}, ['\\frac{49}{40}'], M_ADD_NUM)],
    '1170d061': [(0, V11, ['\\frac{10}{10}'], M_TOUT_ADD), (0, V11, ['\\frac{10}{8}'], M_NUM_PAS_CHANGE)],
}

# Erreurs validées mais écartées : elles tombent sur la bonne réponse sur certains tirages.
ECARTEES = {
    'c9c3a8a3 v2': '(p + n)/q : égale p·n/q quand p = n = 2',
    '378aa770 v1 et v2': '(a + n)/b : égale a·n/b quand a = n = 2',
    '5af91ef2 v1': 'k : égale a·k quand a = 1',
    '58bbee5d v1': '(a·b)/c : égale (a + b)/c quand a = b = 2',
    'ddf5d292 v2': '|a − c|/d : égale la bonne réponse, par exemple pour 5/3 − 10/9',
    '2ff6e717 v1': '(d − c)/d : égale (n·d − c)/d quand n = 1',
    '5cd25c2b v3': 'p·k : égale S − p·k quand q = 2 ; S − k : égale S − p·k quand p = 1',
    '5cd25c2b v4': '1 − (a·m + c)/d : égale la bonne réponse quand a·m + c = d/2',
    'f9e9637c v1': '100 − p : égale p quand p = 50',
    'f9e9637c v2': '100 − n : égale n quand n = 50',
    '62590cd3 v1': '100/a : égale a/100 quand a = 100',
    '8fd459da v1': '(100 − a) % : égale a % quand a = 50',
    'c1a83c8f v1': 'partie décimale sur 10 : égale la bonne réponse pour un décimal à un chiffre après la virgule',
    '5d7726eb v1': '1/a : égale a/100 quand a = 10 ; 100/a : égale a/100 quand a = 100',
    '0e4284e3': 'N − 50 : égale 50 % de N quand N = 100',
    '35754c24 v1': 'd − a : égale a·k quand d = 25 et a = 5 ; 100 − a·k : égale a·k quand a·k = 50',
    '5c8a6da6 v1': 'd − a : égale p quand d = 300 et p = 75, ou d = 400 et p = 80',
    'ef1ed0ce v1': 'n − k : égale p quand k = p = 2',
    'c257a672 v1': '(n + a)/d : égale n·a/d quand n = a = 2',
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', sum(len(c) for c in ERREURS.values()), 'cases,',
      sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
