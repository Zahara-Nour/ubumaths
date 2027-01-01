"""Groupe « La droite d'une fonction linéaire » : O5a, O5b, O6a, O7a, O8a, O9a, O9b.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-lineaires/g2.py scripts/questions/3e-objectifs-fonctions-lineaires-droite
"""
import sys

from lineaire import *  # noqa: F403

modele = groupe(sys.argv[1], LIN)
FEN = ('-5 ; 5', '-5 ; 5')
COULEURS = ['bleu', 'rouge', 'vert', 'orange']
DROITE = 'La droite $\\mathcal{D}$ ci-dessous représente une fonction linéaire $f$.\n\n'
CINQ = 'Droite D passant par l\'origine, dans un repère au quadrillage de 1 en 1.'


def traces(formules, description):
    return courbe(*FEN, '\n'.join(f'{n}(x) = {f}   {c}   nom=d_{i}' for i, (n, f, c) in enumerate(zip('fghk', formules, COULEURS), 1)), description)


NOMS = ['$d_%d$' % i for i in range(1, 5)]

# --- O5a : quels tracés représentent une fonction linéaire ? -----------------------------------------------------
H5 = 'Regarde deux choses : le tracé est-il une droite ? Passe-t-il par l\'origine du repère ?'
REGLE5 = 'Une fonction linéaire est représentée par une droite qui passe par l\'origine.'
PAS_O = ('Ne passe pas par l\'origine', 'C\'est bien une droite, mais elle ne passe pas par l\'origine.')
PAS_D = ('Pas une droite', 'Ce tracé passe par l\'origine, mais ce n\'est pas une droite.')
M1, M2 = var('m', '1|2'), var('p', '1|2|3')
MONTE, DESCEND, AFF, AFF2 = '({{m}})*x', '(-{{p}})/2*x', '({{m}})*x-3', '(-1)/2*x+2'
PARA, PARA2, CONST = '0.5*x^2', '(-0.4)*x^2', '-4'
D4 = 'Quatre tracés nommés d1 à d4.'


def reconnaitre(formules, justes, erreurs, fin):
    return cocher('Coche tous les tracés qui représentent une fonction linéaire.\n\n' + traces(formules, D4), NOMS, justes, erreurs,
                  [v for v in (M1, M2) if any('{{%s}}' % v['name'] in f for f in formules)], [REGLE5, fin], H5, melanger=False)


modele('O5a-traces', 'Reconnaître la droite d\'une fonction linéaire parmi plusieurs tracés', 'Droites et courbes.', '3-041', [
    reconnaitre([MONTE, AFF2, PARA, DESCEND], [0, 3], {1: PAS_O, 2: PAS_D}, 'C\'est le cas de $d_1$ et de $d_4$. La droite $d_2$ ne passe pas par l\'origine, et $d_3$ n\'est pas une droite.'),
    reconnaitre([CONST, DESCEND, MONTE, PARA2], [1, 2], {0: PAS_O, 3: PAS_D}, 'C\'est le cas de $d_2$ et de $d_3$. La droite $d_1$ ne passe pas par l\'origine, et $d_4$ n\'est pas une droite.'),
    reconnaitre([PARA, AFF, DESCEND, AFF2], [2], {0: PAS_D, 1: PAS_O, 3: PAS_O}, 'C\'est le cas de $d_3$ seulement. Les droites $d_2$ et $d_4$ ne passent pas par l\'origine, et $d_1$ n\'est pas une droite.'),
], [{'m': 2, 'p': 3}, {'m': 1, 'p': 2}, {'m': 1, 'p': 1}], delay=40)

# --- O5b : quatre droites passant par l'origine --------------------------------------------------------------------
H5B = 'Calcule l\'image d\'un nombre simple, puis cherche la droite qui passe par le point obtenu.'
SIGNE = ('Signe du coefficient', 'Regarde le signe du coefficient : positif, la droite monte ; négatif, elle descend.')
INVERSE = ('Coordonnées échangées', 'Tu as échangé l\'abscisse et l\'ordonnée du point calculé.')
DEUX = ('Signe et coordonnées', 'Calcule l\'image d\'un nombre et place le point : la droite doit passer par lui.')


def laquelle(formule, coefs, juste, point):
    """`coefs` : coefficients de d1 à d4 ; l'opposé, l'inverse et l'opposé de l'inverse du bon sont les pièges."""
    opp = {'a': '-a', '-a': 'a', '1/a': '-1/a', '-1/a': '1/a'}
    inv = {'a': '1/a', '1/a': 'a', '-a': '-1/a', '-1/a': '-a'}
    bon = coefs[juste]
    noms = {opp[bon]: SIGNE, inv[bon]: INVERSE, opp[inv[bon]]: DEUX}
    ecrit = {'a': '({{a}})*x', '-a': '(-{{a}})*x', '1/a': '(1)/({{a}})*x', '-1/a': '(-1)/({{a}})*x'}
    return variation(DEF % formule + ' Quelle droite représente $f$ ?\n\n' + traces([ecrit[c] for c in coefs], 'Quatre droites d1 à d4 passant par l\'origine.') + '\n\n' + choix(NOMS, melanger=False),
                     [var('a', '2|3')], [case(str(juste), [err(str(i), *noms[c]) for i, c in enumerate(coefs) if i != juste])],
                     [point, 'La droite passe par l\'origine et par ce point : c\'est $d_%d$.' % (juste + 1)], H5B)


modele('O5b-droite-d-une-formule', 'Choisir la droite qui représente une fonction linéaire', 'Quatre droites passant par l\'origine.', '3-041', [
    laquelle('{{a}}x', ['1/a', 'a', '-a', '-1/a'], 1, '$f(1)={{a}}$ donne le point de coordonnées $(1\\,;{{a}})$.'),
    laquelle('-{{a}}x', ['a', '-1/a', '1/a', '-a'], 3, '$f(1)=-{{a}}$ donne le point de coordonnées $(1\\,;-{{a}})$.'),
    laquelle(frac('1', '{{a}}') + 'x', ['1/a', '-a', 'a', '-1/a'], 0, '$f({{a}})=1$ donne le point de coordonnées $({{a}}\\,;1)$.'),
    laquelle('-' + frac('1', '{{a}}') + 'x', ['-a', 'a', '-1/a', '1/a'], 2, '$f({{a}})=-1$ donne le point de coordonnées $({{a}}\\,;-1)$.'),
], [{'a': 2}, {'a': 3}, {'a': 2}, {'a': 3}], delay=45)

# --- O6a : tracer, coefficient en fraction (geste : specs à la main) --------------------------------------------------
H6 = 'La droite passe par l\'origine. Pour le second point, choisis $x$ pour que l\'image soit un nombre entier.'


def tracer(signe):
    s = '-' if signe < 0 else ''
    return variation(DEF % (s + frac() + 'x') + '\n\nTrace la droite qui représente $f$ : place deux de ses points.\n\n'
                     + courbe(*FEN, 'tracer: y = (%s{{p}})/({{q}})*x' % s, 'Repère gradué de 1 en 1, de −5 à 5 sur les deux axes.'), [var('p', '1..5'), var('q', '2..5')], [],
                     ['La droite passe par l\'origine. Avec $x={{q}}$, l\'image est entière : $f({{q}})=%s{{p}}$. On place donc le point $A({{q}}\\,;%s{{p}})$.' % (s, s),
                      courbe(*FEN, 'f(x) = (%s{{p}})/({{q}})*x   bleu\npoints: O(0 ; 0), A({{q}} ; %s{{p}})' % (s, s), 'Droite passant par l\'origine O et par le point A.')], H6, ['gcd(p, q) == 1'])


J6 = {'p': 2, 'q': 3}
modele('O6a-tracer-fraction', 'Tracer la droite d\'une fonction linéaire : coefficient en fraction', 'Deux points à placer.', '3-041', [tracer(1), tracer(-1)], [J6, J6], [
    spec('juste', 0, '0;0/3;2', 'correct', J6), spec('juste, autres points', 0, '-3;-2/3;2', 'correct', J6), spec('coordonnées échangées', 0, '0;0/2;3', 'incorrect', J6), spec('signe', 0, '0;0/3;-2', 'incorrect', J6),
    spec('juste', 1, '0;0/3;-2', 'correct', J6), spec('signe', 1, '0;0/3;2', 'incorrect', J6), spec('coordonnées échangées', 1, '0;0/2;-3', 'incorrect', J6), spec('ne passe pas par O', 1, '0;2/3;0', 'incorrect', J6)], delay=60)

# --- O7a : lire un coefficient non entier ---------------------------------------------------------------------------------
H7 = 'Cherche un point de la droite, autre que l\'origine, placé sur un croisement du quadrillage. Divise son ordonnée par son abscisse.'


def lire(signe):
    s = '-' if signe < 0 else ''
    return variation(DROITE + courbe(*FEN, 'f(x) = (%s{{p}})/({{q}})*x   bleu   nom=\\mathcal{D}' % s, CINQ) + '\n\nLe coefficient de $f$ est $?$.', [var('p', '1..5'), var('q', '2..5')],
                     [nombre('{{eval:%sp/q}}' % s, [
                         err('{{eval:%sq/p}}' % s, 'Quotient renversé', 'Tu as renversé le quotient : on divise l\'ordonnée du point par son abscisse.'),
                         err('{{eval:%sp/q}}' % ('' if s else '-'), 'Signe', 'Regarde si la droite monte ou descend : cela donne le signe du coefficient.'),
                         err('{{eval:%sp}}' % s, 'Ordonnée seule', 'C\'est l\'ordonnée d\'un point : il reste à la diviser par son abscisse.')])],
                     ['La droite passe par le point $A({{q}}\\,;%s{{p}})$.' % s, courbe(*FEN, 'f(x) = (%s{{p}})/({{q}})*x   bleu   nom=\\mathcal{D}\npoints: A({{q}} ; %s{{p}})' % (s, s), CINQ),
                      'On a $f({{q}})=%s{{p}}$, donc le coefficient est $%s$.' % (s, s + frac())], H7, ['gcd(p, q) == 1'])


modele('O7a-lire-coefficient-non-entier', 'Lire le coefficient d\'une fonction linéaire sur sa droite : coefficient non entier', 'Aucun point donné.', '3-043', [lire(1), lire(-1)],
       [{'p': 3, 'q': 2}, {'p': 2, 'q': 5}], delay=45)

# --- O8a : f(x) = k, coefficient en fraction ---------------------------------------------------------------------------------
H8 = 'Repère ${{k}}$ sur l\'axe des ordonnées, va jusqu\'à la droite, puis lis l\'abscisse du point.'
SEPT = ('-7 ; 7', '-7 ; 7')


def resoudre(signe):
    s = '-' if signe < 0 else ''
    f = 'f(x) = (%s{{p}})/({{q}})*x   bleu   nom=\\mathcal{D}' % s
    return variation(DROITE + courbe(*SEPT, f, CINQ) + '\n\nRésous graphiquement l\'équation $f(x)={{k}}$.\n\n$x=?$',
                     [var('p', '1..4'), var('q', '2..5'), var('m', '1|-1|2|-2'), var('z', 'eval:q*m'), var('k', 'eval:%sp*m' % s)], [nombre('{{z}}', [
                         err('{{eval:-z}}', 'Signe', 'Vérifie de quel côté de l\'axe des ordonnées se trouve le point.'),
                         err('{{eval:%sk*p/q}}' % s, 'Image lue', 'Tu as cherché l\'image de ce nombre : ici, il se lit sur l\'axe des ordonnées.'),
                         err('{{k}}', 'Nombre recopié', 'Ce nombre est l\'ordonnée du point : la solution est son abscisse.')])],
                     ['On trace la droite horizontale qui passe par ${{k}}$ sur l\'axe des ordonnées. Elle coupe $\\mathcal{D}$ au point $A$.',
                      courbe(*SEPT, f + '\ng(x) = {{k}}   rouge   pointillé\npoints: A({{z}} ; {{k}})', CINQ + ' Horizontale en pointillé, qui coupe D au point A.'), 'L\'abscisse de $A$ est ${{z}}$, donc $x={{z}}$.'], H8,
                     ['gcd(p, q) == 1', 'abs(z) < 7', 'abs(k) < 7', *differents('z', '-z', ('-1*' if s else '') + 'k*p/q', 'k')])


modele('O8a-equation-fraction', 'Résoudre f(x) = k sur un graphique : coefficient en fraction', 'Droite qui monte ou qui descend.', '3-042', [resoudre(1), resoudre(-1)],
       [{'p': 2, 'q': 3, 'm': 2}, {'p': 1, 'q': 2, 'm': -2}], delay=60)

# --- O9a, O9b : f(x) ⩽ k. Une variation par signe d'inégalité ------------------------------------------------------------------
H9 = 'Place d\'abord le point de la droite dont l\'ordonnée est ${{k}}$. De quel côté de ce point faut-il aller ?'
SIG = ['<', '\\leqslant ', '>', '\\geqslant ']
INV_ = [2, 3, 0, 1]
LARGE = [1, 0, 3, 2]
OU = ['On cherche les points de $\\mathcal{D}$ situés sous la ligne en pointillé, sans $A$.', 'On cherche les points de $\\mathcal{D}$ situés sous la ligne en pointillé, avec $A$.',
      'On cherche les points de $\\mathcal{D}$ situés au-dessus de la ligne en pointillé, sans $A$.', 'On cherche les points de $\\mathcal{D}$ situés au-dessus de la ligne en pointillé, avec $A$.']


def inequation(signe, i):
    monte = signe > 0
    c = '{{m}}' if monte else '-{{m}}'
    j = i if monte else INV_[i]
    gauche, ouvert = j < 2, j in (0, 2)
    f = 'f(x) = (%s)*x   bleu   nom=\\mathcal{D}' % c
    inter = ('[-9 ; {{z}}' + ('[' if ouvert else ']')) if gauche else ((']' if ouvert else '[') + '{{z}} ; 9]')
    sens = 'Tu as inversé le sens : ici, quand $x$ augmente, l\'image augmente.' if monte else 'La droite descend : quand $x$ augmente, l\'image diminue, et le sens change.'
    return variation(DROITE + courbe(*SEPT, f, CINQ) + '\n\nRésous graphiquement l\'inéquation $f(x)' + SIG[i] + '{{k}}$.\n\nLes solutions sont les nombres $x$ tels que $?$.',
                     [var('m', '2|3'), var('z', '1|-1|2|-2'), var('k', 'eval:%sm*z' % ('' if monte else '-'))], [case('x' + SIG[j] + '{{z}}', [
                         err('x' + SIG[INV_[j]] + '{{z}}', 'Sens de l\'inégalité', sens),
                         err('x' + SIG[j] + '{{k}}', 'Ordonnée recopiée', 'Ce nombre est une ordonnée : la borne cherchée est l\'abscisse du point.'),
                         err('x' + SIG[LARGE[j]] + '{{z}}', 'Borne', 'Relis le symbole de l\'inéquation : la borne est-elle comprise ?')])],
                     ['Le point $A$ de $\\mathcal{D}$ d\'ordonnée ${{k}}$ a pour abscisse ${{z}}$.',
                      courbe(*SEPT, f + '\ng(x) = {{k}}   rouge   pointillé\nt(x) = 0 sur ' + inter + '   vert\npoints: A({{z}} ; {{k}})', CINQ + ' Horizontale en pointillé, qui coupe D au point A ; solutions en vert sur l\'axe des abscisses.'),
                      OU[i] + ' La droite %s : ils sont à %s de $A$.' % ('monte' if monte else 'descend', 'gauche' if gauche else 'droite'),
                      'Les solutions sont les nombres $x$ tels que $x' + SIG[j] + '{{z}}$.'], H9)


for nom, n, signe, desc in (('O9a-inequation-monte', 1, 1, 'Droite qui monte.'), ('O9b-inequation-descend', 2, -1, 'Droite qui descend.')):
    modele(nom, 'Résoudre une inéquation avec la droite d\'une fonction linéaire : cas %d' % n, desc, '3-065', [inequation(signe, i) for i in range(4)],
           [{'m': 2, 'z': 2}, {'m': 3, 'z': -1}, {'m': 3, 'z': 2}, {'m': 2, 'z': -2}], delay=60)
