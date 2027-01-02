"""Écrit les 13 modèles neufs du groupe « Contrôler et résoudre » (objectifs 13 à 18).

Usage : python3 docs/wip/questions/objectifs-6e-operations/g3.py scripts/questions/6e-objectifs-operations-resoudre
"""
import sys

from operations6e import GRANDEUR, MULTIPLICATION, ZEROS, E, c, d, distinctes, ev, groupe, mille, pb, prix, qcm, vs
from operations6e import d6

grandeur = groupe(sys.argv[1], GRANDEUR, '6-119')
probleme = groupe(sys.argv[1], MULTIPLICATION, '6-120')

# --- Objectif 13 : ordre de grandeur ------------------------------------------------------------------------------------------------
T13 = 'Donner un ordre de grandeur : cas %d'
H13 = 'Remplace chaque nombre par un nombre rond proche, facile à calculer de tête.'


def ordre(calcul, options, erreurs, variables, rond, conditions):
    return qcm('Un ordre de grandeur de $%s$ est :' % calcul, ['$%s$' % o for o in options], 0, erreurs, variables, ['On remplace chaque nombre par un nombre rond proche.', '$%s=%s$' % (rond, options[0]), 'Donc $%s$ est proche de $%s$.' % (calcul, options[0])], H13, conditions, melanger=True)


PETIT, GRAND = 'Ce nombre est dix fois trop petit : calcule $%s$.', 'Ce nombre est dix fois trop grand : calcule $%s$.'


def produit(x, k):
    """x proche de k·m, y proche de n."""
    rond = ev('%d*m' % k) + '\\times{{n}}'
    return ordre('%s\\times%s' % (x, d('(10*n+s)/10')), [mille('%d*m*n' % k), mille('%d*m*n' % (k // 10)), mille('%d*m*n' % (10 * k)), ev('%d*m+n' % k)],
                 {1: ('Dix fois trop petit', PETIT % rond), 2: ('Dix fois trop grand', GRAND % rond), 3: ('Addition', 'C\'est un ordre de grandeur de la somme : ici, on multiplie.')},
                 vs(m='2..9', n='3..9', s='1..2', t='3..14'), rond, ['mod(t,10) != 0'])


grandeur('O13a-cas-1', T13 % 1, 'Un produit.', [produit(d('(100*m-t)/10'), 10), produit(d('(1000*m-t)/10'), 100)], delay=45)
X13 = d('(1000*m-t)/10')
S13, D13 = '100*m+10*n', '100*m-100*n'
R1, R2 = ev('100*m') + '+' + ev('10*n'), ev('100*m') + '-' + ev('100*n')
grandeur('O13b-cas-2', T13 % 2, 'Une somme ou une différence.',
         [ordre('%s+%s' % (X13, d('(100*n+s)/10')), [mille(S13), mille('10*m+n'), mille('1000*m+100*n'), mille('100*m+100*n')],
                {1: ('Dix fois trop petit', PETIT % R1), 2: ('Dix fois trop grand', GRAND % R1), 3: ('Dizaines prises pour des centaines', 'Le deuxième nombre est proche de $%s$, pas de $%s$.' % (ev('10*n'), ev('100*n')))}, vs(m='2..7', n='2..8', s='3..19', t='3..19'), R1, ['mod(t,10) != 0', 'mod(s,10) != 0']),
          ordre('%s-%s' % (X13, d('(1000*n+s)/10')), [mille(D13), mille('10*m-10*n'), mille('1000*m-1000*n'), mille('100*m+100*n')],
                {1: ('Dix fois trop petit', PETIT % R2), 2: ('Dix fois trop grand', GRAND % R2), 3: ('Addition', 'C\'est un ordre de grandeur de la somme : ici, on soustrait.')}, vs(m='5..9', n='1..6', s='3..19', t='3..19'), R2, ['m >= n+2', 'm+n != 10*(m-n)', 'mod(t,10) != 0', 'mod(s,10) != 0'])], delay=45)

# --- Objectif 14 : résultat impossible ---------------------------------------------------------------------------------------------------
T14 = 'Repérer un résultat impossible : cas %d'
E14 = 'Un seul de ces trois résultats est impossible. Trouve-le sans poser les opérations.'
CONVIENT = 'Ce résultat est possible : $%s=%s$, et il en est proche.'


def facteurs(i, petit=False):
    """(calcul, produit en centièmes, calcul arrondi, sa valeur) ; `petit` : le premier facteur est plus petit que 1."""
    m, n, s, t = ('%s%d' % (x, i) for x in 'mnst')
    if petit:
        return '%s\\times%s' % (d(n + '/10'), d('(100*%s+%s)/10' % (m, t))), '%s*(100*%s+%s)' % (n, m, t), '%s\\times%s' % (d(n + '/10'), ev('10*' + m)), ev('%s*%s' % (n, m))
    return '%s\\times%s' % (d('(100*%s+%s)/10' % (m, t)), d('(10*%s+%s)/10' % (n, s))), '(100*%s+%s)*(10*%s+%s)' % (m, t, n, s), '%s\\times{{%s}}' % (ev('10*' + m), n), ev('10*%s*%s' % (m, n))


def impossible(petits, k, pourquoi):
    """Le premier produit est faux : sa valeur est multipliée par `k` (10 ou 1/10)."""
    f = [facteurs(i + 1, p) for i, p in enumerate(petits)]
    faux = mille('floor((%s)/10)' % f[0][1]) + '.' + ev('mod(%s,10)' % f[0][1]) if k == 10 else d('(%s)/1000' % f[0][1])
    variables = {}
    for i in (1, 2, 3):
        variables.update({'m%d' % i: '2..8', 'n%d' % i: '4..9' if petits[i - 1] else '3..8', 's%d' % i: '1..2', 't%d' % i: '3..29!m(10)'})
    return qcm(E14, ['$%s=%s$' % (f[0][0], faux)] + ['$%s=%s$' % (x[0], c(x[1])) for x in f[1:]], 0, {i: ('Résultat possible', CONVIENT % (f[i][2], f[i][3])) for i in (1, 2)}, vs(**variables),
               ['On cherche un ordre de grandeur de chaque produit.', '$%s=%s$' % (f[0][2], f[0][3]) + pourquoi % faux, 'La virgule est mal placée. En fait, $%s=%s$.' % (f[0][0], c(f[0][1]))], H13,
               ['m1 != m2', 'm1 != m3', 'm2 != m3', 'mod(%s,10) != 0' % f[1][1], 'mod(%s,10) != 0' % f[2][1], 'mod(%s,10) != 0' % f[0][1]], melanger=True)


LOIN = ', mais le résultat proposé est $%s$. C\'est très loin.'
grandeur('O14a-cas-1', T14 % 1, 'La virgule est mal placée.', [impossible((False, False, False), 0.1, LOIN), impossible((False, False, False), 10, LOIN)], delay=75)
grandeur('O14b-cas-2', T14 % 2, 'Un des facteurs est plus petit que 1.',
         [impossible((True, True, False), 10, ', mais le résultat proposé est $%s$. Or, quand on multiplie par un nombre plus petit que $1$, le résultat est plus petit que l\'autre facteur.')], delay=75)

# --- Objectif 15 : informations utiles ------------------------------------------------------------------------------------------------------
T15 = 'Trouver les informations utiles dans un problème : cas %d'
E15 = '%s\n\n**Question.** %s\n\nCoche toutes les informations utiles pour répondre. S\'il manque une information, coche seulement la dernière case.'
MANQUE = 'Il manque une information'


def informations(texte, question, options, justes, messages, variables, etapes, hint):
    """`justes` : indices des bonnes cases ; `messages` : {indice: (nom, message)}."""
    opts = list(options) + [MANQUE]
    return d6.variation(E15 % (texte, question) + '\n\n' + d6.c2.choix(opts, plusieurs=True, melanger=False), variables,
                        [d6.case(';'.join(map(str, justes)), [d6.err(str(i), *m) for i, m in messages.items()])], etapes, hint, [])


H15 = 'Quel calcul répond à la question ? De quels nombres a-t-il besoin ?'
RIEN = 'Rien ne manque : avec les bonnes informations, un seul calcul donne la réponse.'
KG, M1 = '~\\unit{kg}$', '~\\unit{m}$'
KILO, PRIX = '$' + d('q/10') + KG, '$' + prix('10*p') + E + '$'
V15 = vs(q='12..28!m(10)', p='31..79!m(10)', f='12..19', z='41..68!m(10)')


def utile(a, b):
    return ['Pour répondre, on calcule $%s\\times%s$.' % (a, b), 'Les informations utiles sont les deux nombres de ce calcul. Les autres ne servent pas.']


NUL = ('Information inutile', 'Cette information n\'entre pas dans le calcul qui répond à la question.')
probleme('O15a-cas-1', T15 % 1, 'Toutes les informations utiles sont données.',
         [informations('Au marché, Inès achète ' + KILO + ' de cerises à ' + PRIX + ' le kilogramme. Elle a $20$ euros et le marché ferme à ${{f}}$ heures.', 'Combien coûtent les cerises ?',
                       ['Inès a $20$ euros', 'Elle achète ' + KILO + ' de cerises', 'Le marché ferme à ${{f}}$ heures', 'Un kilogramme coûte ' + PRIX], [1, 3], {0: NUL, 2: NUL, 4: ('Information manquante', RIEN)}, V15, utile(d('q/10'), prix('10*p')), H15),
          informations('Léo achète $' + d('q/10') + M1 + ' de tissu à ' + PRIX + ' le mètre. Le rouleau pèse $' + d('z/10') + KG + ' et Léo a ${{f}}$ ans.', 'Combien paie Léo ?',
                       ['Léo achète $' + d('q/10') + M1 + ' de tissu', 'Un mètre coûte ' + PRIX, 'Le rouleau pèse $' + d('z/10') + KG, 'Léo a ${{f}}$ ans'], [0, 1], {2: NUL, 3: NUL, 4: ('Information manquante', RIEN)}, V15, utile(d('q/10'), prix('10*p')), H15),
          informations('Un jardin rectangulaire mesure $' + d('(z+50)/10') + M1 + ' sur $' + d('p/10') + M1 + '. Il compte ${{f}}$ arbres et sa haie a une hauteur de $' + d('q/10') + M1 + '.', 'Quelle est l\'aire du jardin ?',
                       ['Un côté mesure $' + d('(z+50)/10') + M1, 'Il y a ${{f}}$ arbres', 'La haie a une hauteur de $' + d('q/10') + M1, 'L\'autre côté mesure $' + d('p/10') + M1], [0, 3], {1: NUL, 2: NUL, 4: ('Information manquante', RIEN)}, V15, utile(d('(z+50)/10'), d('p/10')), H15)], delay=75)


def absent(texte, question, options, quoi):
    m = ('Information insuffisante', 'Avec cette information, on ne peut pas répondre : l\'énoncé ne donne pas %s.' % quoi)
    return informations(texte, question, options, [4], {i: m for i in range(4)}, V15, ['Pour répondre, il faudrait connaître %s.' % quoi, 'L\'énoncé ne le dit pas : il manque une information.'], H15)


probleme('O15b-cas-2', T15 % 2, 'Il manque une information.',
         [absent('Au marché, Inès achète ' + KILO + ' de cerises. Elle paie avec un billet de $20$ euros et le marché ferme à ${{f}}$ heures. Elle habite à $' + d('z/10') + '~\\unit{km}$ du marché.', 'Combien coûtent les cerises ?',
                 ['Inès paie avec $20$ euros', 'Elle achète ' + KILO + ' de cerises', 'Le marché ferme à ${{f}}$ heures', 'Elle habite à $' + d('z/10') + '~\\unit{km}$'], 'le prix d\'un kilogramme de cerises'),
          absent('Dans un magasin, le tissu coûte ' + PRIX + ' le mètre. Léo, qui a ${{f}}$ ans, en achète un morceau. Le rouleau pèse $' + d('z/10') + KG + ' et sa largeur est de $' + d('q/10') + M1 + '.', 'Combien paie Léo ?',
                 ['Un mètre coûte ' + PRIX, 'Léo a ${{f}}$ ans', 'Le rouleau pèse $' + d('z/10') + KG, 'La largeur est de $' + d('q/10') + M1], 'la longueur de tissu achetée'),
          absent('Un jardin rectangulaire a une longueur de $' + d('(z+50)/10') + M1 + '. Il compte ${{f}}$ arbres. Sa haie a une hauteur de $' + d('q/10') + M1 + ' et a coûté ' + PRIX + ' le mètre.', 'Quelle est l\'aire du jardin ?',
                 ['La longueur est de $' + d('(z+50)/10') + M1, 'Il y a ${{f}}$ arbres', 'La haie a une hauteur de $' + d('q/10') + M1, 'Un mètre de haie coûte ' + PRIX], 'la largeur du jardin')], delay=75)

# --- Objectif 16 : choisir l'opération ---------------------------------------------------------------------------------------------------------
T16 = 'Choisir l\'opération qui résout un problème : cas %d'
NOMS = ['Addition', 'Soustraction', 'Multiplication', 'Division']
H16 = 'Remplace les nombres décimaux par des nombres entiers simples : quelle opération ferais-tu ?'


def operation(texte, quoi, a, b, juste, messages, variables, etapes, conditions=None):
    return qcm(texte + '\n\nPour trouver %s, on calcule :' % quoi, ['$%s%s%s$' % (a, o, b) for o in ('+', '-', '\\times', '\\div')], juste, {i: (NOMS[i], m) for i, m in messages.items()}, variables, etapes, H16, conditions)


def multiplier(texte, quoi, u):
    return operation(texte, quoi, prix('10*p'), d('q/10'), 2, {0: 'Ajouter un prix et une quantité n\'a pas de sens.', 1: 'Soustraire une quantité d\'un prix n\'a pas de sens.', 3: 'Pour $2$ %ss, on multiplierait par $2$ : on garde la même opération, même quand la quantité est plus petite que $1$.' % u},
                     vs(p='21..89!m(10)', q='3..9'), ['Pour $2$ %ss, on multiplierait le prix d\'un %s par $2$.' % (u, u), 'C\'est la même opération avec $%s$ : on calcule $%s\\times%s$.' % (d('q/10'), prix('10*p'), d('q/10')), 'Le résultat est plus petit que $%s$, car la quantité est plus petite que $1$.' % prix('10*p')])


probleme('O16a-cas-1', T16 % 1, 'Une multiplication par un nombre plus petit que 1.',
         [multiplier('Un jus d\'orange coûte ' + PRIX + ' le litre. Léa en achète $' + d('q/10') + '~\\unit{L}$.', 'le prix payé', 'litre'), multiplier('Un fromage coûte ' + PRIX + ' le kilogramme. Noé en achète $' + d('q/10') + KG + '.', 'le prix payé', 'kilogramme'),
          multiplier('Un ruban coûte ' + PRIX + ' le mètre. Inès en achète $' + d('q/10') + M1 + '.', 'le prix payé', 'mètre')], delay=45)
A16, B16 = d('p/10'), d('q/10')
V16 = vs(p='21..89!m(10)', q='3..9')
probleme('O16b-cas-2', T16 % 2, 'Une addition, une soustraction ou une division.',
         [operation('Un colis pèse $' + A16 + KG + '. On y ajoute un livre de $' + B16 + KG + '.', 'la masse du colis avec le livre', A16, B16, 0, {1: 'On ajoute un livre : le colis devient plus lourd.', 2: 'Multiplier deux masses n\'a pas de sens.', 3: 'On ne partage rien : on réunit deux masses.'}, V16, ['On réunit deux masses : on les ajoute.', 'On calcule $%s+%s$.' % (A16, B16)]),
          operation('Un bidon contient $' + A16 + '~\\unit{L}$ d\'eau. Malik en verse $' + B16 + '~\\unit{L}$ dans un seau.', 'la quantité d\'eau qui reste dans le bidon', A16, B16, 1, {0: 'On enlève de l\'eau : il en reste moins.', 2: 'Multiplier deux quantités d\'eau n\'a pas de sens.', 3: 'On ne partage pas l\'eau en parts égales : on en enlève.'}, V16, ['On enlève une quantité d\'eau : on soustrait.', 'On calcule $%s-%s$.' % (A16, B16)]),
          operation('${{q}}$ cahiers identiques coûtent $' + prix('10*p*q') + E + '$ en tout.', 'le prix d\'un cahier', prix('10*p*q'), '{{q}}', 3, {0: 'Ajouter un prix et un nombre de cahiers n\'a pas de sens.', 1: 'Soustraire un nombre de cahiers d\'un prix n\'a pas de sens.', 2: 'Multiplier donnerait un prix plus grand que le prix total.'}, V16, ['On partage le prix total en ${{q}}$ parts égales : on divise.', 'On calcule $%s\\div{{q}}$.' % prix('10*p*q')])], delay=45)

# --- Objectif 17 : une multiplication ---------------------------------------------------------------------------------------------------------------
T17 = 'Résoudre un problème avec une multiplication de décimaux : cas %d'
H17 = 'Que ferais-tu pour $2$ %ss ?'
LIEUX = [('Des cerises coûtent %s le kilogramme. Léa en achète $%s~\\unit{%s}$.', 'kg', 'kilogramme'), ('Un tissu coûte %s le mètre. Malik en achète $%s~\\unit{%s}$.', 'm', 'mètre'), ('Une huile coûte %s le litre. Inès en achète $%s~\\unit{%s}$.', 'L', 'litre')]
PAIE = ['Léa paie $%s$ euros.', 'Malik paie $%s$ euros.', 'Inès paie $%s$ euros.']


def achat(i, q, virgule, fin=()):
    texte, u, nom = LIEUX[i]
    a, b = prix('10*p'), d('q/10')
    return pb(texte % (PRIX, b, u) + '\n\n' + PAIE[i] % '?', [(c('p*q'), [(c('10*p*q'), 'Virgule mal placée', virgule % nom), (c('10*p+10*q'), 'Addition', 'Tu as ajouté un prix et une quantité : on multiplie le prix d\'un %s par la quantité.' % nom), (c('p*q/10'), 'Virgule mal placée', 'Ce prix est trop petit : vérifie la place de la virgule avec un ordre de grandeur.')])],
              vs(p='21..89!m(10)', q=q), ['On multiplie le prix d\'un %s par la quantité.' % nom, '$%s\\times%s=%s$' % (a, b, prix('p*q')), PAIE[i] % prix('p*q'), *fin], H17 % nom, ['mod(p*q,10) != 0'])


probleme('O17a-cas-1', T17 % 1, 'La quantité est plus grande que 1.', [achat(i, '12..38!m(10)', 'Ce prix est trop grand : compare-le au prix d\'un %s.') for i in range(3)], delay=150, options=ZEROS)
probleme('O17b-cas-2', T17 % 2, 'La quantité est plus petite que 1.', [achat(i, '3..9', 'La quantité est plus petite que $1$ : le prix payé est plus petit que le prix d\'un %s.', ['La quantité est plus petite que $1$, donc le prix payé est plus petit que $%s$ euros.' % prix('10*p')]) for i in range(3)], delay=120, options=ZEROS)


def grammes(texte, conclusion):
    """g = 50w grammes ; prix 2h dixièmes d'euro le kilogramme ; prix payé : w × h centimes × 10 / 10."""
    g, p, t = ev('50*w'), prix('20*h'), 'w*h'
    return pb(texte % (p, g) + '\n\n' + conclusion % '?', [(c(t), [(ev('10*w*h'), 'Grammes non convertis', 'Le prix est donné pour un kilogramme : convertis d\'abord les grammes en kilogrammes.'), (c('10*(%s)' % t), 'Conversion fausse', 'Vérifie ta conversion : un kilogramme vaut mille grammes.'), (c('20*h+5*w'), 'Addition', 'Tu as ajouté un prix et une masse : on multiplie le prix d\'un kilogramme par la masse.')])],
              vs(w='3..19', h='31..98'), ['Le prix est donné pour un kilogramme. On convertit : $%s~\\unit{g}=%s~\\unit{kg}$.' % (g, d('w/20')), '$%s\\times%s=%s$' % (p, d('w/20'), prix(t)), conclusion % prix(t)], 'Combien de kilogrammes font $%s~\\unit{g}$ ?' % g, ['mod(w,10) != 0', 'mod(h,5) != 0', 'mod(w*h,10) != 0', 'w*h > 100'])


probleme('O17c-cas-3', T17 % 3, 'Des grammes à convertir en kilogrammes.',
         [grammes('Un fromage coûte $%s' + E + '$ le kilogramme. Noé en achète $%s~\\unit{g}$.', 'Noé paie $%s$ euros.'), grammes('Des noix coûtent $%s' + E + '$ le kilogramme. Inès en achète $%s~\\unit{g}$.', 'Inès paie $%s$ euros.'), grammes('Un jambon coûte $%s' + E + '$ le kilogramme. Léo en achète $%s~\\unit{g}$.', 'Léo paie $%s$ euros.')], delay=150, options=ZEROS)

# --- Objectif 18 : plusieurs étapes -------------------------------------------------------------------------------------------------------------------
T18 = 'Résoudre un problème à plusieurs étapes avec des décimaux : cas %d'


def deux(texte, conclusion):
    t = 'p*q+r*s'
    return pb(texte.replace('§p', prix('10*p')).replace('§q', d('q/10')).replace('§r', prix('10*r')).replace('§s', d('s/10')) + '\n\n' + conclusion % '?',
              [(c(t), [(c('p*q'), 'Un seul achat', 'C\'est le prix du premier achat seulement : ajoute celui du second.'), (c('r*s'), 'Un seul achat', 'C\'est le prix du second achat seulement : ajoute celui du premier.'), (c('10*p+10*r'), 'Prix simplement ajoutés', 'Tu as ajouté les deux prix de l\'énoncé : multiplie d\'abord chaque prix par sa quantité.')])],
              vs(p='21..49!m(10)', q='12..28!m(10)', r='21..49!m(10)', s='4..9'), ['Premier achat : $%s\\times%s=%s$ euros.' % (prix('10*p'), d('q/10'), prix('p*q')), 'Second achat : $%s\\times%s=%s$ euros.' % (prix('10*r'), d('s/10'), prix('r*s')),
                                                                                       'En tout : $%s+%s=%s$ euros.' % (prix('p*q'), prix('r*s'), prix(t))], 'Combien coûte chaque achat ?', ['p != r', 'mod(%s,10) != 0' % t])


probleme('O18a-cas-1', T18 % 1, 'Deux produits à additionner.',
         [deux('Léa achète $§q~\\unit{kg}$ de pommes à $§p' + E + '$ le kilogramme et $§s~\\unit{kg}$ de poires à $§r' + E + '$ le kilogramme.', 'Elle paie $%s$ euros en tout.'),
          deux('Malik achète $§q~\\unit{m}$ de ruban à $§p' + E + '$ le mètre et $§s~\\unit{m}$ de dentelle à $§r' + E + '$ le mètre.', 'Il paie $%s$ euros en tout.')], delay=180, options=ZEROS)


def reste(texte, conclusion, total, x, y, p, variables, conditions, mots, f=prix, unite='euros'):
    """`p` : le produit, en centièmes ; `x`, `y` : les facteurs affichés ; `mots` : (ce que donne le produit, facteur non multiplié, message)."""
    t = '100*%s' % total
    return pb(texte + '\n\n' + conclusion % '?', [(c('%s-%s' % (t, p)), [(c(p), 'Dernière étape oubliée', mots[0]), (c('%s-%s' % (t, mots[1])), 'Multiplication oubliée', mots[2]), (c('%s-%s+100' % (t, p)), 'Retenue oubliée', 'Une retenue est oubliée dans la soustraction.')])],
              variables, ['On calcule d\'abord %s. $%s\\times%s=%s$ %s.' % (mots[3], x, y, f(p), unite), 'On soustrait. $%s-%s=%s$ %s.' % (ev(total), f(p), f('%s-%s' % (t, p)), unite)], 'Calcule d\'abord %s.' % mots[3], conditions)


probleme('O18b-cas-2', T18 % 2, 'Un produit, puis ce qui reste ou ce qu\'on rend.',
         [reste('Des cerises coûtent ' + PRIX + ' le kilogramme. Noé en achète $' + d('q/10') + KG + ' et paie avec un billet de ${{t}}$ euros.', 'On lui rend $%s$ euros.', 't', prix('10*p'), d('q/10'), 'p*q', vs(t='20|50', p='41..89!m(10)', q='12..38!m(10)'),
                ['p*q < 100*t-100', 'mod(p*q,10) != 0', 'p*q > 1000'], ('C\'est le prix des cerises : il reste à trouver la monnaie rendue.', '10*p', 'Tu as retiré le prix d\'un seul kilogramme : calcule d\'abord le prix des cerises achetées.', 'le prix des cerises')),
          reste('Dans un rouleau de ${{t}}~\\unit{m}$ de ruban, Inès coupe ${{n}}$ morceaux de $' + c('b') + M1 + '.', 'Il reste $%s~\\unit{m}$ de ruban.', 't', '{{n}}', c('b'), 'n*b', vs(t='10|15|20', n='3..8', b='105..195!m(10)'),
                ['n*b < 100*t-100', 'mod(n*b,10) != 0'], ('C\'est la longueur coupée : il reste à trouver ce qui reste dans le rouleau.', 'b', 'Tu as retiré un seul morceau : Inès en coupe ${{n}}$.', 'la longueur de ruban coupée'), f=c, unite='mètres')], delay=180, options=ZEROS)
