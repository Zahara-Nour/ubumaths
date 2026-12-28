"""Écrit les 17 modèles neufs des objectifs « Étudier une évolution » (25 à 30) des suites de Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-suites-progress.md, « Étape 2 ».
Le titre ne dit pas le cas, la description si.

Usage : python3 docs/wip/questions/objectifs-tspe-suites-evolution.py scripts/questions/tspe-objectifs-suites-evolution
"""
import sys

from objectifs_suites_commun import case, distinctes, err, groupe, qcm, var, variation
from objectifs_tspe_suites_limites import MINF, PINF, limite

EVO = 'Suites > Modèles d\'évolution'
modele = groupe(sys.argv[1], EVO, ('T_SPE',))
PT = 'TSPE-387'
K, M, D = var('k', '1..9'), var('m', '1..9'), var('d', '2..9')


def rec(u0, relation):
    return f'La suite $(u_n)$ est définie par $u_0={u0}$ et, pour tout entier naturel $n$, $u_{{n+1}}={relation}$.'


# --- Objectif 25 : relation de récurrence ------------------------------------------------------------------------
T25 = 'Traduire une évolution par une relation de récurrence : cas %d'
REL = '\n\nRelation de récurrence : $u_{n+1}=?\\times u_n+?$'
P, Q = var('p', '2..9'), var('q', '10..60')


def evolution(contexte, signe, hint):
    """`signe` : -1 baisse puis ajout, 1 hausse puis retrait."""
    juste, faux = ('1-p/100', '1+p/100') if signe < 0 else ('1+p/100', '1-p/100')
    ajout, contraire = ('{{q}}', '-{{q}}') if signe < 0 else ('-{{q}}', '{{q}}')
    mot = 'il reste' if signe < 0 else 'on obtient'
    return variation(contexte + REL, [P, Q],
                     [case('{{eval:%s;d}}' % juste, [err('{{eval:p/100;d}}', 'Part qui change', 'C\'est la part %s : il faut toute la quantité après l\'évolution.' % ('perdue' if signe < 0 else 'gagnée')),
                                                     err('{{eval:%s;d}}' % faux, 'Sens de l\'évolution', 'Relis l\'énoncé : est-ce une hausse ou une baisse ?')], acceptDecimal=True),
                      case(ajout, [err(contraire, 'Signe', 'Relis l\'énoncé : ce nombre est-il ajouté ou retiré ?')])],
                     ['Après l\'évolution de ${{p}}~\\%%$, %s ${{eval:%s;d}}u_n$.' % (mot, juste), '$u_{n+1}={{eval:%s;d}}u_n%s$.' % (juste, '+{{q}}' if signe < 0 else '-{{q}}')], hint)


H25A, H25B = 'Quand on enlève ${{p}}~\\%$, quel pourcentage reste-t-il ?', 'Quand on ajoute ${{p}}~\\%$, par quel nombre multiplie-t-on ? Un retrait est l\'ajout d\'un nombre négatif.'
modele('O25a-baisse-puis-ajout', T25 % 1, 'Baisse en pourcentage puis ajout.', PT,
       [evolution('Une bibliothèque compte ${{eval:q*9}}$ livres. Chaque année, on retire ${{p}}~\\%$ des livres, trop abîmés, puis on en achète ${{q}}$. On note $u_n$ le nombre de livres au bout de $n$ années.', -1, H25A),
        evolution('Un lac contient ${{eval:q*8}}$ truites. Chaque année, leur nombre baisse de ${{p}}~\\%$, puis on introduit ${{q}}$ truites. On note $u_n$ le nombre de truites au bout de $n$ années.', -1, H25A)],
       [{'p': 4, 'q': 30}] * 2, delay=60)
modele('O25b-hausse-puis-retrait', T25 % 2, 'Hausse en pourcentage puis retrait.', PT,
       [evolution('Un élevage compte ${{eval:q*9}}$ poules. Chaque mois, leur nombre augmente de ${{p}}~\\%$, puis l\'éleveur en vend ${{q}}$. On note $u_n$ le nombre de poules au bout de $n$ mois.', 1, H25B),
        evolution('Un compte contient ${{eval:q*9}}$ euros. Chaque année, il rapporte ${{p}}~\\%$, puis on retire ${{q}}$ euros. On note $u_n$ la somme, en euros, au bout de $n$ années.', 1, H25B)],
       [{'p': 4, 'q': 30}] * 2, delay=60)


def echange(contexte):
    return variation(contexte + '\n\nComplète, en développant : $u_{n+1}=?\\times u_n+?$', [var('p', '5|10|15|20|25'), var('q', '5|10|15|20|25'), var('t', '2..9')],
                     [case('{{eval:1-(p+q)/100;d}}', [err('{{eval:1-p/100;d}}', 'Second échange oublié', 'Le second groupe compte ${{eval:100*t}}-u_n$ : ce $u_n$ compte aussi.'), err('{{eval:1-p/100+q/100;d}}', 'Signe', 'Le second groupe compte ${{eval:100*t}}-u_n$ : attention au signe.')], acceptDecimal=True),
                      case('{{eval:q*t}}', [err('{{eval:p*t}}', 'Pourcentages échangés', 'Regarde quel pourcentage rejoint le premier groupe.'), err('{{eval:100*t}}', 'Total', 'Prends seulement la part qui change de groupe.')])],
                     ['Le second groupe compte ${{eval:100*t}}-u_n$ personnes.', '$u_{n+1}={{eval:1-p/100;d}}u_n+{{eval:q/100;d}}({{eval:100*t}}-u_n)={{eval:1-(p+q)/100;d}}u_n+{{eval:q*t}}$.'],
                     'Écris d\'abord le nombre de personnes du second groupe avec $u_n$ : le total ne change pas.', ['p != q', 'p+q != 50'] + distinctes('q*t', '100*t'))


modele('O25c-echanges-total-constant', T25 % 3, 'Échanges entre deux groupes dont le total est constant.', PT,
       [echange('Deux salles de sport, A et B, ont ${{eval:100*t}}$ abonnés en tout. Chaque année, ${{p}}~\\%$ des abonnés de A partent chez B et ${{q}}~\\%$ de ceux de B partent chez A. On note $u_n$ le nombre d\'abonnés de A au bout de $n$ années.'),
        echange('Une entreprise a ${{eval:100*t}}$ salariés, qui viennent en train ou en voiture. Chaque mois, ${{p}}~\\%$ de ceux qui prenaient le train passent à la voiture, et ${{q}}~\\%$ de ceux qui prenaient la voiture passent au train. On note $u_n$ le nombre de salariés qui viennent en train au bout de $n$ mois.')],
       [{'p': 20, 'q': 10, 't': 6}] * 2, delay=120, level=2)

# --- Objectif 26 : suite géométrique cachée ------------------------------------------------------------------------------
T26 = 'Trouver la suite géométrique cachée : cas %d'
H26 = 'Cherche le nombre $c$ qui ne change pas : celui pour lequel $c=a\\times c+b$.'
AJOUT = 'Le nombre ajouté dans la relation n\'est pas celui qu\'on cherche : résous $c=a\\times c+b$.'
AFF, FRA = '{{eval:k/10;d}}u_n+{{eval:m*(10-k)}}', '\\dfrac{ {{j}} }{ {{eval:j+1}} }u_n+{{b}}'
J, B = var('j', '1..5'), var('b', '2..9')
modele('O26a-nombre-a-soustraire', T26 % 1, 'Trouver le nombre à soustraire.', PT,
       [variation('La suite $(u_n)$ vérifie, pour tout entier naturel $n$, $u_{n+1}=' + AFF + '$.\n\nLa suite définie par $v_n=u_n-c$ est géométrique quand $c=?$.', [K, M],
                  [case('{{eval:10*m}}', [err('{{eval:m*(10-k)}}', 'Nombre ajouté', AJOUT), err('-{{eval:10*m}}', 'Signe', 'Vérifie ta solution dans $c=a\\times c+b$.'), err('{{eval:10*m*(10-k)/(10+k)}}', 'Équation', 'Regroupe les $c$ du même côté : attention au signe.')], acceptDecimal=True)],
                  ['On résout $c={{eval:k/10;d}}c+{{eval:m*(10-k)}}$ : ${{eval:1-k/10;d}}c={{eval:m*(10-k)}}$, donc $c={{eval:10*m}}$.', 'Alors $v_{n+1}={{eval:k/10;d}}v_n$ : la suite est géométrique.'], H26),
        variation('La suite $(u_n)$ vérifie, pour tout entier naturel $n$, $u_{n+1}=' + FRA + '$.\n\nLa suite définie par $v_n=u_n-c$ est géométrique quand $c=?$.', [J, B],
                  [case('{{eval:b*(j+1)}}', [err('{{b}}', 'Nombre ajouté', AJOUT), err('-{{eval:b*(j+1)}}', 'Signe', 'Vérifie ta solution dans $c=a\\times c+b$.')], acceptDecimal=True)],
                  ['On résout $c=\\dfrac{ {{j}} }{ {{eval:j+1}} }c+{{b}}$ : $\\dfrac{1}{ {{eval:j+1}} }c={{b}}$, donc $c={{eval:b*(j+1)}}$.', 'Alors $v_{n+1}=\\dfrac{ {{j}} }{ {{eval:j+1}} }v_n$ : la suite est géométrique.'], H26)],
       [{'k': 7, 'm': 2}, {'j': 3, 'b': 5}], delay=60)
Q26 = '\n\nOn pose $v_n=u_n%s$. La suite $(v_n)$ est géométrique.\n\nSa raison est $?$ et son premier terme est $v_0=?$.'
H26B = 'Calcule $v_0$ avec $u_0$. Pour la raison, écris $v_{n+1}$ avec $u_{n+1}$, puis mets en facteur.'
ONE = 'La raison est le nombre qui multiplie $u_n$ dans la relation.'
modele('O26b-raison-et-premier-terme', T26 % 2, 'Raison et premier terme de vₙ = uₙ − c.', PT,
       [variation(rec('{{eval:10*m+d}}', AFF) + Q26 % '-{{eval:10*m}}', [K, M, D],
                  [case('{{eval:k/10;d}}', [err('{{eval:1-k/10;d}}', 'Complément à 1', ONE), err('{{eval:m*(10-k)}}', 'Nombre ajouté', ONE)], acceptDecimal=True), case('{{d}}', [err('{{eval:10*m+d}}', 'Premier terme de u', 'C\'est $u_0$, pas $v_0$.'), err('{{eval:20*m+d}}', 'Signe', 'On soustrait, on n\'ajoute pas.')])],
                  ['$v_{n+1}=u_{n+1}-{{eval:10*m}}={{eval:k/10;d}}u_n-{{eval:k*m}}$.', 'On met ${{eval:k/10;d}}$ en facteur : $v_{n+1}={{eval:k/10;d}}(u_n-{{eval:10*m}})={{eval:k/10;d}}v_n$.', '$v_0=u_0-{{eval:10*m}}={{d}}$.'], H26B, ['k != 5']),
        variation(rec('{{eval:b*(j+1)-d}}', FRA) + Q26 % '-{{eval:b*(j+1)}}', [J, B, D],
                  [case('\\frac{ {{j}} }{ {{eval:j+1}} }', [err('{{b}}', 'Nombre ajouté', ONE), err('\\frac{ {{eval:j+1}} }{ {{j}} }', 'Fraction inversée', ONE)]), case('-{{d}}', [err('{{d}}', 'Signe', 'Calcule $u_0-{{eval:b*(j+1)}}$, dans cet ordre.'), err('{{eval:b*(j+1)-d}}', 'Premier terme de u', 'C\'est $u_0$, pas $v_0$.')])],
                  ['$v_{n+1}=u_{n+1}-{{eval:b*(j+1)}}=\\dfrac{ {{j}} }{ {{eval:j+1}} }u_n-{{eval:b*j}}$.', 'On factorise : $v_{n+1}=\\dfrac{ {{j}} }{ {{eval:j+1}} }(u_n-{{eval:b*(j+1)}})=\\dfrac{ {{j}} }{ {{eval:j+1}} }v_n$.', '$v_0=u_0-{{eval:b*(j+1)}}=-{{d}}$.'], H26B, distinctes('b*(j+1)-d', 'd', '-d'))],
       [{'k': 7, 'm': 2, 'd': 4}, {'j': 3, 'b': 5, 'd': 4}], delay=75)
modele('O26c-constante-negative', T26 % 3, 'Constante négative : vₙ = uₙ + c.', PT,
       [variation(rec('{{d}}', '{{eval:k/10;d}}u_n-{{eval:m*(10-k)}}') + '\n\nLa suite définie par $v_n=u_n+c$ est géométrique quand $c=?$.\n\nSa raison est alors $?$ et son premier terme est $v_0=?$.', [K, M, D],
                  [case('{{eval:10*m}}', [err('-{{eval:10*m}}', 'Signe', 'La suite est $u_n+c$, avec un plus.'), err('{{eval:m*(10-k)}}', 'Nombre retranché', 'Le nombre retranché dans la relation n\'est pas celui qu\'on cherche.')]),
                   case('{{eval:k/10;d}}', [err('{{eval:1-k/10;d}}', 'Complément à 1', ONE)], acceptDecimal=True), case('{{eval:10*m+d}}', [err('{{eval:d-10*m}}', 'Signe', 'On ajoute $c$, on ne le soustrait pas.'), err('{{d}}', 'Premier terme de u', 'C\'est $u_0$, pas $v_0$.')])],
                  ['Le nombre qui ne change pas vérifie $x={{eval:k/10;d}}x-{{eval:m*(10-k)}}$ : $x=-{{eval:10*m}}$. On pose donc $v_n=u_n+{{eval:10*m}}$.', '$v_{n+1}={{eval:k/10;d}}u_n+{{eval:k*m}}={{eval:k/10;d}}(u_n+{{eval:10*m}})$ : la raison est ${{eval:k/10;d}}$, et $v_0={{d}}+{{eval:10*m}}={{eval:10*m+d}}$.'],
                  'Cherche le nombre $x$ pour lequel $x=a\\times x+b$ : il est négatif. Soustraire un nombre négatif, c\'est ajouter.', ['k != 5']),
        variation(rec('{{d}}', '{{a}}u_n+{{eval:m*(a-1)}}') + '\n\nLa suite définie par $v_n=u_n+c$ est géométrique quand $c=?$.\n\nSa raison est alors $?$ et son premier terme est $v_0=?$.', [var('a', '3..6'), M, D],
                  [case('{{m}}', [err('-{{m}}', 'Signe', 'La suite est $u_n+c$, avec un plus.'), err('{{eval:m*(a-1)}}', 'Nombre ajouté', 'Le nombre ajouté dans la relation n\'est pas celui qu\'on cherche.')]),
                   case('{{a}}', [err('{{eval:a-1}}', 'Facteur de c', ONE)]), case('{{eval:d+m}}', [err('{{eval:d-m}}', 'Signe', 'On ajoute $c$, on ne le soustrait pas.'), err('{{d}}', 'Premier terme de u', 'C\'est $u_0$, pas $v_0$.')])],
                  ['Le nombre qui ne change pas vérifie $x={{a}}x+{{eval:m*(a-1)}}$ : $x=-{{m}}$. On pose donc $v_n=u_n+{{m}}$.', '$v_{n+1}={{a}}u_n+{{eval:a*m}}={{a}}(u_n+{{m}})$ : la raison est ${{a}}$, et $v_0={{d}}+{{m}}={{eval:d+m}}$.'],
                  'Cherche le nombre $x$ pour lequel $x=a\\times x+b$ : il est négatif. Soustraire un nombre négatif, c\'est ajouter.')],
       [{'k': 7, 'm': 2, 'd': 4}, {'a': 3, 'm': 4, 'd': 2}], delay=105, level=2)

# --- Objectif 27 : exprimer u_n ----------------------------------------------------------------------------------------------
T27, H27 = 'Exprimer uₙ en fonction de n quand uₙ₊₁ = a uₙ + b : cas %d', 'Calcule $v_0$, écris $v_n$ en fonction de $n$, puis reviens à $u_n$.'
Q27 = '\n\nOn pose $v_n=u_n-%s$ : la suite $(v_n)$ est géométrique.\n\n$u_n=?$'
DEP = 'Le premier terme à utiliser est $v_0$, pas $u_0$.'
RET = 'C\'est $v_n$ : il faut revenir à $u_n$.'
ROT = 'De $v_n=u_n-c$, on tire $u_n=v_n+c$.'


def explicite(u0, relation, c, v0, raison, variables, conditions=None, en_plus=()):
    f = v0 + '\\times' + raison + '^n'
    return variation(rec(u0, relation) + Q27 % c, variables,
                     [case(f + '+' + c, [err(u0 + '\\times' + raison + '^n+' + c, 'Premier terme de u', DEP), err(f, 'Retour à u oublié', RET), err(f + '-' + c, 'Signe du retour', ROT), *en_plus])],
                     ['$v_0=u_0-%s=%s$ et la raison est $%s$ : $v_n=%s$.' % (c, v0, raison, f), '$u_n=v_n+%s=%s+%s$.' % (c, f, c)], H27, conditions)


HORSFORME = {'constraints': {'form': 'off', 'products': 'off'}}
modele('O27a-raison-entre-zero-et-un', T27 % 1, 'a entre 0 et 1.', PT,
       [explicite('{{eval:10*m+d}}', AFF, '{{eval:10*m}}', '{{d}}', '{{eval:k/10;d}}', [K, M, D]),
        explicite('{{eval:b*(j+1)+d}}', FRA, '{{eval:b*(j+1)}}', '{{d}}', '\\left(\\frac{ {{j}} }{ {{eval:j+1}} }\\right)', [J, B, D])],
       [{'k': 7, 'm': 2, 'd': 4}, {'j': 3, 'b': 5, 'd': 4}], options=HORSFORME, delay=90)
modele('O27b-raison-plus-grande-que-un', T27 % 2, 'a plus grand que 1.', PT,
       [explicite('{{eval:m+d}}', '{{a}}u_n-{{eval:m*(a-1)}}', '{{m}}', '{{d}}', '{{a}}', [var('a', '2..6'), M, D], ['a != d']),
        explicite('{{eval:100*m+10*d}}', '{{eval:1+k/10;d}}u_n-{{eval:10*m*k}}', '{{eval:100*m}}', '{{eval:10*d}}', '{{eval:1+k/10;d}}', [K, M, D])],
       [{'a': 3, 'm': 4, 'd': 2}, {'k': 2, 'm': 3, 'd': 5}], options=HORSFORME, delay=90)
PAR = 'La raison est négative : mets-la entre parenthèses, c\'est elle tout entière qui est à la puissance $n$.'
modele('O27c-raison-negative', T27 % 3, 'a négatif : parenthèses.', PT,
       [explicite('{{eval:m+d}}', '-{{a}}u_n+{{eval:m*(a+1)}}', '{{m}}', '{{d}}', '(-{{a}})', [var('a', '2..6'), M, D], ['a != d'], [err('-{{d}}\\times{{a}}^n+{{m}}', 'Parenthèses oubliées', PAR)]),
        explicite('{{eval:10*m+d}}', '-{{eval:k/10;d}}u_n+{{eval:m*(10+k)}}', '{{eval:10*m}}', '{{d}}', '(-{{eval:k/10;d}})', [K, M, D], None, [err('-{{d}}\\times{{eval:k/10;d}}^n+{{eval:10*m}}', 'Parenthèses oubliées', PAR)])],
       [{'a': 3, 'm': 4, 'd': 2}, {'k': 7, 'm': 2, 'd': 4}], options=HORSFORME, delay=90, level=2)

# --- Objectif 28 : limite ---------------------------------------------------------------------------------------------------------
T28 = 'Trouver la limite d\'une suite uₙ₊₁ = a uₙ + b : cas %d'
H28 = 'Cherche le nombre $c$ pour lequel $c=a\\times c+b$. La suite $(u_n-c)$ est géométrique : que devient-elle ?'
AJ28 = ('Nombre ajouté', 'Le nombre ajouté n\'est pas la limite : la suite s\'approche du nombre qui ne change pas.')
VZ = ('0', 'Limite de la puissance', 'C\'est $u_n-c$ qui tend vers $0$, pas $u_n$.')
VC = 'La suite $(u_n-{{eval:10*m}})$ est géométrique de raison $%s{{eval:k/10;d}}$, comprise entre $-1$ et $1$ : elle tend vers $0$. Donc $u_n$ tend vers ${{eval:10*m}}$.'
modele('O28a-limite-a-entre-zero-et-un', T28 % 1, 'a entre 0 et 1.', PT,
       [limite('', '{{eval:10*m}}', [('{{eval:m*(10-k)}}', *AJ28), VZ, (PINF, 'Limite infinie', 'La raison est entre $-1$ et $1$ : la suite converge.')], [K, M, D], ['$c={{eval:k/10;d}}c+{{eval:m*(10-k)}}$ donne $c={{eval:10*m}}$.', VC % ''], H28, enonce=rec('{{eval:10*m+d}}', AFF)),
        limite('', '{{eval:b*(j+1)}}', [('{{b}}', *AJ28), VZ, (PINF, 'Limite infinie', 'La raison est entre $-1$ et $1$ : la suite converge.')], [J, B, D], ['$c=\\dfrac{ {{j}} }{ {{eval:j+1}} }c+{{b}}$ donne $c={{eval:b*(j+1)}}$.', 'La suite $(u_n-{{eval:b*(j+1)}})$ est géométrique de raison $\\dfrac{ {{j}} }{ {{eval:j+1}} }$ : elle tend vers $0$. Donc $u_n$ tend vers ${{eval:b*(j+1)}}$.'], H28, enonce=rec('{{d}}', FRA))],
       [{'k': 7, 'm': 2, 'd': 4}, {'j': 3, 'b': 5, 'd': 4}], delay=60)
modele('O28b-limite-a-negatif', T28 % 2, 'a entre −1 et 0.', PT,
       [limite('', '{{eval:10*m}}', [('{{eval:m*(10+k)}}', *AJ28), VZ, ('{{eval:10*m*(10+k)/(10-k)}}', 'Signe dans l\'équation', 'Dans $c=a\\times c+b$, le nombre $a$ est négatif : attention en regroupant.')], [K, M, D], ['$c=-{{eval:k/10;d}}c+{{eval:m*(10+k)}}$ donne ${{eval:1+k/10;d}}c={{eval:m*(10+k)}}$, donc $c={{eval:10*m}}$.', VC % '-'], H28, enonce=rec('{{d}}', '-{{eval:k/10;d}}u_n+{{eval:m*(10+k)}}'))],
       [{'k': 7, 'm': 2, 'd': 4}], delay=60)
FIXE = ('{{m}}', 'Nombre qui ne change pas', 'La raison est plus grande que $1$ : la suite s\'éloigne de ce nombre.')
H28C = H28 + ' Regarde aussi son premier terme.'
GD = '{{a}}u_n-{{eval:m*(a-1)}}'
modele('O28c-limite-a-plus-grand-que-un', T28 % 3, 'a > 1 : le signe dépend de u₀.', PT,
       [limite('', PINF, [FIXE, (MINF, 'Signe', 'Compare $u_0$ au nombre qui ne change pas.')], [var('a', '2..6'), M, D], ['$c={{a}}c-{{eval:m*(a-1)}}$ donne $c={{m}}$ : la suite $(u_n-{{m}})$ est géométrique de raison ${{a}}$ et de premier terme ${{d}}$.', '$u_n={{d}}\\times{{a}}^n+{{m}}$ tend vers $+\\infty$.'], H28C, enonce=rec('{{eval:m+d}}', GD)),
        limite('', MINF, [FIXE, (PINF, 'Signe', 'Compare $u_0$ au nombre qui ne change pas.')], [var('a', '2..6'), M, D], ['$c={{a}}c-{{eval:m*(a-1)}}$ donne $c={{m}}$ : la suite $(u_n-{{m}})$ est géométrique de raison ${{a}}$ et de premier terme $-{{d}}$.', '$u_n=-{{d}}\\times{{a}}^n+{{m}}$ tend vers $-\\infty$.'], H28C, enonce=rec('{{eval:m-d}}', GD))],
       [{'a': 3, 'm': 4, 'd': 2}] * 2, delay=60, level=2)

# --- Objectif 29 : limite d'un total ---------------------------------------------------------------------------------------------------
T29 = 'Calculer la limite d\'un total : cas %d'
INFI = (PINF, 'Total infini', 'On ajoute des nombres de plus en plus petits, d\'une suite géométrique de raison plus petite que $1$.')


def total(contexte):
    return variation(contexte, [var('v', '20|40|60|80'), var('p', '10|20|25|40')],
                     [case('{{eval:100*v/p}}', [err('{{v}}', 'Premier terme seulement', 'Il faut ajouter toutes les quantités, pas seulement la première.'), err('{{eval:v/(1-p/100)}}', 'Raison mal lue', 'Au dénominateur, c\'est $1-q$, avec $q={{eval:1-p/100;d}}$.'), err(*INFI)], acceptDecimal=True)],
                     ['Les quantités forment une suite géométrique de premier terme ${{v}}$ et de raison ${{eval:1-p/100;d}}$.', 'Leur total est ${{v}}\\times\\dfrac{1-{{eval:1-p/100;d}}^{n+1}}{1-{{eval:1-p/100;d}}}$, qui tend vers $\\dfrac{ {{v}} }{ {{eval:p/100;d}} }={{eval:100*v/p}}$.'],
                     'Quelle est la nature de la suite des quantités ? Écris leur somme avec la formule, puis cherche sa limite.')


modele('O29a-total-non-ecrit', T29 % 1, 'Total dont la somme n\'est pas écrite.', PT,
       [total('Une carrière fournit ${{v}}$ tonnes de pierre la première année, puis, chaque année, ${{p}}~\\%$ de moins que l\'année précédente.\n\nLa masse totale fournie tend vers $?$ tonnes.'),
        total('Une fuite laisse couler ${{v}}$ litres d\'eau la première heure, puis, chaque heure, ${{p}}~\\%$ de moins que l\'heure précédente.\n\nLe volume total perdu tend vers $?$ litres.')],
       [{'v': 60, 'p': 20}] * 2, delay=90, level=2)
MONT = 'Pense aussi aux montées : après chaque rebond, la balle monte puis redescend.'
CHUTE = 'La première descente n\'est précédée d\'aucune montée.'
H29B = 'Calcule à part le total des descentes et le total des montées. La première montée est plus petite que la première descente.'
QB = '\n\nLa distance totale parcourue par la balle, descentes et montées, tend vers $?$ mètres.'
modele('O29b-total-de-deux-sommes', T29 % 2, 'Total de deux sommes : descentes et montées d\'une balle.', PT,
       [variation('On lâche une balle d\'une hauteur de ${{h}}$ mètres. À chaque rebond, elle remonte à ${{r}}~\\%$ de la hauteur précédente.' + QB, [var('h', '2..9'), var('r', '20|50|60|75|80')],
                  [case('{{eval:h*(100+r)/(100-r)}}', [err('{{eval:100*h/(100-r)}}', 'Montées oubliées', MONT), err('{{eval:200*h/(100-r)}}', 'Montée en trop', CHUTE), err(*INFI)], acceptDecimal=True)],
                  ['Descentes : ${{h}}+{{h}}\\times{{eval:r/100;d}}+\\cdots$ tend vers $\\dfrac{ {{h}} }{1-{{eval:r/100;d}}}={{eval:100*h/(100-r)}}$.', 'Montées : la première est ${{eval:h*r/100;d}}$, donc leur total tend vers $\\dfrac{ {{eval:h*r/100;d}} }{1-{{eval:r/100;d}}}={{eval:r*h/(100-r)}}$.', 'Au total : ${{eval:h*(100+r)/(100-r)}}$ mètres.'], H29B),
        variation('On lâche une balle d\'une hauteur de ${{h}}$ mètres. À chaque rebond, elle remonte aux $\\dfrac{ {{j}} }{ {{eval:j+1}} }$ de la hauteur précédente.' + QB, [var('h', '2..9'), var('j', '2..5')],
                  [case('{{eval:h*(2*j+1)}}', [err('{{eval:h*(j+1)}}', 'Montées oubliées', MONT), err('{{eval:2*h*(j+1)}}', 'Montée en trop', CHUTE), err(*INFI)], acceptDecimal=True)],
                  ['Descentes : premier terme ${{h}}$, raison $\\dfrac{ {{j}} }{ {{eval:j+1}} }$ ; leur total tend vers ${{h}}\\times{{eval:j+1}}={{eval:h*(j+1)}}$.', 'Montées : ce sont toutes les descentes sauf la première, donc leur total tend vers ${{eval:h*(j+1)}}-{{h}}={{eval:h*j}}$.', 'Au total : ${{eval:h*(2*j+1)}}$ mètres.'], H29B)],
       [{'h': 3, 'r': 60}, {'h': 3, 'j': 3}], delay=120, level=2)

# --- Objectif 30 : interpréter une limite -----------------------------------------------------------------------------------------------------
T30 = 'Interpréter une limite dans une situation concrète : cas %d'
H30 = 'Cherche la limite de la suite, puis dis avec des mots ce que devient la quantité.'
L_, C_ = var('l', '20|30|40|50|60'), var('c', '5..15')
DEBUT, LG = 'C\'est la valeur de départ : la puissance diminue ensuite.', '\n\nÀ long terme, %s :'
FIN30 = {1: ('Limite nulle', 'C\'est la puissance qui tend vers $0$ : il reste un nombre.'), 2: ('Limite infinie', 'La raison de la puissance est plus petite que $1$.'), 3: ('Valeur de départ', DEBUT)}
S30 = ['La raison ${{eval:k/10;d}}$ est entre $0$ et $1$ : la puissance tend vers $0$.', 'La suite tend vers ${{l}}$ : la quantité se stabilise autour de ${{l}}$.']
modele('O30a-limite-finie', T30 % 1, 'Limite finie non nulle : la grandeur se stabilise.', PT,
       [qcm('La température d\'une boisson, en degrés, au bout de $n$ minutes est $u_n={{l}}+{{c}}\\times{{eval:k/10;d}}^n$.' + LG % 'cette température', ['se stabilise autour de ${{l}}$ degrés', 'se rapproche de $0$ degré', 'augmente sans limite', 'se stabilise autour de ${{eval:l+c}}$ degrés'], 0, FIN30, [L_, C_, K], S30, H30, melanger=True),
        qcm('Le nombre d\'oiseaux d\'une réserve au bout de $n$ années est environ $u_n={{l}}-{{c}}\\times{{eval:k/10;d}}^n$.' + LG % 'le nombre d\'oiseaux', ['se stabilise autour de ${{l}}$', 'se rapproche de $0$', 'augmente sans limite', 'se stabilise autour de ${{eval:l-c}}$'], 0, {**FIN30, 3: ('Valeur de départ', 'C\'est la valeur de départ : elle change ensuite.')}, [L_, C_, K], S30, H30, melanger=True)],
       [{'l': 30, 'c': 10, 'k': 7}] * 2, delay=45)
V_ = var('v', '100|200|300|400|500|600|700|800|900')
modele('O30b-limite-nulle-ou-infinie', T30 % 2, 'Limite nulle ou infinie.', PT,
       [qcm('La masse d\'un médicament dans le sang, en milligrammes, au bout de $n$ heures est $u_n={{v}}\\times{{eval:1-p/100;d}}^n$.' + LG % 'cette masse', ['se rapproche de $0$ : le médicament disparaît', 'augmente sans limite', 'se stabilise autour de ${{v}}$ milligrammes', 'se stabilise autour de ${{eval:v-v*p/100}}$ milligrammes'], 0,
            {1: ('Limite infinie', 'La raison est plus petite que $1$ : la masse diminue.'), 2: ('Valeur de départ', 'C\'est la masse au départ : elle diminue ensuite.'), 3: ('Premier terme suivant', 'C\'est la masse au bout d\'une heure : elle diminue encore ensuite.')}, [V_, var('p', '5..30')],
            ['La raison ${{eval:1-p/100;d}}$ est entre $0$ et $1$ : la suite tend vers $0$.', 'Le médicament disparaît peu à peu.'], H30, melanger=True),
        qcm('Le nombre de visites d\'un site au bout de $n$ jours est environ $u_n={{v}}\\times{{eval:1+p/100;d}}^n$.' + LG % 'le nombre de visites', ['augmente sans limite', 'se rapproche de $0$', 'se stabilise autour de ${{v}}$', 'se stabilise autour de ${{eval:v+v*p/100}}$'], 0,
            {1: ('Limite nulle', 'La raison est plus grande que $1$ : le nombre augmente.'), 2: ('Valeur de départ', 'C\'est le nombre au départ : il augmente ensuite.'), 3: ('Premier terme suivant', 'C\'est le nombre au bout d\'un jour : il augmente encore ensuite.')}, [V_, var('p', '5..30')],
            ['La raison ${{eval:1+p/100;d}}$ est plus grande que $1$ : la suite tend vers $+\\infty$.', 'Dans ce modèle, le nombre de visites dépasse n\'importe quel nombre : il augmente sans limite.'], H30, melanger=True)],
       [{'v': 400, 'p': 20}] * 2, delay=45)
DEPASSE = ['oui, à partir d\'un certain rang', 'non, il s\'en rapproche autant qu\'on veut sans l\'atteindre', 'non, il reste toujours loin de ${{s}}$', 'oui, mais une seule fois']
LL, CC = var('l', '200|300|400|500|600|700|800'), var('c', '50|60|70|80|90|110|120')
H30C = 'Cherche la limite de la suite et compare-la à ${{s}}$. Les termes peuvent-ils dépasser la limite ?'
UNE = ('Une seule fois', 'La suite est croissante : une fois ce nombre dépassé, elle ne redescend pas.')


def depasse(contexte, juste, ecart, messages, etape):
    return qcm(contexte + ' au bout de $n$ mois est environ $u_n={{l}}-{{c}}\\times{{eval:k/10;d}}^n$.\n\nCe nombre dépassera-t-il un jour ${{s}}$ ?', DEPASSE, juste, {**messages, 3: UNE}, [LL, CC, K, var('s', ecart)],
               ['La puissance tend vers $0$ : la suite tend vers ${{l}}$, en restant plus petite que ${{l}}$.', etape], H30C)


LIMI = 'La limite est ${{l}}$ : compare-la à ${{s}}$.'
modele('O30c-comparer-la-limite', T30 % 3, 'Comparer la limite à une valeur donnée.', PT,
       [depasse('Le nombre d\'abonnés d\'une chaîne', 0, 'eval:l-10', {1: ('Limite mal comparée', LIMI), 2: ('Limite mal comparée', LIMI)}, 'Or ${{l}}>{{s}}$ : à partir d\'un certain rang, tous les termes dépassent ${{s}}$.'),
        depasse('Le nombre d\'adhérents d\'un club', 2, 'eval:l+50', {0: ('Limite mal comparée', LIMI), 1: ('Limite mal comparée', LIMI)}, 'Tous les termes sont plus petits que ${{l}}$, donc ils restent loin de ${{s}}$.'),
        depasse('Le nombre d\'arbres d\'une forêt', 1, 'eval:l', {0: ('Limite dépassée', 'La limite est ${{l}}$ : regarde si les termes sont au-dessus ou en dessous.'), 2: ('Limite mal comparée', LIMI)}, 'Les termes se rapprochent de ${{s}}$ autant qu\'on veut, mais restent plus petits.')],
       [{'l': 500, 'c': 100, 'k': 7}] * 3, delay=60, level=2)
