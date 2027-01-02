"""Écrit les 11 modèles neufs du groupe « Diviser un nombre décimal » (objectifs 10 à 14).

Usage : python3 docs/wip/questions/objectifs-6e-division/g3.py scripts/questions/6e-objectifs-division-decimale
"""
import sys

from division6e import DECIMALE, P_DECIMALE, distinctes, ev, groupe, pb, posee, vs

modele = groupe(sys.argv[1], DECIMALE, P_DECIMALE)
d = lambda x: ev(x, 'd')  # noqa: E731
VIRGULE = 'Tu as oublié la virgule au quotient.'
RANG = 'Ta virgule est décalée d\'un rang : vérifie en multipliant ton quotient par ${{d}}$.'

# --- Objectif 10 : de tête --------------------------------------------------------------------------------------------------
T10 = 'Diviser de tête un nombre décimal : cas %d'
modele('O10a-plus-grand-que-un', T10 % 1, 'Le quotient est plus grand que 1.',
       [pb('$$%s\\div{{d}}=?$$' % d('d*Q/10'), [(d('Q/10'), [('{{Q}}', 'Virgule oubliée', VIRGULE), (d('Q/100'), 'Virgule décalée', RANG), (d('a+d*b/10'), 'Partie décimale pas divisée', 'Divise aussi les dixièmes par ${{d}}$.')])],
           vs(d='2..4', a='1..9', b='1..4', Q='eval:10*a+b'), ['On partage les unités, puis les dixièmes : $%s\\div{{d}}={{a}}$ unités, et $%s$ dixièmes partagés en ${{d}}$ donnent ${{b}}$ dixièmes.' % (ev('d*a'), ev('d*b')), '$%s\\div{{d}}=%s$' % (d('d*Q/10'), d('Q/10'))],
           'Divise la partie entière, puis les dixièmes.', ['d*b <= 9', 'd*a >= 4'])], consigne='Calcule.', delay=30)
modele('O10b-centiemes', T10 % 2, 'Un nombre de centièmes.',
       [pb('$$%s\\div{{d}}=?$$' % d('d*Q/100'), [(d('Q/100'), [(d('Q/10'), 'Virgule décalée', 'Ce sont des centièmes que tu partages : le quotient est aussi un nombre de centièmes.'), ('{{Q}}', 'Virgule oubliée', VIRGULE)])],
           vs(d='2..9', Q='2..9'), ['$%s$, c\'est $%s$ centièmes.' % (d('d*Q/100'), ev('d*Q')), '$%s\\div{{d}}={{Q}}$ : le quotient est ${{Q}}$ centièmes.' % ev('d*Q'), '$%s\\div{{d}}=%s$' % (d('d*Q/100'), d('Q/100'))],
           'Combien de centièmes y a-t-il dans $%s$ ?' % d('d*Q/100'), ['d*Q >= 10', 'mod(d*Q,10) != 0'])], consigne='Calcule.', delay=30)

# --- Objectif 11 : continuer après la virgule --------------------------------------------------------------------------------
T11 = 'Diviser un nombre entier et continuer après la virgule : cas %d'
POSE = 'Pose et effectue la division. Continue après la virgule jusqu\'à ce que le reste soit nul.'


def verifier(x, q):
    return 'On vérifie : ${{d}}\\times%s=%s$.' % (q, x)


modele('O11a-cas-1', T11 % 1, 'Le dividende est plus grand que le diviseur.',
       [posee(POSE, '{{N}}', [(d('N/d'), [(ev('floor(N/d)'), 'Quotient entier', 'Il reste quelque chose : place la virgule et continue.'), (d('floor(N/d)+mod(N,d)/10'), 'Reste écrit après la virgule', 'Le reste n\'est pas la partie décimale : change-le en dixièmes et continue.')])],
              vs(d='4|5|8', N='21..199'), ['Après le chiffre des unités, il reste ${{r}}$ : on place la virgule au quotient, on ajoute un zéro au dividende et on continue.'.replace('{{r}}', ev('mod(N,d)')), '${{N}}\\div{{d}}=%s$' % d('N/d'), verifier('{{N}}', d('N/d'))],
              'Le reste n\'est pas nul : combien de dixièmes cela fait-il ?', ['mod(N,d) != 0'], decimal=True)], delay=180)
modele('O11b-cas-2', T11 % 2, 'Le dividende est plus petit que le diviseur.',
       [posee(POSE, '{{N}}', [(d('N/d'), [(d('10*N/d'), 'Zéro des unités oublié', 'Le quotient est plus petit que $1$ : il commence par un zéro.')])],
              vs(d='4|5|8', N='1..7'), ['${{N}}$ est plus petit que ${{d}}$ : le quotient commence par $0$, puis la virgule.', '${{N}}\\div{{d}}=%s$' % d('N/d'), verifier('{{N}}', d('N/d'))],
              'Combien de fois ${{d}}$ tient-il dans ${{N}}$ ? Écris ce chiffre, puis la virgule.', ['N < d', 'mod(N,d) != 0'], decimal=True)], delay=150)

# --- Objectif 12 : dividende décimal --------------------------------------------------------------------------------------------
T12 = 'Diviser un nombre décimal par un nombre entier : cas %d'
H12 = 'Divise d\'abord la partie entière ; place la virgule au quotient quand tu abaisses le chiffre des dixièmes.'


def decimale(x, q, erreurs, etape, hint, conditions, **v):
    return posee(POSE, d(x), [(d(q), erreurs)], vs(**v), [etape, '$%s\\div{{d}}=%s$' % (d(x), d(q)), verifier(d(x), d(q))], hint, conditions, decimal=True)


modele('O12a-cas-1', T12 % 1, 'La division s\'arrête aux centièmes, sans zéro au quotient.',
       [decimale('d*Q/100', 'Q/100', [('{{Q}}', 'Virgule oubliée', VIRGULE), (d('Q/10'), 'Virgule décalée', RANG)], 'On place la virgule au quotient au moment d\'abaisser le chiffre des dixièmes.', H12, ['mod(d*Q,10) != 0'],
                 d='3..9', a='1..9', b='1..9', c='1..9', Q='eval:100*a+10*b+c')], delay=180)
ZERO = 'Il manque un zéro au quotient : quand ${{d}}$ ne tient pas dans le nombre, on écrit $0$ avant d\'abaisser le chiffre suivant.'
modele('O12b-cas-2', T12 % 2, 'Un zéro au quotient.',
       [decimale('d*Q/100', 'Q/100', [(d('a+c/10'), 'Zéro oublié', ZERO)], '${{d}}$ ne tient pas dans le chiffre des dixièmes : on écrit $0$ au quotient, puis on abaisse le chiffre des centièmes.', H12, ['d*c >= 10', 'mod(d*Q,10) != 0'], d='3..9', a='1..9', c='2..9', Q='eval:100*a+c'),
        decimale('d*Q/100', 'Q/100', [(d('Q/10'), 'Zéro des unités oublié', 'Le quotient est plus petit que $1$ : il commence par un zéro.')], '${{d}}$ ne tient pas dans la partie entière : le quotient commence par $0$, puis la virgule.', 'Combien de fois ${{d}}$ tient-il dans la partie entière ? Écris ce chiffre au quotient.', ['mod(d*Q,10) != 0', 'd*Q >= 100'], d='3..9', Q='23..98!m(10)')], delay=180)
modele('O12c-cas-3', T12 % 3, 'Des zéros à ajouter au dividende.',
       [decimale('T/10', 'T/d/10', [(d('floor(T/d)/10'), 'Arrêtée aux dixièmes', 'Il reste quelque chose : ajoute un zéro au dividende et continue.'), (d('floor(T/d)/10+mod(T,d)/100'), 'Reste écrit à la suite', 'Le reste ne s\'écrit pas au quotient : ajoute un zéro au dividende et continue.')],
                 'Après les dixièmes, il reste $%s$ : on ajoute un zéro au dividende et on continue.' % ev('mod(T,d)'), 'Un nombre décimal ne change pas quand on ajoute des zéros à droite, après la virgule.', ['mod(T,d) != 0', 'mod(100*T,d) == 0'], d='4|5|8', T='51..399!m(10)')], delay=180)

# --- Objectif 13 : valeur arrondie ----------------------------------------------------------------------------------------------
T13 = 'Donner la valeur arrondie d\'un quotient : cas %d'
RANGS = [('à l\'unité', 1, 'dixièmes', '20..199'), ('au dixième', 10, 'centièmes', '11..99'), ('au centième', 100, 'millièmes', '4..59')]


def arrondi(rang, haut):
    nom, p, suivant, n = rang
    t, h = 'floor(%d*n/d)' % p, 'mod(floor(%d*n/d),10)' % (10 * p)
    bas, sup, long = d('%s/%d' % (t, p)), d('(%s+1)/%d' % (t, p)), d('floor(%d*n/d)/%d' % (10 * p, 10 * p))
    faux = [(bas, 'Chiffres coupés', 'Tu as coupé les chiffres : pour arrondir, regarde le chiffre des %s.' % suivant)] if haut else [(sup, 'Arrondi au-dessus', 'Le chiffre des %s est plus petit que $5$ : on n\'arrondit pas au-dessus.' % suivant)]
    return pb('La valeur de ${{n}}\\div{{d}}$ arrondie %s est $?$.' % nom, [(sup if haut else bas, faux + [(long, 'Un chiffre de trop', 'Ce nombre a un chiffre de trop : on demande une valeur arrondie %s.' % nom)])], vs(d='3|6|7|9', n=n),
              ['On calcule jusqu\'aux %s : ${{n}}\\div{{d}}=%s\\ldots$' % (suivant, long), 'Le chiffre des %s est $%s$ : on arrondit au-%s.' % (suivant, ev(h), 'dessus' if haut else 'dessous'), 'La valeur arrondie %s est $%s$.' % (nom, sup if haut else bas)],
              'Calcule un chiffre de plus que demandé : c\'est lui qui dit comment arrondir.', ['mod(1000*n,d) != 0', '%s %s 5' % (h, '>=' if haut else '<'), 'mod(%s%s,10) != 0' % (t, '+1' if haut else ''), '%s != 0' % h, 'n > d'])


modele('O13a-cas-1', T13 % 1, 'On arrondit au-dessus.', [arrondi(r, True) for r in RANGS], delay=150)
modele('O13b-cas-2', T13 % 2, 'On arrondit au-dessous.', [arrondi(r, False) for r in RANGS], delay=150)

# --- Objectif 14 : nombre qui manque --------------------------------------------------------------------------------------------
T14 = 'Trouver le nombre qui manque dans une division : cas %d'
modele('O14a-dividende', T14 % 1, 'Le nombre divisé manque.',
       [pb('$$?\\div{{d}}=%s$$' % d('Q/10'), [(d('d*Q/10'), [(d('Q/10/d'), 'Division au lieu d\'une multiplication', 'Le nombre cherché est plus grand que le quotient : multiplie.'), (d('Q/10+d'), 'Addition', 'Le contraire d\'une division est une multiplication, pas une addition.')])],
           vs(d='2|4|5|8', Q='11..99!m(10)'), ['Pour défaire une division par ${{d}}$, on multiplie par ${{d}}$.', '$%s\\times{{d}}=%s$' % (d('Q/10'), d('d*Q/10')), 'On vérifie : $%s\\div{{d}}=%s$.' % (d('d*Q/10'), d('Q/10'))], 'Quelle opération défait une division par ${{d}}$ ?')], consigne='Complète.', delay=45)
modele('O14b-diviseur', T14 % 2, 'Le diviseur manque.',
       [pb('$${{x}}\\div?=%s$$' % d('Q/10'), [('{{d}}', [(d('x*Q/10'), 'Multiplication', 'Le nombre cherché multiplié par le quotient doit redonner ${{x}}$.'), (d('x-Q/10'), 'Soustraction', 'On cherche combien de fois le quotient tient dans ${{x}}$, pas une différence.')])],
           vs(d='2..8', Q='11..65!m(10)', x='eval:d*Q/10'), ['On cherche par quel nombre multiplier $%s$ pour obtenir ${{x}}$.' % d('Q/10'), '$%s\\times{{d}}={{x}}$, donc ${{x}}\\div{{d}}=%s$.' % (d('Q/10'), d('Q/10'))], 'Combien de fois $%s$ tient-il dans ${{x}}$ ?' % d('Q/10'), ['mod(d*Q,10) == 0', *distinctes('d', 'x-Q/10')])], consigne='Complète.', delay=45)
