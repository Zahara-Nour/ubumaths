"""Groupe « Problèmes et équations » (objectifs 8 et 9) : 3 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-equations/g3.py scripts/questions/3e-objectifs-equations-problemes
"""
import sys

from commun import PREMIER, case, distinctes, ensemble, err, ev, groupe, solutions, var, variation

modele = groupe(sys.argv[1], PREMIER)
H8 = 'Appelle $x$ la longueur cherchée, écris les autres longueurs avec $x$, puis traduis la phrase par une égalité.'


def longueur(enonce, attendu, erreurs, variables, etapes, conditions=()):
    """`attendu` et `erreurs` : expressions."""
    return variation(enonce, variables, [case('{{%s}}' % attendu if attendu == 'x0' else ev(attendu, 'd'), [err(ev(e, 'd'), *m) for e, *m in erreurs])], etapes, H8,
                     distinctes(attendu, *(e[0] for e in erreurs)) + list(conditions))


modele('O8a-longueurs', 'Résoudre un problème de longueurs à l\'aide d\'une équation (3e)', 'Figures de même périmètre ; carré agrandi.', None,
       [longueur('Un carré et un triangle équilatéral ont le même périmètre. Un côté du triangle mesure ${{a}}$ centimètres de plus qu\'un côté du carré.\n\nUn côté du carré mesure $?$ centimètres.', '3*a',
                 [('a', 'Parenthèse oubliée', 'Les trois côtés du triangle sont plus longs : l\'écart compte trois fois.'), ('4*a', 'Côté du triangle', 'C\'est le côté du triangle : on demande celui du carré.'), ('12*a', 'Périmètre', 'C\'est le périmètre des deux figures : on demande un côté du carré.')],
                 [var('a', '2..9')], ['On note $x$ un côté du carré. Un côté du triangle mesure $x+{{a}}$', 'Les périmètres sont égaux : $4x=3(x+{{a}})$', '$4x=3x+%s$, donc $x=%s$' % (ev('3*a'), ev('3*a'))]),
        longueur('Un rectangle a le même périmètre qu\'un carré de côté ${{c}}$ centimètres. La longueur du rectangle mesure ${{a}}$ centimètres de plus que sa largeur.\n\nLa largeur du rectangle mesure $?$ centimètres.', 'c-a/2',
                 [('(4*c-a)/2', 'Demi-périmètre compté comme périmètre', 'Le périmètre compte deux largeurs et deux longueurs.'), ('c+a/2', 'Longueur', 'C\'est la longueur du rectangle : on demande sa largeur.'), ('c-a', 'Écart retiré au côté du carré', 'La largeur est plus petite que le côté du carré, mais la longueur est plus grande : écris l\'égalité des périmètres.')],
                 [var('a', '2|4|6|8|10'), var('c', '10..25')], ['On note $x$ la largeur. La longueur mesure $x+{{a}}$', 'Les périmètres sont égaux : $2x+2(x+{{a}})=4\\times{{c}}$', '$4x+%s=%s$, donc $4x=%s$' % (ev('2*a'), ev('4*c'), ev('4*c-2*a')), '$x=%s$' % ev('c-a/2')]),
        longueur('Quand on augmente de ${{a}}$ centimètres les côtés d\'un carré, son aire augmente de ${{d}}$ centimètres carrés.\n\nAu départ, un côté du carré mesure $?$ centimètres.', 'x0',
                 [('d/(2*a)', 'Carré de l\'augmentation oublié', 'En développant le carré de la somme, il y a trois termes : le carré de l\'augmentation compte aussi.'), ('(d-a^2)/a', 'Double produit oublié', 'En développant le carré de la somme, le terme en $x$ est un double produit.'), ('x0+a', 'Côté après agrandissement', 'C\'est le côté du grand carré : on demande celui de départ.')],
                 [var('a', '2..5'), var('x0', '3..12'), var('d', 'eval:2*a*x0+a^2')], ['On note $x$ le côté de départ. L\'aire passe de $x^2$ à $(x+{{a}})^2$', '$(x+{{a}})^2=x^2+{{d}}$', 'On développe : $x^2+%sx+%s=x^2+{{d}}$' % (ev('2*a'), ev('a^2')), '$%sx=%s$, donc $x={{x0}}$' % (ev('2*a'), ev('d-a^2'))])],
       [{'a': 5}, {'a': 6, 'c': 12}, {'a': 3, 'x0': 7}], level=2, delay=150)

# --- Objectif 9 : écarter des solutions --------------------------------------------------------------------------
T9 = 'Garder les solutions d\'une équation qui conviennent au problème : cas %d (3e)'
P = '3-017'
H9 = 'Résous l\'équation, puis demande-toi pour chaque solution si elle a un sens dans la situation.'


def garde(pas, gardee='{{p}}'):
    return lambda fausses, message: [(ensemble(fausses, gardee), 'Solution gardée à tort', message), (ensemble(fausses), 'Mauvaise solution gardée', message)]


modele('O9a-positif', T9 % 1, 'Une solution négative ou nulle à écarter : longueur, âge.', P,
       [solutions('Un rectangle a une largeur de $x$ centimètres et une longueur de $x+{{a}}$ centimètres. Son aire est égale à $%s$ centimètres carrés.\n\nOn a montré que $x$ est solution de cette équation.\n\n$$(x-{{p}})(x+{{q}})=0$$\n\nL\'ensemble des valeurs possibles de $x$ est $S=?$' % ev('p*q'),
                  [var('a', '2..9'), var('p', '3..10'), var('q', 'eval:p+a')], ensemble('{{p}}'),
                  garde(0)('-{{q}}', 'Une longueur est toujours positive : ce nombre négatif ne convient pas.') + [(ensemble('-{{p}}'), 'Erreur de signe', 'Remplace $x$ par ta valeur : un facteur doit être nul.')],
                  ['Les solutions de l\'équation sont ${{p}}$ et $-{{q}}$', '$x$ est une longueur : $-{{q}}$ ne convient pas.', 'Pour $x={{p}}$, les côtés mesurent ${{p}}$ et ${{q}}$ centimètres, et ${{p}}\\times{{q}}=%s$ : cela convient.' % ev('p*q'), '$S=%s$' % ensemble('{{p}}')], H9),
        solutions('Léa a $x$ ans et sa sœur a ${{a}}$ ans de plus. Le nombre $%s$ est le produit de leurs deux âges.\n\nOn a montré que $x$ est solution de cette équation.\n\n$$(x+{{q}})(x-{{p}})=0$$\n\nL\'ensemble des valeurs possibles de $x$ est $S=?$' % ev('p*q'),
                  [var('a', '2..9'), var('p', '5..15'), var('q', 'eval:p+a')], ensemble('{{p}}'),
                  garde(0)('-{{q}}', 'Un âge est toujours positif : ce nombre négatif ne convient pas.') + [(ensemble('-{{p}}'), 'Erreur de signe', 'Remplace $x$ par ta valeur : un facteur doit être nul.')],
                  ['Les solutions de l\'équation sont $-{{q}}$ et ${{p}}$', '$x$ est un âge : $-{{q}}$ ne convient pas.', 'Pour $x={{p}}$, les âges sont ${{p}}$ et ${{q}}$ ans, et ${{p}}\\times{{q}}=%s$ : cela convient.' % ev('p*q'), '$S=%s$' % ensemble('{{p}}')], H9),
        solutions('Un carré a des côtés de $x$ centimètres. Son aire, en centimètres carrés, est égale à ${{m}}$ fois son périmètre, en centimètres.\n\nL\'ensemble des valeurs possibles de $x$ est $S=?$',
                  [var('m', '2..9'), var('p', 'eval:4*m')], ensemble('{{p}}'),
                  garde(0)('0', 'Un carré dont les côtés mesurent zéro centimètre n\'existe pas.') + [(ensemble('{{m}}'), 'Périmètre mal écrit', 'Le périmètre d\'un carré est égal à quatre fois la longueur d\'un côté.')],
                  ['L\'aire est $x^2$ et le périmètre est $4x$, donc $x^2={{p}}x$', '$x^2-{{p}}x=0$, donc $x(x-{{p}})=0$', 'Les solutions de l\'équation sont $0$ et ${{p}}$', 'Un côté ne mesure pas $0$ centimètre : on garde seulement ${{p}}$', '$S=%s$' % ensemble('{{p}}')], H9)],
       [{'a': 4, 'p': 6}, {'a': 3, 'p': 12}, {'m': 3}], level=2, delay=90)

ENTIER = 'On compte des objets ou des personnes : ce nombre doit être entier.'
VIDE = '\n\nL\'ensemble des valeurs possibles de $x$ est $S=?$ (Écris $\\varnothing$ s\'il n\'y en a aucune.)'


def tables(entier):
    x = '(n-c)/(a+b)'
    vs = [var('a', '4..6'), var('b', '7|8|10'), var('c', '2..9')] + ([var('k', '3..9'), var('n', 'eval:(a+b)*k+c')] if entier else [var('n', '60..150')])
    erreurs = ([(ensemble(), 'Solution écartée à tort', 'Cette solution est un nombre entier positif : elle convient.'), (ensemble(ev('n-c')), 'Division oubliée', 'Il reste à diviser par le nombre de places des deux sortes de tables.')]
               if entier else [(ensemble(ev(x)), 'Solution non entière gardée', ENTIER), (ensemble(ev('floor(%s)' % x)), 'Solution arrondie', 'Un nombre arrondi n\'est plus solution de l\'équation.'), (ensemble(ev('floor(%s)+1' % x)), 'Solution arrondie', 'Un nombre arrondi n\'est plus solution de l\'équation.')])
    return solutions('Une salle a $x$ tables de ${{a}}$ places, autant de tables de ${{b}}$ places, et ${{c}}$ places sur des bancs. Il y a ${{n}}$ places en tout.' + VIDE, vs, ensemble(ev(x)) if entier else ensemble(), erreurs,
                     ['On traduit la situation : ${{a}}x+{{b}}x+{{c}}={{n}}$', '$%sx=%s$, donc $x=%s$' % (ev('a+b'), ev('n-c'), ev(x)),
                      '$x$ est un nombre de tables : cette solution est entière et positive, elle convient.' if entier else '$x$ est un nombre de tables : il doit être entier, et cette solution ne l\'est pas.', '$S=%s$' % (ensemble(ev(x)) if entier else ensemble())],
                     H9, [] if entier else ['mod(n-c,a+b) != 0'])


modele('O9b-entier', T9 % 2, 'Une solution non entière à écarter : nombre de personnes ou d\'objets.', P,
       [tables(False), tables(True),
        solutions('Un groupe compte $x$ élèves. Un calcul a montré que $x$ est solution de cette équation.\n\n$$(x-{{p}})(2x-{{r}})=0$$' + VIDE, [var('p', '12..30'), var('m', '8..30'), var('r', 'eval:2*m+1')], ensemble('{{p}}'),
                  [(ensemble('{{p}}', ev('r/2')), 'Solution non entière gardée', ENTIER), (ensemble(ev('r/2')), 'Mauvaise solution gardée', ENTIER), (ensemble('{{p}}', '{{r}}'), 'Division oubliée', 'Dans le second facteur, il reste à diviser par le nombre qui multiplie $x$')],
                  ['Les solutions de l\'équation sont ${{p}}$ et $%s$' % ev('r/2'), '$x$ est un nombre d\'élèves : il doit être entier, donc $%s$ ne convient pas.' % ev('r/2'), '$S=%s$' % ensemble('{{p}}')], H9, ['r != p'])],
       [{'a': 4, 'b': 8, 'c': 5, 'n': 100}, {'a': 4, 'b': 8, 'c': 5, 'k': 6}, {'p': 24, 'm': 17}], level=2, delay=120)
