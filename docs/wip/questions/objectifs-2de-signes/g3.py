"""Écrit les 13 modèles neufs du groupe « Équations et inéquations avec un quotient » (objectifs 14 à 19).

Usage : python3 docs/wip/questions/objectifs-2de-signes/g3.py scripts/questions/2de-objectifs-signes-quotient
"""
import sys

from socle import *  # noqa: F403
from socle import CPQ, PQ, SYMB, Cas, Facteur, erreurs_solutions, etapes, moins, plus, v

modele = groupe2(sys.argv[1], TS)
JP = {'p': -2, 'g': 5}
SI_VIDE = '\n\n(Écris $\\varnothing$ s\'il n\'y a aucune solution.)'


def frac(n, d):
    return '\\dfrac{ %s }{ %s }' % (n, d)


def ensemble(*vs):
    return '\\{ ' + ' ; '.join(vs) + ' \\}'


# --- 14. Quotient nul ------------------------------------------------------------------------------------------------------------
H14 = 'Un quotient est nul quand son numérateur est nul. Mais le dénominateur, lui, ne doit pas être nul : vérifie chaque valeur.'
M_INT = 'Cette valeur annule le dénominateur : elle est interdite.'
M_OPP = 'Vérifie ta valeur : le numérateur doit être nul quand on y remplace $x$.'


def equation(formule, juste, erreurs, variables, etapes_, hint, conditions=None):
    return variation('$$%s$$\n\n$S=?$' % formule + SI_VIDE, variables, [ens(juste, [err(*e) for e in erreurs])], etapes_ + ['$S=%s$.' % juste], hint, conditions)


VPQ = [var('a', '2..5'), var('p', '-9..9!0'), var('q', '-9..9!0')]
C14 = ['p-q != 0', 'p+q != 0']
J14 = {'a': 2, 'p': 3, 'q': -4}


def nul(num, den, conditions=C14, variables=VPQ):
    return equation(frac(num, den) + '=0', ensemble('{{p}}'), [(ensemble('{{p}}', '{{q}}'), 'Valeur interdite gardée', M_INT), (ensemble('{{q}}'), 'Dénominateur nul', M_INT), (ensemble('{{eval:-p}}'), 'Signe', M_OPP)], variables,
                    [f'Valeur interdite : ${den}=0$ pour $x={{{{q}}}}$.', f'Numérateur nul : ${num}=0$ pour $x={{{{p}}}}$, qui n\'est pas interdite.'], H14, conditions)


T14 = 'Résoudre une équation avec un quotient nul'
modele('O14a-quotient-nul', T14 + ' : cas 1', 'La valeur trouvée convient.', '2-269',
       [nul('{{a}}x{{eval:-a*p;+}}', 'x{{eval:-q;+}}'), nul('x{{eval:-p;+}}', '{{a}}x{{eval:-a*q;+}}'), nul('-{{a}}x{{eval:a*p;+}}', 'x{{eval:-q;+}}')], [J14] * 3, noeud=QUOTIENT, consigne=RESOUS, delay=90)
VIDE = '\\varnothing'
modele('O14b-quotient-nul', T14 + ' : cas 2', 'Une valeur qui annule le numérateur est interdite.', '2-269',
       [equation(frac('(x{{eval:-p;+}})(x{{eval:-q;+}})', 'x{{eval:-q;+}}') + '=0', ensemble('{{p}}'), [(ensemble('{{p}}', '{{q}}'), 'Valeur interdite gardée', M_INT), (ensemble('{{q}}'), 'Dénominateur nul', M_INT), (ensemble('{{eval:-p}}'), 'Signe', M_OPP)], VPQ[1:],
                 ['Valeur interdite : $x{{eval:-q;+}}=0$ pour $x={{q}}$.', 'Numérateur nul : pour $x={{p}}$ ou $x={{q}}$. La valeur ${{q}}$ est interdite, on l\'écarte.'], H14, C14),
        equation(frac('x^2-{{eval:r^2}}', 'x-{{r}}') + '=0', ensemble('-{{r}}'), [(ensemble('-{{r}}', '{{r}}'), 'Valeur interdite gardée', M_INT), (ensemble('{{r}}'), 'Dénominateur nul', M_INT), (VIDE, 'Une valeur oubliée', 'Le numérateur est nul pour deux valeurs, et une seule est interdite.')], [var('r', '2..9')],
                 ['Valeur interdite : $x-{{r}}=0$ pour $x={{r}}$.', 'Numérateur nul : $x^2={{eval:r^2}}$ pour $x={{r}}$ ou $x=-{{r}}$. La valeur ${{r}}$ est interdite, on l\'écarte.'], H14),
        equation(frac('{{a}}x{{eval:-a*q;+}}', 'x{{eval:-q;+}}') + '=0', VIDE, [(ensemble('{{q}}'), 'Valeur interdite gardée', M_INT), (ensemble('{{eval:-q}}'), 'Signe', M_OPP)], [VPQ[0], VPQ[2]],
                 ['Valeur interdite : $x{{eval:-q;+}}=0$ pour $x={{q}}$.', 'Numérateur nul : ${{a}}x{{eval:-a*q;+}}=0$ pour $x={{q}}$ seulement, et cette valeur est interdite : il n\'y a pas de solution.'], H14)],
       [{'p': 3, 'q': -4}, {'r': 3}, {'a': 2, 'q': 4}], noeud=QUOTIENT, consigne=RESOUS, delay=90)

# --- 15. Quotient égal à un nombre, deux quotients égaux --------------------------------------------------------------------------
H15 = 'Écarte d\'abord les valeurs interdites. Puis fais disparaître les dénominateurs : le produit en croix garde les parenthèses.'
M_PARENTHESES = 'Tu as multiplié une partie seulement du dénominateur : garde les parenthèses.'
M_NUM = 'Tu as oublié le dénominateur : il faut multiplier les deux membres par lui.'
T15 = 'Résoudre une équation avec un quotient'
# (ax + b)/(x + d) = k, solution s : b = k(s + d) - a s ; a - k = ±1, ±2… ; fausses valeurs : k d oublié, dénominateur oublié.
VK = [var('a', '2..6'), var('k', '2..6!a'), var('s', '-6..6!0'), var('d', '1..6;±'), var('b', 'eval:k*(s+d)-a*s')]
CK = ['s+d != 0', 'b != 0', 'a-k != 0', 'b-a*d != 0']
S1, S2 = '(d-b)/(a-k)', '(k-b)/a'
modele('O15a-quotient-nombre', T15 + ' : cas 1', 'Un quotient égal à un nombre.', '2-269',
       [equation(frac('{{a}}x{{b;+}}', 'x{{d;+}}') + '={{k}}', ensemble('{{s}}'), [(ensemble(v(S1)), 'Parenthèses oubliées', M_PARENTHESES), (ensemble(v(S2)), 'Dénominateur oublié', M_NUM), (ensemble('{{eval:-d}}'), 'Valeur interdite', M_INT)], VK,
                 ['Valeur interdite : $x{{d;+}}=0$ pour $x={{eval:-d}}$.', 'On multiplie les deux membres par le dénominateur : ${{a}}x{{b;+}}={{k}}(x{{d;+}})$.', 'On développe : ${{a}}x{{b;+}}={{k}}x{{eval:k*d;+}}$, donc ${{eval:a-k}}x={{eval:k*d-b}}$ et $x={{s}}$, qui n\'est pas interdite.'], H15,
                 CK + distinctes('s', S1, S2, '-d')),
        equation(frac('{{u}}', 'x{{d;+}}') + '={{k}}', ensemble('{{s}}'), [(ensemble('{{eval:u/k}}'), 'Terme oublié', 'Tu as résolu avec $x$ seul au dénominateur : garde le dénominateur entier.'), (ensemble('{{eval:u-d}}'), 'Pas divisé', 'Il reste à diviser par le nombre du membre de droite.'), (ensemble('{{eval:-d}}'), 'Valeur interdite', M_INT)],
                 [var('k', '2..6'), var('s', '-6..6!0'), var('d', '1..6;±'), var('u', 'eval:k*(s+d)')],
                 ['Valeur interdite : $x{{d;+}}=0$ pour $x={{eval:-d}}$.', 'On multiplie les deux membres par le dénominateur : ${{u}}={{k}}(x{{d;+}})$.', 'On divise par ${{k}}$ : $x{{d;+}}={{eval:s+d}}$, donc $x={{s}}$, qui n\'est pas interdite.'], H15, ['s+d != 0'] + distinctes('s', 'u/k', 'u-d', '-d'))],
       [{'a': 3, 'k': 5, 's': 2, 'd': 1}, {'k': 3, 's': 2, 'd': 2}], noeud=QUOTIENT, consigne=RESOUS, delay=150)
# u/(x + a) = w/(x + b), solution s : s + a = u t, s + b = w t.
VU = [var('u', '2..6'), var('w', '2..6!u'), var('t', '1|2|-1|-2'), var('s', '-6..6!0'), var('a', 'eval:u*t-s'), var('b', 'eval:w*t-s')]
SF = '(w*b-u*a)/(u-w)'
VC = [var('c', '2..3'), var('u', '2..6'), var('w', '2..6'), var('t', '1|2|-1|-2'), var('s', '-6..6!0'), var('a', 'eval:u*t-c*s'), var('b', 'eval:w*t-s')]
SG = '(w*b-u*a)/(c*u-w)'
M_CROIX = 'Vérifie ton produit en croix : chaque numérateur multiplie le dénominateur de l\'autre quotient.'
modele('O15b-deux-quotients', T15 + ' : cas 2', 'Deux quotients égaux.', '2-269',
       [equation(frac('{{u}}', 'x{{a;+}}') + '=' + frac('{{w}}', 'x{{b;+}}'), ensemble('{{s}}'), [(ensemble(v(SF)), 'Produit en croix', M_CROIX), (ensemble('{{eval:-a}}', '{{eval:-b}}'), 'Valeurs interdites', 'Ces valeurs annulent un dénominateur : elles sont interdites.')], VU,
                 ['Valeurs interdites : ${{eval:-a}}$ et ${{eval:-b}}$, qui annulent les dénominateurs.', 'Produit en croix : ${{u}}(x{{b;+}})={{w}}(x{{a;+}})$.', 'On développe : ${{u}}x{{eval:u*b;+}}={{w}}x{{eval:w*a;+}}$, donc ${{eval:u-w}}x={{eval:w*a-u*b}}$ et $x={{s}}$, qui n\'est pas interdite.'], H15,
                 ['a != 0', 'b != 0', 'u-w != 0'] + distinctes('s', SF)),
        equation(frac('{{u}}', '{{c}}x{{a;+}}') + '=' + frac('{{w}}', 'x{{b;+}}'), ensemble('{{s}}'), [(ensemble(v(SG)), 'Produit en croix', M_CROIX), (ensemble('{{eval:-a/c}}', '{{eval:-b}}'), 'Valeurs interdites', 'Ces valeurs annulent un dénominateur : elles sont interdites.')], VC,
                 ['Valeurs interdites : ${{eval:-a/c}}$ et ${{eval:-b}}$, qui annulent les dénominateurs.', 'Produit en croix : ${{u}}(x{{b;+}})={{w}}({{c}}x{{a;+}})$.', 'On développe : ${{u}}x{{eval:u*b;+}}={{eval:w*c}}x{{eval:w*a;+}}$, donc ${{eval:u-w*c}}x={{eval:w*a-u*b}}$ et $x={{s}}$, qui n\'est pas interdite.'], H15,
                 ['a != 0', 'b != 0', 'u-w*c != 0', 'c*u-w != 0', 'a-c*b != 0'] + distinctes('s', SG))],
       [{'u': 5, 'w': 3, 't': 1, 's': 2}, {'c': 2, 'u': 5, 'w': 3, 't': 1, 's': 2}], noeud=QUOTIENT, consigne=RESOUS, delay=180)

# --- 16. Inéquation quotient et 0 -------------------------------------------------------------------------------------------------
H16 = 'Dresse le tableau de signes du quotient. Sous la valeur interdite, une double barre : ce crochet est toujours ouvert.'


def lue(c, s):
    return f'On lit où $f(x)$ est {"négatif" if s < 2 else "positif"}{" ou nul" if s % 2 else ""} : $S={c.solutions(s, beau=True)}$.'


def quotient(c, s, variables, hint=H16, conditions=CPQ, tex=None, second='0', avant=(), autres=(), racines=True):
    return variation('$$%s%s%s$$\n\n$S=?$' % (tex or c.tex, SYMB[s], second), variables, [ens(c.solutions(s), list(autres) + erreurs_solutions(c, s, racines))],
                     list(avant) + etapes(c, nommer=True) + [lue(c, s)], hint, conditions)


AA, AC = [var('a', '2..4')], [var('a', '2..4'), var('c', '2..4')]
A1, B1, Aa, Ba = plus('1', 'p', 0), plus('1', 'q', 1), plus('a', 'p', 0), plus('a', 'q', 1)
JA, JC = {'a': 2, 'p': -2, 'g': 5}, {'a': 2, 'c': 3, 'p': -2, 'g': 5}


def qu(n, d):
    return Cas(['p', 'q'], [n], [d])


T16 = 'Résoudre une inéquation quotient'
modele('O16a-un-intervalle', T16 + ' : cas 1', 'La solution est un seul intervalle.', '2-451',
       [quotient(qu(Aa, B1), 0, AA + PQ), quotient(qu(Ba, A1), 1, AA + PQ), quotient(qu(Aa, moins('c', 'q', 1)), 2, AC + PQ), quotient(qu(moins('a', 'p', 0), B1), 3, AA + PQ)], [JA, JA, JC, JA], consigne=RESOUS, delay=150)
modele('O16b-reunion', T16 + ' : cas 2', 'La solution est une réunion de deux intervalles.', '2-451',
       [quotient(qu(Aa, B1), 2, AA + PQ), quotient(qu(Ba, A1), 3, AA + PQ), quotient(qu(Aa, moins('c', 'q', 1)), 0, AC + PQ), quotient(qu(moins('a', 'p', 0), B1), 1, AA + PQ)], [JA, JA, JC, JA], consigne=RESOUS, delay=150)

# --- 17. Inéquation quotient et nombre ---------------------------------------------------------------------------------------------
H17 = 'Tu ne connais pas le signe du dénominateur : ne multiplie pas par lui. Passe tout à gauche et réduis au même dénominateur.'
M_MULT = 'Tu as multiplié par le dénominateur sans connaître son signe : passe tout à gauche et réduis au même dénominateur.'
T17 = 'Résoudre une inéquation avec un quotient et un nombre'
# (x + n)/(x - i) contre k ; r annule le numérateur réduit (1 - k)x + n + ki : n = (k - 1) r - k i. i, r valent p ou q.
VN = [var('k', '2..4')] + PQ


def nombre(r, i, s, faux):
    ri, ii = (0, 1) if r == 'p' else (1, 0)
    n = f'(k-1)*{r}-k*{i}'
    reduit = Facteur('{{if:k==2|-|{{eval:1-k}}}}x{{eval:(k-1)*%s;+}}' % r, ri, -1)
    c = Cas(['p', 'q'], [reduit], [plus('1', i, ii)])
    den = 'x{{eval:-%s;+}}' % i
    num = 'x{{eval:%s;+}}' % n
    return quotient(c, s, VN, H17, CPQ + [f'{n} != 0', f'{n}+{i} != 0'], tex=frac(num, den), second='{{k}}', autres=[err(faux, 'Multiplié par le dénominateur', M_MULT)], racines=False,
                    avant=[f'On passe tout à gauche : ${frac(num, den)}-{{{{k}}}}{SYMB[s]}0$.', f'Même dénominateur : ${frac(num + "-{{k}}(" + den + ")", den)}{SYMB[s]}0$, soit ${c.tex}{SYMB[s]}0$.'])


JN = {'k': 2, 'p': -2, 'g': 5}
modele('O17a-numerateur-en-x', T17 + ' : cas 1', 'Le numérateur dépend de x.', '2-451',
       [nombre('q', 'p', 1, '[{{q}};+\\infty['), nombre('q', 'p', 2, ']-\\infty;{{q}}['), nombre('p', 'q', 3, ']-\\infty;{{p}}]'), nombre('p', 'q', 0, ']{{p}};+\\infty[')], [JN] * 4, consigne=RESOUS, delay=210)


# u/(x - i) contre k ; r = i + u/k : u = k(r - i), positif si r > i.
def constant(r, i, s, faux):
    ri, ii = (0, 1) if r == 'p' else (1, 0)
    c = Cas(['p', 'q'], [Facteur('-{{k}}x{{eval:k*%s;+}}' % r, ri, -1)], [plus('1', i, ii)])
    den, u = 'x{{eval:-%s;+}}' % i, '{{eval:k*(%s-(%s))}}' % (r, i)
    return quotient(c, s, VN, H17, CPQ, tex=frac(u, den), second='{{k}}', autres=[err(faux, 'Multiplié par le dénominateur', M_MULT)], racines=False,
                    avant=[f'On passe tout à gauche : ${frac(u, den)}-{{{{k}}}}{SYMB[s]}0$.', f'Même dénominateur : ${frac(u + "-{{k}}(" + den + ")", den)}{SYMB[s]}0$, soit ${c.tex}{SYMB[s]}0$.'])


modele('O17b-numerateur-constant', T17 + ' : cas 2', 'Le numérateur est un nombre.', '2-451',
       [constant('q', 'p', 2, ']-\\infty;{{q}}['), constant('q', 'p', 1, '[{{q}};+\\infty['), constant('p', 'q', 3, ']-\\infty;{{p}}]'), constant('p', 'q', 0, ']{{p}};+\\infty[')], [JN] * 4, consigne=RESOUS, delay=210)

# --- 18. Un problème ----------------------------------------------------------------------------------------------------------------
H18 = 'Écris l\'inéquation de la situation. Ici, le dénominateur est-il toujours positif ? Pense aux valeurs qui ont un sens.'
M_BORNE = 'Relis la question : l\'égalité convient-elle ?'
M_AUTRE = 'Essaie avec une valeur de ton ensemble : la condition est-elle remplie ?'


def probleme(enonce, juste, erreurs, variables, etapes_, conditions=None):
    return variation(enonce, variables, [ens(juste, [err(*e) for e in erreurs])], etapes_, H18, conditions)


modele('O18a-probleme-quotient', 'Résoudre un problème avec une inéquation quotient à écrire', 'L\'élève écrit l\'inéquation, la réduit et revient à la situation.', '2-451',
       [probleme('Un taxi demande ${{f}}~\\unit{€}$ de prise en charge, puis ${{c}}~\\unit{€}$ par kilomètre. Pour un trajet de $x$ kilomètres ($x>0$), le prix moyen d\'un kilomètre, en euros, est $\\dfrac{ {{f}}+{{c}}x }{x}$.\n\nL\'ensemble des valeurs de $x$ pour lesquelles ce prix moyen est inférieur ou égal à ${{s}}~\\unit{€}$ est $S=?$.',
                 '[{{r}};+\\infty[', [(']0;{{r}}]', 'Autre sens', M_AUTRE), (']{{r}};+\\infty[', 'Borne oubliée', M_BORNE), ('[{{eval:f/s}};+\\infty[', 'Prix au kilomètre oublié', 'Le prix de chaque kilomètre compte aussi, pas seulement la prise en charge.')],
                 [var('c', '2..3'), var('m', '1..2'), var('r', '3..6'), var('s', 'eval:c+m'), var('f', 'eval:m*r')],
                 ['On résout $\\dfrac{ {{f}}+{{c}}x }{x}\\leqslant {{s}}$, avec $x>0$.', 'On passe tout à gauche, au même dénominateur : $\\dfrac{ {{f}}+{{c}}x-{{s}}x }{x}\\leqslant 0$, soit $\\dfrac{ {{f}}-{{if:m==1||{{m}}}}x }{x}\\leqslant 0$.', 'Comme $x>0$, le quotient a le signe de ${{f}}-{{if:m==1||{{m}}}}x$, négatif ou nul à partir de ${{r}}$.', '$S=[{{r}};+\\infty[$.']),
        probleme('On verse $x$ litres d\'eau ($x\\geqslant 0$) dans ${{n}}$ litres de sirop pur. La proportion de sirop dans le mélange est $\\dfrac{ {{n}} }{x+{{n}}}$.\n\nL\'ensemble des valeurs de $x$ pour lesquelles cette proportion est strictement inférieure à $\\dfrac{1}{ {{k}} }$ est $S=?$.',
                 ']{{r}};+\\infty[', [('[0;{{r}}[', 'Autre sens', M_AUTRE), ('[{{r}};+\\infty[', 'Borne comprise', M_BORNE), (']{{eval:k*n}};+\\infty[', 'Sirop oublié', 'Le mélange contient aussi les litres de sirop, pas seulement l\'eau.')],
                 [var('n', '2..6'), var('k', '3..9'), var('r', 'eval:(k-1)*n')],
                 ['On résout $\\dfrac{ {{n}} }{x+{{n}}}<\\dfrac{1}{ {{k}} }$, avec $x\\geqslant 0$.', 'On passe tout à gauche, au même dénominateur : $\\dfrac{ {{eval:k*n}}-(x+{{n}}) }{ {{k}}(x+{{n}}) }<0$, soit $\\dfrac{ {{r}}-x }{ {{k}}(x+{{n}}) }<0$.', 'Le dénominateur est positif : le quotient a le signe de ${{r}}-x$, négatif au-delà de ${{r}}$.', '$S=]{{r}};+\\infty[$.']),
        probleme('Un patient est sous perfusion. Au bout de $t$ heures ($t\\geqslant 0$), la concentration du médicament dans son sang, en $\\unit{mg/L}$, est $\\dfrac{ {{a}}t }{t+{{b}}}$.\n\nL\'ensemble des instants $t$ où cette concentration est supérieure ou égale à ${{s}}~\\unit{mg/L}$ est $S=?$.',
                 '[{{r}};+\\infty[', [('[0;{{r}}]', 'Autre sens', M_AUTRE), (']{{r}};+\\infty[', 'Borne oubliée', M_BORNE), ('[{{eval:b/m}};+\\infty[', 'Parenthèses oubliées', 'En réduisant au même dénominateur, garde les parenthèses autour de $t+{{b}}$.')],
                 [var('b', '2..4'), var('m', '1..3'), var('n', '2..4'), var('s', 'eval:m*n'), var('a', 'eval:s+m'), var('r', 'eval:n*b')],
                 ['On résout $\\dfrac{ {{a}}t }{t+{{b}}}\\geqslant {{s}}$, avec $t\\geqslant 0$.', 'On passe tout à gauche, au même dénominateur : $\\dfrac{ {{a}}t-{{s}}(t+{{b}}) }{t+{{b}}}\\geqslant 0$, soit $\\dfrac{ {{if:m==1||{{m}}}}t-{{eval:s*b}} }{t+{{b}}}\\geqslant 0$.', 'Le dénominateur est positif : le quotient a le signe de ${{if:m==1||{{m}}}}t-{{eval:s*b}}$, positif ou nul à partir de ${{r}}$.', '$S=[{{r}};+\\infty[$.'])],
       [{'c': 3, 'm': 2, 'r': 6}, {'n': 2, 'k': 5}, {'b': 2, 'm': 2, 'n': 3}], delay=180)

# --- 19. Choisir la première étape ---------------------------------------------------------------------------------------------------
Q19 = 'Quelle première étape mène aux solutions ?\n\n$$%s$$'
ETAPES = ['Dresser tout de suite un tableau de signes.', 'Tout passer à gauche, puis factoriser.', 'Tout passer à gauche, puis réduire au même dénominateur.', 'Écarter la valeur interdite, puis multiplier par le dénominateur.', 'Développer, puis réduire.']
H19 = 'Le membre de droite est-il $0$ ? Est-ce une équation ou une inéquation ? Y a-t-il un dénominateur, un facteur commun ?'
VRAI = ['Un produit ou un quotient est déjà comparé à $0$ : le tableau de signes donne la réponse.', 'Il faut comparer à $0$ et obtenir un produit : on passe tout à gauche, puis on factorise.',
        'On ne connaît pas le signe du dénominateur : on passe tout à gauche, puis on réduit au même dénominateur.', 'C\'est une équation : une fois la valeur interdite écartée, on peut multiplier les deux membres par le dénominateur.']


def message(i, juste, quotient_, equation_=False):
    if i == 4:
        return 'Une fois l\'expression développée, on ne voit plus son signe.' if juste != 3 else 'Il n\'y a rien à développer : le dénominateur est encore là.'
    if i == 0:
        return 'Le tableau de signes sert à comparer à $0$ : ici, le membre de droite n\'est pas $0$.' if not equation_ else 'C\'est une équation : on cherche une égalité, pas un signe.'
    if i == 3:
        return 'On ne connaît pas le signe du dénominateur : dans une inéquation, on ne peut pas multiplier par lui.' if quotient_ else 'Il n\'y a pas de dénominateur ici.'
    if juste == 0:
        return 'Le membre de droite est déjà $0$ et l\'expression est déjà factorisée.' if i == 1 or not quotient_ else 'Il n\'y a qu\'un quotient, déjà comparé à $0$.'
    if i == 1:
        return 'Il n\'y a pas de facteur commun ici : c\'est un quotient.'
    return 'Il n\'y a pas de dénominateur ici.' if not quotient_ else 'C\'est possible, mais plus long : dans une équation, on peut multiplier par le dénominateur.'


NOMS = ['Tableau de signes', 'Factoriser', 'Même dénominateur', 'Multiplier par le dénominateur', 'Développer']


def etape(formule, juste, variables, quotient_=False, equation_=False, conditions=None):
    enonce = (Q19 % formule).replace('mène aux', 'mène le plus vite aux')
    return qcm(enonce, ETAPES, juste, {i: (NOMS[i], message(i, juste, quotient_, equation_)) for i in range(5) if i != juste}, variables, [VRAI[juste]], H19, conditions)


VQ = [var('a', '2..6'), var('b', '1..9;±'), var('d', '1..9;±'), var('k', '2..9')]
CQ = ['b-a*d != 0', 'b-d != 0', 'b+d != 0']
JQ = {'a': 3, 'b': 4, 'd': -2, 'k': 5}
F1, F2 = '({{a}}x{{b;+}})', '(x{{d;+}})'
T19 = 'Choisir la première étape pour résoudre une équation ou une inéquation'
modele('O19a-premiere-etape', T19 + ' : cas 1', 'Tableau de signes tout de suite.', '2-450',
       [etape(F1 + F2 + '>0', 0, VQ, conditions=CQ), etape(frac(F1[1:-1], F2[1:-1]) + '\\leqslant 0', 0, VQ, True, conditions=CQ), etape(F2 + '^2' + F1 + '<0', 0, VQ, conditions=CQ)], [JQ] * 3)
modele('O19b-premiere-etape', T19 + ' : cas 2', 'Factoriser.', '2-450',
       [etape('{{a}}x^2<{{k}}x', 1, VQ), etape(F1 + F2 + '\\geqslant {{k}}' + F2, 1, VQ, conditions=CQ), etape(F2 + '^2>{{eval:k^2}}', 1, VQ, conditions=CQ)], [JQ] * 3)
modele('O19c-premiere-etape', T19 + ' : cas 3', 'Réduire au même dénominateur.', '2-451',
       [etape(frac(F1[1:-1], F2[1:-1]) + '\\leqslant {{k}}', 2, VQ, True, conditions=CQ), etape(frac('{{k}}', F2[1:-1]) + '>{{a}}', 2, VQ, True), etape(frac(F2[1:-1], F1[1:-1]) + '<{{k}}', 2, VQ, True, conditions=CQ)], [JQ] * 3)
modele('O19d-premiere-etape', T19 + ' : cas 4', 'Multiplier par le dénominateur : c\'est une équation.', '2-269',
       [etape(frac(F1[1:-1], F2[1:-1]) + '={{k}}', 3, VQ, True, True, CQ), etape(frac('{{k}}', F2[1:-1]) + '={{a}}', 3, VQ, True, True), etape(frac(F2[1:-1], F1[1:-1]) + '={{k}}', 3, VQ, True, True, CQ)], [JQ] * 3, noeud=QUOTIENT)
