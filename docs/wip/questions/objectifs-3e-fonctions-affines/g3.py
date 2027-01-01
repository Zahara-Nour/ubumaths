"""Groupe « Lire une droite » : O9a, O10a, O11a, O12a à O12c.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-affines/g3.py scripts/questions/3e-objectifs-fonctions-affines-lecture
"""
import sys

from affines import *  # noqa: F403

modele = groupe(sys.argv[1], COEF)
LA = 'La droite ci-dessous représente une fonction affine $f$.'

# --- O9a, O10a : graduations autres que 1 ---------------------------------------------------------------------------------
CARREAUX = 'Carreaux comptés', 'Tu as compté les carreaux : regarde combien vaut un carreau sur %s.'


def ordonnee(x, y, grille, pas, a, b):
    """Droite de pente `a`, d'ordonnée à l'origine `b` ; `pas` : valeur d'un carreau sur l'axe vertical."""
    return variation(LA + '\n\n' + droite(f'({{{{eval:{a};d}}}})', f'{{{{eval:{b}}}}}', x, y, grille) + '\n\nL\'ordonnée à l\'origine de $f$ est $b=?$.', [var('u', '-4..4!0'), var('j', '1|2|-2')],
                     [nombre(f'{{{{eval:{b}}}}}', [err('{{u}}', CARREAUX[0], CARREAUX[1] % 'l\'axe des ordonnées'), err(f'{{{{eval:-({b})/({a})}}}}', 'Mauvais axe', 'Tu as lu le point où la droite coupe l\'axe des abscisses : regarde l\'axe des ordonnées.'),
                                                 err(f'{{{{eval:-({b})}}}}', 'Signe', 'Vérifie le signe : le point est-il au-dessus ou en dessous de $0$ ?')])],
                     ['L\'ordonnée à l\'origine se lit là où la droite coupe l\'axe des ordonnées.', f'Un carreau vaut ${pas}$ sur cet axe : la droite le coupe en $B(0\\,;{{{{eval:{b}}}}})$.',
                      droite(f'({{{{eval:{a};d}}}})', f'{{{{eval:{b}}}}}', x, y, grille, f'B(0 ; {{{{eval:{b}}}}})', 'Droite représentant f et son point B sur l\'axe des ordonnées.'), f'Donc $b={{{{eval:{b}}}}}$.'],
                     'Repère le point de la droite qui est sur l\'axe des ordonnées, puis lis bien la graduation.', differents(b, 'u', f'-({b})/({a})', f'-({b})'))


modele('O9a-lire-b-graduations', 'Lire l\'ordonnée à l\'origine : graduations différentes de 1', 'Axe gradué de 5 en 5 ou de 10 en 10.', '3-045',
       [ordonnee('-6 ; 6', '-30 ; 30', '1 ; 5', 5, '5*j', '5*u'), ordonnee('-6 ; 6', '-60 ; 60', '1 ; 10', 10, '10*j', '10*u')], [{'u': 3, 'j': -2}, {'u': -2, 'j': 2}], delay=45)


def pente(x, y, grille, px, py, a, conditions, decimal=False):
    """Un carreau vaut `px` en abscisse et `py` en ordonnée ; la droite monte de `j` carreaux par carreau."""
    b = f'{py}*u'
    ligne = (f'({{{{eval:{a};d}}}})', f'{{{{eval:{b}}}}}', x, y, grille)
    return variation(LA + '\n\n' + droite(*ligne) + '\n\nLe coefficient directeur de $f$ est $a=?$.', [var('j', '1..3;±'), var('u', '-2..2')],
                     [nombre(f'{{{{eval:{a}}}}}', [err('{{j}}', CARREAUX[0], CARREAUX[1] % 'chaque axe'), err(f'{{{{eval:-({a})}}}}', 'Signe', 'Vérifie le signe : il est positif si la droite monte, négatif si elle descend.')]
                             + ([err(f'{{{{eval:{py}*j}}}}', 'Abscisse oubliée', f'Tu as lu le déplacement vertical : il reste à le diviser par ${px}$, le déplacement horizontal.')] if px > 1 and py > 1 else []), decimal)],
                     [f'On part de $A(0\\,;{{{{eval:{b}}}}})$ et on avance d\'un carreau, soit ${px}$ en abscisse.', droite(*ligne, f'A(0 ; {{{{eval:{b}}}}}), B({px} ; {{{{eval:{b}+{py}*j}}}})', 'Droite représentant f et deux de ses points, A et B.'),
                      f'On arrive en $B({px}\\,;{{{{eval:{b}+{py}*j}}}})$ et on {{{{if:j>0|monte|descend}}}} de ${{{{eval:abs({py}*j)}}}}$ sur l\'axe des ordonnées.', f'Donc $a=\\dfrac{{ {{{{eval:{py}*j}}}} }}{{ {px} }}={{{{eval:{a}}}}}$.' if px > 1 else f'Donc $a={{{{eval:{a}}}}}$.'],
                     'Choisis deux points de la droite sur le quadrillage. Lis le déplacement vertical et le déplacement horizontal sur les graduations.', conditions)


modele('O10a-lire-a-graduations', 'Lire le coefficient directeur : graduations différentes de 1', 'Compter les carreaux ne suffit pas.', '3-067',
       [pente('-6 ; 6', '-60 ; 60', '1 ; 10', 1, 10, '10*j', None), pente('-12 ; 12', '-6 ; 6', '2 ; 1', 2, 1, 'j/2', ['j != 2', 'j != -2'], True), pente('-30 ; 30', '-60 ; 60', '5 ; 10', 5, 10, '2*j', None)],
       [{'j': 2, 'u': 1}, {'j': 3, 'u': -1}, {'j': -1, 'u': 2}], delay=60)

# --- O11a : expression, coefficient entier -----------------------------------------------------------------------------------
H11 = 'Lis d\'abord l\'ordonnée du point situé sur l\'axe des ordonnées. Ensuite, avance de $1$ : de combien montes-tu ou descends-tu ?'


def lire(a, ax, oppose, echange, domaine):
    return variation(LA + '\n\n' + droite(f'({a})', '{{b}}') + '\n\n$f(x)=?$', ([var('a', domaine)] if domaine else []) + [var('b', '2..4;±')],
                     [expression(ax + '{{b;+}}', [err(oppose + '{{b;+}}', 'Signe', 'Vérifie le signe du coefficient directeur : la droite monte-t-elle ou descend-elle ?'), err('{{b}}x' + echange, 'Nombres échangés', 'Tu as échangé les deux nombres : celui qui est lu sur l\'axe des ordonnées ne multiplie pas $x$.')])],
                     ['La droite coupe l\'axe des ordonnées en $A(0\\,;{{b}})$ donc l\'ordonnée à l\'origine est ${{b}}$.', droite(f'({a})', '{{b}}', points='A(0 ; {{b}}), B(1 ; {{eval:(%s)+b}})' % a.strip('{}'), description='Droite représentant f et deux de ses points, A et B.'),
                      'Quand on avance de $1$, on {{if:%s>0|monte|descend}} de ${{eval:abs(%s)}}$ donc le coefficient directeur est $%s$.' % (a.strip('{}'), a.strip('{}'), a), 'Donc $f(x)=%s{{b;+}}$.' % ax], H11, ['a != b', 'a != -b', 'abs(a+b) <= 6'] if domaine else None)


modele('O11a-expression-entier', 'Trouver l\'expression d\'une fonction affine à partir de sa droite : coefficient entier', 'Lire les deux nombres, puis écrire f(x).', '3-067',
       [lire('{{a}}', '{{a}}x', '{{eval:-a}}x', '{{a;+}}', '2..3;±'), lire('1', 'x', '-x', '+1', None), lire('-1', '-x', 'x', '-1', None)], [{'a': -2, 'b': 3}, {'b': -3}, {'b': 2}],
       [spec('autre ordre', 0, '3-2x', 'correct', {'a': -2, 'b': 3})], delay=75)

# --- O12 : choisir la droite --------------------------------------------------------------------------------------------------
TEINTES = ['bleu', 'rouge', 'vert', 'orange']


def si(valeurs):
    """Texte qui dépend de la place de la bonne droite, p de 0 à 3."""
    return ''.join('{{if:p==%d|%s|}}' % (i, v) for i, v in enumerate(valeurs))


def quatre(droites):
    """`droites` : la bonne, puis trois pièges ; la bonne s'appelle d_(p+1), les pièges suivent."""
    lignes = []
    for r, (nom, (a, b)) in enumerate(zip('fghk', droites)):
        places = [(p + r) % 4 for p in range(4)]
        lignes.append(f'{nom}(x) = {a}*x+({b})   {si([TEINTES[q] for q in places])}   nom={si(["d_%d" % (q + 1) for q in places])}')
    return courbe('-6 ; 6', '-6 ; 6', '\n'.join(lignes), 'Quatre droites d1, d2, d3 et d4 dans un même repère.')


NOMS = choix(['$d_%d$' % i for i in range(1, 5)], melanger=False)


def bonne(messages):
    return case('{{p}}', [err('{{eval:mod(p+%d,4)}}' % r, *m) for r, m in enumerate(messages, 1)])


MSIGNE = 'Signe du coefficient directeur', 'Le signe du coefficient directeur dit si la droite monte ou descend : regarde de nouveau.'
MB = 'Signe de l\'ordonnée à l\'origine', 'Cette droite a la bonne pente, mais regarde où elle coupe l\'axe des ordonnées.'
MECH = 'Nombres échangés', 'Tu as échangé les deux nombres : celui qui est sans $x$ se lit sur l\'axe des ordonnées.'
MREN = 'Fraction renversée', 'Le dénominateur dit de combien avancer, le numérateur de combien monter ou descendre.'
ENTIER = quatre([('({{a}})', '{{b}}'), ('({{eval:-a}})', '{{b}}'), ('({{a}})', '{{eval:-b}}'), ('({{b}})', '{{a}}')])
V12 = [var('a', '2..3;±'), var('b', '2..4;±'), var('p', '0..3')]
C12 = ['a != b', 'a != -b', 'abs(a+b) <= 6']
FIN12 = 'La droite qui représente $f$ est :\n\n' + NOMS
E12 = ['$f(0)={{b}}$ donc la droite passe par le point $(0\\,;{{b}})$, sur l\'axe des ordonnées.', '$f(1)={{a}}\\times1{{b;+}}={{eval:a+b}}$ donc elle passe aussi par le point $(1\\,;{{eval:a+b}})$.', 'C\'est la droite $d_{{eval:p+1}}$.']
J12 = [[{'a': 2, 'b': -3, 'p': 0}, {'a': -3, 'b': 2, 'p': 2}]]
modele('O12a-choisir-droite-guide', 'Retrouver la droite d\'une fonction affine, étape par étape', 'Calculer deux images, puis choisir.', '3-067',
       [variation(DEFA % '{{a}}x{{b;+}}' + '\n\n$f(0)=?$ et $f(1)=?$.\n\n' + ENTIER + '\n\n' + FIN12, V12,
                  [nombre('{{b}}', [err('{{a}}', 'Coefficient directeur', 'Quand $x$ vaut $0$, le produit vaut $0$ : il reste le nombre sans $x$.'), err('{{eval:a+b}}', 'Image de 1', 'Tu as calculé l\'image de $1$ : ici, remplace $x$ par $0$.')]),
                   nombre('{{eval:a+b}}', [err('{{a}}', 'Nombre ajouté oublié', 'Ton produit est juste ; il reste à compter ${{b}}$.'), err('{{eval:a-b}}', 'Signe', 'Regarde le signe écrit devant le nombre sans $x$.')]), bonne([MSIGNE, MB, MECH])], E12,
                  'Chaque image donne un point de la droite : $0$ et son image, puis $1$ et son image.', C12)], J12, delay=90)
modele('O12b-choisir-droite-entier', 'Retrouver la droite d\'une fonction affine parmi quatre : cas 1', 'Coefficient directeur entier.', '3-067',
       [variation(DEFA % '{{a}}x{{b;+}}' + '\n\n' + ENTIER + '\n\n' + FIN12, V12, [bonne([MSIGNE, MB, MECH])], E12, 'Où la droite coupe-t-elle l\'axe des ordonnées ? Monte-t-elle ou descend-elle, et de combien quand on avance de $1$ ?', C12)], J12, delay=60)


def fraction12(s):
    autre = '' if s else '-'
    lignes = quatre([('(%s{{k}}/{{q}})' % s, '{{b}}'), ('(%s{{k}}/{{q}})' % autre, '{{b}}'), ('(%s{{k}}/{{q}})' % s, '{{eval:-b}}'), ('(%s{{q}}/{{k}})' % s, '{{b}}')])
    return variation(DEFA % (s + '\\dfrac{ {{k}} }{ {{q}} }x{{b;+}}') + '\n\n' + lignes + '\n\n' + FIN12, [var('k', '1..3'), var('q', '2..3'), var('b', '1..3;±'), var('p', '0..3')], [bonne([MSIGNE, MB, MREN])],
                     ['$f(0)={{b}}$ donc la droite passe par le point $(0\\,;{{b}})$, sur l\'axe des ordonnées.', '$f({{q}})={{eval:%sk}}{{b;+}}={{eval:%sk+b}}$ donc elle passe aussi par le point $({{q}}\\,;{{eval:%sk+b}})$.' % (s, s, s), 'C\'est la droite $d_{{eval:p+1}}$.'],
                     'Calcule l\'image de $0$, puis celle de ${{q}}$, qui est un nombre entier : tu obtiens deux points de la droite.', ['gcd(k,q) == 1'])


modele('O12c-choisir-droite-fraction', 'Retrouver la droite d\'une fonction affine parmi quatre : cas 2', 'Coefficient directeur en fraction.', '3-067',
       [fraction12(''), fraction12('-')], [{'k': 2, 'q': 3, 'b': 1, 'p': 1}, {'k': 1, 'q': 2, 'b': -2, 'p': 3}], delay=75)
