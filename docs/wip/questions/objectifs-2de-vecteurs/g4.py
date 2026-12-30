"""Écrit les 9 modèles neufs du groupe « Longueurs et milieux » (objectifs 16 à 20).

Usage : python3 docs/wip/questions/objectifs-2de-vecteurs/g4.py scripts/questions/2de-objectifs-vecteurs-longueurs
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], NORME, N)
SIGNES = [var('sx', '1|-1'), var('sy', '1|-1')]

# --- Objectifs 16 et 17 : longueurs -------------------------------------------------------------------------
# Chaque genre : variables (x et y positifs, puis u = ±x et w = ±y), réponse, fin de la correction, conditions, valeurs.
UW = [var('u', 'eval:sx*x'), var('w', 'eval:sy*y'), var('c', 'eval:x^2+y^2')]
SANSCARRE = ['mod(c,4) != 0', 'mod(c,9) != 0', 'mod(c,25) != 0', 'mod(c,49) != 0']
GENRES = {
    'triplet': ([var('m', '1..3'), var('t', '0|1'), var('x', 'eval:(3+t)*m'), var('y', 'eval:(4-t)*m'), var('r', 'eval:5*m')], '{{r}}', '={{r}}', [], {'m': 2, 't': 1}),
    'treize': ([var('t', '0|1'), var('x', 'eval:5+7*t'), var('y', 'eval:12-7*t'), var('r', '13')], '{{r}}', '={{r}}', [], {'t': 0, 'r': 13}),
    'racine': ([var('x', '1..7'), var('y', '1..7')], '\\sqrt{ {{c}} }', '', SANSCARRE, {'x': 2, 'y': 5}),
    'simplifier': ([var('k', '2..5'), var('p', '1..3'), var('q', '1..3'), var('x', 'eval:k*p'), var('y', 'eval:k*q'), var('m', 'eval:p^2+q^2')], '{{k}}\\sqrt{ {{m}} }',
                   '=\\sqrt{ {{eval:k^2}}\\times{{m}} }={{k}}\\sqrt{ {{m}} }', ['mod(m,4) != 0', 'mod(m,9) != 0'], {'k': 3, 'p': 1, 'q': 2}),
}
ERR = [err('{{eval:x+y}}', 'Coordonnées ajoutées', 'On ajoute les carrés, pas les nombres eux-mêmes ; puis on prend la racine carrée.'),
       err('{{c}}', 'Racine oubliée', 'Tu as calculé le carré de la longueur : il reste à prendre la racine carrée.'),
       err('\\sqrt{ {{eval:x+y}} }', 'Carrés oubliés', 'Élève au carré avant d\'ajouter.')]
FORME = '(valeur exacte, sous la forme la plus simple)'


def racine(nom, fin, genre):
    debut = f'${nom}=\\sqrt{{ {{{{u;()}}}}^2+{{{{w;()}}}}^2 }}=\\sqrt{{ {{{{c}}}} }}'
    return [debut + '$.', f'On simplifie : ${nom}{fin}$.'] if genre == 'simplifier' else [debut + fin + '$.']


def norme(genre):
    variables, rep, fin, conditions, _ = GENRES[genre]
    return variation(ORTHO + f'le vecteur $\\vec{{u}}{col("{{u}}", "{{w}}")}$.\n\nCalcule la norme de $\\vec{{u}}$ {FORME}.\n\n$$\\|\\vec{{u}}\\|=?$$',
                     SIGNES + variables + UW, [case(rep, ERR)], racine('\\|\\vec{u}\\|', fin, genre),
                     'La norme est la racine carrée de la somme des carrés des coordonnées.' + (' Pense à simplifier la racine.' if genre == 'simplifier' else ''), conditions)


def distance(genre):
    variables, rep, fin, conditions, _ = GENRES[genre]
    return variation(ORTHO + f'les points ${point("A", "{{ax}}", "{{ay}}")}$ et ${point("B", E("ax+u"), E("ay+w"))}$.\n\nCalcule la distance $AB$ {FORME}.\n\n$$AB=?$$',
                     SIGNES + variables + UW + [var('ax', '-6..6'), var('ay', '-6..6')], [case(rep, ERR)],
                     [f'On a ${v("AB")}{col("{{u}}", "{{w}}")}$.'] + racine('AB', fin, genre),
                     'Calcule l\'écart des abscisses et celui des ordonnées, puis la racine carrée de la somme de leurs carrés.' + (' Pense à simplifier la racine.' if genre == 'simplifier' else ''),
                     conditions + ['abs(ax+u) <= 9', 'abs(ay+w) <= 9', 'ax != 0', 'ay != 0', 'ax < 0 || ay < 0'])


SG = {'sx': -1, 'sy': 1}
VN = lambda g: {**SG, **GENRES[g][4]}
# Une norme égale à une coordonnée : l'autre est nulle
NULLE = [variation(ORTHO + f'le vecteur $\\vec{{u}}{col(a, b)}$.\n\nCalcule la norme de $\\vec{{u}}$ {FORME}.\n\n$$\\|\\vec{{u}}\\|=?$$', [var('n', '2..9')],
                   [case('{{n}}', [err('-{{n}}', 'Signe', 'Une norme est une longueur : elle n\'est jamais négative.'), err('{{eval:n^2}}', 'Racine oubliée', 'Tu as calculé le carré de la longueur : il reste à prendre la racine carrée.')])],
                   ['$\\|\\vec{u}\\|=\\sqrt{ (-{{n}})^2+0^2 }=\\sqrt{ {{eval:n^2}} }={{n}}$'], 'Une norme est une longueur : que vaut la racine carrée d\'un carré ?') for a, b in [('0', '-{{n}}')]]
RS, SI = 'Résultat entier, ou racine qui ne se simplifie pas.', 'Racine à simplifier.'
modele('O16a-norme', 'Calculer la norme d\'un vecteur : cas 1', RS, '2-293', [norme('triplet'), norme('treize'), norme('racine')] + NULLE, [VN('triplet'), VN('treize'), VN('racine'), {'n': 4}], delay=60)
modele('O16b-norme-racine-a-simplifier', 'Calculer la norme d\'un vecteur : cas 2', SI, '2-293', [norme('simplifier')], [[VN('simplifier'), {**VN('simplifier'), 'k': 4, 'p': 1, 'q': 1}]], delay=75)
VD = lambda g: {**VN(g), 'ax': -2, 'ay': -4}
modele('O17a-distance', 'Calculer la distance entre deux points : cas 1', RS, '2-301', [distance('triplet'), distance('treize'), distance('racine')],
       [{**VD('triplet'), 'm': 1}, {**VD('treize'), 'ax': -1}, VD('racine')], noeud=DISTANCE, delay=75)
modele('O17b-distance-racine-a-simplifier', 'Calculer la distance entre deux points : cas 2', SI, '2-301', [distance('simplifier')], [[VD('simplifier'), {**VD('simplifier'), 'k': 2, 'p': 3, 'q': 1}]], noeud=DISTANCE, delay=90)

# --- Objectifs 18 et 19 : milieu ----------------------------------------------------------------------------
AX = [var(n, '1..9;±') for n in ('ax', 'ay')]
A_ = point('A', '{{ax}}', '{{ay}}')


def reponse(nom, x, y, erreurs):
    cases, conds = couple(x, y, erreurs)
    return f'$${nom}(?\\,;\\,?)$$', cases, conds


t18, c18, k18 = reponse('I', '(ax+bx)/2', '(ay+by)/2', [('(bx-ax)/2', '(by-ay)/2', 'Demi-différence', 'Le milieu a pour coordonnées la moitié de la somme, pas de la différence.'),
                                                        ('ax+bx', 'ay+by', 'Moitié oubliée', 'N\'oublie pas de diviser la somme par $2$.')])
modele('O18a-milieu', 'Calculer les coordonnées du milieu d\'un segment', None, '2-302',
       [variation(REPERE + f'les points ${A_}$ et ${point("B", "{{bx}}", "{{by}}")}$.\n\nDonne les coordonnées du milieu $I$ du segment $[AB]$.\n\n' + t18, AX + [var('bx', '1..9;±'), var('by', '1..9;±')], c18,
                  [f'$x_I=\\dfrac{{ {{{{ax}}}}+{{{{bx;()}}}} }}{{2}}={E("(ax+bx)/2")}$.', f'$y_I=\\dfrac{{ {{{{ay}}}}+{{{{by;()}}}} }}{{2}}={E("(ay+by)/2")}$.'],
                  'Le milieu : la moitié de la somme des abscisses, la moitié de la somme des ordonnées.', k18)],
       [[{'ax': -3, 'ay': 5, 'bx': 7, 'by': 2}, {'ax': 4, 'ay': -6, 'bx': -9, 'by': -2}]], noeud=DISTANCE, delay=60)
t19, c19, k19 = reponse('B', '2*ix-ax', '2*iy-ay', [('(ax+ix)/2', '(ay+iy)/2', 'Milieu de A et I', 'Ici, $I$ est déjà le milieu : on cherche l\'autre extrémité.'),
                                                    ('2*ax-ix', '2*ay-iy', 'Mauvais côté', 'Le point $I$ est entre $A$ et $B$ : pars de $I$ et refais le déplacement de $A$ à $I$.'),
                                                    ('ix-ax', 'iy-ay', 'Vecteur', 'Ce sont les coordonnées du déplacement de $A$ à $I$ : il faut le faire à partir de $I$.')])
IX = [var('ix', '-6..6'), var('iy', '-6..6')]


def autre(phrase):
    return variation(REPERE + f'les points ${A_}$ et ${point("I", "{{ix}}", "{{iy}}")}$. {phrase}\n\nCalcule les coordonnées de $B$.\n\n' + t19, AX + IX, c19,
                     [f'Au milieu, ${v("AI")}={v("IB")}$, et ${v("AI")}{col(E("ix-ax"), E("iy-ay"))}$.', f'$x_B={{{{ix}}}}+{{{{eval:ix-ax;()}}}}={E("2*ix-ax")}$.', f'$y_B={{{{iy}}}}+{{{{eval:iy-ay;()}}}}={E("2*iy-ay")}$.'],
                     'Fais un dessin : de $A$ à $I$, puis encore le même déplacement à partir de $I$.', k19)


J19 = {'ax': 2, 'ay': -3, 'ix': -1, 'iy': 4}
modele('O19a-extremite', 'Retrouver une extrémité d\'un segment quand on connaît l\'autre et le milieu', None, '2-302',
       [autre('Le point $I$ est le milieu du segment $[AB]$.'), autre('Le point $B$ est le symétrique de $A$ par rapport à $I$.')], [J19] * 2, noeud=DISTANCE, delay=75)

# --- Objectif 20 : périmètre --------------------------------------------------------------------------------
PERI = 'Grandeurs et mesures > Périmètres'
PASGRAND = '\n\n_La figure n\'est pas en vraie grandeur._\n\n'


def polygone(sommets, textes, desc):
    corps = '\n'.join(f'{n} = point({x}, {y}, etiquette="{e}")' for n, x, y, e in sommets) + f'\npolygone({", ".join(s[0] for s in sommets)})\n' + '\n'.join(f'texte({x}, {y}, "{t}")' for x, y, t in textes)
    return figure('-1 ; 12 ; -1 ; 9', corps, desc, grille=False)


UNITES = 'Unités mélangées', 'Les longueurs ne sont pas toutes dans la même unité : convertis d\'abord.'
TRIANGLE = [('A', 1, 1, 'bas-gauche'), ('B', 10, 1, 'bas-droite'), ('C', 4, 7, 'haut')]
QUADRI = [('A', 0, 1, 'bas-gauche'), ('B', 8, 0, 'bas-droite'), ('C', 10, 5, 'haut-droite'), ('D', 3, 8, 'haut-gauche')]
D1 = [var('n1', '41..79'), var('n2', '41..79'), var('n3', '41..79')]
ZERO = lambda *noms: [f'mod({n},10) != 0' for n in noms]
modele('O20a-perimetre-unites', 'Calculer le périmètre d\'un polygone : cas 1', None, '2-401',
       [variation('Calcule le périmètre du triangle ci-dessous.\n\n' + polygone(TRIANGLE, [(5.5, 0.4, E('n1/10', 'd') + ' cm'), (8.2, 4.4, '{{n2}} mm'), (1.2, 4.4, E('n3/10', 'd') + ' cm')], 'Un triangle, la longueur de chaque côté écrite le long du côté ; l\'une est en millimètres.')
                  + PASGRAND + '$P=?~\\text{cm}$', D1, [case(E('(n1+n2+n3)/10', 'd'), [err(E('n1/10+n2+n3/10', 'd'), *UNITES), err(E('n1+n2+n3'), 'Réponse en millimètres', 'Ce périmètre est en millimètres : on le demande en centimètres.')])],
                  [f'On convertit : ${{{{n2}}}}~\\text{{mm}}={E("n2/10", "d")}~\\text{{cm}}$.', f'$P={E("n1/10", "d")}+{E("n2/10", "d")}+{E("n3/10", "d")}={E("(n1+n2+n3)/10", "d")}~\\text{{cm}}$.'],
                  'Mets toutes les longueurs en centimètres, puis ajoute-les.', ZERO('n1', 'n2', 'n3')),
        variation('Calcule le périmètre du quadrilatère ci-dessous.\n\n' + polygone(QUADRI, [(4, -0.3, E('n1/10', 'd') + ' m'), (10.3, 2.3, '{{eval:10*n2}} cm'), (7.4, 7.2, E('n3/10', 'd') + ' m'), (0.2, 5, '{{eval:10*n4}} cm')], 'Un quadrilatère, la longueur de chaque côté écrite le long du côté ; deux sont en centimètres.')
                  + PASGRAND + '$P=?~\\text{m}$', D1 + [var('n4', '41..79')], [case(E('(n1+n2+n3+n4)/10', 'd'), [err(E('n1/10+10*n2+n3/10+10*n4', 'd'), *UNITES), err(E('n1/10+n2+n3/10+n4', 'd'), 'Conversion fausse', 'Un mètre vaut cent centimètres : divise par cent.')])],
                  [f'On convertit : ${{{{eval:10*n2}}}}~\\text{{cm}}={E("n2/10", "d")}~\\text{{m}}$ et ${{{{eval:10*n4}}}}~\\text{{cm}}={E("n4/10", "d")}~\\text{{m}}$.', f'$P={E("n1/10", "d")}+{E("n2/10", "d")}+{E("n3/10", "d")}+{E("n4/10", "d")}={E("(n1+n2+n3+n4)/10", "d")}~\\text{{m}}$.'],
                  'Mets toutes les longueurs en mètres, puis ajoute-les.', ZERO('n1', 'n2', 'n3', 'n4'))],
       [{'n1': 52, 'n2': 47, 'n3': 63}, {'n1': 52, 'n2': 47, 'n3': 63, 'n4': 58}], noeud=PERI, delay=90)
EQU = [('A', 1, 1, 'bas-gauche'), ('B', 9, 1, 'bas-droite'), ('C', 9, 4, 'droite'), ('D', 5, 4, 'haut-droite'), ('E', 5, 7, 'haut-droite'), ('F', 1, 7, 'haut-gauche')]
CRE = [('A', 1, 1, 'bas-gauche'), ('B', 10, 1, 'bas-droite'), ('C', 10, 7, 'haut-droite'), ('D', 7, 7, 'haut'), ('E', 7, 4, 'bas'), ('F', 4, 4, 'bas'), ('G', 4, 7, 'haut'), ('H', 1, 7, 'haut-gauche')]
MANQUE = 'Côtés oubliés', 'Il manque des côtés : trouve d\'abord les longueurs qui ne sont pas écrites.'
DROITS = 'Tous les angles de la figure sont droits. Calcule son périmètre.\n\n'
modele('O20b-perimetre-longueurs-manquantes', 'Calculer le périmètre d\'un polygone : cas 2', None, '2-401',
       [variation(DROITS + polygone(EQU, [(5, 0.4, '{{a}} cm'), (10.2, 2.5, '{{b}} cm'), (6.2, 5.7, '{{d}} cm'), (3, 7.6, '{{g}} cm')], 'Une figure en L, à angles droits ; quatre longueurs sont écrites, deux manquent.') + PASGRAND + '$P=?~\\text{cm}$',
                  [var('g', '3..8'), var('m', '2..7'), var('a', 'eval:g+m'), var('b', '2..8'), var('d', '2..8')],
                  [case(E('2*(a+b+d)'), [err(E('a+b+d+g'), *MANQUE), err(E('2*a+b+d'), 'Un côté oublié', 'Il manque encore le côté vertical de gauche : il est aussi long que les deux autres côtés verticaux ensemble.')])],
                  ['$CD={{a}}-{{g}}={{m}}$ et $AF={{b}}+{{d}}=' + E('b+d') + '$, en centimètres.', '$P={{a}}+{{b}}+{{m}}+{{d}}+{{g}}+' + E('b+d') + '=' + E('2*(a+b+d)') + '~\\text{cm}$.'],
                  'Les côtés horizontaux du haut font ensemble la longueur du bas ; de même pour les côtés verticaux.', ['g != a']),
        variation(DROITS + polygone(CRE, [(5.5, 0.4, '{{a}} cm'), (11.2, 4, '{{b}} cm'), (8.1, 5.5, '{{d}} cm')], 'Un rectangle avec un creux rectangulaire en haut, à angles droits ; la longueur, la largeur et la profondeur du creux sont écrites.') + PASGRAND + '$P=?~\\text{cm}$',
                  [var('a', '9..15'), var('b', '5..9'), var('d', '2..4')],
                  [case(E('2*(a+b+d)'), [err(E('2*(a+b)'), 'Creux oublié', 'C\'est le périmètre du rectangle : le creux ajoute ses deux côtés verticaux.'), err(E('a+b+d'), *MANQUE)])],
                  ['Les trois côtés horizontaux du haut et du creux font ensemble ${{a}}~\\text{cm}$, comme le bas.', '$P=2\\times{{a}}+2\\times{{b}}+2\\times{{d}}=' + E('2*(a+b+d)') + '~\\text{cm}$.'],
                  'Que font ensemble les côtés horizontaux $HG$, $FE$ et $DC$ ? Et combien de côtés ont la profondeur du creux ?', ['d < b'])],
       [{'g': 4, 'm': 5, 'b': 3, 'd': 6}, {'a': 10, 'b': 6, 'd': 2}], noeud=PERI, delay=120)
AIREE = 'Aire', 'Tu as calculé une aire : le périmètre est la somme des longueurs des côtés.'
P0 = [var('ax', '-5..2'), var('ay', '-5..2')]
modele('O20c-perimetre-repere', 'Calculer le périmètre d\'un polygone : cas 3', None, '2-401',
       [variation(ORTHO + f'les points ${A_}$, ${point("B", E("ax+p"), "{{ay}}")}$ et ${point("C", "{{ax}}", E("ay+q"))}$.\n\nCalcule le périmètre du triangle $ABC$.\n\n$$P=?$$', P0 + [var('m', '1|3'), var('t', '0|1'), var('p', 'eval:(3+t)*m'), var('q', 'eval:(4-t)*m')],
                  [case(E('12*m'), [err(E('7*m'), 'Côté oublié', 'Il manque le côté penché : calcule sa longueur.'), err(E('6*m^2'), *AIREE), err(E('14*m'), 'Écarts ajoutés', 'La longueur $BC$ n\'est pas la somme des deux écarts : prends la racine carrée de la somme de leurs carrés.')])],
                  [f'$AB={E("p")}$, $AC={E("q")}$ et $BC=\\sqrt{{ {E("p")}^2+{E("q")}^2 }}={E("5*m")}$.', f'$P={E("p")}+{E("q")}+{E("5*m")}={E("12*m")}$.'], 'Calcule la longueur de chacun des trois côtés, puis ajoute.', ['ax != 0', 'ay != 0']),
        variation(ORTHO + f'les points ${A_}$, ${point("B", E("ax+l"), "{{ay}}")}$, ${point("C", E("ax+l+p"), E("ay+q"))}$ et ${point("D", E("ax+p"), E("ay+q"))}$.\n\nCalcule le périmètre du parallélogramme $ABCD$.\n\n$$P=?$$',
                  P0 + [var('l', '3|4|6|7|8'), var('t', '0|1'), var('p', 'eval:3+t'), var('q', 'eval:4-t')],
                  [case(E('2*(l+5)'), [err(E('2*(l+q)'), 'Hauteur prise pour un côté', 'Le côté qui joint $A$ à $D$ est penché : calcule sa longueur avec les coordonnées de ces deux points.'), err(E('l+5'), 'Moitié', 'Un parallélogramme a quatre côtés, égaux deux à deux.'), err(E('l*q'), *AIREE)])],
                  [f'$AB={{{{l}}}}$ et $AD=\\sqrt{{ {{{{p}}}}^2+{{{{q}}}}^2 }}=5$.', f'Les côtés opposés sont égaux : $P=2\\times{{{{l}}}}+2\\times5={E("2*(l+5)")}$.'], 'Dans un parallélogramme, les côtés opposés ont la même longueur : calcule $AB$ et $AD$.',
                  ['ax != 0', 'ay != 0'] + distinctes('2*(l+5)', '2*(l+q)', 'l+5', 'l*q')),
        variation(ORTHO + f'les points ${A_}$, ${point("B", E("ax+p"), E("ay+q"))}$, ${point("C", E("ax+p+q"), E("ay+q+p"))}$ et ${point("D", E("ax+q"), E("ay+p"))}$. Le quadrilatère $ABCD$ est un losange.\n\nCalcule son périmètre {FORME}.\n\n$$P=?$$',
                  P0 + [var('p', '1..6'), var('q', '1..6'), var('c', 'eval:p^2+q^2')],
                  [case('4\\sqrt{ {{c}} }', [err('\\sqrt{ {{c}} }', 'Un seul côté', 'C\'est la longueur d\'un côté : un losange a quatre côtés de même longueur.'), err(E('4*c'), 'Racine oubliée', 'La longueur du côté est une racine carrée.'), err(E('4*(p+q)'), 'Écarts ajoutés', 'La longueur d\'un côté n\'est pas la somme des deux écarts : prends la racine carrée de la somme de leurs carrés.')])],
                  ['$AB=\\sqrt{ {{p}}^2+{{q}}^2 }=\\sqrt{ {{c}} }$.', 'Les quatre côtés d\'un losange ont la même longueur : $P=4\\sqrt{ {{c}} }$.'], 'Les quatre côtés d\'un losange ont la même longueur : calcule $AB$.',
                  ['p != q', 'ax != 0', 'ay != 0'] + SANSCARRE)],
       [{'ax': -2, 'ay': 1, 'm': 1, 't': 0}, {'ax': -2, 'ay': 1, 'l': 7, 't': 0}, {'ax': -2, 'ay': 1, 'p': 2, 'q': 5}], noeud=PERI, delay=150)
