"""Écrit les 12 modèles neufs du groupe « Problèmes avec des nombres décimaux » (objectifs 15 à 19).

Usage : python3 docs/wip/questions/objectifs-6e-division/g4.py scripts/questions/6e-objectifs-division-problemes
"""
import sys

from division6e import DECIMALE, P_PB_DECIMALE, distinctes, ev, groupe, pb, qcm, vs

modele = groupe(sys.argv[1], DECIMALE, P_PB_DECIMALE)
d = lambda x: ev(x, 'd')  # noqa: E731
d2 = lambda x: ev(x, 'd2')  # noqa: E731
E = '~\\unit{€}'

# --- Objectif 15 : multiplier ou diviser -------------------------------------------------------------------------------------
T15 = 'Choisir entre multiplier et diviser : cas %d'
NOMS = ['Division', 'Multiplication', 'Division dans le mauvais sens', 'Addition']
H15 = 'Le résultat sera-t-il plus grand ou plus petit que le prix donné ?'


def choisir(enonce, a, b, juste, messages, variables, etapes, conditions=None, hint=H15):
    return qcm(enonce, ['$%s\\div%s$' % (a, b), '$%s\\times%s$' % (a, b), '$%s\\div%s$' % (b, a), '$%s+%s$' % (a, b)], juste, {i: (NOMS[i], m) for i, m in messages.items()}, variables, etapes, hint, conditions)


PLUS = 'Ajouter un prix et une quantité n\'a pas de sens.'
V15 = dict(n='3..8', p='105..495!m(10)', T='eval:n*p')


def prix_unitaire(debut, fin):
    return choisir(debut % d2('T/100') + '\n\n' + fin, d2('T/100'), '{{n}}', 0, {1: 'Multiplier donnerait un prix plus grand que le prix total.', 2: 'On partage le prix total : c\'est lui que l\'on divise.', 3: PLUS}, vs(**V15),
                   ['On partage le prix total en ${{n}}$ parts égales : $%s\\div{{n}}=%s$.' % (d2('T/100'), d2('p/100'))])


modele('O15a-cas-1', T15 % 1, 'Le prix d\'un seul objet.',
       [prix_unitaire('${{n}}$ cahiers identiques coûtent $%s' + E + '$.', 'Le calcul qui donne le prix d\'un cahier est :'), prix_unitaire('Léa paie $%s' + E + '$ pour ${{n}}$ tickets de bus au même prix.', 'Le calcul qui donne le prix d\'un ticket est :'),
        prix_unitaire('Un lot de ${{n}}$ yaourts identiques coûte $%s' + E + '$.', 'Le calcul qui donne le prix d\'un yaourt est :')], delay=45)


def prix_total(debut, fin, un):
    return choisir(debut % d2('p/100') + '\n\n' + fin, d2('p/100'), '{{n}}', 1, {0: 'Diviser donnerait un prix plus petit que celui %s.' % un, 2: 'Diviser une quantité par un prix ne donne pas un prix.', 3: PLUS}, vs(**V15),
                   ['Le même prix est répété ${{n}}$ fois : $%s\\times{{n}}=%s$.' % (d2('p/100'), d2('T/100'))])


modele('O15b-cas-2', T15 % 2, 'Le prix de plusieurs objets.',
       [prix_total('Un cahier coûte $%s' + E + '$.', 'Le calcul qui donne le prix de ${{n}}$ cahiers identiques est :', 'd\'un cahier'), prix_total('Un mètre de ruban coûte $%s' + E + '$.', 'Le calcul qui donne le prix de ${{n}}$ mètres de ruban est :', 'd\'un mètre'),
        prix_total('Un kilogramme de pommes coûte $%s' + E + '$.', 'Le calcul qui donne le prix de ${{n}}$ kilogrammes de pommes est :', 'd\'un kilogramme')], delay=45)


def quantite(debut, fin, unite):
    return choisir(debut % d2('T/10') + '\n\n' + fin, d2('T/10'), '{{p}}', 0, {1: 'Multiplier deux prix ne donne pas une quantité.', 2: 'On cherche combien de fois le prix %s tient dans le prix payé : c\'est le prix payé que l\'on divise.' % unite, 3: 'Ajouter deux prix donne un prix, pas une quantité.'},
                   vs(p='3..9', Q='12..68!m(10)', T='eval:p*Q'), ['On cherche combien de fois ${{p}}$ euros tiennent dans $%s$ euros : $%s\\div{{p}}=%s$.' % (d2('T/10'), d2('T/10'), d('Q/10'))], hint='Combien de fois le prix %s tient-il dans le prix payé ?' % unite)


modele('O15c-cas-3', T15 % 3, 'La quantité achetée.',
       [quantite('Un tissu coûte ${{p}}' + E + '$ le mètre. Léo paie $%s' + E + '$.', 'Le calcul qui donne la longueur de tissu achetée, en mètres, est :', 'd\'un mètre'),
        quantite('Un fromage coûte ${{p}}' + E + '$ le kilogramme. Inès en achète pour $%s' + E + '$.', 'Le calcul qui donne la masse de fromage achetée, en kilogrammes, est :', 'd\'un kilogramme')], delay=45)

# --- Objectif 16 : quelle division ----------------------------------------------------------------------------------------------
T16 = 'Choisir la division qui convient à la situation : cas %d'
OPTIONS = ['la division euclidienne, car ce qui reste ne se partage pas', 'la division décimale, car ce qui reste se partage encore', 'la division euclidienne, car la division décimale ne s\'arrête pas', 'la division décimale, car on ne garde jamais de reste']
N16 = ['Euclidienne, reste non partageable', 'Décimale, reste partageable', 'Euclidienne, mauvaise raison', 'Décimale, mauvaise raison']
H16 = 'Imagine ce qui reste après la division : peut-on encore le couper en parts égales ?'
V16 = dict(n='4|5|8', S='21..79')


def laquelle(debut, but, juste, reste, etape, suite, n='4|5|8'):
    autre = 1 - juste
    m = {autre: reste, 2: 'Ici la division décimale s\'arrête. Regarde plutôt si ce qui reste peut se partager.', 3: 'Dans certaines situations on garde un reste. Regarde plutôt si celui-ci peut se partager.'}
    return qcm(debut + '\n\n' + but + ', on choisit :', OPTIONS, juste, {i: (N16[i], x) for i, x in m.items()}, vs(**{**V16, 'n': n}), [etape, suite], H16, ['mod(S,n) != 0'], melanger=True)


EU = '${{S}}=({{n}}\\times%s)+%s$' % (ev('floor(S/n)'), ev('mod(S,n)'))
DE = '${{S}}\\div{{n}}=%s$' % d('S/n')
modele('O16a-cas-1', T16 % 1, 'Ce qui reste ne se partage pas.',
       [laquelle('${{S}}$ élèves forment des équipes de ${{n}}$.', 'Pour trouver le nombre d\'équipes complètes', 0, 'On ne coupe pas un élève en morceaux.', 'On ne coupe pas un élève : on garde un reste, avec la division euclidienne.', EU + ' : $%s$ équipes complètes.' % ev('floor(S/n)')),
        laquelle('On distribue ${{S}}$ cartes à ${{n}}$ joueurs, autant à chacun.', 'Pour trouver le nombre de cartes de chaque joueur', 0, 'On ne coupe pas une carte en morceaux.', 'On ne coupe pas une carte : on garde un reste, avec la division euclidienne.', EU + ' : chaque joueur reçoit $%s$ cartes.' % ev('floor(S/n)')),
        laquelle('${{S}}$ livres sont rangés dans des cartons de ${{n}}$ livres.', 'Pour trouver le nombre de cartons pleins', 0, 'On ne coupe pas un livre en morceaux.', 'On ne coupe pas un livre : on garde un reste, avec la division euclidienne.', EU + ' : $%s$ cartons pleins.' % ev('floor(S/n)'))], delay=60)
modele('O16b-cas-2', T16 % 2, 'Ce qui reste se partage encore.',
       [laquelle('${{n}}$ amis se partagent ${{S}}' + E + '$ en parts égales.', 'Pour trouver la part de chacun', 1, 'Un euro se partage en centimes.', 'Un euro se partage en centimes : on continue après la virgule, avec la division décimale.', DE + ' : chacun reçoit $%s$ euros.' % d2('S/n'), n='4|5'),
        laquelle('On coupe une corde de ${{S}}~\\unit{m}$ en ${{n}}$ morceaux de même longueur.', 'Pour trouver la longueur d\'un morceau', 1, 'Un mètre se partage en centimètres.', 'Un mètre se partage en centimètres : on continue après la virgule, avec la division décimale.', DE + ' : un morceau mesure $%s$ mètres.' % d('S/n')),
        laquelle('On verse ${{S}}~\\unit{L}$ d\'eau dans ${{n}}$ seaux, autant dans chacun.', 'Pour trouver le volume d\'eau d\'un seau', 1, 'Un litre se partage en centilitres.', 'Un litre se partage en centilitres : on continue après la virgule, avec la division décimale.', DE + ' : un seau contient $%s$ litres.' % d('S/n'))], delay=60)

MOTS = {'L': 'Vérifie ta conversion : un litre vaut cent centilitres.', 'm': 'Vérifie ta conversion : un mètre vaut cent centimètres.', 'kg': 'Vérifie ta conversion : un kilogramme vaut mille grammes.'}

# --- Objectif 17 : valeur d'une part ------------------------------------------------------------------------------------------------
T17 = 'Calculer la valeur d\'une part : cas %d'
H17 = 'On partage en ${{n}}$ parts égales : quelle opération donne une part ?'


def part(enonce, conclusion, prix=False):
    f = d2 if prix else d
    return pb(enonce.replace('§', f('n*Q/100')), [(d('Q/100'), [(d('Q/10'), 'Virgule décalée', 'Ta virgule est décalée d\'un rang : multiplie ton résultat par ${{n}}$ pour vérifier.'), (d('n*n*Q/100'), 'Multiplication', 'Tu as multiplié : une part est plus petite que le tout, on divise.')])],
              vs(n='3..9', Q='112..695!m(10)'), ['On partage en ${{n}}$ parts égales : on divise par ${{n}}$.', '$%s\\div{{n}}=%s$' % (f('n*Q/100'), f('Q/100')), conclusion % f('Q/100')], H17, ['mod(n*Q,10) != 0'])


modele('O17a-cas-1', T17 % 1, 'Tout est dans la même unité.',
       [part('${{n}}$ places de cinéma au même prix coûtent $§' + E + '$.\n\nUne place coûte $?' + E + '$.', 'Une place coûte $%s' + E + '$.', True),
        part('On coupe une corde de $§~\\unit{m}$ en ${{n}}$ morceaux de même longueur.\n\nUn morceau mesure $?~\\unit{m}$.', 'Un morceau mesure $%s~\\unit{m}$.'),
        part('On partage $§~\\unit{kg}$ de farine dans ${{n}}$ sacs, autant dans chacun.\n\nUn sac contient $?~\\unit{kg}$ de farine.', 'Un sac contient $%s~\\unit{kg}$ de farine.')], delay=150)


def convertie(enonce, grand, petit, k, conclusion, n, X):
    juste = d('X*%d/10/n' % k)
    return pb(enonce, [(juste, [(d('X/10/n'), 'Pas de conversion', 'Tu as gardé l\'unité de l\'énoncé : convertis avant de diviser.'), (d('X*%d/100/n' % k), 'Conversion fausse', MOTS[grand])])],
              vs(n=n, X=X), ['On convertit d\'abord : $%s~\\unit{%s}=%s~\\unit{%s}$.' % (d('X/10'), grand, ev('X*%d' % (k // 10)), petit), 'On partage en ${{n}}$ parts égales : $%s\\div{{n}}=%s$.' % (ev('X*%d' % (k // 10)), juste), conclusion % juste],
              'Écris d\'abord la quantité dans l\'unité demandée.', ['mod(X*%d,n) == 0' % (k * 10), 'mod(X,10) != 0', 'mod(1000*X,n) == 0'])


modele('O17b-cas-2', T17 % 2, 'Une conversion avant de partager.',
       [convertie('On verse $%s~\\unit{L}$ de jus dans ${{n}}$ verres, autant dans chacun.\n\nUn verre contient $?~\\unit{cL}$ de jus.' % d('X/10'), 'L', 'cL', 100, 'Un verre contient $%s~\\unit{cL}$ de jus.', '4|5|8', '11..25'),
        convertie('On coupe un ruban de $%s~\\unit{m}$ en ${{n}}$ morceaux de même longueur.\n\nUn morceau mesure $?~\\unit{cm}$.' % d('X/10'), 'm', 'cm', 100, 'Un morceau mesure $%s~\\unit{cm}$.', '4|5|8', '12..48'),
        convertie('On partage $%s~\\unit{kg}$ de sucre dans ${{n}}$ bocaux, autant dans chacun.\n\nUn bocal contient $?~\\unit{g}$ de sucre.' % d('X/10'), 'kg', 'g', 1000, 'Un bocal contient $%s~\\unit{g}$ de sucre.', '4|5|8', '12..38')], delay=150)

# --- Objectif 18 : nombre de parts ----------------------------------------------------------------------------------------------------
T18 = 'Calculer un nombre de parts ou une quantité achetée : cas %d'


def achat(enonce, u, conclusion):
    return pb(enonce % d2('p*Q/10'), [(d('Q/10'), [('{{Q}}', 'Virgule oubliée', 'Tu as oublié la virgule : multiplie ton résultat par ${{p}}$ pour vérifier.'), (d('p*p*Q/10'), 'Multiplication', 'Tu as multiplié : on cherche combien de fois ${{p}}$ euros tiennent dans le prix payé.')])],
              vs(p='3..9', Q='12..68!m(10)'), ['On cherche combien de fois ${{p}}$ euros tiennent dans $%s$ euros : on divise.' % d2('p*Q/10'), '$%s\\div{{p}}=%s$' % (d2('p*Q/10'), d('Q/10')), conclusion % d('Q/10')], 'Combien de fois le prix d\'un %s tient-il dans le prix payé ?' % u, ['mod(p*Q,10) != 0'])


modele('O18a-cas-1', T18 % 1, 'Une quantité achetée à partir du prix payé.',
       [achat('Un tissu coûte ${{p}}' + E + '$ le mètre. Léo en achète pour $%s' + E + '$.\n\nIl achète $?~\\unit{m}$ de tissu.', 'mètre', 'Il achète $%s~\\unit{m}$ de tissu.'),
        achat('Un fromage coûte ${{p}}' + E + '$ le kilogramme. Inès en achète pour $%s' + E + '$.\n\nElle achète $?~\\unit{kg}$ de fromage.', 'kilogramme', 'Elle achète $%s~\\unit{kg}$ de fromage.')], delay=120)


def remplir(enonce, grand, petit, k, x, c, conclusion):
    """`K` demi-parts, K impair : la dernière part est une moitié."""
    total = 'c*K/2'
    return pb(enonce % d('%s/%d' % (total, k)), [(d('K/2'), [(ev('(K-1)/2'), 'Partie entière seulement', 'Il en reste assez pour une partie de plus : continue la division après la virgule.'), (d('K/20'), 'Conversion fausse', MOTS[grand])])],
              vs(c=c, K='5..15'), ['On convertit : $%s~\\unit{%s}=%s~\\unit{%s}$.' % (d('%s/%d' % (total, k)), grand, ev(total), petit), '$%s\\div{{c}}=%s$ : on obtient $%s$ %s.' % (ev(total), d('K/2'), ev('(K-1)/2'), conclusion)],
              'Écris les deux quantités dans la même unité, puis cherche combien de fois l\'une tient dans l\'autre.', ['mod(K,2) == 1'])


modele('O18b-cas-2', T18 % 2, 'Un nombre de parts, la dernière incomplète.',
       [remplir('Une bouteille contient $%s~\\unit{L}$ de jus. On remplit des verres de ${{c}}~\\unit{cL}$.\n\nLe jus remplit exactement $?$ verres (nombre décimal).', 'L', 'cL', 100, 'verres', '20', 'verres pleins et la moitié d\'un verre'),
        remplir('Un rouleau contient $%s~\\unit{m}$ de ruban. Un nœud demande ${{c}}~\\unit{cm}$ de ruban.\n\nLe rouleau correspond exactement à $?$ nœuds (nombre décimal).', 'm', 'cm', 100, 'nœuds', '20|40|60|80', 'nœuds entiers et la moitié d\'un nœud'),
        remplir('Un sac contient $%s~\\unit{kg}$ de farine. Un gâteau demande ${{c}}~\\unit{g}$ de farine.\n\nLe sac correspond exactement à $?$ gâteaux (nombre décimal).', 'kg', 'g', 1000, 'gâteaux', '200|400', 'gâteaux entiers et la moitié d\'un gâteau')], delay=150)

# --- Objectif 19 : arrondir selon la situation -------------------------------------------------------------------------------------------
T19 = 'Arrondir le résultat d\'un partage : cas %d'


def borne(k, haut, signe):
    """Partie gardée t = floor(k·n/d) et chiffre suivant h ; `signe` : condition sur h."""
    return 'floor(%d*n/d)' % k, 'mod(floor(%d*n/d),10) %s' % (10 * k, signe)


def situation(enonce, k, haut, signe, nom, message, etape, conclusion, hint, n, dd='3|6|7|9', prix=False):
    t, h = borne(k, haut, signe)
    f = d2 if prix else d
    bas, sup = d('%s/%d' % (t, k)), d('(%s+1)/%d' % (t, k))
    juste, faux = (sup, bas) if haut else (bas, sup)
    bon = f('(%s%s)/%d' % (t, '+1' if haut else '', k))
    return pb(enonce, [(juste, [(faux, nom, message)])], vs(d=dd, n=n), ['${{n}}\\div{{d}}=%s\\ldots$' % d('floor(%d*n/d)/%d' % (100 * k, 100 * k)), etape, conclusion % bon], hint,
              ['mod(1000*n,d) != 0', h, 'mod(%s%s,10) != 0' % (t, '+1' if haut else '')])


PROCHE = 'Regarde le chiffre juste après celui qu\'on garde : à partir de $5$, on arrondit au-dessus.'
HP = 'On cherche la valeur la plus proche : quel chiffre faut-il regarder ?'
modele('O19a-cas-1', T19 % 1, 'Au plus proche.',
       [situation('Un paquet de ${{d}}$ biscuits identiques pèse ${{n}}~\\unit{g}$.\n\nLa masse d\'un biscuit, arrondie au gramme, est $?~\\unit{g}$.', 1, True, '>= 5', 'Chiffres coupés', PROCHE, 'Le chiffre des dixièmes est au moins $5$ : la valeur la plus proche est au-dessus.', 'Un biscuit pèse environ $%s~\\unit{g}$.', HP, '60..200'),
        situation('En ${{d}}$ jours, une plante a grandi de ${{n}}~\\unit{mm}$, autant chaque jour.\n\nElle a grandi chaque jour de $?~\\unit{mm}$ (arrondi au dixième).', 10, False, '< 5', 'Arrondi au-dessus', PROCHE, 'Le chiffre des centièmes est plus petit que $5$ : la valeur la plus proche est au-dessous.', 'Elle a grandi d\'environ $%s~\\unit{mm}$ chaque jour.', HP, '11..80')], delay=150)
modele('O19b-cas-2', T19 % 2, 'Au-dessous, pour ne pas dépasser.',
       [situation('Dans un ruban de ${{n}}~\\unit{cm}$, on coupe ${{d}}$ morceaux de même longueur, les plus longs possible. Leur longueur est un nombre entier de centimètres.\n\nUn morceau mesure $?~\\unit{cm}$.', 1, False, '>= 5', 'Ruban trop court', 'Avec cette longueur, le ruban est trop court : multiplie par ${{d}}$ pour le voir.', 'Un centimètre de plus par morceau, et le ruban serait trop court : on garde la partie entière.', 'Un morceau mesure $%s~\\unit{cm}$.', 'Avec la longueur que tu choisis, le ruban suffit-il ?', '50..250'),
        situation('Un club a ${{n}}' + E + '$ pour acheter ${{d}}$ ballons au même prix.\n\nUn ballon peut coûter au plus $?' + E + '$ (au centime près).', 100, False, '>= 5', 'Budget dépassé', 'À ce prix, le club dépasse son budget : multiplie par ${{d}}$ pour le voir.', 'Un centime de plus par ballon, et le club dépasserait son budget : on garde deux chiffres après la virgule, sans arrondir au-dessus.', 'Un ballon peut coûter au plus $%s' + E + '$.', 'Avec le prix que tu choisis, le club a-t-il assez d\'argent ?', '40..140', prix=True)], delay=150)
modele('O19c-cas-3', T19 % 3, 'Au-dessus, pour qu\'il ne manque rien.',
       [situation('${{d}}$ amis achètent un cadeau à ${{n}}' + E + '$. Chacun donne la même somme.\n\nPour payer le cadeau, chacun doit donner au moins $?' + E + '$ (au centime près).', 100, True, '< 5', 'Il manque des centimes', 'Avec cette somme, il manque quelques centimes : multiplie par ${{d}}$ pour le voir.', 'En gardant seulement deux chiffres après la virgule, il manquerait des centimes : on ajoute un centime.', 'Chacun doit donner au moins $%s' + E + '$.', 'Avec la somme que tu choisis, le cadeau est-il payé ?', '20..95', prix=True),
        situation('Noé veut finir un livre de ${{n}}$ pages en ${{d}}$ jours. Il lit chaque jour le même nombre entier de pages.\n\nIl doit lire au moins $?$ pages par jour.', 1, True, '< 5', 'Livre pas fini', 'À ce rythme, le livre n\'est pas fini : multiplie par ${{d}}$ pour le voir.', 'Avec seulement la partie entière, il resterait des pages à lire : on ajoute une page par jour.', 'Il doit lire au moins $%s$ pages par jour.', 'Avec le nombre de pages que tu choisis, le livre est-il fini ?', '80..250')], delay=150)
