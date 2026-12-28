"""Écrit les 22 modèles neufs des objectifs « Raisonner par récurrence » (1 à 7) des suites de Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-suites-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si. `k` et `q` sont des lettres de l'énoncé : jamais des variables.

Usage : python3 docs/wip/questions/objectifs-tspe-suites-recurrence.py scripts/questions/tspe-objectifs-suites-recurrence
"""
import sys

from objectifs_suites_commun import case, distinctes, err, groupe, qcm, var, variation
from objectifs_tspe_suites_ranger import ranger

HER = 'Suites > Raisonnement par récurrence > structure d\'une récurrence'
modele = groupe(sys.argv[1], HER, ('T_SPE',))
LIBRE = {'pattern': 'u'}
PREUVE = 'On veut démontrer par récurrence que, '
NAT = 'pour tout entier naturel $n$, '
P = '$P(n)$ : « $%s$ ».'
SUP = '\\geqslant '
INF = '\\leqslant '
ET = ' et, pour tout entier naturel $n$, '


def litt(attendu, erreurs):
    """Case qui contient k ou q : toute écriture de même valeur est juste."""
    return case(attendu, erreurs, LIBRE)


def rec(u0, relation):
    return f'La suite $(u_n)$ est définie par $u_0={u0}${ET}$u_{{n+1}}={relation}$.'


# --- Objectif 1 : initialiser -----------------------------------------------------------------------
H1 = 'Cherche le premier entier pour lequel la propriété est annoncée, puis remplace $n$ par cet entier.'
modele('O1a-initialiser-rang-annonce', 'Initialiser une récurrence : cas 1', 'Rang annoncé par l\'énoncé, avec le calcul à ce rang.', 'TSPE-304',
       [variation('Pour tout entier $n' + SUP + '{{r}}$, on note ' + P % ('{{b}}^n' + SUP + '{{a}}n+{{c}}') + ' On veut démontrer par récurrence que toutes ces propriétés sont vraies.\n\nL\'initialisation se fait au rang $?$.\n\nÀ ce rang, le membre de gauche vaut $?$ et le membre de droite vaut $?$.',
                  [var('r', '2..4'), var('b', '2..4'), var('a', '2..5'), var('c', '1..6')],
                  [case('{{r}}', [err('0', 'Rang 0 par habitude', 'La propriété n\'est annoncée qu\'à partir de $n={{r}}$.'), err('1', 'Rang 1 par habitude', 'La propriété n\'est annoncée qu\'à partir de $n={{r}}$.')]),
                   case('{{eval:b^r}}', [err('{{eval:b*r}}', 'Produit au lieu d\'une puissance', 'C\'est une puissance, pas un produit.'), err('1', 'Calcul au rang 0', 'Remplace $n$ par le rang de l\'initialisation.')]),
                   case('{{eval:a*r+c}}', [err('{{c}}', 'Calcul au rang 0', 'Remplace $n$ par le rang de l\'initialisation.'), err('{{eval:a*(r+c)}}', 'Parenthèses en trop', 'Seul $n$ est multiplié par ${{a}}$.')])],
                  ['La propriété est annoncée pour $n' + SUP + '{{r}}$ : on commence au rang ${{r}}$.', '${{b}}^{ {{r}} }={{eval:b^r}}$ et ${{a}}\\times{{r}}+{{c}}={{eval:a*r+c}}$. Comme ${{eval:b^r}}' + SUP + '{{eval:a*r+c}}$, $P({{r}})$ est vraie.'],
                  H1, ['b^r >= a*r+c'] + distinctes('b^r', 'b*r')),
        variation('Pour tout entier $n' + SUP + '1$, on note ' + P % '{{a}}+{{eval:2*a}}+\\cdots+{{a}}n=\\dfrac{ {{a}}n(n+1)}{2}' + ' On veut démontrer par récurrence que toutes ces propriétés sont vraies.\n\nL\'initialisation se fait au rang $?$.\n\nÀ ce rang, la somme de gauche vaut $?$ et le membre de droite vaut $?$.',
                  [var('a', '3..12')],
                  [case('1', [err('0', 'Rang 0 par habitude', 'La propriété n\'est annoncée qu\'à partir de $n=1$.'), err('2', 'Rang 2', 'Commence au premier entier annoncé.')]),
                   case('{{a}}', [err('{{eval:3*a}}', 'Deux termes', 'Au rang $1$, la somme n\'a qu\'un seul terme.'), err('0', 'Aucun terme', 'Au rang $1$, la somme a un terme.')]),
                   case('{{a}}', [err('{{eval:2*a}}', 'Division oubliée', 'N\'oublie pas de diviser par $2$.'), err('0', 'Calcul au rang 0', 'Remplace $n$ par le rang de l\'initialisation.')])],
                  ['La propriété est annoncée pour $n' + SUP + '1$ : on commence au rang $1$.', 'La somme n\'a alors qu\'un terme, ${{a}}$, et $\\dfrac{ {{a}}\\times1\\times2}{2}={{a}}$ : $P(1)$ est vraie.'], H1)],
       [{'r': 3, 'b': 3, 'a': 4, 'c': 2}, {'a': 5}], delay=75)
modele('O1b-initialiser-rang-a-trouver', 'Initialiser une récurrence : cas 2', 'Premier rang à trouver : inégalité fausse aux premiers rangs.', 'TSPE-304',
       [variation('Pour tout entier naturel $n$, on note ' + P % ('{{b}}^n' + SUP + '{{a}}n+{{c}}') + '\n\nOn a démontré que, pour tout entier $k' + SUP + '1$, si $P(k)$ est vraie, alors $P(k+1)$ est vraie.\n\n'
                  'Le plus petit rang auquel on peut initialiser la récurrence est $?$.',
                  [var('b', '2|3'), var('r', '3..5'), var('a', '3..12'), var('c', '2..30')],
                  [case('{{r}}', [err('1', 'Rang 1', '$P(1)$ est fausse : compare les deux membres pour $n=1$.'), err('{{eval:r-1}}', 'Un rang trop tôt', 'Au rang ${{eval:r-1}}$, l\'inégalité est encore fausse.'),
                                  err('{{eval:r+1}}', 'Un rang trop tard', 'L\'inégalité est déjà vraie un rang plus tôt.')])],
                  ['Au rang ${{eval:r-1}}$ : ${{b}}^{ {{eval:r-1}} }={{eval:b^(r-1)}}<{{eval:a*(r-1)+c}}$, donc $P({{eval:r-1}})$ est fausse. Aux rangs plus petits aussi.',
                   'Au rang ${{r}}$ : ${{b}}^{ {{r}} }={{eval:b^r}}' + SUP + '{{eval:a*r+c}}$, donc $P({{r}})$ est vraie : on initialise au rang ${{r}}$.'],
                  'Calcule les deux membres pour $n=1$, $n=2$, $n=3$…, jusqu\'à ce que l\'inégalité soit vraie.', ['b^r >= a*r+c', 'b^(r-1) < a*(r-1)+c'])],
       [{'b': 2, 'r': 4, 'a': 3, 'c': 2}], delay=90, level=2)
RIEN = ['rien : l\'initialisation manque', '$P(n)$ est vraie pour tout entier $n$ annoncé', '$P(n)$ est vraie à partir d\'un certain rang', '$P(n)$ est vraie seulement au premier rang']
E1C = {1: ('Initialisation oubliée', 'L\'hérédité ne suffit pas : vérifie la propriété au premier rang.'), 2: ('Vraie plus tard', 'Il faudrait trouver un rang où la propriété est vraie.'),
       3: ('Premier rang', 'Fais le calcul au premier rang : la propriété y est fausse.')}
H1C = 'Une récurrence a deux étapes. Fais le calcul au premier rang.'
Q1C = '\n\nOn a démontré que, si $P(k)$ est vraie, alors $P(k+1)$ est vraie.\n\nOn peut en conclure :'
modele('O1c-initialisation-fausse', 'Initialiser une récurrence : cas 3', 'Hérédité vraie, initialisation fausse.', 'TSPE-304',
       [qcm('Pour tout entier $n' + SUP + '1$, on note ' + P % '1+2+\\cdots+n=\\dfrac{n(n+1)}{2}+{{c}}' + Q1C, RIEN, 0, E1C, [var('c', '1..9')],
            ['Au rang $1$, la somme vaut $1$ et le membre de droite vaut ${{eval:1+c}}$ : $P(1)$ est fausse.', 'Sans initialisation, on ne peut rien conclure.'], H1C, melanger=True),
        qcm(rec('{{a}}', '2u_n-{{c}}') + ' On note ' + P % ('u_n' + SUP + '{{c}}') + Q1C, RIEN, 0, E1C, [var('c', '5..20'), var('a', '1..4')],
            ['Au rang $0$, $u_0={{a}}<{{c}}$ : $P(0)$ est fausse.', 'Sans initialisation, on ne peut rien conclure.'], H1C, melanger=True),
        qcm('Pour tout entier naturel $n$, on note $P(n)$ : « ${{a}}^n+{{c}}$ est un multiple de ${{eval:a-1}}$ ».' + Q1C, RIEN, 0, E1C, [var('a', '5..9'), var('c', '1..6')],
            ['Au rang $0$, ${{a}}^0+{{c}}={{eval:1+c}}$ n\'est pas un multiple de ${{eval:a-1}}$ : $P(0)$ est fausse.', 'Sans initialisation, on ne peut rien conclure.'], H1C, ['mod(c+1,a-1) != 0'], melanger=True)],
       [{'c': 4}, {'c': 7, 'a': 3}, {'a': 6, 'c': 2}], delay=45)

# --- Objectif 2 : la propriété au rang k + 1 -------------------------------------------------------------
H2 = 'Remplace $n$ par $(k + 1)$, avec ses parenthèses, partout où il apparaît.'
RANGK = 'C\'est la propriété au rang $k$.'
PARTOUT = 'Remplace $n$ partout, sans oublier les parenthèses.'
Q2 = '\n\nAu rang $k + 1$, la propriété s\'écrit : $u_{k+1}=?$'
modele('O2a-rang-suivant-formule', 'Écrire la propriété au rang k + 1 : cas 1', 'Formule du terme général.', 'TSPE-304',
       [variation('Pour tout entier naturel $n$, on note ' + P % 'u_n={{a}}\\times{{b}}^n{{c;+}}' + Q2, [var('a', '2..9'), var('b', '2..9'), var('c', '1..9;±')],
                  [litt('{{a}}\\times{{b}}^{k+1}{{c;+}}', [err('{{a}}\\times{{b}}^k{{eval:c+1;+}}', 'Ajout hors de l\'exposant', 'C\'est l\'exposant qui augmente de $1$.'), err('{{a}}\\times{{b}}^k{{c;+}}', 'Rang k', RANGK),
                                                              err('{{a}}\\times{{b}}^{k+1}{{eval:c+1;+}}', 'Constante changée', 'Seul $n$ est remplacé : les autres nombres ne changent pas.')])],
                  ['On remplace $n$ par $k + 1$ dans l\'exposant : $u_{k+1}={{a}}\\times{{b}}^{k+1}{{c;+}}$.'], H2, ['a != b', 'c != -1']),
        variation('Pour tout entier naturel $n$, on note ' + P % 'u_n=n^2+{{b}}n{{c;+}}' + Q2, [var('b', '2..9'), var('c', '1..9;±')],
                  [litt('(k+1)^2+{{b}}(k+1){{c;+}}', [err('(k+1)^2+{{b}}k{{c;+}}', 'Un seul n remplacé', PARTOUT), err('k^2+1+{{b}}(k+1){{c;+}}', 'Carré sans parenthèses', 'C\'est $k + 1$ tout entier qui est au carré.'), err('k^2+{{b}}k{{c;+}}', 'Rang k', RANGK)])],
                  ['On remplace $n$ par $(k + 1)$ partout : $u_{k+1}=(k+1)^2+{{b}}(k+1){{c;+}}$.'], H2),
        variation('Pour tout entier naturel $n$, on note ' + P % 'u_n=\\dfrac{ {{a}} }{ {{b}}n+{{c}}}' + Q2, [var('a', '1..9'), var('b', '2..9'), var('c', '1..9')],
                  [litt('\\frac{ {{a}} }{ {{b}}(k+1)+{{c}}}', [err('\\frac{ {{a}} }{ {{b}}k+{{eval:c+1}}}', 'Parenthèses oubliées', '${{b}}$ multiplie $k + 1$ tout entier.'), err('\\frac{ {{a}} }{ {{b}}k+{{c}}}', 'Rang k', RANGK)])],
                  ['On remplace $n$ par $(k + 1)$ : $u_{k+1}=\\dfrac{ {{a}} }{ {{b}}(k+1)+{{c}}}=\\dfrac{ {{a}} }{ {{b}}k+{{eval:b+c}}}$.'], H2)],
       [{'a': 3, 'b': 5, 'c': -4}, {'b': 3, 'c': 5}, {'a': 2, 'b': 3, 'c': 4}], delay=45)
Q2B = '\n\nAu rang $k + 1$, le dernier terme de la somme est $?$ et le membre de droite est $?$.'
DERNIER = 'C\'est le dernier terme au rang $k$ : il en faut un de plus.'
modele('O2b-rang-suivant-somme', 'Écrire la propriété au rang k + 1 : cas 2', 'Somme : dernier terme et résultat.', 'TSPE-304',
       [variation('Pour tout entier $n' + SUP + '1$, on note ' + '$P(n)$ : « $1\\times2+2\\times3+\\cdots+n(n+1)$ est égal à $\\dfrac{n(n+1)(n+2)}{3}$ ».' + Q2B, [],
                  [litt('(k+1)(k+2)', [err('k(k+1)', 'Dernier terme au rang k', DERNIER), err('k(k+2)', 'Un seul n remplacé', PARTOUT)]),
                   litt('\\frac{(k+1)(k+2)(k+3)}{3}', [err('\\frac{k(k+1)(k+2)}{3}', 'Rang k', RANGK), err('\\frac{(k+1)(k+1)(k+2)}{3}', 'Un seul n remplacé', PARTOUT)])],
                  ['Dernier terme : $(k+1)\\big((k+1)+1\\big)=(k+1)(k+2)$.', 'Membre de droite : $\\dfrac{(k+1)(k+2)(k+3)}{3}$.'], H2),
        variation('Pour tout entier $n' + SUP + '1$, on note ' + P % '1^2+2^2+\\cdots+n^2=\\dfrac{n(n+1)(2n+1)}{6}' + Q2B, [],
                  [litt('(k+1)^2', [err('k^2', 'Dernier terme au rang k', DERNIER), err('k^2+1', 'Carré sans parenthèses', 'C\'est $k + 1$ tout entier qui est au carré.')]),
                   litt('\\frac{(k+1)(k+2)(2k+3)}{6}', [err('\\frac{(k+1)(k+2)(2k+2)}{6}', 'Parenthèses oubliées', 'Dans $2n + 1$, le $2$ multiplie $k + 1$ tout entier.'), err('\\frac{k(k+1)(2k+1)}{6}', 'Rang k', RANGK)])],
                  ['Dernier terme : $(k+1)^2$.', '$2(k+1)+1=2k+3$, donc le membre de droite est $\\dfrac{(k+1)(k+2)(2k+3)}{6}$.'], H2),
        variation('Pour tout entier $n' + SUP + '1$, on note ' + P % '{{a}}+{{eval:2*a}}+\\cdots+{{a}}n=\\dfrac{ {{a}}n(n+1)}{2}' + Q2B, [var('a', '3..12')],
                  [litt('{{a}}(k+1)', [err('{{a}}k', 'Dernier terme au rang k', DERNIER), err('{{a}}k+1', 'Parenthèses oubliées', '${{a}}$ multiplie $k + 1$ tout entier.')]),
                   litt('\\frac{ {{a}}(k+1)(k+2)}{2}', [err('\\frac{ {{a}}k(k+1)}{2}', 'Rang k', RANGK), err('\\frac{ {{a}}(k+1)(k+1)}{2}', 'Un seul n remplacé', PARTOUT)])],
                  ['Dernier terme : ${{a}}(k+1)$.', 'Membre de droite : $\\dfrac{ {{a}}(k+1)(k+2)}{2}$.'], H2)],
       [{}, {}, {'a': 5}], delay=75)
modele('O2c-rang-suivant-inegalite', 'Écrire la propriété au rang k + 1 : cas 3', 'Inégalité.', 'TSPE-304',
       [variation('Pour tout entier naturel $n$, on note ' + P % ('{{b}}^n' + SUP + '{{a}}n+1') + '\n\nAu rang $k + 1$, la propriété s\'écrit : $?' + SUP + '?$', [var('b', '3..9'), var('a', '2..8')],
                  [litt('{{b}}^{k+1}', [err('{{b}}^k', 'Rang k', RANGK), err('{{b}}^k+1', 'Ajout hors de l\'exposant', 'C\'est l\'exposant qui augmente de $1$.')]),
                   litt('{{a}}(k+1)+1', [err('{{a}}k+1', 'Rang k', RANGK), err('{{a}}k+2', 'Parenthèses oubliées', '${{a}}$ multiplie $k + 1$ tout entier.')])],
                  ['On remplace $n$ par $(k + 1)$ : ${{b}}^{k+1}' + SUP + '{{a}}(k+1)+1$.'], H2, ['a < b']),
        qcm('La suite $(u_n)$ vérifie une relation de récurrence. Pour tout entier naturel $n$, on note ' + P % ('{{a}}' + INF + 'u_n' + INF + 'u_{n+1}' + INF + '{{b}}') + '\n\nAu rang $k + 1$, la propriété s\'écrit :',
            ['$%s$' % t.replace('<=', INF) for t in ['{{a}}<=u_{k+1}<=u_{k+2}<={{b}}', '{{a}}<=u_{k}<=u_{k+1}<={{b}}', '{{eval:a+1}}<=u_{k+1}<=u_{k+2}<={{eval:b+1}}', '{{a}}<=u_{k}+1<=u_{k+1}+1<={{b}}']], 0,
            {1: ('Rang k', RANGK), 2: ('Bornes changées', 'Les bornes ne dépendent pas de $n$ : elles ne changent pas.'), 3: ('Ajout au terme', 'C\'est le rang qui augmente de $1$, pas le terme.')},
            [var('a', '0..4'), var('b', '6..12')], ['$u_n$ devient $u_{k+1}$ et $u_{n+1}$ devient $u_{k+2}$ ; les bornes ne changent pas.'], 'Remplace $n$ par $k + 1$ dans chaque indice.', melanger=True)],
       [{'b': 5, 'a': 3}, {'a': 1, 'b': 8}], delay=45)

# --- Objectif 3 : hérédité, formule d'une suite --------------------------------------------------------------
HYP = '\n\nHérédité : on suppose que, pour un entier naturel $k$, $u_k=%s$. Complète :\n\n'
H3 = 'Remplace $u_k$ par la formule supposée vraie, puis développe.'
modele('O3a-heredite-relation-affine', 'Démontrer la formule d\'une suite par récurrence : cas 1', 'Relation uₙ₊₁ = a uₙ + b.', 'TSPE-386',
       [variation(rec('{{eval:l+c}}', '{{b}}u_n{{eval:l*(1-b);+}}') + ' ' + PREUVE + NAT + '$u_n={{c}}\\times{{b}}^n{{l;+}}$.' + HYP % '{{c}}\\times{{b}}^k{{l;+}}' + '$u_{k+1}={{b}}u_k{{eval:l*(1-b);+}}$, donc :\n\n$u_{k+1}=?\\times{{b}}^k+?$',
                  [var('b', '2..6'), var('l', '1..9;±'), var('c', '2..9')],
                  [case('{{eval:b*c}}', [err('{{c}}', 'Coefficient oublié', 'Tout $u_k$ est multiplié par ${{b}}$.'), err('{{eval:b+c}}', 'Somme au lieu d\'un produit', 'On multiplie par ${{b}}$, on ne l\'ajoute pas.')]),
                   case('{{l}}', [err('{{eval:b*l}}', 'Nombre ajouté oublié', 'N\'oublie pas le nombre ajouté à la fin de la relation.'), err('{{eval:l+l*(1-b)}}', 'Développement incomplet', 'La constante aussi est multipliée par ${{b}}$.')])],
                  ['$u_{k+1}={{b}}\\left({{c}}\\times{{b}}^k{{l;+}}\\right){{eval:l*(1-b);+}}$.', 'On développe : $u_{k+1}={{eval:b*c}}\\times{{b}}^k{{eval:b*l;+}}{{eval:l*(1-b);+}}$, soit ${{eval:b*c}}\\times{{b}}^k{{l;+}}$.',
                   '${{eval:b*c}}\\times{{b}}^k={{c}}\\times{{b}}^{k+1}$ : on retrouve la formule au rang $k + 1$.'], H3, ['b != c'] + distinctes('l', 'b*l', 'l+l*(1-b)') + distinctes('b*c', 'b+c'))],
       [{'b': 3, 'l': -4, 'c': 5}], delay=90)
modele('O3b-heredite-ajout-variable', 'Démontrer la formule d\'une suite par récurrence : cas 2', 'Relation uₙ₊₁ = uₙ + une expression de n.', 'TSPE-386',
       [variation(rec('{{a}}', 'u_n+2n+{{b}}') + ' ' + PREUVE + NAT + '$u_n=n^2+{{eval:b-1}}n+{{a}}$.' + HYP % 'k^2+{{eval:b-1}}k+{{a}}' + '$u_{k+1}=u_k+2k+{{b}}$, donc :\n\n$u_{k+1}=k^2+?\\times k+?$',
                  [var('a', '1..9'), var('b', '3..9')],
                  [case('{{eval:b+1}}', [err('{{eval:b-1}}', 'Ajout oublié', 'On ajoute aussi $2k$ : regroupe les termes en $k$.'), err('{{eval:2*(b-1)}}', 'Produit au lieu d\'une somme', 'Les termes en $k$ s\'ajoutent.')]),
                   case('{{eval:a+b}}', [err('{{a}}', 'Ajout oublié', 'On ajoute aussi ${{b}}$.'), err('{{eval:a*b}}', 'Produit au lieu d\'une somme', 'Les deux constantes s\'ajoutent.')])],
                  ['$u_{k+1}=k^2+{{eval:b-1}}k+{{a}}+2k+{{b}}=k^2+{{eval:b+1}}k+{{eval:a+b}}$.', 'La formule au rang $k + 1$ donne $(k+1)^2+{{eval:b-1}}(k+1)+{{a}}=k^2+{{eval:b+1}}k+{{eval:a+b}}$ : c\'est bien la même expression.'], H3,
                  distinctes('b+1', '2*(b-1)') + distinctes('a+b', 'a*b')),
        variation(rec('{{a}}', 'u_n+{{c}}\\times{{b}}^n') + ' ' + PREUVE + NAT + '$u_n={{eval:c/(b-1)}}\\times{{b}}^n{{eval:a-c/(b-1);+}}$.' + HYP % '{{eval:c/(b-1)}}\\times{{b}}^k{{eval:a-c/(b-1);+}}'
                  + '$u_{k+1}=u_k+{{c}}\\times{{b}}^k$, donc :\n\n$u_{k+1}=?\\times{{b}}^k+?$',
                  [var('b', '3..5'), var('m', '2..5'), var('c', 'eval:m*(b-1)'), var('a', '1..12')],
                  [case('{{eval:m*b}}', [err('{{m}}', 'Ajout oublié', 'On ajoute aussi ${{c}}\\times{{b}}^k$ : regroupe les puissances.'), err('{{eval:m*c}}', 'Produit au lieu d\'une somme', 'Les coefficients s\'ajoutent.')]),
                   case('{{eval:a-m}}', [err('{{eval:a-m+c}}', 'Constante changée', 'On n\'ajoute rien à la constante.')])],
                  ['$u_{k+1}={{m}}\\times{{b}}^k{{eval:a-m;+}}+{{c}}\\times{{b}}^k={{eval:m*b}}\\times{{b}}^k{{eval:a-m;+}}$.', '${{eval:m*b}}\\times{{b}}^k={{m}}\\times{{b}}^{k+1}$ : on retrouve la formule au rang $k + 1$.'], H3, ['a != m'] + distinctes('m*b', 'm*c'))],
       [{'a': 4, 'b': 5}, {'b': 3, 'm': 2, 'a': 7}], delay=90)
modele('O3c-heredite-quotient', 'Démontrer la formule d\'une suite par récurrence : cas 3', 'Relation avec un quotient.', 'TSPE-386',
       [variation(rec('\\dfrac{1}{ {{c}} }', '\\dfrac{u_n}{1+{{a}}u_n}') + ' ' + PREUVE + NAT + '$u_n=\\dfrac{1}{ {{a}}n+{{c}}}$.' + HYP % '\\dfrac{1}{ {{a}}k+{{c}}}'
                  + '$1+{{a}}u_k=\\dfrac{?}{ {{a}}k+{{c}}}$, donc $u_{k+1}=\\dfrac{1}{?}$', [var('a', '2..9'), var('c', '2..9')],
                  [litt('{{a}}k+{{eval:a+c}}', [err('{{eval:1+a}}', 'Mise au même dénominateur oubliée', 'Écris $1$ avec le dénominateur ${{a}}k + {{c}}$.'), err('{{a}}k+{{eval:c+1}}', 'Numérateur oublié', 'Le numérateur de ${{a}}u_k$ est ${{a}}$.')]),
                   litt('{{a}}k+{{eval:a+c}}', [err('{{a}}k+{{c}}', 'Rang k', 'C\'est le dénominateur de $u_k$, pas de $u_{k+1}$.'), err('{{a}}k+{{eval:c+1}}', 'Parenthèses oubliées', '${{a}}$ multiplie $k + 1$ tout entier.')])],
                  ['$1+{{a}}u_k=1+\\dfrac{ {{a}} }{ {{a}}k+{{c}}}=\\dfrac{ {{a}}k+{{eval:a+c}}}{ {{a}}k+{{c}}}$.', 'On divise $u_k=\\dfrac{1}{ {{a}}k+{{c}}}$ par ce quotient : $u_{k+1}=\\dfrac{1}{ {{a}}k+{{eval:a+c}}}=\\dfrac{1}{ {{a}}(k+1)+{{c}}}$. C\'est la formule au rang $k + 1$.'],
                  'Remplace $u_k$ par la formule, puis mets $1$ au même dénominateur.'),
        variation(rec('0', '\\dfrac{ {{eval:c^2}} }{ {{eval:2*c}}-u_n}') + ' ' + PREUVE + NAT + '$u_n=\\dfrac{ {{c}}n}{n+1}$.' + HYP % '\\dfrac{ {{c}}k}{k+1}'
                  + '${{eval:2*c}}-u_k=\\dfrac{?}{k+1}$, donc $u_{k+1}=\\dfrac{?}{k+2}$', [var('c', '2..9')],
                  [litt('{{c}}k+{{eval:2*c}}', [err('{{eval:2*c}}-{{c}}k', 'Mise au même dénominateur oubliée', 'Écris ${{eval:2*c}}$ avec le dénominateur $k + 1$.'), err('{{eval:3*c}}k+{{eval:2*c}}', 'Signe', 'On retranche $u_k$, on ne l\'ajoute pas.')]),
                   litt('{{c}}(k+1)', [err('{{c}}k', 'Rang k', 'C\'est le numérateur de $u_k$, pas de $u_{k+1}$.'), err('{{eval:c^2}}(k+1)', 'Simplification oubliée', 'Simplifie par ${{c}}$ : le dénominateur est ${{c}}(k+2)$.')])],
                  ['${{eval:2*c}}-\\dfrac{ {{c}}k}{k+1}=\\dfrac{ {{eval:2*c}}(k+1)-{{c}}k}{k+1}$.', 'Le numérateur vaut ${{c}}k+{{eval:2*c}}={{c}}(k+2)$.', '$u_{k+1}={{eval:c^2}}\\times\\dfrac{k+1}{ {{c}}(k+2)}=\\dfrac{ {{c}}(k+1)}{k+2}$ : c\'est la formule au rang $k + 1$.'],
                  'Remplace $u_k$ par la formule, puis mets ${{eval:2*c}}$ au même dénominateur.')],
       [{'a': 3, 'c': 5}, {'c': 3}], delay=120, level=2)

# --- Objectif 4 : hérédité, formule d'une somme ------------------------------------------------------------------
HS = '\n\nHérédité : on suppose que, pour un entier $k' + SUP + '1$, la somme jusqu\'au rang $k$ vaut $%s$. On ajoute le terme suivant. Complète :\n\n'
S1 = PREUVE + 'pour tout entier $n' + SUP + '1$, '
MEME = 'Mets le terme ajouté au même dénominateur avant de factoriser.'
H4 = 'Mets les deux termes au même dénominateur, puis factorise par $k + 1$.'
modele('O4a-heredite-somme-entiers', 'Démontrer la formule d\'une somme par récurrence : cas 1', 'Somme d\'entiers, somme de carrés.', 'TSPE-304',
       [variation(S1 + '${{a}}+{{eval:2*a}}+\\cdots+{{a}}n=\\dfrac{ {{a}}n(n+1)}{2}$.' + HS % '\\dfrac{ {{a}}k(k+1)}{2}' + '$\\dfrac{ {{a}}k(k+1)}{2}+{{a}}(k+1)$ est égal à :\n\n$\\dfrac{ {{a}}(k+1)\\left(?\\right)}{2}$', [var('a', '3..12')],
                  [litt('k+2', [err('k+1', 'Même dénominateur oublié', MEME), err('2k', 'Produit au lieu d\'une somme', 'Les deux termes s\'ajoutent.'), err('3k', 'Somme mal réduite', '$k$ et $2$ ne se regroupent pas.')])],
                  ['${{a}}(k+1)=\\dfrac{2\\times{{a}}(k+1)}{2}$.', 'On factorise par ${{a}}(k+1)$ : $\\dfrac{ {{a}}(k+1)(k+2)}{2}$. C\'est la formule au rang $k + 1$.'], H4),
        variation(S1 + '$1^2+2^2+\\cdots+n^2=\\dfrac{n(n+1)(2n+1)}{6}$.' + HS % '\\dfrac{k(k+1)(2k+1)}{6}' + '$\\dfrac{k(k+1)(2k+1)}{6}+(k+1)^2$ est égal à :\n\n$\\dfrac{(k+1)\\left(?\\right)}{6}$', [],
                  [litt('2k^2+7k+6', [err('2k^2+k+6', 'Facteur k + 1 oublié', '$(k+1)^2$ contient deux facteurs $k + 1$ : il en reste un.'), err('2k^2+2k+1', 'Même dénominateur oublié', MEME)])],
                  ['On factorise par $k + 1$ : $\\dfrac{(k+1)\\big(k(2k+1)+6(k+1)\\big)}{6}$.', 'La parenthèse vaut $2k^2+k+6k+6=2k^2+7k+6$.', '$(k+2)(2k+3)=2k^2+7k+6$ : c\'est la formule au rang $k + 1$.'], H4)],
       [{'a': 5}, {}], delay=120, level=2)
modele('O4b-heredite-somme-puissances', 'Démontrer la formule d\'une somme par récurrence : cas 2', 'Somme de puissances.', 'TSPE-304',
       [variation(PREUVE + NAT + '$1+{{b}}+{{b}}^2+\\cdots+{{b}}^n=\\dfrac{ {{b}}^{n+1}-1}{ {{eval:b-1}} }$.' + (HS % '\\dfrac{ {{b}}^{k+1}-1}{ {{eval:b-1}} }').replace('entier $k' + SUP + '1$', 'entier naturel $k$')
                  + '$\\dfrac{ {{b}}^{k+1}-1}{ {{eval:b-1}} }+{{b}}^{k+1}$ est égal à :\n\n$\\dfrac{?\\times{{b}}^{k+1}-1}{ {{eval:b-1}} }$', [var('b', '4..9')],
                  [case('{{b}}', [err('2', 'Même dénominateur oublié', MEME), err('{{eval:b-1}}', 'Premier terme oublié', 'Il y a déjà ${{b}}^{k+1}$ dans la première fraction.')])],
                  ['${{b}}^{k+1}=\\dfrac{ {{eval:b-1}}\\times{{b}}^{k+1}}{ {{eval:b-1}} }$, donc le numérateur est ${{b}}^{k+1}-1+{{eval:b-1}}\\times{{b}}^{k+1}={{b}}\\times{{b}}^{k+1}-1$.', '${{b}}\\times{{b}}^{k+1}={{b}}^{k+2}$ : c\'est la formule au rang $k + 1$.'],
                  'Écris ${{b}}^{k+1}$ avec le dénominateur ${{eval:b-1}}$, puis compte les ${{b}}^{k+1}$.'),
        variation(S1 + '$\\dfrac{ {{eval:b-1}} }{ {{b}} }+\\dfrac{ {{eval:b-1}} }{ {{b}}^2}+\\cdots+\\dfrac{ {{eval:b-1}} }{ {{b}}^n}=1-\\dfrac{1}{ {{b}}^n}$.' + HS % '1-\\dfrac{1}{ {{b}}^k}'
                  + '$1-\\dfrac{1}{ {{b}}^k}+\\dfrac{ {{eval:b-1}} }{ {{b}}^{k+1}}$ est égal à :\n\n$1-\\dfrac{?}{ {{b}}^{k+1}}$', [var('b', '3..9')],
                  [case('1', [err('{{b}}', 'Terme ajouté oublié', 'Tu as mis au même dénominateur, il reste à ajouter le nouveau terme.'), err('{{eval:2*b-1}}', 'Signe', 'Le nouveau terme s\'ajoute : il ne se retranche pas.'), err('{{eval:2-b}}', 'Même dénominateur oublié', 'Écris $\\dfrac{1}{ {{b}}^k}$ avec le dénominateur ${{b}}^{k+1}$.')])],
                  ['$\\dfrac{1}{ {{b}}^k}=\\dfrac{ {{b}} }{ {{b}}^{k+1}}$.', '$1-\\dfrac{ {{b}} }{ {{b}}^{k+1}}+\\dfrac{ {{eval:b-1}} }{ {{b}}^{k+1}}=1-\\dfrac{1}{ {{b}}^{k+1}}$ : c\'est la formule au rang $k + 1$.'],
                  'Écris $\\dfrac{1}{ {{b}}^k}$ avec le dénominateur ${{b}}^{k+1}$.')],
       [{'b': 5}, {'b': 4}], delay=120, level=2)
modele('O4c-heredite-somme-fractions', 'Démontrer la formule d\'une somme par récurrence : cas 3', 'Somme de fractions.', 'TSPE-304',
       [variation(S1 + '$\\dfrac{1}{1\\times2}+\\dfrac{1}{2\\times3}+\\cdots+\\dfrac{1}{n(n+1)}=\\dfrac{n}{n+1}$.' + HS % '\\dfrac{k}{k+1}' + '$\\dfrac{k}{k+1}+\\dfrac{1}{(k+1)(k+2)}$ est égal à :\n\n$\\dfrac{?}{(k+1)(k+2)}$', [],
                  [litt('(k+1)^2', [err('k+1', 'Même dénominateur oublié', 'Multiplie $k$ par $k + 2$ avant d\'ajouter.'), err('k^2+3', 'Développement incomplet', 'Dans $k(k+2)$, $k$ multiplie aussi le $2$.')])],
                  ['Au même dénominateur, le numérateur est $k(k+2)+1=k^2+2k+1=(k+1)^2$.', 'On simplifie par $k + 1$ : $\\dfrac{k+1}{k+2}$, la formule au rang $k + 1$.'], 'Mets la première fraction au dénominateur $(k+1)(k+2)$.'),
        variation(S1 + '$\\dfrac{1}{1\\times3}+\\dfrac{1}{3\\times5}+\\cdots+\\dfrac{1}{(2n-1)(2n+1)}$ est égal à $\\dfrac{n}{2n+1}$.' + HS % '\\dfrac{k}{2k+1}' + '$\\dfrac{k}{2k+1}+\\dfrac{1}{(2k+1)(2k+3)}$ est égal à :\n\n$\\dfrac{?}{(2k+1)(2k+3)}$', [],
                  [litt('2k^2+3k+1', [err('k+1', 'Même dénominateur oublié', 'Multiplie $k$ par $2k + 3$ avant d\'ajouter.'), err('2k^2+4', 'Développement incomplet', 'Dans $k(2k+3)$, $k$ multiplie aussi le $3$.')])],
                  ['Au même dénominateur, le numérateur est $k(2k+3)+1=2k^2+3k+1$.', '$(2k+1)(k+1)=2k^2+3k+1$.', 'On simplifie par $2k + 1$ : $\\dfrac{k+1}{2k+3}$, la formule au rang $k + 1$.'], 'Mets la première fraction au dénominateur $(2k+1)(2k+3)$.')],
       [{}, {}], delay=120, level=2)
modele('O4d-heredite-somme-guidee', 'Démontrer la formule d\'une somme par récurrence, pas à pas', 'Entraînement guidé : du terme ajouté à la forme factorisée.', 'TSPE-304',
       [variation(S1 + '${{a}}+{{eval:2*a}}+\\cdots+{{a}}n=\\dfrac{ {{a}}n(n+1)}{2}$. On suppose la formule vraie pour un entier $k' + SUP + '1$.\n\nLe terme à ajouter pour passer au rang $k + 1$ est $?$.\n\n'
                  'Au même dénominateur : $\\dfrac{ {{a}}k(k+1)+?\\times(k+1)}{2}$\n\nOn factorise : $\\dfrac{ {{a}}(k+1)\\left(?\\right)}{2}$', [var('a', '3..12')],
                  [litt('{{a}}(k+1)', [err('{{a}}k', 'Dernier terme au rang k', 'C\'est le dernier terme au rang $k$.'), err('{{a}}k+1', 'Parenthèses oubliées', '${{a}}$ multiplie $k + 1$ tout entier.')]),
                   case('{{eval:2*a}}', [err('{{a}}', 'Même dénominateur oublié', 'Le dénominateur est $2$ : le numérateur est multiplié par $2$.')]),
                   litt('k+2', [err('k+1', 'Facteur 2 oublié', 'Regarde ce qui reste quand on met ${{a}}(k+1)$ en facteur.'), err('k+{{eval:2*a}}', 'Facteur mal sorti', '${{a}}$ est déjà en facteur.')])],
                  ['Le terme de rang $k + 1$ est ${{a}}(k+1)=\\dfrac{ {{eval:2*a}}(k+1)}{2}$.', '${{a}}(k+1)$ est en facteur : il reste $k + 2$. On obtient $\\dfrac{ {{a}}(k+1)(k+2)}{2}$, la formule au rang $k + 1$.'], 'Le terme de rang $n$ est ${{a}}n$.'),
        variation(S1 + '$1+3+\\cdots+(2n-1)=n^2$. On suppose la formule vraie pour un entier $k' + SUP + '1$.\n\nLe terme à ajouter pour passer au rang $k + 1$ est $?$.\n\nLa somme vaut alors, développée : $k^2+?\\times k+?$\n\nOn factorise : $\\left(?\\right)^2$', [],
                  [litt('2k+1', [err('2k-1', 'Dernier terme au rang k', 'C\'est le dernier terme au rang $k$.'), err('2k', 'Parenthèses oubliées', 'Remplace $n$ par $(k + 1)$, puis réduis.')]),
                   case('2', [err('1', 'Coefficient', 'Regarde le terme ajouté.')]), case('1', [err('-1', 'Signe', 'Regarde le terme ajouté.')]), litt('k+1', [err('k', 'Rang k', 'Développe $k^2$ : on ne retrouve pas la somme.')])],
                  ['Le terme de rang $k + 1$ est $2(k+1)-1=2k+1$.', '$k^2+2k+1=(k+1)^2$ : c\'est la formule au rang $k + 1$.'], 'Le terme de rang $n$ est $2n - 1$. Une identité remarquable sert à la fin.')],
       [{'a': 5}, {}], delay=150)

# --- Objectif 5 : encadrement, sens de variation ------------------------------------------------------------------------
H5 = 'Applique la même opération aux trois membres de l\'encadrement supposé vrai.'
OPE = 'N\'oublie pas d\'ajouter le nombre à la fin.'
modele('O5a-heredite-fonction-croissante', 'Démontrer un encadrement par récurrence : cas 1', 'Fonction croissante.', 'TSPE-386',
       [variation('La suite $(u_n)$ est définie par $u_0=0$ et $u_{n+1}=f(u_n)$, où $f(x)=\\sqrt{x+{{eval:l*(l-1)}}}$ est croissante sur $[0\\,;+\\infty[$. ' + PREUVE + NAT + '$0' + INF + 'u_n' + INF + '{{l}}$.\n\n'
                  'Hérédité : on suppose que $0' + INF + 'u_k' + INF + '{{l}}$. En appliquant $f$, on obtient : $?' + INF + 'u_{k+1}' + INF + '?$', [var('l', '2|3|6|7')],
                  [case('\\sqrt{ {{eval:l*(l-1)}} }', [err('0', 'Image de 0', 'Calcule $f(0)$ : ce n\'est pas $0$.'), err('{{eval:l*(l-1)}}', 'Racine oubliée', 'N\'oublie pas la racine carrée.')]),
                   case('{{l}}', [err('{{eval:l^2}}', 'Racine oubliée', 'N\'oublie pas la racine carrée.')])],
                  ['$f$ est croissante, donc $f(0)' + INF + 'f(u_k)' + INF + 'f({{l}})$.', '$f(0)=\\sqrt{ {{eval:l*(l-1)}} }$ et $f({{l}})=\\sqrt{ {{eval:l^2}} }={{l}}$.', 'Comme $\\sqrt{ {{eval:l*(l-1)}} }' + SUP + '0$, on a bien $0' + INF + 'u_{k+1}' + INF + '{{l}}$.'],
                  '$f$ est croissante : elle garde l\'ordre. Calcule l\'image de chaque borne.'),
        variation('La suite $(u_n)$ est définie par $u_0={{eval:a+1}}$ et $u_{n+1}=f(u_n)$, où $f(x)=\\dfrac{x^2+{{eval:a*b}}}{ {{eval:a+b}} }$ est croissante sur $[0\\,;+\\infty[$. ' + PREUVE + NAT + '${{a}}' + INF + 'u_n' + INF + '{{b}}$.\n\n'
                  'Hérédité : on suppose que ${{a}}' + INF + 'u_k' + INF + '{{b}}$. En appliquant $f$, on obtient : $?' + INF + 'u_{k+1}' + INF + '?$', [var('a', '3..5'), var('d', '2..5'), var('b', 'eval:a+d')],
                  [case('{{a}}', [err('{{eval:(2*a+a*b)/(a+b)}}', 'Double au lieu du carré', 'Le carré n\'est pas le double.'), err('{{eval:a*b/(a+b)}}', 'Image de 0', 'Calcule l\'image de ${{a}}$, pas celle de $0$.')]),
                   case('{{b}}', [err('{{eval:(2*b+a*b)/(a+b)}}', 'Double au lieu du carré', 'Le carré n\'est pas le double.'), err('{{eval:b^2+a*b}}', 'Division oubliée', 'N\'oublie pas de diviser par ${{eval:a+b}}$.')])],
                  ['$f$ est croissante, donc $f({{a}})' + INF + 'f(u_k)' + INF + 'f({{b}})$.', '$f({{a}})=\\dfrac{ {{eval:a^2+a*b}} }{ {{eval:a+b}} }={{a}}$ et $f({{b}})=\\dfrac{ {{eval:b^2+a*b}} }{ {{eval:a+b}} }={{b}}$ : ${{a}}' + INF + 'u_{k+1}' + INF + '{{b}}$.'],
                  '$f$ est croissante : elle garde l\'ordre. Calcule l\'image de chaque borne.')],
       [{'l': 6}, {'a': 3, 'd': 2}], delay=90)


def bornes(relation, bas, haut, ebas, ehaut, variables, etapes, conditions, hint=H5):
    """Encadrement 10s ⩽ uₖ ⩽ 10t, puis celui de uₖ₊₁."""
    return variation('La suite $(u_n)$ vérifie, pour tout entier naturel $n$, $u_{n+1}=%s$. ' % relation + PREUVE + NAT + '${{eval:10*s}}' + INF + 'u_n' + INF + '{{eval:10*t}}$.\n\nHérédité : on suppose que ${{eval:10*s}}' + INF
                     + 'u_k' + INF + '{{eval:10*t}}$. On en déduit : $?' + INF + 'u_{k+1}' + INF + '?$', variables, [case(bas, ebas), case(haut, ehaut)], etapes, hint, conditions)


FIN5 = 'Cet encadrement est contenu dans celui de $P(k+1)$ : ${{eval:10*s}}' + INF + 'u_{k+1}' + INF + '{{eval:10*t}}$.'
J = '0{,}{{j}}'
modele('O5b-heredite-coefficient-positif', 'Démontrer un encadrement par récurrence : cas 2', 'uₙ₊₁ = a uₙ + b, avec a positif.', 'TSPE-386',
       [bornes(J + 'u_n+{{b}}', '{{eval:j*s+b}}', '{{eval:j*t+b}}', [err('{{eval:j*s}}', 'Ajout oublié', OPE), err('{{eval:10*s+b}}', 'Multiplication oubliée', 'Multiplie d\'abord chaque membre.')],
               [err('{{eval:j*t}}', 'Ajout oublié', OPE), err('{{eval:10*t+b}}', 'Multiplication oubliée', 'Multiplie d\'abord chaque membre.')], [var('j', '1..9'), var('s', '1..3'), var('t', '4..9'), var('b', '2..60')],
               ['On multiplie par $' + J + '$, qui est positif : ${{eval:j*s}}' + INF + J + 'u_k' + INF + '{{eval:j*t}}$.', 'On ajoute ${{b}}$ : ${{eval:j*s+b}}' + INF + 'u_{k+1}' + INF + '{{eval:j*t+b}}$.', FIN5],
               ['j*s+b >= 10*s', 'j*t+b <= 10*t'])],
       [{'j': 4, 's': 2, 't': 5, 'b': 20}], delay=75)
ORDRE = 'Multiplier par un nombre négatif change l\'ordre : regarde quelle borne donne la plus petite valeur.'
modele('O5c-heredite-coefficient-negatif', 'Démontrer un encadrement par récurrence : cas 3', 'uₙ₊₁ = a uₙ + b, avec a négatif.', 'TSPE-386',
       [bornes('-' + J + 'u_n+{{b}}', '{{eval:b-j*t}}', '{{eval:b-j*s}}', [err('{{eval:b-j*s}}', 'Ordre gardé', ORDRE), err('{{eval:-j*t}}', 'Ajout oublié', OPE)], [err('{{eval:b-j*t}}', 'Ordre gardé', ORDRE), err('{{eval:-j*s}}', 'Ajout oublié', OPE)],
               [var('j', '1..9'), var('s', '0..3'), var('t', '4..9'), var('b', '5..90')],
               ['On multiplie par $-' + J + '$, qui est négatif : l\'ordre change, $-{{eval:j*t}}' + INF + '-' + J + 'u_k' + INF + '{{eval:-j*s}}$.', 'On ajoute ${{b}}$ : ${{eval:b-j*t}}' + INF + 'u_{k+1}' + INF + '{{eval:b-j*s}}$.', FIN5],
               ['b-j*t >= 10*s', 'b-j*s <= 10*t'], 'Le nombre qui multiplie est négatif : que devient l\'ordre ?')],
       [{'j': 5, 's': 1, 't': 8, 'b': 60}], delay=75)


def variations_rec(u0, sens, contraire, mot, etape):
    options = ['u_{k+1}%su_{k+2}' % sens, 'u_{k+1}%su_{k+2}' % contraire, 'u_k%su_{k+1}' % sens, 'u_k%su_{k+1}' % contraire]
    return variation('La suite $(u_n)$ est définie par $u_0=' + u0 + '$ et $u_{n+1}=f(u_n)$, où $f(x)=' + J + 'x+{{eval:t*(10-j)}}$.\n\n$u_1=?$\n\nOn veut démontrer par récurrence que la suite est ' + mot + '. Hérédité : on suppose que $u_k' + sens
                     + 'u_{k+1}$. Comme $f$ est croissante, on obtient :\n\n```choix\n' + ''.join('- $%s$\n' % o for o in options) + '```',
                     [var('j', '1..9'), var('t', '3..9'), var('d', '1..2')],
                     [case(etape, [err(etape.replace('+t*(10-j)', ''), 'Ajout oublié', 'N\'oublie pas d\'ajouter ${{eval:t*(10-j)}}$.')]),
                      case('0', [err('1', 'Ordre changé', '$f$ est croissante : elle garde l\'ordre.'), err('2', 'Hypothèse recopiée', 'C\'est l\'hypothèse : il faut avancer d\'un rang.'), err('3', 'Rang et ordre', 'Il faut avancer d\'un rang, et $f$ garde l\'ordre.')])],
                     ['$u_1=f(u_0)=%s$.' % etape, '$f$ est croissante, donc $f(u_k)' + sens + 'f(u_{k+1})$, c\'est-à-dire $u_{k+1}' + sens + 'u_{k+2}$.'], '$f(u_k)$ et $f(u_{k+1})$ sont deux termes de la suite : lesquels ?')


modele('O5d-heredite-sens-de-variation', 'Démontrer un sens de variation par récurrence', 'De uₖ ⩽ uₖ₊₁ à uₖ₊₁ ⩽ uₖ₊₂.', 'TSPE-386',
       [variations_rec('{{eval:10*(t-d)}}', INF, SUP, 'croissante', '{{eval:j*(t-d)+t*(10-j)}}'), variations_rec('{{eval:10*(t+d)}}', SUP, INF, 'décroissante', '{{eval:j*(t+d)+t*(10-j)}}')],
       [{'j': 4, 't': 5, 'd': 1}, {'j': 4, 't': 5, 'd': 2}], delay=75)

# --- Objectif 6 : divisibilité ---------------------------------------------------------------------------------------------
H6 = 'Écris ${{a}}^{k+1}={{a}}\\times{{a}}^k$, puis remplace ${{a}}^k$.'
modele('O6a-heredite-puissance-moins-un', 'Démontrer une divisibilité par récurrence : cas 1', 'aⁿ − 1.', 'TSPE-304',
       [variation(PREUVE + NAT + '${{a}}^n-1$ est un multiple de ${{d}}$.\n\nHérédité : on suppose que ${{a}}^k-1={{d}}q$, avec $q$ entier, donc ${{a}}^k={{d}}q+1$. Complète :\n\n${{a}}^{k+1}-1={{d}}\\left(?\\right)$',
                  [var('d', '2..7'), var('m', '2..4'), var('a', 'eval:d*m+1')],
                  [litt('{{a}}q+{{m}}', [err('{{a}}q', 'Reste oublié', 'Développe ${{a}}(' + '{{d}}q+1)-1$ : il reste aussi un nombre.'), err('{{a}}q+{{eval:a-1}}', 'Facteur mal sorti', 'Mets ${{d}}$ en facteur dans les deux termes.'), err('{{a}}q+1', 'Second facteur', 'Par quel nombre multiplier ${{d}}$ pour obtenir ${{eval:a-1}}$ ?')])],
                  ['${{a}}^{k+1}-1={{a}}\\left({{d}}q+1\\right)-1={{a}}\\times{{d}}q+{{eval:a-1}}$.', '${{eval:a-1}}={{d}}\\times{{m}}$, donc ${{a}}^{k+1}-1={{d}}\\left({{a}}q+{{m}}\\right)$ : c\'est un multiple de ${{d}}$.'], H6, ['a < 30'])],
       [{'d': 3, 'm': 2}], delay=90)
modele('O6b-heredite-deux-puissances', 'Démontrer une divisibilité par récurrence : cas 2', 'Différence de deux puissances.', 'TSPE-304',
       [variation(PREUVE + NAT + '${{a}}^n-{{b}}^n$ est un multiple de ${{eval:a-b}}$.\n\nHérédité : on suppose que ${{a}}^k-{{b}}^k$ est un multiple de ${{eval:a-b}}$. Complète :\n\n${{a}}^{k+1}-{{b}}^{k+1}$ est égal à :\n\n${{a}}\\left({{a}}^k-{{b}}^k\\right)+?\\times{{b}}^k$',
                  [var('b', '2..6'), var('d', '3..9'), var('a', 'eval:b+d')],
                  [case('{{d}}', [err('{{a}}', 'Terme de départ oublié', 'Il faut aussi retrancher ${{b}}^{k+1}={{b}}\\times{{b}}^k$.'), err('{{eval:b-a}}', 'Signe', 'Développe le membre de droite pour vérifier le signe.'), err('{{eval:a+b}}', 'Somme', 'Développe le membre de droite pour vérifier.')])],
                  ['${{a}}\\left({{a}}^k-{{b}}^k\\right)={{a}}^{k+1}-{{a}}\\times{{b}}^k$ : il faut ajouter ${{a}}\\times{{b}}^k-{{b}}\\times{{b}}^k={{d}}\\times{{b}}^k$.', 'Les deux termes sont des multiples de ${{d}}$, donc ${{a}}^{k+1}-{{b}}^{k+1}$ aussi.'],
                  'Développe ${{a}}\\left({{a}}^k-{{b}}^k\\right)$ et compare avec ${{a}}^{k+1}-{{b}}^{k+1}$.'),
        variation(PREUVE + NAT + '${{p}}^{2n}-{{b}}^n$ est un multiple de ${{eval:p^2-b}}$.\n\nHérédité : on suppose que ${{p}}^{2k}-{{b}}^k$ est un multiple de ${{eval:p^2-b}}$. Complète :\n\n${{p}}^{2(k+1)}-{{b}}^{k+1}$ est égal à :\n\n${{eval:p^2}}\\left({{p}}^{2k}-{{b}}^k\\right)+?\\times{{b}}^k$',
                  [var('p', '3..5'), var('b', '2..7')],
                  [case('{{eval:p^2-b}}', [err('{{eval:p^2}}', 'Terme de départ oublié', 'Il faut aussi retrancher ${{b}}^{k+1}={{b}}\\times{{b}}^k$.'), err('{{eval:b-p^2}}', 'Signe', 'Développe le membre de droite pour vérifier le signe.'), err('{{eval:p-b}}', 'Carré oublié', 'Le facteur devant la parenthèse est ${{eval:p^2}}$, pas ${{p}}$.')])],
                  ['${{p}}^{2(k+1)}={{p}}^2\\times{{p}}^{2k}={{eval:p^2}}\\times{{p}}^{2k}$.', 'Il faut ajouter ${{eval:p^2}}\\times{{b}}^k-{{b}}\\times{{b}}^k={{eval:p^2-b}}\\times{{b}}^k$. Les deux termes sont des multiples de ${{eval:p^2-b}}$.'],
                  'Développe ${{eval:p^2}}\\left({{p}}^{2k}-{{b}}^k\\right)$ et compare avec le membre de gauche.', ['p != b', 'p^2+p != 2*b'])],
       [{'b': 3, 'd': 4}, {'p': 3, 'b': 2}], delay=90, level=2)
T6 = '\n\nHérédité : on suppose que $%s$ est un multiple de $3$. Complète :\n\n$%s$ est égal à :\n\n$\\left(%s\\right)+3\\left(?\\right)$'
H6C = 'Développe $(k+1)^3=k^3+3k^2+3k+1$, puis retire l\'expression supposée multiple de $3$.'
modele('O6c-heredite-cube', 'Démontrer une divisibilité par récurrence : cas 3', 'Expression du type n³ − n.', 'TSPE-304',
       [variation(PREUVE + NAT + '$n^3-{{s}}n$ est un multiple de $3$.' + T6 % ('k^3-{{s}}k', '(k+1)^3-{{s}}(k+1)', 'k^3-{{s}}k'), [var('m', '1..3'), var('s', 'eval:3*m+1')],
                  [litt('k^2+k-{{m}}', [err('k^2+k', 'Constante oubliée', 'N\'oublie pas les constantes : $1$ et $-{{s}}$.'), err('k^2+k+{{m}}', 'Signe', 'Vérifie le signe des constantes.'), err('3k^2+3k-{{eval:3*m}}', 'Facteur 3 oublié', 'Le $3$ est déjà en facteur.')])],
                  ['On développe : $k^3+3k^2+3k+1-{{s}}k-{{s}}$.', 'On regroupe : $\\left(k^3-{{s}}k\\right)+3k^2+3k-{{eval:3*m}}$.', '$3k^2+3k-{{eval:3*m}}=3\\left(k^2+k-{{m}}\\right)$ : la somme de deux multiples de $3$ est un multiple de $3$.'], H6C),
        variation(PREUVE + NAT + '$n^3+{{s}}n$ est un multiple de $3$.' + T6 % ('k^3+{{s}}k', '(k+1)^3+{{s}}(k+1)', 'k^3+{{s}}k'), [var('m', '1..4'), var('s', 'eval:3*m-1')],
                  [litt('k^2+k+{{m}}', [err('k^2+k', 'Constante oubliée', 'N\'oublie pas les constantes : $1$ et ${{s}}$.'), err('k^2+k+{{eval:3*m}}', 'Facteur mal sorti', 'Mets $3$ en facteur dans tous les termes.'), err('3k^2+3k+{{eval:3*m}}', 'Facteur 3 oublié', 'Le $3$ est déjà en facteur.')])],
                  ['On développe : $k^3+3k^2+3k+1+{{s}}k+{{s}}$.', 'On regroupe : $\\left(k^3+{{s}}k\\right)+3k^2+3k+{{eval:3*m}}$.', '$3k^2+3k+{{eval:3*m}}=3\\left(k^2+k+{{m}}\\right)$ : la somme de deux multiples de $3$ est un multiple de $3$.'], H6C)],
       [{'m': 2}, {'m': 2}], delay=120, level=2)

# --- Objectif 7 : remettre dans l'ordre ---------------------------------------------------------------------------------------
H7 = 'D\'abord la propriété, puis le premier rang. Ensuite, on part du rang $k$ pour arriver au rang $k + 1$.'
C7 = ['On énonce la propriété, puis on l\'initialise.', 'L\'hérédité part de l\'hypothèse au rang $k$ et arrive au rang $k + 1$ ; la conclusion réunit les deux étapes.']
O7 = ' Remets les étapes dans l\'ordre.'
ranger(modele, 'O7a-ordre-inegalite', 'Remettre dans l\'ordre une démonstration par récurrence : cas 1', 'Inégalité.', 'TSPE-304', H7, C7,
       [('La suite $(u_n)$ est définie par $u_0=5$ et $u_{n+1}=3u_n-4$. On démontre que $u_n\\geqslant2$ pour tout entier naturel $n$.' + O7,
         ['On note $P(n)$ : « $u_n\\geqslant2$ ».', '$u_0=5\\geqslant2$, donc $P(0)$ est vraie.', 'Soit $k$ un entier naturel tel que $u_k\\geqslant2$.', 'On multiplie par $3$ : $3u_k\\geqslant6$.',
          'On retranche $4$ : $u_{k+1}\\geqslant2$, donc $P(k+1)$ est vraie.', 'Donc $P(n)$ est vraie pour tout entier naturel $n$.']),
        ('On démontre que $4^n\\geqslant3n+1$ pour tout entier naturel $n$.' + O7,
         ['On note $P(n)$ : « $4^n\\geqslant3n+1$ ».', '$4^0=1$ et $3\\times0+1=1$, donc $P(0)$ est vraie.', 'Soit $k$ un entier naturel tel que $4^k\\geqslant3k+1$.', 'On multiplie par $4$ : $4^{k+1}\\geqslant12k+4$.',
          'Or $12k+4\\geqslant3k+4=3(k+1)+1$, donc $P(k+1)$ est vraie.', 'Donc $P(n)$ est vraie pour tout entier naturel $n$.'])], delay=90)
ranger(modele, 'O7b-ordre-divisibilite', 'Remettre dans l\'ordre une démonstration par récurrence : cas 2', 'Divisibilité.', 'TSPE-304', H7, C7,
       [('On démontre que $7^n-1$ est un multiple de $6$ pour tout entier naturel $n$.' + O7,
         ['On note $P(n)$ : « $7^n-1$ est un multiple de $6$ ».', '$7^0-1=0$, multiple de $6$, donc $P(0)$ est vraie.', 'Soit $k$ un entier naturel tel que $7^k-1=6q$, avec $q$ entier.', 'Alors $7^{k+1}-1=7(6q+1)-1=42q+6$.',
          'C\'est $6(7q+1)$, multiple de $6$ : $P(k+1)$ est vraie.', 'Donc $P(n)$ est vraie pour tout entier naturel $n$.']),
        ('On démontre que $n^3-n$ est un multiple de $3$ pour tout entier naturel $n$.' + O7,
         ['On note $P(n)$ : « $n^3-n$ est un multiple de $3$ ».', '$0^3-0=0$, multiple de $3$, donc $P(0)$ est vraie.', 'Soit $k$ un entier naturel tel que $k^3-k=3q$, avec $q$ entier.', 'Alors $(k+1)^3-(k+1)=k^3-k+3k^2+3k$.',
          'C\'est $3(q+k^2+k)$, multiple de $3$ : $P(k+1)$ est vraie.', 'Donc $P(n)$ est vraie pour tout entier naturel $n$.'])], delay=90)
