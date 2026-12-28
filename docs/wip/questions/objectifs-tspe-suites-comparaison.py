"""Écrit les 16 modèles neufs des objectifs « Définition, comparaison et encadrement » (15 à 18) des suites de Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-suites-progress.md, « Étape 2 ». L'objectif 14 reprend
trois modèles publiés. Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-suites-comparaison.py scripts/questions/tspe-objectifs-suites-comparaison
"""
import sys

from objectifs_suites_commun import distinctes, groupe, qcm, suite, var
from objectifs_tspe_suites_limites import LIMITES, N1, NAT, limite

COMP = LIMITES + ' > comparaison et encadrement'
NEG = 'Logique > Quantificateurs et négation > négation d\'une proposition'
modele = groupe(sys.argv[1], COMP, ('T_SPE',))
A, B = var('a', '2..9'), var('b', '2..9')
GE, LE = '\\geqslant ', '\\leqslant '

# --- Objectif 15 : négation -------------------------------------------------------------------------------------
T15, H15 = 'Écrire la négation d\'une proposition à deux quantificateurs : cas %d', 'Échange « pour tout » et « il existe », puis écris le contraire de la fin de la phrase.'
Q15 = 'La négation de « %s » est :'
QUANT = ('Quantificateurs gardés', '« Pour tout » devient « il existe », et « il existe » devient « pour tout ».')
FIN = ('Fin gardée', 'Il faut aussi écrire le contraire de la fin de la phrase.')
STRICT = ('Contraire mal écrit', 'Le contraire de « plus grand que » est « plus petit ou égal » : pense au cas d\'égalité.')
ETAPE15 = '« Pour tout » devient « il existe », et « il existe » devient « pour tout ».'


def negation(phrase, juste, garde, fin, strict, variables, contraire):
    return qcm(Q15 % phrase, [juste, garde, fin, strict], 0, {1: QUANT, 2: FIN, 3: STRICT}, variables, [ETAPE15, 'La fin de la phrase devient : %s.' % contraire], H15, melanger=True)


C = var('c', '1..20')
modele('O15a-negation-pour-tout-il-existe', T15 % 1, '« Pour tout…, il existe… ».', 'TSPE-302',
       [negation('pour tout réel $x$, il existe un entier naturel $n$ tel que $n>{{a}}x$', 'il existe un réel $x$ tel que, pour tout entier naturel $n$, $n' + LE + '{{a}}x$', 'pour tout réel $x$, il existe un entier naturel $n$ tel que $n' + LE + '{{a}}x$',
                 'il existe un réel $x$ tel que, pour tout entier naturel $n$, $n>{{a}}x$', 'il existe un réel $x$ tel que, pour tout entier naturel $n$, $n<{{a}}x$', [A], '$n' + LE + '{{a}}x$'),
        negation('pour tout réel $x$, il existe un réel $y$ tel que $x+y<{{c}}$', 'il existe un réel $x$ tel que, pour tout réel $y$, $x+y' + GE + '{{c}}$', 'pour tout réel $x$, il existe un réel $y$ tel que $x+y' + GE + '{{c}}$',
                 'il existe un réel $x$ tel que, pour tout réel $y$, $x+y<{{c}}$', 'il existe un réel $x$ tel que, pour tout réel $y$, $x+y>{{c}}$', [C], '$x+y' + GE + '{{c}}$')],
       [{'a': 3}, {'c': 5}], noeud=NEG, delay=60)
modele('O15b-negation-il-existe-pour-tout', T15 % 2, '« Il existe…, pour tout… ».', 'TSPE-302',
       [negation('il existe un réel $m$ tel que, pour tout réel $x$, $x^2-{{a}}x>m$', 'pour tout réel $m$, il existe un réel $x$ tel que $x^2-{{a}}x' + LE + 'm$', 'il existe un réel $m$ tel que, pour tout réel $x$, $x^2-{{a}}x' + LE + 'm$',
                 'pour tout réel $m$, il existe un réel $x$ tel que $x^2-{{a}}x>m$', 'pour tout réel $m$, il existe un réel $x$ tel que $x^2-{{a}}x<m$', [A], '$x^2-{{a}}x' + LE + 'm$'),
        negation('il existe un entier naturel $p$ tel que, pour tout entier naturel $n$, $np<n+{{c}}$', 'pour tout entier naturel $p$, il existe un entier naturel $n$ tel que $np' + GE + 'n+{{c}}$', 'il existe un entier naturel $p$ tel que, pour tout entier naturel $n$, $np' + GE + 'n+{{c}}$',
                 'pour tout entier naturel $p$, il existe un entier naturel $n$ tel que $np<n+{{c}}$', 'pour tout entier naturel $p$, il existe un entier naturel $n$ tel que $np>n+{{c}}$', [C], '$np' + GE + 'n+{{c}}$')],
       [{'a': 3}, {'c': 5}], noeud=NEG, delay=60)
modele('O15c-negation-a-partir-d-un-rang', T15 % 3, 'Phrase sur une suite, avec « à partir d\'un certain rang ».', 'TSPE-302',
       [negation('à partir d\'un certain rang, tous les termes $u_n$ vérifient $u_n>{{c}}$', 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n' + LE + '{{c}}$', 'à partir d\'un certain rang, tous les termes $u_n$ vérifient $u_n' + LE + '{{c}}$',
                 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n>{{c}}$', 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n<{{c}}$', [C], '$u_n' + LE + '{{c}}$'),
        negation('il existe un rang $N$ tel que, pour tout entier $n' + GE + 'N$, $u_n<{{c}}$', 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n' + GE + '{{c}}$', 'il existe un rang $N$ tel que, pour tout entier $n' + GE + 'N$, $u_n' + GE + '{{c}}$',
                 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n<{{c}}$', 'pour tout rang $N$, il existe un entier $n' + GE + 'N$ tel que $u_n>{{c}}$', [C], '$u_n' + GE + '{{c}}$')],
       [{'c': 5}] * 2, noeud=NEG, delay=60)

# --- Objectif 16 : limite infinie par comparaison ------------------------------------------------------------------
QUATRE = ['$(u_n)$ tend vers $+\\infty$', '$(u_n)$ tend vers $-\\infty$', '$(u_n)$ converge', 'on ne peut pas conclure']
Q16 = '\n\nQue peut-on en déduire ?'
T16, H16 = 'Trouver une limite infinie par comparaison : cas %d', 'Cherche la limite de l\'expression connue. L\'inégalité oblige-t-elle $u_n$ à la suivre ?'
NOMS16 = ['Vers +∞', 'Vers −∞', 'Convergence', 'Conclusion possible']


def comparaison(enonce, juste, messages, variables, etapes, hint=H16, conditions=None):
    return qcm(enonce + Q16, QUATRE, juste, {i: (NOMS16[i], m) for i, m in messages.items()}, variables, etapes, hint, conditions)


def borne(signe, expression, debut=NAT):
    return 'La suite $(u_n)$ vérifie, %s, $u_n%s%s$.' % (debut, signe, expression)


PLUS = {1: 'Les termes sont plus grands qu\'une quantité qui tend vers $+\\infty$.', 2: 'Une suite qui converge ne dépasse pas n\'importe quel nombre.', 3: 'Les termes sont poussés par une quantité qui tend vers $+\\infty$.'}
MOINS = {0: 'Les termes sont plus petits qu\'une quantité qui tend vers $-\\infty$.', 2: 'Une suite qui converge ne descend pas sous n\'importe quel nombre.', 3: 'Les termes sont poussés par une quantité qui tend vers $-\\infty$.'}
RIEN = {0: 'Regarde le sens de l\'inégalité : rien n\'oblige $u_n$ à suivre cette limite.', 1: 'Regarde le sens de l\'inégalité : rien n\'oblige $u_n$ à suivre cette limite.', 2: 'Rien ne dit que les termes se rapprochent d\'un nombre.'}
SP, SM = 'Une suite plus grande qu\'une suite qui tend vers $+\\infty$ tend aussi vers $+\\infty$.', 'Une suite plus petite qu\'une suite qui tend vers $-\\infty$ tend aussi vers $-\\infty$.'
modele('O16a-comparaison-minoree', T16 % 1, 'Minorée par une suite qui tend vers +∞.', 'TSPE-381',
       [comparaison(borne(GE, '{{a}}n-{{c}}'), 0, PLUS, [A, C], ['${{a}}n-{{c}}$ tend vers $+\\infty$.', SP]),
        comparaison(borne(GE, '{{a}}^n-{{c}}'), 0, PLUS, [A, C], ['La raison ${{a}}$ est plus grande que $1$ : ${{a}}^n-{{c}}$ tend vers $+\\infty$.', SP]),
        comparaison(borne('>', '\\sqrt{n}-{{c}}'), 0, PLUS, [C], ['$\\sqrt{n}-{{c}}$ tend vers $+\\infty$.', SP])],
       [{'a': 3, 'c': 5}, {'a': 3, 'c': 5}, {'c': 5}], delay=45)
modele('O16b-comparaison-majoree', T16 % 2, 'Majorée par une suite qui tend vers −∞.', 'TSPE-381',
       [comparaison(borne(LE, '{{c}}-{{a}}n'), 1, MOINS, [A, C], ['${{c}}-{{a}}n$ tend vers $-\\infty$.', SM]),
        comparaison(borne(LE, '{{c}}-n^2'), 1, MOINS, [C], ['${{c}}-n^2$ tend vers $-\\infty$.', SM]),
        comparaison(borne('<', '{{c}}-{{a}}^n'), 1, MOINS, [A, C], ['${{a}}^n$ tend vers $+\\infty$, donc ${{c}}-{{a}}^n$ tend vers $-\\infty$.', SM])],
       [{'a': 3, 'c': 5}, {'c': 5}, {'a': 3, 'c': 5}], delay=45)
modele('O16c-comparaison-mauvais-sens', T16 % 3, 'Inégalité dans le mauvais sens : on ne peut pas conclure.', 'TSPE-381',
       [comparaison(borne(LE, '{{a}}n+{{c}}'), 3, RIEN, [A, C], ['${{a}}n+{{c}}$ tend vers $+\\infty$, mais $u_n$ est en dessous : rien ne l\'oblige à suivre.', 'Par exemple, $u_n=0$ et $u_n=n$ vérifient toutes les deux l\'inégalité, sans avoir la même limite.']),
        comparaison(borne(GE, '{{c}}-{{a}}n'), 3, RIEN, [A, C], ['${{c}}-{{a}}n$ tend vers $-\\infty$, mais $u_n$ est au-dessus : rien ne l\'oblige à suivre.', 'Par exemple, $u_n={{c}}$ et $u_n=n+{{c}}$ vérifient toutes les deux l\'inégalité, sans avoir la même limite.']),
        comparaison(borne(LE, '{{a}}^n'), 3, RIEN, [A], ['${{a}}^n$ tend vers $+\\infty$, mais $u_n$ est en dessous : rien ne l\'oblige à suivre.', 'Par exemple, $u_n=0$ et $u_n={{a}}^n$ vérifient toutes les deux l\'inégalité, sans avoir la même limite.'])],
       [{'a': 3, 'c': 5}, {'a': 3, 'c': 5}, {'a': 3}], delay=45)
H16D = 'Encadre d\'abord $\\cos n$, $\\sin n$ ou $(-1)^n$ entre $-1$ et $1$.'
OSC = 'Le terme qui oscille reste entre deux nombres : l\'autre l\'emporte.'
PLUS_D, MOINS_D = {1: 'Regarde le signe du terme qui grandit.', 2: 'Un des termes a une limite infinie.', 3: OSC}, {0: 'Regarde le signe du terme qui grandit.', 2: 'Un des termes a une limite infinie.', 3: OSC}
modele('O16d-comparaison-a-trouver', T16 % 4, 'Minoration ou majoration à trouver soi-même.', 'TSPE-381',
       [comparaison(suite('{{a}}n+{{c}}\\cos n'), 0, PLUS_D, [A, var('c', '2..20')], ['$\\cos n' + GE + '-1$, donc $u_n' + GE + '{{a}}n-{{c}}$.', '${{a}}n-{{c}}$ tend vers $+\\infty$, donc $u_n$ aussi.'], H16D),
        comparaison(suite('{{c}}\\sin n-n^2'), 1, MOINS_D, [var('c', '2..20')], ['$\\sin n' + LE + '1$, donc $u_n' + LE + '{{c}}-n^2$.', '${{c}}-n^2$ tend vers $-\\infty$, donc $u_n$ aussi.'], H16D),
        comparaison(suite('{{c}}\\times(-1)^n-{{a}}n'), 1, MOINS_D, [A, var('c', '2..20')], ['$(-1)^n' + LE + '1$, donc $u_n' + LE + '{{c}}-{{a}}n$.', '${{c}}-{{a}}n$ tend vers $-\\infty$, donc $u_n$ aussi.'], H16D)],
       [{'a': 3, 'c': 5}, {'c': 5}, {'a': 3, 'c': 5}], delay=60)

# --- Objectif 17 : suite encadrée --------------------------------------------------------------------------------------
T17 = 'Trouver la limite d\'une suite encadrée : cas %d'
H17 = 'Cherche la limite des deux suites qui encadrent $u_n$.'
VERIF = 'La suite $(u_n)$ vérifie, %s, $%s$.'
ZERO = ('0', 'Constante oubliée', 'Seuls les termes divisés par $n$ tendent vers $0$.')
INF = ('+\\infty', 'Limite infinie', 'Les deux suites qui encadrent $u_n$ ont une limite finie.')
modele('O17a-encadrement-donne', T17 % 1, 'Encadrement donné.', 'TSPE-570',
       [limite('', '{{l}}', [ZERO, INF, ('{{eval:l-a}}', 'n remplacé par 1', 'Ici, $n$ devient très grand.')], [var('l', '1..9;±'), A, B], ['$\\dfrac{ {{a}} }{n}$ et $\\dfrac{ {{b}} }{n^2}$ tendent vers $0$ : les deux suites qui encadrent $u_n$ tendent vers ${{l}}$.', 'D\'après le théorème des gendarmes, $u_n$ tend vers ${{l}}$.'], H17,
               distinctes('l-a', '0'), enonce=VERIF % (N1, '{{l}}-\\dfrac{ {{a}} }{n}' + LE + 'u_n' + LE + '{{l}}+\\dfrac{ {{b}} }{n^2}')),
        limite('', '{{l}}', [('0', 'Limite du dénominateur', 'Le numérateur a lui aussi une limite infinie.'), INF, ('{{eval:l-a}}', 'Nombres combinés', 'Les constantes ne comptent plus quand $n$ est très grand.')], [var('l', '2..9'), A, B], ['On met $n$ en facteur en haut et en bas : les deux quotients tendent vers ${{l}}$.', 'D\'après le théorème des gendarmes, $u_n$ tend vers ${{l}}$.'], H17,
               distinctes('l-a', '0'), enonce=VERIF % (NAT, '\\dfrac{ {{l}}n-{{a}} }{n+1}' + LE + 'u_n' + LE + '\\dfrac{ {{l}}n+{{b}} }{n+1}')),
        limite('', '{{l}}', [('0', 'Constante oubliée', 'Seule la puissance tend vers $0$.'), ('{{eval:l+1}}', 'n remplacé par 0', 'Ici, $n$ devient très grand.'), INF], [var('l', '1..9'), var('k', '1..9')], ['La raison est entre $0$ et $1$ : la puissance tend vers $0$. Les deux suites qui encadrent $u_n$ tendent vers ${{l}}$.', 'D\'après le théorème des gendarmes, $u_n$ tend vers ${{l}}$.'], H17,
               enonce=VERIF % (NAT, '{{l}}' + LE + 'u_n' + LE + '{{l}}+{{eval:k/10;d}}^n'))],
       [{'l': -4, 'a': 3, 'b': 5}, {'l': 4, 'a': 3, 'b': 5}, {'l': 4, 'k': 7}], delay=45)
H17B = 'Encadre $\\cos n$, $\\sin n$ ou $(-1)^n$ entre $-1$ et $1$, puis cherche la limite des deux bornes.'
QUOT = 'Le terme qui oscille reste entre deux nombres ; divisé par une quantité très grande, il tend vers $0$.'
modele('O17b-encadrement-a-trouver', T17 % 2, 'Encadrement à trouver (cos n, sin n, (−1)ⁿ).', 'TSPE-570',
       [limite('{{l}}+\\dfrac{ {{a}}\\cos n}{n}', '{{l}}', [ZERO, ('{{eval:l+a}}', 'Cosinus remplacé par 1', QUOT), ('+\\infty', 'Limite infinie', QUOT)], [var('l', '1..9;±'), A], ['$-1' + LE + '\\cos n' + LE + '1$, donc ${{l}}-\\dfrac{ {{a}} }{n}' + LE + 'u_n' + LE + '{{l}}+\\dfrac{ {{a}} }{n}$.', 'Les deux bornes tendent vers ${{l}}$ : d\'après le théorème des gendarmes, $u_n$ aussi.'], H17B, distinctes('l+a', '0'), debut=N1),
        limite('\\dfrac{ {{a}}n+{{c}}\\sin n}{ {{b}}n}', '{{eval:a/b}}', [('{{eval:(a+c)/b}}', 'Sinus remplacé par 1', QUOT), ('0', 'Limite du dénominateur', 'Le numérateur a lui aussi une limite infinie.'), ('+\\infty', 'Limite du numérateur', 'Le dénominateur a lui aussi une limite infinie.')], [A, B, var('c', '2..9')], ['$u_n=\\dfrac{ {{a}} }{ {{b}} }+\\dfrac{ {{c}}\\sin n}{ {{b}}n}$ et $-1' + LE + '\\sin n' + LE + '1$.', 'Le second terme est encadré par $-\\dfrac{ {{c}} }{ {{b}}n}$ et $\\dfrac{ {{c}} }{ {{b}}n}$, qui tendent vers $0$ : $u_n$ tend vers ${{eval:a/b}}$.'], H17B, debut=N1),
        limite('\\dfrac{ {{a}}\\times(-1)^n}{n+{{b}}}{{l;+}}', '{{l}}', [ZERO, ('{{eval:l+a}}', 'Puissance remplacée par 1', QUOT), ('{{eval:l+a/b}}', 'n remplacé par 0', 'C\'est $u_0$ : ici, $n$ devient très grand.')], [var('l', '1..9;±'), A, B], ['$-1' + LE + '(-1)^n' + LE + '1$, donc $-\\dfrac{ {{a}} }{n+{{b}}}{{l;+}}' + LE + 'u_n' + LE + '\\dfrac{ {{a}} }{n+{{b}}}{{l;+}}$.', 'Les deux bornes tendent vers ${{l}}$ : d\'après le théorème des gendarmes, $u_n$ aussi.'], H17B, distinctes('l+a', '0') + distinctes('l+a/b', '0'))],
       [{'l': -4, 'a': 3}, {'a': 3, 'b': 5, 'c': 4}, {'l': -4, 'a': 3, 'b': 5}], delay=60)
CONC = ['on ne peut pas conclure', '$(u_n)$ tend vers ${{l}}$', '$(u_n)$ tend vers ${{m}}$', '$(u_n)$ tend vers ${{eval:(l+m)/2;d}}$']
PASUNE = 'Les deux suites qui encadrent $u_n$ n\'ont pas la même limite : le théorème des gendarmes ne s\'applique pas.'
E17 = {1: ('Limite de la borne basse', PASUNE), 2: ('Limite de la borne haute', PASUNE), 3: ('Milieu', 'Rien ne dit que $u_n$ se place au milieu.')}
LM = [var('l', '-5..5'), var('d', '1..6'), var('m', 'eval:l+d'), A]
S17 = ['La borne de gauche tend vers ${{l}}$ et celle de droite vers ${{m}}$ : les limites sont différentes.', 'La suite peut osciller entre les deux, ou converger : on ne peut pas conclure.']
modele('O17c-bornes-de-limites-differentes', T17 % 3, 'Deux suites de limites différentes : on ne peut pas conclure.', 'TSPE-570',
       [qcm(VERIF % (N1, '{{l}}-\\dfrac{ {{a}} }{n}' + LE + 'u_n' + LE + '{{m}}+\\dfrac{1}{n}') + Q16, CONC, 0, E17, LM, S17, H17, melanger=True),
        qcm(VERIF % (N1, '{{l}}+\\dfrac{1}{n+1}' + LE + 'u_n' + LE + '{{m}}+\\dfrac{ {{a}} }{n}') + Q16, CONC, 0, E17, LM, S17, H17, melanger=True)],
       [{'l': -1, 'd': 4, 'a': 3}] * 2, delay=45)

# --- Objectif 18 : choisir la méthode ------------------------------------------------------------------------------------
SIX = ['les opérations sur les limites, directement', 'factoriser par le terme le plus fort', 'encadrer la suite (gendarmes)', 'minorer ou majorer la suite (comparaison)', 'utiliser la limite de $q^n$', 'montrer que la suite est monotone et bornée']
Q18 = '\n\nPour étudier sa limite, la méthode la plus adaptée est :'
H18 = 'La suite est-elle donnée par une formule ? Contient-elle une puissance, un terme qui oscille, une forme indéterminée ?'
REC = 'La suite n\'est pas donnée par une formule en $n$.'
M18 = {'fi': 'Il n\'y a pas de forme indéterminée ici.', 'osc': 'Aucun terme n\'oscille ici.', 'pui': 'Il n\'y a pas de puissance d\'exposant $n$ ici.', 'form': 'On a une formule en $n$ : une méthode plus directe suffit.', 'ope': 'Cherche la limite de chaque morceau : les opérations ne permettent pas de conclure.'}


def methode(definition, juste, variables, etapes, conditions=None, **autres):
    messages = {0: M18['ope'], 1: M18['fi'], 2: M18['osc'], 3: M18['osc'], 4: M18['pui'], 5: M18['form']}
    messages.update({int(c[1:]): m for c, m in autres.items()})
    noms = ['Opérations', 'Factorisation', 'Gendarmes', 'Comparaison', 'Limite de qⁿ', 'Monotone et bornée']
    del messages[juste]
    return qcm(definition + Q18, SIX, juste, {i: (noms[i], m) for i, m in messages.items()}, variables, etapes, H18, conditions)


T18, OPT = 'Choisir la méthode pour étudier une limite : cas %d', {'intent': 'method'}
modele('O18a-methode-operations', T18 % 1, 'Opérations.', 'TSPE-385',
       [methode(suite('{{a}}n^2+{{b}}\\sqrt{n}'), 0, [A, B], ['Les deux termes tendent vers $+\\infty$ : la somme aussi, sans forme indéterminée.']),
        methode(suite('\\dfrac{ {{a}} }{n^2+{{b}}n+1}'), 0, [A, B], ['Le numérateur est constant et le dénominateur tend vers $+\\infty$ : le quotient tend vers $0$, sans forme indéterminée.']),
        methode(suite('\\left({{a}}-n\\right)\\left(\\sqrt{n}+{{b}}\\right)'), 0, [A, B], ['Le premier facteur tend vers $-\\infty$, le second vers $+\\infty$ : le produit tend vers $-\\infty$, sans forme indéterminée.'])],
       [{'a': 3, 'b': 5}] * 3, noeud=LIMITES, options=OPT, delay=45)
modele('O18b-methode-factorisation', T18 % 2, 'Factorisation.', 'TSPE-385',
       [methode(suite('n^2-{{a}}n+{{b}}'), 1, [A, B], ['$n^2$ et ${{a}}n$ tendent vers $+\\infty$ : leur différence est une forme indéterminée.', 'On met $n^2$ en facteur.']),
        methode(suite('\\dfrac{ {{a}}n+1}{n^2+{{b}}}'), 1, [A, B], ['Le numérateur et le dénominateur tendent vers $+\\infty$ : c\'est une forme indéterminée.', 'On met $n$ en facteur en haut et $n^2$ en bas.']),
        methode(suite('n-{{a}}\\sqrt{n}'), 1, [A], ['$n$ et ${{a}}\\sqrt{n}$ tendent vers $+\\infty$ : leur différence est une forme indéterminée.', 'On met $n$ ou $\\sqrt{n}$ en facteur.'])],
       [{'a': 3, 'b': 5}, {'a': 3, 'b': 5}, {'a': 3}], noeud=LIMITES, options=OPT, delay=45)
OSCFI = 'Le terme qui oscille n\'a pas de limite : factoriser ne suffit pas.'
modele('O18c-methode-gendarmes', T18 % 3, 'Gendarmes.', 'TSPE-385',
       [methode(suite('\\dfrac{ {{a}}+\\cos n}{n}', N1), 2, [A], ['$\\cos n$ n\'a pas de limite, mais reste entre $-1$ et $1$.', 'On encadre $u_n$ par deux suites qui tendent vers $0$.'], c1=OSCFI, c3='La suite est encadrée par deux suites de même limite finie.', c0='$\\cos n$ n\'a pas de limite : les opérations ne s\'appliquent pas.'),
        methode(suite('{{b}}-\\dfrac{ {{a}}\\sin n}{n^2}', N1), 2, [A, B], ['$\\sin n$ n\'a pas de limite, mais reste entre $-1$ et $1$.', 'On encadre $u_n$ par deux suites qui tendent vers ${{b}}$.'], c1=OSCFI, c3='La suite est encadrée par deux suites de même limite finie.', c0='$\\sin n$ n\'a pas de limite : les opérations ne s\'appliquent pas.'),
        methode(suite('{{b}}+\\dfrac{(-1)^n}{n+{{a}}}'), 2, [A, B], ['$(-1)^n$ n\'a pas de limite, mais reste entre $-1$ et $1$.', 'On encadre $u_n$ par deux suites qui tendent vers ${{b}}$.'], c1=OSCFI, c3='La suite est encadrée par deux suites de même limite finie.', c0='$(-1)^n$ n\'a pas de limite : les opérations ne s\'appliquent pas.', c4='La raison est $-1$ : cette puissance n\'a pas de limite.')],
       [{'a': 3}, {'a': 3, 'b': 5}, {'a': 3, 'b': 5}], noeud=LIMITES, options=OPT, delay=45)
INFI = 'La suite a une limite infinie : une seule inégalité suffit.'
modele('O18d-methode-comparaison', T18 % 4, 'Comparaison.', 'TSPE-385',
       [methode(suite('{{a}}n+{{b}}\\sin n'), 3, [A, B], ['$\\sin n$ n\'a pas de limite, mais $u_n' + GE + '{{a}}n-{{b}}$.', 'On minore $u_n$ par une suite qui tend vers $+\\infty$.'], c0='$\\sin n$ n\'a pas de limite : les opérations ne s\'appliquent pas.', c1=OSCFI, c2=INFI),
        methode(suite('{{a}}\\cos n-n^2'), 3, [A], ['$\\cos n$ n\'a pas de limite, mais $u_n' + LE + '{{a}}-n^2$.', 'On majore $u_n$ par une suite qui tend vers $-\\infty$.'], c0='$\\cos n$ n\'a pas de limite : les opérations ne s\'appliquent pas.', c1=OSCFI, c2=INFI),
        methode(suite('n^2+{{a}}\\times(-1)^n'), 3, [A], ['$(-1)^n$ n\'a pas de limite, mais $u_n' + GE + 'n^2-{{a}}$.', 'On minore $u_n$ par une suite qui tend vers $+\\infty$.'], c0='$(-1)^n$ n\'a pas de limite : les opérations ne s\'appliquent pas.', c1=OSCFI, c2=INFI, c4='La raison est $-1$ : cette puissance n\'a pas de limite.')],
       [{'a': 3, 'b': 5}, {'a': 3}, {'a': 3}], noeud=LIMITES, options=OPT, delay=45)
P18 = 'La formule contient une puissance d\'exposant $n$ : il faut sa limite.'
K = var('k', '1..9')
modele('O18e-methode-limite-de-q-puissance-n', T18 % 5, 'Limite de qⁿ.', 'TSPE-385',
       [methode(suite('{{a}}\\times{{eval:k/10;d}}^n+{{b}}'), 4, [A, B, K], ['C\'est une puissance de raison ${{eval:k/10;d}}$, entre $0$ et $1$ : elle tend vers $0$.'], c0=P18),
        methode(suite('{{b}}-{{a}}\\times\\left(-{{eval:k/10;d}}\\right)^n'), 4, [A, B, K], ['C\'est une puissance de raison $-{{eval:k/10;d}}$, entre $-1$ et $1$ : elle tend vers $0$.'], c0=P18, c2='Encadrer est possible, mais la limite de la puissance suffit : la raison est entre $-1$ et $1$.'),
        methode('$(u_n)$ est la suite géométrique de premier terme $u_0={{a}}$ et de raison $q={{eval:1+k/100;d}}$.', 4, [A, K], ['$u_n={{a}}\\times{{eval:1+k/100;d}}^n$ : c\'est une puissance de raison plus grande que $1$.'], c0='Écris la formule de $u_n$ : elle contient une puissance.', c5='Avec une raison plus grande que $1$, la suite n\'est pas bornée.')],
       [{'a': 3, 'b': 5, 'k': 7}, {'a': 3, 'b': 5, 'k': 7}, {'a': 3, 'k': 4}], noeud=LIMITES, options=OPT, delay=45)
RECUR = 'La suite $(u_n)$ est définie par $u_0=%s$ et, pour tout entier naturel $n$, $u_{n+1}=%s$.'
E18F = {'c0': REC, 'c1': REC, 'c2': REC, 'c3': REC, 'c4': 'Cette suite n\'est pas géométrique.'}
S18F = ['La suite est définie par récurrence, sans formule en $n$.', 'On montre qu\'elle est monotone et bornée : elle converge.']
modele('O18f-methode-monotone-bornee', T18 % 6, 'Suite monotone et bornée.', 'TSPE-385',
       [methode(RECUR % ('1', '\\sqrt{u_n+{{c}}}'), 5, [var('c', '2..20')], S18F, **E18F),
        methode(RECUR % ('{{a}}', '\\dfrac{3u_n+{{c}} }{u_n+3}'), 5, [A, var('c', '2..8')], S18F, ['a^2 != c'], **E18F),
        methode(RECUR % ('0', '\\sqrt{ {{b}}u_n+{{c}}}'), 5, [B, var('c', '2..20')], S18F, **E18F)],
       [{'c': 5}, {'a': 3, 'c': 5}, {'b': 5, 'c': 4}], noeud=LIMITES, options=OPT, delay=45)
