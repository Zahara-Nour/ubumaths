"""Groupe « Équation x² = a » (objectifs 1, 3, 4) : 5 modèles neufs. Les objectifs 2 et 5 reprennent des modèles de 2de.

Usage : python3 docs/wip/questions/objectifs-3e-racine-carree/g1.py scripts/questions/3e-objectifs-racine-carree-equation
"""
import sys

from commun import EQ, arrondi, autre_dixieme, dixieme, echange, ev, geste, groupe, positions, qcm, var, variation

DOSSIER = sys.argv[1]
modele = groupe(DOSSIER, EQ)
P = '3-008'

# --- Objectif 1 : nombre de solutions ----------------------------------------------------------------------------
H1 = 'Combien de nombres ont ce carré ? Regarde le signe du nombre de droite.'
AUCUNE, UNE, DEUX = 'aucune solution', 'une seule solution', 'deux solutions'
E1 = ['Nombre de droite positif : deux nombres opposés ont ce carré, donc deux solutions.', 'Nombre de droite égal à $0$ : seul $0$ a pour carré $0$, donc une seule solution.',
      'Nombre de droite négatif : un carré n\'est jamais négatif, donc aucune solution.']
NC = '2|3|5|6|7|10|11|13'


def associer(lignes, variables, conditions=None):
    return geste('Associe chaque équation à son nombre de solutions.', 'associer', ['%s -> %s' % (('$x^2=%s$' % f) if f else '', n) for f, n in lignes], variables, E1, H1, conditions, 'geste: étiquettes\n')


modele('O1a-associer', 'Associer une équation x² = a à son nombre de solutions', 'Quatre équations, a positif, nul ou négatif.', P,
       [associer([('{{a}}', DEUX), ('0', UNE), (ev('-n^2'), AUCUNE), ('\\dfrac{ 1 }{ %s }' % ev('q^2'), DEUX)], [var('a', NC), var('n', '2..9'), var('q', '2..6')]),
        associer([(ev('n^2'), DEUX), ('-{{a}}', AUCUNE), ('0', UNE), (ev('-q/10', 'd'), AUCUNE)], [var('a', NC), var('n', '2..9'), var('q', '1..9')]),
        associer([(ev('n^2'), DEUX), (ev('-n^2'), AUCUNE), ('{{a}}', DEUX), ('-{{a}}', AUCUNE), ('', UNE)], [var('a', NC), var('n', '2..9')])],
       [{'a': 7, 'n': 3, 'q': 2}, {'a': 7, 'n': 3, 'q': 4}, {'a': 7, 'n': 3}], delay=60)
positions(DOSSIER, 'O1a-associer', [{'a': 7, 'n': 3, 'q': 2}, {'a': 7, 'n': 3, 'q': 4}, {'a': 7, 'n': 3}], [('deux étiquettes échangées', echange(0, 1))])

# --- Objectif 3 : valeurs approchées -----------------------------------------------------------------------------
R = 'sqrt(a)'
MOITIE = 'Tu as divisé par deux : cherche le nombre qui, multiplié par lui-même, donne le nombre de droite.'
VRAI = dixieme(R)


def solutions(enonce):
    negative, positive = arrondi(R), arrondi(R)
    negative['expectedAnswer'] = ev('-round(10*sqrt(a))/10', 'd')
    negative['expectedErrors'] = [{'answer': VRAI, 'label': 'Solution négative oubliée', 'message': 'La plus petite solution est négative : deux nombres opposés ont le même carré.'},
                                  {'answer': ev('-a/2', 'd'), 'label': 'Moitié', 'message': MOITIE},
                                  {'answer': ev('-(2*floor(10*sqrt(a))+1-round(10*sqrt(a)))/10', 'd'), 'label': 'Mauvais arrondi', 'message': 'Pour arrondir au dixième, regarde le chiffre des centièmes.'}]
    positive['expectedErrors'].insert(0, {'answer': ev('a/2', 'd'), 'label': 'Moitié', 'message': MOITIE})
    return variation(enonce, [var('a', '5..99')], [negative, positive],
                     ['Les solutions exactes sont $-\\sqrt{ {{a}} }$ et $\\sqrt{ {{a}} }$.', 'La calculatrice affiche $\\sqrt{ {{a}} }\\approx%s$' % ev('floor(1000*sqrt(a))/1000', 'd'),
                      'Arrondies au dixième, les solutions sont $-%s$ et $%s$' % (VRAI, VRAI)],
                     'Écris d\'abord les deux solutions exactes, avec une racine carrée, puis prends la calculatrice.', ['floor(sqrt(a))^2 != a', 'mod(round(10*sqrt(a)),10) != 0'])


modele('O3a-arrondir', 'Donner une valeur approchée des solutions de x² = a', 'Deux solutions arrondies au dixième, calculatrice permise.', P,
       [solutions('$$x^2={{a}}$$\n\nArrondies au dixième, les solutions sont $?$ et $?$ (la plus petite d\'abord).')], [[{'a': 7}, {'a': 12}]], delay=60)

# --- Objectif 4 : première étape ---------------------------------------------------------------------------------
T4 = 'Choisir la première étape pour résoudre une équation avec x² : cas %d'
ETAPES = ['Ajouter un même nombre aux deux membres', 'Soustraire un même nombre aux deux membres', 'Diviser les deux membres par un même nombre', 'Chercher les nombres qui ont ce carré']
H4 = 'Regarde si $x^2$ est déjà seul. Sinon, quelle opération faut-il défaire ?'
SEUL = ('Racine trop tôt', 'Avant de chercher $x$, il faut que $x^2$ soit seul dans un membre.')


def etape(equation, juste, erreurs, variables, etapes):
    return qcm('Quelle est la première étape pour résoudre cette équation ?\n\n$$%s$$' % equation, ETAPES, juste, erreurs, variables, etapes, H4)


modele('O4a-terme-en-plus', T4 % 1, 'Un nombre ajouté ou soustrait à x².', P,
       [etape('x^2-{{b}}={{c}}', 0, {1: ('Sens inverse', 'Pour défaire une soustraction, on ajoute.'), 2: ('Division', 'Rien ne multiplie $x^2$ : il n\'y a pas à diviser.'), 3: SEUL}, [var('b', '2..20'), var('c', '2..30')],
              ['${{b}}$ est soustrait à $x^2$ : on ajoute ${{b}}$ aux deux membres.', 'On obtient $x^2=%s$' % ev('b+c')]),
        etape('x^2+{{b}}={{c}}', 1, {0: ('Sens inverse', 'Pour défaire une addition, on soustrait.'), 2: ('Division', 'Rien ne multiplie $x^2$ : il n\'y a pas à diviser.'), 3: SEUL}, [var('b', '2..20'), var('c', '21..50')],
              ['${{b}}$ est ajouté à $x^2$ : on soustrait ${{b}}$ aux deux membres.', 'On obtient $x^2=%s$' % ev('c-b')])],
       [{'b': 5, 'c': 11}, {'b': 5, 'c': 21}], delay=30)
MULT = 'Le nombre devant $x^2$ multiplie : on ne l\'enlève pas par une addition ou une soustraction.'
modele('O4b-coefficient', T4 % 2, 'Un nombre multiplie x².', P,
       [etape(f, 2, {0: ('Addition', MULT), 1: ('Soustraction', MULT), 3: SEUL}, [var('k', '2..9'), var('m', '2..12')],
              ['$x^2$ est multiplié par ${{k}}$ : on divise les deux membres par ${{k}}$', 'On obtient $x^2={{m}}$']) for f in ('{{k}}x^2=%s' % ev('k*m'), '%s={{k}}x^2' % ev('k*m'))],
       [{'k': 3, 'm': 4}] * 2, delay=30)
DEJA = '$x^2$ est déjà seul : il n\'y a rien à défaire.'
modele('O4c-deja-isole', T4 % 3, 'x² est déjà seul.', P,
       [etape(f, 3, {0: ('Addition', DEJA), 1: ('Soustraction', DEJA), 2: ('Division', 'Le petit $2$ est un exposant : $x^2$ n\'est pas le double de $x$')}, v, ['$x^2$ est déjà seul.', e])
        for f, v, e in (('x^2=%s' % ev('n^2'), [var('n', '2..12')], 'Les nombres qui ont ce carré sont $-{{n}}$ et ${{n}}$'),
                        ('{{a}}=x^2', [var('a', NC)], 'Les nombres qui ont ce carré sont $-\\sqrt{ {{a}} }$ et $\\sqrt{ {{a}} }$'))],
       [{'n': 4}, {'a': 7}], delay=30)
