"""Écrit les 10 modèles neufs du groupe « Inéquations avec un produit » (objectifs 8 à 12).

Usage : python3 docs/wip/questions/objectifs-2de-signes/g2.py scripts/questions/2de-objectifs-signes-produit
"""
import sys

from socle import *  # noqa: F403
from socle import CPQ, PQ, SYMB, XX, Cas, Facteur, carre, erreurs_solutions, etapes, moins, plus, retro, v

modele = groupe2(sys.argv[1], TS)
JP = {'p': -2, 'g': 5}
A1, B1 = plus('1', 'p', 0), plus('1', 'q', 1)
A_, B_ = moins('1', 'p', 0), moins('1', 'q', 1)


def pq(num, den=()):
    return Cas(['p', 'q'], num, den)


def conclusion(c, s):
    signe = 'négatif' if s < 2 else 'positif'
    zero = ' ou nul' if s % 2 else ''
    return f'On lit où $f(x)$ est {signe}{zero} : $S={c.solutions(s, beau=True)}$.'


# --- 8. Lire dans un tableau --------------------------------------------------------------------------------------------------
H8 = 'Pour l\'équation, cherche les $0$ de la ligne. Pour l\'inéquation, cherche les $+$ ou les $-$, puis choisis chaque crochet.'


def lire(c, s):
    zeros = [v(x) for x, m in zip(c.xs, c.marques) if m == 'z']
    toutes = '\\{ %s \\}' % ' ; '.join(v(x) for x in c.xs)
    juste = '\\{ %s \\}' % ' ; '.join(zeros)
    e1 = [err(toutes, 'Valeur interdite', 'Sous la double barre, $f(x)$ n\'existe pas : cette valeur n\'est pas solution.')] if c.den else [err('\\{ %s \\}' % v(c.xs[0]), 'Une solution oubliée', 'La ligne porte un $0$ sous deux valeurs.')]
    fin = [f'$f(x)=0$ : la ligne porte un $0$ sous {" et sous ".join("$%s$" % z for z in zeros)}' + (', la double barre marque une valeur interdite.' if c.den else '.')]
    return variation('Voici le tableau de signes d\'une fonction $f$.\n\n%s\n\nL\'ensemble des solutions de $f(x)=0$ est $?$.\n\nL\'ensemble des solutions de $f(x)%s0$ est $?$.' % (c.tableau(seule=True), SYMB[s]), PQ,
                     [ens(juste, e1), ens(c.solutions(s), erreurs_solutions(c, s, racines=False))], fin + [conclusion(c, s).replace('On lit où', f'$f(x){SYMB[s]}0$ : on lit où')], H8, CPQ)


T8 = 'Lire les solutions dans un tableau de signes'
modele('O8a-lire-tableau', T8 + ' : cas 1', 'La ligne ne porte que des 0.', '2-450',
       [lire(pq([A1, B_]), 2), lire(pq([A1, B1]), 3), lire(pq([A1, B_]), 0), lire(pq([A1, B1]), 1)], [JP] * 4, delay=90)
modele('O8b-lire-tableau', T8 + ' : cas 2', 'La ligne porte un 0 et une double barre.', '2-451',
       [lire(pq([A1], [B_]), 3), lire(pq([B1], [A1]), 1), lire(pq([B1], [A1]), 3), lire(pq([A1], [B_]), 1)], [JP] * 4, delay=90)

# --- 9 et 10. Résoudre avec un produit ---------------------------------------------------------------------------------------
H9 = 'Dresse le tableau de signes du produit, puis lis les intervalles qui conviennent. Pour les crochets, l\'inégalité est-elle stricte ?'


def resoudre(c, s, variables, hint, conditions=None, tex=None, second='0', avant=(), autres=(), racines=True):
    """`$$expression s 0$$`, S = ? ; `autres` : erreurs propres à la question, en tête."""
    return variation('$$%s%s%s$$\n\n$S=?$' % (tex or c.tex, SYMB[s], second), variables, [ens(c.solutions(s), list(autres) + erreurs_solutions(c, s, racines))],
                     list(avant) + etapes(c, nommer=True) + [conclusion(c, s)], hint, conditions)


AA, AC = [var('a', '2..4')], [var('a', '2..4'), var('c', '2..4')]
J9 = {'a': 2, 'c': 3, 'p': -2, 'g': 5}
T9 = 'Résoudre une inéquation produit'
modele('O9a-un-intervalle', T9 + ' : cas 1', 'La solution est un seul intervalle.', '2-450',
       [resoudre(pq([plus('a', 'p', 0), B1]), 0, AA + PQ, H9, CPQ), resoudre(pq([B1, plus('a', 'p', 0)]), 1, AA + PQ, H9, CPQ),
        resoudre(pq([plus('a', 'p', 0), moins('c', 'q', 1)]), 2, AC + PQ, H9, CPQ), resoudre(pq([moins('a', 'p', 0), B1]), 3, AA + PQ, H9, CPQ)],
       [{k: x for k, x in J9.items() if k != 'c'}] * 2 + [J9, {k: x for k, x in J9.items() if k != 'c'}], consigne=RESOUS, delay=150)
modele('O9b-reunion', T9 + ' : cas 2', 'La solution est une réunion de deux intervalles.', '2-450',
       [resoudre(pq([plus('a', 'p', 0), B1]), 2, AA + PQ, H9, CPQ), resoudre(pq([B1, plus('a', 'p', 0)]), 3, AA + PQ, H9, CPQ),
        resoudre(pq([plus('a', 'p', 0), moins('c', 'q', 1)]), 0, AC + PQ, H9, CPQ), resoudre(pq([moins('a', 'p', 0), B1]), 1, AA + PQ, H9, CPQ)],
       [{k: x for k, x in J9.items() if k != 'c'}] * 2 + [J9, {k: x for k, x in J9.items() if k != 'c'}], consigne=RESOUS, delay=150)

T10 = 'Résoudre une inéquation avec un carré ou trois facteurs'
M_CARRE = 'Un carré n\'est jamais négatif, mais il peut être nul : regarde la valeur qui l\'annule.'
H10 = 'Un carré n\'est jamais négatif : que se passe-t-il pour la valeur qui l\'annule ? Trois facteurs : une ligne pour chacun.'


def carree(c, s, faux):
    """`faux` : la réponse qui oublie la valeur annulant le carré."""
    r = resoudre(c, s, PQ, H10, CPQ, autres=[err(faux, 'Valeur qui annule le carré', M_CARRE)], racines=False)
    r['blanks'][0]['expectedErrors'] = [e for i, e in enumerate(r['blanks'][0]['expectedErrors']) if e['answer'] not in [x['answer'] for x in r['blanks'][0]['expectedErrors'][:i]]]
    return r


modele('O10a-carre', T10 + ' : cas 1', 'Un facteur au carré.', '2-450',
       [carree(pq([carre(B1), A1]), 1, ']-\\infty;{{p}}]'), carree(pq([carre(B1), A1]), 2, ']{{p}};+\\infty['), carree(pq([carre(B1), A_]), 3, ']-\\infty;{{p}}]'), carree(pq([carre(A1), B1]), 0, ']-\\infty;{{q}}[')],
       [JP] * 4, consigne=RESOUS, delay=180)
PQR = [var('p', '-8..-2'), var('q', '1..4'), var('h', '1..4'), var('r', 'eval:q+h')]


def trois(xs, num, s, variables, conditions=None):
    return resoudre(Cas(xs, num), s, variables, H10, conditions)


R3 = ['p', 'q', 'r']
P3, Q3, S3 = plus('1', 'p', 0), plus('1', 'q', 1), plus('1', 'r', 2)
X0 = [var('p', '-8..-1'), var('q', '1..8')]
CX = ['p+q != 0']
modele('O10b-trois-facteurs', T10 + ' : cas 2', 'Trois facteurs.', '2-450',
       [trois(['p', '0', 'q'], [XX(1), plus('1', 'q', 2), P3], 2, X0, CX), trois(['p', '0', 'q'], [XX(1), P3, retro('1', 'q', 2)], 3, X0, CX),
        trois(R3, [Q3, P3, S3], 1, PQR, ['p+r != 0', 'p+q != 0']), trois(R3, [P3, retro('1', 'q', 1), S3], 0, PQR, ['p+r != 0', 'p+q != 0'])],
       [{'p': -5, 'q': 2}, {'p': -5, 'q': 2}, {'p': -4, 'q': 1, 'h': 2}, {'p': -4, 'q': 1, 'h': 2}], consigne=RESOUS, delay=180)

# --- 11. Se ramener à un produit ---------------------------------------------------------------------------------------------
H11 = 'Passe tout du même côté pour comparer à $0$, factorise, puis dresse un tableau de signes.'
T11 = 'Résoudre une inéquation en factorisant'
M_X = 'Tu as divisé par $x$ sans connaître son signe : passe tout d\'un côté et factorise.'
M_PAR = 'Tu as divisé par la parenthèse sans connaître son signe : passe tout d\'un côté et factorise.'
M_RAC = 'Il manque une partie des solutions : un carré peut aussi venir d\'un nombre négatif.'


def ramener(gauche, droite, s, c, faux, nom, message, variables, conditions=None, reduit=None):
    return resoudre(c, s, variables, H11, conditions, tex=gauche, second=droite, avant=[f'On passe tout à gauche : ${reduit or gauche + "-" + droite}{SYMB[s]}0$.', f'On factorise : ${c.tex}{SYMB[s]}0$.'],
                    autres=[err(faux, nom, message)], racines=False)


K = [var('k', '2..9')]
XK, XKN = Cas(['0', 'k'], [XX(0), plus('1', 'k', 1)]), Cas(['-k', '0'], [XX(1), Facteur('x+{{k}}', 0)])
modele('O11a-x-en-facteur', T11 + ' : cas 1', 'x en facteur.', '2-450',
       [ramener('x^2', '{{k}}x', 2, XK, ']{{k}};+\\infty[', 'Division par x', M_X, K), ramener('x^2', '{{k}}x', 1, XK, ']-\\infty;{{k}}]', 'Division par x', M_X, K),
        ramener('x^2', '-{{k}}x', 3, XKN, '[-{{k}};+\\infty[', 'Division par x', M_X, K, reduit='x^2+{{k}}x'),
        ramener('{{a}}x^2', '{{eval:a*k}}x', 0, Cas(['0', 'k'], [Facteur('{{a}}x', 0), plus('1', 'k', 1)]), ']-\\infty;{{k}}[', 'Division par x', M_X, [var('a', '2..5')] + K)],
       [{'k': 3}, {'k': 4}, {'k': 5}, {'a': 2, 'k': 3}], consigne=RESOUS, delay=180)

# (x - m)(x + b) contre k(x - m) : (x - m)(x + b - k), l'autre valeur est n = k - b.
VM = PQ + [var('k', '2..9')]


def commune(m, n, s, faux):
    c = pq([A1 if m == 'p' else B1, B1 if m == 'p' else A1])
    f = f'(x{{{{eval:-{m};+}}}})'
    g, d = f + '(x{{eval:k-%s;+}})' % n, '{{k}}' + f
    r = ramener(g, d, s, c, faux, 'Division par la parenthèse', M_PAR, VM, CPQ + ['k-p != 0', 'k-q != 0'])
    # étape intermédiaire : le facteur commun apparaît
    r['correction']['steps'][1] = f'La parenthèse ${f[1:-1]}$ est en facteur : ${f}[(x{{{{eval:k-{n};+}}}})-{{{{k}}}}]{SYMB[s]}0$, soit ${f}(x{{{{eval:-({n});+}}}}){SYMB[s]}0$.'
    return r


JM = {'p': -2, 'g': 3, 'k': 4}
modele('O11b-parenthese-en-facteur', T11 + ' : cas 2', 'Une parenthèse en facteur.', '2-450',
       [commune('q', 'p', 2, ']{{p}};+\\infty['), commune('p', 'q', 0, ']-\\infty;{{q}}['), commune('p', 'q', 3, '[{{q}};+\\infty['), commune('q', 'p', 1, ']-\\infty;{{p}}]')], [JM] * 4, consigne=RESOUS, delay=180)

# (x + b)² contre k² : valeurs -b-k et -b+k.
VB = [var('b', '1..9;±'), var('k', '2..9')]
CB = ['k-b != 0', 'k+b != 0']


def carres(s, faux):
    c = Cas(['-b-k', '-b+k'], [Facteur('x{{eval:b-k;+}}', 1), Facteur('x{{eval:b+k;+}}', 0)])
    r = ramener('(x{{b;+}})^2', '{{eval:k^2}}', s, c, faux, 'Une partie oubliée', M_RAC, VB, CB)
    r['correction']['steps'][1] = f'On factorise une différence de deux carrés : $[(x{{{{b;+}}}})-{{{{k}}}}][(x{{{{b;+}}}})+{{{{k}}}}]{SYMB[s]}0$, soit ${c.tex}{SYMB[s]}0$.'
    return r


modele('O11c-difference-de-carres', T11 + ' : cas 3', 'Une différence de deux carrés.', '2-450',
       [carres(0, ']-\\infty;{{eval:k-b}}['), carres(1, ']-\\infty;{{eval:k-b}}]'), carres(2, ']{{eval:k-b}};+\\infty['), carres(3, '[{{eval:k-b}};+\\infty[')], [{'b': 1, 'k': 3}, {'b': -2, 'k': 5}, {'b': 1, 'k': 3}, {'b': -2, 'k': 5}], consigne=RESOUS, delay=180)

# --- 12. Un problème ----------------------------------------------------------------------------------------------------------
H12 = 'Traduis la question par une inéquation, passe tout d\'un côté et mets $x$ (ou $t$) en facteur. Quelles valeurs ont un sens ici ?'
M_SENS = 'Reviens à la situation : quelles valeurs sont possibles ?'
M_COUT = 'Tu as oublié une des deux quantités à comparer.'


def probleme(enonce, juste, erreurs, variables, etapes_, conditions=None):
    return variation(enonce, variables, [ens(juste, [err(*e) for e in erreurs])], etapes_, H12, conditions)


modele('O12a-probleme-a-factoriser', 'Résoudre un problème avec une inéquation à factoriser', 'L\'élève écrit l\'inéquation, factorise et revient à la situation.', '2-450',
       [probleme('Une entreprise fabrique $x$ centaines d\'objets, avec $x\\in\\left[0\\,;{{c}}\\right]$. En milliers d\'euros, sa recette est $x({{c}}-x)$ et son coût est ${{k}}x$.\n\nL\'ensemble des quantités $x$ pour lesquelles elle gagne de l\'argent est $S=?$.',
                 ']0;{{r}}[', [(']-\\infty;{{r}}[', 'Hors de la situation', M_SENS), (']0;{{c}}[', 'Coût oublié', M_COUT), ('[0;{{r}}]', 'Bornes comprises', 'Quand le bénéfice est nul, l\'entreprise ne gagne pas d\'argent.')],
                 [var('r', '3..9'), var('k', '2..9'), var('c', 'eval:r+k')],
                 ['Elle gagne de l\'argent quand la recette dépasse le coût : $x({{c}}-x)>{{k}}x$.', 'On passe tout à gauche et on factorise : $x({{c}}-x-{{k}})>0$, soit $x({{r}}-x)>0$. On note $f(x)$ ce produit.', Cas(['0', 'r'], [XX(0), retro('1', 'r', 1)]).tableau(), 'Les quantités possibles vont de $0$ à ${{c}}$, donc $S=\\left]0\\,;{{r}}\\right[$.']),
        probleme('Un rectangle a pour côtés $x$ et ${{c}}-x$, en cm, avec $0<x<{{c}}$. Un carré a pour côté $x$.\n\nL\'ensemble des valeurs de $x$ pour lesquelles l\'aire du rectangle est supérieure ou égale à celle du carré est $S=?$.',
                 ']0;{{r}}]', [(']-\\infty;{{r}}]', 'Hors de la situation', M_SENS), (']0;{{r}}[', 'Borne oubliée', 'Les deux aires peuvent être égales : cette valeur convient.'), ('[{{r}};{{c}}[', 'Autre sens', 'Essaie avec une petite valeur de $x$ : quelle aire est la plus grande ?')],
                 [var('r', '3..9'), var('c', 'eval:2*r')],
                 ['On compare les aires : $x({{c}}-x)\\geqslant x^2$.', 'On passe tout à gauche et on factorise : $x({{c}}-x-x)\\geqslant 0$, soit $x({{c}}-2x)\\geqslant 0$. On note $f(x)$ ce produit.', Cas(['0', 'r'], [XX(0), Facteur('{{c}}-2x', 1, -1)]).tableau(), 'Une longueur est strictement positive : $S=\\left]0\\,;{{r}}\\right]$.']),
        probleme('Une balle est lancée du sol. Sa hauteur, en mètres, au bout de $t$ secondes est ${{a}}t-5t^2$, pour $0\\leqslant t\\leqslant {{w}}$. Au même instant, un drone décolle : sa hauteur est ${{b}}t$.\n\nL\'ensemble des instants $t$ où la balle est plus haute que le drone est $S=?$.',
                 ']0;{{r}}[', [(']-\\infty;{{r}}[', 'Hors de la situation', M_SENS), (']0;{{w}}[', 'Drone oublié', M_COUT), ('[0;{{r}}]', 'Bornes comprises', 'Quand les deux hauteurs sont égales, la balle n\'est pas plus haute.')],
                 [var('r', '2..4'), var('n', '1..3'), var('w', 'eval:r+n'), var('a', 'eval:5*w'), var('b', 'eval:5*n')],
                 ['La balle est plus haute quand ${{a}}t-5t^2>{{b}}t$.', 'On passe tout à gauche et on factorise : ${{eval:5*r}}t-5t^2>0$, soit $5t({{r}}-t)>0$. On note $f(t)$ ce produit.', Cas(['0', 'r'], [Facteur('5t', 0), Facteur('{{r}}-t', 1, -1)]).tableau().replace('variable: x', 'variable: t').replace('f(x)', 'f(t)'), 'Le temps va de $0$ à ${{w}}$ secondes : $S=\\left]0\\,;{{r}}\\right[$.'])],
       [{'r': 4, 'k': 3}, {'r': 4}, {'r': 3, 'n': 1}], delay=180)
