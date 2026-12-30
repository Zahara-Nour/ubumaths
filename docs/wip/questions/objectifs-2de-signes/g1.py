"""Écrit les 14 modèles neufs du groupe « Dresser un tableau de signes » (objectifs 1 à 7).

Usage : python3 docs/wip/questions/objectifs-2de-signes/g1.py scripts/questions/2de-objectifs-signes-dresser
"""
import sys

from socle import *  # noqa: F403
from socle import Cas, Facteur, carre, moins, oppose, plus, retro, v, v0

modele = groupe2(sys.argv[1], TS)
COMPLETE = 'Complète le tableau de signes de $f(x)=%s$.\n\n%s'
M_OPP = 'Vérifie le signe : remplace $x$ par ta valeur, l\'expression doit être nulle.'
M_ORDRE = 'Range les valeurs dans l\'ordre croissant : la plus petite à gauche.'
M_INV = 'Tu as inversé le quotient : on divise par le nombre qui multiplie $x$.'
M_DIV = 'Il reste à diviser par le nombre qui multiplie $x$.'


def dresser(c, variables, hint, erreurs=None, conditions=None, seule=False, avant=(), tex=None):
    return variation(COMPLETE % (tex or c.tex, c.tableau(True, seule)), variables, c.cases(seule, erreurs), list(avant) + etapes(c), hint, conditions)


# --- 1. Une expression du premier degré -----------------------------------------------------------------------------------
H1 = 'Pour quelle valeur de $x$ l\'expression est-elle nulle ? Ensuite, essaie un nombre plus grand que cette valeur.'
T1 = 'Dresser le tableau de signes d\'une expression du premier degré'
VA = [var('a', '2..9'), var('r', '-9..9!0')]
E1 = {0: [err('{{eval:-r}}', 'Signe', M_OPP), err('{{eval:a*r}}', 'Pas divisé', M_DIV)]}
modele('O1a-signe-affine', T1 + ' : cas 1', 'Coefficient de x négatif, valeur entière.', '2-328',
       [dresser(Cas(['r'], [moins('a', 'r', 0)]), VA, H1, E1), dresser(Cas(['r'], [retro('a', 'r', 0)]), VA[:1] + [var('r', '1..9')], H1, E1),
        dresser(Cas(['r'], [moins('1', 'r', 0)]), [var('r', '-9..9!0')], H1, {0: E1[0][:1]})],
       [{'a': 3, 'r': 2}, {'a': 2, 'r': 5}, {'r': -4}], delay=90, noeud=AFF)
VF = [var('n', '2|3|5'), var('k', '1..9')]
CF1 = ['mod(k,n) != 0']


def frac(tex, s, x, inverse):
    return dresser(Cas([x], [Facteur(tex, 0, s)]), VF, H1, {0: [err(v(oppose(x)), 'Signe', M_OPP), err(v(inverse), 'Quotient inversé', M_INV)]}, CF1)


modele('O1b-signe-affine', T1 + ' : cas 2', 'La valeur est une fraction.', '2-328',
       [frac('{{n}}x-{{k}}', 1, 'k/n', 'n/k'), frac('{{n}}x+{{k}}', 1, '-k/n', '-n/k'), frac('-{{n}}x+{{k}}', -1, 'k/n', 'n/k'), frac('-{{n}}x-{{k}}', -1, '-k/n', '-n/k')],
       [{'n': 2, 'k': 5}, {'n': 3, 'k': 4}, {'n': 5, 'k': 3}, {'n': 2, 'k': 7}], delay=90, noeud=AFF)

# --- 2. Le signe pour une valeur de x --------------------------------------------------------------------------------------
QUATRE = ['strictement positif', 'strictement négatif', 'nul', 'impossible à donner : $f({{t}})$ n\'existe pas']
H2 = 'Remplace $x$ par ${{t}}$ dans chaque parenthèse, ou dans le numérateur et le dénominateur. Seul le signe compte.'


def signe_en(quotient, m, n, juste, variables, conditions):
    """Facteurs qui valent `m` et `n` pour x = t."""
    a, b = '{{a}}x' + v0(f'({m})-a*t'), '{{c}}x' + v0(f'({n})-c*t')
    tex = '\\dfrac{ %s }{ %s }' % (a, b) if quotient else f'({a})({b})'
    noms = ('le numérateur', 'le dénominateur') if quotient else ('la première parenthèse', 'la deuxième parenthèse')
    regle = {0: 'Deux nombres de même signe : le résultat est positif.', 1: 'Deux nombres de signes contraires : le résultat est négatif.',
             2: 'Le numérateur est nul, pas le dénominateur : le quotient est nul.' if quotient else 'Un facteur est nul : le produit est nul.', 3: 'Le dénominateur est nul : on ne peut pas diviser par $0$, le nombre n\'existe pas.'}[juste]
    ms = {0: ('Positif', 'Calcule chaque partie pour cette valeur de $x$, puis applique la règle des signes.'), 1: ('Négatif', 'Calcule chaque partie pour cette valeur de $x$, puis applique la règle des signes.'),
          2: ('Nul', 'C\'est le dénominateur qui est nul : peut-on diviser par $0$ ?' if juste == 3 else 'Aucune des deux parties ne s\'annule pour cette valeur de $x$.'),
          3: ('N\'existe pas', 'C\'est le numérateur qui est nul, pas le dénominateur.' if juste == 2 and quotient else 'Un produit existe toujours.' if not quotient else 'Le dénominateur n\'est pas nul pour cette valeur de $x$.')}
    return qcm(f'La fonction $f$ est définie par $f(x)={tex}$.\n\nLe signe de $f({{{{t}}}})$ est :', QUATRE, juste, {i: e for i, e in ms.items() if i != juste}, variables,
               [f'Pour $x={{{{t}}}}$, {noms[0]} vaut ${v(m)}$ et {noms[1]} vaut ${v(n)}$.', regle], H2, conditions)


V2 = [var('a', '2..5;±'), var('c', '2..5;±'), var('t', '-5..5!0'), var('m', '1..9'), var('n', '1..9')]
C2 = ['m-a*t != 0', 'n-c*t != 0', '-m-a*t != 0', '-n-c*t != 0', 'a != c']
J2 = {'a': 2, 'c': -3, 't': 4, 'm': 3, 'n': 5}
modele('O2a-signe-valeur', 'Donner le signe d\'un produit ou d\'un quotient pour une valeur de x : cas 1', 'Avec la règle des signes.', '2-268',
       [signe_en(False, 'm', '-n', 1, V2, C2), signe_en(False, '-m', '-n', 0, V2, C2), signe_en(True, '-m', 'n', 1, V2, C2), signe_en(True, '-m', '-n', 0, V2, C2)], [J2] * 4)
C2B = ['m-a*t != 0', '-m-a*t != 0', 'm-c*t != 0', '-m-c*t != 0', 'a != c']
V2B, J2B = V2[:4], {k: x for k, x in J2.items() if k != 'n'}
modele('O2b-signe-valeur', 'Donner le signe d\'un produit ou d\'un quotient pour une valeur de x : cas 2', 'Un facteur, le numérateur ou le dénominateur est nul.', '2-426',
       [signe_en(False, '-m', '0', 2, V2B, C2B), signe_en(True, '0', '-m', 2, V2B, C2B), signe_en(True, 'm', '0', 3, V2B, C2B), signe_en(True, '-m', '0', 3, V2B, C2B)], [J2B] * 4)

# --- 3. Un produit de deux facteurs ---------------------------------------------------------------------------------------
H3 = 'Cherche la valeur qui annule chaque facteur, range ces valeurs, puis remplis une ligne par facteur. Une valeur n\'annule que son facteur.'
T3 = 'Dresser le tableau de signes d\'un produit'
AC = [var('a', '2..4'), var('c', '2..4')]


def ep(i, j):
    """Erreurs sur les valeurs p < q."""
    return {0: [err('{{eval:-p}}', 'Signe', M_OPP), err('{{q}}', 'Ordre', M_ORDRE)], 1: [err('{{eval:-q}}', 'Signe', M_OPP), err('{{p}}', 'Ordre', M_ORDRE)]}


EP = ep(0, 1)
J3 = {'a': 2, 'c': 3, 'p': -2, 'g': 5}


def deux(den=False):
    """Quatre couples de facteurs, un seul coefficient négatif : ordre des valeurs et place du signe moins variés."""
    fs = [(plus('a', 'p', 0), moins('c', 'q', 1)), (moins('1', 'q', 1), plus('a', 'p', 0)), (moins('a', 'p', 0), plus('1', 'q', 1)), (plus('c', 'q', 1), moins('a', 'p', 0))]
    vs = [AC, AC[:1], AC[:1], AC]
    return [(Cas(['p', 'q'], [f], [g]) if den else Cas(['p', 'q'], [f, g]), w + PQ) for (f, g), w in zip(fs, vs)]


def jeu(variables, base):
    return {x['name']: base[x['name']] for x in variables if x['name'] in base}


modele('O3a-tableau-produit', T3 + ' : cas 1', 'Un des deux coefficients de x est négatif.', '2-330',
       [dresser(c, w, H3, EP, CPQ) for c, w in deux()], [jeu(w, J3) for _, w in deux()], delay=180)


def avec_x(tex, s, x, inverse, gauche):
    """x fois un facteur nul en une fraction, à gauche ou à droite de 0."""
    f, z = Facteur(tex, 0 if gauche else 1, s), Facteur('x', 1 if gauche else 0)
    i = 0 if gauche else 1
    return dresser(Cas([x, '0'] if gauche else ['0', x], [z, f]), VF, H3,
                   {i: [err(v(oppose(x)), 'Signe', M_OPP), err(v(inverse), 'Quotient inversé', M_INV)], 1 - i: [err(v(x), 'Ordre', M_ORDRE)]}, CF1)


modele('O3b-tableau-produit', T3 + ' : cas 2', 'Un facteur est x, l\'autre s\'annule en une fraction.', '2-330',
       [avec_x('{{n}}x-{{k}}', 1, 'k/n', 'n/k', False), avec_x('{{n}}x+{{k}}', 1, '-k/n', '-n/k', True), avec_x('-{{n}}x+{{k}}', -1, 'k/n', 'n/k', False)],
       [{'n': 2, 'k': 5}, {'n': 3, 'k': 4}, {'n': 5, 'k': 3}], delay=180)

# --- 4. Un nombre devant, un carré ----------------------------------------------------------------------------------------
H4 = 'Une ligne par facteur : un nombre a toujours le même signe, un carré n\'est jamais négatif. Quel effet sur la dernière ligne ?'
KM = Facteur('-{{k}}', None, -1)
VK = [var('k', '2..9')]
J4 = {'k': 3, 'a': 2, 'c': 3, 'p': -2, 'g': 5}
L4 = [(Cas(['p', 'q'], [KM, plus('1', 'p', 0), plus('1', 'q', 1)]), VK + PQ), (Cas(['p', 'q'], [KM, plus('a', 'q', 1), plus('1', 'p', 0)]), VK + AC[:1] + PQ),
      (Cas(['p', 'q'], [KM, plus('1', 'p', 0), moins('1', 'q', 1)]), VK + PQ)]
modele('O4a-nombre-devant', 'Dresser le tableau de signes d\'un produit de trois facteurs : cas 1', 'Un nombre négatif devant.', '2-330', [dresser(c, w, H4, EP, CPQ) for c, w in L4], [jeu(w, J4) for _, w in L4], delay=180)
L4B = [(Cas(['p', 'q'], [carre(plus('1', 'q', 1)), plus('1', 'p', 0)]), PQ), (Cas(['p', 'q'], [carre(plus('1', 'p', 0)), plus('a', 'q', 1)]), AC[:1] + PQ),
       (Cas(['p', 'q'], [carre(plus('1', 'p', 0)), moins('1', 'q', 1)]), PQ), (Cas(['p', 'q'], [moins('a', 'p', 0), carre(plus('1', 'q', 1))]), AC[:1] + PQ)]
modele('O4b-carre', 'Dresser le tableau de signes d\'un produit de trois facteurs : cas 2', 'Un facteur au carré.', '2-330', [dresser(c, w, H4, EP, CPQ) for c, w in L4B], [jeu(w, J4) for _, w in L4B], delay=180)

# --- 5. Factoriser d'abord --------------------------------------------------------------------------------------------------
H5 = 'Tu sais dresser le tableau d\'un produit : commence par factoriser l\'expression.'
T5 = 'Factoriser pour dresser un tableau de signes'


def factoriser(tex, c, variables, erreurs, conditions=None):
    return dresser(c, variables, H5, erreurs, conditions, seule=True, avant=[f'On factorise : ${tex}={c.tex}$.'], tex=tex)


VR = [var('r', '2..9')]
E5 = {0: [err('{{r}}', 'Ordre', M_ORDRE), err('{{eval:-r^2}}', 'Carré', 'Pour factoriser, cherche le nombre positif qui a ce carré.')], 1: [err('{{eval:r^2}}', 'Carré', 'Pour factoriser, cherche le nombre positif qui a ce carré.')]}
XM, XP = Facteur('x-{{r}}', 1), Facteur('x+{{r}}', 0)
modele('O5a-difference-de-carres', T5 + ' : cas 1', 'Différence de deux carrés.', '2-330',
       [factoriser('x^2-{{eval:r^2}}', Cas(['-r', 'r'], [XM, XP]), VR, E5), factoriser('{{eval:r^2}}-x^2', Cas(['-r', 'r'], [Facteur('{{r}}-x', 1, -1), XP]), VR, E5),
        factoriser('{{eval:n^2}}x^2-{{eval:k^2}}', Cas(['-k/n', 'k/n'], [Facteur('{{n}}x-{{k}}', 1), Facteur('{{n}}x+{{k}}', 0)]), VF,
                   {0: [err('{{eval:k/n}}', 'Ordre', M_ORDRE), err('{{eval:-n/k}}', 'Quotient inversé', M_INV)], 1: [err('{{eval:n/k}}', 'Quotient inversé', M_INV)]}, CF1)],
       [{'r': 3}, {'r': 5}, {'n': 2, 'k': 5}], delay=120)
VS = [var('a', '2..5'), var('r', '2..9')]
ED = {0: [err('{{r}}', 'Ordre', M_ORDRE)], 1: [err('{{eval:-r}}', 'Signe', M_OPP), err('{{eval:a*r}}', 'Pas divisé', M_DIV)]}
EG = {0: [err('{{r}}', 'Signe', M_OPP), err('{{eval:-a*r}}', 'Pas divisé', M_DIV)], 1: [err('{{eval:-r}}', 'Ordre', M_ORDRE)]}
AX = Facteur('{{a}}x', 0)
modele('O5b-facteur-commun', T5 + ' : cas 2', 'Un facteur commun.', '2-330',
       [factoriser('{{a}}x^2-{{eval:a*r}}x', Cas(['0', 'r'], [AX, Facteur('x-{{r}}', 1)]), VS, ED), factoriser('{{a}}x^2+{{eval:a*r}}x', Cas(['-r', '0'], [Facteur('{{a}}x', 1), Facteur('x+{{r}}', 0)]), VS, EG),
        factoriser('{{eval:a*r}}x-{{a}}x^2', Cas(['0', 'r'], [AX, Facteur('{{r}}-x', 1, -1)]), VS, ED)],
       [{'a': 2, 'r': 3}, {'a': 3, 'r': 4}, {'a': 2, 'r': 5}], delay=120)

# --- 6. Un quotient ---------------------------------------------------------------------------------------------------------
H6 = 'Une ligne pour le numérateur, une pour le dénominateur. Dans la dernière ligne, que mettre sous la valeur qui annule le dénominateur ?'
T6 = 'Dresser le tableau de signes d\'un quotient'
modele('O6a-tableau-quotient', T6 + ' : cas 1', 'Un des deux coefficients de x est négatif.', '2-446', [dresser(c, w, H6, EP, CPQ) for c, w in deux(True)], [jeu(w, J3) for _, w in deux(True)], delay=180)
KP = Facteur('{{k}}', None, 1)
modele('O6b-numerateur-constant', T6 + ' : cas 2', 'Le numérateur est un nombre.', '2-446',
       [dresser(Cas(['r'], [KM], [plus('1', 'r', 0)]), VK + VA[1:], H6, {0: E1[0][:1]}), dresser(Cas(['r'], [KP], [moins('a', 'r', 0)]), VK + VA, H6, E1), dresser(Cas(['r'], [KM], [moins('a', 'r', 0)]), VK + VA, H6, E1)],
       [{'k': 4, 'r': 3}, {'k': 5, 'a': 2, 'r': -3}, {'k': 7, 'a': 3, 'r': 2}], delay=150)

# --- 7. Retrouver l'expression ----------------------------------------------------------------------------------------------
H7 = 'Quelles valeurs annulent l\'expression ? Y a-t-il une valeur interdite ? Puis vérifie le signe pour un grand nombre.'
A, B = plus('1', 'p', 0), plus('1', 'q', 1)
A_, B_ = moins('1', 'p', 0), moins('1', 'q', 1)
oA, oB, oB_ = (Facteur('x{{p;+}}', 0), Facteur('x{{q;+}}', 1), Facteur('-x{{eval:-q;+}}', 1, -1))
PIEGES = {'opp': ('Signe des valeurs', 'Vérifie les valeurs qui annulent chaque facteur : remplace $x$ par ces valeurs.'), 'inv': ('Signes inversés', 'Essaie avec un grand nombre : le signe de l\'expression est-il celui de la dernière colonne ?'),
          'quo': ('Quotient', 'Dans ce tableau, il n\'y a pas de double barre : aucune valeur n\'est interdite.'), 'pro': ('Produit', 'La double barre montre une valeur interdite : un produit n\'en a pas.'),
          'ech': ('0 et double barre échangés', 'La double barre est sous la valeur qui annule le dénominateur, le $0$ sous celle qui annule le numérateur.')}


def retrouver(c, *autres):
    """`autres` : (Cas, piège)."""
    fin = [f'La ligne porte un $0$ sous ${v(x)}$ : c\'est une valeur qui annule {"un facteur" if not c.den else "le numérateur"}.' if m == 'z' else f'La ligne porte une double barre sous ${v(x)}$ : cette valeur annule le dénominateur.' for x, m in zip(c.xs, c.marques)]
    return qcm('Voici le tableau de signes d\'une fonction $f$.\n\n%s\n\nL\'expression de $f(x)$ peut être :' % c.tableau(seule=True), [f'${o.tex}$' for o in (c, *[a for a, _ in autres])], 0,
               {i + 1: PIEGES[p] for i, (_, p) in enumerate(autres)}, PQ, fin + [f'Pour un grand nombre $x$, $f(x)$ est {"positif" if c.signes[-1] > 0 else "négatif"} : c\'est le cas de ${c.tex}$.'], H7, CPQ, melanger=True)


def pr(*f):
    return Cas(['p', 'q'], f)


def qu(n, d):
    return Cas(['p', 'q'], [n], [d])


JP = {'p': -2, 'g': 5}
modele('O7a-retrouver-expression', 'Retrouver l\'expression qui correspond à un tableau de signes : cas 1', 'C\'est un produit.', '2-330',
       [retrouver(pr(A, B), (pr(oA, oB), 'opp'), (pr(A, B_), 'inv'), (qu(A, B), 'quo')), retrouver(pr(A, B_), (pr(oA, oB_), 'opp'), (pr(A, B), 'inv'), (qu(A, B_), 'quo'))], [JP, JP], delay=90)
modele('O7b-retrouver-expression', 'Retrouver l\'expression qui correspond à un tableau de signes : cas 2', 'C\'est un quotient.', '2-446',
       [retrouver(qu(A, B), (qu(B, A), 'ech'), (qu(A, B_), 'inv'), (pr(A, B), 'pro')), retrouver(qu(B_, A), (qu(A, B_), 'ech'), (qu(oB_, oA), 'opp'), (pr(A, B_), 'pro')),
        retrouver(qu(B, A), (qu(A, B), 'ech'), (qu(oB, oA), 'opp'), (pr(A, B), 'pro')), retrouver(qu(A, B_), (qu(B_, A), 'ech'), (qu(A, B), 'inv'), (pr(A, B_), 'pro'))], [JP] * 4, delay=90)
