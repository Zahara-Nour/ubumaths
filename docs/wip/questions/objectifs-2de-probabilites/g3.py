"""Écrit les 6 modèles neufs du groupe « Probabilités conditionnelles » (objectifs 14, 17 et 18), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-probabilites/g3.py scripts/questions/2de-objectifs-probabilites-conditionnelles
"""
import sys

from commun import FORME, case, dossier, err, qcm, var, variation

modele = dossier(sys.argv[1])
COND = 'Probabilités > Probabilités conditionnelles'
TABLEAUX = 'Probabilités > Probabilités conditionnelles > tableaux croisés'

# --- Objectif 14 : dire par une phrase ce que signifie une notation ---------------------------------------------------------
H14 = 'La lettre en indice est ce que l\'on sait déjà. Y a-t-il une lettre en indice ?'
ET = 'Il n\'y a pas de « et » ici : la lettre en indice dit ce que l\'on sait déjà.'
SACHANT = 'Rien n\'est en indice : on ne sait rien d\'avance sur la personne.'
INVERSE = 'Tu as inversé les deux évènements : ce que l\'on sait déjà est écrit en indice.'
OU = 'Ce symbole se lit « et » : les deux évènements se réalisent.'
SEUL = 'Les deux évènements comptent : tu en as oublié un.'


def notation(lieu, a, b, formule, phrases, juste, erreurs, etape):
    return qcm('On choisit au hasard %s. On note $A$ l\'évènement « %s » et $B$ l\'évènement « %s ».\n\nQue signifie $%s$ ? C\'est la probabilité…' % (lieu, a, b, formule), phrases, juste, erreurs, [etape], H14)


LYCEE = ('un élève d\'un lycée', 'l\'élève fait du sport', 'l\'élève joue d\'un instrument')
P_LYCEE = ['qu\'il fasse du sport et joue d\'un instrument', 'qu\'il joue d\'un instrument, sachant qu\'il fait du sport', 'qu\'il fasse du sport, sachant qu\'il joue d\'un instrument', 'qu\'il fasse du sport ou joue d\'un instrument']
VILLE = ('un habitant d\'une ville', 'l\'habitant a plus de $60$ ans', 'l\'habitant est vacciné')
P_VILLE = ['qu\'il ait plus de $60$ ans et soit vacciné', 'qu\'il soit vacciné, sachant qu\'il a plus de $60$ ans', 'qu\'il ait plus de $60$ ans, sachant qu\'il est vacciné', 'qu\'il ait plus de $60$ ans ou soit vacciné']
UNION = 'La phrase avec « ou » ne convient pas : ici, on sait déjà qu\'un évènement est réalisé.'
modele('O14a-notation', 'Dire par une phrase ce que signifie une notation : cas 1', 'P(A ∩ B), P_A(B) ou P_B(A) : choisir la phrase juste.', COND, '2-488',
       [notation(*LYCEE, 'P_A(B)', P_LYCEE, 1, {0: ET, 2: INVERSE, 3: UNION}, '$A$ est en indice : on sait que l\'élève fait du sport. On cherche alors la probabilité de $B$.'),
        notation(*LYCEE, 'P(A\\cap B)', P_LYCEE, 0, {1: SACHANT, 2: SACHANT, 3: OU}, '$A\\cap B$ se lit « $A$ et $B$ » : les deux évènements se réalisent, et on ne sait rien d\'avance.'),
        notation(*VILLE, 'P_B(A)', P_VILLE, 2, {0: ET, 1: INVERSE, 3: UNION}, '$B$ est en indice : on sait que l\'habitant est vacciné. On cherche alors la probabilité de $A$.'),
        notation(*VILLE, 'P(A\\cap B)', P_VILLE, 0, {1: SACHANT, 2: SACHANT, 3: OU}, '$A\\cap B$ se lit « $A$ et $B$ » : les deux évènements se réalisent, et on ne sait rien d\'avance.')],
       [{}, {}, {}, {}], delay=45)

BARRE = 'La barre veut dire « ne se réalise pas » : regarde bien sur quelle lettre elle est.'
modele('O14b-notation-avec-un-contraire', 'Dire par une phrase ce que signifie une notation : cas 2', 'Avec un évènement contraire.', COND, '2-488',
       [notation(*LYCEE, 'P_A(\\overline{B})', ['qu\'il ne joue pas d\'un instrument, sachant qu\'il fait du sport', 'qu\'il joue d\'un instrument, sachant qu\'il ne fait pas de sport', 'qu\'il fasse du sport, sachant qu\'il ne joue pas d\'un instrument', 'qu\'il fasse du sport et ne joue pas d\'un instrument'], 0,
                 {1: BARRE, 2: INVERSE, 3: ET}, '$A$ est en indice : on sait que l\'élève fait du sport. $\\overline{B}$ : il ne joue pas d\'un instrument.'),
        notation(*LYCEE, 'P(\\overline{A})', ['qu\'il ne joue pas d\'un instrument', 'qu\'il ne fasse pas de sport', 'qu\'il fasse du sport', 'qu\'il ne fasse ni sport ni musique'], 1,
                 {0: 'La lettre écrite est A : relis quel évènement elle désigne.', 2: BARRE, 3: 'Une seule lettre est écrite : la notation ne dit rien de l\'autre évènement.'}, '$\\overline{A}$ est l\'évènement contraire de $A$ : l\'élève ne fait pas de sport.'),
        notation(*VILLE, 'P_{\\overline{A}}(B)', ['qu\'il ait $60$ ans ou moins, sachant qu\'il est vacciné', 'qu\'il ne soit pas vacciné, sachant qu\'il a plus de $60$ ans', 'qu\'il soit vacciné, sachant qu\'il a $60$ ans ou moins', 'qu\'il ait $60$ ans ou moins et soit vacciné'], 2,
                 {0: INVERSE, 1: BARRE, 3: ET}, '$\\overline{A}$ est en indice : on sait que l\'habitant a $60$ ans ou moins. On cherche alors la probabilité de $B$.'),
        notation(*VILLE, 'P(A\\cap\\overline{B})', ['qu\'il ne soit pas vacciné, sachant qu\'il a plus de $60$ ans', 'qu\'il ait $60$ ans ou moins et soit vacciné', 'qu\'il ait plus de $60$ ans ou ne soit pas vacciné', 'qu\'il ait plus de $60$ ans et ne soit pas vacciné'], 3,
                 {0: SACHANT, 1: BARRE, 2: OU}, '$A\\cap\\overline{B}$ se lit « $A$ et non $B$ » : l\'habitant a plus de $60$ ans et n\'est pas vacciné.')],
       [{}, {}, {}, {}], delay=45)

# --- Objectif 17 : construire un tableau croisé d'effectifs -------------------------------------------------------------------


def croise(coin, lignes, colonnes, valeurs, cachees=None):
    """Tableau croisé à deux lignes et deux colonnes ; `cachees` : cases effacées, 'tout' pour toutes."""
    if cachees == 'tout':
        cachees = [(li, c) for li in lignes + ['Total'] for c in colonnes + ['Total']]
    t = '```tableau-croise\nlignes: %s\ncolonnes: %s\n' % (' ; '.join(lignes), ' ; '.join(colonnes))
    t += ''.join('%s = %s ; %s\n' % (li, *v) for li, v in zip(lignes, valeurs)) + 'coin: %s\n' % coin
    return t + ('masquer: %s\n' % ' ; '.join('%s/%s' % c for c in cachees) if cachees else '') + '```'


H17 = 'Place d\'abord les nombres de l\'énoncé dans le tableau, puis complète chaque ligne et chaque colonne avec son total.'
DEMI = ('Élèves \\ Repas', ['Filles', 'Garçons'], ['Cantine', 'Maison'], [('{{x}}', '{{eval:f-x}}'), ('{{eval:s-x}}', '{{eval:n-f-s+x}}')])
CLUB = ('Âge \\ Sport', ['Adultes', 'Jeunes'], ['Judo', 'Karaté'], [('{{eval:a-c}}', '{{c}}'), ('{{b}}', '{{eval:n-a-b}}')])
modele('O17a-effectifs', 'Construire un tableau croisé d\'effectifs : cas 1', 'L\'énoncé donne des effectifs.', TABLEAUX, '2-394',
       [variation('Un lycée compte ${{n}}$ élèves, dont ${{f}}$ filles. ${{s}}$ élèves mangent à la cantine, dont ${{x}}$ filles ; les autres mangent à la maison.\n\n' + croise(*DEMI, 'tout') + '\n\nComplète le tableau.\n\nGarçons à la cantine : $?$\n\nFilles à la maison : $?$\n\nGarçons à la maison : $?$',
                  [var('n', '500..900'), var('f', '240..420'), var('s', '260..480'), var('x', '110..230')],
                  [case('{{eval:s-x}}', [err('{{s}}', 'Total de la colonne', 'C\'est le nombre total d\'élèves à la cantine : retire les filles.'), err('{{eval:n-f}}', 'Total de la ligne', 'C\'est le nombre total de garçons : certains mangent à la maison.'), err('{{eval:n-f-x}}', 'Mauvais total', 'Tu es parti du nombre de garçons : pars du nombre d\'élèves à la cantine.')]),
                   case('{{eval:f-x}}', [err('{{f}}', 'Total de la ligne', 'C\'est le nombre total de filles : retire celles qui mangent à la cantine.'), err('{{eval:n-s}}', 'Total de la colonne', 'C\'est le nombre total d\'élèves qui mangent à la maison.'), err('{{eval:s-x}}', 'Garçons à la cantine', 'C\'est le nombre de garçons à la cantine.')]),
                   case('{{eval:n-f-s+x}}', [err('{{eval:n-f}}', 'Total de la ligne', 'C\'est le nombre total de garçons : retire ceux qui mangent à la cantine.'), err('{{eval:n-s}}', 'Total de la colonne', 'C\'est le nombre total d\'élèves qui mangent à la maison : retire les filles.'), err('{{eval:n-x}}', 'Tous les autres élèves', 'Tu as retiré seulement les filles de la cantine : il reste trois groupes, pas un seul.')])],
                  ['Garçons à la cantine : ${{s}}-{{x}}={{eval:s-x}}$. Filles à la maison : ${{f}}-{{x}}={{eval:f-x}}$.', 'Garçons : ${{n}}-{{f}}={{eval:n-f}}$. Garçons à la maison : ${{eval:n-f}}-{{eval:s-x}}={{eval:n-f-s+x}}$.', croise(*DEMI)], H17,
                  ['x < f-40', 'x < s-40', 'n-f-s+x > 30', 's-x != n-f-x', 'f != s', 'f+f != n', 's+s != n', 'n-f != s', 's-x != n-s']),
        variation('Un club compte ${{n}}$ adhérents, dont ${{a}}$ adultes ; les autres sont des jeunes. Chacun fait soit du judo, soit du karaté. ${{b}}$ jeunes font du judo et ${{c}}$ adultes font du karaté.\n\n' + croise(*CLUB, 'tout') + '\n\nComplète le tableau.\n\nAdultes au judo : $?$\n\nJeunes au karaté : $?$\n\nTotal au judo : $?$',
                  [var('n', '150..320'), var('a', '60..150'), var('b', '20..90'), var('c', '15..70')],
                  [case('{{eval:a-c}}', [err('{{a}}', 'Total de la ligne', 'C\'est le nombre total d\'adultes : retire ceux qui font du karaté.'), err('{{eval:a-b}}', 'Mauvais effectif retiré', 'Tu as retiré les jeunes au judo : retire les adultes au karaté.'), err('{{eval:a+c}}', 'Ajouté', 'Les adultes au karaté sont déjà comptés parmi les adultes : retire-les.')]),
                   case('{{eval:n-a-b}}', [err('{{eval:n-a}}', 'Total de la ligne', 'C\'est le nombre total de jeunes : retire ceux qui font du judo.'), err('{{eval:n-b}}', 'Adultes oubliés', 'Les autres adhérents ne sont pas tous des jeunes : calcule d\'abord le nombre de jeunes.'), err('{{eval:n-a-c}}', 'Mauvais effectif retiré', 'Tu as retiré les adultes au karaté : retire les jeunes au judo.')]),
                   case('{{eval:a-c+b}}', [err('{{b}}', 'Jeunes seulement', 'Ajoute les adultes qui font du judo.'), err('{{eval:a-c}}', 'Adultes seulement', 'Ajoute les jeunes qui font du judo.'), err('{{eval:n-a-b+c}}', 'Total au karaté', 'C\'est le nombre total d\'adhérents au karaté.')])],
                  ['Adultes au judo : ${{a}}-{{c}}={{eval:a-c}}$.', 'Jeunes : ${{n}}-{{a}}={{eval:n-a}}$. Jeunes au karaté : ${{eval:n-a}}-{{b}}={{eval:n-a-b}}$.', 'Total au judo : ${{eval:a-c}}+{{b}}={{eval:a-c+b}}$.', croise(*CLUB)], H17,
                  ['c < a-15', 'n-a-b > 12', 'b != c', 'a-c != b', '2*(a-c+b) != n', 'b != n-a-b+c', 'a-c != n-a-b+c'])],
       [{'n': 640, 'f': 340, 's': 410, 'x': 190}, {'n': 210, 'a': 95, 'b': 48, 'c': 31}], delay=150)

H17B = 'Chaque pourcentage se calcule sur son groupe : cherche d\'abord l\'effectif de ce groupe.'
TOTAL = 'Tu as pris le pourcentage de tout l\'effectif : il porte seulement sur le groupe nommé après « parmi ».'
MAIL = ('Mails \\ Tri', ['Indésirables', 'Normaux'], ['Bloqués', 'Reçus'], [('{{eval:10*u*v}}', '{{eval:10*u*(10-v)}}'), ('{{eval:10*(10-u)*w}}', '{{eval:10*(10-u)*(10-w)}}')])
FORET = ('Arbres \\ État', ['Chênes', 'Hêtres'], ['Sains', 'Malades'], [('{{eval:a*(100-p)/100}}', '{{eval:a*p/100}}'), ('{{eval:b*(100-q)/100}}', '{{eval:b*q/100}}')])
modele('O17b-pourcentages', 'Construire un tableau croisé d\'effectifs : cas 2', 'L\'énoncé donne des pourcentages d\'un groupe.', TABLEAUX, '2-394',
       [variation('Une messagerie a reçu $1\\,000$ mails : ${{u}}0\\,\\%$ sont indésirables. Parmi les mails indésirables, ${{v}}0\\,\\%$ sont bloqués ; parmi les mails normaux, ${{w}}0\\,\\%$ sont bloqués.\n\n' + croise(*MAIL, 'tout') + '\n\nComplète le tableau.\n\nIndésirables bloqués : $?$\n\nNormaux bloqués : $?$\n\nTotal des mails bloqués : $?$',
                  [var('u', '2..7'), var('v', '6..9'), var('w', '1..3')],
                  [case('{{eval:10*u*v}}', [err('{{eval:100*v}}', 'Pourcentage pris sur le total', TOTAL), err('{{eval:100*u}}', 'Total de la ligne', 'C\'est le nombre de mails indésirables : ils ne sont pas tous bloqués.'), err('{{eval:10*u*(10-v)}}', 'Reçus au lieu de bloqués', 'C\'est le nombre de mails indésirables reçus.')]),
                   case('{{eval:10*(10-u)*w}}', [err('{{eval:100*w}}', 'Pourcentage pris sur le total', TOTAL), err('{{eval:10*u*w}}', 'Mauvais groupe', 'Tu as pris le pourcentage des mails indésirables : il porte sur les mails normaux.'), err('{{eval:100*(10-u)}}', 'Total de la ligne', 'C\'est le nombre de mails normaux : ils ne sont pas tous bloqués.')]),
                   case('{{eval:10*u*v+10*(10-u)*w}}', [err('{{eval:10*u*v}}', 'Une seule ligne', 'Ajoute les mails normaux qui ont été bloqués.'), err('{{eval:100*(v+w)}}', 'Pourcentages additionnés', 'Les deux pourcentages ne portent pas sur le même groupe : ajoute les effectifs.'), err('{{eval:1000-10*u*v-10*(10-u)*w}}', 'Total des mails reçus', 'C\'est le nombre de mails qui n\'ont pas été bloqués.')])],
                  ['Indésirables : ${{u}}0\\,\\%$ de $1\\,000$, soit ${{eval:100*u}}$. Normaux : ${{eval:1000-100*u}}$.', 'Indésirables bloqués : ${{u}}00\\times0{,}{{v}}={{eval:10*u*v}}$. Normaux bloqués : ${{eval:1000-100*u}}\\times0{,}{{w}}={{eval:10*(10-u)*w}}$.', 'Total : ${{eval:10*u*v}}+{{eval:10*(10-u)*w}}={{eval:10*u*v+10*(10-u)*w}}$.', croise(*MAIL)], H17B,
                  ['u != 5', '10-u != 2*u', 'u*v+(10-u)*w != 50', 'u != w', '10*v != u*v+(10-u)*w', '10-v != w', 'v+w != 10']),
        variation('Une forêt compte ${{a}}$ chênes et ${{b}}$ hêtres. ${{p}}\\,\\%$ des chênes et ${{q}}\\,\\%$ des hêtres sont malades.\n\n' + croise(*FORET, 'tout') + '\n\nComplète le tableau.\n\nChênes malades : $?$\n\nHêtres malades : $?$\n\nTotal des arbres malades : $?$',
                  [var('g', '2..7'), var('h', '2..7'), var('a', 'eval:100*g'), var('b', 'eval:100*h'), var('p', '5..30'), var('q', '5..30')],
                  [case('{{eval:g*p}}', [err('{{eval:(g+h)*p}}', 'Pourcentage pris sur le total', 'Tu as pris le pourcentage de tous les arbres : il porte seulement sur les chênes.'), err('{{eval:g*(100-p)}}', 'Sains au lieu de malades', 'C\'est le nombre de chênes sains.'), err('{{eval:h*p}}', 'Mauvais groupe', 'Tu as pris le pourcentage du nombre de hêtres : il porte sur les chênes.')]),
                   case('{{eval:h*q}}', [err('{{eval:(g+h)*q}}', 'Pourcentage pris sur le total', 'Tu as pris le pourcentage de tous les arbres : il porte seulement sur les hêtres.'), err('{{eval:h*(100-q)}}', 'Sains au lieu de malades', 'C\'est le nombre de hêtres sains.'), err('{{eval:g*q}}', 'Mauvais groupe', 'Tu as pris le pourcentage du nombre de chênes : il porte sur les hêtres.')]),
                   case('{{eval:g*p+h*q}}', [err('{{eval:(g+h)*(p+q)}}', 'Pourcentages additionnés', 'Les deux pourcentages ne portent pas sur le même groupe : ajoute les effectifs.'), err('{{eval:g*p}}', 'Une seule ligne', 'Ajoute les hêtres malades.'), err('{{eval:100*(g+h)-g*p-h*q}}', 'Total des arbres sains', 'C\'est le nombre d\'arbres sains.')])],
                  ['Chênes malades : ${{p}}\\,\\%$ de ${{a}}$, soit ${{eval:g*p}}$.', 'Hêtres malades : ${{q}}\\,\\%$ de ${{b}}$, soit ${{eval:h*q}}$.', 'Total : ${{eval:g*p}}+{{eval:h*q}}={{eval:g*p+h*q}}$.', croise(*FORET)], H17B, ['g != h', 'p != q'])],
       [{'u': 3, 'v': 8, 'w': 1}, {'g': 4, 'h': 6, 'p': 12, 'q': 25}], delay=150)

# --- Objectif 18 : P(A) ou P(A ∩ B) dans un tableau croisé ----------------------------------------------------------------------
H18 = 'On choisit parmi toutes les personnes du tableau : par quel nombre faut-il diviser ?'
V4 = [var('a', '10..60'), var('b', '10..60'), var('c', '10..60'), var('d', '10..60')]


def salle(cachees=True):
    li, co = ['Internes', 'Externes'], ['Sport', 'Pas de sport']
    return croise('Élèves \\ Activité', li, co, [('{{a}}', '{{b}}'), ('{{c}}', '{{d}}')], [(x, 'Total') for x in li + ['Total']] + [('Total', x) for x in co] if cachees else None)


def lecture(texte, juste, erreurs, etapes, conditions):
    return variation('Le tableau donne le nombre d\'élèves d\'un lycée ; les totaux sont effacés.\n\n' + salle() + '\n\nOn choisit un élève au hasard. On note $I$ l\'évènement « l\'élève est interne » et $S$ l\'évènement « l\'élève fait du sport ». ' + FORME + '\n\n' + texte, V4, [case(juste, erreurs)], etapes, H18, conditions)


CELLULE = 'Tu as pris une seule case : additionne les deux cases de la ligne ou de la colonne.'
RAPPORT = 'Tu as divisé par les autres élèves : divise par le nombre total d\'élèves.'
modele('O18a-un-evenement', 'Calculer une probabilité dans un tableau croisé : cas 1', 'Probabilité d\'un évènement, total à calculer.', TABLEAUX, '2-396',
       [lecture('$P(I)=?$', '{{eval:(a+b)/(a+b+c+d)}}', [err('{{eval:a/(a+b+c+d)}}', 'Une seule case', CELLULE), err('{{eval:(a+b)/(c+d)}}', 'Divisé par les autres', RAPPORT), err('{{eval:(a+c)/(a+b+c+d)}}', 'Mauvais total', 'Tu as additionné la colonne « Sport » : les internes sont sur une ligne.')],
                ['Internes : ${{a}}+{{b}}={{eval:a+b}}$. Élèves : ${{a}}+{{b}}+{{c}}+{{d}}={{eval:a+b+c+d}}$.', '$P(I)=\\dfrac{ {{eval:a+b}} }{ {{eval:a+b+c+d}} }{{if:gcd(a+b,a+b+c+d)>1|={{eval:(a+b)/(a+b+c+d)}}|}}$.'], ['b != c']),
        lecture('$P(S)=?$', '{{eval:(a+c)/(a+b+c+d)}}', [err('{{eval:a/(a+b+c+d)}}', 'Une seule case', CELLULE), err('{{eval:(a+c)/(b+d)}}', 'Divisé par les autres', RAPPORT), err('{{eval:(a+b)/(a+b+c+d)}}', 'Mauvais total', 'Tu as additionné la ligne « Internes » : les élèves qui font du sport sont dans une colonne.')],
                ['Élèves qui font du sport : ${{a}}+{{c}}={{eval:a+c}}$. Élèves : ${{a}}+{{b}}+{{c}}+{{d}}={{eval:a+b+c+d}}$.', '$P(S)=\\dfrac{ {{eval:a+c}} }{ {{eval:a+b+c+d}} }{{if:gcd(a+c,a+b+c+d)>1|={{eval:(a+c)/(a+b+c+d)}}|}}$.'], ['b != c']),
        lecture('$P(\\overline{S})=?$', '{{eval:(b+d)/(a+b+c+d)}}', [err('{{eval:(a+c)/(a+b+c+d)}}', 'Barre oubliée', 'La barre désigne l\'évènement contraire : l\'élève ne fait pas de sport.'), err('{{eval:(b+d)/(a+c)}}', 'Divisé par les autres', RAPPORT), err('{{eval:d/(a+b+c+d)}}', 'Une seule case', CELLULE)],
                ['Élèves qui ne font pas de sport : ${{b}}+{{d}}={{eval:b+d}}$. Élèves : ${{a}}+{{b}}+{{c}}+{{d}}={{eval:a+b+c+d}}$.', '$P(\\overline{S})=\\dfrac{ {{eval:b+d}} }{ {{eval:a+b+c+d}} }{{if:gcd(b+d,a+b+c+d)>1|={{eval:(b+d)/(a+b+c+d)}}|}}$.'], ['a+c != b+d', 'd != a+c'])],
       [{'a': 24, 'b': 36, 'c': 45, 'd': 15}] * 3, delay=75)

LIGNE = 'Tu as divisé par le total de la ligne : l\'élève est choisi parmi tous les élèves.'
COLONNE = 'Tu as divisé par le total de la colonne : l\'élève est choisi parmi tous les élèves.'


def cellule(texte, x, ligne, colonne, autre, message, etape):
    n = '(a+b+c+d)'
    return lecture(texte, '{{eval:%s/%s}}' % (x, n), [err('{{eval:%s/(%s)}}' % (x, ligne), 'Divisé par le total de la ligne', LIGNE), err('{{eval:%s/(%s)}}' % (x, colonne), 'Divisé par le total de la colonne', COLONNE), err('{{eval:(%s)/%s}}' % (autre, n), 'Mauvaises cases', message)],
                   [etape, '${{%s}}$ élèves sur ${{eval:a+b+c+d}}$ conviennent. Probabilité : $\\dfrac{ {{%s}} }{ {{eval:a+b+c+d}} }{{if:gcd(%s,a+b+c+d)>1|={{eval:%s/%s}}|}}$.' % (x, x, x, x, n)], ['(%s) - (%s) != 0' % (ligne, colonne)])


TROP = 'Tu as compté trop d\'élèves : les deux conditions doivent être vraies à la fois.'
modele('O18b-a-et-b', 'Calculer une probabilité dans un tableau croisé : cas 2', 'Probabilité de « A et B ».', TABLEAUX, '2-396',
       [cellule('$P(I\\cap S)=?$', 'a', 'a+b', 'a+c', 'a+b+c', TROP, '$I\\cap S$ : l\'élève est interne et fait du sport. C\'est la case à la ligne « Internes », colonne « Sport ».'),
        cellule('$P(\\overline{I}\\cap S)=?$', 'c', 'c+d', 'a+c', 'a+c+d', TROP, '$\\overline{I}\\cap S$ : l\'élève est externe et fait du sport. C\'est la case à la ligne « Externes », colonne « Sport ».'),
        cellule('La probabilité que l\'élève soit interne et ne fasse pas de sport est $?$.', 'b', 'a+b', 'b+d', 'a+b+d', TROP, 'On lit la case à la ligne « Internes », colonne « Pas de sport ».')],
       [{'a': 24, 'b': 36, 'c': 45, 'd': 15}] * 3, delay=60)
