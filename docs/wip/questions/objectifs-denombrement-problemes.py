"""Écrit les modèles neufs des objectifs 16 à 20 (problèmes de dénombrement), Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-denombrement-progress.md.

Usage : python3 docs/wip/questions/objectifs-denombrement-problemes.py scripts/questions/tspe-objectifs-denombrement-problemes
"""
import sys

from objectifs_denombrement_commun import ENTIER, PROBLEMES, E, M, case, choix, groupe

modele = groupe(sys.argv[1])

# --- Objectif 16 ------------------------------------------------------------------------------
QUOI = ['des listes où une répétition est possible', 'des listes sans répétition', 'des combinaisons']
M_REP = "Le même élément ne peut pas servir deux fois ici."
M_SANS = "Le même élément peut revenir plusieurs fois ici."
M_ORD = "L'ordre compte : échanger deux éléments donne un autre résultat."
M_COM = "L'ordre ne compte pas : échanger deux éléments ne change rien."
H16 = "Pose-toi deux questions : l'ordre compte-t-il ? Le même élément peut-il servir deux fois ?"
PIEGES = {0: [M_SANS, M_ORD], 1: [M_REP, M_ORD], 2: [M_COM, M_COM]}


def reconnaitre(bonne, texte, variables, vals, pourquoi):
    autres = [i for i in range(3) if i != bonne]
    return M(texte + '\n\nCe que l\'on compte, ce sont :\n\n' + choix(QUOI[bonne], *[QUOI[i] for i in autres]), variables,
             [case(0, *[E(j + 1, QUOI[i].capitalize(), PIEGES[bonne][j]) for j, i in enumerate(autres)])], [pourquoi], H16, vals, ['0'])


modele('O16a-reconnaitre-ce-qu-on-compte', "Reconnaître ce qu'on compte : cas 1", 'Ordre et répétitions.', PROBLEMES, 'TSPE-318',
       [reconnaitre(0, 'Un téléphone se déverrouille avec un code de ${{k}}$ chiffres. On veut compter les codes possibles.', 'k=4..6', 'k=4',
                    "L'ordre des chiffres compte et un chiffre peut revenir : ce sont des listes où une répétition est possible."),
        reconnaitre(0, 'On lance ${{k}}$ fois un dé et on note les résultats dans l\'ordre. On veut compter les résultats possibles.', 'k=3..6', 'k=3',
                    "L'ordre des lancers compte et un même nombre peut sortir plusieurs fois : ce sont des listes où une répétition est possible."),
        reconnaitre(0, 'Chaque jour de la semaine, un sportif choisit une activité parmi ${{n}}$. On veut compter ses programmes possibles.', 'n=8..12', 'n=8',
                    "Les jours sont dans un ordre et une activité peut revenir : ce sont des listes où une répétition est possible."),
        reconnaitre(0, 'Une image a ${{n}}$ pixels. Chacun est coloré avec l\'une des $16$ couleurs d\'une palette. On veut compter les images possibles.',
                    'n=64|100|256', 'n=64', "Chaque pixel a sa place et une couleur peut servir plusieurs fois : ce sont des listes où une répétition est possible.")],
       delay=45)
modele('O16b-reconnaitre-ce-qu-on-compte', "Reconnaître ce qu'on compte : cas 2", 'Ordre, sans répétition.', PROBLEMES, 'TSPE-318',
       [reconnaitre(1, 'Dans une course de ${{n}}$ voiliers, on s\'intéresse aux trois premiers, dans l\'ordre d\'arrivée. On veut compter les arrivées possibles.',
                    'n=8..20', 'n=10', "L'ordre d'arrivée compte et un voilier n'a qu'une place : ce sont des listes sans répétition."),
        reconnaitre(1, 'Un groupe de musique a ${{n}}$ chansons. Il en choisit ${{k}}$ pour un concert et décide dans quel ordre les jouer, sans rejouer la même. On '
                    'veut compter les programmes possibles.', 'n=12..20 k=5..8', 'n=12 k=5',
                    "L'ordre des chansons compte et aucune n'est rejouée : ce sont des listes sans répétition."),
        reconnaitre(1, 'Dans un club de ${{n}}$ personnes, on désigne un capitaine, un gardien et un arbitre, trois personnes différentes. On veut compter les choix '
                    'possibles.', 'n=11..25', 'n=11', "Les trois rôles sont différents et personne n'en a deux : ce sont des listes sans répétition."),
        reconnaitre(1, 'Une touriste veut visiter ${{k}}$ musées parmi ${{n}}$, un par jour, sans retourner dans le même. On veut compter ses programmes possibles.',
                    'n=7..12 k=3..5', 'n=7 k=3', "Le jour de chaque visite compte et aucun musée ne revient : ce sont des listes sans répétition.")], delay=45)
modele('O16c-reconnaitre-ce-qu-on-compte', "Reconnaître ce qu'on compte : cas 3", 'Ni ordre ni répétition.', PROBLEMES, 'TSPE-318',
       [reconnaitre(2, 'Une entraineuse choisit ${{k}}$ joueurs parmi ${{n}}$ pour former une équipe, sans leur donner de poste. On veut compter les équipes possibles.',
                    'n=10..16 k=5..7', 'n=10 k=5', "Une équipe est un groupe de joueurs différents, sans ordre : ce sont des combinaisons."),
        reconnaitre(2, 'On prend en même temps ${{k}}$ jetons dans un sac qui contient ${{n}}$ jetons numérotés. On veut compter les tirages possibles.',
                    'n=10..20 k=3..5', 'n=12 k=4', "Les jetons sont pris en même temps : ils sont différents et sans ordre. Ce sont des combinaisons."),
        reconnaitre(2, 'Une salade de fruits se fait avec ${{k}}$ fruits différents choisis parmi ${{n}}$. On veut compter les salades possibles.', 'n=8..12 k=3..5',
                    'n=8 k=3', "Mélanger les mêmes fruits dans un autre ordre donne la même salade : ce sont des combinaisons."),
        reconnaitre(2, 'Dans une ville, ${{n}}$ stations de vélos sont reliées deux à deux par une piste. On veut compter les pistes.', 'n=6..12', 'n=6',
                    "Une piste relie deux stations différentes, et de A à B ou de B à A c'est la même : ce sont des combinaisons.")], delay=45)

# --- Objectif 17 ------------------------------------------------------------------------------
M_TOUT = "Tu as compté tous les cas : retire ceux qui ne conviennent pas."
M_AUC = "Tu as compté les cas où il n'y en a aucun : ce sont ceux qu'il faut retirer."
M_DBL = "En choisissant d'abord un élément qui convient, tu comptes plusieurs fois les cas où il y en a plusieurs."
M_EX1 = "Tu as compté les cas où il y en a exactement un : il peut y en avoir plus."
H17 = 'Quel est le contraire de « au moins un » ?'


def moins_un(texte, variables, vals, juste, f, n, quoi, conditions=()):
    """f = nombre d'éléments qui conviennent, n = total ; on en prend k."""
    return M(texte, variables,
             [case('{{eval:binom(%s,k)-binom(%s-%s,k)}}' % (n, n, f), E('{{eval:binom(%s,k)}}' % n, 'Tous les cas', M_TOUT),
                   E('{{eval:binom(%s-%s,k)}}' % (n, f), 'Aucun', M_AUC), E('{{eval:%s*binom(%s-1,k-1)}}' % (f, n), 'Un choisi puis les autres', M_DBL),
                   E('{{eval:%s*binom(%s-%s,k-1)}}' % (f, n, f), 'Exactement un', M_EX1))],
             ['Au total : $\\dbinom{ {{eval:%s}} }{ {{k}} }={{eval:binom(%s,k)}}$ possibilités. %s : $\\dbinom{ {{eval:%s-%s}} }{ {{k}} }={{eval:binom(%s-%s,k)}}$.' % (
                 n, n, quoi, n, f, n, f), 'On retire : ${{eval:binom(%s,k)}}-{{eval:binom(%s-%s,k)}}={{eval:binom(%s,k)-binom(%s-%s,k)}}$.' % (n, n, f, n, n, f)],
             H17, vals, [juste], conditions)


modele('O17a-au-moins-un', 'Compter les cas où il y a « au moins un » : cas 1', 'Choix sans ordre.', PROBLEMES, 'TSPE-319',
       [moins_un('Une chorale compte ${{f}}$ altos et ${{g}}$ sopranos. On choisit ${{k}}$ de ces personnes pour un voyage.\n\n'
                 'Le nombre de groupes qui comptent **au moins une** alto est $?$.', 'f=4..8 g=6..10 k=3..4', 'f=4 g=6 k=3', '100', 'f', '(f+g)', 'Sans aucune alto', ['f*k != f+g']),
        moins_un('On prend en même temps ${{k}}$ cartes dans un jeu de $32$ cartes, qui contient $4$ rois.\n\n'
                 'Le nombre de mains qui contiennent **au moins un** roi est $?$.', 'k=3..5', 'k=3', '1684', '4', '32', 'Sans aucun roi'),
        moins_un('Un lot de ${{n}}$ ampoules en contient $3$ défectueuses. On prend en même temps ${{k}}$ ampoules.\n\n'
                 'Le nombre de prises qui contiennent **au moins une** ampoule défectueuse est $?$.', 'n=12..20 k=3..5', 'n=13 k=3', '166', '3', 'n',
                 'Sans aucune ampoule défectueuse', ['n != 3*k', 'n != 4*k+2'])], level=3, delay=120, comb=True)
M_PL1 = "En plaçant d'abord ce signe, tu comptes plusieurs fois les cas où il apparait plusieurs fois."


def moins_un_liste(texte, variables, vals, juste, n, m, quoi):
    """n signes possibles, m d'entre eux ne conviennent pas."""
    return M(texte, variables, [case('{{eval:%d^k-%d^k}}' % (n, m), E('{{eval:%d^k}}' % n, 'Tous les cas', M_TOUT), E('{{eval:%d^k}}' % m, 'Aucun', M_AUC),
                                     E('{{eval:k*%d*%d^(k-1)}}' % (n - m, n), 'Un placé puis les autres', M_PL1),
                                     E('{{eval:k*%d*%d^(k-1)}}' % (n - m, m), 'Exactement un', M_EX1))],
             ['Au total : $%d^{ {{k}} }={{eval:%d^k}}$ possibilités. %s : $%d^{ {{k}} }={{eval:%d^k}}$.' % (n, n, quoi, m, m),
              'On retire : ${{eval:%d^k}}-{{eval:%d^k}}={{eval:%d^k-%d^k}}$.' % (n, m, n, m)], H17, vals, [juste])


modele('O17b-au-moins-un', 'Compter les cas où il y a « au moins un » : cas 2', 'Listes avec répétition.', PROBLEMES, 'TSPE-319',
       [moins_un_liste('Un code est formé de ${{k}}$ chiffres de $0$ à $9$, qui peuvent se répéter.\n\n'
                       'Le nombre de codes qui contiennent **au moins un** $7$ est $?$' + ENTIER + '.', 'k=3..5', 'k=3', '271', 10, 9, 'Sans aucun $7$'),
        moins_un_liste('On lance ${{k}}$ fois un dé à six faces et on note les résultats dans l\'ordre.\n\n'
                       'Le nombre de résultats qui contiennent **au moins un** six est $?$' + ENTIER + '.', 'k=2..4', 'k=3', '91', 6, 5, 'Sans aucun six'),
        moins_un_liste('Un « mot » est formé de ${{k}}$ lettres de l\'alphabet, qui peuvent se répéter.\n\n'
                       'Le nombre de mots qui contiennent **au moins une** voyelle (a, e, i, o, u, y) est $?$' + ENTIER + '.', 'k=2..3', 'k=2', '276', 26, 20,
                       'Sans aucune voyelle')], level=3, delay=90)

# --- Objectif 18 ------------------------------------------------------------------------------
M_AUT = "Il faut aussi choisir les autres éléments, dans l'autre groupe."
M_SOM = "Chaque choix dans un groupe va avec chaque choix dans l'autre : on multiplie."
M_RES = "Les autres éléments ne doivent pas venir du premier groupe, sinon il y en aurait trop."
H18 = 'Combien en prend-on dans chaque groupe ? Compte séparément, puis combine.'


def exactement(texte, variables, vals, juste, a, reste, t, un, deux):
    """k éléments parmi a, puis t − k parmi reste."""
    g, d = 'binom(%s,k)' % a, 'binom(%s,%s-k)' % (reste, t)
    return M(texte, variables, [case('{{eval:%s*%s}}' % (g, d), E('{{eval:%s}}' % g, 'Autres éléments oubliés', M_AUT), E('{{eval:%s+%s}}' % (g, d), 'Addition', M_SOM),
                                     E('{{eval:%s*binom(%s+%s-k,%s-k)}}' % (g, a, reste, t), 'Pris parmi tous les autres', M_RES))],
             ['%s : $\\dbinom{ {{eval:%s}} }{ {{k}} }={{eval:%s}}$ choix.' % (un, a, g),
              '%s : $\\dbinom{ {{eval:%s}} }{ {{eval:%s-k}} }={{eval:%s}}$ choix.' % (deux, reste, t, d), 'On multiplie : ${{eval:%s}}\\times{{eval:%s}}={{eval:%s*%s}}$.' % (g, d, g, d)],
             H18, vals, [juste])


modele('O18a-exactement', 'Compter les cas où il y a « exactement » un nombre donné : cas 1', 'Choix sans ordre dans deux groupes.', PROBLEMES, 'TSPE-319',
       [exactement('On prend en même temps $5$ cartes dans un jeu de $32$ cartes, qui contient $8$ piques.\n\n'
                   'Le nombre de mains qui contiennent **exactement** ${{k}}$ piques est $?$.', 'k=2..3', 'k=2', '56672', '8', '24', '5',
                   'Les ${{k}}$ piques, parmi $8$', 'Les ${{eval:5-k}}$ autres cartes, parmi les $24$ qui ne sont pas des piques'),
        exactement('Une urne contient ${{a}}$ boules vertes et ${{c}}$ boules jaunes. On prend en même temps $4$ boules.\n\n'
                   'Le nombre de tirages qui contiennent **exactement** ${{k}}$ boules vertes est $?$.', 'a=5..8 c=4..7 k=2|2', 'a=5 c=4 k=2', '60', 'a', 'c', '4',
                   'Les ${{k}}$ boules vertes', 'Les ${{eval:4-k}}$ autres boules, toutes jaunes'),
        exactement('Un groupe de randonnée compte ${{a}}$ adultes et ${{c}}$ enfants. On choisit $5$ personnes pour préparer le repas.\n\n'
                   'Le nombre d\'équipes qui comptent **exactement** ${{k}}$ adultes est $?$.', 'a=6..9 c=5..8 k=2..3', 'a=6 c=5 k=2', '150', 'a', 'c', '5',
                   'Les ${{k}}$ adultes', 'Les ${{eval:5-k}}$ autres personnes, toutes des enfants')], level=2, delay=120, comb=True)
M_PLA = "Tu as oublié de choisir les places des deux signes imposés."
M_TRO = "Aux autres places, le signe imposé est interdit : sinon il apparaitrait plus de deux fois."
M_OD = "Les deux signes imposés sont identiques : les échanger ne donne pas une autre liste."
H18B = 'Choisis d\'abord les deux places du signe imposé, puis remplis les autres places.'


def deux_fois(texte, variables, vals, juste, n, signe):
    m = n - 1
    return M(texte, variables, [case('{{eval:binom(k,2)*%d^(k-2)}}' % m, E('{{eval:%d^(k-2)}}' % m, 'Places oubliées', M_PLA),
                                     E('{{eval:binom(k,2)*%d^(k-2)}}' % n, 'Signe imposé partout permis', M_TRO), E('{{eval:k*(k-1)*%d^(k-2)}}' % m, 'Ordre compté', M_OD))],
             ['Les deux places %s : $\\dbinom{ {{k}} }{2}={{eval:binom(k,2)}}$ choix.' % signe,
              'Chacune des ${{eval:k-2}}$ autres places a $%d$ possibilités : $%d^{ {{eval:k-2}} }={{eval:%d^(k-2)}}$.' % (m, m, m),
              'On multiplie : ${{eval:binom(k,2)}}\\times{{eval:%d^(k-2)}}={{eval:binom(k,2)*%d^(k-2)}}$.' % (m, m)], H18B, vals, [juste])


modele('O18b-exactement', 'Compter les cas où il y a « exactement » un nombre donné : cas 2', 'Liste où un signe apparaît exactement deux fois.', PROBLEMES, 'TSPE-319',
       [deux_fois('Un code est formé de ${{k}}$ chiffres de $0$ à $9$, qui peuvent se répéter.\n\n'
                  'Le nombre de codes qui contiennent **exactement** deux fois le chiffre $7$ est $?$' + ENTIER + '.', 'k=4..5', 'k=4', '486', 10, 'du chiffre $7$'),
        deux_fois('On lance ${{k}}$ fois un dé à six faces et on note les résultats dans l\'ordre.\n\n'
                  'Le nombre de résultats qui contiennent **exactement** deux six est $?$' + ENTIER + '.', 'k=4..6', 'k=4', '150', 6, 'des six'),
        deux_fois('Un brin d\'ADN est une suite de bases, chacune choisie parmi A, C, G et T.\n\n'
                  'Le nombre de brins de ${{k}}$ bases qui contiennent **exactement** deux fois la base A est $?$' + ENTIER + '.', 'k=4..6', 'k=5', '270', 4,
                  'de la base A')], level=3, delay=120)

# --- Objectif 19 ------------------------------------------------------------------------------
FRAC = ' (écris une fraction irréductible)'
M_BL = "Il faut aussi choisir les autres éléments du tirage : compte tous les cas favorables."
M_REM = "Tu as compté des tirages avec remise : ici, on prend tout en même temps."
M_CONT = "C'est la probabilité qu'il n'y en ait aucun : il reste à passer au contraire."
M_1SEUL = "C'est la probabilité qu'il y en ait exactement un : il peut y en avoir plus."
H19 = 'Compte tous les cas possibles, puis les cas favorables.'


def p_exact(texte, variables, vals, juste, t, un, deux, nom):
    n, fav = '(a+c)', 'binom(a,k)*binom(c,%d-k)' % t
    return M(texte, variables, [case('{{eval:%s/binom(%s,%d)}}' % (fav, n, t), E('{{eval:binom(a,k)/binom(%s,%d)}}' % (n, t), 'Autres éléments oubliés', M_BL),
                                     E('{{eval:binom(%d,k)*a^k*c^(%d-k)/%s^%d}}' % (t, t, n, t), 'Avec remise', M_REM))],
             ['Cas possibles, tous équiprobables : $\\dbinom{ {{eval:a+c}} }{%d}={{eval:binom(%s,%d)}}$ %s.' % (t, n, t, nom),
              'Cas favorables : $\\dbinom{ {{a}} }{ {{k}} }\\times\\dbinom{ {{c}} }{ {{eval:%d-k}} }={{eval:%s}}$.' % (t, fav),
              '$\\dfrac{ {{eval:%s}} }{ {{eval:binom(%s,%d)}} }={{eval:%s/binom(%s,%d)}}$' % (fav, n, t, fav, n, t)], H19, vals, [juste])


modele('O19a-probabilite', 'Calculer une probabilité en comptant les cas : cas 1', 'Tirage simultané, « exactement ».', PROBLEMES, 'TSPE-319',
       [p_exact('Une urne contient ${{a}}$ boules noires et ${{c}}$ boules blanches. On prend au hasard et en même temps $3$ boules.\n\n'
                'La probabilité d\'obtenir **exactement** ${{k}}$ boules noires est $?$' + FRAC + '.', 'a=3..6 c=3..6 k=2|2', 'a=4 c=3 k=2', '\\frac{18}{35}', 3, '', '',
                'tirages'),
        p_exact('Dans une classe, ${{a}}$ élèves étudient l\'allemand et ${{c}}$ l\'italien. On interroge au hasard $4$ élèves différents.\n\n'
                'La probabilité d\'interroger **exactement** ${{k}}$ élèves qui étudient l\'allemand est $?$' + FRAC + '.', 'a=4..7 c=5..8 k=2|2', 'a=4 c=5 k=2',
                '\\frac{10}{21}', 4, '', '', 'groupes')], level=3, delay=150, comb=True)


def p_moins(texte, variables, vals, juste, n, f, nom, conditions=()):
    p0 = 'binom(%s-%s,k)/binom(%s,k)' % (n, f, n)
    return M(texte, variables, [case('{{eval:1-%s}}' % p0, E('{{eval:%s}}' % p0, 'Aucun', M_CONT),
                                     E('{{eval:%s*binom(%s-%s,k-1)/binom(%s,k)}}' % (f, n, f, n), 'Exactement un', M_1SEUL))],
             ['Cas possibles, tous équiprobables : $\\dbinom{ {{eval:%s}} }{ {{k}} }={{eval:binom(%s,k)}}$.' % (n, n),
              '%s : $\\dbinom{ {{eval:%s-%s}} }{ {{k}} }={{eval:binom(%s-%s,k)}}$ cas.' % (nom, n, f, n, f),
              '$1-\\dfrac{ {{eval:binom(%s-%s,k)}} }{ {{eval:binom(%s,k)}} }={{eval:1-%s}}$' % (n, f, n, p0)], H17, vals, [juste], conditions)


modele('O19b-probabilite', 'Calculer une probabilité en comptant les cas : cas 2', 'Tirage simultané, « au moins un ».', PROBLEMES, 'TSPE-319',
       [p_moins('On prend au hasard et en même temps ${{k}}$ cartes dans un jeu de $32$ cartes, qui contient $4$ dames.\n\n'
                'La probabilité d\'obtenir **au moins une** dame est $?$' + FRAC + '.', 'k=2..3', 'k=2', '\\frac{59}{248}', '32', '4', 'Aucune dame'),
        p_moins('Un sac contient ${{n}}$ jetons, dont $3$ gagnants. On prend au hasard et en même temps ${{k}}$ jetons.\n\n'
                'La probabilité d\'obtenir **au moins un** jeton gagnant est $?$' + FRAC + '.', 'n=8..12 k=2..3', 'n=9 k=2', '\\frac{7}{12}', 'n', '3',
                'Aucun jeton gagnant', ['n != 10'])], level=3, delay=150, comb=True)
M_COMB = "L'ordre compte dans les cas possibles : il doit compter aussi dans les cas favorables."
M_CTR = "C'est la probabilité du contraire : au moins deux résultats égaux."


def p_distincts(texte, variables, vals, juste, n, quoi, produit):
    fav = 'factorial(%d)/factorial(%d-k)' % (n, n)
    return M(texte, variables, [case('{{eval:%s/%d^k}}' % (fav, n), E('{{eval:binom(%d,k)/%d^k}}' % (n, n), 'Ordre oublié', M_COMB),
                                     E('{{eval:1-%s/%d^k}}' % (fav, n), 'Contraire', M_CTR))],
             ['Cas possibles, tous équiprobables : $%d^{ {{k}} }={{eval:%d^k}}$.' % (n, n), 'Cas favorables, %s : $%s={{eval:%s}}$.' % (quoi, produit, fav),
              '$\\dfrac{ {{eval:%s}} }{ {{eval:%d^k}} }={{eval:%s/%d^k}}$' % (fav, n, fav, n)], H19 + " L'ordre compte-t-il ?", vals, [juste])


def baisse(n):
    return '%d\\times%d{{if:k==2||\\times%d}}{{if:k==4|\\times%d}}' % (n, n - 1, n - 2, n - 3)


modele('O19c-probabilite', 'Calculer une probabilité en comptant les cas : cas 3', "Listes : l'ordre compte.", PROBLEMES, 'TSPE-319',
       [p_distincts('Un ordinateur choisit au hasard un code de ${{k}}$ chiffres de $0$ à $9$, qui peuvent se répéter.\n\n'
                    'La probabilité que ces chiffres soient **tous différents** est $?$' + FRAC + '.', 'k=3..4', 'k=3', '\\frac{18}{25}', 10, 'chiffres tous différents',
                    baisse(10)),
        p_distincts('On lance ${{k}}$ fois un dé équilibré à six faces.\n\n'
                    'La probabilité que les résultats soient **tous différents** est $?$' + FRAC + '.', 'k=3..4', 'k=3', '\\frac{5}{9}', 6, 'résultats tous différents',
                    baisse(6))], level=3, delay=120, comb=True)

# --- Objectif 20 ------------------------------------------------------------------------------
M_EXC = "Un mot de passe a une longueur ou l'autre, jamais les deux : on additionne."
M_1L = "Tu n'as compté qu'une des deux longueurs."
M_FOIS = "Les choix des différents caractères se multiplient entre eux."
H20A = 'Compte séparément les mots de passe de chaque longueur.'


def deux_longueurs(texte, variables, vals, juste, n, m, un, deux):
    x, y = '%d^k' % n, '%d^(k+1)' % m
    return M(texte, variables, [case('{{eval:%s+%s}}' % (x, y), E('{{eval:%s*%s}}' % (x, y), 'Produit des deux', M_EXC), E('{{eval:%s}}' % y, 'Une seule longueur', M_1L),
                                     E('{{eval:%d*k+%d*(k+1)}}' % (n, m), 'Produits au lieu de puissances', M_FOIS))],
             ['%s : $%d^{ {{k}} }={{eval:%s}}$.' % (un, n, x), '%s : $%d^{ {{eval:k+1}} }={{eval:%s}}$.' % (deux, m, y),
              'On additionne : ${{eval:%s}}+{{eval:%s}}={{eval:%s+%s}}$.' % (x, y, x, y)], H20A, vals, [juste])


modele('O20a-probleme-informatique', 'Résoudre un problème de dénombrement : informatique', 'Mots de passe de deux longueurs possibles.', PROBLEMES, 'TSPE-319',
       [deux_longueurs('Un mot de passe est formé de ${{k}}$ ou ${{eval:k+1}}$ caractères. Chacun est une lettre minuscule ($26$ lettres) ou un chiffre de $0$ à $9$, et peut '
                       'se répéter.\n\nLe nombre de mots de passe possibles est $?$' + ENTIER + '.', 'k=2..3', 'k=2', '47952', 36, 36,
                       'Chaque caractère a $26+10=36$ possibilités. À ${{k}}$ caractères', 'À ${{eval:k+1}}$ caractères'),
        deux_longueurs('Un mot de passe est formé **soit** de ${{k}}$ lettres minuscules ($26$ lettres), **soit** de ${{eval:k+1}}$ chiffres de $0$ à $9$. Lettres et chiffres '
                       'peuvent se répéter.\n\nLe nombre de mots de passe possibles est $?$' + ENTIER + '.', 'k=2..4', 'k=3', '27576', 26, 10,
                       'Avec ${{k}}$ lettres', 'Avec ${{eval:k+1}}$ chiffres')], level=2, delay=120)
M_LIB = "Des places sont imposées : elles n'ont pas toutes les possibilités."
M_1P = "Il y a deux places imposées : tu n'as tenu compte que d'une."
M_INT = "Les bases du milieu peuvent aussi être égales à celles des extrémités."
H20B = 'Commence par les deux places imposées, puis compte les possibilités des autres.'
ADN = 'Un brin d\'ADN est une suite de bases, chacune choisie parmi A, C, G et T.\n\n'
modele('O20b-probleme-genetique', 'Résoudre un problème de dénombrement : génétique', 'Première et dernière bases imposées.', PROBLEMES, 'TSPE-319',
       [M(ADN + 'Le nombre de brins de ${{k}}$ bases qui commencent par A et finissent par T est $?$' + ENTIER + '.', 'k=5..8',
          [case('{{eval:4^(k-2)}}', E('{{eval:4^k}}', 'Contraintes oubliées', M_LIB), E('{{eval:4^(k-1)}}', 'Une seule contrainte', M_1P),
                E('{{eval:2^(k-2)}}', 'A et T interdites au milieu', M_INT))],
          ['La première et la dernière bases sont imposées. Chacune des ${{eval:k-2}}$ autres a $4$ possibilités.', '$4^{ {{eval:k-2}} }={{eval:4^(k-2)}}$'], H20B,
          'k=5', ['64']),
        M(ADN + 'Le nombre de brins de ${{k}}$ bases qui commencent par A ou G et finissent par C est $?$' + ENTIER + '.', 'k=4..7',
          [case('{{eval:2*4^(k-2)}}', E('{{eval:4^k}}', 'Contraintes oubliées', M_LIB), E('{{eval:4^(k-2)}}', 'Un seul départ', "La première base a deux possibilités."),
                E('{{eval:2*4^(k-1)}}', 'Une seule contrainte', M_1P))],
          ['La première base a $2$ possibilités, la dernière $1$, et chacune des ${{eval:k-2}}$ autres en a $4$.', '$2\\times4^{ {{eval:k-2}} }={{eval:2*4^(k-2)}}$'], H20B,
          'k=4', ['32'])], level=2, delay=90)
M_AR = "Deux équipes jouent un seul match l'une contre l'autre : tu as compté chaque match deux fois."
M_AS = "Deux équipes jouent deux matchs l'une contre l'autre, un chez chacune."
M_SOI = "Une équipe ne joue pas contre elle-même."
H20C = 'Un match entre deux équipes a-t-il lieu une fois ou deux fois ?'
modele('O20c-probleme-jeux', 'Résoudre un problème de dénombrement : jeux', 'Tournoi, aller simple ou aller-retour.', PROBLEMES, 'TSPE-319',
       [M('${{n}}$ équipes participent à un tournoi. Chacune joue **un seul** match contre chacune des autres.\n\nLe nombre de matchs du tournoi est $?$.', 'n=7..14',
          [case('{{eval:binom(n,2)}}', E('{{eval:n*(n-1)}}', 'Matchs comptés deux fois', M_AR), E('{{eval:n^2}}', 'Contre soi-même', M_SOI))],
          ["Un match est une paire d'équipes : l'ordre ne compte pas.", '$\\dbinom{ {{n}} }{2}={{eval:binom(n,2)}}$'], H20C, 'n=8', ['28']),
        M('${{n}}$ équipes participent à un championnat. Chacune reçoit une fois chacune des autres **sur son terrain**.\n\n'
          'Le nombre de matchs du championnat est $?$.', 'n=7..18',
          [case('{{eval:n*(n-1)}}', E('{{eval:binom(n,2)}}', 'Un seul match par paire', M_AS), E('{{eval:n^2}}', 'Contre soi-même', M_SOI))],
          ["Un match est une liste de deux équipes différentes, celle qui reçoit puis celle qui se déplace : l'ordre compte.",
           '${{n}}\\times{{eval:n-1}}={{eval:n*(n-1)}}$'], H20C, 'n=8', ['56']),
        M('Un tournoi réunit deux poules de ${{n}}$ équipes. Dans chaque poule, chaque équipe joue **un seul** match contre chacune des autres.\n\n'
          'Le nombre de matchs de poule est $?$.', 'n=4..8',
          [case('{{eval:2*binom(n,2)}}', E('{{eval:2*n*(n-1)}}', 'Matchs comptés deux fois', M_AR), E('{{eval:binom(n,2)}}', 'Une seule poule', "Il y a deux poules."),
                E('{{eval:binom(2*n,2)}}', 'Poules mélangées', "Deux équipes de poules différentes ne se rencontrent pas."))],
          ["Dans une poule, un match est une paire d'équipes : $\\dbinom{ {{n}} }{2}={{eval:binom(n,2)}}$ matchs.",
           'Avec deux poules : $2\\times{{eval:binom(n,2)}}={{eval:2*binom(n,2)}}$ matchs.'], H20C, 'n=5', ['20'])], level=2, delay=90, comb=True)
