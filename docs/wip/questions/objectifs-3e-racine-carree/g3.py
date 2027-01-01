"""Groupe « Problèmes avec la racine carrée » (objectifs 11 à 15) : 10 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-racine-carree/g3.py scripts/questions/3e-objectifs-racine-carree-problemes
"""
import sys

from commun import PROBLEME, arrondi, case, dixieme, distinctes, err, ev, groupe, qcm, var, variation, vrai_dixieme

modele = groupe(sys.argv[1], PROBLEME)
P = '3-009'
RACINE = 'Tu as trouvé le carré de la longueur : il reste à prendre la racine carrée.'
LIBRE = ['mod(a,4) != 0', 'mod(a,9) != 0', 'mod(a,25) != 0', 'mod(a,49) != 0']
CARRE = 'L\'aire d\'un carré de côté $c$ est $c^2$ : cherche le nombre positif qui a ce carré.'

# --- Objectif 11 : choisir le calcul -----------------------------------------------------------------------------
T11 = 'Choisir le calcul qui donne une longueur : cas %d'
H11A = 'Écris la formule de l\'aire avec la longueur cherchée, puis isole cette longueur.'
CM2 = '~\\unit{cm^2}$'
M2 = '~\\unit{m^2}$'


def calculer(enonce, options, erreurs, variables, etapes, hint, conditions=None):
    return qcm(enonce, options, 0, {i + 1: e for i, e in enumerate(erreurs)}, variables, etapes, hint, conditions, melanger=True)


modele('O11a-aire', T11 % 1, 'À partir de l\'aire d\'un carré ou d\'un disque.', P,
       [calculer('Une nappe carrée a une aire de ${{a}}%s.\n\nQuel calcul donne la longueur de son côté, en mètres ?' % M2, ['$\\sqrt{ {{a}} }$', '${{a}}\\div4$', '${{a}}\\div2$', '${{a}}^2$'],
                 [('Aire divisée par 4', 'Diviser par quatre donne le côté à partir du périmètre, pas de l\'aire.'), ('Aire divisée par 2', 'Le carré d\'un nombre n\'est pas son double.'), ('Aire au carré', 'L\'aire est déjà le carré du côté : il faut revenir en arrière.')],
                 [var('a', '2|3|5|6|7|8|10')], ['L\'aire d\'un carré de côté $c$ est $c^2$, donc $c^2={{a}}$', 'Le côté est le nombre positif qui a ce carré : $c=\\sqrt{ {{a}} }$'], H11A),
        calculer('Une piscine ronde a une surface de ${{a}}%s.\n\nQuel calcul donne son rayon, en mètres ?' % M2, ['$\\sqrt{ {{a}}\\div\\pi }$', '$\\sqrt{ {{a}} }\\div\\pi$', '${{a}}\\div\\pi$', '${{a}}\\div(2\\pi)$'],
                 [('Racine avant la division', 'La racine carrée se prend après avoir divisé par $\\pi$'), ('Racine oubliée', 'Ce calcul donne le carré du rayon : il manque la racine carrée.'), ('Formule du périmètre', 'Cette formule est celle du périmètre, pas de l\'aire.')],
                 [var('a', '10..60')], ['L\'aire d\'un disque de rayon $r$ est $\\pi r^2$, donc $r^2={{a}}\\div\\pi$', 'Le rayon est la racine carrée de ce nombre : $r=\\sqrt{ {{a}}\\div\\pi }$'], H11A)],
       [{'a': 7}, {'a': 30}], delay=45)
H11B = 'Fais un dessin et repère l\'hypoténuse. Écris ensuite l\'égalité de Pythagore.'
modele('O11b-triangle-rectangle', T11 % 2, 'Dans un triangle rectangle.', P,
       [calculer('Un écran rectangulaire mesure ${{a}}$ centimètres de large et ${{b}}$ centimètres de haut.\n\nQuel calcul donne la longueur de sa diagonale, en centimètres ?', ['$\\sqrt{ {{a}}^2+{{b}}^2 }$', '$\\sqrt{ {{a}}^2-{{b}}^2 }$', '${{a}}+{{b}}$', '${{a}}^2+{{b}}^2$'],
                 [('Soustraction', 'La diagonale est l\'hypoténuse : son carré est la somme des deux autres carrés.'), ('Longueurs ajoutées', 'Ce sont les carrés des longueurs qui s\'ajoutent, pas les longueurs.'), ('Racine oubliée', RACINE)],
                 [var('a', '40..90'), var('b', '20..39')], ['La diagonale est l\'hypoténuse d\'un triangle rectangle de côtés ${{a}}$ et ${{b}}$', 'Son carré est ${{a}}^2+{{b}}^2$, donc elle mesure $\\sqrt{ {{a}}^2+{{b}}^2 }$'], H11B),
        calculer('Un câble tendu de ${{l}}$ mètres relie le haut d\'un mât vertical à un piquet planté dans le sol, à ${{d}}$ mètres du pied du mât.\n\nQuel calcul donne la hauteur du mât, en mètres ?', ['$\\sqrt{ {{l}}^2-{{d}}^2 }$', '$\\sqrt{ {{l}}^2+{{d}}^2 }$', '${{l}}-{{d}}$', '${{l}}^2-{{d}}^2$'],
                 [('Addition', 'Le câble est l\'hypoténuse : pour un autre côté, on soustrait les carrés.'), ('Longueurs soustraites', 'Ce sont les carrés des longueurs qui se soustraient, pas les longueurs.'), ('Racine oubliée', RACINE)],
                 [var('l', '8..20'), var('d', '3..7')], ['Le câble est l\'hypoténuse. On note $h$ la hauteur.', '${{l}}^2=h^2+{{d}}^2$, donc $h^2={{l}}^2-{{d}}^2$', '$h=\\sqrt{ {{l}}^2-{{d}}^2 }$'], H11B)],
       [{'a': 60, 'b': 34}, {'l': 12, 'd': 5}], delay=45)

# --- Objectif 12 : côté d'un carré, rayon d'un disque ------------------------------------------------------------
T12 = 'Calculer une longueur à partir d\'une aire : cas %d (3e)'
QUATRE = ('Aire divisée par 4', 'Diviser par quatre donne le côté à partir du périmètre, pas de l\'aire.')
DEUX = ('Aire divisée par 2', 'Le carré d\'un nombre n\'est pas son double.')


def cote(enonce, attendu, aire, variables, etape, conditions, plus=()):
    f = 'd' if '/' in aire else ''
    return variation(enonce, variables, [case(attendu, [err('{{eval:(%s)/4;d}}' % aire, *QUATRE), err('{{eval:(%s)/2;d}}' % aire, *DEUX)] + [err(*e) for e in plus])],
                     ['L\'aire d\'un carré de côté $c$ est $c^2$, donc $c^2=%s$' % ev(aire, f), etape], CARRE, conditions)


modele('O12a-cote-d-un-carre', T12 % 1, 'Côté d\'un carré, valeur exacte.', P,
       [cote('Un jardin carré a une aire de $%s%s.\n\nSon côté mesure exactement $?$ mètres.' % (ev('n^2'), M2), '{{n}}', 'n^2', [var('n', '5..15')], '$c$ est positif et ${{n}}^2=%s$, donc $c={{n}}$' % ev('n^2'), []),
        cote('Un jardin carré a une aire de ${{a}}%s.\n\nSon côté mesure exactement $?$ mètres.' % M2, '\\sqrt{ {{a}} }', 'a', [var('a', '10..99')], '${{a}}$ n\'est pas le carré d\'un entier : la valeur exacte est $c=\\sqrt{ {{a}} }$', LIBRE,
             [(dixieme('sqrt(a)'), 'Valeur arrondie', 'C\'est une valeur arrondie : la valeur exacte garde la racine carrée.')]),
        cote('Une vitre carrée a une aire de $%s%s.\n\nSon côté mesure exactement $?$ mètres.' % (ev('n^2/100', 'd'), M2), ev('n/10', 'd'), 'n^2/100', [var('n', '6|7|8|9|11|12')], '$c$ est positif et $%s^2=%s$, donc $c=%s$' % (ev('n/10', 'd'), ev('n^2/100', 'd'), ev('n/10', 'd')), [])],
       [{'n': 9}, {'a': 30}, {'n': 7}], delay=45)
R = 'sqrt(a/\\pi)'


def rayon(objet, unite2, unite):
    return variation('%s a une aire de ${{a}}~\\unit{%s}$.\n\nArrondi au dixième, son rayon est $?$ %s.' % (objet, unite2, unite), [var('a', '20..300')],
                     [arrondi(R, [(dixieme('sqrt(a)'), 'π oublié', 'Tu as pris la racine carrée de l\'aire sans diviser par $\\pi$'), (dixieme('a/\\pi'), 'Racine oubliée', 'Tu as trouvé le carré du rayon : il reste à prendre la racine carrée.'), (dixieme('sqrt(a)/\\pi'), 'Racine avant la division', 'La racine carrée se prend après avoir divisé par $\\pi$')])],
                     ['L\'aire d\'un disque de rayon $r$ est $\\pi r^2$, donc $r^2={{a}}\\div\\pi$', '$r=\\sqrt{ {{a}}\\div\\pi }\\approx%s$' % dixieme(R)], 'L\'aire d\'un disque de rayon $r$ est $\\pi r^2$ : isole d\'abord $r^2$.', vrai_dixieme(R))


modele('O12b-rayon-d-un-disque', T12 % 2, 'Rayon d\'un disque, arrondi au dixième.', P,
       [rayon('Un disque', 'cm^2', 'centimètres'), rayon('Une place ronde', 'm^2', 'mètres')], [{'a': 60}, {'a': 210}], delay=60)

# --- Objectif 13 : triangle rectangle ----------------------------------------------------------------------------
T13 = 'Calculer une longueur dans une situation avec un triangle rectangle : cas %d'
S, M = 'sqrt(a^2+b^2)', 'sqrt(l^2-d^2)'


def hypotenuse(enonce, va, vb, qui):
    return variation(enonce, [var('a', va), var('b', vb)],
                     [arrondi(S, [(ev('a+b'), 'Longueurs ajoutées', 'Ce sont les carrés des longueurs qui s\'ajoutent, pas les longueurs.'), (ev('a^2+b^2'), 'Racine oubliée', RACINE), (dixieme('sqrt(a^2-b^2)'), 'Soustraction', 'On cherche l\'hypoténuse : son carré est la somme des deux autres carrés.')])],
                     ['%s est l\'hypoténuse d\'un triangle rectangle de côtés ${{a}}$ et ${{b}}$' % qui, 'Son carré est ${{a}}^2+{{b}}^2=%s$' % ev('a^2+b^2'), '$\\sqrt{ %s }\\approx%s$' % (ev('a^2+b^2'), dixieme(S))],
                     H11B, vrai_dixieme(S) + ['a > b'])


modele('O13a-hypotenuse', T13 % 1, 'L\'hypoténuse, arrondie au dixième.', P,
       [hypotenuse('Un randonneur marche ${{a}}$ kilomètres vers le nord, puis ${{b}}$ kilomètres vers l\'est.\n\nÀ vol d\'oiseau, il est à $?$ kilomètres de son point de départ (arrondis au dixième).', '5..12', '2..8', 'Le trajet à vol d\'oiseau'),
        hypotenuse('Un écran rectangulaire mesure ${{a}}$ centimètres de large et ${{b}}$ centimètres de haut.\n\nSa diagonale mesure $?$ centimètres (arrondis au dixième).', '40..90', '20..39', 'La diagonale')],
       [{'a': 7, 'b': 4}, {'a': 60, 'b': 30}], delay=90)


def autre_cote(enonce, vl, vd, hyp):
    return variation(enonce, [var('l', vl), var('d', vd)],
                     [arrondi(M, [(ev('l-d'), 'Longueurs soustraites', 'Ce sont les carrés des longueurs qui se soustraient, pas les longueurs.'), (ev('l^2-d^2'), 'Racine oubliée', RACINE), (dixieme('sqrt(l^2+d^2)'), 'Addition', 'On cherche un côté de l\'angle droit : on soustrait les carrés.')])],
                     ['%s est l\'hypoténuse. On note $h$ la hauteur.' % hyp, '${{l}}^2=h^2+{{d}}^2$', '$h^2={{l}}^2-{{d}}^2=%s$' % ev('l^2-d^2'), '$h=\\sqrt{ %s }\\approx%s$' % (ev('l^2-d^2'), dixieme(M))],
                     H11B, vrai_dixieme(M) + ['2*d < l + d/2'])


modele('O13b-cote-de-l-angle-droit', T13 % 2, 'Un côté de l\'angle droit, arrondi au dixième.', P,
       [autre_cote('Un câble tendu de ${{l}}$ mètres relie le haut d\'un mât vertical à un piquet planté dans le sol, à ${{d}}$ mètres du pied du mât.\n\nLe mât mesure $?$ mètres (arrondis au dixième).', '8..20', '3..9', 'Le câble'),
        autre_cote('Un cerf-volant est au bout d\'un fil tendu de ${{l}}$ mètres, accroché au sol. Il vole juste au-dessus d\'un arbuste planté à ${{d}}$ mètres du bout du fil.\n\nLe cerf-volant est à $?$ mètres du sol (arrondis au dixième).', '25..60', '10..30', 'Le fil')],
       [{'l': 12, 'd': 5}, {'l': 40, 'd': 15}], delay=90)

# --- Objectif 14 : formule qui contient un carré -----------------------------------------------------------------
T14 = 'Trouver une grandeur avec une formule qui contient un carré : cas %d'
H14 = 'Remplace dans la formule la grandeur connue par sa valeur, puis isole le carré avant de prendre la racine carrée.'


def coefficient(enonce, k, lettre, v):
    return variation(enonce, [var('n', v)], [case('{{n}}', [err(ev('n^2'), 'Racine oubliée', 'Tu as trouvé le carré de la grandeur : il reste à prendre la racine carrée.'), err('\\sqrt{ %s }' % ev('%d*n^2' % k), 'Division oubliée', 'Il faut diviser par $%d$ avant de prendre la racine carrée.' % k), err('{{eval:n^2/2;d}}', 'Moitié', 'Le carré d\'un nombre n\'est pas son double : prends la racine carrée.')])],
                     ['$%d%s^2=%s$, donc $%s^2=%s$' % (k, lettre, ev('%d*n^2' % k), lettre, ev('n^2')), '$%s$ est positif, donc $%s=\\sqrt{ %s }={{n}}$' % (lettre, lettre, ev('n^2'))], H14)


modele('O14a-coefficient', T14 % 1, 'Un nombre multiplie le carré.', P,
       [coefficient('Un objet qu\'on lâche tombe de $d$ mètres en $t$ secondes, avec $d=5t^2$ (formule approchée).\n\nPour tomber de $%s$ mètres, il met $?$ secondes.' % ev('5*n^2'), 5, 't', '3..9'),
        coefficient('L\'aire totale $A$ d\'un cube d\'arête $c$ est donnée par la formule $A=6c^2$ ci-contre.\n\nUn cube a une aire totale de $%s%s. Son arête mesure $?$ centimètres.'.replace(' ci-contre', '').replace('$.\n\nUn', '$ (six faces carrées).\n\nUn') % (ev('6*n^2'), CM2), 6, 'c', '3..12')],
       [{'n': 4}, {'n': 5}], delay=60)


def quotient(k, route, vitesses):
    return variation('Sur route %s, une voiture qui roule à $v$ km/h freine sur $d$ mètres, avec $d=\\dfrac{v^2}{%d}$ (formule approchée).\n\nElle a freiné sur $%s$ mètres. Elle roulait à $?$ kilomètres par heure.' % (route, k, ev('v^2/%d' % k, 'd')), [var('v', vitesses)],
                     [case('{{v}}', [err(ev('v^2'), 'Racine oubliée', 'Tu as trouvé le carré de la vitesse : il reste à prendre la racine carrée.'), err(ev('v^2/2'), 'Moitié', 'Le carré d\'un nombre n\'est pas son double : prends la racine carrée.'), err('\\sqrt{ %s }' % ev('v^2/%d' % k), 'Multiplication oubliée', 'Il faut multiplier par $%d$ avant de prendre la racine carrée.' % k)])],
                     ['$\\dfrac{v^2}{%d}=%s$, donc $v^2=%d\\times%s=%s$' % (k, ev('v^2/%d' % k, 'd'), k, ev('v^2/%d' % k, 'd'), ev('v^2')), '$v$ est positive, donc $v=\\sqrt{ %s }={{v}}$' % ev('v^2')], H14)


modele('O14b-quotient', T14 % 2, 'Le carré est divisé par un nombre.', P,
       [quotient(200, 'sèche', '40|60|80|100|120'), quotient(100, 'mouillée', '30|40|50|60|70|80|90|110')], [{'v': 80}, {'v': 50}], delay=60, options={'constraints': {'spaces': 'off'}})

# --- Objectif 15 : plusieurs étapes ------------------------------------------------------------------------------
T15 = 'Résoudre un problème en plusieurs étapes avec une racine carrée : cas %d'
modele('O15a-racine-puis-calcul', T15 % 1, 'La racine carrée, puis un autre calcul.', P,
       [variation('Un enclos carré a une aire de $%s%s. On l\'entoure d\'une clôture.\n\nIl faut $?$ mètres de clôture.' % (ev('n^2'), M2), [var('n', '5..15')],
                  [case(ev('4*n'), [err('{{n}}', 'Côté au lieu du périmètre', 'Tu as trouvé la longueur d\'un côté : la clôture fait tout le tour.'), err(ev('4*n^2'), 'Aire multipliée par 4', 'Le périmètre se calcule avec le côté, pas avec l\'aire.'), err(ev('n^2'), 'Aire recopiée', 'C\'est l\'aire : on cherche la longueur du tour.')])],
                  ['Le côté mesure $\\sqrt{ %s }={{n}}$ mètres.' % ev('n^2'), 'Le tour mesure $4\\times{{n}}=%s$ mètres.' % ev('4*n')], 'Trouve d\'abord la longueur d\'un côté. De quoi as-tu besoin ensuite ?'),
        variation('Une mosaïque carrée est faite de $%s$ petits carreaux carrés de ${{c}}$ centimètres de côté, sans espace entre eux.\n\nLe côté de la mosaïque mesure $?$ centimètres.' % ev('n^2'), [var('n', '6..15'), var('c', '2..5')],
                  [case(ev('n*c'), [err('{{n}}', 'Nombre de carreaux', 'Tu as trouvé le nombre de carreaux sur un côté : il reste à calculer la longueur.'), err(ev('n^2*c'), 'Racine oubliée', 'Cherche d\'abord combien de carreaux il y a sur un seul côté.'), err(ev('n^2*c^2'), 'Aire', 'C\'est l\'aire de la mosaïque : on cherche la longueur de son côté.')])],
                  ['Sur un côté, il y a $\\sqrt{ %s }={{n}}$ carreaux.' % ev('n^2'), 'Le côté mesure ${{n}}\\times{{c}}=%s$ centimètres.' % ev('n*c')], 'Combien y a-t-il de carreaux sur un seul côté de la mosaïque ?')],
       [{'n': 9}, {'n': 12, 'c': 3}], delay=60)
T = 'sqrt(k*c^2)'
modele('O15b-calcul-puis-racine', T15 % 2, 'Un calcul d\'aire, puis la racine carrée.', P,
       [variation('On échange un terrain rectangulaire de $%s$ mètres sur ${{m}}$ mètres contre un terrain carré de même aire.\n\nLe côté du terrain carré mesure $?$ mètres.' % ev('m*k^2'), [var('m', '5..12'), var('k', '2..4')],
                  [case(ev('m*k'), [err(ev('m^2*k^2'), 'Aire au lieu du côté', 'Tu as trouvé l\'aire : il reste à chercher le côté du carré.'), err('{{eval:m*(k^2+1)/2;d}}', 'Moyenne des côtés', 'Un carré de même périmètre n\'a pas la même aire : calcule d\'abord l\'aire du rectangle.'), err('{{eval:m^2*k^2/4;d}}', 'Aire divisée par 4', 'Diviser par quatre donne le côté à partir du périmètre, pas de l\'aire.')])],
                  ['L\'aire du rectangle est $%s\\times{{m}}=%s$ mètres carrés.' % (ev('m*k^2'), ev('m^2*k^2')), 'Le côté du carré mesure $\\sqrt{ %s }=%s$ mètres.' % (ev('m^2*k^2'), ev('m*k'))], 'Quelle grandeur est la même pour les deux terrains ? Calcule-la d\'abord.'),
        variation('Un potager carré a un côté de ${{c}}$ mètres. On veut un autre potager carré, d\'aire ${{k}}$ fois plus grande.\n\nArrondi au dixième, son côté mesurera $?$ mètres.', [var('c', '4..12'), var('k', '2|3|5')],
                  [arrondi(T, [(ev('k*c'), 'Côté multiplié', 'Si on multiplie le côté, l\'aire est multipliée par le carré de ce nombre.'), (ev('k*c^2'), 'Aire au lieu du côté', 'Tu as trouvé la nouvelle aire : il reste à chercher le côté du carré.'), (dixieme('sqrt(k*c)'), 'Aire du départ oubliée', 'L\'aire du premier potager est le carré de son côté.')])],
                  ['La nouvelle aire est ${{k}}\\times{{c}}^2=%s$ mètres carrés.' % ev('k*c^2'), 'Le côté mesure $\\sqrt{ %s }\\approx%s$ mètres.' % (ev('k*c^2'), dixieme(T))], 'Calcule d\'abord l\'aire du premier potager, puis celle du second.', vrai_dixieme(T))],
       [{'m': 8, 'k': 2}, {'c': 7, 'k': 3}], delay=90)
