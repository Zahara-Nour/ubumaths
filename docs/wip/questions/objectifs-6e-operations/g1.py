"""Écrit les 13 modèles neufs du groupe « Additionner et soustraire » (objectifs 1 à 5).

Usage : python3 docs/wip/questions/objectifs-6e-operations/g1.py scripts/questions/6e-objectifs-operations-additionner
"""
import sys

from operations6e import ADDITION, CALCULE, COMPLETE, SOUSTRACTION, ZEROS, E, c, cocher, d, groupe, pb, prix, qcm, vs

plus = groupe(sys.argv[1], ADDITION, '6-114')
moins = groupe(sys.argv[1], SOUSTRACTION, '6-198')
HP = 'Pose l\'opération : la virgule sous la virgule, les unités sous les unités.'
ALIGNE = 'Aligne les virgules, pas les derniers chiffres : les unités s\'ajoutent aux unités.'
SEPARE = 'Tu as ajouté les parties décimales comme des nombres entiers : les dixièmes s\'ajoutent aux dixièmes.'

# A = a,p (dixièmes) ; B = b,qr (centièmes) ; tout est compté en centièmes
AB = dict(a='11..39', p='3..9', b='2..9', q='1..9', r='1..9')
A, B = '100*a+10*p', '100*b+10*q+r'
SOMME = '100*a+100*b+10*p+10*q+r'
RETENUE = ['p+q >= 10', 'p+10*q+r < 100']


def erreurs_somme():
    return [(c('10*a+p+%s' % B), 'Derniers chiffres alignés', ALIGNE), (c('100*a+100*b+p+10*q+r'), 'Parties décimales ajoutées comme des entiers', SEPARE),
            (c(SOMME + '-100'), 'Retenue oubliée', 'Tu as oublié la retenue : dix dixièmes font une unité.')]


def etapes_somme(x, y):
    return ['On écrit $%s$ avec deux chiffres après la virgule : $%s$.' % (c(A), prix(A)), 'On aligne les virgules et on ajoute, sans oublier la retenue.', '$%s+%s=%s$' % (x, y, c(SOMME))]


# --- Objectif 1 : additionner -------------------------------------------------------------------------------------------------
T1 = 'Additionner deux nombres décimaux : cas %d'


def somme(x, y):
    return pb('$$%s+%s=?$$' % (x, y), [(c(SOMME), erreurs_somme())], vs(**AB), etapes_somme(x, y), HP, RETENUE)


plus('O1a-cas-1', T1 % 1, 'Pas le même nombre de chiffres après la virgule, avec une retenue.', [somme(c(A), c(B)), somme(c(B), c(A))], consigne=CALCULE, delay=90)


def entier(x, y, b, k):
    """`k` : 10 (dixièmes) ou 100 (centièmes)."""
    s = '(%d*n+%s)/%d' % (k, b, k)
    return pb('$$%s+%s=?$$' % (x, y), [(d(s), [(d('(n+%s)/%d' % (b, k)), 'Entier placé sous les décimales', 'Les unités de ${{n}}$ s\'ajoutent aux unités de l\'autre nombre, pas à ses derniers chiffres.'),
                                                (d('%d*n+%s' % (k, b)), 'Virgule oubliée', 'Tu as oublié la virgule dans le résultat.')])], vs(n='12..89!m(10)', b='2..9', q='1..9', r='1..9'),
              ['${{n}}$ n\'a pas de partie décimale : on ajoute les unités aux unités.', '${{n}}+{{b}}=%s$, et la partie décimale ne change pas.' % d('n+b'), '$%s+%s=%s$' % (x, y, d(s))],
              'Où est le chiffre des unités de ${{n}}$ ?')


DIX, CENT = '10*b+q', '100*b+10*q+r'
plus('O1b-cas-2', T1 % 2, 'Un nombre entier et un nombre décimal.', [entier('{{n}}', c(CENT), CENT, 100), entier(d('(%s)/10' % DIX), '{{n}}', DIX, 10)], consigne=CALCULE, delay=60)

# --- Objectif 2 : soustraire ---------------------------------------------------------------------------------------------------
T2 = 'Soustraire deux nombres décimaux : cas %d'


def difference(x, y, r, erreurs, variables, etape, conditions, hint):
    return pb('$$%s-%s=?$$' % (x, y), [(c(r), [(c(e), n, m) for e, n, m in erreurs])], variables, [etape, '$%s-%s=%s$' % (x, y, c(r)), 'On vérifie : $%s+%s=%s$.' % (c(r), y, x)], hint, conditions)


HD = 'Écris les deux nombres avec deux chiffres après la virgule, puis pose la soustraction.'
RET = 'Une retenue est oubliée : vérifie en ajoutant ton résultat à $%s$.'
D = '100*a+10*p-100*b-10*q-r'
moins('O2a-cas-1', T2 % 1, 'Il manque un chiffre au premier nombre.',
      [difference(c(A), c(B), D, [('100*a+10*p-100*b-10*q+r', 'Dernier chiffre abaissé', 'Au-dessus du ${{r}}$, il y a un zéro : il faut calculer $10-{{r}}$, pas recopier ${{r}}$.'),
                                  ('100*a-100*b+10*q+r-p', 'Parties décimales soustraites comme des entiers', 'Tu as soustrait les parties entières, puis les parties décimales à part, dans le mauvais sens.'), (D + '+100', 'Retenue oubliée', RET % c(B))],
                  vs(a='5..19', p='1..8', b='1..9', q='2..9', r='1..9'), 'On écrit $%s$ avec deux chiffres après la virgule : $%s$.' % (c(A), prix(A)), ['a >= b+2', 'q >= p'], HD)], consigne=CALCULE, delay=120)
N = '100*n-100*b-10*q-r'
moins('O2b-cas-2', T2 % 2, 'Un nombre entier moins un nombre décimal.',
      [difference('{{n}}', c(B), N, [('100*n-100*b+10*q+r', 'Partie décimale recopiée', 'Tu as soustrait seulement la partie entière, puis recopié la partie décimale.'), (N + '+100', 'Retenue oubliée', RET % c(B)),
                                     (N + '+10', 'Retenue oubliée', RET % c(B))],
                  vs(n='12..29!m(10)', b='2..9', q='1..9', r='1..9'), 'On écrit ${{n}}$ avec deux chiffres après la virgule : $%s$.' % prix('100*n'), ['n >= b+2'], HD)], consigne=CALCULE, delay=120)
Z = '100*a+p-100*b-10*q-r'
moins('O2c-cas-3', T2 % 3, 'Un zéro aux dixièmes du premier nombre.',
      [difference(c('100*a+p'), c(B), Z, [('100*a-100*b+10*q+r-p', 'Petit chiffre retiré du grand', 'Dans chaque colonne, tu as retiré le plus petit chiffre du plus grand : c\'est toujours le deuxième nombre que l\'on retire.'), (Z + '+100', 'Retenue oubliée', RET % c(B)),
                                          (Z + '+10', 'Retenue oubliée', RET % c(B))],
                  vs(a='4..19', p='1..8', b='1..9', q='1..9', r='2..9'), 'Il y a $0$ dixième en haut : il faut une retenue pour les centièmes, puis une autre pour les dixièmes.', ['a >= b+2', 'r > p'],
                  'Pose la soustraction. Il te faudra deux retenues.')], consigne=CALCULE, delay=120)

# --- Objectif 3 : regrouper ------------------------------------------------------------------------------------------------------
T3 = 'Choisir les nombres à regrouper dans une somme : cas %d'
H3 = 'Quels sont les deux nombres dont la somme est un nombre entier ?'


def regrouper(x, y, z, k, variables, conditions, ordre, message):
    f = {n: d('(%s)/%d' % (e, k)) for n, e in (('x', x), ('y', y), ('z', z))}
    s = d('(%s+%s)/%d' % (x, y, k))
    return cocher('On veut calculer vite $%s$. Coche les deux nombres à additionner en premier.' % '+'.join(f[n] for n in ordre), ['$%s$' % f[n] for n in 'xyz'], [('Nombre qui ne complète pas', message.replace('§', f['z']))], variables,
                  ['$%s+%s=%s$ est un nombre entier : on additionne d\'abord ces deux nombres.' % (f['x'], f['y'], s), 'Il reste un calcul facile à faire de tête, $%s+%s=%s$.' % (s, f['z'], d('(%s+%s+%s)/%d' % (x, y, z, k)))], H3, conditions)


V3 = vs(a='1..9', b='1..9', u='1..9', m='1..9', t='1..9')
X, Y, W = '10*a+u', '10*b+10-u', '10*m+t'
M3 = 'Avec $§$, la somme n\'est pas un nombre entier : regarde les dixièmes.'
C3 = ['t != u', 't != 10-u', 'a != b']
plus('O3a-cas-1', T3 % 1, 'Deux nombres dont les dixièmes se complètent.', [regrouper(X, Y, W, 10, V3, C3, o, M3) for o in ('xzy', 'zxy', 'yzx')], delay=45)
# Piège : les centièmes de Z complètent ceux de X, pas ses dixièmes
X, Y, W = '100*a+10*p+u', '100*b+10*(9-p)+10-u', '100*m+10*t+10-u'
V3 = vs(a='1..9', b='1..9', m='1..9', p='1..8', t='1..9', u='1..9')
plus('O3b-cas-2', T3 % 2, 'Deux nombres dont les centièmes et les dixièmes se complètent.',
     [regrouper(X, Y, W, 100, V3, ['t != 9-p', 't != p', 'mod(%s+%s,100) != 0' % (Y, W)], o, 'Avec $§$, la somme n\'est pas un nombre entier : regarde les dixièmes et les centièmes.') for o in ('xzy', 'zxy', 'yzx')], delay=60)

# --- Objectif 4 : compenser --------------------------------------------------------------------------------------------------------
T4 = 'Remplacer un calcul par un calcul plus simple : cas %d'
NOMS = ['Ajouter trop, puis retirer', 'Ajouter trop, puis ajouter encore', 'Retirer trop, puis rajouter', 'Retirer trop, puis retirer encore']
V4 = dict(x='41..98!m(10)', k='2..4', m='1..2')


def compenser(signe, juste, messages, etapes, hint):
    x, y, z = d('x/10'), d('k-m/10'), d('m/10')
    opts = ['$%s%s{{k}}%s%s$' % (x, s, t, z) for s, t in ('+-', '++', '-+', '--')]
    return qcm('Le calcul qui donne le même résultat que $%s%s%s$ est :' % (x, signe, y), opts, juste, {i: (NOMS[i], m) for i, m in messages.items()}, vs(**V4),
               [e.replace('§y', y).replace('§z', z) for e in etapes] + ['$%s%s%s=%s$' % (x, signe, y, d('x/10%s(k-m/10)' % signe))], hint)


PARTI = 'Regarde le signe du calcul de départ : %s ou %s ?'
plus('O4a-cas-1', T4 % 1, 'Une addition.',
     [compenser('+', 0, {1: 'En ajoutant ${{k}}$, on ajoute déjà trop : il ne faut pas ajouter encore.', 2: PARTI % ('ajouter', 'retirer'), 3: PARTI % ('ajouter', 'retirer')}, ['$§y={{k}}-§z$. En ajoutant ${{k}}$, on ajoute $§z$ de trop, donc on retire $§z$.'],
                'Si tu ajoutes ${{k}}$, as-tu ajouté trop ou pas assez ?')], delay=45)
moins('O4b-cas-2', T4 % 2, 'Une soustraction.',
      [compenser('-', 2, {3: 'En retirant ${{k}}$, on retire déjà trop : il ne faut pas retirer encore.', 0: PARTI % ('ajouter', 'retirer'), 1: PARTI % ('ajouter', 'retirer')}, ['$§y={{k}}-§z$. En retirant ${{k}}$, on retire $§z$ de trop, donc on rajoute $§z$.'],
                 'Si tu retires ${{k}}$, as-tu retiré trop ou pas assez ?')], delay=45)


def completer(s, t, verbe, autre):
    x, y = d('x/10'), c('100*k-m')
    return pb('$$%s%s%s=%s%s{{k}}%s?$$' % (x, s, y, x, s, t), [(c('m'), [(d('m/10'), 'Dixièmes au lieu de centièmes', 'Compte en centièmes : ${{k}}$, c\'est $%s$ centièmes.' % d('100*k')), ('{{m}}', 'Virgule oubliée', 'L\'écart entre $%s$ et ${{k}}$ est plus petit que $1$.' % y)])],
              vs(x='61..198!m(10)', k='2..5', m='1..4'), ['$%s={{k}}-%s$' % (y, c('m')), 'On %s ${{k}}$, c\'est $%s$ de trop, donc on %s $%s$.' % (verbe, c('m'), autre, c('m'))], 'Combien manque-t-il à $%s$ pour faire ${{k}}$ ?' % y)


plus('O4c-completer', 'Compléter un calcul avec un nombre rond', 'Trouver ce qu\'il faut retirer ou rajouter.', [completer('+', '-', 'ajoute', 'retire'), completer('-', '+', 'retire', 'rajoute')], consigne=COMPLETE, delay=45)

# --- Objectif 5 : problèmes ----------------------------------------------------------------------------------------------------------
T5 = 'Résoudre un problème d\'addition et de soustraction : cas %d'


def ajouter(enonce, conclusion, x, y):
    return pb(enonce.replace('§x', x).replace('§y', y), [(c(SOMME), erreurs_somme())], vs(**AB), ['On cherche le total : on ajoute les deux nombres.', '$%s+%s=%s$' % (x, y, c(SOMME)), conclusion % c(SOMME)], 'Le résultat sera-t-il plus grand ou plus petit que $%s$ ?' % x, RETENUE)


plus('O5a-cas-1', T5 % 1, 'Une addition.',
     [ajouter('Une valise pèse $§x~\\unit{kg}$. Léa y ajoute des livres qui pèsent $§y~\\unit{kg}$.\n\nLa valise pèse maintenant $?~\\unit{kg}$.', 'La valise pèse $%s~\\unit{kg}$.', c(A), c(B)),
      ajouter('À vélo, Noé fait $§x~\\unit{km}$ le matin et $§y~\\unit{km}$ l\'après-midi.\n\nIl fait $?~\\unit{km}$ en tout.', 'Noé fait $%s~\\unit{km}$ en tout.', c(A), c(B)),
      ajouter('Un jeu coûte $§x' + E + '$ et un carnet coûte $§y' + E + '$.\n\nIls coûtent $?$ euros en tout.', 'Ils coûtent $%s$ euros en tout.', prix(A), prix(B))], delay=120, options=ZEROS)


def de_plus(enonce, conclusion, x, y):
    return pb(enonce.replace('§x', x).replace('§y', y), [(c(D), [(c('100*a+10*p+100*b+10*q+r'), 'Addition', 'Les mots « de plus » ne disent pas toujours d\'ajouter : ici, on cherche le plus petit des deux nombres.'),
                                                                 (c('100*a+10*p-100*b-10*q+r'), 'Dernier chiffre abaissé', 'C\'est bien une soustraction, mais il y a un zéro au-dessus du ${{r}}$ : pose-la avec deux chiffres après la virgule.'),
                                                                 (c(D + '+100'), 'Retenue oubliée', 'C\'est bien une soustraction, mais une retenue est oubliée.')])],
              vs(a='5..19', p='1..8', b='1..4', q='2..9', r='1..9'), ['On cherche le plus petit des deux nombres : on soustrait.', '$%s-%s=%s$' % (x, y, c(D)), conclusion % c(D)], 'Fais un dessin : lequel des deux est le plus grand ?', ['a >= b+2', 'q >= p'])


moins('O5b-cas-2', T5 % 2, 'L\'énoncé dit « de plus », mais il faut soustraire.',
      [de_plus('Le sac de Léo pèse $§x~\\unit{kg}$. Il pèse $§y~\\unit{kg}$ de plus que celui d\'Inès.\n\nLe sac d\'Inès pèse $?~\\unit{kg}$.', 'Le sac d\'Inès pèse $%s~\\unit{kg}$.', c(A), c(B)),
       de_plus('Un ruban rouge mesure $§x~\\unit{m}$. Il mesure $§y~\\unit{m}$ de plus que le ruban bleu.\n\nLe ruban bleu mesure $?~\\unit{m}$.', 'Le ruban bleu mesure $%s~\\unit{m}$.', c(A), c(B)),
       de_plus('Un livre coûte $§x' + E + '$. Il coûte $§y' + E + '$ de plus qu\'un cahier.\n\nLe cahier coûte $?$ euros.', 'Le cahier coûte $%s$ euros.', prix(A), prix(B))], delay=120, options=ZEROS)


def monnaie(enonce):
    x, y = prix('10*x'), prix('5*y')
    s = '10*x+5*y'
    return pb(enonce.replace('§x', x).replace('§y', y), [(c('100*t-(%s)' % s), [(c(s), 'Dernière étape oubliée', 'C\'est le prix des deux objets : il reste à trouver la monnaie rendue.'), (c('100*t-10*x'), 'Deuxième objet oublié', 'Tu as oublié de payer le deuxième objet.'),
                                                                               (c('100*t-(%s)+100' % s), 'Retenue oubliée', 'Une retenue est oubliée : vérifie en ajoutant ton résultat au prix total.')])],
              vs(t='20|50', x='52..139!m(10)', y='21..119!m(2)'), ['Prix des deux objets : $%s+%s=%s$ euros.' % (x, y, prix(s)), 'Monnaie rendue : ${{t}}-%s=%s$ euros.' % (prix(s), prix('100*t-(%s)' % s))], 'Combien coûtent les deux objets ensemble ?',
              ['%s < 100*t-100' % s, 'mod(%s,100) != 0' % s, '%s > 1000' % s])


moins('O5c-cas-3', T5 % 3, 'Deux achats, puis la monnaie rendue.',
      [monnaie('Léa achète un livre à $§x' + E + '$ et un stylo à $§y' + E + '$. Elle paie avec un billet de ${{t}}$ euros.\n\nOn lui rend $?$ euros.'),
       monnaie('Malik achète un gâteau à $§x' + E + '$ et du pain à $§y' + E + '$. Il paie avec un billet de ${{t}}$ euros.\n\nOn lui rend $?$ euros.')], delay=150, options=ZEROS)
