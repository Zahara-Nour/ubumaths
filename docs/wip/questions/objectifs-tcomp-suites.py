"""Écrit les 27 modèles neufs des objectifs du chapitre « suites » de Tle complémentaires.

Paquets validés par David le 2026-12-30 : docs/archive/wip/objectifs-tcomp-suites-progress.md, « Étape 2 ».
Un dossier par groupe. Le titre ne dit pas le cas, la description si. Raison positive seulement.

Usage : python3 docs/wip/questions/objectifs-tcomp-suites.py scripts/questions
"""
import sys

from objectifs_suites_commun import case, choix, distinctes, err, groupe, qcm, spec, suite, var, variation
from objectifs_tspe_suites_limites import LIMITES, MINF, N1, NAT, PINF, limite

BASE = sys.argv[1] + '/tcomp-objectifs-suites-'
GEN = 'Suites > Généralités sur les suites > explicite ou par récurrence'
OPE, CMP, GEO = (LIMITES + ' > ' + x for x in ('opérations', 'comparaison et encadrement', 'suites géométriques'))
AG, REC = 'Suites > Suites arithmético-géométriques', 'Suites > Suites récurrentes'
P, M = '$+\\infty$', '$-\\infty$'
A, B, K, MM, D, J = var('a', '2..9'), var('b', '2..9'), var('k', '1..9'), var('m', '1..9'), var('d', '2..9'), var('j', '1..5')


def rec(u0, relation, nom='u'):
    return f'La suite $({nom}_n)$ est définie par ${nom}_0={u0}$ et, {NAT}, ${nom}_{{n+1}}={relation}$.'


# === Groupe 1 : trouver la limite d'une suite ==================================================================
modele = groupe(BASE + 'limite', CMP, ('T_COMP',))

# --- Objectif 3 : encadrer la limite ------------------------------------------------------------------------------
T3 = 'Encadrer la limite d\'une suite : cas %d'
CONV = 'La suite $(u_n)$ converge vers un réel $\\ell$ et, %s, %s.'
H3 = 'Une inégalité large vraie pour tous les termes reste vraie pour la limite.'
ORDRE = 'Le plus petit nombre s\'écrit à gauche.'
modele('O3a-inegalites-larges', T3 % 1, 'Deux inégalités larges.', 'TCOMP-332',
       [variation(CONV % (NAT, '$u_n\\leqslant {{m}}$ et $u_n\\geqslant {{a}}$') + '\n\n$?\\leqslant \\ell\\leqslant ?$',
                  [var('a', '-9..5'), D, var('m', 'eval:a+d')],
                  [case('{{a}}', [err('{{m}}', 'Bornes échangées', ORDRE)]), case('{{m}}', [err('{{a}}', 'Bornes échangées', ORDRE)])],
                  ['Tous les termes sont compris entre ${{a}}$ et ${{m}}$.', 'La limite aussi : ${{a}}\\leqslant \\ell\\leqslant {{m}}$.'], H3),
        variation(CONV % (NAT, '${{a}}\\leqslant u_n+{{c}}\\leqslant {{m}}$') + '\n\n$?\\leqslant \\ell\\leqslant ?$',
                  [var('a', '1..5'), D, var('m', 'eval:a+d'), var('c', '1..9')],
                  [case('{{eval:a-c}}', [err('{{a}}', 'Nombre ajouté oublié', 'Cette borne est celle de $u_n+{{c}}$ : isole $u_n$.'), err('{{eval:a+c}}', 'Signe', 'Pour isoler $u_n$, soustrais ${{c}}$ partout.')]),
                   case('{{eval:m-c}}', [err('{{m}}', 'Nombre ajouté oublié', 'Cette borne est celle de $u_n+{{c}}$ : isole $u_n$.'), err('{{eval:m+c}}', 'Signe', 'Pour isoler $u_n$, soustrais ${{c}}$ partout.')])],
                  ['On soustrait ${{c}}$ partout : ${{eval:a-c}}\\leqslant u_n\\leqslant {{eval:m-c}}$.', 'La limite vérifie les mêmes inégalités : ${{eval:a-c}}\\leqslant \\ell\\leqslant {{eval:m-c}}$.'],
                  'Encadre d\'abord $u_n$ seul. Puis passe à la limite.')],
       [{'a': -2, 'd': 5}, {'a': 2, 'd': 5, 'c': 4}], delay=45)
STRICT = 'À la limite, une inégalité stricte devient large : les termes peuvent s\'approcher de ce nombre autant qu\'on veut.'
modele('O3b-inegalite-stricte', T3 % 2, 'Inégalité stricte sur les termes, large sur la limite.', 'TCOMP-332',
       [qcm(CONV % (NAT, '$u_n>{{a}}$') + '\n\nOn est sûr que :', ['$\\ell\\geqslant {{a}}$', '$\\ell>{{a}}$', '$\\ell={{a}}$', '$\\ell\\leqslant {{a}}$'], 0,
            {1: ('Inégalité stricte gardée', STRICT), 2: ('Limite égale à la borne', 'La suite peut rester loin de ce nombre.'), 3: ('Sens inversé', 'Tous les termes sont plus grands que ce nombre.')},
            [var('a', '1..9')], ['Tous les termes dépassent ${{a}}$ ; à la limite, l\'inégalité devient large : $\\ell\\geqslant {{a}}$.', 'Exemple où $\\ell={{a}}$ : la suite de terme général ${{a}}+\\dfrac{1}{n+1}$.'],
            'Une suite dont tous les termes dépassent un nombre peut-elle s\'en approcher autant qu\'on veut ?', melanger=True),
        qcm(CONV % (NAT, '$0<u_n<{{m}}$') + '\n\nOn est sûr que :', ['$0\\leqslant \\ell\\leqslant {{m}}$', '$0<\\ell<{{m}}$', '$\\ell=0$', '$\\ell={{m}}$'], 0,
            {1: ('Inégalités strictes gardées', STRICT), 2: ('Limite égale à la borne', 'La suite peut rester loin de $0$.'), 3: ('Limite égale à la borne', 'La suite peut rester loin de ce nombre.')},
            [var('m', '2..9')], ['À la limite, les deux inégalités deviennent larges : $0\\leqslant \\ell\\leqslant {{m}}$.', 'Exemple où $\\ell=0$ : la suite de terme général $\\dfrac{1}{n+1}$.'],
            'Une suite de termes strictement positifs peut-elle tendre vers $0$ ?', melanger=True)],
       [{'a': 4}, {'m': 5}], delay=45)
PASSE = '\n\nPar passage à la limite : '
PREMIER = 'C\'est la borne pour le premier terme : ici, $n$ devient très grand.'
modele('O3c-borne-qui-depend-de-n', T3 % 3, 'Borne qui dépend de n.', 'TCOMP-332',
       [variation(CONV % (N1, '$u_n\\leqslant {{c}}+\\dfrac{ {{b}} }{n}$') + PASSE + '$\\ell\\leqslant ?$', [var('c', '1..9'), B],
                  [case('{{c}}', [err('{{eval:b+c}}', 'n remplacé par 1', PREMIER), err('0', 'Constante oubliée', 'Seul le terme divisé par $n$ tend vers $0$.')])],
                  ['$\\dfrac{ {{b}} }{n}$ tend vers $0$, donc la borne tend vers ${{c}}$.', 'Donc $\\ell\\leqslant {{c}}$.'], 'Vers quel nombre tend la borne quand $n$ devient très grand ?'),
        variation('La suite $(u_n)$ converge vers un réel $\\ell$ et vérifie $u_n\\geqslant {{c}}-{{b}}\\times {{eval:k/10;d}}^n$ pour tout entier naturel $n$.' + PASSE + '$\\ell\\geqslant ?$', [var('c', '1..9'), B, K],
                  [case('{{c}}', [err('{{eval:c-b}}', 'n remplacé par 0', PREMIER), err('0', 'Constante oubliée', 'Seul le terme avec la puissance tend vers $0$.')])],
                  ['${{eval:k/10;d}}^n$ tend vers $0$, donc la borne tend vers ${{c}}$.', 'Donc $\\ell\\geqslant {{c}}$.'], 'Vers quel nombre tend la borne quand $n$ devient très grand ?', ['b != c'])],
       [{'c': 3, 'b': 5}, {'c': 3, 'b': 5, 'k': 7}], delay=45)

# === Groupe 2 : suites géométriques et limites =====================================================================
modele = groupe(BASE + 'geometriques', GEO, ('T_COMP',))

# --- Objectif 6 : formule avec une puissance ------------------------------------------------------------------------
T6, H6 = 'Trouver la limite d\'une suite qui contient une puissance : cas %d', 'Cherche d\'abord la limite de la puissance, d\'après sa raison.'
OUB = ('0', 'Constante oubliée', 'La puissance tend vers $0$, mais il reste un nombre.')
U0 = 'C\'est $u_0$ : ici, $n$ devient très grand.'
INF = ('Raison mal comparée', 'La raison est entre $0$ et $1$ : la puissance ne grandit pas.')
S6 = 'La raison est entre $0$ et $1$ : la puissance tend vers $0$.'
AS, BS = var('a', '2..9;±'), var('b', '1..9;±')
modele('O6a-raison-entre-zero-et-un', T6 % 1, 'a × qⁿ + b, raison entre 0 et 1.', 'TCOMP-209',
       [limite('{{b}}{{a;+}}\\times {{eval:1-t/100;d}}^n', '{{b}}', [OUB, ('{{eval:a+b}}', 'Puissance remplacée par 1', U0), ('{{if:a>0|+\\infty|-\\infty}}', *INF)], [AS, BS, var('t', '1..9')],
               [S6, 'Donc $u_n$ tend vers ${{b}}$.'], H6, ['a+b != 0']),
        limite('{{a}}\\left(\\dfrac{ {{j}} }{ {{eval:j+1}} }\\right)^n{{b;+}}', '{{b}}', [OUB, ('{{eval:a+b}}', 'Puissance remplacée par 1', U0), ('{{if:a>0|+\\infty|-\\infty}}', *INF)], [var('a', '2..9;±'), BS, J],
               [S6, 'Donc $u_n$ tend vers ${{b}}$.'], H6, ['a+b != 0']),
        limite('{{c}}\\left(1-{{eval:k/10;d}}^n\\right)', '{{c}}', [('0', 'Limite de la parenthèse', 'Quand la puissance tend vers $0$, la parenthèse tend vers $1$.'), (PINF, *INF), ('1', 'Facteur oublié', 'La parenthèse tend vers $1$, mais elle est multipliée par un nombre.')], [var('c', '2..60'), K],
               [S6, 'La parenthèse tend vers $1$, donc $u_n$ tend vers ${{c}}$.'], H6)],
       [{'a': -3, 'b': 5, 't': 2}, {'a': 4, 'b': -7, 'j': 2}, {'c': 30, 'k': 7}], delay=45)
H6B = 'Cherche la limite de la puissance, puis celle du dénominateur.'
modele('O6b-puissance-au-denominateur', T6 % 2, 'Puissance au dénominateur.', 'TCOMP-209',
       [limite('\\dfrac{ {{p}} }{1+{{c}}\\times {{eval:k/10;d}}^n}', '{{p}}', [('{{eval:p/(1+c)}}', 'Puissance remplacée par 1', U0), ('0', 'Limite du dénominateur', 'Le dénominateur ne devient pas très grand : il tend vers $1$.'), (PINF, 'Dénominateur pris pour 0', 'Le dénominateur tend vers $1$, pas vers $0$.')], [var('p', '200|300|400|500|600|700|800|900'), D | {'name': 'c'}, K],
               [S6, 'Le dénominateur tend vers $1$, donc $u_n$ tend vers ${{p}}$.'], H6B),
        limite('\\dfrac{ {{eval:b*r}} }{ {{b}}+{{c}}\\times {{eval:k/10;d}}^n}', '{{r}}', [('{{eval:b*r}}', 'Dénominateur oublié', 'Le dénominateur ne tend pas vers $1$ : regarde le nombre seul.'), ('{{eval:b*r/(b+c)}}', 'Puissance remplacée par 1', U0), ('0', 'Limite du dénominateur', 'Le dénominateur ne devient pas très grand : sa limite est finie.')], [B, var('r', '10..60'), var('c', '1..9'), K],
               [S6, 'Le dénominateur tend vers ${{b}}$, donc $u_n$ tend vers $\\dfrac{ {{eval:b*r}} }{ {{b}} }={{r}}$.'], H6B),
        limite('\\dfrac{ {{p}} }{1+{{c}}\\times {{eval:1+t/10;d}}^n}', '0', [('{{p}}', 'Raison mal comparée', 'La raison est plus grande que $1$ : la puissance ne tend pas vers $0$.'), (PINF, 'Limite du dénominateur', 'C\'est le dénominateur qui a une limite infinie, pas le quotient.'), ('{{eval:p/(1+c)}}', 'Puissance remplacée par 1', U0)], [var('p', '200|300|400|500|600|700|800|900'), var('c', '2..9'), var('t', '1..9')],
               ['La raison est plus grande que $1$ : la puissance tend vers ' + P + ', le dénominateur aussi.', 'Donc $u_n$ tend vers $0$.'], H6B)],
       [{'p': 600, 'c': 4, 'k': 5}, {'b': 2, 'r': 30, 'c': 3, 'k': 8}, {'p': 600, 'c': 4, 't': 2}], delay=60)

# --- Objectif 7 : somme qui commence à u₁ --------------------------------------------------------------------------------
H7 = 'Compare avec la somme qui commence un terme plus tôt : quel terme manque ?'
UNQ = 'Cette somme ne commence pas par $1$ : retire le terme qui manque.'
SINF = 'La raison est entre $0$ et $1$ : les termes ajoutés deviennent très petits, la somme a une limite finie.'


def somme(definition, attendu, erreurs, variables, etapes, conditions=None):
    return limite('', attendu, erreurs, variables, etapes, H7, conditions, enonce=definition, nom='S')


modele('O7b-somme-sans-le-premier-terme', 'Trouver la limite d\'une somme de termes d\'une suite géométrique qui commence au rang 1', 'Somme qui commence à u₁.', 'TCOMP-210',
       [somme('Pour tout entier $n\\geqslant1$, on pose $S_n={{eval:k/10;d}}+{{eval:k/10;d}}^2+\\cdots+{{eval:k/10;d}}^n$.', '{{eval:k/(10-k)}}',
              [('{{eval:10/(10-k)}}', 'Somme prise à partir de 1', UNQ), (PINF, 'Limite infinie', SINF), ('{{eval:k/10}}', 'Premier terme', 'C\'est $S_1$ : ici, $n$ devient très grand.')], [K],
              ['$1+{{eval:k/10;d}}+{{eval:k/10;d}}^2+\\cdots+{{eval:k/10;d}}^n$ tend vers $\\dfrac{1}{1-{{eval:k/10;d}}}={{eval:10/(10-k)}}$.', 'On retire le terme $1$ : $S_n$ tend vers ${{eval:k/(10-k)}}$.']),
        somme('Pour tout entier $n\\geqslant1$, on pose $S_n=\\dfrac{1}{ {{r}} }+\\dfrac{1}{ {{r}}^2}+\\cdots+\\dfrac{1}{ {{r}}^n}$.', '{{eval:1/(r-1)}}',
              [('{{eval:r/(r-1)}}', 'Somme prise à partir de 1', UNQ), (PINF, 'Limite infinie', SINF), ('{{eval:1/r}}', 'Premier terme', 'C\'est $S_1$ : ici, $n$ devient très grand.')], [var('r', '2..9')],
              ['La raison est $\\dfrac{1}{ {{r}} }$. En ajoutant $1$ devant, la somme tend vers ${{eval:r/(r-1)}}$.', 'On retire le terme $1$ : $S_n$ tend vers ${{eval:1/(r-1)}}$.']),
        somme('$(u_n)$ est la suite géométrique de premier terme $u_0={{a}}$ et de raison $q={{eval:k/10;d}}$. Pour tout entier $n\\geqslant1$, on pose $S_n=u_1+u_2+\\cdots+u_n$.', '{{eval:a*k/(10-k)}}',
              [('{{eval:10*a/(10-k)}}', 'Somme prise à partir de u₀', 'Cette somme commence à $u_1$, pas à $u_0$.'), (PINF, 'Limite infinie', SINF), ('{{eval:10/(10-k)}}', 'Premier terme oublié', 'C\'est la limite pour une suite qui commence par $1$.')], [A, var('k', '2|4|5|6|8')],
              ['En partant de $u_0$, la somme tend vers $\\dfrac{ {{a}} }{1-{{eval:k/10;d}}}={{eval:10*a/(10-k)}}$.', 'On retire $u_0={{a}}$ : $S_n$ tend vers ${{eval:a*k/(10-k)}}$.'], distinctes('a*k/(10-k)', '10/(10-k)'))],
       [{'k': 6}, {'r': 4}, {'a': 3, 'k': 8}], delay=75, level=2)

# --- Objectif 8 : choisir la méthode ---------------------------------------------------------------------------------------
T8 = 'Choisir la méthode pour trouver une limite : cas %d'
Q8 = '\n\nPour étudier sa limite, la méthode la plus adaptée est :'
QUATRE = ['les opérations sur les limites, directement', 'un encadrement (gendarmes)', 'la limite de $q^n$', 'la formule de la somme $1+q+\\cdots+q^n$']
NOMS8 = ['Opérations', 'Encadrement', 'Limite de qⁿ', 'Formule de la somme']
H8 = 'Cherche un signe : une puissance d\'exposant $n$, une somme avec des pointillés, un terme qui oscille… ou rien de tout cela.'
M8 = {'pas_q': 'Aucune puissance d\'exposant $n$ : il n\'y a pas de suite géométrique ici.', 'pas_somme': 'La formule n\'est pas une longue somme de termes.',
      'pas_oscille': 'Aucun terme n\'oscille : un encadrement ne sert à rien.'}


def methode(definition, juste, messages, variables, etapes, conditions=None):
    return qcm(definition + Q8, QUATRE, juste, {i: (NOMS8[i], m) for i, m in messages.items()}, variables, etapes, H8, conditions)


m0 = {1: M8['pas_oscille'], 2: M8['pas_q'], 3: M8['pas_somme']}
modele('O8a-operations', T8 % 1, 'Opérations.', 'TCOMP-204',
       [methode(suite('{{a}}n^2+{{b}}\\sqrt{n}'), 0, m0, [A, B], ['On connaît la limite de chaque terme : ' + P + '.', 'Par somme, $u_n$ tend vers ' + P + ' : les opérations suffisent.']),
        methode(suite('\\dfrac{ {{a}} }{n}-{{b}}', N1), 0, m0, [A, B], ['$\\dfrac{ {{a}} }{n}$ tend vers $0$.', 'Par somme, $u_n$ tend vers $-{{b}}$ : les opérations suffisent.']),
        methode(suite('({{a}}-n)(\\sqrt{n}+{{b}})'), 0, m0, [A, B], ['${{a}}-n$ tend vers ' + M + ' et $\\sqrt{n}+{{b}}$ vers ' + P + '.', 'Par produit, $u_n$ tend vers ' + M + ' : les opérations suffisent.'])],
       [{'a': 3, 'b': 5}] * 3, noeud=OPE, delay=45)
m1 = {0: 'Un des termes oscille et n\'a pas de limite : les opérations ne suffisent pas.', 2: 'On ne reconnaît pas une suite géométrique de raison positive.', 3: M8['pas_somme']}
m1b = {0: 'On ne connaît pas la formule de $u_n$, seulement un encadrement.', 2: M8['pas_q'], 3: M8['pas_somme']}
modele('O8b-encadrement', T8 % 2, 'Gendarmes.', 'TCOMP-205',
       [methode(suite('{{b}}+\\dfrac{(-1)^n}{n+{{a}}}'), 1, m1, [A, B], ['$(-1)^n$ vaut $1$ ou $-1$ : il oscille, mais reste entre $-1$ et $1$.', 'On encadre donc $u_n$ entre ${{b}}-\\dfrac{1}{n+{{a}}}$ et ${{b}}+\\dfrac{1}{n+{{a}}}$.']),
        methode(suite('\\dfrac{ {{a}}+\\cos n}{n}', N1), 1, m1, [A], ['$\\cos n$ oscille, mais reste entre $-1$ et $1$.', 'On encadre donc $u_n$ entre $\\dfrac{ {{eval:a-1}} }{n}$ et $\\dfrac{ {{eval:a+1}} }{n}$.']),
        methode('La suite $(u_n)$ vérifie, ' + N1 + ', ${{b}}-\\dfrac{1}{n}\\leqslant u_n\\leqslant {{b}}+\\dfrac{ {{a}} }{n}$.', 1, m1b, [A, B], ['L\'énoncé donne un encadrement de $u_n$.', 'Les deux bornes tendent vers ${{b}}$ : on conclut avec le théorème des gendarmes.'])],
       [{'a': 3, 'b': 5}, {'a': 3}, {'a': 3, 'b': 5}], noeud=CMP, delay=45)
m2 = {0: 'Il faut d\'abord connaître la limite de la puissance.', 1: M8['pas_oscille'], 3: M8['pas_somme']}
modele('O8c-limite-de-q-puissance-n', T8 % 3, 'Limite de qⁿ.', 'TCOMP-209',
       [methode(suite('{{a}}\\times {{eval:k/10;d}}^n+{{b}}'), 2, m2, [A, B, K], ['La formule contient une puissance d\'exposant $n$, de raison ${{eval:k/10;d}}$.', 'On cherche d\'abord la limite de cette puissance.']),
        methode(suite('{{b}}-{{a}}\\times {{eval:1+k/100;d}}^n'), 2, m2, [A, B, K], ['La formule contient une puissance d\'exposant $n$, de raison ${{eval:1+k/100;d}}$.', 'On cherche d\'abord la limite de cette puissance.']),
        methode('$(u_n)$ est la suite géométrique de premier terme $u_0={{a}}$ et de raison $q={{eval:k/10;d}}$.', 2, m2, [A, K], ['$u_n={{a}}\\times {{eval:k/10;d}}^n$.', 'On cherche donc la limite de $q^n$.'])],
       [{'a': 3, 'b': 5, 'k': 7}, {'a': 3, 'b': 5, 'k': 4}, {'a': 3, 'k': 7}], delay=45)
m3 = {0: 'Le nombre de termes de la somme augmente avec $n$ : on ne peut pas additionner les limites.', 1: M8['pas_oscille'], 2: 'Ce n\'est pas une puissance seule, mais une somme de puissances.'}
modele('O8d-formule-de-la-somme', T8 % 4, 'Formule de la somme.', 'TCOMP-210',
       [methode(suite('1+{{eval:k/10;d}}+{{eval:k/10;d}}^2+\\cdots+{{eval:k/10;d}}^n'), 3, m3, [K], ['C\'est la somme des puissances successives de ${{eval:k/10;d}}$.', 'On utilise la formule de la somme, puis la limite de la puissance.']),
        methode('$(v_n)$ est la suite géométrique de premier terme $v_0={{a}}$ et de raison ${{eval:k/10;d}}$. Pour tout entier naturel $n$, on pose $u_n=v_0+v_1+\\cdots+v_n$.', 3, m3, [A, K], ['$u_n$ est une somme de termes d\'une suite géométrique.', 'On utilise la formule de la somme, puis la limite de la puissance.']),
        methode(suite('{{a}}+\\dfrac{ {{a}} }{ {{b}} }+\\dfrac{ {{a}} }{ {{b}}^2}+\\cdots+\\dfrac{ {{a}} }{ {{b}}^n}'), 3, m3, [A, B], ['Avec ${{a}}$ en facteur, c\'est la somme des puissances successives de $\\dfrac{1}{ {{b}} }$.', 'On utilise la formule de la somme, puis la limite de la puissance.'], ['a != b'])],
       [{'k': 7}, {'a': 3, 'k': 7}, {'a': 3, 'b': 5}], delay=45)

# === Groupe 3 : suites u(n+1) = a u(n) + b ==============================================================================
modele = groupe(BASE + 'affines', AG, ('T_COMP',))

# --- Objectif 9 : nature --------------------------------------------------------------------------------------------------
T9 = 'Reconnaître la nature d\'une suite définie par récurrence : cas %d'
AR, GE, AGE, AUC = 'arithmétique', 'géométrique', 'arithmético-géométrique', 'aucune des trois'


def associer(items, variables, etapes, hint):
    return variation('Associe chaque relation, vraie pour tout entier naturel $n$, à la nature de la suite.\n\n```associer\ngeste: étiquettes\n'
                     + ''.join(f'- ${f}$ -> {t}\n' for f, t in items) + '```', variables, [], etapes, hint)


def specs_associer(vi, items, valeurs, fausse):
    """Les étiquettes distinctes sont décalées d'un rang : la première porte le dernier numéro. `fausse` : (rang, étiquette, nom)."""
    noms = list(dict.fromkeys(t for _, t in items))
    n = {t: str((i - 1) % len(noms)) for i, t in enumerate(noms)}
    bon = [n[t] for _, t in items]
    faux = list(bon)
    faux[fausse[0]] = n[fausse[1]]
    return [spec('juste', vi, bon, 'correct', valeurs), spec(fausse[2], vi, faux, 'incorrect', valeurs)]


R = 'u_{n+1}='
I9A = [[(R + '{{eval:k/10;d}}u_n+{{b}}', AGE), (R + 'u_n-{{b}}', AR), (R + '{{eval:1+k/100;d}}u_n', GE), (R + 'u_n^2+{{b}}', AUC)],
       [(R + '\\dfrac{u_n}{ {{a}} }', GE), (R + '{{a}}u_n-{{b}}', AGE), (R + '{{a}}u_n+n', AUC), (R + '\\dfrac{1}{2}u_n+{{b}}', AGE)]]
V9 = [[K, B], [A, B]]
H9 = 'Ajoute-t-on toujours le même nombre ? Multiplie-t-on toujours par le même nombre ? Fait-on les deux ?'
modele('O9a-formes-habituelles', T9 % 1, 'Relations sous leur forme habituelle.', 'TCOMP-208',
       [associer(I9A[0], V9[0], ['On ajoute $-{{b}}$ : arithmétique. On multiplie par ${{eval:1+k/100;d}}$ : géométrique.', 'On multiplie par ${{eval:k/10;d}}$, puis on ajoute ${{b}}$ : arithmético-géométrique.', 'Avec $u_n^2$, ce n\'est aucune des trois.'], H9),
        associer(I9A[1], V9[1], ['Diviser par ${{a}}$, c\'est multiplier par $\\dfrac{1}{ {{a}} }$ : géométrique.', 'On multiplie, puis on ajoute un nombre fixe : arithmético-géométrique, deux fois.', 'Dans ${{a}}u_n+n$, le nombre ajouté change avec $n$ : aucune des trois.'], H9)],
       [[], []], [*specs_associer(0, I9A[0], {'k': 8, 'b': 5}, (0, GE, 'nombre ajouté oublié')), *specs_associer(1, I9A[1], {'a': 3, 'b': 5}, (2, AGE, 'n pris pour un nombre fixe'))], delay=75)
I9B = [[('u_{n+1}-u_n={{b}}', AR), (R + '{{a}}(u_n+{{b}})', AGE), ('u_{n+1}-u_n=n', AUC), ('u_{n+1}-u_n={{eval:k/10;d}}u_n', GE)],
       [(R + '\\dfrac{u_n+{{b}} }{2}', AGE), (R + '(u_n+{{b}})^2', AUC), (R + 'u_n-{{eval:k/10;d}}u_n', GE), (R + '\\dfrac{2u_n+{{b}} }{2}', AR)]]
modele('O9b-relations-a-transformer', T9 % 2, 'Relations à transformer.', 'TCOMP-208',
       [associer(I9B[0], [A, B, K], ['$u_{n+1}=u_n+{{b}}$ : arithmétique. $u_{n+1}={{eval:1+k/10;d}}u_n$ : géométrique.', '$u_{n+1}={{a}}u_n+{{eval:a*b}}$ : arithmético-géométrique.', '$u_{n+1}=u_n+n$ : le nombre ajouté change, aucune des trois.'], 'Écris d\'abord chaque relation sous la forme $u_{n+1}=\\ldots$, puis développe.'),
        associer(I9B[1], [B, K], ['$u_{n+1}=0{,}5u_n+{{eval:b/2;d}}$ : arithmético-géométrique.', '$u_{n+1}=u_n+{{eval:b/2;d}}$ : arithmétique.', '$u_{n+1}={{eval:1-k/10;d}}u_n$ : géométrique.', '$u_{n+1}=u_n^2+{{eval:2*b}}u_n+{{eval:b^2}}$ : aucune des trois.'], 'Développe ou réduis d\'abord le membre de droite.')],
       [[], []], [*specs_associer(0, I9B[0], {'a': 3, 'b': 4, 'k': 2}, (3, AR, 'différence prise pour une raison')), *specs_associer(1, I9B[1], {'b': 4, 'k': 5}, (3, AGE, 'fraction non réduite'))], delay=90, level=2)

# --- Objectif 10 : suite constante ------------------------------------------------------------------------------------------
T10 = 'Trouver la suite constante qui vérifie uₙ₊₁ = a uₙ + b : cas %d'
H10 = 'Remplace $u_{n+1}$ et $u_n$ par $\\ell$, puis résous l\'équation.'
VERIF = ('Signe', 'Vérifie ta solution en la remplaçant dans l\'équation.')
AJ = ('Nombre ajouté', 'Ce nombre est ajouté à chaque rang, mais la suite constante ne vaut pas ce nombre.')


def constante(relation, attendu, erreurs, variables, etapes, conditions=None):
    return variation('On cherche une suite constante, égale à $\\ell$, qui vérifie $u_{n+1}=%s$ pour tout entier naturel $n$.\n\n$\\ell=?$' % relation, variables,
                     [case(attendu, [err(*e) for e in erreurs], acceptDecimal=True)], etapes, H10, conditions)


modele('O10a-a-entre-zero-et-un', T10 % 1, 'a entre 0 et 1.', 'TCOMP-213',
       [constante('{{eval:k/10;d}}u_n+{{eval:m*(10-k)}}', '{{eval:10*m}}', [('{{eval:m*(10-k)}}', *AJ), ('-{{eval:10*m}}', *VERIF)], [K, MM],
                  ['$\\ell={{eval:k/10;d}}\\ell+{{eval:m*(10-k)}}$ donne ${{eval:1-k/10;d}}\\ell={{eval:m*(10-k)}}$.', 'Donc $\\ell={{eval:10*m}}$.']),
        constante('{{eval:k/10;d}}u_n-{{eval:m*(10-k)}}', '-{{eval:10*m}}', [('-{{eval:m*(10-k)}}', *AJ), ('{{eval:10*m}}', *VERIF)], [K, MM],
                  ['$\\ell={{eval:k/10;d}}\\ell-{{eval:m*(10-k)}}$ donne ${{eval:1-k/10;d}}\\ell=-{{eval:m*(10-k)}}$.', 'Donc $\\ell=-{{eval:10*m}}$.']),
        constante('\\dfrac{ {{j}} }{ {{eval:j+1}} }u_n+{{b}}', '{{eval:b*(j+1)}}', [('{{b}}', *AJ), ('-{{eval:b*(j+1)}}', *VERIF), ('{{eval:b/(j+1)}}', 'Division au lieu de multiplication', 'Diviser par une fraction, c\'est multiplier par son inverse.')], [J, B],
                  ['$\\ell=\\dfrac{ {{j}} }{ {{eval:j+1}} }\\ell+{{b}}$ donne $\\dfrac{1}{ {{eval:j+1}} }\\ell={{b}}$.', 'Donc $\\ell={{eval:b*(j+1)}}$.'])],
       [{'k': 8, 'm': 2}, {'k': 8, 'm': 2}, {'j': 3, 'b': 5}], noeud=AG + ' > solution constante', delay=60)
AV = var('a', '3..9')
modele('O10b-a-plus-grand-que-un', T10 % 2, 'a plus grand que 1.', 'TCOMP-213',
       [constante('{{a}}u_n+{{eval:m*(a-1)}}', '-{{m}}', [('{{m}}', *VERIF), ('{{eval:m*(a-1)}}', *AJ)], [AV, MM],
                  ['$\\ell={{a}}\\ell+{{eval:m*(a-1)}}$ donne $-{{eval:a-1}}\\ell={{eval:m*(a-1)}}$.', 'Donc $\\ell=-{{m}}$.']),
        constante('{{a}}u_n-{{eval:m*(a-1)}}', '{{m}}', [('-{{m}}', *VERIF), ('-{{eval:m*(a-1)}}', *AJ)], [AV, MM],
                  ['$\\ell={{a}}\\ell-{{eval:m*(a-1)}}$ donne $-{{eval:a-1}}\\ell=-{{eval:m*(a-1)}}$.', 'Donc $\\ell={{m}}$.']),
        constante('{{eval:1+t/100;d}}u_n-{{eval:t*m}}', '{{eval:100*m}}', [('-{{eval:100*m}}', *VERIF), ('-{{eval:t*m}}', *AJ), ('{{m}}', 'Division par le pourcentage', 'Tu as divisé par ${{t}}$ au lieu de ${{eval:t/100;d}}$.')], [var('t', '2..9'), MM],
                  ['$\\ell={{eval:1+t/100;d}}\\ell-{{eval:t*m}}$ donne ${{eval:t/100;d}}\\ell={{eval:t*m}}$.', 'Donc $\\ell={{eval:100*m}}$.'])],
       [{'a': 3, 'm': 4}, {'a': 3, 'm': 4}, {'t': 5, 'm': 4}], noeud=AG + ' > solution constante', delay=60)

# --- Objectif 12 : exprimer u(n), sans la suite auxiliaire --------------------------------------------------------------------
H12 = 'Cherche $\\ell$ tel que $\\ell=a\\times\\ell+b$. La suite $(u_n-\\ell)$ est géométrique.'
LIBRE = {'constraints': {'form': 'off', 'products': 'off'}}
TROIS = [('Suite prise pour géométrique', 'La suite $(u_n)$ n\'est pas géométrique : un nombre est ajouté à chaque rang.'),
         ('Premier terme de u', 'Le premier terme à utiliser est celui de la suite géométrique cachée, pas $u_0$.'), ('Retour à u oublié', 'C\'est la suite géométrique cachée : il faut revenir à $u_n$.')]


def explicite(u0, relation, ell, d, q, signe, variables, conditions=None):
    s = '' if signe > 0 else '-'
    f = f'{s}{d}\\times {q}^n'
    faux = [f'{u0}\\times {q}^n', f'{u0}\\times {q}^n+{ell}', f]
    return variation(rec(u0, relation) + '\n\n$u_n=?$', variables, [case(f + '+' + ell, [err(x, *t) for x, t in zip(faux, TROIS)])],
                     [f'$\\ell={relation.replace("u_n", chr(92) + "ell")}$ donne $\\ell={ell}$.', f'La suite $(u_n-{ell})$ est géométrique, de raison ${q}$ et de premier terme $u_0-{ell}={s}{d}$.', f'Donc $u_n={f}+{ell}$.'], H12, conditions)


AFF = '{{eval:k/10;d}}u_n+{{eval:m*(10-k)}}'
modele('O12c-sans-suite-auxiliaire', 'Exprimer uₙ en fonction de n sans suite auxiliaire donnée', 'L\'élève trouve seul la solution constante.', 'TCOMP-214',
       [explicite('{{eval:10*m+d}}', AFF, '{{eval:10*m}}', '{{d}}', '{{eval:k/10;d}}', 1, [K, MM, D]),
        explicite('{{eval:10*m-d}}', AFF, '{{eval:10*m}}', '{{d}}', '{{eval:k/10;d}}', -1, [K, MM, D]),
        explicite('{{eval:m+d}}', '{{a}}u_n-{{eval:m*(a-1)}}', '{{m}}', '{{d}}', '{{a}}', 1, [var('a', '3..6'), MM, D], ['a != d'])],
       [{'k': 7, 'm': 2, 'd': 4}, {'k': 7, 'm': 2, 'd': 4}, {'a': 3, 'm': 4, 'd': 2}], options=LIBRE, noeud=AG + ' > suite auxiliaire', delay=150, level=2)

# === Groupe 4 : suites u(n+1) = f(u(n)) sur un graphique =======================================================================
modele = groupe(BASE + 'graphique', REC, ('T_COMP',))

# --- Objectif 14 : construire les premiers termes ---------------------------------------------------------------------------------
T14 = 'Construire les premiers termes d\'une suite sur un graphique : cas %d'
H14 = 'De $u_0$, va verticalement jusqu\'à la courbe, puis horizontalement jusqu\'à la droite $y=x$ : tu es au-dessus de $u_1$.'
E14 = ['De $u_0$, on va verticalement jusqu\'à la courbe, puis horizontalement jusqu\'à la droite $y=x$, enfin verticalement jusqu\'à l\'axe : c\'est $u_1$.', 'On recommence à partir de $u_1$, puis de $u_2$.']


def construire(formule, code, u0, maxi, variables, conclusion):
    return variation(f'La suite $(u_n)$ est définie par $u_0={u0}$ et $u_{{n+1}}=f(u_n)$, où $f(x)={formule}$.\n\nPlace $u_1$, $u_2$ et $u_3$ sur l\'axe des abscisses.\n\n'
                     f'```courbe\nx: -0.5 ; {maxi}\ny: -0.5 ; {maxi}\nu(0) = {u0} ; u(n+1) = {code} pour n de 0 à 3 construire 3 nom=C_f\ntaille: moyenne\n'
                     'description: Représentation graphique de la fonction f et droite d\'équation y = x ; u_0 est marqué sur l\'axe des abscisses.\n```', variables, [], [*E14, conclusion], H14)


def specs_construire(vi, valeurs, u0, f, nom, faux):
    u, t = [], u0
    for _ in range(3):
        t = f(t)
        u.append(f'{t:.2f}'.rstrip('0').rstrip('.'))
    suite3 = lambda l: [';'.join(str(x) for x in l[:i + 1]) for i in range(3)]
    return [spec('juste', vi, suite3(u), 'correct', valeurs), spec(nom, vi, suite3(faux), 'incorrect', valeurs)]


modele('O14a-fonction-croissante', T14 % 1, 'Fonction croissante, termes qui descendent.', 'TCOMP-211',
       [construire('\\dfrac{2}{3}x+{{c}}', '2*u(n)/3+{{c}}', '{{eval:3*c+9}}', '{{eval:3*c+10}}', [var('c', '1..2')], '$u_1={{eval:3*c+6}}$ et $u_2={{eval:3*c+4}}$ : les termes diminuent et se rapprochent de ${{eval:3*c}}$.'),
        construire('\\dfrac{x^2}{ {{c}} }', 'u(n)^2/{{c}}', '{{eval:c-1}}', '{{eval:c+1}}', [var('c', '5..6')], 'Les termes diminuent : ils s\'éloignent de ${{c}}$ et se rapprochent de $0$.')],
       [[], []], [*specs_construire(0, {'c': 1}, 12, lambda x: 2 * x / 3 + 1, 'termes placés à la limite', [3, 3, 3]), *specs_construire(1, {'c': 5}, 4, lambda x: x * x / 5, 'termes placés à égale distance', [3, 2, 1])],
       noeud=REC + ' > escalier', delay=120)
modele('O14b-fonction-decroissante', T14 % 2, 'Fonction décroissante : l\'escalier tourne.', 'TCOMP-211',
       [construire('{{c}}-0{,}5x', '{{c}}-0.5*u(n)', '0', '{{eval:c+1}}', [var('c', '3|6')], '$u_1={{c}}$, $u_2={{eval:c/2;d}}$, $u_3={{eval:3*c/4;d}}$ : les termes passent d\'un côté à l\'autre de ${{eval:2*c/3}}$ en s\'en rapprochant.'),
        construire('\\dfrac{12}{x+1}', '12/(u(n)+1)', '{{z}}', '7', [var('z', '1|2')], 'Les termes passent d\'un côté à l\'autre de $3$ en s\'en rapprochant.')],
       [[], []], [*specs_construire(0, {'c': 6}, 0, lambda x: 6 - .5 * x, 'escalier croissant', [6, 6.3, 6.6]), *specs_construire(1, {'z': 1}, 1, lambda x: 12 / (x + 1), 'escalier décroissant', [6, 5, 4])],
       noeud=REC + ' > escalier', delay=120)


def graphique(fonction, u0, maxi, mini='-1'):
    """Courbe de f en rouge, droite y = x en bleu, sans l'escalier. u0 vide : premier terme non donné."""
    debut = f'Une suite vérifie $u_0={u0}$ et $u_{{n+1}}=f(u_n)$.' if u0 else 'Une suite vérifie $u_{n+1}=f(u_n)$, avec $u_0\\geqslant0$.'
    return (debut + ' Voici la courbe de $f$, en rouge, et la droite d\'équation $y=x$, en bleu.\n\n```courbe\n'
            f'x: {mini} ; {maxi}\ny: {mini} ; {maxi}\ngrille: 1 ; 1\n{fonction}   rouge   nom=C_f\ng(x) = x   bleu\ntaille: moyenne\n'
            'description: Courbe de la fonction f et droite d\'équation y = x.\n```')


HG = 'Construis l\'escalier depuis $u_0$ : va verticalement jusqu\'à la courbe, puis horizontalement jusqu\'à la droite $y=x$, et recommence.'
TOURNE = 'Place $u_1$, $u_2$ et $u_3$ : l\'escalier avance toujours dans le même sens.'
SENS_INV = 'Regarde si la courbe est au-dessus ou en dessous de la droite en $u_0$ : cela donne le sens de l\'escalier.'

# --- Objectif 16 : conjecturer la limite -----------------------------------------------------------------------------------------
T16 = 'Conjecturer la limite d\'une suite sur un graphique : cas %d'
Q16 = '\n\nLa suite $(u_n)$ semble :'


def limite_lue(fonction, u0, maxi, valeurs, juste, messages, variables, etapes, conditions=None, mini='-1'):
    options = ['tendre vers ' + P, 'tendre vers ' + M, *(f'tendre vers ${v}$' for v in valeurs), 'ne pas avoir de limite']
    noms = ['Vers +∞', 'Vers −∞', *('Autre nombre' for _ in valeurs), 'Pas de limite']
    return qcm(graphique(fonction, u0, maxi, mini) + Q16, options, juste, {i: (noms[i], m) for i, m in messages.items()}, variables, etapes, HG, conditions)


ELOIGNE = 'L\'escalier s\'éloigne du point d\'intersection.'
modele('O16b-limite-infinie', T16 % 1, 'Limite infinie.', 'TCOMP-212',
       [limite_lue('f(x) = 2*x-{{c}}', '{{eval:c+1}}', '{{eval:c+6}}', ['{{c}}', '0'], 0, {1: SENS_INV, 2: ELOIGNE, 3: SENS_INV, 4: TOURNE}, [var('c', '1..3')],
                   ['En $x={{eval:c+1}}$, la courbe est au-dessus de la droite : les termes augmentent.', 'L\'escalier s\'éloigne du point d\'intersection sans s\'arrêter : la limite semble être ' + P + '.']),
        limite_lue('f(x) = 2*x-{{c}}', '{{eval:c-1}}', '{{eval:c+4}}', ['{{c}}', '0'], 1, {0: SENS_INV, 2: ELOIGNE, 3: 'L\'escalier ne s\'arrête pas à $0$ : continue-le.', 4: TOURNE}, [var('c', '3..5')],
                   ['En $x={{eval:c-1}}$, la courbe est en dessous de la droite : les termes diminuent.', 'L\'escalier s\'éloigne du point d\'intersection sans s\'arrêter : la limite semble être ' + M + '.'], mini='-4'),
        limite_lue('f(x) = x^2/4+{{c}} sur [0 ; 8]', '0', '8', ['{{c}}', '0'], 0, {1: SENS_INV, 2: 'C\'est $u_1$ : continue l\'escalier.', 3: 'C\'est $u_0$ : construis les termes suivants.', 4: TOURNE}, [var('c', '2|3')],
                   ['La courbe est toujours au-dessus de la droite : les termes augmentent.', 'Il n\'y a aucun point d\'intersection pour arrêter l\'escalier : la limite semble être ' + P + '.'])],
       [{'c': 2}, {'c': 4}, {'c': 2}], delay=75)
ALTERNE = 'Place $u_1$, $u_2$ et $u_3$ : les termes ne se rapprochent pas de ce nombre.'
BORNE = 'Place $u_1$, $u_2$ et $u_3$ : les termes reviennent sur leurs pas.'
modele('O16c-pas-de-limite', T16 % 2, 'Pas de limite : la suite oscille entre deux valeurs.', 'TCOMP-212',
       [limite_lue('f(x) = {{eval:2*c}}-x', '{{eval:c-e1}}', '{{eval:2*c+1}}', ['{{c}}', '{{eval:c+e1}}'], 4, {0: BORNE, 1: BORNE, 2: 'L\'escalier tourne autour du point d\'intersection sans s\'en rapprocher.', 3: 'C\'est $u_1$ : que vaut $u_2$ ?'}, [var('c', '3..4'), var('e1', '1..2')],
                   ['$u_1={{eval:c+e1}}$, puis $u_2={{eval:c-e1}}=u_0$ : l\'escalier repasse toujours aux mêmes endroits.', 'Les termes valent tour à tour ${{eval:c-e1}}$ et ${{eval:c+e1}}$ : la suite n\'a pas de limite.']),
        limite_lue('f(x) = {{eval:p*q}}/x sur [0.8 ; {{eval:q+3}}]', '{{p}}', '{{eval:q+3}}', ['{{p}}', '{{q}}'], 4, {0: BORNE, 1: BORNE, 2: 'C\'est $u_0$ : que vaut $u_1$ ?', 3: 'C\'est $u_1$ : que vaut $u_2$ ?'}, [var('p', '2|3'), var('q', '4..5')],
                   ['$u_1={{q}}$, puis $u_2={{p}}=u_0$ : l\'escalier repasse toujours aux mêmes endroits.', 'Les termes valent tour à tour ${{p}}$ et ${{q}}$ : la suite n\'a pas de limite.'])],
       [{'c': 4, 'e1': 2}, {'p': 2, 'q': 4}], delay=75)

# --- Objectif 17 : effet du premier terme --------------------------------------------------------------------------------------------
T17 = 'Prévoir l\'effet du premier terme d\'une suite : cas %d'
PH = [var('p', '1..2'), var('h', '3..4'), var('q', 'eval:p+h')]
ATTIRE_P = 'f(x) = (x^2+{{eval:p*q}})/{{eval:p+q}} sur [0 ; {{eval:q+2}}]'
ATTIRE_Q = 'f(x) = x+(x-{{p}})*({{q}}-x)/{{eval:2*h}} sur [0 ; {{eval:q+2}}]'
Q17 = '\n\nLa suite $(u_n)$ semble :'
OPT17 = ['tendre vers ${{p}}$', 'tendre vers ${{q}}$', 'tendre vers ' + P, 'être constante']
NOMS17 = ['Vers le premier point', 'Vers le second point', 'Vers +∞', 'Constante']
PASCONST = 'En $u_0$, la courbe ne coupe pas la droite : $u_1$ est différent de $u_0$.'
FIXE = 'En $u_0$, la courbe coupe la droite : que vaut $u_1$ ?'


def premier_terme(fonction, u0, juste, messages, etapes):
    return qcm(graphique(fonction, u0, '{{eval:q+2}}') + Q17, OPT17, juste, {i: (NOMS17[i], m) for i, m in messages.items()}, PH, etapes, HG)


modele('O17a-premier-terme-donne', T17 % 1, 'u₀ donné : que fait la suite ?', 'TCOMP-212',
       [premier_terme(ATTIRE_P, '{{eval:q-1}}', 0, {1: SENS_INV, 2: SENS_INV, 3: PASCONST}, ['En $x={{eval:q-1}}$, la courbe est en dessous de la droite : les termes diminuent.', 'L\'escalier descend vers le point d\'abscisse ${{p}}$.']),
        premier_terme(ATTIRE_P, '{{eval:q+1}}', 2, {0: SENS_INV, 1: SENS_INV, 3: PASCONST}, ['En $x={{eval:q+1}}$, la courbe est au-dessus de la droite : les termes augmentent.', 'Aucun point d\'intersection n\'arrête l\'escalier : la suite semble tendre vers ' + P + '.']),
        premier_terme(ATTIRE_Q, '{{eval:p+1}}', 1, {0: SENS_INV, 2: 'Un point d\'intersection arrête l\'escalier.', 3: PASCONST}, ['En $x={{eval:p+1}}$, la courbe est au-dessus de la droite : les termes augmentent.', 'L\'escalier monte vers le point d\'abscisse ${{q}}$.'])],
       [{'p': 1, 'h': 3}] * 3, delay=75)
H17B = 'Essaie un premier terme dans chacune des trois zones séparées par les deux points d\'intersection.'
modele('O17b-choisir-le-premier-terme', T17 % 2, 'Quels u₀ donnent ce comportement ?', 'TCOMP-212',
       [qcm(graphique(ATTIRE_P, '', '{{eval:q+2}}') + '\n\nLa suite $(u_n)$ semble tendre vers ' + P + ' exactement quand $u_0$ appartient à :',
            ['$\\left]{{q}}\\,;+\\infty\\right[$', '$\\left]{{p}}\\,;{{q}}\\right[$', '$\\left[0\\,;{{p}}\\right[$', '$\\left[0\\,;+\\infty\\right[$'], 0,
            {1: ('Entre les deux points', 'Entre les deux points, la courbe est en dessous de la droite : les termes diminuent.'), 2: ('Avant le premier point', 'Avant le premier point, les termes augmentent, mais ce point arrête l\'escalier.'), 3: ('Tous les premiers termes', 'Essaie un premier terme entre les deux points d\'intersection.')},
            PH, ['Après ${{q}}$, la courbe est au-dessus de la droite et rien n\'arrête l\'escalier : la suite tend vers ' + P + '.', 'Avant ${{q}}$, l\'escalier va vers le point d\'abscisse ${{p}}$. En ${{q}}$, la suite est constante.'], H17B, melanger=True),
        qcm(graphique(ATTIRE_P, '', '{{eval:q+2}}') + '\n\nLa suite $(u_n)$ semble tendre vers ${{p}}$ exactement quand $u_0$ appartient à :',
            ['$\\left[0\\,;{{q}}\\right[$', '$\\left[0\\,;{{p}}\\right]$', '$\\left[{{p}}\\,;{{q}}\\right]$', '$\\left[0\\,;+\\infty\\right[$'], 0,
            {1: ('Avant le premier point', 'Essaie aussi un premier terme entre les deux points d\'intersection.'), 2: ('Entre les deux points', 'Essaie aussi un premier terme plus petit, et le second point lui-même.'), 3: ('Tous les premiers termes', 'Essaie un premier terme après le second point d\'intersection.')},
            PH, ['Avant ${{p}}$, les termes augmentent vers ${{p}}$ ; entre ${{p}}$ et ${{q}}$, ils diminuent vers ${{p}}$.', 'En ${{q}}$, la suite est constante ; après ${{q}}$, elle tend vers ' + P + '.'], H17B, melanger=True)],
       [{'p': 1, 'h': 3}] * 2, delay=90, level=2)
CST = 'En $x=%s$, la courbe coupe la droite : $f(%s)=%s$.'
modele('O17c-point-fixe', T17 % 3, 'u₀ à un point d\'intersection : suite constante.', 'TCOMP-212',
       [premier_terme(ATTIRE_P, '{{q}}', 3, {0: FIXE, 1: 'La suite ne s\'approche pas de ce nombre : elle y est déjà. Compare $u_1$ et $u_0$.', 2: FIXE}, [CST % (('{{q}}',) * 3), 'Donc $u_1=u_0$, puis tous les termes sont égaux à ${{q}}$ : la suite est constante.']),
        premier_terme(ATTIRE_Q, '{{p}}', 3, {0: 'La suite ne s\'approche pas de ce nombre : elle y est déjà. Compare $u_1$ et $u_0$.', 1: FIXE, 2: FIXE}, [CST % (('{{p}}',) * 3), 'Donc $u_1=u_0$, puis tous les termes sont égaux à ${{p}}$ : la suite est constante.'])],
       [{'p': 1, 'h': 3}] * 2, delay=60)

# === Groupe 5 : étudier une évolution ===============================================================================================
modele = groupe(BASE + 'evolution', GEN, ('T_COMP',))

# --- Objectif 18 : écart multiplié --------------------------------------------------------------------------------------------------
H18 = 'Écris l\'écart au rang $n+1$ en fonction de l\'écart au rang $n$, puis isole $T_{n+1}$.'


def ecart(contexte, variables):
    return variation(contexte + '\n\nRelation de récurrence : $T_{n+1}=?\\times T_n+?$', variables,
                     [case('{{eval:k/10;d}}', [err('{{eval:1-k/10;d}}', 'Part perdue', 'C\'est la part de l\'écart qui disparaît, pas celle qui reste.')], acceptDecimal=True),
                      case('{{eval:s*(10-k)/10}}', [err('{{s}}', 'Écart non développé', 'C\'est l\'écart qui est multiplié : développe, puis réduis.'), err('-{{eval:s*k/10}}', 'Température de la pièce oubliée', 'Après avoir développé, ajoute la température de la pièce.')])],
                     ['L\'écart au rang $n+1$ est $T_{n+1}-{{s}}={{eval:k/10;d}}(T_n-{{s}})$.', 'Donc $T_{n+1}={{eval:k/10;d}}T_n-{{eval:s*k/10}}+{{s}}={{eval:k/10;d}}T_n+{{eval:s*(10-k)/10}}$.'], H18)


KS = var('k', '6..9')
modele('O18d-ecart-multiplie', 'Traduire une évolution par une relation de récurrence : écart à une valeur fixe', 'Écart à une valeur fixe multiplié par un nombre (loi de Newton).', 'TCOMP-377',
       [ecart('Une soupe à ${{t}}~\\unit{°C}$ refroidit dans une pièce à ${{s}}~\\unit{°C}$. Chaque minute, l\'écart entre sa température et celle de la pièce est multiplié par ${{eval:k/10;d}}$. On note $T_n$ sa température, en degrés, au bout de $n$ minutes.', [var('t', '70|80|90'), var('s', '10|20'), KS]),
        ecart('Une boisson sort du réfrigérateur à ${{t}}~\\unit{°C}$, dans une pièce à ${{s}}~\\unit{°C}$. Chaque minute, l\'écart entre sa température et celle de la pièce est multiplié par ${{eval:k/10;d}}$. On note $T_n$ sa température, en degrés, au bout de $n$ minutes.', [var('t', '4..6'), var('s', '20|30'), KS])],
       [{'t': 80, 's': 20, 'k': 9}, {'t': 5, 's': 20, 'k': 8}], delay=120, level=2)

# --- Objectif 19 : pourcentage -------------------------------------------------------------------------------------------------------
VAL, PC = var('v', '200|300|400|600|700|800|900'), var('p', '2..9')


def pourcentage(contexte, signe, hint):
    q, faux = ('{{eval:1+p/100;d}}', '{{eval:1-p/100;d}}') if signe > 0 else ('{{eval:1-p/100;d}}', '{{eval:1+p/100;d}}')
    op = '+' if signe > 0 else '-'
    return variation(contexte + '\n\nEn fonction de $n$ : $u_n=?$', [VAL, PC],
                     [case('{{v}}\\times ' + q + '^n', [err('{{v}}' + op + '{{eval:v*p/100}}n', 'Évolution prise pour constante', 'Le pourcentage s\'applique à la valeur de l\'année précédente, qui change.'),
                                                       err('{{v}}\\times {{eval:p/100;d}}^n', 'Pourcentage pris pour coefficient', 'Garde aussi la quantité de départ : par combien est-elle multipliée ?'),
                                                       err('{{v}}\\times ' + faux + '^n', 'Sens de l\'évolution', 'Relis l\'énoncé : est-ce une hausse ou une baisse ?')])],
                     ['Chaque année, la quantité est multipliée par $%s$ : la suite est géométrique.' % q, 'Donc $u_n={{v}}\\times %s^n$.' % q], hint)


H19 = 'Par quel nombre multiplie-t-on une quantité qui %s de ${{p}}~\\%%$ ?'
modele('O19c-pourcentage', 'Traduire une évolution en pourcentage par une formule', 'Évolution en pourcentage : a × qⁿ.', 'TCOMP-377',
       [pourcentage('Un village compte ${{v}}$ habitants. Chaque année, sa population augmente de ${{p}}~\\%$. On note $u_n$ le nombre d\'habitants au bout de $n$ années.', 1, H19 % 'augmente'),
        pourcentage('Une machine vaut ${{v}}$ euros. Chaque année, elle perd ${{p}}~\\%$ de sa valeur. On note $u_n$ sa valeur, en euros, au bout de $n$ années.', -1, H19 % 'baisse')],
       [{'v': 600, 'p': 4}] * 2, options=LIBRE, delay=75)

# --- Objectif 20 : valeur d'équilibre --------------------------------------------------------------------------------------------------
T20 = 'Trouver la valeur d\'équilibre d\'une évolution : cas %d'
CST20 = AG + ' > solution constante'
PE = var('p', '4|5|10|20|25')
M20 = var('m', '3..9')


def equilibre(contexte, phrase, relation, erreurs, variables, hint):
    return variation(contexte + '\n\n' + phrase, variables, [case('{{eval:100*m}}', [err(*e) for e in erreurs])],
                     ['Relation : $u_{n+1}=' + relation + '$.', 'La valeur $\\ell$ qui ne change pas vérifie $\\ell=' + relation.replace('u_n', '\\ell') + '$, soit ${{eval:p/100;d}}\\ell={{eval:m*p}}$.', 'Donc $\\ell={{eval:100*m}}$.'], hint)


PCT = ('{{m}}', 'Pourcentage non converti', 'Tu as divisé par ${{p}}$ : un pourcentage se divise d\'abord par $100$.')
H20A = 'À l\'équilibre, ce qui est perdu est égal à ce qui est ajouté.'
modele('O20a-baisse-puis-ajout', T20 % 1, 'Baisse en pourcentage puis ajout, relation à trouver.', 'TCOMP-213',
       [equilibre('Un club compte ${{eval:100*m+z}}$ adhérents. Chaque année, ${{p}}~\\%$ d\'entre eux partent et ${{eval:m*p}}$ nouveaux arrivent.', 'À long terme, le nombre d\'adhérents se stabilise autour de $?$.', '{{eval:1-p/100;d}}u_n+{{eval:m*p}}',
                  [PCT, ('{{eval:100*m+z}}', 'Valeur de départ', 'C\'est la valeur de départ : elle change chaque année.'), ('{{eval:m*p}}', 'Nombre ajouté', 'C\'est le nombre d\'arrivées chaque année, pas le nombre d\'adhérents.')], [PE, M20, var('z', '20|30|40|50')], H20A),
        equilibre('On injecte ${{eval:m*p}}~\\unit{mg}$ d\'un médicament à un patient toutes les heures. Entre deux injections, son organisme élimine ${{p}}~\\%$ de ce qui est présent. On note $u_n$ la quantité présente, en milligrammes, juste après une injection.', 'À long terme, $u_n$ se stabilise autour de $?$.', '{{eval:1-p/100;d}}u_n+{{eval:m*p}}',
                  [PCT, ('{{eval:m*p}}', 'Quantité injectée', 'C\'est la quantité injectée chaque heure : il en reste aussi des heures précédentes.')], [PE, M20], H20A)],
       [{'p': 20, 'm': 5, 'z': 40}, {'p': 20, 'm': 5}], noeud=CST20, delay=105)
H20B = 'La quantité ne change pas quand la hausse compense exactement ce qui est retiré.'
modele('O20b-hausse-puis-retrait', T20 % 2, 'Hausse en pourcentage puis retrait : valeur de départ qui ne change jamais.', 'TCOMP-213',
       [equilibre('Chaque année, un troupeau augmente de ${{p}}~\\%$, puis l\'éleveur vend ${{eval:m*p}}$ animaux.', 'Le troupeau garde toujours la même taille s\'il compte au départ $?$ animaux.', '{{eval:1+p/100;d}}u_n-{{eval:m*p}}',
                  [PCT, ('{{eval:m*p}}', 'Nombre vendu', 'C\'est le nombre d\'animaux vendus, pas la taille du troupeau.'), ('-{{eval:100*m}}', 'Signe', 'Un troupeau ne peut pas compter un nombre négatif d\'animaux : vérifie les signes.')], [PE, M20], H20B),
        equilibre('Chaque année, un compte rapporte ${{p}}~\\%$, puis on retire ${{eval:m*p}}$ euros.', 'La somme sur le compte ne change jamais si elle vaut au départ $?$ euros.', '{{eval:1+p/100;d}}u_n-{{eval:m*p}}',
                  [PCT, ('{{eval:m*p}}', 'Somme retirée', 'C\'est la somme retirée chaque année, pas celle du compte.'), ('-{{eval:100*m}}', 'Signe', 'La somme cherchée est positive : vérifie les signes.')], [PE | {'expression': '2|3|4|5'}, M20], H20B)],
       [{'p': 10, 'm': 5}, {'p': 4, 'm': 5}], noeud=CST20, delay=105)
NN = 'Sur une île, le nombre d\'oiseaux au bout de $n$ années est modélisé par $N_0={{z}}$ et $N_{n+1}=%s$.\n\nLa population d\'équilibre, non nulle, est de $?$ oiseaux.'
DEP20 = ('{{z}}', 'Valeur de départ', 'C\'est la population de départ : calcule $N_1$, elle change.')
ZERO20 = ('0', 'Équilibre nul', 'Une population nulle ne change pas non plus, mais on cherche l\'autre équilibre.')
modele('O20c-verhulst', T20 % 3, 'Modèle de Verhulst, relation donnée.', 'TCOMP-212',
       [variation(NN % 'N_n+0{,}00{{r}}N_n({{eval:100*c}}-N_n)', [var('z', '50|60|80'), var('r', '1|2'), var('c', '3..6')], [case('{{eval:100*c}}', [err(*DEP20), err(*ZERO20)])],
                  ['À l\'équilibre, $N_{n+1}=N_n$ : le terme ajouté, $0{,}00{{r}}N_n({{eval:100*c}}-N_n)$, est nul.', 'Comme $N_n$ n\'est pas nul, ${{eval:100*c}}-N_n=0$ et l\'équilibre est ${{eval:100*c}}$.'], 'À l\'équilibre, $N_{n+1}=N_n$ : que vaut alors le terme ajouté ?'),
        variation(NN % '1{,}{{c}}N_n-0{,}001N_n^2', [var('z', '50|60|80'), var('c', '2..7')], [case('{{eval:100*c}}', [err(*DEP20), err(*ZERO20), err('{{eval:1000+100*c}}', 'Membre de droite annulé', 'Pour cette valeur, la population devient nulle : on cherche celle qui ne change pas.')])],
                  ['À l\'équilibre, $x=1{,}{{c}}x-0{,}001x^2$, donc $0{,}{{c}}x-0{,}001x^2=0$.', 'On factorise : $x(0{,}{{c}}-0{,}001x)=0$.', 'Comme $x$ n\'est pas nul, $x$ vaut $\\dfrac{0{,}{{c}} }{0{,}001}$, soit ${{eval:100*c}}$.'], 'À l\'équilibre, $N_{n+1}=N_n=x$ : écris l\'équation, puis factorise par $x$.')],
       [{'z': 60, 'r': 2, 'c': 5}, {'z': 60, 'c': 5}], noeud=REC + ' > point fixe', delay=120, level=2)
