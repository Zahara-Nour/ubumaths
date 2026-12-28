"""Écrit les modèles neufs des objectifs 1 à 4 (« Probabilités conditionnelles ») de « Quantifier le hasard », 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

- Titres « cas 1 », « cas 2 »… : le titre ne dit pas la réponse, le cas est dans la description.
- Objectif 1 : mêmes situations et mêmes quatre choix dans les trois modèles « me tester ».
- Ces notions sont au programme de Seconde (aucun point 1SPE) : classes 2 et 1_SPE, point de Seconde.

Usage : python3 docs/wip/questions/objectifs-hasard-conditionnelles.py scripts/questions/1spe-objectifs-hasard-conditionnelles
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, var, variation

COND = 'Probabilités > Probabilités conditionnelles'
TABLEAU = COND + ' > tableaux croisés'
DEUX = ('2', '1_SPE')
ecrire = dossier(sys.argv[1])

# --- Objectif 1 : quelle probabilité décrit la phrase -----------------------------------------
# (univers, première lettre, sens, seconde lettre, sens, les trois phrases, groupe A, groupe B)
SITUATIONS = [
    ('On choisit au hasard un élève d\'un lycée. On note $D$ l\'évènement « l\'élève est demi-pensionnaire » et $B$ '
     'l\'évènement « l\'élève vient en bus ».', 'D', 'B',
     ['%s des demi-pensionnaires viennent en bus.', 'Parmi les élèves qui viennent en bus, %s sont demi-pensionnaires.',
      '%s des élèves sont demi-pensionnaires et viennent en bus.'],
     'les demi-pensionnaires', 'les élèves qui viennent en bus', 'tous les élèves'),
    ('Un site de vente choisit au hasard une de ses commandes. On note $L$ l\'évènement « la commande est livrée en '
     'retard » et $R$ l\'évènement « la commande est remboursée ».', 'L', 'R',
     ['Parmi les commandes livrées en retard, %s sont remboursées.',
      '%s des commandes remboursées ont été livrées en retard.',
      '%s des commandes sont livrées en retard et remboursées.'],
     'les commandes livrées en retard', 'les commandes remboursées', 'toutes les commandes'),
]
M1 = ['Cette probabilité ne parle que du premier évènement : la phrase parle des deux.',
      'Le pourcentage est pris dans un seul groupe, pas dans l\'ensemble : ce n\'est pas la probabilité du « et ».',
      'Le pourcentage n\'est pas pris dans le groupe du premier évènement.',
      'Le pourcentage n\'est pas pris dans le groupe du second évènement.']


def phrase(nom, cas, description, bon):
    """bon : indice du bon choix (1 : A et B ; 2 : B sachant A ; 3 : A sachant B)."""
    vs = []
    for univers, a, b, phrases, ga, gb, tous in SITUATIONS:
        choix = ['$P(%s)$' % a, '$P(%s\\cap %s)$' % (a, b), '$P_%s(%s)$' % (a, b), '$P_%s(%s)$' % (b, a)]
        texte = phrases[{2: 0, 3: 1, 1: 2}[bon]] % '${{x}}\\,\\%$'
        groupe = {2: ga, 3: gb, 1: tous}[bon]
        fin = ('les deux évènements sont réalisés à la fois : c\'est %s.' % choix[1] if bon == 1
               else 'on sait donc que $%s$ est réalisé : c\'est %s.' % (a if bon == 2 else b, choix[bon]))
        vs.append(variation(
            '%s\n\n%s Le nombre ${{eval:x/100;d}}$ est :\n\n```choix\n%s```'
            % (univers, texte, ''.join('- %s\n' % c for c in choix)),
            [var('x', '11..39')],
            [case(bon, [err(i, 'Choix : ' + ['A', 'A et B', 'B sachant A', 'A sachant B'][i], M1[i])
                        for i in range(4) if i != bon])],
            ['Le pourcentage est pris parmi %s, et %s' % (groupe, fin)],
            'Cherche dans quel groupe le pourcentage est pris : tout le monde, ou une partie seulement ?'))
    ecrire(nom, 'Quelle probabilité décrit la phrase : cas %d' % cas, description, COND, '2-395', vs,
           [{'x': 35}, {'x': 24}], delay=45, grades=DEUX)


phrase('O1a-phrase-1', 1, 'La phrase donne B sachant A.', 2)
phrase('O1b-phrase-2', 2, 'La phrase donne A sachant B.', 3)
phrase('O1c-phrase-3', 3, 'La phrase donne A et B.', 1)

# --- Objectif 2 : tableau croisé ----------------------------------------------------------------
ecrire('O2a-tableau-sachant-la-ligne', 'Tableau croisé : probabilité de B sachant A',
       'Tableau avec totaux, on conditionne par la ligne.', TABLEAU, '2-396',
       [variation(
           'Dans une entreprise, on note $A$ l\'évènement « le salarié vient au travail en transports en commun » et $B$ '
           'l\'évènement « le salarié habite en ville ». Le tableau donne les effectifs.\n\n'
           '|  | $B$ | $\\overline{B}$ | Total |\n|---|---|---|---|\n'
           '| $A$ | ${{a}}$ | ${{b}}$ | ${{eval:a+b}}$ |\n'
           '| $\\overline{A}$ | ${{c}}$ | ${{d}}$ | ${{eval:c+d}}$ |\n'
           '| Total | ${{eval:a+c}}$ | ${{eval:b+d}}$ | ${{eval:a+b+c+d}}$ |\n\n'
           'On choisit un salarié au hasard. ' + FORME + '\n\n$P_A(B)=?$',
           [var(n, '4..60') for n in 'abcd'],
           [case('{{eval:a/(a+b)}}', [
               err('{{eval:a/(a+c)}}', 'A sachant B',
                   'Tu as divisé par le total de la colonne de B : sachant A, on ne garde que la ligne de A.'),
               err('{{eval:a/(a+b+c+d)}}', 'Division par l\'effectif total',
                   'Tu as divisé par l\'effectif total : sachant A, on ne garde que la ligne de A.'),
               err('{{eval:(a+c)/(a+b+c+d)}}', 'P(B) sans condition',
                   'Tu as calculé la probabilité de B sur tout l\'effectif : sachant A, on ne garde que la ligne de A.')])],
           ['Sachant $A$, on ne regarde que la ligne $A$ : ${{eval:a+b}}$ salariés viennent en transports en commun, dont '
            '${{a}}$ habitent en ville.',
            '$P_A(B)=\\dfrac{ {{a}} }{ {{eval:a+b}} }={{eval:a/(a+b)}}$.'],
           'Sachant $A$, quelle partie du tableau regardes-tu ?', ['gcd(a,a+b) > 1', 'b != c'])],
       [{'a': 12, 'b': 24, 'c': 18, 'd': 46}], level=3, grades=DEUX)

CINEMA = ('Un cinéma interroge des spectateurs. Le tableau donne les effectifs.\n\n'
          '|  | Séance du soir | Autre séance |\n|---|---|---|\n'
          '| Abonné | ${{a}}$ | ${{b}}$ |\n| Non abonné | ${{c}}$ | ${{d}}$ |\n\n'
          'On choisit un spectateur au hasard **parmi ')


def parmi(groupe, demande, autre, gardes, juste):
    return variation(
        CINEMA + '%s**. %s\n\nLa probabilité %s est $?$.' % (groupe, FORME, demande),
        [var(n, '4..60') for n in 'abcd'],
        [case('{{eval:a/(a+%s)}}' % juste, [
            err('{{eval:a/(a+%s)}}' % autre, 'Condition inversée',
                'Tu as divisé par l\'effectif de l\'autre groupe : on choisit seulement dans le groupe écrit après « parmi ».'),
            err('{{eval:a/(a+b+c+d)}}', 'Division par l\'effectif total',
                'Tu as divisé par l\'effectif total : on choisit seulement dans le groupe écrit après « parmi ».'),
            err('{{eval:a/%s}}' % juste, 'Division par l\'autre case',
                'Le total du groupe comprend aussi les spectateurs que tu comptes au numérateur.')])],
        ['On choisit parmi %s : ils sont ${{a}}+{{%s}}={{eval:a+%s}}$. %s' % (groupe, juste, juste, gardes),
         'La probabilité est $\\dfrac{ {{a}} }{ {{eval:a+%s}} }={{eval:a/(a+%s)}}$.' % (juste, juste)],
        'Commence par calculer l\'effectif du groupe dans lequel on choisit.', ['gcd(a,a+%s) > 1' % juste, 'b != c'])


ecrire('O2b-tableau-parmi-sans-totaux', 'Tableau croisé sans totaux : parmi les…',
       '« Parmi les… », le total du groupe est à calculer.', TABLEAU, '2-396',
       [parmi('ceux venus à une séance du soir', 'qu\'il soit abonné', 'b', 'Parmi eux, ${{a}}$ sont abonnés.', 'c'),
        parmi('les abonnés', 'qu\'il soit venu à une séance du soir', 'c',
              'Parmi eux, ${{a}}$ sont venus à une séance du soir.', 'b')],
       [{'a': 12, 'b': 24, 'c': 18, 'd': 46}, {'a': 15, 'b': 10, 'c': 21, 'd': 34}], level=3, grades=DEUX)

# --- Objectif 3 : P(A et B) ---------------------------------------------------------------------
H3 = 'Pars de la définition $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$ et isole $P(A\\cap B)$.'
SOMME = 'Tu as additionné : la probabilité d\'un « et » s\'obtient ici par un produit.'
DIVISE = 'Tu as divisé : on obtient la probabilité du « et » en multipliant par la probabilité de A.'
DEF = 'Par définition, $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$, donc $P(A\\cap B)=P(A)\\times P_A(B)$.'
AB = 'On considère deux évènements $A$ et $B$ tels que '
FRACTIONS = [var('d', '2..9'), var('n', '1..8'), var('s', '2..9'), var('r', '1..8')]
IRR = ['n < d', 'gcd(n,d) = 1', 'r < s', 'gcd(r,s) = 1']

ecrire('O3a-intersection-decimaux-fractions', 'Calculer P(A et B) avec P(A) et P(B sachant A)',
       'Décimaux, puis fractions.', COND, '2-390',
       [variation(AB + '$P(A)={{eval:a/10;d}}$ et $P_A(B)={{eval:b/10;d}}$. ' + FORME + '\n\n$P(A\\cap B)=?$',
                  [var('a', '2..9'), var('b', '1..9')],
                  [case('{{eval:a*b/100}}', [
                      err('{{eval:(a+b)/10}}', 'Somme au lieu du produit', SOMME),
                      err('{{eval:b/10}}', 'Probabilité conditionnelle recopiée',
                          'C\'est la probabilité de B quand A est réalisé, pas celle de « A et B ».'),
                      err('{{eval:b/a}}', 'Division au lieu du produit', DIVISE)])],
                  [DEF, '$P(A\\cap B)={{eval:a/10;d}}\\times{{eval:b/10;d}}={{eval:a*b/100;d}}$.'], H3, ['a != b']),
        variation(AB + '$P(A)=\\dfrac{ {{n}} }{ {{d}} }$ et $P_A(B)=\\dfrac{ {{r}} }{ {{s}} }$. ' + FORME
                  + '\n\n$P(A\\cap B)=?$', FRACTIONS,
                  [case('{{eval:n*r/(d*s)}}', [
                      err('{{eval:n/d+r/s}}', 'Somme au lieu du produit', SOMME),
                      err('{{eval:n*r/(d+s)}}', 'Dénominateurs additionnés',
                          'Pour multiplier deux fractions, on multiplie aussi les dénominateurs entre eux.'),
                      err('{{eval:r*d/(s*n)}}', 'Division au lieu du produit', DIVISE)])],
                  [DEF, '$P(A\\cap B)=\\dfrac{ {{n}} }{ {{d}} }\\times\\dfrac{ {{r}} }{ {{s}} }={{eval:n*r/(d*s)}}$.'],
                  H3, IRR + ['d*s != d+s', 'gcd(n*r,d*s) > 1'])],
       [{'a': 3, 'b': 4}, {'d': 3, 'n': 2, 's': 4, 'r': 3}], grades=DEUX)


def produit(sachant, autre, num, facteur):
    """P(A), P(B) et P_sachant(autre) = k/10 donnés ; le bon facteur est la probabilité de `sachant`."""
    faux = 'b' if num == 'a' else 'a'
    return variation(
        AB + '$P(A)={{eval:a/10;d}}$, $P(B)={{eval:b/10;d}}$ et $P_%s(%s)={{eval:k/10;d}}$. %s\n\n$P(A\\cap B)=?$'
        % (sachant, autre, FORME),
        [var('a', '2..8'), var('b', '2..8'), var('k', '1..9')],
        [case('{{eval:%s*k/100}}' % num, [
            err('{{eval:%s*k/100}}' % faux, 'Mauvais facteur',
                'Multiplie par la probabilité de l\'évènement qui est la condition : c\'est %s.' % sachant),
            err('{{eval:a*b/100}}', 'P(A) × P(B)',
                'Ce produit ne convient que pour deux évènements indépendants, et rien ne dit qu\'ils le sont.'),
            err('{{eval:k/10}}', 'Probabilité conditionnelle recopiée',
                'C\'est une probabilité conditionnelle, pas celle de « A et B ».')])],
        ['La condition est $%s$ : $P(A\\cap B)=P(%s)\\times P_%s(%s)$.' % (sachant, sachant, sachant, autre),
         '$P(A\\cap B)={{eval:%s/10;d}}\\times{{eval:k/10;d}}={{eval:%s*k/100;d}}$.' % (num, num)],
        'Repère l\'évènement qui sert de condition dans la probabilité conditionnelle donnée.',
        # P(A et B) ne dépasse ni P(A) ni P(B), et P(A ou B) ne dépasse pas 1.
        ['a != b', 'k != a', 'k != b', '%s*k < 10*%s' % (num, faux), '10*a+10*b-%s*k <= 100' % num])


ecrire('O3b-intersection-choisir-le-produit', 'Calculer P(A et B) : bien choisir le produit',
       'P(A), P(B) et une probabilité conditionnelle sont données.', COND, '2-390',
       [produit('A', 'B', 'a', 'P(A)'), produit('B', 'A', 'b', 'P(B)')],
       [{'a': 4, 'b': 5, 'k': 3}, {'a': 6, 'b': 3, 'k': 7}], level=2, grades=DEUX)

ecrire('O3c-intersection-pourcentages', 'Probabilité d\'un « et » : énoncé en pourcentages',
       'Un pourcentage d\'un pourcentage, sans notation donnée.', COND, '2-390',
       [variation(
           '${{x}}\\,\\%$ des adhérents d\'une salle de sport suivent un cours collectif. Parmi eux, ${{y}}\\,\\%$ '
           'viennent le week-end.\n\nOn choisit un adhérent au hasard. ' + FORME
           + '\n\nLa probabilité qu\'il suive un cours collectif et vienne le week-end est $?$.',
           [var('x', '20..60'), var('y', '15..45')],
           [case('{{eval:x*y/10000}}', [
               err('{{eval:y/100}}', 'Pourcentage recopié',
                   'Ce pourcentage est pris parmi ceux qui suivent un cours collectif, pas parmi tous les adhérents.'),
               err('{{eval:x*(100-y)/10000}}', 'Évènement contraire',
                   'Tu as calculé la probabilité qu\'il suive un cours collectif sans venir le week-end.'),
               err('{{eval:(x+y)/100}}', 'Somme au lieu du produit', SOMME)])],
           ['On note $C$ « il suit un cours collectif » et $W$ « il vient le week-end ». L\'énoncé donne '
            '$P(C)={{eval:x/100;d}}$ et $P_C(W)={{eval:y/100;d}}$.',
            '$P(C\\cap W)=P(C)\\times P_C(W)={{eval:x/100;d}}\\times{{eval:y/100;d}}={{eval:x*y/10000;d}}$.'],
           'Dans quel groupe le second pourcentage est-il pris ?', ['x != y', 'mod(x*y,10) = 0'])],
       [{'x': 40, 'y': 35}], level=2, grades=DEUX)

# --- Objectif 4 : P_A(B) ------------------------------------------------------------------------
H4 = 'Écris la définition de $P_A(B)$ : quel nombre va au dénominateur ?'
DEF4 = 'Par définition, $P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}$.'
MULTI = 'Tu as multiplié : pour une probabilité conditionnelle, on divise par la probabilité de la condition.'
ENVERS = 'Ton quotient est à l\'envers : la probabilité du « et » va au numérateur.'
RESTE = 'C\'est la probabilité du « et » : il reste à diviser par la probabilité de la condition.'

ecrire('O4a-conditionnelle-decimaux-fractions', 'Calculer P(B sachant A) avec P(A) et P(A et B)',
       'Décimaux, puis fractions.', COND, '2-390',
       [variation(AB + '$P(A)={{eval:a/10;d}}$ et $P(A\\cap B)={{eval:a*b/100;d}}$. ' + FORME + '\n\n$P_A(B)=?$',
                  [var('a', '2..9'), var('b', '1..9')],
                  [case('{{eval:b/10}}', [err('{{eval:a*a*b/1000}}', 'Produit au lieu du quotient', MULTI),
                                         err('{{eval:10/b}}', 'Quotient à l\'envers', ENVERS),
                                         err('{{eval:a*b/100}}', 'P(A et B) recopiée', RESTE)])],
                  [DEF4, '$P_A(B)=\\dfrac{ {{eval:a*b/100;d}} }{ {{eval:a/10;d}} }={{eval:b/10;d}}$.'], H4),
        variation(AB + '$P(A)=\\dfrac{ {{n}} }{ {{d}} }$ et $P(A\\cap B)={{eval:n*r/(d*s)}}$. ' + FORME
                  + '\n\n$P_A(B)=?$', FRACTIONS,
                  [case('{{eval:r/s}}', [err('{{eval:n*n*r/(d*d*s)}}', 'Produit au lieu du quotient', MULTI),
                                        err('{{eval:s/r}}', 'Quotient à l\'envers', ENVERS),
                                        err('{{eval:n*r/(d*s)}}', 'P(A et B) recopiée', RESTE)])],
                  [DEF4, 'Diviser par $\\dfrac{ {{n}} }{ {{d}} }$, c\'est multiplier par ${{eval:d/n}}$ : '
                   '$P_A(B)={{eval:n*r/(d*s)}}\\times{{eval:d/n}}={{eval:r/s}}$.'], H4, IRR)],
       [{'a': 4, 'b': 6}, {'d': 3, 'n': 2, 's': 5, 'r': 3}], grades=DEUX)


def quotient(sachant, autre, den, faux):
    return variation(
        AB + '$P(A)={{eval:a/100;d}}$, $P(B)={{eval:b/100;d}}$ et $P(A\\cap B)={{eval:c/100;d}}$. %s\n\n$P_%s(%s)=?$'
        % (FORME, sachant, autre),
        [var('a', '20..80'), var('b', '20..80'), var('c', '6..40')],
        [case('{{eval:c/%s}}' % den, [
            err('{{eval:c/%s}}' % faux, 'Mauvais dénominateur',
                'Divise par la probabilité de la condition : ici, on sait que %s est réalisé.' % sachant),
            err('{{eval:c*%s/10000}}' % den, 'Produit au lieu du quotient', MULTI),
            err('{{eval:%s/c}}' % den, 'Quotient à l\'envers', ENVERS)])],
        ['La condition est $%s$ : $P_%s(%s)=\\dfrac{P(A\\cap B)}{P(%s)}$.' % (sachant, sachant, autre, sachant),
         '$P_%s(%s)=\\dfrac{ {{eval:c/100;d}} }{ {{eval:%s/100;d}} }={{eval:c/%s}}$.' % (sachant, autre, den, den)],
        'Quel évènement sert de condition ? C\'est sa probabilité qui va au dénominateur.',
        ['a != b', 'c < a', 'c < b', 'a+b-c <= 100', 'gcd(c,%s) > 4' % den])


ecrire('O4b-conditionnelle-choisir-le-quotient', 'Probabilité conditionnelle : bien choisir le quotient',
       'P(A), P(B) et P(A et B) sont données.', COND, '2-390',
       [quotient('A', 'B', 'a', 'b'), quotient('B', 'A', 'b', 'a')],
       [{'a': 40, 'b': 50, 'c': 30}, {'a': 60, 'b': 45, 'c': 18}], level=2, grades=DEUX)

ecrire('O4c-conditionnelle-pourcentages', 'Probabilité conditionnelle : énoncé en pourcentages',
       'Pourcentages de A et de « A et B », on demande « parmi ».', COND, '2-390',
       [variation(
           '${{x}}\\,\\%$ des clients d\'une boulangerie achètent du pain et ${{y}}\\,\\%$ des clients achètent à la fois '
           'du pain et une pâtisserie.\n\nOn choisit un client au hasard parmi ceux qui achètent du pain. ' + FORME
           + '\n\nLa probabilité qu\'il achète une pâtisserie est $?$.',
           [var('x', '40..90'), var('y', '10..60')],
           [case('{{eval:y/x}}', [
               err('{{eval:y/100}}', 'P(A et B) recopiée',
                   'Ce pourcentage est pris parmi tous les clients, pas parmi ceux qui achètent du pain.'),
               err('{{eval:x*y/10000}}', 'Produit au lieu du quotient', MULTI),
               err('{{eval:x/y}}', 'Quotient à l\'envers', ENVERS)])],
           ['On note $A$ « il achète du pain » et $B$ « il achète une pâtisserie ». L\'énoncé donne '
            '$P(A)={{eval:x/100;d}}$ et $P(A\\cap B)={{eval:y/100;d}}$.',
            '$P_A(B)=\\dfrac{P(A\\cap B)}{P(A)}=\\dfrac{ {{eval:y/100;d}} }{ {{eval:x/100;d}} }={{eval:y/x}}$.'],
           'Les deux pourcentages sont-ils pris dans le groupe où l\'on choisit ?', ['y < x', 'gcd(x,y) > 4'])],
       [{'x': 60, 'y': 24}], level=2, grades=DEUX)
