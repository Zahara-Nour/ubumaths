"""Écrit les 11 modèles neufs du groupe « Utiliser les fonctions de référence » (objectifs 20 à 23).

Usage : python3 docs/wip/questions/objectifs-2de-reference/g5.py scripts/questions/2de-objectifs-reference-utiliser
"""
import sys

from commun import *  # noqa: F403

EQ = GEN + ' > équations et inéquations f(x) = k'
modele = groupe(sys.argv[1], EQ, N)
R = {'consigne': 'Résous.'}

# --- Objectif 20 : nombre de solutions --------------------------------------------------------------------------------------
NB = ['aucune solution', 'une seule solution', 'deux solutions']
K20 = [var('k', '1..20')]


def nombre(gauche, droite, juste, messages, etape, variables=K20):
    return qcm(f'Dans $\\mathbb{{R}}$, l\'équation ${gauche}={droite}$ a :', NB, juste, {i: (NB[i].capitalize(), messages[i]) for i in range(3) if i != juste}, variables, [etape],
               'Imagine la courbe de la fonction et la droite horizontale à la hauteur du second membre : combien de points communs ?')


def en_u(gauche, un, meme):
    oppose = f'Deux nombres opposés ont {meme} : si un nombre convient, son opposé aussi.'
    neg = f'{un} peut-{"il" if un == "Un carré" else "elle"} être négati{"f" if un == "Un carré" else "ve"} ?'
    zero = 'Quels nombres conviennent ? Teste 0, puis d\'autres nombres.'
    fem = un != 'Un carré'
    return [nombre(gauche, '{{k}}', 2, ['Le second membre est positif : la droite coupe la courbe.', oppose, ''], f'La droite $y={{{{k}}}}$ coupe la courbe en deux points, symétriques par rapport à l\'axe des ordonnées : il y a deux solutions, opposées.'),
            nombre(gauche, '0', 1, [zero, '', zero], f'{un} est nul{"le" if fem else ""} seulement pour $x=0$ : il y a une seule solution.', []),
            nombre(gauche, '-{{k}}', 0, ['', neg, neg], f'{un} n\'est jamais négati{"ve" if fem else "f"} : la droite $y=-{{{{k}}}}$ ne coupe pas la courbe, il n\'y a aucune solution.')]


T20 = 'Dire combien de solutions a une équation f(x) = k : cas '
modele('O20a-nombre-carre-valeur-absolue', T20 + '1', 'Carré ou valeur absolue, k positif, nul ou négatif.', '2-336', en_u('x^2', 'Un carré', 'le même carré') + en_u(AX, 'Une valeur absolue', 'la même valeur absolue'),
       [{'k': 7}, {}, {'k': 7}] * 2, delay=30)
SEUL = 'Contrairement au carré, deux nombres opposés n\'ont pas la même image.'
IL = 'Il y en a une : cherche quel nombre convient.'
INVZ = 'Un quotient dont le numérateur est 1 peut-il être égal à 0 ?'
RNEG = 'Une racine carrée peut-elle être négative ?'
MR = 'Un nombre négatif n\'a pas de racine carrée.'
modele('O20b-nombre-inverse-racine-cube', T20 + '2', 'Inverse, racine carrée ou cube.', '2-336',
       [nombre(IX, '{{k}}', 1, [IL, '', SEUL], 'Il y a une seule solution : l\'inverse de ${{k}}$.'), nombre(IX, '-{{k}}', 1, ['Un nombre négatif a un inverse, négatif lui aussi.', '', SEUL], 'Il y a une seule solution : l\'inverse de $-{{k}}$.'),
        nombre(IX, '0', 0, ['', INVZ, INVZ], 'La courbe de la fonction inverse ne coupe pas l\'axe des abscisses : un inverse n\'est jamais nul. Il n\'y a aucune solution.', []),
        nombre(RX, '{{k}}', 1, [IL, '', MR], 'Il y a une seule solution : le carré de ${{k}}$.'), nombre(RX, '-{{k}}', 0, ['', RNEG, RNEG], 'Une racine carrée n\'est jamais négative : il n\'y a aucune solution.'),
        nombre('x^3', '{{k}}', 1, [IL, '', SEUL], 'La fonction cube est croissante et sa courbe coupe une seule fois la droite $y={{k}}$ : il y a une seule solution.'),
        nombre('x^3', '-{{k}}', 1, ['Contrairement au carré, un cube peut être négatif.', '', SEUL], 'La fonction cube est croissante et sa courbe coupe une seule fois la droite $y=-{{k}}$ : il y a une seule solution.')],
       [{'k': 7}, {'k': 7}, {}, {'k': 7}, {'k': 7}, {'k': 7}, {'k': 7}], delay=30)

# --- Objectif 21 : 2x² + 3 = 11 -----------------------------------------------------------------------------------------------
H21 = 'Isole d\'abord le terme qui contient $x$, puis reconnais une équation de référence.'
NEGO = 'Il manque une solution : son opposé convient aussi.'
AC = [var('a', '2..5'), var('c', '1..9|-9..-1')]
KP = 'eval:a*%s+c'
C2 = [var('a', '2..5'), var('c', '1..9;±')]


def isole(terme, valeur):
    """Les deux étapes qui isolent la fonction de référence."""
    return [f'On isole : ${{{{a}}}}{terme}={{{{eval:k-c}}}}$, puis ${terme}={valeur}$.']


def deux(terme, image, faux):
    return equation('{{a}}%s{{c;+}}={{k}}' % terme, C2 + [var('r', '2..6'), var('k', KP % image)], ensemble('-{{r}}', '{{r}}'), [err('\\{ {{r}} \\}', 'Solution négative oubliée', NEGO), faux],
                    isole(terme, '{{eval:%s}}' % image) + ['$S=\\left\\{-{{r}}\\,;{{r}}\\right\\}$'], H21)


def aucune(terme, un, faux):
    return equation('{{a}}%s{{c;+}}={{k}}' % terme, C2 + [var('m', '1..6'), var('k', 'eval:c-a*m')], VIDE, [err(faux, 'Signe oublié', f'Isole le terme en x : le second membre est-il positif ou négatif ?')],
                    isole(terme, '-{{m}}') + [f'{un} n\'est jamais négati{"f" if un != "Une valeur absolue" and un != "Une racine carrée" else "ve"} : l\'équation n\'a pas de solution. $S=\\varnothing$'], H21)


T21 = 'Résoudre une équation comme 2x² + 3 = 11 : cas '
modele('O21a-se-ramener-carre', T21 + '1', 'Avec x² ou |x| : deux solutions ou aucune.', '2-336',
       [deux('x^2', 'r^2', err(ensemble('{{eval:-r^2}}', '{{eval:r^2}}'), 'Racine carrée oubliée', 'Tu as trouvé la valeur du carré de x : il reste à trouver x.')),
        deux(AX, 'r', err(ensemble('{{eval:-a*r}}', '{{eval:a*r}}'), 'Division oubliée', 'Il reste à diviser les deux membres par le nombre placé devant la valeur absolue.')),
        aucune('x^2', 'Un carré', ensemble('-\\sqrt{ {{m}} }', '\\sqrt{ {{m}} }')), aucune(AX, 'Une valeur absolue', ensemble('-{{m}}', '{{m}}'))],
       [{'a': 2, 'c': 3, 'r': 2}, {'a': 3, 'c': -4, 'r': 5}, {'a': 2, 'c': 5, 'm': 3}, {'a': 2, 'c': 5, 'm': 3}], delay=60, **R)


def avec_inverse(signe):
    t = '{{eval:%st}}' % signe
    s = signe
    o = '' if signe else '-'
    return equation('\\dfrac{ {{a}} }{x}{{c;+}}={{k}}', [var('a', '1..9'), var('t', '2..9'), var('c', '1..9;±'), var('k', f'eval:c{"-" if signe else "+"}t')], ensemble(s + '\\frac{ {{a}} }{ {{t}} }'),
                    [err(ensemble(s + '\\frac{ {{t}} }{ {{a}} }'), 'Quotient inversé', 'Vérifie : remplace x par ta réponse. Le quotient est-il dans le bon sens ?'), err(ensemble(o + '\\frac{ {{a}} }{ {{t}} }'), 'Signe', 'Vérifie le signe quand tu isoles le quotient.')],
                    [f'On isole : $\\dfrac{{ {{{{a}}}} }}{{x}}={t}$.', f'Donc $x={s}\\dfrac{{ {{{{a}}}} }}{{ {{{{t}}}} }}$.', f'$S=\\left\\{{{s}\\dfrac{{ {{{{a}}}} }}{{ {{{{t}}}} }}\\right\\}}$'], H21, ['gcd(a,t) == 1'])


modele('O21b-se-ramener-inverse', T21 + '2', 'Avec 1/x.', '2-336', [avec_inverse(''), avec_inverse('-')], [{'a': 5, 't': 3, 'c': 2}] * 2, delay=60, **R)


def seule(terme, image, juste, faux, signe=''):
    return equation('{{a}}%s{{c;+}}={{k}}' % terme, C2 + [var('r', '2..5'), var('k', 'eval:a*%s+c' % image)], ensemble(juste), faux, isole(terme, '{{eval:%s}}' % image) + ['$S=\\left\\{%s\\right\\}$' % juste], H21)


modele('O21c-se-ramener-racine-cube', T21 + '3', 'Avec √x ou x³.', '2-336',
       [seule(RX, 'r', '{{eval:r^2}}', [err('\\{ {{r}} \\}', 'Carré oublié', 'Tu as trouvé la racine carrée de x : il reste à trouver x.'), err('\\{ \\sqrt{ {{r}} } \\}', 'Racine au lieu du carré', 'Quel nombre a cette racine carrée ? C\'est un carré.')]),
        aucune(RX, 'Une racine carrée', '\\{ {{eval:m^2}} \\}'),
        seule('x^3', 'r^3', '{{r}}', [err(ensemble('-{{r}}', '{{r}}'), 'Deux solutions', 'Contrairement au carré, deux nombres opposés n\'ont pas le même cube.'), err('\\{ {{eval:r^3}} \\}', 'Cube trouvé, pas x', 'Tu as trouvé la valeur du cube de x : il reste à trouver x.')]),
        seule('x^3', '(-r^3)', '-{{r}}', [err('\\{ {{r}} \\}', 'Signe', 'Le cube d\'un nombre a le même signe que ce nombre.'), err(VIDE, 'Aucune solution', 'Contrairement au carré, un cube peut être négatif.')])],
       [{'a': 2, 'c': 3, 'r': 3}, {'a': 2, 'c': 3, 'm': 4}, {'a': 2, 'c': 3, 'r': 3}, {'a': 2, 'c': 3, 'r': 3}], delay=60, **R)

# --- Objectif 22 : 2x² + 3 < 11 -----------------------------------------------------------------------------------------------
H22 = 'Isole le terme qui contient $x$. Quand on divise par un nombre négatif, que devient le sens de l\'inégalité ?'
AUTRE = 'Tu as pris l\'autre côté : teste un nombre de ta réponse dans l\'inéquation.'
SENS = 'Quand on divise les deux membres par un nombre négatif, le sens de l\'inégalité change.'
O = [']', '[', ']', '[']
F = ['[', ']', '[', ']']


def solutions(forme, s, r):
    """Solutions de `forme` (s) sa valeur en r : 'u' = carré ou valeur absolue, 'r' = racine, 'c' = croissante sur ℝ."""
    o, f = O[s], F[s]
    if forme == 'u':
        return [(o, '-' + r, r, f)] if s < 2 else [(']', '-\\infty', '-' + r, f), (o, r, '+\\infty', '[')]
    if s > 1:
        return [(o, r, '+\\infty', '[')]
    return [('[', '0', r, f)] if forme == 'r' else [(']', '-\\infty', r, f)]


def se_ramener(terme, forme, image, borne, s, neg=False):
    """`s` : signe de l'inéquation donnée ; isoler le terme le garde, ou le renverse si le coefficient est négatif."""
    fin = (s + 2) % 4 if neg else s
    m = '-' if neg else ''
    juste, envers, bords = solutions(forme, fin, borne), solutions(forme, (fin + 2) % 4, borne), solutions(forme, fin ^ 1, borne)
    erreurs = [err(union(envers), 'Sens non changé' if neg else 'Mauvais côté', SENS if neg else AUTRE), err(union(bords), 'Crochets', LARGE if s in (1, 3) else STRICT)]
    if forme == 'u':
        erreurs.append(err(union([(']', '-\\infty', borne, F[fin])] if fin < 2 else [(O[fin], borne, '+\\infty', '[')]), 'Nombres négatifs oubliés', 'Pense aux nombres négatifs : teste −100 dans l\'inéquation.'))
    if forme == 'r' and fin < 2:
        erreurs.append(err(union([(']', '-\\infty', borne, F[fin])]), 'x ⩾ 0 oublié', 'Un nombre négatif n\'a pas de racine carrée : il n\'est pas solution.'))
    val = '{{eval:%s}}' % image
    divise = ('On divise par $-{{a}}$, négatif : le sens change.' if neg else 'On divise par ${{a}}$, positif : le sens ne change pas.')
    return equation('%s{{a}}%s{{c;+}}%s{{k}}' % (m, terme, SIGNES[s]), C2 + [var('r', '2..5'), var('k', f'eval:{m}a*{image}+c')], union(juste), erreurs,
                    ['$%s{{a}}%s%s{{eval:k-c}}$' % (m, terme, SIGNES[s]), f'{divise} ${terme}{SIGNES[fin]}{val}$', f'$S={union(juste)}$'], H22)


T22 = 'Résoudre une inéquation comme 2x² + 3 < 11 : cas '
J22 = {'a': 2, 'c': 3, 'r': 2}
modele('O22a-inequation-se-ramener-carre', T22 + '1', 'Avec x² ou |x|, coefficient positif.', '2-448', [se_ramener('x^2', 'u', 'r^2', '{{r}}', s) for s in range(4)] + [se_ramener(AX, 'u', 'r', '{{r}}', s) for s in (0, 3)], [J22] * 6, delay=75, **R)
modele('O22b-inequation-se-ramener-racine-cube', T22 + '2', 'Avec √x ou x³, coefficient positif.', '2-448', [se_ramener(RX, 'r', 'r', '{{eval:r^2}}', s) for s in (1, 2)] + [se_ramener('x^3', 'c', 'r^3', '{{r}}', s) for s in (0, 3)], [J22] * 4, delay=75, **R)
modele('O22c-inequation-coefficient-negatif', T22 + '3', 'Coefficient négatif : le sens change.', '2-448', [se_ramener('x^2', 'u', 'r^2', '{{r}}', s, True) for s in range(4)] + [se_ramener(AX, 'u', 'r', '{{r}}', 1, True), se_ramener('x^3', 'c', 'r^3', '{{r}}', 2, True)], [J22] * 6, delay=90, **R)

# --- Objectif 23 : problème concret ---------------------------------------------------------------------------------------------
MODEL = GEN
T23 = 'Résoudre un problème avec une fonction de référence : cas '
modele('O23a-probleme-equation', T23 + '1', 'Une équation : aire, volume ou chute.', '2-495',
       [variation('Une plaque carrée a une aire de ${{eval:n^2/100;d}}$ m².\n\nSon côté mesure $?$ m.', [var('n', '11..25!20')],
                  [deci('{{eval:n/10;d}}', [err('{{eval:n^2/400;d}}', 'Division par 4', 'Tu as divisé par 4, comme pour un périmètre : l\'aire d\'un carré est le carré de son côté.'), err('{{eval:n^2/200;d}}', 'Division par 2', 'Le carré du côté n\'est pas son double : quel nombre positif a ce carré ?')])],
                  ['On note $x$ le côté, en mètres : $x^2={{eval:n^2/100;d}}$, avec $x>0$.', 'L\'équation a deux solutions opposées ; seule la positive convient : $x={{eval:n/10;d}}$.'], 'Écris l\'aire en fonction du côté $x$ : quelle équation obtient-on ?'),
        variation('Un réservoir en forme de cube a un volume de ${{eval:n^3/1000;d}}$ m³.\n\nSon arête mesure $?$ m.', [var('n', '2..9|12')],
                  [deci('{{eval:n/10;d}}', [err('{{eval:n^3/3000}}', 'Division par 3', 'Le cube de l\'arête n\'est pas son triple : quel nombre a ce cube ?'), err('{{eval:n/100;d}}', 'Virgule mal placée', 'Vérifie : multiplie trois fois ta réponse par elle-même.')])],
                  ['On note $x$ l\'arête, en mètres : $x^3={{eval:n^3/1000;d}}$.', 'La seule solution est $x={{eval:n/10;d}}$.'], 'Écris le volume en fonction de l\'arête $x$ : quelle équation obtient-on ?'),
        variation('Une pierre lâchée du haut d\'une falaise tombe de $5t^2$ mètres en $t$ secondes. La falaise mesure ${{eval:5*n^2}}$ m de haut.\n\nLa chute dure $?$ s.', [var('n', '2..8')],
                  [deci('{{n}}', [err('{{eval:n^2}}', 'Racine carrée oubliée', 'Tu as trouvé le carré de la durée : il reste à trouver la durée.'), err('\\sqrt{ {{eval:5*n^2}} }', 'Division par 5 oubliée', 'Commence par diviser les deux membres par 5.')])],
                  ['On cherche $t\\geqslant 0$ tel que $5t^2={{eval:5*n^2}}$, c\'est-à-dire $t^2={{eval:n^2}}$.', 'Une durée est positive : $t={{n}}$.'], 'Quelle équation vérifie $t$ quand la pierre touche le sol ? Isole $t^2$.')],
       [{'n': 13}, {'n': 4}, {'n': 3}], noeud=MODEL, delay=90)
POSI = 'Dans ce problème, le nombre cherché ne peut pas être négatif.'


def borne(enonce, variables, juste, erreurs, etapes, hint, cond=None):
    return variation(enonce + '\n\n$S=?$', variables, [ensd(juste, erreurs)], etapes, hint, cond)


SQ = 'Le carré d\'un nombre n\'est pas son double : quel nombre positif a ce carré ?'
modele('O23b-probleme-inequation-carre', T23 + '2', 'Une inéquation avec un carré.', '2-495',
       [borne('Sur route sèche, une voiture qui roule à $v$ km/h ($v\\geqslant 0$) freine sur environ $\\dfrac{v^2}{200}$ mètres. On veut qu\'elle freine sur ${{eval:(10*n)^2/200}}$ m au plus.\n\nDonne l\'ensemble $S$ des vitesses possibles, en km/h.', [var('n', '4|6|8|10|12')], '[0;{{eval:10*n}}]',
              [err('[-{{eval:10*n}};{{eval:10*n}}]', 'Vitesses négatives', POSI), err('[0;{{eval:(10*n)^2}}]', 'Racine carrée oubliée', 'Tu as trouvé une borne pour le carré de la vitesse : il reste à revenir à la vitesse.'), err('[{{eval:10*n}};+\\infty[', 'Mauvais côté', '« Au plus » : la distance ne doit pas dépasser cette valeur.')],
              ['On résout $\\dfrac{v^2}{200}\\leqslant {{eval:(10*n)^2/200}}$, c\'est-à-dire $v^2\\leqslant {{eval:(10*n)^2}}$, avec $v\\geqslant 0$.', '$S=[0;{{eval:10*n}}]$'], 'Traduis « au plus » par une inégalité, isole $v^2$, puis n\'oublie pas que $v\\geqslant 0$.'),
        borne('Une terrasse carrée a pour côté $x$ mètres ($x\\geqslant 0$). Son aire doit être d\'au moins ${{eval:n^2}}$ m².\n\nDonne l\'ensemble $S$ des longueurs possibles, en mètres.', [var('n', '3..12')], '[{{n}};+\\infty[',
              [err(']-\\infty;-{{n}}]\\cup[{{n}};+\\infty[', 'Longueurs négatives', POSI), err('[{{eval:n^2/2}};+\\infty[', 'Division par 2', SQ), err('[0;{{n}}]', 'Mauvais côté', '« Au moins » : l\'aire doit être plus grande que cette valeur, ou égale.')],
              ['On résout $x^2\\geqslant {{eval:n^2}}$, avec $x\\geqslant 0$.', '$S=[{{n}};+\\infty[$'], 'Traduis « au moins » par une inégalité sur $x^2$, puis n\'oublie pas que $x\\geqslant 0$.'),
        borne('Une balle lâchée d\'un balcon tombe de $5t^2$ mètres en $t$ secondes ($t\\geqslant 0$). Le balcon est à ${{eval:5*n^2/100;d}}$ m du sol.\n\nDonne l\'ensemble $S$ des instants $t$ où la balle n\'a pas encore dépassé le sol, sol compris.', [var('n', '6|8|12|14|16')], '[0;{{eval:n/10;d}}]',
              [err('[-{{eval:n/10;d}};{{eval:n/10;d}}]', 'Durées négatives', POSI), err('[0;{{eval:n^2/100;d}}]', 'Racine carrée oubliée', 'Tu as trouvé une borne pour le carré de la durée : il reste à revenir à la durée.')],
              ['On résout $5t^2\\leqslant {{eval:5*n^2/100;d}}$, c\'est-à-dire $t^2\\leqslant {{eval:n^2/100;d}}$, avec $t\\geqslant 0$.', '$S=[0;{{eval:n/10;d}}]$'], 'Écris une inéquation sur $t$, isole $t^2$, puis n\'oublie pas que $t\\geqslant 0$.')],
       [{'n': 6}, {'n': 5}, {'n': 8}], noeud=MODEL, delay=120)
DECRO = 'Quand le diviseur augmente, le quotient diminue : le sens de l\'inégalité change.'
modele('O23c-probleme-inequation-inverse', T23 + '3', 'Une inéquation avec un inverse.', '2-495',
       [borne('Un train parcourt ${{eval:v*h}}$ km à la vitesse constante $v$ km/h ($v>0$). Il doit mettre ${{h}}$ h au plus.\n\nDonne l\'ensemble $S$ des vitesses possibles, en km/h.', [var('v', '70|80|90|110|120|150'), var('h', '2..5')], '[{{v}};+\\infty[',
              [err(']0;{{v}}]', 'Sens non changé', DECRO), err('[{{eval:v*h^2}};+\\infty[', 'Multiplication', 'La vitesse est la distance divisée par la durée.')],
              ['La durée est $\\dfrac{ {{eval:v*h}} }{v}$ heures : on résout $\\dfrac{ {{eval:v*h}} }{v}\\leqslant {{h}}$, avec $v>0$.', 'On multiplie par $v$, positif, puis on divise par ${{h}}$ : $v\\geqslant {{v}}$. $S=[{{v}};+\\infty[$'], 'Écris la durée du trajet en fonction de $v$. Plus le train va vite, plus la durée est…'),
        borne('Un jardin rectangulaire a une aire de ${{eval:l*m}}$ m². Un côté mesure $x$ mètres ($x>0$). L\'autre côté ne doit pas dépasser ${{l}}$ m.\n\nDonne l\'ensemble $S$ des valeurs possibles de $x$, en mètres.', [var('l', '20|25|30|40'), var('m', '4..15')], '[{{m}};+\\infty[',
              [err(']0;{{m}}]', 'Sens non changé', DECRO), err('[{{eval:l*m-l}};+\\infty[', 'Soustraction', 'L\'aire est le produit des deux côtés.')],
              ['L\'autre côté mesure $\\dfrac{ {{eval:l*m}} }{x}$ mètres : on résout $\\dfrac{ {{eval:l*m}} }{x}\\leqslant {{l}}$, avec $x>0$.', 'On multiplie par $x$, positif, puis on divise par ${{l}}$ : $x\\geqslant {{m}}$. $S=[{{m}};+\\infty[$'], 'Écris la longueur de l\'autre côté en fonction de $x$. Plus $x$ est grand, plus l\'autre côté est…'),
        variation('La location d\'un bus coûte ${{eval:p*n-j}}$ €, partagés entre tous les passagers. Chacun ne veut pas payer plus de ${{p}}$ €.\n\nIl faut au moins $?$ passagers.', [var('p', '12|15|18|20'), var('n', '21..40'), var('j', '1..9')],
                  [case('{{n}}', [err('{{eval:n-1}}', 'Arrondi par défaut', 'Avec ce nombre de passagers, chacun paierait un peu trop : vérifie.'), err('{{eval:p*n-j-p}}', 'Soustraction', 'Le prix par personne s\'obtient par une division.')])],
                  ['Avec $x$ passagers, chacun paie $\\dfrac{ {{eval:p*n-j}} }{x}$ € : on résout $\\dfrac{ {{eval:p*n-j}} }{x}\\leqslant {{p}}$, avec $x>0$.', 'On trouve $x\\geqslant \\dfrac{ {{eval:p*n-j}} }{ {{p}} }$. Ce quotient est compris entre ${{eval:n-1}}$ et ${{n}}$ : il faut au moins ${{n}}$ passagers.'], 'Écris le prix par personne en fonction du nombre $x$ de passagers. N\'oublie pas que $x$ est un entier.')],
       [{'v': 80, 'h': 3}, {'l': 25, 'm': 8}, {'p': 15, 'n': 30, 'j': 6}], noeud=MODEL, delay=120)
