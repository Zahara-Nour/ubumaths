"""Écrit les 13 modèles neufs du groupe « A et B », « A ou B » (objectifs 1 à 5), 3e.

Usage : python3 docs/wip/questions/objectifs-3e-probabilites/g1.py scripts/questions/3e-objectifs-probabilites-et-ou
"""
import sys

from briques_probas_3e import EVENEMENTS, FORME, case, d, distinctes, dossier, err, f, simplifiee, var, variation

modele = dossier(sys.argv[1])
REL = '$P(A\\cup B)+P(A\\cap B)=P(A)+P(B)$'
AB = 'Lors d\'une expérience aléatoire, $A$ et $B$ sont deux évènements tels que'
DOUBLE = 'Les issues communes à A et à B sont comptées deux fois : il faut les retirer une fois.'
AJOUTEE = 'Tu as ajouté la probabilité de « A et B » : elle est déjà comptée deux fois, il faut la retirer.'
DEUX_RETRAITS = 'Tu as retiré « A et B » deux fois : ces issues réalisent « A ou B », on ne les retire qu\'une fois.'
SUR_CENT = 'Tu as donné le nombre pour cent : une probabilité ne dépasse jamais 1.'

# a, b, c, u : P(A), P(B), P(A et B), P(A ou B), en centièmes ou en n-ièmes
V = [var('a', '20..65'), var('b', '20..65'), var('c', '5..30'), var('u', 'eval:a+b-c')]
C = ['c < a-3', 'c < b-3', 'u < 96', 'a != b']
VN = [var('n', '7..20'), var('a', '2..12'), var('b', '2..12'), var('c', '1..6'), var('u', 'eval:a+b-c')]
CN = ['c < a', 'c < b', 'u < n', 'a != b']


def modele1(nom, n, description, variations, tirages, **kw):
    modele(nom, 'Calculer la probabilité de « A ou B » : cas %d' % n, description, EVENEMENTS, '3-033', variations, tirages, **kw)


# --- Objectif 1 : « A ou B », les trois autres connues -------------------------------------------------------------------
H1 = 'Les issues communes à $A$ et à $B$ sont comptées dans $P(A)$ et aussi dans $P(B)$. Que faut-il en faire ?'
E1 = ['On utilise la relation ' + REL + '.', '$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$.']


def union(diviseur):
    q = diviseur
    return [err('{{eval:(a+b)/%s}}' % q, 'Issues communes comptées deux fois', DOUBLE), err('{{eval:(a+b+c)/%s}}' % q, '« A et B » ajoutée', AJOUTEE),
            err('{{eval:(a+b-2*c)/%s}}' % q, '« A et B » retirée deux fois', DEUX_RETRAITS)]


D1 = distinctes('u', 'a+b', 'a+b+c', 'a+b-2*c')
modele1('O1a-probabilites-donnees', 1, 'Les probabilités de A, de B et de « A et B » sont données.',
        [variation(AB + '\n\n- $P(A)=%s$\n- $P(B)=%s$\n- $P(A\\cap B)=%s$\n\n$P(A\\cup B)=?$' % (d('a'), d('b'), d('c')), V,
                   [case('{{eval:(u)/100}}', union('100'))], E1 + ['$P(A\\cup B)=%s+%s-%s=%s$.' % (d('a'), d('b'), d('c'), d('u'))], H1, C + D1),
         variation(AB + '\n\n- $P(A)=%s$\n- $P(B)=%s$\n- $P(A\\cap B)=%s$\n\n%s\n\n$P(A\\cup B)=?$' % (f('a', 'n'), f('b', 'n'), f('c', 'n'), FORME), VN,
                   [case('{{eval:u/n}}', union('n'))], E1 + ['$P(A\\cup B)=%s$.' % f('a+b-c', 'n').replace('{{eval:a+b-c}}', '{{a}}+{{b}}-{{c}}'), '$P(A\\cup B)=%s%s$.' % (f('u', 'n'), simplifiee('u', 'n'))], H1, CN + D1)],
        [{'a': 45, 'b': 38, 'c': 12}, {'n': 15, 'a': 7, 'b': 5, 'c': 2}], delay=60)

INCOMP = 'Deux évènements incompatibles ne se réalisent jamais en même temps. Que vaut alors $P(A\\cap B)$ ?'
PRODUIT = 'Tu as multiplié : pour « A ou B », on additionne les probabilités.'
ZERO = 'C\'est la probabilité que les deux se réalisent en même temps : on demande celle que l\'un ou l\'autre se réalise.'
AUCUN = 'C\'est la probabilité que ni l\'un ni l\'autre ne se réalise.'
VI = [var('a', '8..45'), var('b', '8..45')]
CI = ['a != b', 'a+b != 50'] + distinctes('100*(a+b)', 'a*b')


def incompatibles(intro, question, hint, pourquoi):
    return variation(intro + '\n\n' + question, VI,
                     [case('{{eval:((a+b))/100}}', [err('{{eval:a*b/10000}}', 'Produit', PRODUIT), err('0', '« et » au lieu de « ou »', ZERO), err('{{eval:1-(a+b)/100}}', 'Évènement contraire', AUCUN)])],
                     [pourquoi, 'On additionne donc les deux probabilités, sans rien retirer.', '$%s+%s=%s$.' % (d('a'), d('b'), d('a+b'))], hint, CI)


ROUE = 'La roue peut-elle s\'arrêter à la fois sur les deux couleurs ?'
modele1('O1b-incompatibles', 2, 'Les deux évènements ne peuvent pas se réaliser en même temps.',
        [incompatibles('Lors d\'une expérience aléatoire, $A$ et $B$ sont deux évènements **incompatibles** tels que $P(A)=%s$ et $P(B)=%s$.' % (d('a'), d('b')), '$P(A\\cup B)=?$', INCOMP,
                       '$A$ et $B$ sont incompatibles : ils n\'ont aucune issue commune, donc $P(A\\cap B)=0$.'),
         incompatibles('Une roue de loterie a des secteurs de plusieurs couleurs. Elle s\'arrête sur le rouge avec la probabilité $%s$ et sur le bleu avec la probabilité $%s$.' % (d('a'), d('b')),
                       'La probabilité qu\'elle s\'arrête sur le rouge ou sur le bleu est $?$.', ROUE, 'La roue ne peut pas s\'arrêter à la fois sur le rouge et sur le bleu : aucune issue n\'est commune.'),
         incompatibles('Un distributeur donne une boisson au hasard. Il donne un jus d\'orange avec la probabilité $%s$ et un thé glacé avec la probabilité $%s$.' % (d('a'), d('b')),
                       'La probabilité qu\'il donne un jus d\'orange ou un thé glacé est $?$.', 'Une même boisson peut-elle être à la fois un jus d\'orange et un thé glacé ?',
                       'Une boisson n\'est jamais à la fois un jus d\'orange et un thé glacé : aucune issue n\'est commune.')],
        [{'a': 25, 'b': 32}, {'a': 35, 'b': 22}, {'a': 15, 'b': 28}], delay=45)

GENS = 'Les élèves qui font les deux sont comptés dans les deux pourcentages.'
GD = 'Tu as compté deux fois les élèves qui font les deux.'
modele1('O1c-situation', 3, 'Une situation racontée, avec des pourcentages ou des probabilités.',
        [variation('Dans un collège, ${{a}}\\,\\%$ des élèves font du sport, ${{b}}\\,\\%$ font de la musique et ${{c}}\\,\\%$ font les deux. On choisit un élève au hasard. ' + FORME
                   + '\n\nLa probabilité qu\'il fasse du sport ou de la musique est $?$.', V,
                   [case('{{eval:(u)/100}}', [err('{{eval:(a+b)/100}}', 'Les deux comptés deux fois', GD), err('{{eval:(a+b-2*c)/100}}', '« Les deux » retirés deux fois', 'Les élèves qui font les deux conviennent aussi : on ne les retire qu\'une fois.'), err('{{u}}', 'Nombre pour cent', SUR_CENT)])],
                   ['Les élèves qui font les deux sont comptés dans les deux pourcentages : on les retire une fois.', '${{a}}+{{b}}-{{c}}={{u}}$, donc ${{u}}\\,\\%$ des élèves conviennent.', 'La probabilité est $%s$.' % d('u')], GENS, C + distinctes('u', 'a+b', 'a+b-2*c')),
         variation('D\'après la météo, la probabilité qu\'il pleuve samedi est $%s$, celle qu\'il pleuve dimanche est $%s$, et celle qu\'il pleuve les deux jours est $%s$.\n\nLa probabilité qu\'il pleuve au moins un des deux jours est $?$.' % (d('a'), d('b'), d('c')), V,
                   [case('{{eval:(u)/100}}', [err('{{eval:(a+b)/100}}', 'Les deux jours comptés deux fois', 'Le cas où il pleut les deux jours est compté deux fois : retire-le une fois.'),
                                            err('{{eval:(a+b-2*c)/100}}', 'Un seul jour', 'C\'est la probabilité qu\'il pleuve un seul des deux jours : « au moins un » compte aussi les deux jours.'),
                                            err('{{eval:1-u/100}}', 'Aucun jour', 'C\'est la probabilité qu\'il ne pleuve aucun des deux jours.')])],
                   ['« Au moins un des deux jours » veut dire : samedi **ou** dimanche.', 'Le cas des deux jours est compté deux fois : on le retire une fois.', '$%s+%s-%s=%s$.' % (d('a'), d('b'), d('c'), d('u'))],
                   '« Au moins un des deux jours » : samedi ou dimanche. Quel cas est compté deux fois quand on additionne ?', C + distinctes('u', 'a+b', 'a+b-2*c', '100-u'))],
        [{'a': 45, 'b': 30, 'c': 12}, {'a': 40, 'b': 35, 'c': 22}], delay=75)

# --- Objectif 2 : « A et B », ou A, les autres connues ---------------------------------------------------------------------
H2 = 'Écris la relation ' + REL + ', puis remplace ce que tu connais. Que manque-t-il ?'


def modele2(nom, n, description, variations, tirages, **kw):
    modele(nom, 'Retrouver la probabilité de « A et B » ou de A : cas %d' % n, description, EVENEMENTS, '3-033', variations, tirages, **kw)


SOMME = 'Tu as additionné les deux probabilités sans retirer celle de « A ou B ».'
UNE_SEULE = 'Tu n\'as utilisé qu\'une des deux probabilités : il faut additionner celles de A et de B, puis retirer celle de « A ou B ».'
ENVERS = 'Une probabilité n\'est jamais négative : tu as fait la soustraction à l\'envers.'


def inter(q):
    return [err('{{eval:(a+b)/%s}}' % q, 'Somme seule', SOMME), err('{{eval:(u-a)/%s}}' % q, 'B oublié', UNE_SEULE), err('{{eval:-c/%s}}' % q, 'Soustraction à l\'envers', ENVERS)]


E2 = ['On utilise la relation ' + REL + '.', '$P(A\\cap B)=P(A)+P(B)-P(A\\cup B)$.']
D2 = distinctes('c', 'a+b', 'u-a')
modele2('O2a-a-et-b', 1, 'On cherche la probabilité de « A et B ».',
        [variation(AB + '\n\n- $P(A)=%s$\n- $P(B)=%s$\n- $P(A\\cup B)=%s$\n\n$P(A\\cap B)=?$' % (d('a'), d('b'), d('u')), V,
                   [case('{{eval:(c)/100}}', inter('100'))], E2 + ['$P(A\\cap B)=%s+%s-%s=%s$.' % (d('a'), d('b'), d('u'), d('c'))], H2, C + D2),
         variation(AB + '\n\n- $P(A)=%s$\n- $P(B)=%s$\n- $P(A\\cup B)=%s$\n\n%s\n\n$P(A\\cap B)=?$' % (f('a', 'n'), f('b', 'n'), f('u', 'n'), FORME), VN,
                   [case('{{eval:c/n}}', inter('n'))], E2 + ['$P(A\\cap B)=\\dfrac{ {{a}}+{{b}}-{{u}} }{ {{n}} }$.', '$P(A\\cap B)=%s%s$.' % (f('c', 'n'), simplifiee('c', 'n'))], H2, CN + D2)],
        [{'a': 45, 'b': 38, 'c': 12}, {'n': 15, 'a': 7, 'b': 6, 'c': 2}], delay=60)


def seule(x, y, lx, ly, q):
    """Erreurs quand on cherche P(X) : x connu par y."""
    return [err('{{eval:(u-%s)/%s}}' % (y, q), '« A et B » oubliée', 'Tu as oublié la probabilité de « A et B » : elle s\'ajoute à celle de « A ou B » dans la relation.'),
            err('{{eval:(u-%s-c)/%s}}' % (y, q), '« A et B » retirée', 'Tu as retiré la probabilité de « A et B » : il faut l\'ajouter.'),
            err('{{eval:(u+c)/%s}}' % q, '%s oublié' % ly, 'Tu as oublié de retirer la probabilité de %s.' % ly)]


def cherche(x, y, X, Y, centi=True):
    vs, cs = (V, C) if centi else (VN, CN)
    q = '100' if centi else 'n'
    e = d if centi else (lambda t: f(t, 'n'))
    fin = ['$P(%s)=%s+%s-%s=%s$.' % (X, d('u'), d('c'), d(y), d(x))] if centi else ['$P(%s)=\\dfrac{ {{u}}+{{c}}-{{%s}} }{ {{n}} }$.' % (X, y), '$P(%s)=%s%s$.' % (X, f(x, 'n'), simplifiee(x, 'n'))]
    return variation(AB + '\n\n- $P(%s)=%s$\n- $P(A\\cap B)=%s$\n- $P(A\\cup B)=%s$%s\n\n$P(%s)=?$' % (Y, e(y), e('c'), e('u'), '' if centi else '\n\n' + FORME, X), vs,
                     [case('{{eval:%s/%s}}' % (x, q), seule(x, y, X, Y, q))], ['On utilise la relation ' + REL + '.', '$P(%s)=P(A\\cup B)+P(A\\cap B)-P(%s)$.' % (X, Y)] + fin, H2,
                     cs + ['u-%s-c > 0' % y] + distinctes(x, 'u-' + y, 'u-%s-c' % y, 'u+c'))


modele2('O2b-a-seul', 2, 'On cherche la probabilité de A, ou celle de B.', [cherche('a', 'b', 'A', 'B'), cherche('b', 'a', 'B', 'A'), cherche('a', 'b', 'A', 'B', False)],
        [{'a': 45, 'b': 38, 'c': 12}, {'a': 32, 'b': 47, 'c': 15}, {'n': 15, 'a': 7, 'b': 6, 'c': 2}], delay=75)

modele2('O2c-situation', 3, 'Une situation racontée : « au moins l\'un des deux », « aucun des deux ».',
        [variation('Dans un collège, ${{a}}\\,\\%$ des élèves font du sport, ${{b}}\\,\\%$ font de la musique et ${{u}}\\,\\%$ font au moins l\'un des deux. On choisit un élève au hasard. ' + FORME
                   + '\n\nLa probabilité qu\'il fasse du sport et de la musique est $?$.', V,
                   [case('{{eval:(c)/100}}', [err('{{eval:(a+b)/100}}', 'Somme seule', 'Tu as additionné les deux pourcentages : compare cette somme au pourcentage de ceux qui font au moins l\'un des deux.'),
                                            err('{{eval:(u-a)/100}}', 'Musique seulement', 'Ce sont les élèves qui font de la musique sans faire de sport.'), err('{{c}}', 'Nombre pour cent', SUR_CENT)])],
                   ['En additionnant ${{a}}$ et ${{b}}$, on compte deux fois les élèves qui font les deux.', '${{a}}+{{b}}-{{u}}={{c}}$, donc ${{c}}\\,\\%$ des élèves font les deux.', 'La probabilité est $%s$.' % d('c')],
                   'Additionne les deux pourcentages. Pourquoi trouves-tu plus que le pourcentage de ceux qui font au moins l\'un des deux ?', C + distinctes('c', 'a+b', 'u-a')),
         variation('Dans un village, ${{a}}\\,\\%$ des familles ont un chien, ${{b}}\\,\\%$ ont un chat et ${{z}}\\,\\%$ n\'ont ni chien ni chat. On choisit une famille au hasard. ' + FORME
                   + '\n\nLa probabilité qu\'elle ait un chien et un chat est $?$.', V + [var('z', 'eval:100-u')],
                   [case('{{eval:(c)/100}}', [err('{{eval:(a+b-z)/100}}', 'Le pourcentage donné retiré', 'Le dernier pourcentage est celui des familles qui n\'ont aucun des deux : calcule d\'abord celles qui ont au moins l\'un des deux.'),
                                            err('{{eval:u/100}}', 'Au moins l\'un des deux', 'C\'est la probabilité que la famille ait au moins l\'un des deux animaux.'), err('{{c}}', 'Nombre pour cent', SUR_CENT)])],
                   ['$100-{{z}}={{u}}$, donc ${{u}}\\,\\%$ des familles ont au moins l\'un des deux animaux.', '${{a}}+{{b}}-{{u}}={{c}}$, donc ${{c}}\\,\\%$ des familles ont les deux.', 'La probabilité est $%s$.' % d('c')],
                   'Commence par trouver le pourcentage des familles qui ont au moins l\'un des deux animaux.', C + ['a+b-z > 0'] + distinctes('c', 'a+b-z', 'u'))],
        [{'a': 60, 'b': 35, 'c': 15}, {'a': 45, 'b': 40, 'c': 14}], delay=90)

# --- Objectif 3 : « A ou B, mais pas les deux » -----------------------------------------------------------------------------
H3 = 'Un seul des deux doit se réaliser. Pars de « $A$ ou $B$ », ou compte « $A$ sans $B$ », puis « $B$ sans $A$ ».'


def modele3(nom, n, description, variations, tirages, **kw):
    modele(nom, 'Calculer la probabilité de « A ou B, mais pas les deux » : cas %d' % n, description, EVENEMENTS, '3-033', variations, tirages, **kw)


INCLUS = 'Tu as gardé les issues où les deux se réalisent : ici, elles ne conviennent pas.'
COTE = 'Tu as compté un seul côté : ajoute l\'autre.'


def exclusif(q):
    return [err('{{eval:(a+b-c)/%s}}' % q, '« ou » ordinaire', INCLUS), err('{{eval:(a+b)/%s}}' % q, 'Somme seule', 'Les issues communes sont comptées deux fois, alors qu\'elles ne conviennent pas.'), err('{{eval:(a-c)/%s}}' % q, 'Un seul côté', COTE)]


DX = distinctes('a+b-2*c', 'a+b-c', 'a+b', 'a-c')
modele3('O3a-probabilites-donnees', 1, 'Les probabilités de A, de B et de « A et B » sont données.',
        [variation(AB + '\n\n- $P(A)=%s$\n- $P(B)=%s$\n- $P(A\\cap B)=%s$\n\nLa probabilité que $A$ ou $B$ se réalise, **mais pas les deux**, est égale à $?$.' % (d('a'), d('b'), d('c')), V,
                   [case('{{eval:((a+b-2*c))/100}}', exclusif('100'))], ['$A$ se réalise sans $B$ avec la probabilité $%s-%s=%s$.' % (d('a'), d('c'), d('a-c')), '$B$ se réalise sans $A$ avec la probabilité $%s-%s=%s$.' % (d('b'), d('c'), d('b-c')),
                                                                       'On additionne les deux résultats, ce qui donne $%s+%s=%s$.' % (d('a-c'), d('b-c'), d('a+b-2*c'))], H3, C + DX),
         variation('Parmi les clients d\'un café, ${{a}}\\,\\%$ prennent une boisson chaude, ${{b}}\\,\\%$ prennent une pâtisserie et ${{c}}\\,\\%$ prennent les deux. On choisit un client au hasard. ' + FORME
                   + '\n\nLa probabilité qu\'il prenne une boisson chaude ou une pâtisserie, **mais pas les deux**, est $?$.', V,
                   [case('{{eval:((a+b-2*c))/100}}', exclusif('100'))], ['Clients qui prennent seulement une boisson chaude : ${{a}}-{{c}}={{eval:a-c}}$, en pourcentage.', 'Clients qui prennent seulement une pâtisserie : ${{b}}-{{c}}={{eval:b-c}}$, en pourcentage.',
                                                                       '${{eval:a-c}}+{{eval:b-c}}={{eval:a+b-2*c}}$, donc la probabilité est $%s$.' % d('a+b-2*c')],
                   'Combien de clients, sur cent, prennent seulement une boisson chaude ? Et seulement une pâtisserie ?', C + DX)],
        [{'a': 45, 'b': 38, 'c': 12}, {'a': 55, 'b': 32, 'c': 17}], delay=75)

CARTES = 'On tire au hasard une carte parmi ${{n}}$ cartes numérotées de $1$ à ${{n}}$. ' + FORME + '\n\n'
BOULES = 'Une urne contient ${{r}}$ boules rouges, numérotées de $1$ à ${{r}}$, et ${{v}}$ boules vertes, numérotées de $1$ à ${{v}}$. On tire une boule au hasard. ' + FORME + '\n\n'
# cartes : a multiples de p, b multiples de q, c multiples des deux ; boules : a rouges, b paires, c rouges et paires
VM = [var('n', '20..40'), var('p', '2|3'), var('q', '3|5|7'), var('a', 'eval:floor(n/p)'), var('b', 'eval:floor(n/q)'), var('c', 'eval:floor(n/(p*q))')]
CM = ['p != q', 'c > 0']
VB = [var('r', '5..12'), var('v', '5..12'), var('n', 'eval:r+v'), var('a', 'eval:r'), var('c', 'eval:floor(r/2)'), var('b', 'eval:floor(r/2)+floor(v/2)')]
CB = ['r != v']
M6 = 'Parmi les ${{n}}$ cartes, ${{a}}$ portent un multiple de ${{p}}$ et ${{b}}$ un multiple de ${{q}}$.'
MC = '{{if:c==1|Une seule carte porte|${{c}}$ cartes portent}} un multiple des deux à la fois{{if:c==1| (le numéro ${{eval:p*q}}$)|}}.'
B6 = 'Il y a ${{n}}$ boules en tout : ${{r}}$ sont rouges et ${{b}}$ portent un numéro pair.'
BC = 'Parmi les boules rouges, ${{c}}$ portent un numéro pair.'


def fin(haut):
    return 'La probabilité est $%s%s$.' % (f(haut, 'n'), simplifiee(haut, 'n'))


modele3('O3b-issues-a-compter', 2, 'Il faut compter les issues.',
        [variation(CARTES + 'La probabilité que le numéro soit un multiple de ${{p}}$ ou un multiple de ${{q}}$, **mais pas les deux**, est $?$.', VM, [case('{{eval:(a+b-2*c)/n}}', exclusif('n'))],
                   [M6, MC, 'On les retire des deux côtés, et il reste $({{a}}-{{c}})+({{b}}-{{c}})={{eval:a+b-2*c}}$ cartes.', fin('a+b-2*c')], 'Écris les multiples de ${{p}}$, puis ceux de ${{q}}$. Barre les numéros qui sont dans les deux listes.', CM + DX),
         variation(BOULES + 'La probabilité qu\'elle soit rouge ou porte un numéro pair, **mais pas les deux**, est $?$.', VB, [case('{{eval:(a+b-2*c)/n}}', exclusif('n'))],
                   ['Les boules rouges à numéro impair conviennent : il y en a ${{r}}-{{c}}={{eval:r-c}}$.', 'Les boules vertes à numéro pair conviennent aussi : il y en a ${{eval:b-c}}$.',
                    'Cela fait ${{eval:r-c}}+{{eval:b-c}}={{eval:a+b-2*c}}$ boules sur ${{n}}$.', fin('a+b-2*c')], 'Quelles boules rouges conviennent ? Quelles boules vertes conviennent ?', CB + DX)],
        [{'n': 30, 'p': 2, 'q': 3}, {'r': 8, 'v': 6}], delay=90)

# --- Objectif 4 : en comptant les issues --------------------------------------------------------------------------------------


def modele4(nom, n, description, variations, tirages, **kw):
    modele(nom, 'Compter les issues de « A et B » ou de « A ou B » : cas %d' % n, description, EVENEMENTS, '3-033', variations, tirages, **kw)


OU_ET = 'Tu as compté les issues qui réalisent l\'un ou l\'autre : ici, il faut les deux en même temps.'
ET_OU = 'Tu as compté les issues qui réalisent les deux à la fois : avec « ou », une seule condition suffit.'
UNE = 'Tu as tenu compte d\'une seule des deux conditions.'
NB = 'Tu as donné le nombre d\'issues qui conviennent : divise-le par le nombre total d\'issues.'
OU_X = 'Tu as écarté les issues qui réalisent les deux conditions : avec « ou », elles conviennent aussi.'


def et():
    return [case('{{eval:c/n}}', [err('{{eval:(a+b-c)/n}}', '« ou » au lieu de « et »', OU_ET), err('{{eval:a/n}}', 'Une seule condition', UNE), err('{{c}}', 'Nombre d\'issues', NB)])]


def ou():
    return [case('{{eval:(a+b-c)/n}}', [err('{{eval:(a+b)/n}}', 'Issues communes comptées deux fois', 'Tu as compté deux fois les issues qui réalisent les deux conditions.'), err('{{eval:c/n}}', '« et » au lieu de « ou »', ET_OU), err('{{eval:(a+b-2*c)/n}}', '« ou » exclusif', OU_X)])]


DE, DO = distinctes('c', 'a+b-c', 'a', 'n*c'), distinctes('a+b-c', 'a+b', 'c', 'a+b-2*c')
# dé à n faces : A pair, B au moins s
VD = [var('h', '4|5|6|10'), var('n', 'eval:2*h'), var('s', '3..14'), var('a', 'eval:h'), var('b', 'eval:n-s+1'), var('c', 'eval:h-floor((s-1)/2)')]
CD = ['b > 2', 'c > 1', 'c < h']
DEP = 'On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. ' + FORME + '\n\n'
HE = '« Et » : les deux conditions doivent être vraies en même temps. Écris la liste des issues qui conviennent.'
HO = '« Ou » : au moins une des deux conditions doit être vraie. Compte chaque issue une seule fois.'
modele4('O4a-et', 1, '« A et B » : les deux conditions à la fois.',
        [variation(DEP + 'La probabilité d\'obtenir un nombre pair **et** supérieur ou égal à ${{s}}$ est $?$.', VD, et(),
                   ['On cherche les nombres pairs, de ${{s}}$ à ${{n}}$ compris : le plus petit est ${{eval:n-2*c+2}}$ et le plus grand est ${{n}}$.', 'Il y en a ${{c}}$ sur ${{n}}$ faces.', fin('c')], HE, CD + DE),
         variation(CARTES + 'La probabilité que le numéro soit un multiple de ${{p}}$ **et** un multiple de ${{q}}$ est $?$.', VM, et(),
                   ['Un multiple de ${{p}}$ et de ${{q}}$ est un multiple de ${{eval:p*q}}$.', 'De $1$ à ${{n}}$, il y en a ${{c}}$, {{if:c==1|et c\'est ${{eval:p*q}}$|et le plus grand est ${{eval:p*q*c}}$}}.', fin('c')], HE, CM + DE),
         variation(BOULES + 'La probabilité qu\'elle soit rouge **et** porte un numéro pair est $?$.', VB, et(),
                   ['Parmi les ${{r}}$ boules rouges, celles à numéro pair vont de $2$ à ${{eval:2*c}}$ compris : il y en a ${{c}}$.', 'Il y a ${{r}}+{{v}}={{n}}$ boules en tout.', fin('c')], HE, CB + DE)],
        [{'h': 6, 's': 8}, {'n': 30, 'p': 2, 'q': 5}, {'r': 8, 'v': 6}], delay=75)
modele4('O4b-ou', 2, '« A ou B » : au moins une des deux conditions.',
        [variation(DEP + 'La probabilité d\'obtenir un nombre pair **ou** supérieur ou égal à ${{s}}$ est $?$.', VD, ou(),
                   ['Il y a ${{h}}$ nombres pairs, et ${{b}}$ nombres de ${{s}}$ à ${{n}}$.', 'Parmi eux, ${{c}}$ sont dans les deux listes : on ne les compte qu\'une fois.', '${{a}}+{{b}}-{{c}}={{eval:a+b-c}}$ faces conviennent.', fin('a+b-c')], HO, CD + DO),
         variation(CARTES + 'La probabilité que le numéro soit un multiple de ${{p}}$ **ou** un multiple de ${{q}}$ est $?$.', VM, ou(),
                   [M6, MC, '${{a}}+{{b}}-{{c}}={{eval:a+b-c}}$ cartes conviennent.', fin('a+b-c')], HO, CM + DO),
         variation(BOULES + 'La probabilité qu\'elle soit rouge **ou** porte un numéro pair est $?$.', VB, ou(),
                   ['Toutes les boules rouges conviennent : il y en a ${{r}}$.', 'Il faut ajouter les boules vertes à numéro pair : il y en a ${{eval:b-c}}$.', 'Cela fait ${{r}}+{{eval:b-c}}={{eval:a+b-c}}$ boules sur ${{n}}$.', fin('a+b-c')], HO, CB + DO)],
        [{'h': 6, 's': 8}, {'n': 30, 'p': 2, 'q': 5}, {'r': 8, 'v': 6}], delay=90)

# --- Objectif 5 : dans un tableau d'effectifs -----------------------------------------------------------------------------------


def modele5(nom, n, description, variations, tirages, **kw):
    modele(nom, 'Lire la probabilité de « A et B » ou de « A ou B » dans un tableau : cas %d' % n, description, EVENEMENTS, '3-033', variations, tirages, **kw)


W = [var(x, '8..40') for x in 'pqrs'] + [var('n', 'eval:p+q+r+s')]
COLLEGE = dict(intro='On a relevé comment les élèves d\'un club viennent à l\'entrainement.', li=['Filles', 'Garçons'], co=['Vélo', 'Bus'], tirage='On choisit un élève du club au hasard.',
               et='que ce soit une fille **et** qu\'elle vienne à vélo', ou='que ce soit une fille **ou** un élève qui vient à vélo', A='les filles', B='les élèves qui viennent à vélo', AB='les filles qui viennent à vélo', P='comptées')
LIVRES = dict(intro='Une bibliothèque a classé ses livres selon leur genre et leur format.', li=['Romans', 'BD'], co=['Poche', 'Grand'], tirage='On choisit un livre au hasard.',
              et='que ce soit un roman **et** qu\'il soit en format de poche', ou='que ce soit un roman **ou** un livre de poche', A='les romans', B='les livres de poche', AB='les romans de poche', P='comptés')
VELOS = dict(intro='Un magasin a relevé le type et l\'état de ses vélos.', li=['Ville', 'VTT'], co=['Neufs', 'Occasion'], tirage='On choisit un vélo du magasin au hasard.',
             et='que ce soit un vélo de ville **et** qu\'il soit neuf', ou='que ce soit un vélo de ville **ou** un vélo neuf', A='les vélos de ville', B='les vélos neufs', AB='les vélos de ville neufs', P='comptés')


def croise(c, masquer=''):
    return '```tableau-croise\nlignes: %s\ncolonnes: %s\n%s = {{p}} ; {{q}}\n%s = {{r}} ; {{s}}\n%s```' % (' ; '.join(c['li']), ' ; '.join(c['co']), c['li'][0], c['li'][1], masquer and 'masquer: %s\n' % masquer)


def enonce5(c, quoi, masquer=''):
    return '%s\n\n%s\n\n%s %s\n\nLa probabilité %s est $?$.' % (c['intro'], croise(c, masquer), c['tirage'], FORME, c[quoi])


def et5(c, masquer='', avant=(), hint=None):
    return variation(enonce5(c, 'et', masquer), W,
                     [case('{{eval:p/n}}', [err('{{eval:p/(p+q)}}', 'Divisé par le total de la ligne', 'Tu as divisé par le total de la ligne : on choisit parmi tous, divise par le total général.'),
                                            err('{{eval:p/(p+r)}}', 'Divisé par le total de la colonne', 'Tu as divisé par le total de la colonne : on choisit parmi tous, divise par le total général.'),
                                            err('{{eval:(p+q)/n}}', 'Toute la ligne', 'Tu as compté %s : il faut aussi la seconde condition.' % c['A'])])],
                     list(avant) + ['%s sont dans une seule case du tableau : il y en a ${{p}}$.' % (c['AB'][0].upper() + c['AB'][1:]), 'Le total général est ${{n}}$.', fin('p')],
                     hint or 'Quelle case du tableau remplit les deux conditions ? Parmi combien choisit-on ?', ['q != r'] + distinctes('p*(p+q)', '(p+q)*(p+q)', 'p*n') + distinctes('p*(p+r)', '(p+q)*(p+r)', 'p*n'))


def ou5(c, masquer='', avant=(), hint=None):
    return variation(enonce5(c, 'ou', masquer), W,
                     [case('{{eval:(p+q+r)/n}}', [err('{{eval:(2*p+q+r)/n}}', 'Case commune comptée deux fois', 'Tu as additionné deux totaux : %s sont %s deux fois.' % (c['AB'], c['P'])),
                                                  err('{{eval:p/n}}', '« et » au lieu de « ou »', 'Tu as compté seulement %s : avec « ou », une seule condition suffit.' % c['AB']),
                                                  err('{{eval:(q+r)/n}}', '« ou » exclusif', 'Tu as oublié %s : avec « ou », ceux qui remplissent les deux conditions conviennent aussi.' % c['AB'])])],
                     list(avant) + ['On prend toute la ligne « %s », puis l\'autre case de la colonne « %s ».' % (c['li'][0], c['co'][0]), '${{p}}+{{q}}+{{r}}={{eval:p+q+r}}$, et le total général est ${{n}}$.', fin('p+q+r')],
                     hint or 'Entoure toutes les cases qui remplissent au moins une des deux conditions, chacune une seule fois.', ['p != q+r'])


modele5('O5a-et', 1, '« A et B » : une seule case convient.', [et5(c) for c in (COLLEGE, LIVRES, VELOS)],
        [{'p': 12, 'q': 15, 'r': 18, 's': 15}, {'p': 20, 'q': 16, 'r': 24, 's': 20}, {'p': 10, 'q': 25, 'r': 15, 's': 30}], delay=60)
modele5('O5b-ou', 2, '« A ou B » : trois cases conviennent.', [ou5(c) for c in (COLLEGE, LIVRES, VELOS)],
        [{'p': 12, 'q': 15, 'r': 18, 's': 15}, {'p': 20, 'q': 16, 'r': 24, 's': 20}, {'p': 10, 'q': 25, 'r': 15, 's': 30}], delay=75)


def manque(c, i, j):
    return '%s/%s' % (c['li'][i], c['co'][j])


HM = 'Retrouve d\'abord le nombre caché, avec les totaux.'
modele5('O5c-case-cachee', 3, 'Une case du tableau est à retrouver d\'abord.',
        [et5(COLLEGE, manque(COLLEGE, 0, 0), ['La case cachée se retrouve avec le total de sa ligne : ${{eval:p+q}}-{{q}}={{p}}$.'], HM),
         ou5(LIVRES, manque(LIVRES, 1, 0), ['La case cachée se retrouve avec le total de sa colonne : ${{eval:p+r}}-{{p}}={{r}}$.'], HM),
         ou5(VELOS, manque(VELOS, 0, 1), ['La case cachée se retrouve avec le total de sa ligne : ${{eval:p+q}}-{{p}}={{q}}$.'], HM)],
        [{'p': 12, 'q': 15, 'r': 18, 's': 15}, {'p': 20, 'q': 16, 'r': 24, 's': 20}, {'p': 10, 'q': 25, 'r': 15, 's': 30}], delay=90)
