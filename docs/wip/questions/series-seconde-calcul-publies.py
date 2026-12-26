"""Ajoute les erreurs prévues (et leurs specs) aux 16 modèles publiés repris dans les séries du
chantier series-seconde-calcul, exportés dans scripts/questions/2-series-calcul-publies/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-calcul-progress.md, section
« Lot des modèles : phase 0 », « Publiés à compléter ». Seules les cases d'écriture en reçoivent
(ni choix, ni étapes à ranger). Le juge compare la valeur : une erreur qui peut valoir la réponse
juste pour un tirage n'est pas retenue.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »).

Usage : python3 docs/wip/questions/series-seconde-calcul-publies.py scripts/questions/2-series-calcul-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


# id8 → [(variation, case, [erreurs], [specs])]
LOT = {}

# --- 1bb39e2d / bfdb42c0 : affectations successives -------------------------------------------
M_AF_ANC = 'La troisième ligne utilise la valeur de b, pas l\'ancienne valeur de a.'
M_AF_B = 'Après la troisième ligne, la variable a contient un produit : elle a changé.'
M_AF_DEP = 'La variable a a changé à la troisième ligne : elle ne garde pas sa valeur de départ.'
M_AF_ORD = 'La dernière ligne calcule a − b, dans cet ordre : tu as calculé b − a.'
M_AF_OLD = 'La dernière ligne utilise la nouvelle valeur de a, celle de la troisième ligne.'
V_AF = {'a': 3, 'p': 4, 'k': 3, 'b1': 7, 'a2': 21, 'b2': 14}
LOT['1bb39e2d'] = [
    (0, 0, [e('{{eval:(k)*(a)}}', M_AF_ANC, 'Ancienne valeur de a multipliée'),
            e('{{b1}}', M_AF_B, 'a prend la valeur de b'),
            e('{{a}}', M_AF_DEP, 'a garde sa valeur de départ')],
     [s(0, V_AF, ['9', '14'], M_AF_ANC, '9'), s(0, V_AF, ['7', '14'], M_AF_B, '7'),
      s(0, V_AF, ['3', '14'], M_AF_DEP, '3')]),
    (0, 1, [e('{{eval:-(b2)}}', M_AF_ORD, 'b − a au lieu de a − b'),
            e('{{eval:(k)*(a)-(b1)}}', M_AF_OLD, 'Ancienne valeur de a')],
     [s(0, V_AF, ['21', '-14'], M_AF_ORD, '−14'), s(0, V_AF, ['21', '2'], M_AF_OLD, '2')]),
]
M_PY_ANC = 'La troisième ligne utilise la valeur de y, pas l\'ancienne valeur de x.'
M_PY_Y = 'Après la troisième ligne, la variable x contient un produit : elle a changé.'
M_PY_DEP = 'La variable x a changé à la troisième ligne : elle ne garde pas sa valeur de départ.'
M_PY_ORD = 'La dernière ligne calcule x - y, dans cet ordre : tu as calculé y - x.'
M_PY_OLD = 'La dernière ligne utilise la nouvelle valeur de x, celle de la troisième ligne.'
M_PY_A = 'La ligne a = b remplace la valeur de a : a ne garde pas sa valeur de départ.'
M_PY_ECH = ('{{if:t==0|Après a = b, les deux variables valent la même chose : la ligne b = a ne'
            ' rend pas à b l\'ancienne valeur de a.|La variable c a gardé l\'ancienne valeur de a :'
            ' la ligne b = c la donne à b.}}')
M_PY_ECH0 = ('Après a = b, les deux variables valent la même chose : la ligne b = a ne rend pas à b'
             ' l\'ancienne valeur de a.')
M_PY_ECH1 = 'La variable c a gardé l\'ancienne valeur de a : la ligne b = c la donne à b.'
V_PY = {'a': 3, 'b': 4, 'c': 3, 'y1': 7, 'x2': 21, 'y2': 14}
LOT['bfdb42c0'] = [
    (0, 0, [e('{{eval:(c)*(a)}}', M_PY_ANC, 'Ancienne valeur de x multipliée'),
            e('{{y1}}', M_PY_Y, 'x prend la valeur de y'),
            e('{{a}}', M_PY_DEP, 'x garde sa valeur de départ')],
     [s(0, V_PY, ['9', '14'], M_PY_ANC, '9'), s(0, V_PY, ['7', '14'], M_PY_Y, '7'),
      s(0, V_PY, ['3', '14'], M_PY_DEP, '3')]),
    (0, 1, [e('{{eval:-(y2)}}', M_PY_ORD, 'y − x au lieu de x − y'),
            e('{{eval:(c)*(a)-(y1)}}', M_PY_OLD, 'Ancienne valeur de x')],
     [s(0, V_PY, ['21', '-14'], M_PY_ORD, '−14'), s(0, V_PY, ['21', '2'], M_PY_OLD, '2')]),
    (1, 0, [e('{{a}}', M_PY_A, 'a garde sa valeur de départ')],
     [s(1, {'t': 0, 'a': 5, 'b': 12, 'fb': 12}, ['5', '12'], M_PY_A, 'a = 5')]),
    (1, 1, [e('{{eval:(1-(t))*(a)+(t)*(b)}}', M_PY_ECH, 'Échange mal suivi')],
     [s(1, {'t': 0, 'a': 5, 'b': 12, 'fb': 12}, ['12', '5'], M_PY_ECH0, 'b = 5 (t = 0)'),
      s(1, {'t': 1, 'a': 5, 'b': 12, 'fb': 5}, ['12', '12'], M_PY_ECH1, 'b = 12 (t = 1)')]),
]

# --- 33d8874a : écritures fractionnaires --------------------------------------------------------
M_33_MUL = 'Diviser par une fraction, c\'est multiplier par son inverse : tu as multiplié par la fraction elle-même.'
M_33_ADD = 'On n\'ajoute pas les numérateurs entre eux et les dénominateurs entre eux : il faut un dénominateur commun.'
M_33_REN = 'Tu as renversé le résultat : c\'est la fraction de droite qu\'on remplace par son inverse.'
M_33_D3 = 'On n\'ajoute pas les dénominateurs : le dénominateur commun est le plus grand des deux.'
M_33_N = 'Avec le dénominateur commun, le premier numérateur est multiplié lui aussi.'
M_33_INV = 'C\'est la fraction de droite qu\'on remplace par son inverse, pas celle de gauche.'
M_33_PROD = 'Diviser par une fraction, c\'est multiplier par son inverse, pas par la fraction elle-même.'
M_33_UN = 'Le nombre 1 s\'écrit avec le même dénominateur avant d\'ajouter : 1 n\'est pas ajouté au seul numérateur.'
M_33_TOUT = 'On n\'ajoute pas 1 au numérateur et au dénominateur : le nombre 1 s\'écrit d\'abord avec le même dénominateur.'
V_33 = {'b': 2, 'd': 3, 'a': 1, 'c': 1, 'f': 5, 'g': 3}
LOT['33d8874a'] = [
    (0, 0, [e('{{eval:((a)/(b)+(c)/(d))*(f)/(g)}}', M_33_MUL, 'Multiplié par la fraction'),
            e('{{eval:((a)+(c))/((b)+(d))*(g)/(f)}}', M_33_ADD, 'Somme terme à terme'),
            e('{{eval:(f)/(g)/((a)/(b)+(c)/(d))}}', M_33_REN, 'Résultat renversé')],
     [s(0, V_33, '\\frac{25}{18}', M_33_MUL, '25/18'), s(0, V_33, '\\frac{6}{25}', M_33_ADD, '6/25'),
      s(0, V_33, '2', M_33_REN, '2')]),
    (1, 0, [e('\\frac{ {{eval:(a)+(b)}} }{3{{L}} }', M_33_D3, 'Dénominateurs additionnés'),
            e('\\frac{ {{eval:(a)+(b)}} }{2{{L}} }', M_33_N, 'Premier numérateur pas multiplié')],
     [s(1, {'L': 'x|x', 'a': 3, 'b': 1}, '\\frac{4}{3x}', M_33_D3, '4/(3x)'),
      s(1, {'L': 'x|x', 'a': 3, 'b': 5}, '\\frac{8}{2x}', M_33_N, '8/(2x)')]),
    (2, 0, [e('\\frac{ {{b}} }{ {{a}}{{L}} }', M_33_INV, 'Inverse de la première fraction'),
            e('\\frac{ {{eval:(a)*(b)}} }{ {{L}}^3}', M_33_PROD, 'Multiplié au lieu de divisé')],
     [s(2, {'L': 'x|x', 'a': 2, 'b': 4, 'na': 1, 'nb': 2}, '\\frac{4}{2x}', M_33_INV, '4/(2x)'),
      s(2, {'L': 'x|x', 'a': 2, 'b': 4, 'na': 1, 'nb': 2}, '\\frac{8}{x^3}', M_33_PROD, '8/x³')]),
    (3, 0, [e('\\frac{ {{eval:1+(k)}} }{ {{L}} }', M_33_UN, '1 ajouté au numérateur'),
            e('\\frac{ {{eval:1+(k)}} }{ {{L}}+1}', M_33_TOUT, '1 ajouté en haut et en bas')],
     [s(3, {'L': 'x|x', 'k': 3}, '\\frac{4}{x}', M_33_UN, '4/x'),
      s(3, {'L': 'x|x', 'k': 3}, '\\frac{4}{x+1}', M_33_TOUT, '4/(x + 1)')]),
]

# --- 37ef27bc : racine d'un carré --------------------------------------------------------------
M_37_NEG = 'Une racine carrée est toujours positive : $\\sqrt{a^2} = |a|$.'
M_37_CAR = 'Tu as élevé au carré sans prendre la racine : $\\sqrt{a^2} = |a|$.'
M_37_V1 = 'Ce nombre est négatif ; une racine carrée est toujours positive : $\\sqrt{a^2} = |a|$.'
M_37_V2 = 'Regarde le signe de l\'expression entre parenthèses avec la condition donnée : $\\sqrt{a^2} = |a|$.'
LOT['37ef27bc'] = [
    (0, 0, [e('-{{k}}', M_37_NEG, 'Racine négative'),
            e('{{eval:(k)^2}}', M_37_CAR, 'Carré sans la racine')],
     [s(0, {'k': 5}, '-5', M_37_NEG, '−5'), s(0, {'k': 5}, '25', M_37_CAR, '25')]),
    (1, 0, [e('{{if:t==0|1-\\sqrt{2}|{{if:t==1|3-\\pi|{{if:t==2|\\sqrt{3}-2|{{if:t==3|\\sqrt{5}-3'
              '|2-\\sqrt{7}}}}}}}}}', M_37_V1, 'Nombre négatif gardé')],
     [s(1, {'t': 0}, '1-\\sqrt{2}', M_37_V1, '1 − √2'),
      s(1, {'t': 4}, '2-\\sqrt{7}', M_37_V1, '2 − √7')]),
    (2, 0, [e('{{if:s==0|x-{{k}}|{{k}}-x}}', M_37_V2, 'Signe faux')],
     [s(2, {'k': 2, 's': 0}, 'x-2', M_37_V2, 'x − 2 sachant x < 2'),
      s(2, {'k': 2, 's': 1}, '2-x', M_37_V2, '2 − x sachant x > 2')]),
]

# --- 3cacefc5 : capital qui double --------------------------------------------------------------
M_3C_MOINS = 'Un tour de moins : la boucle tourne tant que c est strictement inférieur au seuil.'
M_3C_PLUS = 'Un tour de trop : la boucle s\'arrête dès que c atteint le seuil.'
M_3C_AV = 'C\'est la valeur de c avant le dernier tour : la boucle double encore c une fois.'
M_3C_2C = 'Un doublement de trop : la boucle s\'arrête dès que c atteint le seuil.'
V_3C = {'c': 100, 'M': 2000, 'N': 5, 'C': 3200}
LOT['3cacefc5'] = [
    (1, 0, [e('{{eval:(N)-1}}', M_3C_MOINS, 'Un tour de moins'),
            e('{{eval:(N)+1}}', M_3C_PLUS, 'Un tour de plus')],
     [s(1, V_3C, ['4', '3200'], M_3C_MOINS, 'n = 4'), s(1, V_3C, ['6', '3200'], M_3C_PLUS, 'n = 6')]),
    (1, 1, [e('{{eval:(C)/2}}', M_3C_AV, 'Avant le dernier tour'),
            e('{{eval:2*(C)}}', M_3C_2C, 'Un doublement de plus')],
     [s(1, V_3C, ['5', '1600'], M_3C_AV, 'c = 1600'), s(1, V_3C, ['5', '6400'], M_3C_2C, 'c = 6400')]),
]

# --- 610a25fb : choisir la forme (case 2) -------------------------------------------------------
M_61_COEF = 'Tu as pris le coefficient de x : f(0) est le terme constant de la forme développée.'
M_61_SIG = 'Attention aux signes : remplace x par 0 dans chaque facteur.'
M_61_OPP = 'Un facteur x − p s\'annule pour x = p, pas pour x = −p.'
M_61_UNE = 'Un produit est nul si l\'un des facteurs est nul : il y a deux solutions.'
M_61_ZERO = 'Ces nombres annulent f(x), mais l\'équation demande f(x) égal au terme constant, pas à 0.'
M_61_SIG2 = 'Attention au signe : x² + bx = 0 donne x(x + b) = 0, donc x = 0 ou x = −b.'
V_61 = {'p': 2, 'q': -3}
V_61A = {'a': 2, 'p': 2, 'q': -3}
SOL_OPP = '\\{ {{eval:-(p)}} ; {{eval:-(q)}} \\}'
SOL_UNE = '\\{ {{p}} \\}'
SOL_ZERO = '\\{ {{p}} ; {{q}} \\}'
SOL_SIG = '\\{ 0 ; {{eval:-(p)-(q)}} \\}'
LOT['610a25fb'] = [
    (0, 1, [e('{{eval:-(p)-(q)}}', M_61_COEF, 'Coefficient de x'),
            e('{{eval:-(p)*(q)}}', M_61_SIG, 'Signe du produit')],
     [s(0, V_61, ['1', '1'], M_61_COEF, '1'), s(0, V_61, ['1', '6'], M_61_SIG, '6')]),
    (1, 1, [e(SOL_OPP, M_61_OPP, 'Solutions opposées'), e(SOL_UNE, M_61_UNE, 'Une seule solution')],
     [s(1, V_61, ['0', '\\{ -2 ; 3 \\}'], M_61_OPP, '{−2 ; 3}'),
      s(1, V_61, ['0', '\\{ 2 \\}'], M_61_UNE, '{2}')]),
    (2, 1, [e(SOL_ZERO, M_61_ZERO, 'Solutions de f(x) = 0'), e(SOL_SIG, M_61_SIG2, 'Signe faux')],
     [s(2, V_61, ['1', '\\{ 2 ; -3 \\}'], M_61_ZERO, '{2 ; −3}'),
      s(2, V_61, ['1', '\\{ 0 ; 1 \\}'], M_61_SIG2, '{0 ; 1}')]),
    (4, 1, [e(SOL_OPP, M_61_OPP, 'Solutions opposées'), e(SOL_UNE, M_61_UNE, 'Une seule solution')],
     [s(4, V_61A, ['0', '\\{ -2 ; 3 \\}'], M_61_OPP, '{−2 ; 3}'),
      s(4, V_61A, ['0', '\\{ 2 \\}'], M_61_UNE, '{2}')]),
    (5, 1, [e(SOL_ZERO, M_61_ZERO, 'Solutions de f(x) = 0'), e(SOL_SIG, M_61_SIG2, 'Signe faux')],
     [s(5, V_61A, ['1', '\\{ 2 ; -3 \\}'], M_61_ZERO, '{2 ; −3}'),
      s(5, V_61A, ['1', '\\{ 0 ; 1 \\}'], M_61_SIG2, '{0 ; 1}')]),
]

# --- b1e27739 / f57c0a5a : réduire des racines ---------------------------------------------------
M_B1 = 'Tu as sorti le carré sans prendre sa racine : $\\sqrt{a^2 b} = a\\sqrt{b}$.'
LOT['b1e27739'] = [
    (0, 0, [e('{{eval:(a)*(a)}}\\sqrt{ {{b}} }', M_B1, 'Racine du carré oubliée')],
     [s(0, {'a': 5, 'b': 2, 'expression1': 'sqrt(50)'}, '25\\sqrt{2}', M_B1, '25√2')]),
]
M_F5_SOM = 'On n\'ajoute pas sous la racine : réduis chaque racine, puis ajoute les deux termes.'
M_F5_PROD = 'Les deux termes ont la même racine : on ajoute leurs coefficients, on ne les multiplie pas.'
M_F5_CAR = 'Tu as gardé les carrés : $\\sqrt{a^2 b} = a\\sqrt{b}$, le coefficient est a et non a².'
V_F5 = {'a': 2, 'b': 3, 'c': 3, 'expression1': 'sqrt(12)+sqrt(27)'}
LOT['f57c0a5a'] = [
    (0, 0, [e('\\sqrt{ {{eval:(a)*(a)*(c)+(b)*(b)*(c)}} }', M_F5_SOM, 'Somme sous la racine'),
            e('{{eval:(a)*(b)}}\\sqrt{ {{c}} }', M_F5_PROD, 'Coefficients multipliés'),
            e('{{eval:(a)*(a)+(b)*(b)}}\\sqrt{ {{c}} }', M_F5_CAR, 'Carrés gardés')],
     [s(0, V_F5, '\\sqrt{39}', M_F5_SOM, '√39'), s(0, V_F5, '6\\sqrt{3}', M_F5_PROD, '6√3'),
      s(0, V_F5, '13\\sqrt{3}', M_F5_CAR, '13√3')]),
]

# --- bcc687bb : première puissance qui dépasse un seuil ---------------------------------------------
M_BC_AV = 'C\'est le dernier n pour lequel la condition du while est vraie : la boucle ajoute encore 1.'
M_BC_PUI = 'La fonction renvoie n, l\'exposant, et non la puissance.'
V_BC0 = {'q': 2, 'N': 4, 'lo': 8, 'hi': 15, 'M': 10}
V_BC2 = {'t': 0, 'c': 3, 's': 0.3, 'N': 2}
LOT['bcc687bb'] = [
    (0, 0, [e('{{eval:(N)-1}}', M_BC_AV, 'Un de moins'), e('{{eval:(q)^(N)}}', M_BC_PUI, 'La puissance')],
     [s(0, V_BC0, '3', M_BC_AV, '3'), s(0, V_BC0, '16', M_BC_PUI, '16')]),
    (2, 0, [e('{{eval:(N)-1}}', M_BC_AV, 'Un de moins'), e('{{eval:0.5^(N);d}}', M_BC_PUI, 'La puissance')],
     [s(2, V_BC2, '1', M_BC_AV, '1'), s(2, V_BC2, '0.25', M_BC_PUI, '0,25')]),
]

# --- bfbd40fc : programme B --------------------------------------------------------------------
M_BF = 'Le programme multiplie d\'abord, puis ajoute : seul x est multiplié.'
V_BF = {'a': 3, 't': 0, 'm': 6}
LOT['bfbd40fc'] = [
    (0, 1, [e('{{eval:(m)*x+(m)*(a)^2}}', M_BF, 'Ajouté avant de multiplier')],
     [s(0, V_BF, ['6x+9', '6x+54', '0'], M_BF, '6x + 54')]),
]

# --- c1c9cfc3 : application numérique ----------------------------------------------------------
M_C1_VIRG = 'Attention à la virgule : l\'intensité est un nombre décimal.'
M_C1_ADD = 'La formule est un produit : on multiplie les grandeurs, on ne les ajoute pas.'
M_C1_DEMI = 'La durée contient une demi-heure : écris-la en heures, avec une virgule.'
M_C1_REN = 'La masse volumique est la masse divisée par le volume, pas l\'inverse.'
M_C1_PRODV = 'La formule est un quotient : on divise la masse par le volume.'
M_C1_DEMI2 = 'Le facteur un demi a été oublié.'
M_C1_CARRE = 'Seule la vitesse est au carré, pas la masse.'
M_C1_SANSC = 'La vitesse est au carré dans la formule.'
LOT['c1c9cfc3'] = [
    (0, 0, [e('{{eval:10*(r)*(n)}}', M_C1_VIRG, 'Virgule oubliée'),
            e('{{eval:10*(r)+(n)/10;d}}', M_C1_ADD, 'Somme')],
     [s(0, {'r': 3, 'n': 4}, '120', M_C1_VIRG, '120'), s(0, {'r': 3, 'n': 4}, '30.4', M_C1_ADD, '30,4')]),
    (1, 0, [e('{{eval:10*(k)*(2*(j)+1)}}', M_C1_DEMI, 'Demi-heure mal écrite'),
            e('{{eval:10*(k)+(2*(j)+1)/2;d}}', M_C1_ADD, 'Somme')],
     [s(1, {'k': 6, 'j': 1}, '180', M_C1_DEMI, '180'), s(1, {'k': 6, 'j': 1}, '61.5', M_C1_ADD, '61,5')]),
    (2, 0, [e('{{eval:230*(n)}}', M_C1_VIRG, 'Virgule oubliée'),
            e('{{eval:230+(n)/2;d}}', M_C1_ADD, 'Somme')],
     [s(2, {'n': 5}, '1150', M_C1_VIRG, '1150'), s(2, {'n': 5}, '232.5', M_C1_ADD, '232,5')]),
    (3, 0, [e('\\frac{2}{ {{k}} }', M_C1_REN, 'Quotient renversé'),
            e('{{eval:50*(v)*(v)*(k)}}', M_C1_PRODV, 'Produit')],
     [s(3, {'v': 2, 'k': 3}, '\\frac{2}{3}', M_C1_REN, '2/3'), s(3, {'v': 2, 'k': 3}, '600', M_C1_PRODV, '600')]),
    (4, 0, [e('{{eval:(m)*(v)^2}}', M_C1_DEMI2, 'Un demi oublié'),
            e('{{eval:((m)*(v))^2/2}}', M_C1_CARRE, 'Masse au carré'),
            e('{{eval:(m)*(v)/2}}', M_C1_SANSC, 'Carré oublié')],
     [s(4, {'m': 4, 'v': 3}, '36', M_C1_DEMI2, '36'), s(4, {'m': 4, 'v': 3}, '72', M_C1_CARRE, '72'),
      s(4, {'m': 4, 'v': 3}, '6', M_C1_SANSC, '6')]),
]

# --- d7aa3f33 : ax + by = c ----------------------------------------------------------------------
M_D7_SX = 'Quand on fait passer un terme de l\'autre côté, son signe change.'
M_D7_DIV = 'Il faut diviser les deux termes par le coefficient de la lettre cherchée.'
M_D7_SC = 'Le terme constant ne change pas de signe : il est déjà du bon côté.'
LOT['d7aa3f33'] = [
    (0, 0, [e('{{eval:(a)/(b)}}x{{eval:(c)/(b);+}}', M_D7_SX, 'Signe de x'),
            e('{{eval:-(a)}}x{{eval:c;+}}', M_D7_DIV, 'Division oubliée'),
            e('{{eval:-(a)/(b)}}x{{eval:-(c)/(b);+}}', M_D7_SC, 'Signe de la constante')],
     [s(0, {'a': 2, 'b': 3, 'c': 6}, '\\frac{2}{3}x+2', M_D7_SX, '2/3 x + 2'),
      s(0, {'a': 2, 'b': 3, 'c': 6}, '-2x+6', M_D7_DIV, '−2x + 6'),
      s(0, {'a': 2, 'b': 3, 'c': 6}, '-\\frac{2}{3}x-2', M_D7_SC, '−2/3 x − 2')]),
    (1, 0, [e('{{eval:(b)/(a)}}y{{eval:(c)/(a);+}}', M_D7_SX, 'Signe de y'),
            e('{{eval:-(b)}}y{{eval:c;+}}', M_D7_DIV, 'Division oubliée'),
            e('{{eval:-(b)/(a)}}y{{eval:-(c)/(a);+}}', M_D7_SC, 'Signe de la constante')],
     [s(1, {'a': 3, 'b': 2, 'c': 6}, '\\frac{2}{3}y+2', M_D7_SX, '2/3 y + 2'),
      s(1, {'a': 3, 'b': 2, 'c': 6}, '-2y+6', M_D7_DIV, '−2y + 6'),
      s(1, {'a': 3, 'b': 2, 'c': 6}, '-\\frac{2}{3}y-2', M_D7_SC, '−2/3 y − 2')]),
]

# --- ec690625 : isoler une grandeur --------------------------------------------------------------
M_EC_REN = 'Tu as renversé le quotient : on divise les deux membres par l\'autre facteur.'
M_EC_MUL = 'Pour défaire une multiplication, on divise : on ne multiplie pas.'
M_EC_SOUS = 'Pour défaire une multiplication, on divise : on ne soustrait pas.'
M_EC_V = 'On multiplie les deux membres par V : la masse est le produit de ρ par V.'
M_EC_VQ = 'La masse est le produit de ρ par V, pas un quotient.'
M_EC_DIVM = 'On multiplie les deux membres par V, puis on divise par ρ.'
M_EC_PRODV = 'Pour défaire une division, on multiplie, puis on divise par ρ.'
M_EC_H_SOUS = 'h est multiplié par πr² : on divise par πr², on ne soustrait pas.'
M_EC_H_REN = 'Tu as renversé le quotient : V est au numérateur.'
M_EC_H_2 = 'L\'aire de la base est πr², pas 2πr.'
M_EC_R_RAC = 'Tu obtiens r², pas r : il faut encore prendre la racine carrée.'
M_EC_R_PI = 'On divise d\'abord S par π, puis on prend la racine carrée du tout.'
M_EC_R_SOUS = 'r² est multiplié par π : on divise par π, on ne soustrait pas.'
LOT['ec690625'] = [
    (0, 0, [e('{{if:w==0|\\frac{R}{U}|\\frac{I}{U}}}', M_EC_REN, 'Quotient renversé'),
            e('{{if:w==0|UR|UI}}', M_EC_MUL, 'Multiplié'),
            e('{{if:w==0|U-R|U-I}}', M_EC_SOUS, 'Soustrait')],
     [s(0, {'w': 0}, '\\frac{R}{U}', M_EC_REN, 'R/U'), s(0, {'w': 0}, 'UR', M_EC_MUL, 'UR'),
      s(0, {'w': 1}, 'U-I', M_EC_SOUS, 'U − I')]),
    (1, 0, [e('{{if:w==0|\\frac{t}{d}|\\frac{v}{d}}}', M_EC_REN, 'Quotient renversé'),
            e('{{if:w==0|dt|dv}}', M_EC_MUL, 'Multiplié'),
            e('{{if:w==0|d-t|d-v}}', M_EC_SOUS, 'Soustrait')],
     [s(1, {'w': 0}, '\\frac{t}{d}', M_EC_REN, 't/d'), s(1, {'w': 1}, 'dv', M_EC_MUL, 'dv'),
      s(1, {'w': 1}, 'd-v', M_EC_SOUS, 'd − v')]),
    (2, 0, [e('{{if:w==0|\\frac{\\rho}{V}|\\frac{\\rho}{m}}}',
              '{{if:w==0|' + M_EC_V + '|' + M_EC_DIVM + '}}', 'ρ et l\'autre lettre en quotient'),
            e('{{if:w==0|\\frac{V}{\\rho}|m\\rho}}', '{{if:w==0|' + M_EC_VQ + '|' + M_EC_PRODV + '}}',
              'Autre quotient ou produit')],
     [s(2, {'w': 0}, '\\frac{\\rho}{V}', M_EC_V, 'ρ/V'),
      s(2, {'w': 1}, '\\frac{\\rho}{m}', M_EC_DIVM, 'ρ/m'),
      s(2, {'w': 0}, '\\frac{V}{\\rho}', M_EC_VQ, 'V/ρ'),
      s(2, {'w': 1}, 'm\\rho', M_EC_PRODV, 'mρ')]),
    (3, 0, [e('V-\\pi r^2', M_EC_H_SOUS, 'Soustrait'),
            e('\\frac{\\pi r^2}{V}', M_EC_H_REN, 'Quotient renversé'),
            e('\\frac{V}{2\\pi r}', M_EC_H_2, '2πr au lieu de πr²')],
     [s(3, {}, 'V-\\pi r^2', M_EC_H_SOUS, 'V − πr²'), s(3, {}, '\\frac{\\pi r^2}{V}', M_EC_H_REN, 'πr²/V'),
      s(3, {}, '\\frac{V}{2\\pi r}', M_EC_H_2, 'V/(2πr)')]),
    (4, 0, [e('\\frac{S}{\\pi}', M_EC_R_RAC, 'Racine oubliée'),
            e('\\frac{\\sqrt{S}}{\\pi}', M_EC_R_PI, 'Racine de S seul'),
            e('\\sqrt{S-\\pi}', M_EC_R_SOUS, 'Soustrait')],
     [s(4, {}, '\\frac{S}{\\pi}', M_EC_R_RAC, 'S/π'), s(4, {}, '\\frac{\\sqrt{S}}{\\pi}', M_EC_R_PI, '√S/π'),
      s(4, {}, '\\sqrt{S-\\pi}', M_EC_R_SOUS, '√(S − π)')]),
]

# --- efd6bdb4 : démonstration √(ab) --------------------------------------------------------------
M_EF_CAR = 'Le carré d\'une racine carrée redonne le nombre : $\\left(\\sqrt{a}\\right)^2 = a$, pas a².'
M_EF_RAC = 'Tu as gardé une racine : le carré de $\\sqrt{a}$ vaut a.'
LOT['efd6bdb4'] = [
    (0, 0, [e('a^2b^2', M_EF_CAR, 'Carrés de a et b'), e('\\sqrt{ab}', M_EF_RAC, 'Racine gardée')],
     [s(0, {}, 'a^2b^2', M_EF_CAR, 'a²b²'), s(0, {}, '\\sqrt{ab}', M_EF_RAC, '√(ab)')]),
]

# --- f44a9209 / f5cc8558 : (a + b + c)², (a + b)³ ---------------------------------------------
M_F4_DBL = 'C\'est un double produit : bc et cb donnent 2bc.'
M_F4_ABC = 'On multiplie les termes deux par deux : le produit des trois lettres n\'apparaît pas.'
M_F4_SANS = 'Il manque les doubles produits : 2xy, et les produits de x et de y par le nombre.'
M_F4_XY = 'Il manque le double produit 2xy.'
M_F4_K = 'Il manque les doubles produits de x et de y par le nombre.'
LOT['f44a9209'] = [
    (0, 0, [e('bc', M_F4_DBL, 'Double oublié'), e('2abc', M_F4_ABC, 'Produit des trois')],
     [s(0, {}, 'bc', M_F4_DBL, 'bc'), s(0, {}, '2abc', M_F4_ABC, '2abc')]),
    (1, 0, [e('x^2+y^2+{{eval:(k)^2}}', M_F4_SANS, 'Doubles produits oubliés'),
            e('x^2+y^2+{{eval:(k)^2}}+{{eval:2*(k)}}x+{{eval:2*(k)}}y', M_F4_XY, 'Sans 2xy'),
            e('x^2+2xy+y^2+{{eval:(k)^2}}', M_F4_K, 'Sans 2kx et 2ky')],
     [s(1, {'k': 3}, 'x^2+y^2+9', M_F4_SANS, 'x² + y² + 9'),
      s(1, {'k': 3}, 'x^2+y^2+9+6x+6y', M_F4_XY, 'sans 2xy'),
      s(1, {'k': 3}, 'x^2+2xy+y^2+9', M_F4_K, 'sans 6x + 6y')]),
]
M_F5_3 = 'Il y a trois produits égaux à ab² : le coefficient est 3.'
M_F5_2 = 'Il y a trois produits égaux à ab², pas deux : le coefficient est 3.'
M_F5_CUBE = '(a + b)³ n\'est pas a³ + b³ : il manque les termes en x² et en x.'
M_F5_SANS3 = 'Les coefficients sont 1, 3, 3, 1 : tu as oublié les 3.'
LOT['f5cc8558'] = [
    (0, 0, [e('ab^2', M_F5_3, 'Coefficient 3 oublié'), e('2ab^2', M_F5_2, 'Coefficient 2')],
     [s(0, {}, 'ab^2', M_F5_3, 'ab²'), s(0, {}, '2ab^2', M_F5_2, '2ab²')]),
    (1, 0, [e('x^3{{eval:(k)^3;+}}', M_F5_CUBE, 'Cube de chaque terme'),
            e('x^3{{eval:k;+}}x^2{{eval:(k)^2;+}}x{{eval:(k)^3;+}}', M_F5_SANS3, 'Coefficients 3 oubliés')],
     [s(1, {'k': 2}, 'x^3+8', M_F5_CUBE, 'x³ + 8'), s(1, {'k': 2}, 'x^3+2x^2+4x+8', M_F5_SANS3, 'sans les 3')]),
]


def fichier(id8):
    for nom in os.listdir(DOSSIER):
        if nom.startswith(id8) and nom.endswith('.json'):
            return os.path.join(DOSSIER, nom)
    raise SystemExit('introuvable : ' + id8)


for id8, cases in LOT.items():
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    # Specs déjà écrites par ce script : remplacées ; specs « incorrect » sans message que
    # touche une erreur prévue : retirées (elles sont remplacées par la spec du message).
    nouvelles = [sp for c in cases for sp in c[3]]
    couverts = {(sp['variationIndex'], tuple(sp['answers'])) for sp in nouvelles}
    specs = [sp for sp in m.get('testSpecs', [])
             if not sp['description'].startswith(PREFIXE)
             and not (sp['expected']['status'] == 'incorrect'
                     and (sp['variationIndex'], tuple(sp['answers'])) in couverts)]
    for vi, ci, erreurs, _ in cases:
        m['variations'][vi]['blanks'][ci]['expectedErrors'] = erreurs
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, sum(len(c[2]) for c in cases), 'erreurs prévues')
