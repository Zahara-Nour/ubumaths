"""Écrit les modèles neufs des objectifs 5 à 9 (« Arbres pondérés et probabilités totales ») de « Quantifier le
hasard », 1re spé. L'objectif 10 n'a que des modèles déjà publiés.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

- Objectif 6 : même énoncé et mêmes choix dans les trois modèles, d'après e0520082 (qui reste en place).
- Un arbre à compléter porte des lettres (p, q, r, s) sur les branches demandées : une case ne se pose pas sur
  l'arbre lui-même.

Usage : python3 docs/wip/questions/objectifs-hasard-arbres.py scripts/questions/1spe-objectifs-hasard-arbres
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

ARBRES = 'Probabilités > Probabilités conditionnelles > arbres pondérés'
TOTALES = 'Probabilités > Probabilités conditionnelles > probabilités totales'
ecrire = dossier(sys.argv[1])

# --- Objectif 5 : compléter les pondérations ----------------------------------------------------
M_CONTRAIRE = 'Relis bien : ce pourcentage est celui de l\'évènement contraire.'
M_SOMME1 = 'Les branches qui partent d\'un même point ont pour somme 1.'
M_INTER = 'Sur cette branche, on écrit une probabilité conditionnelle, pas la probabilité du chemin entier.'


def arbre_a_completer(texte, a, b, cases, etapes, indice, conditions):
    arbre = ('```probtree\n%(a)s:p\n  %(b)s:q\n  \\overline{%(b)s}:?\n\\overline{%(a)s}:?\n  %(b)s:r\n'
             '  \\overline{%(b)s}:s\n```' % {'a': a, 'b': b})
    return variation(texte + '\n\n' + arbre + '\n\n' + FORME + '\n\n$p=?$\n\n$q=?$\n\n$r=?$\n\n$s=?$',
                     [var('x', '15..85'), var('y', '10..90'), var('z', '10..90')], cases, etapes, indice, conditions)


DISTINCTS = ['x != 50', 'y != 50', 'z != 50', 'y != z', 'y+z != 100']
ecrire('O5a-completer-l-arbre', 'Compléter un arbre pondéré : cas 1', 'Les trois données se posent directement.',
       ARBRES, '2-393',
       [arbre_a_completer(
           'Dans un lycée, ${{x}}\\,\\%$ des élèves mangent à la cantine. Parmi eux, ${{y}}\\,\\%$ viennent en bus. Parmi '
           'ceux qui ne mangent pas à la cantine, ${{z}}\\,\\%$ viennent en bus.\n\nOn choisit un élève au hasard. On note '
           '$C$ l\'évènement « il mange à la cantine » et $B$ l\'évènement « il vient en bus ».', 'C', 'B',
           [case('{{eval:x/100}}', [err('{{eval:(100-x)/100}}', 'Contraire', M_CONTRAIRE)]),
            case('{{eval:y/100}}', [err('{{eval:x*y/10000}}', 'Intersection au lieu de la conditionnelle', M_INTER),
                                    err('{{eval:(100-y)/100}}', 'Contraire', M_CONTRAIRE)]),
            case('{{eval:z/100}}', [err('{{eval:(100-x)*z/10000}}', 'Intersection au lieu de la conditionnelle', M_INTER),
                                    err('{{eval:(100-z)/100}}', 'Contraire', M_CONTRAIRE)]),
            case('{{eval:(100-z)/100}}', [err('{{eval:z/100}}', 'Contraire', M_CONTRAIRE),
                                          err('{{eval:(100-y)/100}}', 'Autre groupe',
                                              'Cette branche part du contraire de C : utilise les élèves qui ne mangent '
                                              'pas à la cantine.')])],
           ['Premier niveau : $p=P(C)={{eval:x/100;d}}$.',
            '« Parmi ceux qui mangent à la cantine » : $q=P_C(B)={{eval:y/100;d}}$.',
            '« Parmi ceux qui ne mangent pas à la cantine » : $r=P_{\\overline{C}}(B)={{eval:z/100;d}}$.',
            'Deux branches qui partent du même point ont pour somme $1$ : $s=1-{{eval:z/100;d}}={{eval:(100-z)/100;d}}$.'],
           'Pour chaque pourcentage, demande-toi dans quel groupe il est pris.', DISTINCTS)],
       [{'x': 60, 'y': 35, 'z': 20}], level=2, delay=90, grades=('2', '1_SPE'))

ecrire('O5b-completer-l-arbre-contraire', 'Compléter un arbre pondéré : cas 2',
       'Une donnée porte sur l\'évènement contraire.', ARBRES, '2-393',
       [arbre_a_completer(
           '${{x}}\\,\\%$ des abonnés d\'une plateforme de vidéos ont moins de $25$ ans. Parmi eux, ${{y}}\\,\\%$ ne '
           'regardent pas de séries. Parmi les abonnés de $25$ ans ou plus, ${{z}}\\,\\%$ regardent des séries.\n\nOn '
           'choisit un abonné au hasard. On note $J$ l\'évènement « il a moins de $25$ ans » et $S$ l\'évènement « il '
           'regarde des séries ».', 'J', 'S',
           [case('{{eval:x/100}}', [err('{{eval:(100-x)/100}}', 'Contraire', M_CONTRAIRE)]),
            case('{{eval:(100-y)/100}}', [err('{{eval:y/100}}', 'Contraire', M_CONTRAIRE),
                                          err('{{eval:x*(100-y)/10000}}', 'Intersection au lieu de la conditionnelle',
                                              M_INTER)]),
            case('{{eval:z/100}}', [err('{{eval:(100-z)/100}}', 'Contraire', M_CONTRAIRE),
                                    err('{{eval:(100-x)*z/10000}}', 'Intersection au lieu de la conditionnelle',
                                        M_INTER)]),
            case('{{eval:(100-z)/100}}', [err('{{eval:z/100}}', 'Contraire', M_CONTRAIRE),
                                          err('{{eval:y/100}}', 'Autre groupe',
                                              'Cette branche part du contraire de J : utilise les abonnés de 25 ans ou '
                                              'plus.')])],
           ['Premier niveau : $p=P(J)={{eval:x/100;d}}$.',
            '« Ne regardent pas » : ${{eval:y/100;d}}$ est $P_J(\\overline{S})$, donc '
            '$q=P_J(S)=1-{{eval:y/100;d}}={{eval:(100-y)/100;d}}$.',
            '« Parmi les abonnés de $25$ ans ou plus » : $r=P_{\\overline{J}}(S)={{eval:z/100;d}}$.',
            'Deux branches qui partent du même point ont pour somme $1$ : $s=1-{{eval:z/100;d}}={{eval:(100-z)/100;d}}$.'],
           'Une des données parle de ceux qui ne regardent pas de séries : sur quelle branche va-t-elle ?', DISTINCTS)],
       [{'x': 40, 'y': 30, 'z': 45}], level=2, delay=90, grades=('2', '1_SPE'))

# --- Objectif 6 : partition ---------------------------------------------------------------------
CHOIX6 = ('```choix\nmelanger: non\n- forment une partition de l\'univers\n'
          '- ne forment pas une partition : deux d\'entre eux ont une issue en commun\n'
          '- ne forment pas une partition : une issue n\'est dans aucun d\'eux\n```')
M6 = ['Vérifie que chaque issue est dans un évènement, et dans un seul.',
      'Compare les évènements deux à deux : aucune issue n\'est dans deux d\'entre eux.',
      'Passe toutes les issues en revue : chacune est dans au moins un évènement.']
L6 = ['Partition', 'Issue en commun', 'Issue oubliée']
H6 = 'Prends les issues une par une : dans combien d\'évènements chacune se trouve-t-elle ?'
FIN6 = ['Chaque issue est dans un évènement et un seul : c\'est une partition de l\'univers.',
        'L\'issue $%s$ est à la fois dans $A$ et dans $B$ : ce n\'est pas une partition.',
        'L\'issue $%s$ n\'est dans aucun des trois évènements : ce n\'est pas une partition.']


def partition(nom, cas, description, bon, debut_b, issue, evenements_de, ensembles_de, issue_de):
    cases = [case(bon, [err(i, L6[i], M6[i]) for i in range(3) if i != bon])]
    fin = lambda i: FIN6[bon] % i if bon else FIN6[0]
    jetons = variation(
        'Un sac contient ${{n}}$ jetons numérotés de $1$ à ${{n}}$. On tire un jeton au hasard et on considère les '
        'évènements :\n\n- $A$ : « le numéro est inférieur ou égal à ${{a}}$ » ;\n- $B$ : « le numéro est compris entre '
        '${{%s}}$ et ${{b}}$, bornes comprises » ;\n- $C$ : « le numéro est supérieur ou égal à ${{eval:b+1}}$ ».\n\nLes '
        'évènements $A$, $B$ et $C$ :\n\n%s' % (debut_b, CHOIX6),
        [var('n', '12..20'), var('a', '2..6'), var('b', '6..15')], cases,
        ['$A$ va de $1$ à ${{a}}$, $B$ de ${{%s}}$ à ${{b}}$ et $C$ de ${{eval:b+1}}$ à ${{n}}$.' % debut_b, fin(issue)],
        H6, ['b >= a+3', 'n >= b+3'])
    de = variation(
        'On lance un dé à six faces et on considère les évènements :\n\n%s\n\nLes évènements $A$, $B$ et $C$ :\n\n%s'
        % (evenements_de, CHOIX6), [], cases, [ensembles_de, fin(issue_de)], H6)
    ecrire(nom, 'Reconnaître une partition de l\'univers : cas %d' % cas, description, TOTALES, '1SPE-337',
           [jetons, de], [{'n': 15, 'a': 4, 'b': 9}, {}], delay=45)


PAIR = '- $A$ : « le résultat est pair » ;\n'
partition('O6a-partition-1', 1, 'Les trois évènements forment une partition.', 0, 'eval:a+1', '',
          PAIR + '- $B$ : « le résultat est $1$ ou $3$ » ;\n- $C$ : « le résultat est $5$ ».',
          '$A=\\{2\\,;4\\,;6\\}$, $B=\\{1\\,;3\\}$ et $C=\\{5\\}$.', '')
partition('O6b-partition-2', 2, 'Deux évènements se recoupent.', 1, 'a', '{{a}}',
          PAIR + '- $B$ : « le résultat est un multiple de $3$ » ;\n- $C$ : « le résultat est $1$ ou $5$ ».',
          '$A=\\{2\\,;4\\,;6\\}$, $B=\\{3\\,;6\\}$ et $C=\\{1\\,;5\\}$.', '6')
partition('O6c-partition-3', 3, 'Une issue n\'est dans aucun évènement.', 2, 'eval:a+2', '{{eval:a+1}}',
          PAIR + '- $B$ : « le résultat est $1$ » ;\n- $C$ : « le résultat est $5$ ».',
          '$A=\\{2\\,;4\\,;6\\}$, $B=\\{1\\}$ et $C=\\{5\\}$.', '3')

# --- Objectif 7 : probabilités totales ----------------------------------------------------------
ARBRE2 = ('```probtree\nA:0.{{a}}\n  B:0.{{b}}\n  \\overline{B}:0.{{eval:10-b}}\n\\overline{A}:0.{{eval:10-a}}\n'
          '  B:0.{{c}}\n  \\overline{B}:0.{{eval:10-c}}\n```')
INTRO = 'On considère l\'arbre pondéré ci-dessous.\n\n'
ABC = [var('a', '2..8'), var('b', '1..9'), var('c', '1..9')]
UN_CHEMIN = 'Tu n\'as gardé qu\'un seul chemin : additionne les probabilités de tous les chemins qui mènent à cet évènement.'
ADDITION = ('Tu as additionné des probabilités conditionnelles : multiplie d\'abord chacune par la probabilité de la '
            'première branche.')
H7 = 'Repère tous les chemins qui se terminent par l\'évènement demandé.'

ecrire('O7a-probabilites-totales-deux', 'Probabilité d\'un évènement au bout de plusieurs branches : arbre 1',
       'Deux branches au départ.', TOTALES, '1SPE-340',
       [variation(INTRO + ARBRE2 + '\n\n' + FORME + '\n\n$P(B)=?$', ABC,
                  [case('{{eval:(a*b+(10-a)*c)/100}}', [
                      err('{{eval:a*b/100}}', 'Un seul chemin (par A)', UN_CHEMIN),
                      err('{{eval:(10-a)*c/100}}', 'Un seul chemin (par le contraire de A)', UN_CHEMIN),
                      err('{{eval:(b+c)/10}}', 'Conditionnelles additionnées', ADDITION),
                      err('{{eval:(b+c)/20}}', 'Moyenne des conditionnelles',
                          'Une moyenne simple ne tient pas compte des probabilités des premières branches.')])],
                  ['Deux chemins mènent à $B$ : $P(B)=P(A\\cap B)+P(\\overline{A}\\cap B)$.',
                   '$P(B)=0.{{a}}\\times0.{{b}}+0.{{eval:10-a}}\\times0.{{c}}={{eval:a*b/100;d}}+'
                   '{{eval:(10-a)*c/100;d}}={{eval:(a*b+(10-a)*c)/100;d}}$.'], H7, ['b != c', 'a != 5', 'a*b != (10-a)*c'])],
       [{'a': 3, 'b': 4, 'c': 6}], level=2, delay=90)

ecrire('O7b-probabilites-totales-trois', 'Probabilité d\'un évènement au bout de plusieurs branches : arbre 2',
       'Trois branches au départ.', TOTALES, '1SPE-340',
       [variation(INTRO + '```probtree\nA:0.{{a}}\n  D:0.{{r}}\n  \\overline{D}:0.{{eval:10-r}}\nB:0.{{b}}\n  D:0.{{s}}\n'
                  '  \\overline{D}:0.{{eval:10-s}}\nC:0.{{eval:10-a-b}}\n  D:0.{{t}}\n  \\overline{D}:0.{{eval:10-t}}\n```\n\n'
                  + FORME + '\n\n$P(D)=?$',
                  [var('a', '1..7'), var('b', '1..7'), var('r', '1..9'), var('s', '1..9'), var('t', '1..9')],
                  [case('{{eval:(a*r+b*s+(10-a-b)*t)/100}}', [
                      err('{{eval:a*r/100}}', 'Un seul chemin', UN_CHEMIN),
                      err('{{eval:(a*r+b*s)/100}}', 'Un chemin oublié', 'Trois chemins mènent à D : il en manque un.'),
                      err('{{eval:(r+s+t)/30}}', 'Moyenne des conditionnelles',
                          'Une moyenne simple ne tient pas compte des probabilités des premières branches.'),
                      err('{{eval:(r+s+t)/10}}', 'Conditionnelles additionnées', ADDITION)])],
                  ['Trois chemins mènent à $D$ : $P(D)=P(A\\cap D)+P(B\\cap D)+P(C\\cap D)$.',
                   '$P(D)=0.{{a}}\\times0.{{r}}+0.{{b}}\\times0.{{s}}+0.{{eval:10-a-b}}\\times0.{{t}}={{eval:a*r/100;d}}+'
                   '{{eval:b*s/100;d}}+{{eval:(10-a-b)*t/100;d}}={{eval:(a*r+b*s+(10-a-b)*t)/100;d}}$.'], H7,
                  ['a+b <= 9', 'r != s', 's != t', 'r != t'])],
       [{'a': 2, 'b': 5, 'r': 4, 's': 3, 't': 1}], level=2, delay=120)

# --- Objectif 8 : probabilité manquante ---------------------------------------------------------
PB = '{{eval:(a*b+(10-a)*k)/100;d}}'
ABK = [var('a', '2..8'), var('b', '1..9'), var('k', '1..9')]
H8 = 'Écris la formule des probabilités totales : tu obtiens une équation d\'inconnue $x$.'

ecrire('O8a-inconnue-au-premier-niveau', 'Probabilité manquante dans un arbre : cas 1', 'P(A) est inconnue.', TOTALES,
       '1SPE-340',
       [variation(INTRO + '```probtree\nA:x\n  B:0.{{b}}\n  \\overline{B}:0.{{eval:10-b}}\n\\overline{A}:1-x\n  B:0.{{k}}\n'
                  '  \\overline{B}:0.{{eval:10-k}}\n```\n\nOn sait de plus que $P(B)=' + PB + '$. ' + FORME + '\n\n$x=?$', ABK,
                  [case('{{eval:a/10}}', [
                      err('{{eval:(a*b+(10-a)*k)/(10*b)}}', 'Un chemin oublié',
                          'Tu as oublié le chemin qui passe par le contraire de A.'),
                      err('{{eval:a*(b-k)/100}}', 'Division oubliée',
                          'Il reste à diviser par le coefficient de x dans ton équation.'),
                      err('{{eval:(10-a)/10}}', 'Contraire', 'C\'est la probabilité du contraire de A.')])],
                  ['D\'après la formule des probabilités totales, $P(B)={{eval:b/10;d}}\\,x+{{eval:k/10;d}}\\,(1-x)$.',
                   '$' + PB + '={{eval:k/10;d}}+({{eval:b/10;d}}-{{eval:k/10;d}})\\,x$, donc '
                   '$x=\\dfrac{ ' + PB + '-{{eval:k/10;d}} }{ {{eval:b/10;d}}-{{eval:k/10;d}} }={{eval:a/10;d}}$.'],
                  H8, ['a != 5', 'b != k', '(a*b+(10-a)*k)*b != 100*a', '(a*b+(10-a)*k) != b*(10-a)',
                       'a*(b-k) != 10*(10-a)', '10*(a*b+(10-a)*k) != a*b*(b-k)'])],
       [{'a': 4, 'b': 7, 'k': 2}], level=3, delay=150)

ecrire('O8b-inconnue-au-second-niveau', 'Probabilité manquante dans un arbre : cas 2',
       'Une probabilité du second niveau est inconnue.', TOTALES, '1SPE-340',
       [variation(INTRO + '```probtree\nA:0.{{a}}\n  B:0.{{b}}\n  \\overline{B}:0.{{eval:10-b}}\n\\overline{A}:0.{{eval:10-a}}\n'
                  '  B:x\n  \\overline{B}:1-x\n```\n\nOn sait de plus que $P(B)=' + PB + '$. ' + FORME + '\n\n$x=?$', ABK,
                  [case('{{eval:k/10}}', [
                      err('{{eval:(10-a)*k/100}}', 'Division oubliée',
                          'C\'est la probabilité du chemin entier : il reste à diviser par celle de la première branche.'),
                      err('{{eval:(10-k)/10}}', 'Contraire', 'C\'est la probabilité de l\'autre branche, celle du contraire de B.'),
                      err('{{eval:(a*b+(10-a)*k)/(10*(10-a))}}', 'Un chemin oublié',
                          'Une partie de la probabilité de B vient du chemin qui passe par A.')])],
                  ['D\'après la formule des probabilités totales, '
                   '$' + PB + '=0.{{a}}\\times0.{{b}}+0.{{eval:10-a}}\\,x={{eval:a*b/100;d}}+0.{{eval:10-a}}\\,x$.',
                   'Donc $x=\\dfrac{ ' + PB + '-{{eval:a*b/100;d}} }{ 0.{{eval:10-a}} }={{eval:k/10;d}}$.'],
                  H8, ['a != 5', 'k != 5', 'b != k', '(10-a)*k != 10*(10-k)', '(10-a)*(10-a)*k != 10*(a*b+(10-a)*k)',
                       'a*b+(10-a)*k != (10-k)*(10-a)'])],
       [{'a': 4, 'b': 7, 'k': 2}], level=3, delay=150)

# --- Objectif 9 : inverser le conditionnement ---------------------------------------------------
RECOPIE = 'C\'est une probabilité lue sur l\'arbre : sa condition est au premier niveau, on demande l\'inverse.'
DIVISER = 'C\'est la probabilité d\'un chemin : il reste à la diviser par la probabilité de la condition.'
DENOM = 'C\'est la probabilité de la condition : elle va au dénominateur.'


def inverse(nom, cas, description, cond, b, c, autre_b, valeurs):
    """b, c : probabilités (en dixièmes) de la condition sur chaque branche."""
    num, den = 'a*%s' % b, '(a*%s+(10-a)*%s)' % (b, c)
    erreurs = [err('{{eval:%s/10}}' % b, 'Conditionnelle recopiée', RECOPIE),
               err('{{eval:%s/100}}' % num, 'Division oubliée', DIVISER),
               err('{{eval:%s/100}}' % den, 'Probabilité de la condition', DENOM)]
    if autre_b:
        erreurs.append(err('{{eval:a*b/(a*b+(10-a)*c)}}', 'Mauvaise condition',
                           'Tu as pris B comme condition : ici, c\'est le contraire de B.'))
    ecrire(nom, 'Remonter un arbre : cas %d' % cas, description, TOTALES, '1SPE-340',
           [variation(INTRO + ARBRE2 + '\n\n' + FORME + '\n\n$P_{%s}(A)=?$' % cond, ABC,
                      [case('{{eval:%s/%s}}' % (num, den), erreurs)],
                      ['Par définition, $P_{%s}(A)=\\dfrac{P(A\\cap %s)}{P(%s)}$.' % (cond, cond, cond),
                       '$P(A\\cap %s)=0.{{a}}\\times{{eval:%s/10;d}}={{eval:%s/100;d}}$ et, par les probabilités totales, '
                       '$P(%s)={{eval:%s/100;d}}+0.{{eval:10-a}}\\times{{eval:%s/10;d}}={{eval:%s/100;d}}$.'
                       % (cond, b, num, cond, num, c, den),
                       '$P_{%s}(A)=\\dfrac{ {{eval:%s/100;d}} }{ {{eval:%s/100;d}} }={{eval:%s/%s}}$.'
                       % (cond, num, den, num, den)],
                      'Quel évènement sert de condition ? Calcule d\'abord sa probabilité.', ['b != c'])],
           [valeurs], level=3, delay=150)


inverse('O9a-remonter-l-arbre-1', 1, 'On demande P_B(A).', 'B', 'b', 'c', False, {'a': 3, 'b': 4, 'c': 6})
inverse('O9b-remonter-l-arbre-2', 2, 'La condition est le contraire de B.', '\\overline{B}', '(10-b)', '(10-c)', True,
        {'a': 3, 'b': 4, 'c': 6})
