"""Écrit les 13 modèles neufs du groupe « Images et antécédents » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-2de-fonctions/g1.py scripts/questions/2de-objectifs-fonctions-images
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], IMAGES, N)

# --- Objectif 1 : traduire f(a) = b ------------------------------------------------------------------------
E1 = [case('{{a}}', [err('{{b}}', 'Image et antécédent échangés', 'Entre les parenthèses, on écrit l\'antécédent, pas l\'image.')]),
      case('{{b}}', [err('{{a}}', 'Image et antécédent échangés', 'Après le signe égal, on écrit l\'image, pas l\'antécédent.')])]
V1 = [var('a', '-9..9'), var('b', '-9..9')]
modele('O1a-ecrire-egalite', 'Écrire une égalité f(a) = b à partir d\'une phrase', 'Avec « image » et « antécédent ».', None,
       [variation(phrase + '\n\n$f(?)=?$', V1, E1, [etape, 'Donc $f({{a}})={{b}}$.'], 'Quel est le nombre de départ ? Quel est le résultat ?', distinctes('a', 'b'))
        for phrase, etape in [('${{a}}$ est un antécédent de ${{b}}$ par la fonction $f$.', 'L\'antécédent est ${{a}}$, l\'image est ${{b}}$.'),
                              ('L\'image de ${{a}}$ par la fonction $f$ est ${{b}}$.', 'L\'image est ${{b}}$ : c\'est le résultat.'),
                              ('${{b}}$ a pour antécédent ${{a}}$ par la fonction $f$.', 'L\'antécédent est ${{a}}$, l\'image est ${{b}}$.'),
                              ('Par la fonction $f$, ${{a}}$ a pour image ${{b}}$.', 'L\'image est ${{b}}$ : c\'est le résultat.')]],
       [{'a': -2, 'b': 5}] * 4, delay=30)

# --- Objectif 2 : lire une image ---------------------------------------------------------------------------
H2 = 'Pars de l\'abscisse ${{n}}$, rejoins la courbe, puis lis l\'ordonnée du point.'
S2 = ['Le point de la courbe d\'abscisse ${{n}}$ a pour ordonnée ${{y;d}}$ : $f({{n}})={{y;d}}$.']
SIGNE = err('{{eval:-y;d}}', 'Signe perdu', 'Le point est-il au-dessus ou en dessous de l\'axe des abscisses ? Vérifie le signe.')
ABSC = err('{{n}}', 'Abscisse recopiée', 'Tu as donné l\'abscisse du point : l\'image est son ordonnée.')


def image(dessin, variables, autres, conditions=None, attendu=case):
    return variation(LA + '.\n\n' + dessin + '\n\n$f({{n}})=?$', variables, [attendu('{{y;d}}', [ABSC, SIGNE] + autres)], S2, H2,
                     distinctes('y', 'n', '-y') + (conditions or []))


VOISIN = err('{{z}}', 'Point voisin', 'Tu as lu un point voisin : pars bien de l\'abscisse ${{n}}$.')
modele('O2a-lire-image', 'Lire une image sur une courbe : cas 1', 'Axes gradués de 1 en 1.', '2-491',
       [image(courbe('{{eval:h-3}} ; {{eval:h+3}}', '-6 ; 6', 'f(x) = {{k}}+({{c}})*(x-({{h}}))^2 sur [{{eval:h-2}} ; {{eval:h+2}}]   bleu   nom=C_f', 'Courbe d\'une fonction f, en forme de parabole.'),
              [var('h', '-2..2'), var('k', '-2..2'), var('c', '1|-1'), var('u', '-2..1'), var('n', 'eval:h+u'), var('y', 'eval:k+c*u*u'), var('z', 'eval:k+c*(u+1)*(u+1)')],
              [VOISIN], ['z != y', 'z != n', 'z != -y']),
        image(courbe('{{eval:h-3}} ; {{eval:h+3}}', '{{eval:k-5}} ; {{eval:k+5}}', 'f(x) = {{k}}+({{c}})*((x-({{h}}))^3-3*(x-({{h}}))) sur [{{eval:h-2}} ; {{eval:h+2}}]   bleu   nom=C_f', 'Courbe d\'une fonction f qui change deux fois de sens.'),
              [var('h', '-1..1'), var('k', '-2..2'), var('c', '1|-1'), var('u', '-2..1'), var('n', 'eval:h+u'), var('y', 'eval:k+c*(u*u*u-3*u)'), var('z', 'eval:k+c*((u+1)*(u+1)*(u+1)-3*(u+1))')],
              [VOISIN], ['z != y', 'z != n', 'z != -y'])],
       [{'h': 1, 'k': 1, 'c': -1, 'u': -2}, {'h': 0, 'k': 1, 'c': 1, 'u': -2}], delay=30)
CAR = 'Regarde les nombres écrits sur l\'axe des ordonnées : un carreau ne vaut pas $1$.'
modele('O2b-lire-image-graduation', 'Lire une image sur une courbe : cas 2', 'Axes gradués de 2 en 2, puis de 0,5 en 0,5.', '2-491',
       [image(courbe('{{eval:h-3}} ; {{eval:h+3}}', '-12 ; 12', 'f(x) = 2*({{k}}+({{c}})*(x-({{h}}))^2) sur [{{eval:h-2}} ; {{eval:h+2}}]   bleu   nom=C_f', 'Courbe d\'une fonction f, en forme de parabole ; axe des ordonnées gradué de 2 en 2.', '1 ; 2'),
              [var('h', '-2..2'), var('k', '-2..2'), var('c', '1|-1'), var('u', '-2..2'), var('n', 'eval:h+u'), var('w', 'eval:k+c*u*u'), var('y', 'eval:2*w')],
              [err('{{w}}', 'Carreaux comptés', CAR)], ['w != 0', 'w != n']),
        image(courbe('{{eval:h-3}} ; {{eval:h+3}}', '-3 ; 3', 'f(x) = 0.5*({{k}}+({{c}})*(x-({{h}}))^2) sur [{{eval:h-2}} ; {{eval:h+2}}]   bleu   nom=C_f', 'Courbe d\'une fonction f, en forme de parabole ; axe des ordonnées gradué de 0,5 en 0,5.', '1 ; 0.5'),
              [var('h', '-2..2'), var('k', '-2..2'), var('c', '1|-1'), var('u', '-2..2'), var('n', 'eval:h+u'), var('w', 'eval:k+c*u*u'), var('y', 'eval:w/2')],
              [err('{{w}}', 'Carreaux comptés', CAR)], ['w != 0', 'w != n'], deci)],
       [{'h': 1, 'k': 1, 'c': -1, 'u': -2}, {'h': 1, 'k': 1, 'c': -1, 'u': -2}], delay=40)

# --- Objectif 3 : lire des antécédents ----------------------------------------------------------------------
H3 = 'Trace dans ta tête la droite horizontale à la hauteur ${{k}}$ : quels points de la courbe rencontre-t-elle ?'
ANT = 'L\'ensemble des antécédents de ${{k}}$ par $f$ est $?$. (Écris $\\varnothing$ s\'il n\'y en a aucun.)'
RES = 'Résous graphiquement l\'équation $f(x)={{k}}$.\n\n$S=?$'
KREC = err('\\{ {{k}} \\}', 'k recopié', '${{k}}$ est une ordonnée : ce qu\'on cherche, ce sont des abscisses.')
DROITE_K = 'f(x) = %s   bleu   nom=C_f\ng(x) = {{k}}   rouge   pointillé'


def anteced(fenetre, formule, sur, points, attendu, erreurs, variables, etape, fin, conditions=None):
    corps = f'{formule} sur {sur}'
    dessin = courbe(*fenetre, f'f(x) = {corps}   bleu   nom=C_f', 'Courbe d\'une fonction f.')
    corrige = courbe(*fenetre, DROITE_K % corps + (f'\npoints: {points}' if points else ''), 'Courbe de f et droite horizontale d\'ordonnée {{k}}.')
    return variation(LA + '.\n\n' + dessin + '\n\n' + fin, variables, [ens(attendu, erreurs)], [etape, corrige], H3, conditions)


def familles(fin):
    deux = anteced(('{{eval:p-2}} ; {{eval:q+2}}', '{{eval:min(-1,k-7)}} ; {{eval:max(1,k+7)}}'), '{{k}}+({{c}})*(x-({{p}}))*(x-({{q}}))', '[{{eval:p-1}} ; {{eval:q+1}}]', 'A({{p}} ; {{k}}), B({{q}} ; {{k}})',
                   ensemble('{{p}}', '{{q}}'), [err('\\{ {{p}} \\}', 'Un seul trouvé', 'La courbe passe plusieurs fois à cette hauteur : il en manque.'), KREC],
                   [var('p', '-4..0'), var('d', '2..4'), var('q', 'eval:p+d'), var('c', '1|-1'), var('k', '-3..3')], 'Deux points de la courbe ont pour ordonnée ${{k}}$ ; leurs abscisses sont ${{p}}$ et ${{q}}$.', fin, ['k != p'])
    trois = anteced(('{{eval:p-1}} ; {{eval:r+1}}', '{{eval:min(-1,k-5)}} ; {{eval:max(1,k+5)}}'), '{{k}}+({{c}})*(x-({{p}}))*(x-({{q}}))*(x-({{r}}))', '[{{eval:p-0.5;d}} ; {{eval:r+0.5;d}}]', 'A({{p}} ; {{k}}), B({{q}} ; {{k}}), C({{r}} ; {{k}})',
                    ensemble('{{p}}', '{{q}}', '{{r}}'), [err(ensemble('{{p}}', '{{r}}'), 'Celui du milieu oublié', 'La courbe passe trois fois à cette hauteur : il en manque un.'), KREC],
                    [var('p', '-3..-1'), var('d', '1|2'), var('g', '1|2'), var('q', 'eval:p+d'), var('r', 'eval:q+g'), var('c', '0.5|-0.5'), var('k', '-2..2')], 'Trois points de la courbe ont pour ordonnée ${{k}}$ ; leurs abscisses sont ${{p}}$, ${{q}}$ et ${{r}}$.', fin)
    F1 = ('{{eval:h-4}} ; {{eval:h+4}}', '{{eval:min(-1,k-10)}} ; {{eval:max(1,k+10)}}')
    un = anteced(F1, '{{k}}+({{c}})*(x-({{h}}))^2', '[{{eval:h-3}} ; {{eval:h+3}}]', 'A({{h}} ; {{k}})', '\\{ {{h}} \\}', [KREC, err(VIDE, 'Aucun', 'La courbe touche la hauteur ${{k}}$ en un point : il y en a un.')],
                 [var('h', '-3..3'), var('c', '1|-1'), var('k', '-3..3')], 'Un seul point de la courbe a pour ordonnée ${{k}}$ ; son abscisse est ${{h}}$.', fin, ['h != k'])
    aucun = anteced(F1, '{{eval:k+c*t}}+({{c}})*(x-({{h}}))^2', '[{{eval:h-2}} ; {{eval:h+2}}]', '', VIDE, [KREC, err('\\{ 0 \\}', '0 pour « aucun »', '« Aucun » s\'écrit $\\varnothing$ : ta réponse veut dire que $0$ convient.')],
                    [var('h', '-3..3'), var('c', '1|-1'), var('k', '-3..3!0'), var('t', '1..3')], 'Aucun point de la courbe n\'a pour ordonnée ${{k}}$.', fin)
    demi = anteced(('{{eval:h-1}} ; {{eval:h+4}}', '{{eval:min(-1,m-10)}} ; {{eval:max(1,m+10)}}'), '{{m}}+({{c}})*(x-({{h}}))^2', '[{{h}} ; {{eval:h+3}}]', 'A({{n}} ; {{k}})', '\\{ {{n}} \\}',
                   [KREC, err('\\{ {{h}} \\}', 'Extrémité de la courbe', 'Tu as pris le bout de la courbe : cherche le point d\'ordonnée ${{k}}$.')],
                   [var('h', '-3..1'), var('m', '-2..2'), var('c', '1|-1'), var('u', '1|2'), var('n', 'eval:h+u'), var('k', 'eval:m+c*u*u')], 'Un seul point de la courbe a pour ordonnée ${{k}}$ ; son abscisse est ${{n}}$.', fin, ['k != n', 'k != h'])
    return deux, trois, un, aucun, demi


J3 = [{'p': -2, 'd': 3, 'c': 1, 'k': 2}, {'p': -2, 'd': 1, 'g': 2, 'c': 0.5, 'k': 1}, {'h': 1, 'c': -1, 'k': 3}, {'h': 1, 'c': -1, 'k': 3, 't': 2}, {'h': -1, 'm': 1, 'c': 1, 'u': 2}]
DE, TR, UN, AU, DM = familles(ANT)
modele('O3a-lire-antecedents', 'Lire les antécédents d\'un nombre sur une courbe : cas 1', 'Deux ou trois antécédents.', '2-492', [DE, TR], J3[:2], delay=45)
modele('O3b-lire-antecedents', 'Lire les antécédents d\'un nombre sur une courbe : cas 2', 'Un seul antécédent, ou aucun.', '2-492', [UN, AU, DM], J3[2:], delay=45)
modele('O3c-equation-graphique', 'Équation f(x) = k : lire les solutions sur la courbe', 'De zéro à trois solutions.', '2-336', list(familles(RES)), J3, noeud=EQ, delay=45)

# --- Objectif 4 : calculer une image --------------------------------------------------------------------------
CARRE = 'Le carré d\'un nombre négatif est positif.'
H4 = 'Remplace $x$ par ${{n}}$ entre parenthèses, puis calcule le carré en premier.'
TRI = [var('a', '2..4;±'), var('b', '2..5;±'), var('c', '1..9;±'), var('n', '-4..-1')]
modele('O4a-image-second-degre', 'Calculer une image avec la formule d\'une fonction : cas 1', 'Second degré, nombre négatif.', None,
       [variation(DEFF % '{{a}}x^2{{b;+}}x{{c;+}}' + '\n\n$f({{n}})=?$', TRI,
                  [case('{{eval:a*n^2+b*n+c}}', [err('{{eval:-a*n^2+b*n+c}}', 'Carré négatif', CARRE), err('{{eval:a*n^2-b*n+c}}', 'Signe du deuxième produit', 'Vérifie le signe du produit ${{b}}\\times({{n}})$.')])],
                  ['$f({{n}})={{a}}\\times({{n}})^2{{b;+}}\\times({{n}}){{c;+}}$', '$f({{n}})={{eval:a*n^2}}{{eval:b*n;+}}{{c;+}}={{eval:a*n^2+b*n+c}}$'], H4,
                  distinctes('a*n^2+b*n', '-a*n^2+b*n', 'a*n^2-b*n'))],
       [{'a': 2, 'b': -3, 'c': 1, 'n': -2}], delay=60)
E4B = [err('{{eval:n^2+c}}', '−x² pris pour (−x)²', 'Le signe moins n\'est pas élevé au carré : calcule le carré, puis prends son opposé.'), err('{{eval:-2*n+c}}', 'Carré pris pour le double', 'Le carré d\'un nombre, c\'est ce nombre multiplié par lui-même.')]
modele('O4b-image-moins-x-carre', 'Calculer une image avec la formule d\'une fonction : cas 2', 'Avec −x².', None,
       [variation(DEFF % f + '\n\n$f({{n}})=?$', [var('c', '1..9;±'), var('n', '-5..-1')], [case('{{eval:c-n^2}}', E4B)],
                  ['$f({{n}})=%s$' % g, '$f({{n}})=%s={{eval:c-n^2}}$' % h], 'Dans $-x^2$, seul $x$ est au carré.', distinctes('-n^2', 'n^2', '-2*n'))
        for f, g, h in [('-x^2{{c;+}}', '-({{n}})^2{{c;+}}', '-{{eval:n^2}}{{c;+}}'), ('{{c}}-x^2', '{{c}}-({{n}})^2', '{{c}}-{{eval:n^2}}')]],
       [{'c': 4, 'n': -3}] * 2, delay=45)
QI = '\\dfrac{ {{t}} }{ {{s}} }'
modele('O4c-image-quotient', 'Calculer une image avec la formule d\'une fonction : cas 3', 'Quotient.', None,
       [variation(DEFF % '\\dfrac{ {{a}}x{{b;+}} }{x{{c;+}}}' + '\n\n$f({{n}})=?$', [var('a', '2..5;±'), var('b', '1..9;±'), var('c', '1..6;±'), var('n', '-4..4!0'), var('t', 'eval:a*n+b'), var('s', 'eval:n+c')],
                  [deci('{{eval:t/s}}', [err('{{eval:s/t}}', 'Quotient renversé', 'Le résultat du haut se divise par celui du bas, pas l\'inverse.'), err('{{eval:a*n+b/s}}', 'Seul le dernier terme divisé', 'Tout le numérateur est divisé : calcule-le d\'abord en entier.')])],
                  ['Numérateur : ${{a}}\\times({{n}}){{b;+}}={{t}}$. Dénominateur : ${{n}}{{c;+}}={{s}}$.', '$f({{n}})=' + QI + '{{if:gcd(abs(t),abs(s))-min(0,s)>1|={{eval:t/s}}}}$'], 'Calcule séparément le numérateur et le dénominateur, puis divise.',
                  ['s != 0', 't != 0', 'abs(s) != 1', 'abs(s) != abs(t)', '(t/s) - (a*n+b/s) != 0', '(s/t) - (a*n+b/s) != 0']),
        variation(DEFF % '\\dfrac{ {{t}} }{x^2{{c;+}}}' + '\n\n$f({{n}})=?$', [var('t', '1..12;±'), var('c', '1..9'), var('n', '-4..-1'), var('s', 'eval:n^2+c'), var('r', 'eval:c-n^2')],
                  [deci('{{eval:t/s}}', [err('{{eval:s/t}}', 'Quotient renversé', 'Le résultat du haut se divise par celui du bas, pas l\'inverse.'), err('{{eval:t/r}}', 'Carré négatif', CARRE)])],
                  ['Dénominateur : $({{n}})^2{{c;+}}={{eval:n^2}}{{c;+}}={{s}}$.', '$f({{n}})=' + QI + '{{if:gcd(abs(t),abs(s))-min(0,s)>1|={{eval:t/s}}}}$'], 'Calcule d\'abord le dénominateur, avec ${{n}}$ entre parenthèses.', ['r != 0', 'abs(t) != s', '(s/t) - (t/r) != 0'])],
       [{'a': 2, 'b': 1, 'c': 5, 'n': -3}, {'t': 6, 'c': 5, 'n': -2}], delay=60)
H4D = 'Remplace $x$ par toute la parenthèse, puis développe.'
FN = DEFF % '{{a}}x{{b;+}}' + '\n\nSous forme développée et réduite, $f(%s)=?$.'
V4D = [var('a', '2..7;±'), var('b', '1..9;±')]
modele('O4d-image-n-plus-un', 'Calculer f(n + 1) pour une fonction affine', 'f(n + 1), f(n − 1) et f(2n).', None,
       [variation(FN % 'n+1', V4D, [strict('{{a}}n{{eval:a+b;+}}', [err('{{a}}n{{eval:b+1;+}}', 'f(n) + 1', 'Tu as ajouté $1$ au résultat : c\'est $x$ qu\'il faut remplacer.'), err('{{eval:a+1}}n{{b;+}}', 'Coefficient augmenté', 'Le nombre ${{a}}$ multiplie toute la parenthèse.')])],
                  ['$f(n+1)={{a}}(n+1){{b;+}}={{a}}n{{a;+}}{{b;+}}={{a}}n{{eval:a+b;+}}$'], H4D, ['a+b != 0', 'b+1 != 0', 'a+1 != 0', 'a != 1']),
        variation(FN % 'n-1', V4D, [strict('{{a}}n{{eval:b-a;+}}', [err('{{a}}n{{eval:b-1;+}}', 'f(n) − 1', 'Tu as retiré $1$ au résultat : c\'est $x$ qu\'il faut remplacer.'), err('{{a}}n{{eval:a+b;+}}', 'Signe', 'Vérifie le signe du produit ${{a}}\\times(-1)$.')])],
                  ['$f(n-1)={{a}}(n-1){{b;+}}={{a}}n{{eval:-a;+}}{{b;+}}={{a}}n{{eval:b-a;+}}$'], H4D, ['a+b != 0', 'b-a != 0', 'b-1 != 0']),
        variation(FN % '2n', V4D, [strict('{{eval:2*a}}n{{b;+}}', [err('{{eval:2*a}}n{{eval:2*b;+}}', '2f(n)', 'Seul $x$ est remplacé : le terme ${{b}}$ ne double pas.'), err('{{eval:a+2}}n{{b;+}}', 'Somme au lieu du produit', 'On multiplie ${{a}}$ par $2$, on ne l\'ajoute pas.')])],
                  ['$f(2n)={{a}}\\times 2n{{b;+}}={{eval:2*a}}n{{b;+}}$'], 'Remplace $x$ par $2n$ : seul le terme en $x$ change.', ['a != 2', 'a+2 != 0'])],
       [{'a': 3, 'b': 2}, {'a': 3, 'b': 2}, {'a': 3, 'b': 4}], delay=60)

# --- Objectif 5 : calculer des antécédents --------------------------------------------------------------------
H5 = 'Un antécédent de ${{k}}$ est une solution de l\'équation $f(x)={{k}}$.'
LANT = '\n\nL\'antécédent de ${{k}}$ par $f$ est $?$.'
IMG = err('{{eval:a*k+b}}', 'Image calculée', 'Tu as calculé l\'image de ${{k}}$ : ici, ${{k}}$ est le résultat.')
MAUV = err('{{eval:(k+b)/a}}', 'Terme passé avec le mauvais signe', 'Pour isoler le terme en $x$, fais la même opération des deux côtés.')
OUBLI = err('{{eval:k-b}}', 'Division oubliée', 'Il reste à diviser par ${{a}}$.')
D5 = distinctes('(k-b)/a', 'a*k+b', '(k+b)/a', 'k-b')
modele('O5a-antecedent-affine', 'Calculer l\'antécédent d\'un nombre : fonction affine', 'Réponse entière, puis fractionnaire.', '2-336',
       [variation(DEFF % '{{a}}x{{b;+}}' + LANT, [var('a', '2..9;±'), var('b', '1..9;±'), var('n', '-9..9!0'), var('k', 'eval:a*n+b')], [case('{{n}}', [IMG, MAUV, OUBLI])],
                  ['On résout ${{a}}x{{b;+}}={{k}}$.', '${{a}}x={{eval:k-b}}$, donc $x={{n}}$.'], H5, D5),
        variation(DEFF % '{{a}}x{{b;+}}' + LANT, [var('a', '2..9;±'), var('b', '1..9;±'), var('k', '-9..9')], [deci('{{eval:(k-b)/a}}', [IMG, MAUV, OUBLI])],
                  ['On résout ${{a}}x{{b;+}}={{k}}$.', '${{a}}x={{eval:k-b}}$, donc $x={{eval:(k-b)/a}}$.'], H5, ['mod(k-b,a) != 0'] + D5)],
       [{'a': 3, 'b': 5, 'n': -4}, {'a': 4, 'b': 3, 'k': 1}], noeud=EQ, delay=60)
AN2 = '\n\nL\'ensemble des antécédents de ${{k}}$ par $f$ est $?$. (Écris $\\varnothing$ s\'il n\'y en a aucun.)'
X2 = DEFF % 'x^2{{c;+}}' + AN2
NEG = err('\\{ {{r}} \\}', 'Solution négative oubliée', 'Un nombre et son opposé ont le même carré : il en manque un.')
modele('O5b-antecedents-carre', 'Calculer les antécédents d\'un nombre : fonction x² + c', 'Deux antécédents, un seul ou aucun.', '2-336',
       [variation(X2, [var('c', '1..9;±'), var('r', '1..9'), var('k', 'eval:r^2+c')], [ens(ensemble('{{eval:-r}}', '{{r}}'), [NEG])],
                  ['On résout $x^2{{c;+}}={{k}}$, c\'est-à-dire $x^2={{eval:k-c}}$.', 'Les solutions sont $-{{r}}$ et ${{r}}$.'], 'Ramène-toi à $x^2=\\ldots$ : combien de nombres ont ce carré ?'),
        variation(X2, [var('c', '1..9;±'), var('k', 'eval:c')], [ens('\\{ 0 \\}', [err(VIDE, 'Aucun', 'L\'équation $x^2=0$ a une solution.')])],
                  ['On résout $x^2{{c;+}}={{k}}$, c\'est-à-dire $x^2=0$.', 'La seule solution est $0$.'], 'Ramène-toi à $x^2=\\ldots$ : combien de nombres ont ce carré ?'),
        variation(X2, [var('c', '1..9;±'), var('r', '1..5'), var('k', 'eval:c-r^2')], [ens(VIDE, [err(ensemble('{{eval:-r}}', '{{r}}'), 'Signe perdu', 'Un carré n\'est jamais négatif : regarde le signe de $x^2$.')])],
                  ['On résout $x^2{{c;+}}={{k}}$, c\'est-à-dire $x^2={{eval:k-c}}$.', 'Un carré n\'est jamais négatif : ${{k}}$ n\'a pas d\'antécédent.'], 'Ramène-toi à $x^2=\\ldots$ : combien de nombres ont ce carré ?')],
       [{'c': -3, 'r': 4}, {'c': 5}, {'c': 2, 'r': 3}], noeud=EQ, delay=60)
modele('O5c-antecedent-parenthese', 'Calculer l\'antécédent d\'un nombre : formule avec parenthèses', 'f(x) = a(x + b) + c.', '2-336',
       [variation(DEFF % '{{a}}(x{{b;+}}){{c;+}}' + LANT, [var('a', '2..5;±'), var('b', '1..6;±'), var('c', '1..9;±'), var('n', '-9..9!0'), var('k', 'eval:a*(n+b)+c')],
                  [case('{{n}}', [err('{{eval:n+2*b}}', 'Signe dans la parenthèse', 'Vérifie la dernière étape : pour isoler $x$, fais l\'opération inverse.'), err('{{eval:a*(k+b)+c}}', 'Image calculée', 'Tu as calculé l\'image de ${{k}}$ : ici, ${{k}}$ est le résultat.')])],
                  ['On résout ${{a}}(x{{b;+}}){{c;+}}={{k}}$.', '${{a}}(x{{b;+}})={{eval:k-c}}$, puis $x{{b;+}}={{eval:n+b}}$, donc $x={{n}}$.'], H5, distinctes('n', 'n+2*b', 'a*(k+b)+c'))],
       [{'a': 2, 'b': -3, 'c': 5, 'n': 4}], noeud=EQ, delay=75)
