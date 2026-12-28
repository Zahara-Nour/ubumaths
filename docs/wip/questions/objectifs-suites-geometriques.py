"""Écrit les 17 modèles neufs des objectifs « Suites géométriques » (21 à 26) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-suites-geometriques.py scripts/questions/1spe-objectifs-suites-geometriques
"""
import sys

from objectifs_suites_commun import case, cocher, distinctes, err, groupe, sens, spec, var, variation

GE = 'Suites > Suites géométriques'
DEF, TERME, SOMME = GE + ' > définition', GE + ' > terme général', GE + ' > somme des termes'
modele = groupe(sys.argv[1], GE)
LA = 'La suite $(u_n)$ est géométrique'
N = '\n\nEn fonction de $n$ : $u_n=?$'

# --- Objectif 21 : reconnaître --------------------------------------------------------------------
C21 = 'Coche les suites géométriques.'
H21 = 'Une suite est géométrique quand on multiplie toujours par le même nombre pour passer d\'un terme au suivant.'
A, B, C = var('a', '2..9'), var('b', '7|9'), var('c', '2|4|5')
modele('O21a-reconnaitre-formules', 'Reconnaître les suites géométriques : cas 1', 'Formules explicites.', '1SPE-216',
       [cocher(C21, ['$u_n={{a}}\\times{{c}}^n$', '$u_n=\\dfrac{ {{a}} }{ {{b}}^n}$', '$u_n={{c}}^n+{{a}}$', '$u_n={{a}}n^2$', '$u_n={{a}}+{{b}}n$'],
               [('Ajout après la puissance', 'Le nombre ajouté change tout : calcule trois termes.'), ('n sous la puissance', '$n$ doit être en exposant.'), ('Suite arithmétique', 'Ici, on ajoute toujours le même nombre.')], [A, B, C],
               ['$u_n={{a}}\\times{{c}}^n$ : raison ${{c}}$. $u_n=\\dfrac{ {{a}} }{ {{b}}^n}$ : raison $\\dfrac{1}{ {{b}} }$.', 'Pour les autres, on ne multiplie pas toujours par le même nombre.'], H21),
        cocher(C21, ['$u_n=(-{{c}})^{n+1}$', '$u_n=\\dfrac{ {{c}}^n}{ {{b}} }$', '$u_n=n\\times{{c}}^n$', '$u_n={{c}}^n-n$', '$u_n=\\dfrac{ {{a}} }{n+1}$'],
               [('Facteur n', 'Le facteur $n$ change à chaque rang : calcule trois termes.'), ('Terme retranché', 'On retranche $n$ : calcule trois termes.'), ('n au dénominateur', 'Ce n\'est pas une puissance : calcule trois termes.')], [A, B, C],
               ['$u_n=(-{{c}})^{n+1}$ : raison $-{{c}}$. $u_n=\\dfrac{ {{c}}^n}{ {{b}} }$ : raison ${{c}}$.', 'Pour les autres, on ne multiplie pas toujours par le même nombre.'], H21)],
       [{'a': 5, 'b': 7, 'c': 2}] * 2, noeud=DEF, delay=60)
modele('O21b-reconnaitre-recurrences', 'Reconnaître les suites géométriques : cas 2', 'Relations de récurrence.', '1SPE-216',
       [cocher(C21, ['$u_0={{a}}$ et $u_{n+1}=-{{c}}u_n$', '$u_0={{b}}$ et $u_{n+1}=\\dfrac{u_n}{ {{c}} }$', '$u_0={{a}}$ et $u_{n+1}={{c}}u_n+{{b}}$', '$u_0={{b}}$ et $u_{n+1}=u_n+{{c}}$', '$u_0={{a}}$ et $u_{n+1}=(n+1)u_n$'],
               [('Multiplication et ajout', 'On ajoute aussi un nombre : le quotient de deux termes change.'), ('Suite arithmétique', 'Ici, on ajoute toujours le même nombre.'), ('Facteur variable', 'Le facteur $n+1$ change à chaque étape.')], [A, B, C],
               ['$u_{n+1}=-{{c}}u_n$ : raison $-{{c}}$. $u_{n+1}=\\dfrac{u_n}{ {{c}} }$ : raison $\\dfrac{1}{ {{c}} }$.', 'Dans les autres, le quotient de deux termes change.'], H21),
        cocher(C21, ['$u_0={{a}}$ et $u_{n+1}-u_n=0{,}{{c}}u_n$', '$u_0={{b}}$ et $u_{n+1}=\\dfrac{ {{c}}u_n}{ {{b}} }$', '$u_0={{b}}$ et $u_{n+1}=u_n^2$', '$u_0={{a}}$ et $u_{n+1}={{b}}-u_n$', '$u_0={{a}}$ et $u_{n+1}-u_n=0{,}{{c}}$'],
               [('Carré', 'On multiplie par $u_n$, qui change à chaque étape.'), ('Signe devant le terme', 'On ajoute aussi un nombre : calcule trois termes.'), ('Suite arithmétique', 'Ici, l\'écart est constant : la suite est arithmétique.')], [A, B, C],
               ['$u_{n+1}=u_n+0{,}{{c}}u_n=1{,}{{c}}u_n$ : raison $1{,}{{c}}$.', '$u_{n+1}=\\dfrac{ {{c}} }{ {{b}} }u_n$ : raison $\\dfrac{ {{c}} }{ {{b}} }$.', 'Dans les autres, le quotient de deux termes change.'], H21, ['b != 2*a'])],
       [{'a': 5, 'b': 7, 'c': 2}] * 2, noeud=DEF, delay=60)


def liste(*termes):
    return ' ; '.join(f'${t}$' for t in termes)


modele('O21c-reconnaitre-listes', 'Reconnaître les suites géométriques : cas 3', 'Listes de premiers termes.', '1SPE-216',
       [cocher('Voici les quatre premiers termes de cinq suites. Coche celles qui peuvent être géométriques.',
               [liste('{{a}}', '{{eval:a*q}}', '{{eval:a*q^2}}', '{{eval:a*q^3}}'), liste('{{eval:8*b}}', '{{eval:-4*b}}', '{{eval:2*b}}', '{{eval:-b}}'),
                liste('{{a}}', '{{eval:2*a}}', '{{eval:3*a}}', '{{eval:4*a}}'), liste('{{b}}', '{{eval:2*b}}', '{{eval:6*b}}', '{{eval:24*b}}'), liste('1', '4', '9', '16')],
               [('Suite arithmétique', 'On ajoute toujours le même nombre.'), ('Facteurs qui changent', 'Calcule tous les quotients, pas seulement le premier.'), ('Carrés', 'Ce sont des carrés : le quotient change.')],
               [var('a', '2..6'), var('b', '2..6'), var('q', '3|4|5')],
               ['De ${{a}}$ à ${{eval:a*q^3}}$, on multiplie par ${{q}}$ à chaque fois. De ${{eval:8*b}}$ à ${{eval:-b}}$, on multiplie par $-\\dfrac{1}{2}$.', 'Dans les autres, le quotient de deux termes qui se suivent change.'], 'Calcule les trois quotients de chaque liste.')],
       [{'a': 5, 'b': 3, 'q': 3}], noeud=DEF, delay=60)

# --- Objectif 22 : raison ----------------------------------------------------------------------------
Q = '\n\nSa raison est $?$.'


def deux_rangs(signe, mot, plage):
    return variation(LA + ', de raison %s, avec $u_{ {{p}} }={{c}}$ et $u_{ {{eval:p+2}} }={{f}}$.' % mot + Q,
                     [var('q', plage), var('p', '1..9'), var('c', '1..6;±'), var('f', 'eval:c*q^2')],
                     [case('{{q}}', [err('{{eval:q^2}}', 'Quotient pris pour la raison', 'De $u_{ {{p}} }$ à $u_{ {{eval:p+2}} }$, on multiplie deux fois par la raison.'),
                                     err('{{eval:q^2/2}}', 'Moitié au lieu de la racine', 'On multiplie deux fois par la raison : cherche un nombre dont on connaît le carré.'), err('{{eval:-q}}', 'Signe', 'Relis l\'énoncé : il donne le signe de la raison.')])],
                     ['$q^2=\\dfrac{ {{f}} }{ {{c}} }={{eval:q^2}}$, donc $q={{eval:abs(q)}}$ ou $q=-{{eval:abs(q)}}$.', 'La raison est %s : $q={{q}}$.' % mot], 'Combien de fois multiplie-t-on par la raison entre ces deux termes ?')


modele('O22a-raison-rangs-ecartes', 'Trouver la raison d\'une suite géométrique : cas 1', 'Deux termes de rangs p et p + 2, signe donné.', '1SPE-229',
       [deux_rangs(1, 'positive', '3..9'), deux_rangs(-1, 'négative', '-9|-8|-7|-6|-5|-4|-3')],
       [{'q': 3, 'p': 4, 'c': -2}, {'q': -3, 'p': 4, 'c': 2}], delay=60)
PREMIER = 'C\'est un facteur constant, pas la raison : la raison est élevée à la puissance $n$.'
modele('O22b-raison-formule', 'Trouver la raison d\'une suite géométrique : cas 2', 'Par la formule explicite.', '1SPE-229',
       [variation(LA + ' et $u_n=\\dfrac{ {{a}} }{ {{q}}^n}$ pour tout entier naturel $n$.' + Q, [var('a', '2..9'), var('q', '2..9')],
                  [dict(case('{{eval:1/q}}', [err('{{q}}', 'Inverse', 'La puissance est au dénominateur : on divise par ${{q}}$ à chaque rang.'), err('{{a}}', 'Premier terme', PREMIER)]), acceptDecimal=True)],
                  ['$u_n={{a}}\\times\\left(\\dfrac{1}{ {{q}} }\\right)^n$ : la raison est $\\dfrac{1}{ {{q}} }$.'], 'Calcule $\\dfrac{u_1}{u_0}$.', ['a != q']),
        variation(LA + ' et $u_n={{a}}\\times(-{{q}})^{n+1}$ pour tout entier naturel $n$.' + Q, [var('a', '2..9'), var('q', '2..9')],
                  [case('{{eval:-q}}', [err('{{eval:-a*q}}', 'Premier terme', PREMIER), err('{{q}}', 'Signe', 'Garde le signe du nombre élevé à la puissance.'), err('{{a}}', 'Facteur constant', PREMIER)])],
                  ['De $u_n$ à $u_{n+1}$, l\'exposant augmente de $1$ : on multiplie par $-{{q}}$.'], 'Calcule $\\dfrac{u_1}{u_0}$.', ['a != q']),
        variation(LA + ' et $u_n=\\dfrac{ {{a}}^n}{ {{q}}^{n+1}}$ pour tout entier naturel $n$.' + Q, [var('a', '2..5'), var('q', '7|11|13')],
                  [case('{{eval:a/q}}', [err('{{a}}', 'Dénominateur oublié', 'Le dénominateur aussi est multiplié à chaque rang.'), err('{{eval:q/a}}', 'Inverse', 'Vérifie le sens du quotient.'), err('{{eval:1/q}}', 'Premier terme', 'C\'est $u_0$, pas la raison.')])],
                  ['$\\dfrac{u_{n+1}}{u_n}=\\dfrac{ {{a}} }{ {{q}} }$.'], 'Calcule $\\dfrac{u_1}{u_0}$.')],
       [{'a': 5, 'q': 3}, {'a': 5, 'q': 3}, {'a': 2, 'q': 7}], delay=60)

# --- Objectif 23 : terme général ---------------------------------------------------------------------------
V = 'Vérifie ta formule avec le terme donné.'
QS = var('q', '2..9;±')
modele('O23a-terme-general-u0', 'Écrire le terme général d\'une suite géométrique : cas 1', 'Premier terme et récurrence.', '1SPE-225',
       [variation('La suite $(u_n)$ est définie par $u_0={{a}}$ et, pour tout entier naturel $n$, $u_{n+1}={{q}}u_n$.' + N, [var('a', '2..9;±'), QS],
                  [case('{{a}}\\times{{q;()}}^n', [err('{{a}}{{q;+}}n', 'Suite arithmétique', 'On multiplie par la raison, on ne l\'ajoute pas.'), err('{{eval:a*q}}n', 'Produit au lieu d\'une puissance', 'Multiplier $n$ fois par la raison, c\'est une puissance.'), err('{{a}}\\times{{q;()}}^{n+1}', 'Rang décalé', V)])],
                  ['La suite est géométrique de premier terme $u_0={{a}}$ et de raison ${{q}}$.', '$u_n=u_0\\times q^n={{a}}\\times{{q;()}}^n$.'], 'De $u_0$ à $u_n$, combien de fois multiplie-t-on par la raison ?', ['a != q', 'a+q != 0'])],
       [{'a': 5, 'q': -3}], noeud=TERME, delay=45)
modele('O23b-terme-general-rang-p', 'Écrire le terme général d\'une suite géométrique : cas 2', 'Un terme de rang p et la raison.', '1SPE-225',
       [variation(LA + ' de raison ${{q}}$, et $u_{ {{p}} }={{c}}$.' + N, [var('q', '2..9'), var('p', '1..9'), var('c', '2..9;±')],
                  [case('{{c}}\\times{{q}}^{n-{{p}}}', [err('{{c}}\\times{{q}}^n', 'Rang oublié', V), err('{{c}}\\times{{q}}^{n+{{p}}}', 'Signe du décalage', V)])],
                  ['De $u_{ {{p}} }$ à $u_n$, on multiplie $n-{{p}}$ fois par ${{q}}$.', '$u_n={{c}}\\times{{q}}^{n-{{p}}}$.'], 'De $u_{ {{p}} }$ à $u_n$, combien de fois multiplie-t-on par la raison ?')],
       [{'q': 3, 'p': 4, 'c': -5}], noeud=TERME, delay=60)
modele('O23c-terme-general-deux-termes', 'Écrire le terme général d\'une suite géométrique : cas 3', 'Deux termes qui se suivent.', '1SPE-225',
       [variation(LA + ', avec $u_{ {{p}} }={{c}}$ et $u_{ {{eval:p+1}} }={{f}}$.' + N, [var('q', '2..9'), var('p', '1..6'), var('c', '2..9;±'), var('f', 'eval:c*q')],
                  [case('{{c}}\\times{{q}}^{n-{{p}}}', [err('{{c}}\\times{{q}}^n', 'Rang oublié', V), err('{{f}}\\times{{q}}^{n-{{p}}}', 'Terme suivant', V), err('{{c}}{{eval:f-c;+}}(n-{{p}})', 'Suite arithmétique', 'La suite est géométrique : cherche par combien on multiplie.')])],
                  ['$q=\\dfrac{ {{f}} }{ {{c}} }={{q}}$.', '$u_n={{c}}\\times{{q}}^{n-{{p}}}$.'], 'Trouve d\'abord la raison.')],
       [{'q': 3, 'p': 4, 'c': -5}], [spec('avec l\'autre terme', 0, ['-15\\times3^{n-5}'], 'correct', {'q': 3, 'p': 4, 'c': -5, 'f': -15})], noeud=TERME, delay=75)

# --- Objectif 24 : n'importe quel terme --------------------------------------------------------------------------
PAS = 'Compte les pas : c\'est la différence des deux rangs.'
Q3 = var('q', '2..3;±')
modele('O24a-terme-rang-plus-grand', 'Calculer un terme d\'une suite géométrique : cas 1', 'Rang plus grand que celui du terme donné.', '1SPE-225',
       [variation(LA + ' de raison ${{q}}$, et $u_{ {{p}} }={{c}}$.\n\n$u_{ {{m}} }=?$', [Q3, var('p', '3..12'), var('d', '3..5'), var('m', 'eval:p+d'), var('c', '2..9;±')],
                  [case('{{eval:c*q^d}}', [err('{{eval:c*q*d}}', 'Produit au lieu d\'une puissance', 'Multiplier ${{d}}$ fois par ${{q;()}}$, c\'est une puissance.'), err('{{eval:c*q^(d-1)}}', 'Un pas oublié', PAS), err('{{eval:c+q*d}}', 'Suite arithmétique', 'On multiplie par la raison, on ne l\'ajoute pas.')])],
                  ['$u_{ {{m}} }=u_{ {{p}} }\\times q^{ {{d}} }={{c}}\\times{{q;()}}^{ {{d}} }={{eval:c*q^d}}$.'], 'Combien de pas y a-t-il entre les deux rangs ?', distinctes('c*q^d', 'c*q*d', 'c*q^(d-1)', 'c+q*d'))],
       [{'q': -3, 'p': 4, 'd': 3, 'c': 5}], noeud=TERME, delay=60)
modele('O24b-terme-rang-plus-petit', 'Calculer un terme d\'une suite géométrique : cas 2', 'Rang plus petit que celui du terme donné.', '1SPE-225',
       [variation(LA + ' de raison ${{q}}$, et $u_{ {{m}} }={{f}}$.\n\n$u_{ {{p}} }=?$', [Q3, var('p', '3..12'), var('d', '3..5'), var('m', 'eval:p+d'), var('c', '2..9;±'), var('f', 'eval:c*q^d')],
                  [case('{{c}}', [err('{{eval:c*q}}', 'Un pas oublié', PAS), err('{{eval:c*q^(d-1)}}', 'Un seul pas', 'Il y a plusieurs pas entre les deux rangs.'), err('{{eval:-c}}', 'Signe', 'Vérifie le signe de la puissance de la raison.')])],
                  ['$u_{ {{m}} }=u_{ {{p}} }\\times q^{ {{d}} }$, donc $u_{ {{p}} }=\\dfrac{ {{f}} }{ {{q;()}}^{ {{d}} }}={{c}}$.'], 'Le rang diminue : que fait-on à chaque pas ?')],
       [{'q': -3, 'p': 4, 'd': 3, 'c': 5}], noeud=TERME, delay=75)
modele('O24c-terme-sans-la-raison', 'Calculer un terme d\'une suite géométrique : cas 3', 'Deux termes donnés, sans la raison.', '1SPE-225',
       [variation(LA + ', avec $u_{ {{p}} }={{c}}$ et $u_{ {{eval:p+1}} }={{f}}$.\n\n$u_{ {{eval:p+1+d}} }=?$', [Q3, var('p', '3..12'), var('d', '2..4'), var('c', '2..9;±'), var('f', 'eval:c*q')],
                  [case('{{eval:f*q^d}}', [err('{{eval:f+d*(f-c)}}', 'Suite arithmétique', 'La suite est géométrique : cherche par combien on multiplie.'), err('{{eval:f*q^(d-1)}}', 'Un pas oublié', PAS), err('{{eval:f*q^(d+1)}}', 'Un pas de trop', PAS)])],
                  ['$q=\\dfrac{ {{f}} }{ {{c}} }={{q}}$.', '$u_{ {{eval:p+1+d}} }=u_{ {{eval:p+1}} }\\times q^{ {{d}} }={{f}}\\times{{q;()}}^{ {{d}} }={{eval:f*q^d}}$.'], 'Trouve d\'abord la raison.', distinctes('f*q^d', 'f+d*(f-c)', 'f*q^(d-1)', 'f*q^(d+1)'))],
       [{'q': -3, 'p': 4, 'd': 2, 'c': 5}], noeud=TERME, delay=75)

# --- Objectif 25 : sens de variation ---------------------------------------------------------------------------------
H25 = 'Écris les trois premiers termes, puis compare-les.'
M25 = {0: 'Calcule $u_1$ et compare-le à $u_0$.', 1: 'Calcule $u_1$ et compare-le à $u_0$.', 2: 'Les termes gardent tous le même signe : le sens ne change pas.'}
M25N = {0: 'Calcule trois termes : le signe change à chaque fois.', 1: 'Calcule trois termes : le signe change à chaque fois.'}
T25 = 'Trouver le sens de variation d\'une suite géométrique : cas %d'


def geo(signe, q, juste, messages, qvar, etape):
    return sens(LA + ', de premier terme $u_0=%s{{a}}$ et de raison $%s$.' % (signe, q), juste, messages, [var('a', '2..20'), qvar], [etape], H25)


GRAND, PETIT = var('q', '2..9'), var('q', '1..9')
DEC = '0{,}{{q}}'
modele('O25a-sens-terme-positif', T25 % 1, 'Premier terme positif.', '1SPE-229',
       [geo('', '{{q}}', 0, M25, GRAND, 'Les termes sont positifs et on les multiplie par un nombre plus grand que $1$ : la suite est croissante.'),
        geo('', DEC, 1, M25, PETIT, 'Les termes sont positifs et on les multiplie par un nombre compris entre $0$ et $1$ : la suite est décroissante.')], [{'a': 5, 'q': 3}] * 2, delay=30)
modele('O25b-sens-terme-negatif', T25 % 2, 'Premier terme négatif.', '1SPE-229',
       [geo('-', '{{q}}', 1, M25, GRAND, '$u_1=-{{eval:a*q}}$ est plus petit que $u_0=-{{a}}$ : la suite est décroissante.'),
        geo('-', DEC, 0, M25, PETIT, 'Les termes sont négatifs et se rapprochent de $0$ : la suite est croissante.')], [{'a': 5, 'q': 3}] * 2, delay=30)
modele('O25c-sens-raison-negative', T25 % 3, 'Raison négative.', '1SPE-229',
       [geo('', '-{{q}}', 2, M25N, GRAND, 'Le signe change à chaque rang : la suite n\'est ni croissante, ni décroissante.'),
        geo('-', '-' + DEC, 2, M25N, PETIT, 'Le signe change à chaque rang : la suite n\'est ni croissante, ni décroissante.')], [{'a': 5, 'q': 3}] * 2, delay=30)

# --- Objectif 26 : sommes ------------------------------------------------------------------------------------------------
H26 = 'Combien y a-t-il de termes ? C\'est l\'exposant à utiliser.'
Q23 = var('q', '2|3|4')
modele('O26a-somme-depuis-u0', 'Calculer une somme de termes d\'une suite géométrique : cas 1', 'De u₀ à uₙ.', '1SPE-227',
       [variation(LA + ', de premier terme $u_0={{a}}$ et de raison ${{q}}$.\n\n$u_0+u_1+\\cdots+u_{ {{n}} }=?$', [var('a', '2..9;±'), Q23, var('n', '4..6')],
                  [case('{{eval:a*(q^(n+1)-1)/(q-1)}}', [err('{{eval:a*(q^n-1)/(q-1)}}', 'Un terme oublié', 'De $u_0$ à $u_{ {{n}} }$, il y a ${{eval:n+1}}$ termes.'), err('{{eval:a*q^n}}', 'Dernier terme seul', 'C\'est le dernier terme : il faut additionner tous les termes.'),
                                                        err('{{eval:(q^(n+1)-1)/(q-1)}}', 'Premier terme oublié', 'N\'oublie pas de multiplier par le premier terme.')])],
                  ['Il y a ${{eval:n+1}}$ termes.', '$S={{a}}\\times\\dfrac{1-{{q}}^{ {{eval:n+1}} }}{1-{{q}}}={{eval:a*(q^(n+1)-1)/(q-1)}}$.'], H26,
                  ['a*(q^(n+1)-1)/(q-1) < 9999', 'a*(q^(n+1)-1)/(q-1) > -9999'] + distinctes('a*(q^n-1)', 'q^(n+1)-1', 'a*q^n*(q-1)'))],
       [{'a': 5, 'q': 2, 'n': 4}], noeud=SOMME, delay=90)
modele('O26b-somme-entre-deux-rangs', 'Calculer une somme de termes d\'une suite géométrique : cas 2', 'De uₚ à uₘ.', '1SPE-227',
       [variation(LA + ' de raison ${{q}}$, et $u_{ {{p}} }={{c}}$.\n\n$u_{ {{p}} }+u_{ {{eval:p+1}} }+\\cdots+u_{ {{m}} }=?$', [var('q', '2|3'), var('p', '2..9'), var('k', '4..6'), var('m', 'eval:p+k-1'), var('c', '2..9;±')],
                  [case('{{eval:c*(q^k-1)/(q-1)}}', [err('{{eval:c*(q^(k-1)-1)/(q-1)}}', 'Un terme oublié', 'De $u_{ {{p}} }$ à $u_{ {{m}} }$, il y a ${{k}}$ termes : compte aussi le premier.'),
                                                     err('{{eval:c*(q^(m+1)-1)/(q-1)}}', 'Trop de termes', 'La somme commence au rang ${{p}}$, pas au rang $0$.')])],
                  ['Il y a ${{m}}-{{p}}+1={{k}}$ termes, et le premier vaut ${{c}}$.', '$S={{c}}\\times\\dfrac{1-{{q}}^{ {{k}} }}{1-{{q}}}={{eval:c*(q^k-1)/(q-1)}}$.'], H26)],
       [{'q': 2, 'p': 4, 'k': 5, 'c': 3}], noeud=SOMME, delay=120, level=2)
modele('O26c-somme-ecrite', 'Calculer une somme de termes d\'une suite géométrique : cas 3', 'Somme écrite avec ses termes.', '1SPE-227',
       [variation('$${{a}}+{{eval:a*q}}+{{eval:a*q^2}}+\\cdots+{{z}}=?$$\n\n(On multiplie toujours par ${{q}}$ pour passer d\'un terme au suivant.)', [var('a', '2..9'), var('q', '2|3'), var('k', '6..8'), var('z', 'eval:a*q^(k-1)')],
                  [case('{{eval:a*(q^k-1)/(q-1)}}', [err('{{eval:a*(q^(k-1)-1)/(q-1)}}', 'Un terme oublié', 'Compte les termes : il y en a un de plus que de pas.'), err('{{eval:a*(q^(k+1)-1)/(q-1)}}', 'Un terme de trop', 'Compte les termes jusqu\'à ${{z}}$.'),
                                                     err('{{eval:(q^k-1)/(q-1)}}', 'Premier terme oublié', 'N\'oublie pas de multiplier par le premier terme.')])],
                  ['${{z}}={{a}}\\times{{q}}^{ {{eval:k-1}} }$ : il y a ${{k}}$ termes.', '$S={{a}}\\times\\dfrac{1-{{q}}^{ {{k}} }}{1-{{q}}}={{eval:a*(q^k-1)/(q-1)}}$.'], 'Combien de fois multiplie-t-on par ${{q}}$ pour aller de ${{a}}$ à ${{z}}$ ?',
                  ['a*q^(k-1) < 2000'] + distinctes('a*(q^(k-1)-1)', 'q^k-1'))],
       [{'a': 3, 'q': 2, 'k': 8}], noeud=SOMME, delay=90)
