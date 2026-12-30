"""Écrit les 12 modèles neufs du groupe « Calculer une probabilité » (objectifs 1 à 5), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-probabilites/g1.py scripts/questions/2de-objectifs-probabilites-calculer
"""
import sys

from commun import DECIMAL, FORME, case, distinctes, dossier, err, qcm, tableau, var, variation

modele = dossier(sys.argv[1])
SIMPLE = 'Probabilités > Expériences aléatoires > probabilité simple'
EVENEMENTS = 'Probabilités > Expériences aléatoires > événements'
EQUI = 'Probabilités > Expériences aléatoires > équiprobabilité'

# --- Objectif 1 : un nombre peut-il être une probabilité ? -----------------------------------------------------------
H1 = 'Entre quels nombres une probabilité est-elle toujours comprise ?'
NEGATIF = 'Une probabilité n\'est jamais négative.'
GRAND = 'Ce nombre est plus grand que 1 : une probabilité ne dépasse jamais 1.'
CENT = 'Ce pourcentage dépasse 100 % : une probabilité ne dépasse jamais 1.'
modele('O1a-choisir-le-nombre', 'Dire si un nombre peut être une probabilité : cas 1', 'Choisir parmi quatre nombres.', SIMPLE, '2-497',
       [qcm('Un seul de ces nombres peut être la probabilité d\'un évènement. Lequel ?', ['$0{,}{{a}}$', '$-0{,}{{b}}$', '$1{,}{{c}}$', '${{p}}\\,\\%$'], 0, {1: NEGATIF, 2: GRAND, 3: CENT},
            ['Une probabilité est comprise entre $0$ et $1$.', 'Seul $0{,}{{a}}$ convient : $-0{,}{{b}}$ est négatif, $1{,}{{c}}$ et ${{p}}\\,\\%$ dépassent $1$.'], H1,
            [var('a', '11..98'), var('b', '11..98'), var('c', '1..9'), var('p', '105..250')], melanger=True),
        qcm('Un seul de ces nombres ne peut pas être la probabilité d\'un évènement. Lequel ?', ['$\\dfrac{ {{n}} }{ {{d}} }$', '$1$', '$0$', '${{p}}\\,\\%$'], 0,
            {1: 'La probabilité d\'un évènement certain est égale à 1.', 2: 'La probabilité d\'un évènement impossible est égale à 0.', 3: 'Ce pourcentage est compris entre 0 % et 100 % : il convient.'},
            ['Une probabilité est comprise entre $0$ et $1$, et peut être égale à $0$ ou à $1$.', 'Le numérateur ${{n}}$ est plus grand que le dénominateur ${{d}}$ : la fraction dépasse $1$, elle ne convient pas.'], H1,
            [var('d', '3..12'), var('k', '1..5'), var('n', 'eval:d+k'), var('p', '3..97')], ['gcd(n,d) = 1'], melanger=True),
        qcm('Un seul de ces nombres peut être la probabilité d\'un évènement. Lequel ?', ['$\\dfrac{ {{n}} }{ {{d}} }$', '$\\dfrac{ {{d}} }{ {{n}} }$', '$-\\dfrac{ {{n}} }{ {{d}} }$', '${{n}}$'], 0,
            {1: 'Le numérateur est plus grand que le dénominateur : cette fraction dépasse 1.', 2: NEGATIF, 3: GRAND},
            ['Une probabilité est comprise entre $0$ et $1$.', 'Seule la fraction $\\dfrac{ {{n}} }{ {{d}} }$ convient : elle est positive, et son numérateur est plus petit que son dénominateur.'], H1,
            [var('n', '2..9'), var('k', '1..6'), var('d', 'eval:n+k')], ['gcd(n,d) = 1'], melanger=True)],
       [{'a': 35, 'b': 42, 'c': 2, 'p': 130}, {'d': 5, 'k': 3, 'p': 45}, {'n': 3, 'k': 4}], delay=30)

POSSIBLE = ['possible', 'impossible, car une probabilité n\'est jamais négative', 'impossible, car une probabilité ne dépasse jamais $1$']
PAS_NEG = 'Ce résultat n\'est pas négatif.'
TROP = 'Compare ce résultat à 1 : il est plus grand.'
PAS_TROP = 'Ce résultat ne dépasse pas 1.'
H1B = 'Compare le résultat à $0$, puis à $1$.'


def resultat(texte, juste, erreurs, etape, variables=(), conditions=()):
    return qcm(texte + ' Ce résultat est…', POSSIBLE, juste, erreurs, ['Une probabilité est comprise entre $0$ et $1$.', etape], H1B, variables, conditions)


modele('O1b-resultat-possible', 'Dire si un nombre peut être une probabilité : cas 2', 'Dire si le résultat d\'un calcul est possible, et pourquoi.', SIMPLE, '2-497',
       [resultat('Un sac contient des boules rouges et des boules vertes. Pour la probabilité de tirer une boule rouge, un élève trouve $\\dfrac{ {{n}} }{ {{d}} }$.', 2, {0: TROP, 1: PAS_NEG},
                 '${{n}}$ est plus grand que ${{d}}$ : la fraction dépasse $1$. L\'élève a sans doute divisé les rouges par les vertes, au lieu du total.', [var('d', '3..11'), var('k', '1..6'), var('n', 'eval:d+k')], ['gcd(n,d) = 1']),
        resultat('Pour la probabilité qu\'il pleuve demain, un élève trouve $-0{,}{{a}}$.', 1, {0: 'Ce résultat est négatif.', 2: PAS_TROP}, '$-0{,}{{a}}$ est négatif : il y a une erreur de calcul.', [var('a', '11..95')]),
        resultat('On lance un dé à six faces, numérotées de $1$ à $6$. Pour la probabilité d\'obtenir un nombre plus petit que ${{m}}$, un élève trouve $1$.', 0,
                 {1: PAS_NEG, 2: 'Une probabilité peut être égale à 1 : c\'est celle d\'un évènement certain.'}, 'Toutes les faces donnent un nombre plus petit que ${{m}}$ : l\'évènement est certain, sa probabilité est $1$.', [var('m', '7..10')]),
        resultat('Pour la probabilité de gagner à une loterie, un élève trouve ${{p}}\\,\\%$.', 2, {0: TROP, 1: PAS_NEG}, '${{p}}\\,\\%={{eval:p/100;d}}$ : ce nombre dépasse $1$.', [var('p', '101..180')]),
        resultat('On tire un billet au hasard parmi les ${{N}}$ billets d\'une tombola. Pour la probabilité de tirer le seul billet du gros lot, un élève trouve $\\dfrac{1}{ {{N}} }$.', 0, {1: PAS_NEG, 2: PAS_TROP},
                 '$\\dfrac{1}{ {{N}} }$ est très petit, mais compris entre $0$ et $1$.', [var('N', '200|400|500|800')])],
       [{'d': 5, 'k': 3}, {'a': 25}, {'m': 8}, {'p': 120}, {'N': 500}], delay=45)

# --- Objectif 2 : issues qui ont la même chance ------------------------------------------------------------------------
H2 = 'Compte les issues qui conviennent, puis toutes les issues possibles.'
EFFECTIF = 'Tu as donné le nombre d\'issues qui conviennent : divise-le par le nombre total d\'issues.'
modele('O2a-propriete-du-numero', 'Calculer une probabilité quand les issues ont la même chance : cas 1', 'L\'évènement est décrit par une propriété du numéro.', EQUI, '2-500',
       [variation('Une urne contient ${{n}}$ boules numérotées de $1$ à ${{n}}$. On tire une boule au hasard. ' + FORME + '\n\nLa probabilité que son numéro soit un multiple de ${{k}}$ est $?$.',
                  [var('n', '14..40'), var('k', '3..7'), var('m', 'eval:floor(n/k)')],
                  [case('{{eval:m/n}}', [err('{{m}}', 'Effectif donné', EFFECTIF), err('{{eval:1/n}}', 'Une seule boule', 'C\'est la probabilité de tirer une boule précise : compte tous les multiples.'),
                                         err('{{eval:k/n}}', 'Le nombre au lieu de ses multiples', 'Compte les multiples de ce nombre : le nombre lui-même ne dit pas combien il y en a.')])],
                  ['Les multiples de ${{k}}$ jusqu\'à ${{n}}$ vont de ${{k}}$ à ${{eval:m*k}}$ : il y en a ${{m}}$.', 'La probabilité est $\\dfrac{ {{m}} }{ {{n}} }$.'], H2, ['m != k', 'gcd(m,n) = 1']),
        variation('On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. ' + FORME + '\n\nLa probabilité d\'obtenir un nombre strictement supérieur à ${{m}}$ est $?$.',
                  [var('n', '8|10|12|20'), var('m', '3..15')],
                  [case('{{eval:(n-m)/n}}', [err('{{eval:(n-m+1)/n}}', 'Borne comptée', 'Tu as compté la borne : « strictement supérieur » ne la prend pas.'), err('{{eval:m/n}}', 'Évènement contraire', 'Tu as compté les nombres qui ne conviennent pas.'), err('{{eval:n-m}}', 'Effectif donné', EFFECTIF)])],
                  ['Les nombres qui conviennent vont de ${{eval:m+1}}$ à ${{n}}$ : il y en a ${{n}}-{{m}}={{eval:n-m}}$.', 'La probabilité est $\\dfrac{ {{eval:n-m}} }{ {{n}} }={{eval:(n-m)/n}}$.'], H2, ['m < n-2', '2*m != n', '2*m != n+1', 'gcd(m,n) > 1']),
        variation('Une urne contient ${{n}}$ boules numérotées de $1$ à ${{n}}$. On tire une boule au hasard. ' + FORME + '\n\nLa probabilité que son numéro soit un diviseur de ${{n}}$ est $?$.', [var('n', '12|18|20|28|32')],
                  [case('{{eval:6/n}}', [err('{{eval:4/n}}', '1 et n oubliés', 'Tu as oublié deux diviseurs : 1 et le nombre lui-même.'), err('{{eval:5/n}}', 'Un diviseur oublié', 'Il te manque un diviseur : cherche-les deux par deux.'), err('6', 'Effectif donné', EFFECTIF)])],
                  ['${{n}}$ a six diviseurs : {{if:n==12|$1$, $2$, $3$, $4$, $6$ et $12$|{{if:n==18|$1$, $2$, $3$, $6$, $9$ et $18$|{{if:n==20|$1$, $2$, $4$, $5$, $10$ et $20$|{{if:n==28|$1$, $2$, $4$, $7$, $14$ et $28$|$1$, $2$, $4$, $8$, $16$ et $32$}}}}}}}}.', 'La probabilité est $\\dfrac{6}{ {{n}} }={{eval:6/n}}$.'], H2)],
       [{'n': 20, 'k': 6}, {'n': 12, 'm': 8}, {'n': 20}], delay=60)

AUTRES = 'Tu as divisé par le nombre des autres issues : divise par le nombre total d\'issues.'
modele('O2b-effectifs', 'Calculer une probabilité quand les issues ont la même chance : cas 2', 'Des effectifs sont donnés, le total est à calculer.', EQUI, '2-500',
       [variation('Un sac contient ${{r}}$ jetons rouges, ${{v}}$ jetons verts et ${{b}}$ jetons bleus. On tire un jeton au hasard. ' + FORME + '\n\nLa probabilité de tirer un jeton rouge est $?$.', [var(n, '3..12') for n in 'rvb'],
                  [case('{{eval:r/(r+v+b)}}', [err('{{eval:r/(v+b)}}', 'Divisé par les autres', AUTRES), err('1/3', 'Une couleur sur trois', 'Les trois couleurs n\'ont pas la même chance : elles n\'ont pas le même nombre de jetons.'), err('{{r}}', 'Effectif donné', EFFECTIF)])],
                  ['Il y a ${{r}}+{{v}}+{{b}}={{eval:r+v+b}}$ jetons, dont ${{r}}$ rouges.', 'La probabilité est $\\dfrac{ {{r}} }{ {{eval:r+v+b}} }={{eval:r/(r+v+b)}}$.'], H2, ['3*r != r+v+b', '3*r != v+b', 'gcd(r,r+v+b) > 1']),
        variation('Le tableau donne le nombre d\'adhérents d\'un club selon leur activité.\n\n' + tableau(['Activité', 'Adhérents'], [['Judo', '${{a}}$'], ['Danse', '${{b}}$'], ['Escalade', '${{c}}$'], ['Natation', '${{d}}$']])
                  + '\n\nOn choisit un adhérent au hasard. ' + FORME + '\n\nLa probabilité qu\'il fasse du judo ou de la danse est $?$.', [var(n, '10..45') for n in 'abcd'],
                  [case('{{eval:(a+b)/(a+b+c+d)}}', [err('{{eval:(a+b)/(c+d)}}', 'Divisé par les autres', AUTRES), err('{{eval:a/(a+b+c+d)}}', 'Une seule activité', 'Tu as compté seulement le judo : ajoute les adhérents qui font de la danse.'), err('1/2', 'Deux activités sur quatre', 'Les quatre activités n\'ont pas le même nombre d\'adhérents : compte les personnes.')])],
                  ['Il y a ${{a}}+{{b}}+{{c}}+{{d}}={{eval:a+b+c+d}}$ adhérents, dont ${{a}}+{{b}}={{eval:a+b}}$ au judo ou à la danse.', 'La probabilité est $\\dfrac{ {{eval:a+b}} }{ {{eval:a+b+c+d}} }={{eval:(a+b)/(a+b+c+d)}}$.'], H2,
                  ['a+b != c+d', '2*(a+b) != c+d', 'b != a', '2*a != a+b+c+d', 'gcd(a+b,a+b+c+d) > 4']),
        variation('Une tombola a vendu tous ses billets : ${{g}}$ gagnent un gros lot, ${{p}}$ gagnent un petit lot, et les ${{q}}$ autres ne gagnent rien. On prend un billet au hasard. ' + FORME + '\n\nLa probabilité qu\'il soit gagnant est $?$.',
                  [var('g', '1..5'), var('p', '10..45'), var('q', '100..250')],
                  [case('{{eval:(g+p)/(g+p+q)}}', [err('{{eval:(g+p)/q}}', 'Divisé par les perdants', AUTRES), err('{{eval:p/(g+p+q)}}', 'Gros lots oubliés', 'Un billet qui gagne un gros lot est aussi gagnant.'), err('{{eval:q/(g+p+q)}}', 'Perdants comptés', 'C\'est la probabilité que le billet ne gagne rien.')])],
                  ['Il y a ${{g}}+{{p}}+{{q}}={{eval:g+p+q}}$ billets, dont ${{g}}+{{p}}={{eval:g+p}}$ gagnants.', 'La probabilité est $\\dfrac{ {{eval:g+p}} }{ {{eval:g+p+q}} }={{eval:(g+p)/(g+p+q)}}$.'], H2, ['gcd(g+p,g+p+q) > 4'])],
       [{'r': 6, 'v': 5, 'b': 4}, {'a': 20, 'b': 25, 'c': 40, 'd': 15}, {'g': 5, 'p': 25, 'q': 120}], delay=60)

DEUX_FOIS = 'Tu as compté deux fois les issues qui sont à la fois dans A et dans B.'
CARTES = 'On tire au hasard une carte parmi ${{n}}$ cartes numérotées de $1$ à ${{n}}$. On note $A$ l\'évènement « le numéro est pair » et $B$ l\'évènement « le numéro est supérieur ou égal à ${{s}}$ ». ' + FORME + '\n\n'
VC = [var('h', '5..12'), var('n', 'eval:2*h'), var('s', '4..20'), var('u', 'eval:n-s+1'), var('c', 'eval:h-floor((s-1)/2)')]
CC = ['u > 2', 'c > 1', 's > 3'] + distinctes('h+u-c', 'h+u', 'c', 'u', 'n') + ['h != u', 'h != c']
modele('O2c-ou-et', 'Calculer une probabilité quand les issues ont la même chance : cas 3', '« A ou B », « A et B » : des issues communes.', EQUI, '2-500',
       [variation(CARTES + 'La probabilité que $A$ ou $B$ se réalise est $?$.', VC,
                  [case('{{eval:(h+u-c)/n}}', [err('{{eval:(h+u)/n}}', 'Issues communes comptées deux fois', DEUX_FOIS), err('{{eval:c/n}}', 'Et au lieu de ou', 'Tu as compté les numéros qui sont dans A et dans B : ici, il suffit d\'être dans l\'un des deux.'), err('{{eval:u/n}}', 'B seulement', 'Ajoute les numéros pairs plus petits que la borne.')])],
                  ['Il y a ${{h}}$ numéros pairs et ${{u}}$ numéros supérieurs ou égaux à ${{s}}$. Parmi eux, ${{c}}$ sont dans les deux à la fois.', 'Numéros qui conviennent : ${{h}}+{{u}}-{{c}}={{eval:h+u-c}}$.', 'La probabilité est $\\dfrac{ {{eval:h+u-c}} }{ {{n}} }{{if:gcd(h+u-c,n)>1|={{eval:(h+u-c)/n}}|}}$.'],
                  '« Ou » : le numéro est dans $A$, dans $B$, ou dans les deux. Compte chaque numéro une seule fois.', CC),
        variation(CARTES + 'La probabilité que $A$ et $B$ se réalisent tous les deux est $?$.', VC,
                  [case('{{eval:c/n}}', [err('{{eval:(h+u-c)/n}}', 'Ou au lieu de et', 'Tu as compté les numéros qui sont dans A ou dans B : ici, il faut être dans les deux.'), err('{{eval:u/n}}', 'B seulement', 'Le numéro doit aussi être pair.'), err('{{eval:h/n}}', 'A seulement', 'Le numéro doit aussi atteindre la borne.')])],
                  ['On compte les numéros pairs supérieurs ou égaux à ${{s}}$ : il y en a ${{c}}$.', 'La probabilité est $\\dfrac{ {{c}} }{ {{n}} }{{if:gcd(c,n)>1|={{eval:(c)/n}}|}}$.'], '« Et » : le numéro doit être dans $A$ et dans $B$ à la fois.', CC),
        variation('Dans une classe de ${{n}}$ élèves, ${{a}}$ font du sport, ${{b}}$ font de la musique et ${{c}}$ font les deux. On choisit un élève au hasard. ' + FORME + '\n\nLa probabilité qu\'il fasse du sport ou de la musique est $?$.',
                  [var('n', '24..36'), var('a', '10..18'), var('b', '6..14'), var('c', '2..6')],
                  [case('{{eval:(a+b-c)/n}}', [err('{{eval:(a+b)/n}}', 'Les deux comptés deux fois', 'Tu as compté deux fois les élèves qui font les deux.'), err('{{eval:c/n}}', 'Et au lieu de ou', 'Ce sont les élèves qui font les deux : ici, une seule activité suffit.'),
                                               err('{{eval:(a+b-2*c)/n}}', 'Les deux retirés', 'Les élèves qui font les deux conviennent aussi.')])],
                  ['Élèves qui font au moins une des deux activités : ${{a}}+{{b}}-{{c}}={{eval:a+b-c}}$.', 'La probabilité est $\\dfrac{ {{eval:a+b-c}} }{ {{n}} }{{if:gcd(a+b-c,n)>1|={{eval:(a+b-c)/n}}|}}$.'], 'Les élèves qui font les deux sont comptés dans les deux nombres.', ['a+b < n', 'c < b-1', 'a+b-3*c != 0'])],
       [{'h': 10, 's': 13}, {'h': 10, 's': 13}, {'n': 30, 'a': 14, 'b': 9, 'c': 4}], delay=75)

# --- Objectif 3 : additionner les probabilités des issues ---------------------------------------------------------------
Q = [var(f'q{i}', '4..25') for i in range(1, 6)] + [var('q6', 'eval:100-q1-q2-q3-q4-q5')]
P = ['${{eval:q%d/100;d}}$' % i for i in range(1, 7)]
H3 = 'Quelles issues réalisent l\'évènement ? Leurs probabilités s\'ajoutent.'
OUBLI = 'Il manque une issue : relis l\'évènement et cherche toutes celles qui le réalisent.'
modele('O3a-evenement-dans-un-tableau', 'Calculer une probabilité en additionnant celles des issues : cas 1', 'L\'évènement se lit dans le tableau des probabilités.', EVENEMENTS, '2-499',
       [variation('On lance un dé truqué. Le tableau donne la probabilité de chaque face.\n\n' + tableau(['Face', 'Probabilité'], [['$%d$' % i, P[i - 1]] for i in range(1, 7)]) + '\n\n' + DECIMAL + '\n\nLa probabilité d\'obtenir un nombre impair est $?$.', Q,
                  [case('{{eval:(q1+q3+q5)/100;d}}', [err('1/2', 'Dé équilibré', 'Le dé est truqué : ses faces n\'ont pas la même chance.'), err('{{eval:(q3+q5)/100;d}}', '1 oublié', OUBLI), err('{{eval:(q2+q4+q6)/100;d}}', 'Nombres pairs', 'Tu as additionné les probabilités des nombres pairs.')])],
                  ['Les faces impaires sont $1$, $3$ et $5$.', '${{eval:q1/100;d}}+{{eval:q3/100;d}}+{{eval:q5/100;d}}={{eval:(q1+q3+q5)/100;d}}$.'], H3, ['q6 > 3', 'q6 < 40', 'q1+q3+q5 != 50', 'q3+q5 != 50', 'q3+q5 != q2+q4+q6']),
        variation('Une roue s\'arrête sur une couleur. Le tableau donne la probabilité de chaque couleur.\n\n' + tableau(['Couleur', 'Probabilité'], [[c, P[i]] for i, c in ((0, 'Rouge'), (1, 'Bleu'), (2, 'Vert'), (5, 'Jaune'))]) + '\n\n' + DECIMAL
                  + '\n\nLa probabilité que la roue s\'arrête sur bleu ou sur jaune est $?$.', [var('q1', '10..40'), var('q2', '10..30'), var('q3', '5..30'), var('q6', 'eval:100-q1-q2-q3')],
                  [case('{{eval:(q2+q6)/100;d}}', [err('1/2', 'Deux couleurs sur quatre', 'Les couleurs n\'ont pas la même chance : lis leurs probabilités dans le tableau.'), err('{{eval:q2*q6/10000;d}}', 'Probabilités multipliées', 'Pour « ou », les probabilités des issues s\'additionnent.'),
                                                   err('{{eval:(q1+q3)/100;d}}', 'Autres couleurs', 'Tu as additionné les probabilités des autres couleurs.')])],
                  ['On additionne les probabilités des deux issues.', '${{eval:q2/100;d}}+{{eval:q6/100;d}}={{eval:(q2+q6)/100;d}}$.'], H3, ['q6 > 4', 'q2+q6 != 50']),
        variation('On choisit au hasard une famille d\'une ville. Le tableau donne la probabilité de chaque nombre d\'enfants de moins de $18$ ans.\n\n' + tableau(['Enfants', 'Probabilité'], [['$0$', P[0]], ['$1$', P[1]], ['$2$', P[2]], ['$3$', P[3]], ['$4$ ou plus', P[5]]]) + '\n\n' + DECIMAL
                  + '\n\nLa probabilité que la famille ait au moins deux enfants est $?$.', [var('q1', '20..40'), var('q2', '15..25'), var('q3', '10..20'), var('q4', '5..14'), var('q6', 'eval:100-q1-q2-q3-q4')],
                  [case('{{eval:(q3+q4+q6)/100;d}}', [err('{{eval:(q4+q6)/100;d}}', 'Deux enfants oubliés', '« Au moins deux » comprend aussi les familles de deux enfants.'), err('{{eval:q3/100;d}}', 'Exactement deux', 'C\'est la probabilité d\'avoir exactement deux enfants.'), err('{{eval:(q1+q2+q3)/100;d}}', 'Au plus deux', 'Tu as pris « au plus deux » : ici, le nombre d\'enfants est deux, trois, ou davantage.')])],
                  ['« Au moins deux » : $2$ enfants, $3$ enfants, ou $4$ et plus.', '${{eval:q3/100;d}}+{{eval:q4/100;d}}+{{eval:q6/100;d}}={{eval:(q3+q4+q6)/100;d}}$.'], H3, ['q6 > 2', 'q6 < 30', 'q4+q6 != q3', 'q4+q6 != q1+q2', 'q4+q6 != q1+q2+q3'])],
       [{'q1': 10, 'q2': 15, 'q3': 20, 'q4': 12, 'q5': 23}, {'q1': 30, 'q2': 20, 'q3': 15}, {'q1': 32, 'q2': 22, 'q3': 18, 'q4': 12}], delay=60)

H3B = 'Combien vaut la somme des probabilités de toutes les issues ?'
SOMME = 'C\'est la somme des probabilités connues : retire-la de 1.'
modele('O3b-probabilite-manquante', 'Calculer une probabilité en additionnant celles des issues : cas 2', 'La probabilité d\'une issue manque.', EVENEMENTS, '2-499',
       [variation('Une roue s\'arrête sur une couleur. Le tableau donne les probabilités, mais celle du vert est effacée.\n\n' + tableau(['Couleur', 'Probabilité'], [['Rouge', P[0]], ['Bleu', P[1]], ['Vert', '…'], ['Jaune', P[2]]]) + '\n\n' + DECIMAL + '\n\nLa probabilité que la roue s\'arrête sur vert est $?$.',
                  [var('q1', '10..40'), var('q2', '10..30'), var('q3', '5..25')],
                  [case('{{eval:(100-q1-q2-q3)/100;d}}', [err('{{eval:(q1+q2+q3)/100;d}}', 'Somme donnée', SOMME), err('1/4', 'Quatre couleurs', 'Les couleurs n\'ont pas la même chance : le tableau le montre.'), err('{{eval:100-q1-q2-q3}}', 'Pourcentage', 'Une probabilité ne dépasse pas 1 : écris ce pourcentage sous forme décimale.')])],
                  ['La somme des probabilités est égale à $1$.', '${{eval:q1/100;d}}+{{eval:q2/100;d}}+{{eval:q3/100;d}}={{eval:(q1+q2+q3)/100;d}}$, puis $1-{{eval:(q1+q2+q3)/100;d}}={{eval:(100-q1-q2-q3)/100;d}}$.'], H3B, ['q1+q2+q3 != 50', 'q1+q2+q3 != 75', 'q1+q2+q3 != 25']),
        variation('Un feu tricolore est vert avec la probabilité ${{eval:g/100;d}}$ et orange avec la probabilité ${{eval:o/100;d}}$. Un automobiliste arrive au hasard à ce feu. ' + DECIMAL + '\n\nLa probabilité que le feu soit rouge est $?$.', [var('g', '31..58'), var('o', '4..9')],
                  [case('{{eval:(100-g-o)/100;d}}', [err('{{eval:(g+o)/100;d}}', 'Somme donnée', SOMME), err('{{eval:(100-g)/100;d}}', 'Orange oublié', 'Le feu peut aussi être orange : retire aussi cette probabilité.'), err('1/3', 'Une couleur sur trois', 'Les trois couleurs n\'ont pas la même durée, donc pas la même chance.')])],
                  ['Le feu est vert, orange ou rouge : la somme des trois probabilités est égale à $1$.', '$1-{{eval:g/100;d}}-{{eval:o/100;d}}={{eval:(100-g-o)/100;d}}$.'], H3B, ['g+o != 50']),
        variation('Un joueur d\'échecs gagne une partie avec la probabilité $\\dfrac{1}{ {{a}} }$ et fait match nul avec la probabilité $\\dfrac{1}{ {{b}} }$. ' + FORME + '\n\nLa probabilité qu\'il perde est $?$.', [var('a', '2..5'), var('b', '3..8')],
                  [case('{{eval:1-1/a-1/b}}', [err('{{eval:1/a+1/b}}', 'Somme donnée', SOMME), err('{{eval:1-1/a}}', 'Match nul oublié', 'Ne pas gagner, c\'est perdre ou faire match nul : retire aussi la probabilité du match nul.'), err('{{eval:1-2/(a+b)}}', 'Fractions mal additionnées', 'Pour additionner deux fractions, mets-les d\'abord au même dénominateur.')])],
                  ['Il gagne, fait match nul ou perd : la somme des trois probabilités est égale à $1$.', 'Il gagne ou fait match nul avec la probabilité $\\dfrac{1}{ {{a}} }+\\dfrac{1}{ {{b}} }={{eval:1/a+1/b}}$.', 'Il perd avec la probabilité $1-{{eval:1/a+1/b}}={{eval:1-1/a-1/b}}$.'], H3B, ['a < b', '1-2/a-2/b != 0'])],
       [{'q1': 30, 'q2': 25, 'q3': 12}, {'g': 45, 'o': 7}, {'a': 2, 'b': 5}], delay=60)

RESTE = 'C\'est la probabilité des issues restantes réunies : partage-la entre elles.'
H3C = 'Calcule d\'abord ce qui reste pour les issues de même probabilité, puis partage.'
modele('O3c-meme-probabilite-inconnue', 'Calculer une probabilité en additionnant celles des issues : cas 3', 'Des issues ont la même probabilité inconnue.', EVENEMENTS, '2-499',
       [variation('On lance un dé truqué. Les faces $5$ et $6$ ont la même probabilité $p$.\n\n' + tableau(['Face', 'Probabilité'], [['$%d$' % i, P[i - 1]] for i in range(1, 5)] + [['$5$', '$p$'], ['$6$', '$p$']]) + '\n\n' + DECIMAL + '\n\n$p=?$',
                  [var(f'q{i}', '5..22') for i in range(1, 5)] + [var('t', 'eval:100-q1-q2-q3-q4')],
                  [case('{{eval:t/200;d}}', [err('{{eval:t/100;d}}', 'Partage oublié', RESTE), err('1/6', 'Dé équilibré', 'Le dé est truqué : ses faces n\'ont pas toutes la même chance.'), err('{{eval:(100-t)/200;d}}', 'Somme partagée', 'Tu as partagé la somme des probabilités connues : partage ce qui reste pour aller jusqu\'à 1.')])],
                  ['Somme des probabilités connues : ${{eval:q1/100;d}}+{{eval:q2/100;d}}+{{eval:q3/100;d}}+{{eval:q4/100;d}}={{eval:(100-t)/100;d}}$.', 'Il reste ${{eval:t/100;d}}$ pour les deux faces : $2p={{eval:t/100;d}}$, donc $p={{eval:t/200;d}}$.'], H3C, ['t > 9', 't != 50', 'mod(t,2) = 0']),
        variation('Une roue s\'arrête sur rouge avec la probabilité ${{eval:r/100;d}}$. Les deux autres couleurs, vert et bleu, ont la même probabilité. ' + DECIMAL + '\n\nLa probabilité que la roue s\'arrête sur vert est $?$.', [var('h', '5..44'), var('r', 'eval:2*h')],
                  [case('{{eval:(100-r)/200;d}}', [err('{{eval:(100-r)/100;d}}', 'Partage oublié', RESTE), err('{{eval:r/200;d}}', 'Moitié du rouge', 'Tu as partagé la probabilité du rouge : partage ce qui reste pour aller jusqu\'à 1.'), err('1/3', 'Une couleur sur trois', 'Les trois couleurs n\'ont pas la même chance.')])],
                  ['Il reste $1-{{eval:r/100;d}}={{eval:(100-r)/100;d}}$ pour les deux autres couleurs.', '${{eval:(100-r)/100;d}}\\div 2={{eval:(100-r)/200;d}}$.'], H3C, ['r != 50']),
        variation('Un distributeur donne au hasard un bonbon à la menthe, à la fraise, au citron ou à l\'orange. La probabilité d\'avoir la menthe est ${{eval:(100-3*u)/100;d}}$ ; les trois autres parfums ont la même probabilité. ' + DECIMAL + '\n\nLa probabilité d\'avoir la fraise est $?$.', [var('u', '5..30')],
                  [case('{{eval:u/100;d}}', [err('{{eval:3*u/100;d}}', 'Partage oublié', RESTE), err('1/4', 'Quatre parfums', 'Les quatre parfums n\'ont pas la même chance.'), err('{{eval:3*u/200;d}}', 'Partagé en deux', 'Il y a trois autres parfums : partage en trois.')])],
                  ['Il reste $1-{{eval:(100-3*u)/100;d}}={{eval:3*u/100;d}}$ pour les trois autres parfums.', '${{eval:3*u/100;d}}\\div 3={{eval:u/100;d}}$.'], H3C, ['u != 25'])],
       [{'q1': 12, 'q2': 15, 'q3': 10, 'q4': 21}, {'h': 20}, {'u': 22}], delay=60)

# --- Objectif 4 : évènement contraire --------------------------------------------------------------------------------------
H4 = 'Quelle est la somme des probabilités d\'un évènement et de son contraire ?'
RECOPIE = 'C\'est la probabilité de l\'énoncé : on demande celle de l\'évènement contraire.'
modele('O4a-probabilite-donnee', 'Calculer la probabilité de l\'évènement contraire : cas 1', 'La probabilité de l\'évènement est donnée.', SIMPLE, '2-498',
       [variation('La probabilité qu\'un train soit en retard est ${{eval:a/1000;d}}$. ' + DECIMAL + '\n\nLa probabilité qu\'il ne soit pas en retard est $?$.', [var('a', '21..189')],
                  [case('{{eval:1-a/1000;d}}', [err('{{eval:a/1000;d}}', 'Probabilité recopiée', RECOPIE), err('{{eval:1+a/1000;d}}', 'Ajoutée à 1', 'Ce résultat dépasse 1 : il faut retirer la probabilité de 1.'), err('{{eval:100-a/1000;d}}', 'Retirée de 100', 'La somme des deux probabilités est égale à 1, pas à 100.')])],
                  ['Les deux évènements sont contraires : la somme de leurs probabilités est égale à $1$.', '$1-{{eval:a/1000;d}}={{eval:1-a/1000;d}}$.'], H4, ['mod(a,10) != 0']),
        variation('Un évènement $A$ a pour probabilité $P(A)=\\dfrac{ {{n}} }{ {{d}} }$. ' + FORME + '\n\n$P(\\overline{A})=?$', [var('d', '5..19'), var('n', '2..17')],
                  [case('{{eval:(d-n)/d}}', [err('{{eval:n/d}}', 'Probabilité recopiée', RECOPIE), err('{{eval:d/n}}', 'Fraction retournée', 'Tu as retourné la fraction : ce résultat dépasse 1.'), err('{{eval:(d+n)/d}}', 'Ajoutée à 1', 'Ce résultat dépasse 1 : il faut retirer la probabilité de 1.')])],
                  ['$P(\\overline{A})=1-P(A)$.', '$1-\\dfrac{ {{n}} }{ {{d}} }=\\dfrac{ {{d}}-{{n}} }{ {{d}} }={{eval:(d-n)/d}}$.'], H4, ['n < d-1', 'gcd(n,d) = 1', '2*n != d', 'd*d-n*d != n*d', 'd*d-n*d != d']),
        variation('Un vaccin protège ${{eval:a/10;d}}\\,\\%$ des personnes vaccinées. On choisit au hasard une personne vaccinée.\n\nLa probabilité qu\'elle ne soit pas protégée est $?\\,\\%$.', [var('a', '712..988')],
                  [case('{{eval:100-a/10;d}}', [err('{{eval:a/10;d}}', 'Probabilité recopiée', RECOPIE), err('{{eval:1-a/1000;d}}', 'Écriture décimale', 'La réponse est demandée en pourcentage.'), err('{{eval:110-a/10;d}}', 'Erreur de soustraction', 'Vérifie la soustraction : la somme des deux pourcentages doit être égale à 100.')])],
                  ['Les deux évènements sont contraires : la somme de leurs probabilités est égale à $100\\,\\%$.', '$100-{{eval:a/10;d}}={{eval:100-a/10;d}}$.'], H4, ['mod(a,10) != 0'])],
       [{'a': 85}, {'d': 12, 'n': 5}, {'a': 945}], delay=45)

H4B = 'Il est souvent plus court de calculer d\'abord la probabilité de l\'évènement contraire.'
modele('O4b-probabilite-a-calculer', 'Calculer la probabilité de l\'évènement contraire : cas 2', 'La probabilité de l\'évènement est à calculer d\'abord.', SIMPLE, '2-498',
       [variation('On tire au hasard un jeton parmi ${{n}}$ jetons numérotés de $1$ à ${{n}}$. ' + FORME + '\n\nLa probabilité que le numéro ne soit pas un multiple de ${{k}}$ est $?$.', [var('k', '6..12'), var('m', '3..6'), var('r', '1..5'), var('n', 'eval:m*k+r')],
                  [case('{{eval:(n-m)/n}}', [err('{{eval:m/n}}', 'Contraire oublié', 'C\'est la probabilité d\'obtenir un multiple : on demande le contraire.'), err('{{eval:(n-1)/n}}', 'Un seul multiple', 'Tu as retiré un seul numéro : il y a plusieurs multiples.'), err('{{eval:(n-k)/n}}', 'Le nombre au lieu de ses multiples', 'Retire le nombre de multiples, pas le nombre lui-même.')])],
                  ['De $1$ à ${{n}}$, il y a ${{m}}$ multiples de ${{k}}$ : la probabilité d\'en tirer un est $\\dfrac{ {{m}} }{ {{n}} }$.', 'La probabilité cherchée est $1-\\dfrac{ {{m}} }{ {{n}} }=\\dfrac{ {{eval:n-m}} }{ {{n}} }$.'], H4B, ['m != k', 'gcd(m,n) = 1']),
        variation('Une boîte contient ${{r}}$ stylos rouges, ${{v}}$ stylos verts et ${{b}}$ stylos noirs. On prend un stylo au hasard. ' + FORME + '\n\nLa probabilité de ne pas prendre un stylo rouge est $?$.', [var(n, '3..14') for n in 'rvb'],
                  [case('{{eval:(v+b)/(r+v+b)}}', [err('{{eval:r/(r+v+b)}}', 'Contraire oublié', 'C\'est la probabilité de prendre un stylo rouge : on demande le contraire.'), err('2/3', 'Deux couleurs sur trois', 'Les trois couleurs n\'ont pas la même chance : compte les stylos.'), err('{{eval:v/(r+v+b)}}', 'Une seule couleur', 'Un stylo noir convient aussi.')])],
                  ['Il y a ${{eval:r+v+b}}$ stylos : la probabilité de prendre un stylo rouge est $\\dfrac{ {{r}} }{ {{eval:r+v+b}} }$.', 'La probabilité cherchée est $1-\\dfrac{ {{r}} }{ {{eval:r+v+b}} }={{eval:(v+b)/(r+v+b)}}$.'], H4B, ['r != v+b', '2*r != v+b', 'r != v', '3*v != 2*r+2*v+2*b', '3*r != 2*r+2*v+2*b']),
        variation('On lance un dé truqué. La probabilité d\'obtenir $1$ est ${{eval:a/100;d}}$, celle d\'obtenir $2$ est ${{eval:b/100;d}}$. ' + DECIMAL + '\n\nLa probabilité d\'obtenir un nombre strictement supérieur à $2$ est $?$.', [var('a', '5..30'), var('b', '5..30')],
                  [case('{{eval:(100-a-b)/100;d}}', [err('{{eval:(a+b)/100;d}}', 'Contraire oublié', 'C\'est la probabilité d\'obtenir un ou deux : on demande le contraire.'), err('2/3', 'Dé équilibré', 'Le dé est truqué : ses faces n\'ont pas la même chance.'), err('{{eval:(100-b)/100;d}}', '1 oublié', 'La face un ne convient pas non plus : retire aussi sa probabilité.')])],
                  ['Le contraire est « obtenir $1$ ou $2$ », de probabilité ${{eval:a/100;d}}+{{eval:b/100;d}}={{eval:(a+b)/100;d}}$.', '$1-{{eval:(a+b)/100;d}}={{eval:(100-a-b)/100;d}}$.'], H4B, ['a+b != 50'])],
       [{'k': 7, 'm': 4, 'r': 3}, {'r': 6, 'v': 5, 'b': 9}, {'a': 14, 'b': 23}], delay=60)

H4C = 'Quel est le contraire de « au moins un » ?'
modele('O4c-au-moins-un', 'Calculer la probabilité de l\'évènement contraire : cas 3', '« Au moins un », contraire de « aucun ».', SIMPLE, '2-498',
       [variation('Un archer tire ${{k}}$ flèches. La probabilité qu\'aucune n\'atteigne le centre de la cible est ${{eval:a/100;d}}$. ' + DECIMAL + '\n\nLa probabilité qu\'au moins une flèche atteigne le centre est $?$.', [var('k', '3..6'), var('a', '11..69')],
                  [case('{{eval:(100-a)/100;d}}', [err('{{eval:a/100;d}}', 'Probabilité recopiée', RECOPIE), err('{{eval:(100-a)/100/k}}', 'Partagée entre les flèches', '« Au moins une » parle de toutes les flèches ensemble : ne partage pas.'), err('{{eval:1/k}}', 'Une flèche sur toutes', 'Le nombre de flèches ne donne pas la probabilité : pars de celle de l\'énoncé.')])],
                  ['Le contraire de « au moins une flèche atteint le centre » est « aucune ne l\'atteint ».', '$1-{{eval:a/100;d}}={{eval:(100-a)/100;d}}$.'], H4C, ['mod(a,10) != 0', 'mod(100-a,k) != 0', 'k*(100-a) != 100', 'k*a != 100', 'k*a != 100-a', '100-a != 100']),
        variation('On lance ${{k}}$ fois une pièce équilibrée. La probabilité de n\'obtenir aucun Pile est $\\dfrac{1}{ {{d}} }$. ' + FORME + '\n\nLa probabilité d\'obtenir au moins un Pile est $?$.', [var('k', '3..5'), var('d', 'eval:2^k')],
                  [case('{{eval:(d-1)/d}}', [err('{{eval:1/d}}', 'Probabilité recopiée', RECOPIE), err('1/2', 'Un seul lancer', 'C\'est la probabilité d\'obtenir Pile en un seul lancer.'), err('{{eval:k/d}}', 'Exactement un Pile', 'C\'est la probabilité d\'obtenir Pile exactement une fois : « au moins un » en permet davantage.')])],
                  ['Le contraire de « au moins un Pile » est « aucun Pile ».', '$1-\\dfrac{1}{ {{d}} }=\\dfrac{ {{eval:d-1}} }{ {{d}} }$.'], H4C),
        variation('Un magasin contrôle les ${{k}}$ lampes d\'un carton. La probabilité qu\'au moins une lampe soit défectueuse est ${{eval:a/1000;d}}$. ' + DECIMAL + '\n\nLa probabilité qu\'aucune lampe ne soit défectueuse est $?$.', [var('k', '6|8|10|12'), var('a', '31..198')],
                  [case('{{eval:1-a/1000;d}}', [err('{{eval:a/1000;d}}', 'Probabilité recopiée', RECOPIE), err('0', 'Impossible', 'Il est possible qu\'aucune lampe ne soit défectueuse : cette probabilité n\'est pas nulle.'), err('{{eval:1+a/1000;d}}', 'Ajoutée à 1', 'Ce résultat dépasse 1 : il faut retirer la probabilité de 1.')])],
                  ['Le contraire de « au moins une lampe est défectueuse » est « aucune ne l\'est ».', '$1-{{eval:a/1000;d}}={{eval:1-a/1000;d}}$.'], H4C, ['mod(a,10) != 0'])],
       [{'k': 4, 'a': 27}, {'k': 3}, {'k': 8, 'a': 115}], delay=45)

# --- Objectif 5 : nombre d'éléments du complémentaire ---------------------------------------------------------------------
H5 = 'Chaque élément de $E$ est soit dans $A$, soit dans $\\overline{A}$.'
CARD = 'Ensembles > Cardinal et produit cartésien > cardinal'
modele('O5c-cardinal', 'Calculer le nombre d\'éléments d\'un complémentaire', 'Card(Ā) avec Card(E) et Card(A).', CARD, '2-207',
       [variation('$A$ est une partie d\'un ensemble $E$. On sait que $\\mathrm{Card}(E)={{n}}$ et $\\mathrm{Card}(A)={{a}}$.\n\n$\\mathrm{Card}(\\overline{A})=?$', [var('n', '20..90'), var('a', '6..60')],
                  [case('{{eval:n-a}}', [err('{{a}}', 'Card(A) recopié', 'C\'est le nombre d\'éléments de A : on demande ceux qui ne sont pas dans A.'), err('{{eval:n+a}}', 'Ajouté', 'Tu as additionné : le complémentaire ne peut pas avoir plus d\'éléments que E.'), err('{{eval:1-a/n}}', 'Probabilité au lieu d\'un nombre', 'On demande un nombre d\'éléments, pas une probabilité.')])],
                  ['$\\overline{A}$ contient les éléments de $E$ qui ne sont pas dans $A$.', '$\\mathrm{Card}(\\overline{A})={{n}}-{{a}}={{eval:n-a}}$.'], H5, ['a < n-5', '2*a != n']),
        variation('$E$ est l\'ensemble des nombres entiers de $1$ à ${{n}}$, et $A$ l\'ensemble des multiples de ${{k}}$ qui sont dans $E$.\n\n$\\mathrm{Card}(\\overline{A})=?$', [var('k', '4..9'), var('m', '3..8'), var('r', '1..3'), var('n', 'eval:m*k+r')],
                  [case('{{eval:n-m}}', [err('{{m}}', 'Card(A) donné', 'C\'est le nombre de multiples : on demande les nombres qui n\'en sont pas.'), err('{{eval:n-k}}', 'Le nombre au lieu de ses multiples', 'Retire le nombre de multiples, pas le nombre lui-même.'), err('{{eval:n-m-1}}', 'Zéro compté', 'Zéro n\'est pas dans E : ne le compte pas parmi les multiples.')])],
                  ['Les multiples de ${{k}}$ dans $E$ vont de ${{k}}$ à ${{eval:m*k}}$ : $\\mathrm{Card}(A)={{m}}$.', '$\\mathrm{Card}(\\overline{A})={{n}}-{{m}}={{eval:n-m}}$.'], H5, ['m != k', 'k != m+1']),
        variation('$E$ est l\'ensemble des élèves d\'un lycée, et $A$ l\'ensemble de ceux qui viennent en bus. On sait que $\\mathrm{Card}(A)={{a}}$ et $\\mathrm{Card}(\\overline{A})={{b}}$.\n\n$\\mathrm{Card}(E)=?$', [var('a', '210..480'), var('b', '120..390')],
                  [case('{{eval:a+b}}', [err('{{eval:max(a,b)-min(a,b)}}', 'Soustraction', 'Tu as soustrait : E réunit les élèves de A et ceux qui ne sont pas dans A.'), err('{{a}}', 'Card(A) recopié', 'Ajoute les élèves qui ne viennent pas en bus.'), err('{{b}}', 'Complémentaire recopié', 'Ajoute les élèves qui viennent en bus.')])],
                  ['Chaque élève est soit dans $A$, soit dans $\\overline{A}$.', '$\\mathrm{Card}(E)={{a}}+{{b}}={{eval:a+b}}$.'], H5, ['a != b', 'a-b != b', 'b-a != a'])],
       [{'n': 45, 'a': 17}, {'k': 6, 'm': 4, 'r': 2}, {'a': 320, 'b': 210}], delay=45)
