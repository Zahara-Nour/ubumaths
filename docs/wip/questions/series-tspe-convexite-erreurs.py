"""Erreurs prévues de 18 modèles publiés repris dans les séries de la Convexité (Tle spé).

Phase 0 validée par David le 2026-12-13 (docs/archive/wip/series-tspe-convexite-progress.md) : trois vraies
erreurs d'élèves par case sans erreur (une ou deux là où il n'y en a pas trois de réelles), sur toutes
les variations, et une spec `incorrect` par erreur. Rien d'autre ne change.

Lit l'instantané de prod scripts/questions/tspe-series-convexite-publies/<id8>.json, écrit
scripts/questions/tspe-series-convexite-erreurs/<id8>.json. Après chaque écriture, les messages
attendus des specs sont recopiés tels que le juge les réécrit (`2x` → `2 x`, `t^{3}` → `t^3`) par
un script jetable qui rejoue les specs (journal, « Lot des modèles : écriture »).

Une entrée : E(id8, variation, variables de la spec, réponses justes sous ces variables,
{case: [(réponse du modèle, réponse sous ces variables, message, libellé), …]}).

Usage : python3 docs/wip/questions/series-tspe-convexite-erreurs.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tspe-series-convexite-publies'
SORTIE = 'scripts/questions/tspe-series-convexite-erreurs'

ENTREES = []


def E(id8, vi, variables, justes, cases):
    ENTREES.append((id8, vi, variables, justes, cases))


INF, MINF = '+\\infty', '-\\infty'

# ---------------------------------------------------------------------------------------------
# Partie 1
# ---------------------------------------------------------------------------------------------

M_UOV = 'Tu as calculé $(u\\circ v)$ : dans $(v\\circ u)(k)$, on applique d\'abord $u$, puis $v$.'
M_VOU = 'Tu as calculé $(v\\circ u)$ : dans $(u\\circ v)(k)$, on applique d\'abord $v$, puis $u$.'
E('bc1807a1', 0, {'a': 2, 'b': 1, 'k': 2}, ['25'], {0: [
    ('{{eval:a*k^2+b}}', '9', M_UOV, 'u∘v calculée'),
    ('{{eval:a*k+b}}', '5', 'C\'est seulement $u(k)$ : il faut encore lui appliquer $v$, c\'est-à-dire l\'élever'
     ' au carré.', 'v oubliée'),
    ('{{eval:(a*k)^2+b}}', '17', 'Le carré porte sur tout $u(k)$, pas seulement sur le terme en $k$.',
     'Carré mal placé')]})
E('bc1807a1', 1, {'a': 2, 'b': 1, 'k': 2}, ['9'], {0: [
    ('{{eval:(a*k+b)^2}}', '25', M_VOU, 'v∘u calculée'),
    ('{{eval:(a*k)^2+b}}', '17', 'On calcule d\'abord $v(k)=k^2$, puis on le multiplie par le coefficient : ce'
     ' n\'est pas $(ak)^2$.', 'Carré mal placé'),
    ('{{eval:k^2}}', '4', 'C\'est seulement $v(k)$ : il faut encore lui appliquer $u$.', 'u oubliée')]})
E('bc1807a1', 2, {'c': 3}, ['\\ln(x^2+3)'], {0: [
    ('\\left(\\ln x\\right)^{2}+{{c}}', '(\\ln x)^2+3', 'Tu as calculé $(u\\circ v)(x)$ : ici on applique'
     ' d\'abord $u$, puis $\\ln$.', 'u∘v calculée'),
    ('\\ln\\left(x^{2}\\right)+{{c}}', '\\ln(x^2)+3', 'La constante est dans $u(x)$ : elle reste à l\'intérieur'
     ' du logarithme.', 'Constante sortie')]})

M_A = 'N\'oublie pas de multiplier par la dérivée de $ax+b$, c\'est-à-dire par $a$.'
E('8b599a53', 0, {'a': 2, 'b': -1, 'n': 3}, ['6(2x-1)^2'], {0: [
    ('{{n}}({{eval:a*x+b}})^{ {{eval:n-1}} }', '3(2x-1)^2', M_A, 'a oublié'),
    ('{{eval:n*a}}({{eval:a*x+b}})^{ {{n}} }', '6(2x-1)^3', 'L\'exposant baisse de 1 : la dérivée de $u^n$ est'
     ' $n u\' u^{n-1}$.', 'Exposant non baissé'),
    ('{{a}}({{eval:a*x+b}})^{ {{eval:n-1}} }', '2(2x-1)^2', 'L\'exposant $n$ descend en facteur : ne l\'oublie'
     ' pas.', 'n oublié')]})
for vi, a, b, juste in [(1, 3, 1, '\\frac{3}{2\\sqrt{3x+1}}'), (2, 4, -3, '\\frac{2}{\\sqrt{4x-3}}')]:
    u = f'{a}x{b:+d}'
    E('8b599a53', vi, {'a': a, 'b': b}, [juste], {0: [
        ('\\frac{1}{2\\sqrt{ {{eval:a*x+b}} }}', f'\\frac{{1}}{{2\\sqrt{{{u}}}}}', M_A, 'a oublié'),
        ('\\frac{ {{a}} }{\\sqrt{ {{eval:a*x+b}} }}', f'\\frac{{{a}}}{{\\sqrt{{{u}}}}}', 'La dérivée de'
         ' $\\sqrt{u}$ est $\\dfrac{u\'}{2\\sqrt{u}}$ : il manque le $2$ au dénominateur.', '2 oublié'),
        ('\\frac{ {{a}} }{2\\sqrt{x}}', f'\\frac{{{a}}}{{2\\sqrt{{x}}}}', 'La racine porte sur $ax+b$ tout'
         ' entier, pas sur $x$.', 'Racine de x')]})

M_COPIE_EXP = 'La dérivée de $e^u$ n\'est pas $e^u$ : c\'est $u\' e^u$.'
M_SANS_EXP = 'La dérivée de $e^u$ est $u\' e^u$ : l\'exponentielle reste.'
E('50feeefd', 0, {'a': 2, 'b': -3}, ['4xe^{2x^2-3}'], {0: [
    ('e^{ {{a}}x^{2}{{b;+}} }', 'e^{2x^2-3}', M_COPIE_EXP, 'eᵘ recopiée'),
    ('{{eval:2*a}}x', '4x', M_SANS_EXP, 'eᵘ oubliée'),
    ('{{a}}xe^{ {{a}}x^{2}{{b;+}} }', '2xe^{2x^2-3}', 'La dérivée de $ax^2$ est $2ax$ : il manque le facteur'
     ' $2$.', '2 oublié')]})
M_LN = 'La dérivée de $\\ln u$ est $\\dfrac{u\'}{u}$ : le numérateur est la dérivée de $u$.'
E('50feeefd', 1, {'a': 3, 'b': 2}, ['\\frac{3}{3x+2}'], {0: [
    ('\\dfrac{1}{ {{a}}x{{b;+}} }', '\\frac{1}{3x+2}', M_LN, 'u′ oublié'),
    ('\\dfrac{ {{a}} }{x}', '\\frac{3}{x}', 'Le dénominateur est $u(x)$ tout entier, pas seulement $x$.',
     'Dénominateur x'),
    ('\\dfrac{1}{x}', '\\frac{1}{x}', 'C\'est la dérivée de $\\ln x$ : ici on dérive $\\ln(u)$, donc'
     ' $\\dfrac{u\'}{u}$.', 'Composée oubliée')]})
E('50feeefd', 2, {'c': 4}, ['\\frac{2x}{x^2+4}'], {0: [
    ('\\dfrac{1}{x^{2}+{{c}}}', '\\frac{1}{x^2+4}', M_LN, 'u′ oublié'),
    ('\\dfrac{1}{2x}', '\\frac{1}{2x}', 'Ce n\'est pas $\\dfrac{1}{u\'}$ : la dérivée de $\\ln u$ est'
     ' $\\dfrac{u\'}{u}$.', 'Inverse de u′'),
    ('2x', '2x', 'C\'est seulement $u\'(x)$ : il faut encore le diviser par $u(x)$.', 'u′ seul')]})
M_U2 = 'La dérivée de $u^2$ est $2 u\' u$ : n\'oublie pas $u\'$.'
E('50feeefd', 3, {'a': 3, 'b': -1}, ['6(3x-1)'], {0: [
    ('2\\left({{a}}x{{b;+}}\\right)', '2(3x-1)', M_U2, 'u′ oublié'),
    ('{{a}}\\left({{a}}x{{b;+}}\\right)', '3(3x-1)', 'L\'exposant $2$ descend en facteur : $(u^2)\'=2u\'u$.',
     '2 oublié'),
    ('{{eval:2*a}}', '6', 'C\'est seulement $2u\'$ : il faut encore multiplier par $u(x)$.', 'u oublié')]})
E('50feeefd', 4, {'b': 3}, ['4x(x^2+3)'], {0: [
    ('2\\left(x^{2}{{b;+}}\\right)', '2(x^2+3)', M_U2, 'u′ oublié'),
    ('2x\\left(x^{2}{{b;+}}\\right)', '2x(x^2+3)', 'L\'exposant $2$ descend en facteur : $(u^2)\'=2u\'u$.',
     '2 oublié'),
    ('4x', '4x', 'C\'est seulement $2u\'$ : il faut encore multiplier par $u(x)$.', 'u oublié')]})

E('f52b93c4', 0, {'c': 5}, ['\\frac{x}{\\sqrt{x^2+5}}'], {0: [
    ('\\dfrac{1}{2\\sqrt{x^{2}+{{c}}}}', '\\frac{1}{2\\sqrt{x^2+5}}', 'La dérivée de $\\sqrt{u}$ est'
     ' $\\dfrac{u\'}{2\\sqrt{u}}$ : n\'oublie pas $u\'$.', 'u′ oublié'),
    ('\\dfrac{2x}{\\sqrt{x^{2}+{{c}}}}', '\\frac{2x}{\\sqrt{x^2+5}}', 'Il manque le $2$ du dénominateur :'
     ' $\\dfrac{u\'}{2\\sqrt{u}}$.', '2 oublié'),
    ('\\dfrac{2x}{2\\sqrt{x}}', '\\frac{2x}{2\\sqrt{x}}', 'La racine porte sur $u(x)$ tout entier, pas sur'
     ' $x$.', 'Racine de x')]})
E('f52b93c4', 1, {'b': -1, 'n': 3}, ['6x(x^2-1)^2'], {0: [
    ('{{n}}\\left(x^{2}{{b;+}}\\right)^{ {{eval:n-1}} }', '3(x^2-1)^2', 'La dérivée de $u^n$ est'
     ' $n u\' u^{n-1}$ : n\'oublie pas $u\'$.', 'u′ oublié'),
    ('{{eval:2*n}}x\\left(x^{2}{{b;+}}\\right)^{ {{n}} }', '6x(x^2-1)^3', 'L\'exposant baisse de 1 :'
     ' $n u\' u^{n-1}$.', 'Exposant non baissé'),
    ('2x\\left(x^{2}{{b;+}}\\right)^{ {{eval:n-1}} }', '2x(x^2-1)^2', 'L\'exposant $n$ descend en facteur.',
     'n oublié')]})
E('f52b93c4', 2, {'a': 3, 'b': 1}, ['-3\\sin(3x+1)'], {0: [
    ('{{a}}\\sin\\left({{a}}x{{b;+}}\\right)', '3\\sin(3x+1)', 'La dérivée de $\\cos$ est $-\\sin$ : attention'
     ' au signe.', 'Signe'),
    ('-\\sin\\left({{a}}x{{b;+}}\\right)', '-\\sin(3x+1)', 'N\'oublie pas de multiplier par la dérivée de'
     ' $ax+b$, c\'est-à-dire par $a$.', 'a oublié'),
    ('\\sin\\left({{a}}x{{b;+}}\\right)', '\\sin(3x+1)', 'La dérivée de $\\cos u$ est $-u\' \\sin u$ : le'
     ' signe et le facteur $a$ manquent.', 'Signe et a')]})
E('f52b93c4', 3, {'a': 2}, ['4x\\cos(2x^2)'], {0: [
    ('\\cos\\left({{if:a==1||{{a}}}}x^{2}\\right)', '\\cos(2x^2)', 'La dérivée de $\\sin u$ est'
     ' $u\' \\cos u$ : n\'oublie pas $u\'$.', 'u′ oublié'),
    ('-{{eval:2*a}}x\\cos\\left({{if:a==1||{{a}}}}x^{2}\\right)', '-4x\\cos(2x^2)', 'La dérivée de $\\sin$'
     ' est $\\cos$, sans signe moins.', 'Signe'),
    ('{{a}}x\\cos\\left({{if:a==1||{{a}}}}x^{2}\\right)', '2x\\cos(2x^2)', 'La dérivée de $ax^2$ est $2ax$ :'
     ' il manque le facteur $2$.', '2 oublié')]})

E('806c10f4', 0, {'a': 3, 'b': 5}, ['3'], {0: [
    ('{{eval:a+b}}', '8', 'Quand $x$ tend vers $+\\infty$, $\\dfrac{b}{x^2}$ tend vers $0$, pas vers $b$.',
     'b gardé'),
    (INF, INF, 'Le terme $\\dfrac{b}{x^2}$ tend vers $0$ : la limite est finie.', 'Infini'),
    ('0', '0', 'Seul $\\dfrac{b}{x^2}$ tend vers $0$ ; la constante reste.', 'Constante oubliée')]})
E('806c10f4', 1, {'a': -2, 'b': 4}, ['4'], {0: [
    ('{{eval:a+b}}', '2', 'En $-\\infty$, $e^x$ tend vers $0$, pas vers $1$.', 'eˣ vers 1'),
    ('{{if:a>0|-\\infty|+\\infty}}', INF, 'En $-\\infty$, $e^x$ tend vers $0$ : la limite est finie.',
     'eˣ vers l\'infini'),
    ('0', '0', 'Seul $a e^x$ tend vers $0$ ; la constante reste.', 'Constante oubliée')]})
E('806c10f4', 2, {'a': 2, 'bb': 3}, [INF], {0: [
    ('{{if:a>0|-\\infty|+\\infty}}', MINF, 'Les deux termes tendent vers l\'infini avec le signe de $a$.',
     'Signe')]})
E('806c10f4', 3, {'a': 2, 'b': 3}, [INF], {0: [
    ('{{if:b>0|-\\infty|+\\infty}}', MINF, 'Pour $x>0$ proche de $0$, $\\dfrac{1}{x}$ tend vers $+\\infty$ :'
     ' le signe est celui de $b$.', 'Signe'),
    ('{{a}}', '2', 'En $0$, $\\dfrac{1}{x}$ tend vers l\'infini, pas vers $0$.', '1/x vers 0'),
    ('{{eval:a+b}}', '5', 'En $0$, $\\dfrac{b}{x}$ ne tend pas vers $b$ : il tend vers l\'infini.',
     '1/x vers 1')]})

# ---------------------------------------------------------------------------------------------
# Partie 2
# ---------------------------------------------------------------------------------------------

M_FP = 'C\'est la dérivée $f\'$. Pour $f\'\'$, dérive une seconde fois.'
E('a3fa892a', 0, {'a': 2, 'b': -3, 'c': 1, 'd': 5}, ['12x-6'], {0: [
    ('{{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}', '6x^2-6x+1', M_FP, 'f′ donnée'),
    ('{{eval:6*a}}x{{b;+}}', '12x-3', 'La dérivée de $bx^2$ est $2bx$, puis $2b$ : le facteur $2$ manque.',
     '2b oublié'),
    ('{{eval:6*a}}x{{eval:2*b+c;+}}', '12x-5', 'La dérivée de $cx$ est la constante $c$, dont la dérivée est'
     ' nulle.', 'c gardé')]})
E('a3fa892a', 1, {'a': 1, 'b': 1}, ['(x+3)e^{x}'], {0: [
    ('({{a}}x{{eval:a+b;+}})e^{x}', '(x+2)e^{x}', M_FP, 'f′ donnée'),
    ('{{a}}e^{x}', 'e^{x}', 'Dérive le produit avec $(uv)\'=u\'v+uv\'$ : on ne dérive pas chaque facteur'
     ' séparément.', 'u′v′'),
    ('({{a}}x{{b;+}})e^{x}', '(x+1)e^{x}', 'Ce n\'est pas $f$ : $e^x$ ne change pas, mais le facteur'
     ' $ax+b$, lui, se dérive.', 'f recopiée')]})
E('a3fa892a', 2, {'a': 1, 'b': 3}, ['2-\\frac{3}{x^2}'], {0: [
    ('{{eval:2*a}}+\\frac{ {{b}} }{x^2}', '2+\\frac{3}{x^2}', 'La dérivée de $\\dfrac{1}{x}$ est'
     ' $-\\dfrac{1}{x^2}$ : attention au signe.', 'Signe'),
    ('{{eval:2*a}}x+\\frac{ {{b}} }{x}', '2x+\\frac{3}{x}', M_FP, 'f′ donnée'),
    ('{{eval:2*a}}-\\frac{ {{b}} }{x}', '2-\\frac{3}{x}', 'La dérivée de $\\dfrac{1}{x}$ est'
     ' $-\\dfrac{1}{x^2}$ : le carré manque.', 'Carré oublié')]})
E('a3fa892a', 3, {'a': 3, 'k': 2}, ['18e^{3x}'], {0: [
    ('{{eval:k*a}}e^{ {{a}}x}', '6e^{3x}', M_FP, 'f′ donnée'),
    ('{{eval:a^2}}e^{ {{a}}x}', '9e^{3x}', 'Le coefficient $k$ reste en facteur.', 'k oublié'),
    ('{{eval:2*k*a}}e^{ {{a}}x}', '12e^{3x}', 'On multiplie deux fois par $a$ : cela donne $a^2$, pas $2a$.',
     '2a au lieu de a²')]})

M_AUTRE = 'C\'est l\'intervalle où $f\'\'$ a l\'autre signe : regarde quand $f\'\'\\geqslant 0$ (convexe) ou $f\'\'\\leqslant 0$ (concave).'
E('c4775a3a', 0, {'a': 2, 'b': -6}, ['[3;+\\infty['], {0: [
    ('{{if:a>0|]-\\infty;{{eval:-b/a}}]|[{{eval:-b/a}};+\\infty[}}', ']-\\infty;3]', M_AUTRE, 'Autre côté'),
    ('{{if:a>0|[{{eval:b/a}};+\\infty[|]-\\infty;{{eval:b/a}}]}}', '[-3;+\\infty[', '$ax+b$ s\'annule en'
     ' $-\\dfrac{b}{a}$ : attention au signe.', 'Signe de la racine')]})
E('c4775a3a', 1, {'a': 1, 'b': -3, 'c': 1}, [']-\\infty;1]'], {0: [
    ('{{if:a>0|[{{eval:-b/(3*a)}};+\\infty[|]-\\infty;{{eval:-b/(3*a)}}]}}', '[1;+\\infty[', M_AUTRE,
     'Autre côté'),
    ('{{if:a>0|]-\\infty;{{eval:-b/(6*a)}}]|[{{eval:-b/(6*a)}};+\\infty[}}', ']-\\infty;\\frac{1}{2}]',
     '$f\'\'(x)=6ax+2b$ : la dérivée de $bx^2$ est $2bx$.', '2b oublié')]})
E('c4775a3a', 2, {'p': -1, 'q': 3}, ['[-1;3]'], {0: [
    ('[{{eval:-q}};{{eval:-p}}]', '[-3;1]', '$(x-p)(x-q)$ s\'annule en $p$ et en $q$ : attention aux'
     ' signes.', 'Signes des racines')]})
E('c4775a3a', 3, {'a': 1}, ['[-3;+\\infty['], {0: [
    (']-\\infty;{{eval:-a-2}}]', ']-\\infty;-3]', M_AUTRE, 'Autre côté'),
    ('[{{eval:a+2}};+\\infty[', '[3;+\\infty[', '$x+a+2$ s\'annule en $-a-2$ : attention au signe.',
     'Signe de la racine'),
    ('[{{eval:-a}};+\\infty[', '[-1;+\\infty[', 'C\'est là que $f$ s\'annule. La convexité dépend du signe'
     ' de $f\'\'$.', 'Racine de f')]})

M_RACF1 = 'C\'est là que $f\'$ s\'annule. Le point d\'inflexion est là où $f\'\'$ change de signe.'
E('08f9ad7b', 0, {'a': 1, 'b': -6, 'c': 0, 'd': 1}, ['2'], {0: [
    ('{{eval:b/(3*a)}}', '-2', '$f\'\'(x)=6ax+2b$ s\'annule en $-\\dfrac{b}{3a}$ : attention au signe.',
     'Signe'),
    ('{{eval:-b/(6*a)}}', '1', '$f\'\'(x)=6ax+2b$ : la dérivée de $bx^2$ est $2bx$, puis $2b$.', '2b oublié'),
    ('{{eval:-b/(2*a)}}', '3', 'C\'est la formule du sommet d\'une parabole. Calcule $f\'\'$ et cherche où elle'
     ' s\'annule.', 'Sommet de parabole')]})
E('08f9ad7b', 1, {'p': 1, 'q': -2}, ['-2'], {0: [
    ('{{p}}', '1', 'En $p$, le facteur $(x-p)^2$ s\'annule sans changer de signe : ce n\'est pas un point'
     ' d\'inflexion.', 'Racine double'),
    ('{{eval:-q}}', '2', '$x-q$ s\'annule en $q$ : attention au signe.', 'Signe')]})
E('08f9ad7b', 2, {'a': 1, 'b': 1}, ['1'], {0: [
    ('{{eval:(a-b)/a}}', '0', M_RACF1, 'Racine de f′'),
    ('{{eval:-b/a}}', '-1', 'C\'est là que $f$ s\'annule. Cherche où $f\'\'$ change de signe.', 'Racine de f'),
    ('{{eval:-(2*a+b)/a}}', '-3', 'La dérivée de $e^{-x}$ est $-e^{-x}$ : attention au signe en dérivant.',
     'Signe de e^(−x)')]})

M_ZERO_FP = 'C\'est là que $f\'$ s\'annule (un extremum de $f$). Un point d\'inflexion est un extremum de $f\'$.'
E('9102bbb0', 0, {'h': 1, 'm': 2, 's': 1}, ['1'], {0: [
    ('{{eval:h-m}}', '-1', M_ZERO_FP, 'Zéro de f′'),
    ('{{eval:h+m}}', '3', M_ZERO_FP, 'Zéro de f′ (droite)'),
    ('{{eval:-s*m^2/2}}', '-2', 'C\'est l\'ordonnée du sommet. On demande son abscisse.', 'Ordonnée')]})
E('9102bbb0', 1, {'h': 0, 's': 1}, ['-1', '1'], {
    0: [('{{h}}', '0', M_ZERO_FP, 'Zéro de f′'),
        ('{{eval:h+1}}', '1', 'Donne d\'abord la plus petite abscisse.', 'Ordre')],
    1: [('{{h}}', '0', M_ZERO_FP, 'Zéro de f′'),
        ('{{eval:h-1}}', '-1', 'Donne ensuite la plus grande abscisse.', 'Ordre')]})

M_SOMMET2 = 'C\'est le sommet de la courbe de $f\'\'$. Les points d\'inflexion sont là où $f\'\'$ s\'annule en changeant de signe.'
E('5ffe398a', 0, {'h': 0, 'm': 2, 's': 1}, ['-2', '2'], {
    0: [('{{h}}', '0', M_SOMMET2, 'Sommet de f″'),
        ('{{eval:h+m}}', '2', 'Donne d\'abord la plus petite abscisse.', 'Ordre')],
    1: [('{{h}}', '0', M_SOMMET2, 'Sommet de f″'),
        ('{{eval:h-m}}', '-2', 'Donne ensuite la plus grande abscisse.', 'Ordre')]})
E('5ffe398a', 1, {'a': -1, 'b': 1, 's': 1}, ['1'], {0: [
    ('2', '2', 'Là où la courbe de $f\'\'$ touche l\'axe sans le traverser, $f\'\'$ ne change pas de signe :'
     ' ce n\'est pas un point d\'inflexion.', 'Racine double comptée')]})

E('aa8e1716', 1, {}, ['0'], {0: [
    ('1', '1', 'Remplace $x$ par $a$ dans $g(x)=f(x)-f\'(a)(x-a)-f(a)$ : le terme $(x-a)$ devient nul.',
     'Un'),
    ('f(a)', 'f(a)', 'On retranche aussi $f(a)$ : $g(a)=f(a)-0-f(a)$.', 'f(a) oublié')]})

M_AN = 'On dérive $N$ fois : le facteur $a$ sort à chaque fois, on obtient $a^N$.'
E('9a8bf09c', 0, {'N': 5, 'a': -2}, ['-32'], {0: [
    ('{{eval:N*a}}', '-10', M_AN, 'N × a'),
    ('{{eval:a^(N-1)}}', '16', 'Compte bien : $f\'$ a déjà le facteur $a$, $f^{(N)}$ a le facteur $a^N$.',
     'Une dérivée de moins'),
    ('{{eval:abs(a)^N}}', '32', 'Le signe de $a$ compte : $a^N$ est négatif si $a<0$ et $N$ impair.',
     'Signe')]})
E('9a8bf09c', 1, {'N': 7, 'b': -3}, ['4'], {0: [
    ('{{eval:b+N-1}}', '3', 'Chaque dérivée ajoute $1$ : $f^{(N)}(x)=(x+b+N)e^x$.', 'Une dérivée de moins'),
    ('{{N}}', '7', 'Le terme $b$ reste : $f^{(N)}(x)=(x+b+N)e^x$.', 'b oublié'),
    ('{{eval:b+1}}', '-2', 'C\'est $f\'$ : on dérive $N$ fois, chaque fois on ajoute $1$.', 'f′ seule')]})
E('9a8bf09c', 2, {'N': 4}, ['24', '5'], {
    0: [('{{eval:(-1)^N*N}}', '4', 'Les facteurs se multiplient : $1\\times 2\\times\\cdots\\times N=N!$.',
         'N au lieu de N!'),
        ('{{eval:(-1)^(N+1)*factorial(N)}}', '-24', 'Chaque dérivée change le signe : on obtient $(-1)^N$.',
         'Signe'),
        ('{{eval:(-1)^N*factorial(N+1)}}', '120', 'Une dérivée de trop : le numérateur est $(-1)^N N!$.',
         '(N + 1)!')],
    1: [('{{N}}', '4', 'L\'exposant augmente de 1 à chaque dérivée : $x^{N+1}$.', 'Exposant N'),
        ('{{eval:N-1}}', '3', 'En dérivant $\\dfrac{1}{x^k}$, l\'exposant augmente : $x^{N+1}$.',
         'Exposant N − 1')]})

E('fdbc6cb0', 1, {'k': 4}, ['\\frac{3}{5}'], {0: [
    ('{{eval:k/(k+1)}}', '\\frac{4}{5}', 'L\'intégrale est multipliée par $2$ : $G=1-2\\times\\dfrac{1}{k+1}$.',
     '2 oublié'),
    ('{{eval:1/(k+1)}}', '\\frac{1}{5}', 'C\'est l\'intégrale de $L$ : $G=1-2\\displaystyle\\int_0^1 L$.',
     'Intégrale seule')]})
E('fdbc6cb0', 2, {'p': 2, 'q': 4}, ['\\frac{1}{6}'], {0: [
    ('{{eval:1-p/(3*q)-(q-p)/(2*q)}}', '\\frac{7}{12}', 'L\'intégrale est multipliée par $2$ :'
     ' $G=1-2\\displaystyle\\int_0^1 L$.', '2 oublié'),
    ('{{eval:p/(3*q)+(q-p)/(2*q)}}', '\\frac{5}{12}', 'C\'est l\'intégrale de $L$ : $G=1-2\\displaystyle'
     '\\int_0^1 L$.', 'Intégrale seule'),
    ('{{eval:p/q}}', '\\frac{1}{2}', 'C\'est le coefficient de $x^2$ : il faut calculer l\'intégrale.',
     'Coefficient')]})

E('8ce83078', 2, {'m': 5}, ['10', '5'], {
    0: [('{{m}}', '5', 'Avec $a=x$ et $b=\\dfrac{m^2}{x}$ : $\\dfrac{a+b}{2}\\geqslant\\sqrt{ab}=m$, donc'
         ' $a+b\\geqslant 2m$.', 'm au lieu de 2m'),
        ('{{eval:m^2}}', '25', 'On applique l\'inégalité à $x$ et $\\dfrac{m^2}{x}$ : leur produit vaut $m^2$, sa'
         ' racine $m$.', 'Racine oubliée'),
        ('{{eval:2*m^2}}', '50', 'La racine du produit $x\\times\\dfrac{m^2}{x}$ est $m$, pas $m^2$.',
         '2m²')],
    1: [('{{eval:m^2}}', '25', 'L\'égalité a lieu quand $x=\\dfrac{m^2}{x}$, c\'est-à-dire $x^2=m^2$.',
         'm²'),
        ('{{eval:2*m}}', '10', 'C\'est la valeur minimale de $f$ : l\'égalité a lieu pour $x=m$.',
         'Minimum')]})

# ---------------------------------------------------------------------------------------------
# Préparation (1re spé)
# ---------------------------------------------------------------------------------------------

for vi, b, juste in [(0, 9, '-\\frac{9}{x^2}')]:
    E('74d77343', vi, {'b': b}, [juste], {0: [
        ('\\frac{ {{b}} }{x^2}', '\\frac{9}{x^2}', 'La dérivée de $\\dfrac{1}{x}$ est $-\\dfrac{1}{x^2}$ :'
         ' attention au signe.', 'Signe'),
        ('-\\frac{ {{b}} }{x}', '-\\frac{9}{x}', 'La dérivée de $\\dfrac{1}{x}$ est $-\\dfrac{1}{x^2}$ : le carré'
         ' manque.', 'Carré oublié'),
        ('-\\frac{1}{x^2}', '-\\frac{1}{x^2}', 'Le coefficient reste en facteur.', 'Coefficient oublié')]})
E('74d77343', 1, {'k': 3}, ['\\frac{3}{2\\sqrt{x}}'], {0: [
    ('\\frac{ {{k}} }{\\sqrt{x}}', '\\frac{3}{\\sqrt{x}}', 'La dérivée de $\\sqrt{x}$ est'
     ' $\\dfrac{1}{2\\sqrt{x}}$ : le $2$ manque.', '2 oublié'),
    ('\\frac{1}{2\\sqrt{x}}', '\\frac{1}{2\\sqrt{x}}', 'Le coefficient reste en facteur.', 'Coefficient oublié'),
    ('\\frac{ {{k}} }{2x}', '\\frac{3}{2x}', 'La dérivée de $\\sqrt{x}$ est $\\dfrac{1}{2\\sqrt{x}}$ : la'
     ' racine reste.', 'Racine oubliée')]})
E('74d77343', 2, {'k': 4, 'n': 5}, ['20x^4'], {0: [
    ('{{eval:k*n}}x^{ {{n}} }', '20x^5', 'L\'exposant baisse de 1 : la dérivée de $x^n$ est $nx^{n-1}$.',
     'Exposant non baissé'),
    ('{{k}}x^{ {{eval:n-1}} }', '4x^4', 'L\'exposant $n$ descend en facteur.', 'n oublié'),
    ('{{n}}x^{ {{eval:n-1}} }', '5x^4', 'Le coefficient reste en facteur.', 'Coefficient oublié')]})
E('74d77343', 3, {'b': -3, 'k': 5}, ['5'], {0: [
    ('{{k}}x', '5x', 'La dérivée de $kx$ est $k$ : le $x$ disparaît.', 'x gardé'),
    ('{{eval:k+b}}', '2', 'La dérivée d\'une constante est nulle.', 'Constante gardée'),
    ('{{k}}x{{b;+}}', '5x-3', 'Ce n\'est pas $f$ : dérive chaque terme.', 'f recopiée')]})
E('74d77343', 4, {'b': -7}, ['\\frac{7}{x^2}'], {0: [
    ('-\\frac{ {{eval:-b}} }{x^2}', '-\\frac{7}{x^2}', 'La dérivée de $\\dfrac{1}{x}$ est $-\\dfrac{1}{x^2}$ :'
     ' avec un coefficient négatif, le résultat est positif.', 'Signe'),
    ('\\frac{ {{eval:-b}} }{x}', '\\frac{7}{x}', 'La dérivée de $\\dfrac{1}{x}$ est $-\\dfrac{1}{x^2}$ : le carré'
     ' manque.', 'Carré oublié'),
    ('\\frac{1}{x^2}', '\\frac{1}{x^2}', 'Le coefficient reste en facteur.', 'Coefficient oublié')]})
E('74d77343', 5, {'k': 5}, ['-\\frac{5}{2\\sqrt{x}}'], {0: [
    ('\\frac{ {{k}} }{2\\sqrt{x}}', '\\frac{5}{2\\sqrt{x}}', 'Le signe moins du coefficient reste.', 'Signe'),
    ('-\\frac{ {{k}} }{\\sqrt{x}}', '-\\frac{5}{\\sqrt{x}}', 'La dérivée de $\\sqrt{x}$ est'
     ' $\\dfrac{1}{2\\sqrt{x}}$ : le $2$ manque.', '2 oublié'),
    ('-\\frac{1}{2\\sqrt{x}}', '-\\frac{1}{2\\sqrt{x}}', 'Le coefficient reste en facteur.',
     'Coefficient oublié')]})

M_UPVP = 'La dérivée d\'un produit n\'est pas le produit des dérivées : $(uv)\'=u\'v+uv\'$.'
E('8997f7c6', 0, {'a': 2, 'b': 3, 'c': -1}, ['6x^2+6x-2'], {0: [
    ('{{eval:2*a}}x', '4x', M_UPVP, 'u′v′'),
    ('{{a}}x^2{{eval:a*c;+}}', '2x^2-2', 'Il manque le terme $uv\'$ : $(uv)\'=u\'v+uv\'$.', 'uv′ oublié'),
    ('{{eval:2*a}}x^2{{eval:2*b;+}}x', '4x^2+6x', 'Il manque le terme $u\'v$ : $(uv)\'=u\'v+uv\'$.',
     'u′v oublié')]})
E('8997f7c6', 1, {'a': 2}, ['3\\sqrt{x}'], {0: [
    ('\\frac{ {{a}} }{2\\sqrt{x}}', '\\frac{2}{2\\sqrt{x}}', M_UPVP, 'u′v′'),
    ('{{a}}\\sqrt{x}', '2\\sqrt{x}', 'Il manque le terme $uv\'$ : $(uv)\'=u\'v+uv\'$.', 'uv′ oublié'),
    ('{{eval:a/2}}\\sqrt{x}', '\\sqrt{x}', 'Il manque le terme $u\'v$ : $(uv)\'=u\'v+uv\'$.', 'u′v oublié')]})
E('8997f7c6', 2, {'a': 2, 'b': 3}, ['\\frac{6x+3}{2\\sqrt{x}}'], {0: [
    ('\\frac{ {{a}} }{2\\sqrt{x}}', '\\frac{2}{2\\sqrt{x}}', M_UPVP, 'u′v′'),
    ('{{a}}\\sqrt{x}', '2\\sqrt{x}', 'Il manque le terme $uv\'$ : $(uv)\'=u\'v+uv\'$.', 'uv′ oublié'),
    ('\\frac{ {{a}}x{{b;+}} }{2\\sqrt{x}}', '\\frac{2x+3}{2\\sqrt{x}}', 'Il manque le terme $u\'v$ :'
     ' $(uv)\'=u\'v+uv\'$.', 'u′v oublié')]})

M_UPSURVP = 'La dérivée d\'un quotient n\'est pas le quotient des dérivées : $\\left(\\dfrac{u}{v}\\right)\'=\\dfrac{u\'v-uv\'}{v^2}$.'
M_NUM = 'Au numérateur, c\'est $u\'v-uv\'$, dans cet ordre : attention au signe.'
M_CARRE = 'Le dénominateur est $v^2$ : le carré manque.'
E('f1440b52', 0, {'a': 3, 'b': 1, 'c': 2, 'd': 5}, ['\\frac{13}{(2x+5)^2}'], {0: [
    ('\\frac{ {{eval:b*c-a*d}} }{({{c}}x{{eval:d;+}})^2}', '\\frac{-13}{(2x+5)^2}', M_NUM, 'Signe'),
    ('\\frac{ {{eval:a*d-b*c}} }{ {{c}}x{{eval:d;+}} }', '\\frac{13}{2x+5}', M_CARRE, 'Carré oublié'),
    ('\\frac{ {{a}} }{ {{c}} }', '\\frac{3}{2}', M_UPSURVP, 'u′/v′')]})
E('f1440b52', 1, {'a': 2, 'b': 5, 'c': 3, 'd': 1}, ['-\\frac{13}{(3x+1)^2}'], {0: [
    ('\\frac{ {{eval:b*c-a*d}} }{({{c}}x{{eval:d;+}})^2}', '\\frac{13}{(3x+1)^2}', M_NUM, 'Signe'),
    ('-\\frac{ {{eval:b*c-a*d}} }{ {{c}}x{{eval:d;+}} }', '-\\frac{13}{3x+1}', M_CARRE, 'Carré oublié'),
    ('\\frac{ {{a}} }{ {{c}} }', '\\frac{2}{3}', M_UPSURVP, 'u′/v′')]})
E('f1440b52', 2, {'a': 3, 'b': 2}, ['\\frac{x^2+4x-3}{(x+2)^2}'], {0: [
    ('\\frac{-x^2{{eval:-2*b;+}}x{{a;+}} }{(x{{eval:b;+}})^2}', '\\frac{-x^2-4x+3}{(x+2)^2}', M_NUM, 'Signe'),
    ('\\frac{x^2{{eval:2*b;+}}x{{eval:-a;+}} }{x{{eval:b;+}} }', '\\frac{x^2+4x-3}{x+2}', M_CARRE,
     'Carré oublié'),
    ('2x', '2x', M_UPSURVP, 'u′/v′')]})

M_FA_FPA = 'Tu as échangé $f(a)$ et $f\'(a)$ : $f(a)$ est l\'image, $f\'(a)$ le nombre dérivé.'
M_Y_A = 'L\'équation est $y=f\'(a)(x-a)+f(a)$ : n\'oublie pas le $-a$.'
M_Y_ECH = 'Le coefficient directeur est $f\'(a)$, pas $f(a)$ : $y=f\'(a)(x-a)+f(a)$.'
M_Y_SIGNE = 'En développant $f\'(a)(x-a)$, on obtient $f\'(a)x-af\'(a)$ : attention au signe.'
E('05387201', 0, {'a': 2, 'c': 4, 'm': 2, 'n': -3, 'fa': 6, 'fpa': 5}, ['6', '5', '5x-4'], {
    0: [('{{fpa}}', '5', M_FA_FPA, 'f′(a) donné'),
        ('{{eval:m*a^2+n*a}}', '2', 'N\'oublie pas la constante de $f(x)$.', 'Constante oubliée'),
        ('{{eval:m*a^2-n*a+c}}', '18', 'Attention au signe du terme $n\\times a$.', 'Signe de na')],
    1: [('{{fa}}', '6', M_FA_FPA, 'f(a) donné'),
        ('{{eval:m*a+n}}', '1', 'La dérivée de $x^2$ est $2x$ : le $2$ manque.', '2 oublié'),
        ('{{eval:2*m*a}}', '8', 'La dérivée de $nx$ est $n$ : ne l\'oublie pas.', 'n oublié')],
    2: [('{{fpa}}x{{fa;+}}', '5x+6', M_Y_A, '−a oublié'),
        ('{{fa}}x{{eval:fpa-fa*a;+}}', '6x-7', M_Y_ECH, 'f et f′ échangés'),
        ('{{fpa}}x{{eval:fa+fpa*a;+}}', '5x+16', M_Y_SIGNE, 'Signe')]})
E('05387201', 1, {'a': 2, 'c': 5, 'm': 1, 'q': -2, 'fa': 9, 'fpa': 10}, ['9', '10', '10x-11'], {
    0: [('{{fpa}}', '10', M_FA_FPA, 'f′(a) donné'),
        ('{{eval:m*a^3+q*a}}', '4', 'N\'oublie pas la constante de $f(x)$.', 'Constante oubliée'),
        ('{{eval:3*m*a+q*a+c}}', '7', 'Calcule $a^3$, pas $3a$.', 'a³ = 3a')],
    1: [('{{fa}}', '9', M_FA_FPA, 'f(a) donné'),
        ('{{eval:3*m*a+q}}', '4', 'La dérivée de $x^3$ est $3x^2$ : le carré manque.', 'Carré oublié'),
        ('{{eval:3*m*a^2}}', '12', 'La dérivée de $qx$ est $q$ : ne l\'oublie pas.', 'q oublié')],
    2: [('{{fpa}}x{{fa;+}}', '10x+9', M_Y_A, '−a oublié'),
        ('{{fa}}x{{eval:fpa-fa*a;+}}', '9x-8', M_Y_ECH, 'f et f′ échangés'),
        ('{{fpa}}x{{eval:fa+fpa*a;+}}', '10x+29', M_Y_SIGNE, 'Signe')]})


# ---------------------------------------------------------------------------------------------

def main():
    os.makedirs(SORTIE, exist_ok=True)
    par_id = {}
    for e in ENTREES:
        par_id.setdefault(e[0], []).append(e)
    total = 0
    for id8, entrees in sorted(par_id.items()):
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        m = copy.deepcopy(m)
        for _, vi, variables, justes, cases in entrees:
            blanks = m['variations'][vi]['blanks']
            for ci, erreurs in cases.items():
                deja = blanks[ci].setdefault('expectedErrors', [])
                if deja:
                    raise SystemExit(f'{id8} v{vi} case {ci} : erreurs déjà prévues')
                for tmpl, conc, msg, label in erreurs:
                    deja.append({'answer': tmpl, 'message': msg, 'label': label})
                    answers = list(justes)
                    answers[ci] = conc
                    m['testSpecs'].append({
                        'description': f'v{vi} : erreur prévue « {label} »', 'variationIndex': vi,
                        'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
                    total += 1
            m['testSpecs'].append({
                'description': f'v{vi} : réponse juste sous les variables des erreurs', 'variationIndex': vi,
                'variables': {k: str(v) for k, v in variables.items()}, 'answers': list(justes),
                'expected': {'status': 'correct'}})
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(par_id), 'modèles,', total, 'erreurs prévues →', SORTIE)


main()
