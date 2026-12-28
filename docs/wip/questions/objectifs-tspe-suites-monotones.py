"""Écrit les 17 modèles neufs des objectifs « Suites monotones et bornées » (19 à 24) des suites de Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-suites-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-suites-monotones.py scripts/questions/tspe-objectifs-suites-monotones
"""
import sys

from objectifs_suites_commun import case, err, groupe, qcm, sens, suite, var, variation
from objectifs_tspe_suites_limites import LIMITES
from objectifs_tspe_suites_ranger import ranger

MONO, DEF = LIMITES + ' > convergence monotone', LIMITES + ' > définition'
modele = groupe(sys.argv[1], MONO, ('T_SPE',))
A, B, C = var('a', '2..9'), var('b', '2..9'), var('c', '1..20')
K, MM = var('k', '1..9'), var('m', '1..9')
GE, LE = '\\geqslant ', '\\leqslant '
PT = 'pour tout entier naturel $n$, '

# --- Objectif 19 : majorée, minorée, bornée --------------------------------------------------------------------
BORNES = ['majorée, mais pas minorée', 'minorée, mais pas majorée', 'bornée', 'ni majorée, ni minorée']
H19 = 'Peux-tu trouver un nombre que les termes ne dépassent jamais ? Et un nombre sous lequel ils ne descendent jamais ?'
T19 = 'Dire si une suite est majorée, minorée ou bornée : cas %d'


def bornee(formule, juste, messages, variables, etapes):
    noms = ['Majorée seulement', 'Minorée seulement', 'Bornée', 'Aucune borne']
    return qcm(suite(formule) + '\n\nCette suite est :', BORNES, juste, {i: (noms[i], m) for i, m in messages.items()}, variables, etapes, H19)


HAUT = {0: 'Les termes deviennent aussi grands qu\'on veut.', 2: 'Les termes deviennent aussi grands qu\'on veut.', 3: 'Cherche le plus petit des termes : il minore la suite.'}
BAS = {1: 'Les termes descendent aussi bas qu\'on veut.', 2: 'Les termes descendent aussi bas qu\'on veut.', 3: 'Cherche le plus grand des termes : il majore la suite.'}
modele('O19a-une-seule-borne', T19 % 1, 'Une seule borne.', 'TSPE-384',
       [bornee('n^2+{{a}}n-{{c}}', 1, HAUT, [A, C], ['Tous les termes sont plus grands que $u_0=-{{c}}$, ou égaux : la suite est minorée.', 'Elle tend vers $+\\infty$ : elle n\'est pas majorée.']),
        bornee('{{c}}-{{a}}\\sqrt{n}', 0, BAS, [A, C], ['Tous les termes sont plus petits que $u_0={{c}}$, ou égaux : la suite est majorée.', 'Elle tend vers $-\\infty$ : elle n\'est pas minorée.']),
        bornee('{{a}}^n-{{c}}', 1, HAUT, [A, C], ['${{a}}^n' + GE + '1$ : la suite est minorée par ${{eval:1-c}}$.', 'Elle tend vers $+\\infty$ : elle n\'est pas majorée.'])],
       [{'a': 3, 'c': 5}] * 3, delay=45)
DEUX = {0: 'Les termes ne descendent pas aussi bas qu\'on veut.', 1: 'Les termes ne montent pas aussi haut qu\'on veut.', 3: 'Les termes restent entre deux nombres : lesquels ?'}
modele('O19b-bornee', T19 % 2, 'Bornée.', 'TSPE-384',
       [bornee('{{c}}+\\dfrac{ {{a}} }{n+1}', 2, DEUX, [A, C], ['$0<\\dfrac{ {{a}} }{n+1}' + LE + '{{a}}$.', 'Tous les termes sont entre ${{c}}$ et ${{eval:a+c}}$ : la suite est bornée.']),
        bornee('{{c}}+{{a}}\\cos n', 2, DEUX, [A, C], ['$-1' + LE + '\\cos n' + LE + '1$.', 'Tous les termes sont entre ${{eval:c-a}}$ et ${{eval:c+a}}$ : la suite est bornée.']),
        bornee('{{c}}-{{a}}\\times{{eval:k/10;d}}^n', 2, DEUX, [A, C, K], ['$0<{{eval:k/10;d}}^n' + LE + '1$.', 'Tous les termes sont entre ${{eval:c-a}}$ et ${{c}}$ : la suite est bornée.'])],
       [{'a': 3, 'c': 5}, {'a': 3, 'c': 5}, {'a': 3, 'c': 5, 'k': 7}], delay=45)
AUCUNE = {0: 'Un terme sur deux est aussi grand qu\'on veut.', 1: 'Un terme sur deux descend aussi bas qu\'on veut.', 2: 'Les termes s\'éloignent de plus en plus de $0$.'}
S19 = 'Un terme sur deux devient aussi grand qu\'on veut, l\'autre descend aussi bas qu\'on veut.'
modele('O19c-ni-majoree-ni-minoree', T19 % 3, 'Ni majorée, ni minorée.', 'TSPE-384',
       [bornee('(-{{a}})^n', 3, AUCUNE, [A], ['Les premiers termes sont $1$, $-{{a}}$, ${{eval:a^2}}$, $-{{eval:a^3}}$…', S19]),
        bornee('{{a}}n\\times(-1)^n', 3, AUCUNE, [A], ['Les premiers termes sont $0$, $-{{a}}$, ${{eval:2*a}}$, $-{{eval:3*a}}$…', S19]),
        bornee('{{c}}+(-1)^n\\times n^2', 3, AUCUNE, [C], ['Les premiers termes sont ${{c}}$, ${{eval:c-1}}$, ${{eval:c+4}}$, ${{eval:c-9}}$…', S19])],
       [{'a': 3}, {'a': 3}, {'c': 5}], delay=45)

# --- Objectif 20 : sens de variation d'une suite récurrente ------------------------------------------------------------
T20 = 'Étudier le sens de variation d\'une suite définie par récurrence : cas %d'
H20 = 'Cherche le signe de $u_{n+1}-u_n$.'
CONTR, NI = 'Vérifie le signe : la suite varie dans l\'autre sens.', 'Le signe de $u_{n+1}-u_n$ est le même pour tous les entiers $n$.'
M20 = {0: CONTR, 1: CONTR, 2: NI}


def rec(u0, relation, suite_=''):
    return f'La suite $(u_n)$ est définie par $u_0={u0}$ et, pour tout entier naturel $n$, $u_{{n+1}}={relation}$.{suite_}'


modele('O20a-signe-immediat', T20 % 1, 'Signe de uₙ₊₁ − uₙ immédiat.', 'TSPE-386',
       [sens(rec('-{{a}}', 'u_n+u_n^2+{{c}}'), 0, M20, [A, C], ['$u_{n+1}-u_n=u_n^2+{{c}}$, qui est positif : un carré est toujours positif.', 'La suite est croissante.'], H20),
        sens(rec('{{a}}', 'u_n-(u_n-{{c}})^2'), 1, M20, [A, C], ['$u_{n+1}-u_n=-(u_n-{{c}})^2$, qui est négatif ou nul : un carré est toujours positif.', 'La suite est décroissante.'], H20, ['a != c']),
        sens(rec('{{a}}', 'u_n-\\dfrac{ {{c}} }{n+1}'), 1, M20, [A, C], ['$u_{n+1}-u_n=-\\dfrac{ {{c}} }{n+1}$, qui est négatif.', 'La suite est décroissante.'], H20)],
       [{'a': 3, 'c': 5}] * 3, delay=60, noeud='Suites > Raisonnement par récurrence > structure d\'une récurrence')
H20B = 'Écris $u_{n+1}-u_n$ sous forme factorisée, puis utilise ce qu\'on sait des termes.'
ADM = ' On admet que, ' + PT + '$%s$.'
DIF = '$u_{n+1}-u_n=%s$.'
modele('O20b-signe-avec-une-borne', T20 % 2, 'Signe qui dépend d\'une borne donnée.', 'TSPE-386',
       [sens(rec('{{eval:10*m-d}}', '{{eval:k/10;d}}u_n+{{eval:m*(10-k)}}', ADM % ('u_n' + LE + '{{eval:10*m}}')), 0, M20, [K, MM, var('d', '1..9')], [DIF % '-{{eval:1-k/10;d}}u_n+{{eval:m*(10-k)}}={{eval:1-k/10;d}}({{eval:10*m}}-u_n)', '$u_n' + LE + '{{eval:10*m}}$ : cette différence est positive ou nulle, la suite est croissante.'], H20B),
        sens(rec('{{eval:10*m+d}}', '{{eval:k/10;d}}u_n+{{eval:m*(10-k)}}', ADM % ('u_n' + GE + '{{eval:10*m}}')), 1, M20, [K, MM, var('d', '1..9')], [DIF % '-{{eval:1-k/10;d}}u_n+{{eval:m*(10-k)}}={{eval:1-k/10;d}}({{eval:10*m}}-u_n)', '$u_n' + GE + '{{eval:10*m}}$ : cette différence est négative ou nulle, la suite est décroissante.'], H20B),
        sens(rec('1', '2u_n-\\dfrac{u_n^2}{ {{c}} }', ADM % ('0' + LE + 'u_n' + LE + '{{c}}')), 0, M20, [var('c', '2..12')], [DIF % 'u_n-\\dfrac{u_n^2}{ {{c}} }=\\dfrac{u_n({{c}}-u_n)}{ {{c}} }', '$0' + LE + 'u_n' + LE + '{{c}}$ : les deux facteurs sont positifs ou nuls, la suite est croissante.'], H20B),
        sens(rec('{{eval:c-1}}', '\\dfrac{u_n^2}{ {{c}} }', ADM % ('0' + LE + 'u_n' + LE + '{{c}}')), 1, M20, [var('c', '2..12')], [DIF % '\\dfrac{u_n^2}{ {{c}} }-u_n=\\dfrac{u_n(u_n-{{c}})}{ {{c}} }', '$0' + LE + 'u_n' + LE + '{{c}}$ : le premier facteur est positif, le second négatif ou nul, la suite est décroissante.'], H20B)],
       [{'k': 7, 'm': 2, 'd': 4}, {'k': 7, 'm': 2, 'd': 4}, {'c': 5}, {'c': 5}], delay=90, level=2, noeud='Suites > Raisonnement par récurrence > structure d\'une récurrence')
H20C = 'Calcule $u_1$ et compare-le à $u_0$ : une fonction croissante garde l\'ordre à chaque rang.'
FON = 'La suite $(u_n)$ est définie par $u_0=%s$ et $u_{n+1}=f(u_n)$, où $f(x)=%s$ est croissante sur $[0\\,;+\\infty[$.'
M20C = {0: 'Compare $u_0$ et $u_1$ : $f$ garde cet ordre.', 1: 'Compare $u_0$ et $u_1$ : $f$ garde cet ordre.', 2: 'Une fonction croissante garde l\'ordre : le sens ne change jamais.'}
F20 = {0: '$f$ est croissante : de $u_0' + LE + 'u_1$, on passe à $u_1' + LE + 'u_2$, et ainsi de suite. La suite est croissante.', 1: '$f$ est croissante : de $u_0' + GE + 'u_1$, on passe à $u_1' + GE + 'u_2$, et ainsi de suite. La suite est décroissante.'}
modele('O20c-fonction-croissante', T20 % 3, 'Fonction croissante, en comparant u₀ et u₁.', 'TSPE-386',
       [sens(FON % ('0', '\\sqrt{ {{a}}x+{{c}}}'), 0, M20C, [A, C], ['$u_1=\\sqrt{ {{c}} }$, plus grand que $u_0=0$.', F20[0]], H20C),
        sens(FON % ('{{eval:10*m+d}}', '{{eval:k/10;d}}x+{{eval:m*(10-k)}}'), 1, M20C, [K, MM, var('d', '10..40')], ['$u_1={{eval:k*(10*m+d)/10+m*(10-k);d}}$, plus petit que $u_0={{eval:10*m+d}}$.', F20[1]], H20C),
        sens(FON % ('{{a}}', '\\dfrac{x^2}{ {{eval:a+g}} }'), 1, M20C, [A, var('g', '1..5')], ['$u_1=\\dfrac{ {{eval:a^2}} }{ {{eval:a+g}} }$, plus petit que $u_0={{a}}$ : on divise ${{a}}\\times{{a}}$ par un nombre plus grand que ${{a}}$.', F20[1]], H20C)],
       [{'a': 3, 'c': 5}, {'k': 7, 'm': 2, 'd': 10}, {'a': 3, 'g': 2}], delay=75, level=2, noeud='Suites > Raisonnement par récurrence > structure d\'une récurrence')

# --- Objectif 21 : converge ou non ------------------------------------------------------------------------------------------
QUATRE = ['$(u_n)$ converge', '$(u_n)$ tend vers $+\\infty$', '$(u_n)$ tend vers $-\\infty$', 'on ne peut pas conclure']
T21 = 'Dire si une suite converge : cas %d'
H21 = 'La suite est-elle monotone ? Si oui, est-elle bornée du côté vers lequel elle va ?'


def conclure(sait, juste, messages, variables, etapes, conditions=None):
    noms = ['Convergence', 'Vers +∞', 'Vers −∞', 'Conclusion possible']
    return qcm('On sait seulement que la suite $(u_n)$ ' + sait + '.\n\nQue peut-on en déduire ?', QUATRE, juste, {i: (noms[i], m) for i, m in messages.items()}, variables, etapes, H21, conditions)


ARRET = 'La suite est bornée du côté vers lequel elle va.'
E21 = {1: ARRET, 2: ARRET, 3: 'Un théorème s\'applique : la suite est monotone et bornée du bon côté.'}
modele('O21a-monotone-et-bornee', T21 % 1, 'Monotone et bornée du bon côté.', 'TSPE-384',
       [conclure('est croissante et que, ' + PT + '$u_n' + LE + '{{c}}$', 0, E21, [C], ['La suite est croissante et majorée par ${{c}}$ : d\'après le théorème de convergence monotone, elle converge.']),
        conclure('est décroissante et que, ' + PT + '$u_n' + GE + '{{c}}$', 0, E21, [C], ['La suite est décroissante et minorée par ${{c}}$ : d\'après le théorème de convergence monotone, elle converge.']),
        conclure('vérifie, ' + PT + '${{c}}' + LE + 'u_{n+1}' + LE + 'u_n$', 0, E21, [C], ['$u_{n+1}' + LE + 'u_n$ : la suite est décroissante. Elle est minorée par ${{c}}$.', 'D\'après le théorème de convergence monotone, elle converge.'])],
       [{'c': 5}] * 3, delay=30)
DEP = 'Rien n\'arrête les termes : la suite n\'est pas bornée de ce côté.'
modele('O21b-monotone-non-bornee', T21 % 2, 'Monotone et non bornée.', 'TSPE-569',
       [conclure('est croissante et n\'est pas majorée', 1, {0: DEP, 2: 'La suite est croissante.', 3: 'Un théorème s\'applique : que fait une suite croissante que rien n\'arrête ?'}, [], ['Une suite croissante et non majorée tend vers $+\\infty$.']),
        conclure('est décroissante et n\'est pas minorée', 2, {0: DEP, 1: 'La suite est décroissante.', 3: 'Un théorème s\'applique : que fait une suite décroissante que rien n\'arrête ?'}, [], ['Une suite décroissante et non minorée tend vers $-\\infty$.']),
        conclure('est croissante et que, pour tout réel $A$, il existe un terme plus grand que $A$', 1, {0: DEP, 2: 'La suite est croissante.', 3: 'Traduis la phrase : aucun réel $A$ ne majore la suite.'}, [], ['Aucun réel ne majore la suite : elle est croissante et non majorée.', 'Elle tend vers $+\\infty$.'])],
       [{}] * 3, delay=30, noeud=DEF)
COTE = 'La borne n\'est pas du côté vers lequel va la suite : elle ne l\'arrête pas.'
modele('O21c-informations-insuffisantes', T21 % 3, 'Informations insuffisantes.', 'TSPE-384',
       [conclure('est croissante et que, ' + PT + '$u_n' + GE + '{{c}}$', 3, {0: COTE, 1: 'Elle pourrait être majorée, sans qu\'on le sache.', 2: 'La suite est croissante.'}, [C], ['Une suite croissante est toujours minorée par $u_0$ : on n\'apprend rien.', 'Par exemple, $n+{{c}}$ tend vers $+\\infty$ et ${{eval:c+1}}-\\dfrac{1}{n+1}$ converge.']),
        conclure('vérifie, ' + PT + '$-{{c}}' + LE + 'u_n' + LE + '{{c}}$', 3, {0: 'On ne sait pas si la suite est monotone : elle peut osciller.', 1: 'La suite est majorée.', 2: 'La suite est minorée.'}, [var('c', '2..20')], ['La suite est bornée, mais on ne sait pas si elle est monotone.', 'Par exemple, ${{c}}\\times(-1)^n$ n\'a pas de limite, et $\\dfrac{ {{c}} }{n+1}$ converge.']),
        conclure('est décroissante et que, ' + PT + '$u_n' + LE + '{{c}}$', 3, {0: COTE, 1: 'La suite est décroissante.', 2: 'Elle pourrait être minorée, sans qu\'on le sache.'}, [C], ['Une suite décroissante est toujours majorée par $u_0$ : on n\'apprend rien.', 'Par exemple, ${{c}}-n$ tend vers $-\\infty$ et $\\dfrac{1}{n+1}+{{eval:c-1}}$ converge.'])],
       [{'c': 5}] * 3, delay=45)

# --- Objectif 22 : encadrer la limite -------------------------------------------------------------------------------------------
T22 = 'Encadrer la limite d\'une suite monotone : cas %d'
H22 = 'Le premier terme donne une borne : laquelle ? L\'autre est donnée par l\'énoncé.'
Q22 = '\n\nElle converge vers un réel $\\ell$. Complète avec les nombres de l\'énoncé :\n\n$?' + LE + '\\ell' + LE + '?$'
ECH = 'La plus petite borne s\'écrit à gauche.'
RANGE = [var('a', '-9..5'), var('d', '3..12'), var('m', 'eval:a+d')]


def encadrer(enonce, etapes):
    return variation(enonce + Q22, RANGE, [case('{{a}}', [err('{{m}}', 'Bornes échangées', ECH), err('-\\infty', 'Borne oubliée', 'Un des nombres de l\'énoncé minore tous les termes.')]),
                                           case('{{m}}', [err('{{a}}', 'Bornes échangées', ECH), err('+\\infty', 'Borne oubliée', 'Un des nombres de l\'énoncé majore tous les termes.')])], etapes, H22)


J22 = [{'a': -2, 'd': 7}] * 2
modele('O22a-limite-croissante-majoree', T22 % 1, 'Croissante et majorée.', 'TSPE-384',
       [encadrer('La suite $(u_n)$ est croissante, $u_0={{a}}$ et, ' + PT + '$u_n' + LE + '{{m}}$.', ['La suite est croissante : tous les termes sont plus grands que $u_0={{a}}$, ou égaux.', 'Donc ${{a}}' + LE + 'u_n' + LE + '{{m}}$, et la limite vérifie ${{a}}' + LE + '\\ell' + LE + '{{m}}$.']),
        encadrer('La suite $(u_n)$ vérifie $u_0={{a}}$ et, ' + PT + '$u_n' + LE + 'u_{n+1}' + LE + '{{m}}$.', ['$u_n' + LE + 'u_{n+1}$ : la suite est croissante, donc ses termes sont plus grands que $u_0={{a}}$, ou égaux.', 'La limite vérifie ${{a}}' + LE + '\\ell' + LE + '{{m}}$.'])], J22, delay=45)
modele('O22b-limite-decroissante-minoree', T22 % 2, 'Décroissante et minorée.', 'TSPE-384',
       [encadrer('La suite $(u_n)$ est décroissante, $u_0={{m}}$ et, ' + PT + '$u_n' + GE + '{{a}}$.', ['La suite est décroissante : tous les termes sont plus petits que $u_0={{m}}$, ou égaux.', 'Donc ${{a}}' + LE + 'u_n' + LE + '{{m}}$, et la limite vérifie ${{a}}' + LE + '\\ell' + LE + '{{m}}$.']),
        encadrer('La suite $(u_n)$ vérifie $u_0={{m}}$ et, ' + PT + '${{a}}' + LE + 'u_{n+1}' + LE + 'u_n$.', ['$u_{n+1}' + LE + 'u_n$ : la suite est décroissante, donc ses termes sont plus petits que $u_0={{m}}$, ou égaux.', 'La limite vérifie ${{a}}' + LE + '\\ell' + LE + '{{m}}$.'])], J22, delay=45)
LARGE = 'Une inégalité stricte sur les termes devient large à la limite.'
Q22C = '\n\nElle converge vers un réel $\\ell$. On est sûr que :'
H22C = 'Pense à $1-\\dfrac{1}{n+1}$ : tous ses termes sont plus petits que $1$. Et sa limite ?'
modele('O22c-inegalite-stricte', T22 % 3, 'Inégalité stricte sur les termes, large sur la limite.', 'TSPE-384',
       [qcm('La suite $(u_n)$ est croissante, $u_0={{a}}$ et, ' + PT + '$u_n<{{m}}$.' + Q22C, ['${{a}}' + LE + '\\ell' + LE + '{{m}}$', '${{a}}' + LE + '\\ell<{{m}}$', '$\\ell={{m}}$', '$\\ell>{{m}}$'], 0,
            {1: ('Inégalité stricte gardée', LARGE), 2: ('Limite égale au majorant', 'Le majorant donné n\'est pas forcément la limite.'), 3: ('Sens de l\'inégalité', 'Les termes restent sous ce nombre : la limite aussi.')}, RANGE,
            ['La suite est croissante : ${{a}}' + LE + 'u_n<{{m}}$.', 'À la limite, l\'inégalité stricte devient large : ${{a}}' + LE + '\\ell' + LE + '{{m}}$.'], H22C, melanger=True),
        qcm('La suite $(u_n)$ est décroissante, $u_0={{m}}$ et, ' + PT + '$u_n>{{a}}$.' + Q22C, ['${{a}}' + LE + '\\ell' + LE + '{{m}}$', '${{a}}<\\ell' + LE + '{{m}}$', '$\\ell={{a}}$', '$\\ell<{{a}}$'], 0,
            {1: ('Inégalité stricte gardée', LARGE), 2: ('Limite égale au minorant', 'Le minorant donné n\'est pas forcément la limite.'), 3: ('Sens de l\'inégalité', 'Les termes restent au-dessus de ce nombre : la limite aussi.')}, RANGE,
            ['La suite est décroissante : ${{a}}<u_n' + LE + '{{m}}$.', 'À la limite, l\'inégalité stricte devient large : ${{a}}' + LE + '\\ell' + LE + '{{m}}$.'], H22C, melanger=True)], J22, delay=45)

# --- Objectif 23 : démonstration à remettre dans l'ordre -----------------------------------------------------------------------------
T23 = 'Remettre dans l\'ordre la démonstration d\'une convergence : cas %d'
H23 = 'D\'abord la récurrence en entier, puis ce qu\'elle dit de la suite, puis le théorème.'
C23 = ['La récurrence montre que la suite est monotone et bornée.', 'Le théorème de convergence monotone ne s\'applique qu\'après.']


def convergence(u0, relation, enc, init, hyp, her, bilan):
    return ('La suite $(u_n)$ est définie par $u_0=%s$ et $u_{n+1}=%s$. On démontre qu\'elle converge. Remets les étapes dans l\'ordre.' % (u0, relation),
            ['On note $P(n)$ : « $%s$ ».' % enc, init + ', donc $P(0)$ est vraie.', 'Soit $k$ un entier naturel tel que $%s$.' % hyp, her + ', donc $P(k+1)$ est vraie.', 'Par récurrence, $(u_n)$ est %s.' % bilan, 'D\'après le théorème de convergence monotone, $(u_n)$ converge.'])


ranger(modele, 'O23a-convergence-suite-croissante', T23 % 1, 'Suite croissante.', 'TSPE-385', H23, C23,
       [convergence('3', '\\sqrt{u_n+12}', '0\\leqslant u_n\\leqslant u_{n+1}\\leqslant4', '$u_0=3$ et $u_1=\\sqrt{15}$', '0\\leqslant u_k\\leqslant u_{k+1}\\leqslant4', 'On ajoute $12$, puis on prend la racine : $0\\leqslant u_{k+1}\\leqslant u_{k+2}\\leqslant4$', 'croissante et majorée par $4$'),
        convergence('0', '0{,}5u_n+4', '0\\leqslant u_n\\leqslant u_{n+1}\\leqslant8', '$u_0=0$ et $u_1=4$', '0\\leqslant u_k\\leqslant u_{k+1}\\leqslant8', 'On multiplie par $0{,}5$, puis on ajoute $4$ : $4\\leqslant u_{k+1}\\leqslant u_{k+2}\\leqslant8$', 'croissante et majorée par $8$')], delay=90, noeud=LIMITES)
ranger(modele, 'O23b-convergence-suite-decroissante', T23 % 2, 'Suite décroissante.', 'TSPE-385', H23, C23,
       [convergence('7', '\\sqrt{u_n+2}', '2\\leqslant u_{n+1}\\leqslant u_n', '$u_0=7$ et $u_1=3$', '2\\leqslant u_{k+1}\\leqslant u_k', 'On ajoute $2$, puis on prend la racine : $2\\leqslant u_{k+2}\\leqslant u_{k+1}$', 'décroissante et minorée par $2$'),
        convergence('10', '0{,}4u_n+3', '5\\leqslant u_{n+1}\\leqslant u_n', '$u_0=10$ et $u_1=7$', '5\\leqslant u_{k+1}\\leqslant u_k', 'On multiplie par $0{,}4$, puis on ajoute $3$ : $5\\leqslant u_{k+2}\\leqslant u_{k+1}$', 'décroissante et minorée par $5$')], delay=90, noeud=LIMITES)

# --- Objectif 24 : contre-exemple ----------------------------------------------------------------------------------------------------------
T24 = 'Trouver un contre-exemple sur les suites : cas %d'
H24 = 'Un contre-exemple vérifie le début de l\'affirmation, mais pas la fin.'
Q24 = '« %s »\n\nCette affirmation est fausse. La suite qui le montre est définie par :'
SUIT, HYPO = 'Cette suite vérifie l\'affirmation : elle ne la contredit pas.', 'Cette suite ne vérifie pas le début de l\'affirmation.'


def contre(affirmation, options, suit, variables, etapes, conditions=None):
    """Première option juste ; `suit` : indices des options qui vérifient l'affirmation (les autres sont hors hypothèse)."""
    erreurs = {i: ('Exemple qui confirme', SUIT) if i in suit else ('Hypothèse non vérifiée', HYPO) for i in range(1, 4)}
    return qcm(Q24 % affirmation, ['$%s$' % o for o in options], 0, erreurs, variables, etapes, H24, conditions, melanger=True)


modele('O24a-contre-exemple-bornee', T24 % 1, 'Sur « bornée » et « converge ».', 'TSPE-385',
       [contre('Toute suite bornée converge.', ['u_n={{c}}+{{a}}\\times(-1)^n', 'u_n={{c}}+\\dfrac{ {{a}} }{n+1}', 'u_n={{a}}n+{{c}}', 'u_n=(-{{a}})^n'], [1], [A, C], ['${{c}}+{{a}}\\times(-1)^n$ prend deux valeurs, ${{eval:c+a}}$ et ${{eval:c-a}}$, l\'une après l\'autre.', 'La suite est bornée et n\'a pas de limite.']),
        contre('Toute suite qui ne converge pas tend vers $+\\infty$ ou vers $-\\infty$.', ['u_n={{a}}\\times(-1)^n', 'u_n={{a}}n+{{c}}', 'u_n={{c}}-{{a}}n^2', 'u_n=\\dfrac{ {{c}} }{n+{{a}}}'], [1, 2], [A, C], ['${{a}}\\times(-1)^n$ vaut ${{a}}$ puis $-{{a}}$, l\'un après l\'autre.', 'La suite ne converge pas, et sa limite n\'est pas infinie non plus.'])],
       [{'a': 3, 'c': 5}] * 2, delay=60, noeud=LIMITES)
modele('O24b-contre-exemple-croissante', T24 % 2, 'Sur « croissante » et « tend vers +∞ ».', 'TSPE-385',
       [contre('Toute suite croissante tend vers $+\\infty$.', ['u_n={{c}}-\\dfrac{ {{a}} }{n+1}', 'u_n={{a}}n-{{c}}', 'u_n={{c}}+\\dfrac{ {{a}} }{n+1}', 'u_n=(-{{a}})^n'], [1], [A, C], ['$\\dfrac{ {{a}} }{n+1}$ diminue et tend vers $0$ : ${{c}}-\\dfrac{ {{a}} }{n+1}$ augmente et tend vers ${{c}}$.', 'La suite est croissante et ne tend pas vers $+\\infty$.']),
        contre('Toute suite qui tend vers $+\\infty$ est croissante.', ['u_n=n+{{a}}\\times(-1)^n', 'u_n=n^2+{{c}}', 'u_n={{c}}-\\dfrac{ {{a}} }{n+1}', 'u_n=(-{{a}})^n'], [1], [A, C], ['$n+{{a}}\\times(-1)^n' + GE + 'n-{{a}}$ : la suite tend vers $+\\infty$.', '$u_0={{a}}$ et $u_1={{eval:1-a}}$ : elle n\'est pas croissante.'])],
       [{'a': 3, 'c': 5}] * 2, delay=60, noeud=LIMITES)
modele('O24c-contre-exemple-inegalite', T24 % 3, 'Sur une inégalité entre deux suites.', 'TSPE-385',
       [contre('Si $(u_n)$ converge et si $u_n<{{c}}$ pour tout entier naturel $n$, alors sa limite est strictement plus petite que ${{c}}$.', ['u_n={{c}}-\\dfrac{1}{n+{{a}}}', 'u_n={{eval:c-1}}-\\dfrac{1}{n+{{a}}}', 'u_n={{c}}+\\dfrac{1}{n+{{a}}}', 'u_n={{eval:c-1}}-{{a}}n'], [1], [A, C], ['$\\dfrac{1}{n+{{a}}}$ est positif : tous les termes sont strictement plus petits que ${{c}}$.', 'Pourtant, la limite est égale à ${{c}}$.']),
        contre('Si $u_n' + LE + 'v_n$ pour tout entier naturel $n$ et si $(v_n)$ tend vers $+\\infty$, alors $(u_n)$ tend vers $+\\infty$.', ['u_n={{c}}\\text{ et }v_n=n+{{c}}', 'u_n=n\\text{ et }v_n=n+{{c}}', 'u_n=n+{{c}}\\text{ et }v_n={{c}}', 'u_n=-n\\text{ et }v_n={{c}}'], [1], [C], ['${{c}}' + LE + 'n+{{c}}$ pour tout entier naturel $n$, et $n+{{c}}$ tend vers $+\\infty$.', 'Pourtant, la suite constante égale à ${{c}}$ ne tend pas vers $+\\infty$.'])],
       [{'a': 3, 'c': 5}, {'c': 5}], delay=60, noeud=LIMITES)
