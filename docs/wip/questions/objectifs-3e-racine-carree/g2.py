"""Groupe « Fonction carré » (objectifs 6 à 10) : 7 modèles neufs.

Usage : python3 docs/wip/questions/objectifs-3e-racine-carree/g2.py scripts/questions/3e-objectifs-racine-carree-fonction
"""
import sys

from commun import COURBE, GRAPHIQUE, case, cocher, distinctes, err, ev, groupe, qcm, spec, var, variation

modele = groupe(sys.argv[1], COURBE)
P = '3-046'

# --- Objectif 6 : image d'un nombre ------------------------------------------------------------------------------
T6 = 'Calculer une image par la fonction carré : cas %d (3e)'
H6 = 'L\'image d\'un nombre par la fonction carré est ce nombre multiplié par lui-même.'
DOUBLE = 'Tu as calculé le double : le carré d\'un nombre, c\'est ce nombre multiplié par lui-même.'
NEG = 'Le produit de deux nombres négatifs est positif : un carré n\'est jamais négatif.'


def image(enonce, attendu, erreurs, variables, etapes, conditions=(), hint=H6, **options):
    return variation(enonce, variables, [case(attendu, [err(*e) for e in erreurs], **options)], etapes, hint, distinctes(*(x[7:-2].split(';')[0] for x in [attendu] + [e[0] for e in erreurs])) + list(conditions))


modele('O6a-entier-negatif', T6 % 1, 'Nombre entier négatif.', P,
       [image(q, ev('n^2'), [(ev('-n^2'), 'Erreur de signe', NEG), (ev('-2*n'), 'Double', DOUBLE), (ev('2*n'), 'Double sans le signe', DOUBLE)], [var('n', '3..12')],
              ['On multiplie $-{{n}}$ par lui-même, avec des parenthèses.', '$(-{{n}})^2=(-{{n}})\\times(-{{n}})=%s$' % ev('n^2')])
        for q in ('L\'image de $-{{n}}$ par la fonction carré est $?$.', 'On note $f$ la fonction carré.\n\n$$f(-{{n}})=?$$')],
       [{'n': 7}, {'n': 5}], delay=30)
modele('O6b-fraction-ou-decimal', T6 % 2, 'Fraction ou nombre décimal.', P,
       [image('L\'image de $\\dfrac{ {{p}} }{ {{q}} }$ par la fonction carré est $?$.', ev('p^2/q^2'), [(ev('p^2/q'), 'Numérateur seul au carré', 'Le dénominateur est aussi multiplié par lui-même.'), (ev('2*p/q'), 'Double', DOUBLE), (ev('p/q^2'), 'Dénominateur seul au carré', 'Le numérateur est aussi multiplié par lui-même.')],
              [var('p', '3..9'), var('q', '2..9')], ['On multiplie la fraction par elle-même.', '$\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^2=\\dfrac{ {{p}}\\times{{p}} }{ {{q}}\\times{{q}} }=\\dfrac{ %s }{ %s }$' % (ev('p^2'), ev('q^2'))], ['gcd(p,q) == 1'], acceptDecimal=True),
        image('L\'image de $%s$ par la fonction carré est $?$.' % ev('n/10', 'd'), ev('n^2/100', 'd'), [(ev('n^2/10', 'd'), 'Virgule mal placée', 'Dix dixièmes font une unité, mais un dixième de dixième est un centième : recompte les chiffres après la virgule.'), (ev('n/5', 'd'), 'Double', DOUBLE)],
              [var('n', '3..12')], ['On multiplie $%s$ par lui-même.' % ev('n/10', 'd'), '$%s\\times%s=%s$' % (ev('n/10', 'd'), ev('n/10', 'd'), ev('n^2/100', 'd'))], ['n != 10'])],
       [{'p': 3, 'q': 4}, {'n': 3}], delay=45)

# --- Objectif 7 : reconnaître la courbe --------------------------------------------------------------------------
H7 = 'Cherche la courbe qui passe par les points de coordonnées $(0\\,;0)$, $(1\\,;1)$, $(-1\\,;1)$ et $(2\\,;4)$ du repère.'
COULEURS = ('bleu', 'rouge', 'vert', 'orange')


def courbes(formules, messages, variables, etapes, description):
    """`formules[0]` : x² ; sa place change avec p."""
    place = lambda k: 'mod(p+%d,4)' % k  # noqa: E731
    lignes = ''.join('%s(x) = %s   %s   nom=C_%s\n' % ('fghk'[i], f, COULEURS[i], ev(place(i) + '+1')) for i, f in enumerate(formules))
    v = qcm('Voici quatre courbes dans un même repère.\n\n```courbe\nx: -4 ; 4\ny: -5 ; 9\ngrille: 1 ; 1\n%staille: moyenne\ndescription: %s\n```\n\nQuelle est la courbe de la fonction carré ?' % (lignes, description),
            ['$C_1$', '$C_2$', '$C_3$', '$C_4$'], ev(place(0)), {}, variables + [var('p', '0..3')], etapes, H7)
    v['blanks'][0]['expectedErrors'] = [err(ev(place(i + 1)), nom, m) for i, (nom, m) in enumerate(messages)]
    return v


OPP = ('Opposé du carré', 'Cette courbe passe sous l\'axe des abscisses : un carré n\'est jamais négatif.')
DROITE = ('Droite', 'C\'est une droite : elle ne représente pas la fonction carré.')
E7 = ['La courbe de la fonction carré passe par $(0\\,;0)$, $(1\\,;1)$ et $(-1\\,;1)$, et aussi par $(2\\,;4)$ et $(-2\\,;4)$ dans le repère.', 'C\'est la courbe $C_%s$' % ev('p+1')]
modele('O7a-quatre-courbes', 'Reconnaître la courbe de la fonction carré (3e)', 'Quatre courbes dans un repère.', P,
       [courbes(['x^2', '-x^2', 'x^2+{{c}}', '{{m}}*x'], [OPP, ('Courbe décalée', 'Cette courbe ne passe pas par l\'origine, alors que le carré de zéro est zéro.'), DROITE], [var('c', '2|3'), var('m', '1|2')], E7, 'Quatre tracés nommés C1 à C4 : trois paraboles et une droite.'),
        courbes(['x^2', '-x^2', '(x-({{d}}))^2', '{{m}}*x'], [OPP, ('Courbe décalée', 'Cette courbe ne passe pas par l\'origine, alors que le carré de zéro est zéro.'), DROITE], [var('d', '2|-2'), var('m', '-1|-2')], E7, 'Quatre tracés nommés C1 à C4 : trois paraboles et une droite.')],
       [[{'c': 2, 'm': 2, 'p': 0}, {'c': 3, 'm': 1, 'p': 2}], {'d': 2, 'm': -1, 'p': 1}], delay=45)

# --- Objectif 8 : point sur la courbe ----------------------------------------------------------------------------
H8 = 'Un point est sur la courbe si son ordonnée est le carré de son abscisse : fais le calcul pour chaque point.'
pt = lambda x, y: '$(%s\\,;%s)$' % (x, y)  # noqa: E731
DBL = ('Ordonnée double', 'L\'ordonnée est le double de l\'abscisse, pas son carré.')
ECH = ('Coordonnées échangées', 'C\'est l\'abscisse qui est le carré de l\'ordonnée, et non l\'inverse.')
SGN = ('Ordonnée négative', 'Un carré n\'est jamais négatif : l\'ordonnée ne peut pas être négative.')
E8 = ['Pour chaque point, on calcule le carré de l\'abscisse et on le compare à l\'ordonnée.']
modele('O8a-cocher-points', 'Cocher les points de la courbe de la fonction carré', 'Cinq points, coordonnées entières ou décimales.', P,
       [cocher('Coche les points de la courbe de la fonction carré.', [pt('-{{n}}', ev('n^2')), pt(ev('d/10', 'd'), ev('d^2/100', 'd')), pt('{{m}}', ev('2*m')), pt(ev('k^2'), '{{k}}'), pt('-{{j}}', ev('-j^2'))], [DBL, ECH, SGN],
               [var('n', '3..9'), var('d', '2..9'), var('m', '3..9'), var('k', '2..6'), var('j', '2..9')], E8 + ['$(-{{n}})^2=%s$ et $%s^2=%s$' % (ev('n^2'), ev('d/10', 'd'), ev('d^2/100', 'd'))], H8),
        cocher('Coche les points de la courbe de la fonction carré.', [pt('{{n}}', ev('n^2')), pt(ev('-d/10', 'd'), ev('d^2/100', 'd')), pt('-{{m}}', ev('2*m')), pt(ev('k^2'), '-{{k}}'), pt('{{j}}', ev('-j^2'))], [DBL, ECH, SGN],
               [var('n', '3..9'), var('d', '2..9'), var('m', '3..9'), var('k', '2..6'), var('j', '2..9')], E8 + ['${{n}}^2=%s$ et $(%s)^2=%s$' % (ev('n^2'), ev('-d/10', 'd'), ev('d^2/100', 'd'))], H8)],
       [{'n': 3, 'd': 5, 'm': 4, 'k': 3, 'j': 2}] * 2, delay=60)

# --- Objectif 9 : placer des points ------------------------------------------------------------------------------
CADRE = '```courbe\nx: -4 ; 4\ny: -4 ; 10\ngrille: 1 ; 1\n%s\ntaille: moyenne\ndescription: %s\n```'


def placer(xs):
    c = ['({{%s}} ; %s)' % (x, ev('(%s)^2' % x)) for x in ('r', 's', 't', 'u')]
    return variation('Les points $A$, $B$, $C$ et $D$ de la courbe de la fonction carré ont pour abscisses ${{r}}$, ${{s}}$, ${{t}}$ et ${{u}}$, dans cet ordre.\n\nPlace ces quatre points.\n\n'
                     + CADRE % ('placer: ' + ' ; '.join('%s=%s' % z for z in zip('ABCD', c)), 'Repère gradué de 1 en 1 sur les deux axes.'),
                     [var(n, x) for n, x in zip('rstu', xs)], [],
                     ['L\'ordonnée de chaque point est le carré de son abscisse : $A(%s)$, $B(%s)$, $C(%s)$ et $D(%s)$ par le calcul.' % tuple('{{%s}}\\,;%s' % (x, ev('(%s)^2' % x)) for x in 'rstu'),
                      CADRE % ('f(x) = x^2   bleu\npoints: ' + ', '.join('%s%s' % z for z in zip('ABCD', c)), 'Courbe de la fonction carré et les quatre points A, B, C et D.')],
                     'Calcule d\'abord le carré de chaque abscisse : c\'est l\'ordonnée du point.')


def s9(vi, xs, j):
    justes = ['%d;%d' % (x, x * x) for x in xs]
    k = xs.index(j)
    return [spec('juste', vi, justes, 'correct', dict(zip('rstu', xs))),
            spec('carré négatif', vi, justes[:k] + ['%d;%d' % (j, -j * j)] + justes[k + 1:], 'incorrect', dict(zip('rstu', xs))),
            spec('coordonnées échangées', vi, justes[:k] + ['%d;%d' % (j * j, j)] + justes[k + 1:], 'incorrect', dict(zip('rstu', xs)))]


modele('O9a-placer', 'Placer des points de la courbe de la fonction carré', 'Quatre abscisses données, images à calculer.', P,
       [placer(['-3..-2', '-1', '1', '2..3']), placer(['2..3', '-2', '0', '-1|1'])], [{'r': -3, 's': -1, 't': 1, 'u': 2}, {'r': 3, 's': -2, 't': 0, 'u': 1}], s9(0, [-3, -1, 1, 2], -1) + s9(1, [3, -2, 0, 1], -2), delay=90)

# --- Objectif 10 : résoudre graphiquement ------------------------------------------------------------------------
T10 = 'Résoudre graphiquement une équation x² = a : cas %d (3e)'
H10 = 'Cherche les points de la courbe qui ont cette ordonnée, puis lis leurs abscisses. Il peut y en avoir deux, un seul ou aucun.'
OUBLI = 'Un seul point lu : regarde aussi de l\'autre côté de l\'axe vertical.'


def graphique(a, attendu, erreurs, variables, etapes, droite=False):
    trace = 'f(x) = x^2   bleu   nom=C_f' + ('\ng(x) = %s   rouge   pointillé' % a if droite else '')
    c = case(attendu, [err(*e) for e in erreurs], answerKind='intervalles')
    return variation('Voici la courbe de la fonction carré%s.\n\n```courbe\nx: -4 ; 4\ny: -5 ; 10\ngrille: 1 ; 1\n%s\ntaille: moyenne\ndescription: Courbe de la fonction carré%s.\n```\n\nRésous graphiquement l\'équation $x^2=%s$ ci-dessous.\n\n$S=?$ (Écris $\\varnothing$ s\'il n\'y a aucune solution.)'
                     % (' et la droite d\'équation $y=%s$ en pointillé' % a if droite else '', trace, ' et droite horizontale en pointillé' if droite else '', a), variables, [c], etapes, H10)


modele('O10a-deux-solutions', T10 % 1, 'Deux solutions entières.', '3-053',
       [graphique(ev('r^2'), '\\{ -{{r}} ; {{r}} \\}', [('\\{ {{r}} \\}', 'Solution négative oubliée', OUBLI), ('\\{ %s ; %s \\}' % (ev('-r^2'), ev('r^2')), 'Ordonnée lue', 'Les solutions se lisent sur l\'axe horizontal : ce sont des abscisses.'), ('\\{ %s \\}' % ev('r^4'), 'Image au lieu des antécédents', 'Tu as calculé l\'image du nombre : ici, le nombre donné est l\'ordonnée.')],
                  [var('r', '1..3')], ['Deux points de la courbe ont pour ordonnée $%s$' % ev('r^2'), 'Leurs abscisses sont $-{{r}}$ et ${{r}}$', '$S=\\{ -{{r}} ; {{r}} \\}$'], d) for d in (False, True)],
       [{'r': 2}, {'r': 3}], noeud=GRAPHIQUE, delay=45)
modele('O10b-une-ou-aucune', T10 % 2, 'Aucune solution, ou une seule.', '3-053',
       [graphique(ev('-r^2'), '\\varnothing', [('\\{ -{{r}} ; {{r}} \\}', 'Signe ignoré', 'L\'ordonnée cherchée est négative : regarde si la courbe passe sous l\'axe horizontal.'), ('\\{ -{{r}} \\}', 'Racine négative', 'Le carré de ce nombre est positif : aucun point de la courbe n\'a une ordonnée négative.')],
                  [var('r', '1..2')], ['La courbe est au-dessus de l\'axe des abscisses : aucun point n\'a pour ordonnée $%s$' % ev('-r^2'), '$S=\\varnothing$'], d) for d in (False, True)]
       + [graphique('0', '\\{ 0 \\}', [('\\varnothing', 'Aucune solution', 'La courbe touche l\'axe horizontal : en quel point ?')], [], ['Un seul point de la courbe a pour ordonnée $0$ : l\'origine du repère.', '$S=\\{ 0 \\}$'])],
       [{'r': 2}, {'r': 1}, {}], noeud=GRAPHIQUE, delay=45)
