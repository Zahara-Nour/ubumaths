"""Écrit les modèles neufs des objectifs 7 à 11 (listes sans répétition et combinaisons), Tle spé.

Paquets validés par David le 2026-12-28 : docs/wip/objectifs-tspe-denombrement-progress.md.

Usage : python3 docs/wip/questions/objectifs-denombrement-listes.py scripts/questions/tspe-objectifs-denombrement-listes
"""
import sys

from objectifs_denombrement_commun import ARR, COMB, E, M, case, groupe

modele = groupe(sys.argv[1])
FACT, ARRANGEMENTS, PERM, COMBI = ARR + 'factorielle', ARR + 'arrangements', ARR + 'permutations', COMB + 'combinaisons'

# --- Objectif 7 -------------------------------------------------------------------------------
M_SOUS = "Deux factorielles ne se simplifient pas en soustrayant les nombres : écris les produits."
M_QUO = "Tu as simplifié les nombres sans tenir compte des factorielles : écris les produits."
M_UNF = "Il reste un facteur de plus au numérateur après la simplification."
M_DEM = "Il reste une factorielle au dénominateur : divise encore par elle."
H7 = 'Écris la plus grande factorielle comme un produit qui fait apparaitre la plus petite.'
modele('O7a-simplifier-factorielles', 'Simplifier une expression avec des factorielles : cas 1', 'Quotients de grands nombres.', FACT, 'TSPE-310',
       [M('$$\\dfrac{ {{n}}! }{ {{eval:n-2}}! }=?$$', 'n=30..90',
          [case('{{eval:n*(n-1)}}', E(2, 'Soustraction', M_SOUS), E('{{n}}', 'Un facteur oublié', M_UNF), E('{{eval:n/(n-2)}}', 'Nombres simplifiés', M_QUO))],
          ['${{n}}!={{n}}\\times{{eval:n-1}}\\times{{eval:n-2}}!$ : on simplifie par ${{eval:n-2}}!$.', 'Il reste ${{n}}\\times{{eval:n-1}}={{eval:n*(n-1)}}$.'],
          H7, 'n=80', ['6320']),
        M('$$\\dfrac{ {{n}}! }{ 2!\\times{{eval:n-2}}! }=?$$', 'n=30..90',
          [case('{{eval:n*(n-1)/2}}', E('{{eval:n*(n-1)}}', 'Division oubliée', M_DEM), E('{{eval:n/2}}', 'Un facteur oublié', M_UNF), E(1, 'Soustraction', M_SOUS))],
          ['${{n}}!={{n}}\\times{{eval:n-1}}\\times{{eval:n-2}}!$ : on simplifie par ${{eval:n-2}}!$.',
           'Il reste $\\dfrac{ {{n}}\\times{{eval:n-1}} }{2}={{eval:n*(n-1)/2}}$.'], H7, 'n=40', ['780'])], consigne='Calcule.', level=2)
LIT = 'Soit $n$ un entier supérieur ou égal à $2$. Sans factorielle, $%s$ s\'écrit $?$.'
LIBRE = {'requiredForm': {'pattern': 'u'}}
modele('O7b-simplifier-factorielles', 'Simplifier une expression avec des factorielles : cas 2', 'Quotients écrits avec la lettre n.', FACT, 'TSPE-310',
       [M(LIT % '\\dfrac{(n+2)!}{n!}', '', [case('(n+1)(n+2)', E('n+2', 'Un facteur oublié', M_UNF), E(2, 'Soustraction', M_SOUS), **LIBRE)],
          ['$(n+2)!=(n+2)\\times(n+1)\\times n!$ : on simplifie par $n!$.', 'Il reste $(n+1)(n+2)$.'], H7, '', ['(n+1)(n+2)'],
          autres=[('développée', ['n^2+3n+2'], 'correct'), ('expression recopiée', ['\\frac{(n+2)!}{n!}'], 'incorrect')]),
        M(LIT % '\\dfrac{n!}{(n-2)!}', '', [case('n(n-1)', E('n', 'Un facteur oublié', M_UNF), E(2, 'Soustraction', M_SOUS), **LIBRE)],
          ['$n!=n\\times(n-1)\\times(n-2)!$ : on simplifie par $(n-2)!$.', 'Il reste $n(n-1)$.'], H7, '', ['n(n-1)'],
          autres=[('développée', ['n^2-n'], 'correct')]),
        M(LIT % '\\dfrac{(n+1)!}{(n-1)!}', '', [case('n(n+1)', E('n+1', 'Un facteur oublié', M_UNF), E(2, 'Soustraction', M_SOUS), **LIBRE)],
          ['$(n+1)!=(n+1)\\times n\\times(n-1)!$ : on simplifie par $(n-1)!$.', 'Il reste $n(n+1)$.'], H7, '', ['n(n+1)'],
          autres=[('développée', ['n^2+n'], 'correct')])], level=2, delay=90)

# --- Objectif 8 -------------------------------------------------------------------------------
M_REP = "Tu as permis les répétitions : ici, un élément déjà pris ne peut plus servir."
M_ORDRE = "Tu n'as pas compté l'ordre : ici, changer l'ordre donne un autre résultat."
M_ADD = "Les choix des différentes places se multiplient entre eux, ils ne s'additionnent pas."
H8 = "À chaque place, combien d'éléments peut-on encore choisir ?"
ARRA = 'factorial(n)/factorial(n-k)'


def distincts(texte, variables, vals, juste, quoi, produit):
    return M(texte, variables, [case('{{eval:%s}}' % ARRA, E('{{eval:n^k}}', 'Répétitions permises', M_REP), E('{{eval:binom(n,k)}}', 'Ordre oublié', M_ORDRE))],
             [quoi, '$%s={{eval:%s}}$' % (produit, ARRA)], H8, vals, [juste])


P3 = '{{n}}\\times{{eval:n-1}}\\times{{eval:n-2}}'
modele('O8a-listes-sans-repetition', 'Compter des listes sans répétition : cas 1', 'Une seule sorte d\'éléments.', ARRANGEMENTS, 'TSPE-309',
       [distincts('Un code est formé de ${{k}}$ lettres **toutes différentes**, choisies parmi les ${{n}}$ premières lettres de l\'alphabet.\n\n'
                  'Le nombre de codes possibles est $?$.', 'n=6..10 k=3', 'n=6 k=3', '120',
                  "L'ordre des lettres compte et une lettre déjà prise ne sert plus : ${{n}}$ choix, puis ${{eval:n-1}}$, puis ${{eval:n-2}}$.", P3),
        distincts('${{n}}$ athlètes disputent une finale. Trois médailles sont remises : or, argent et bronze.\n\n'
                  'Le nombre de façons de répartir les médailles est $?$.', 'n=7..12 k=3', 'n=8 k=3', '336',
                  "Les trois médailles sont différentes et vont à trois athlètes : ${{n}}$ choix pour l'or, ${{eval:n-1}}$ pour l'argent, ${{eval:n-2}}$ pour le bronze.", P3),
        distincts('Une association de ${{n}}$ membres élit un président, un trésorier et un secrétaire. Personne n\'a deux rôles.\n\n'
                  'Le nombre de résultats possibles est $?$.', 'n=10..20 k=3', 'n=10 k=3', '720',
                  "Les rôles sont différents : ${{n}}$ choix pour le président, ${{eval:n-1}}$ pour le trésorier, ${{eval:n-2}}$ pour le secrétaire.", P3),
        distincts('Une salle a ${{n}}$ casiers libres. Quatre élèves en prennent un chacun.\n\n'
                  'Le nombre de façons d\'attribuer les casiers est $?$.', 'n=6..9 k=4', 'n=6 k=4', '360',
                  "Deux élèves n'ont jamais le même casier : ${{n}}$ choix pour le premier, puis ${{eval:n-1}}$, ${{eval:n-2}}$ et ${{eval:n-3}}$.",
                  P3 + '\\times{{eval:n-3}}')], comb=True)
M_L = "Les éléments qui doivent être différents ne peuvent pas se répéter : il y en a un de moins à chaque choix."
M_C = "Tu as interdit les répétitions partout : une des deux parties du code les permet."
M_P = "On choisit les deux parties du code : leurs nombres de possibilités se multiplient."
H8B = 'Compte séparément les possibilités de chaque partie du code.'


def mixte(texte, variables, vals, juste, r, a, conditions, etapes):
    # r = [base, exposant] de la partie répétable ; a = [n, k] de la partie sans répétition
    rep, sans = '%s^%s' % tuple(r), 'factorial(%s)/factorial(%s-%s)' % (a[0], a[0], a[1])
    return M(texte, variables,
             [case('{{eval:%s*%s}}' % (rep, sans), E('{{eval:%s*%s^%s}}' % (rep, a[0], a[1]), 'Répétitions partout', M_L),
                   E('{{eval:factorial(%s)/factorial(%s-%s)*%s}}' % (r[0], r[0], r[1], sans), 'Répétitions nulle part', M_C),
                   E('{{eval:%s+%s}}' % (rep, sans), 'Addition', M_P))], etapes, H8B, vals, [juste], conditions)


modele('O8b-listes-sans-repetition', 'Compter des listes sans répétition : cas 2', 'Une partie avec répétition, une partie sans.', ARRANGEMENTS, 'TSPE-309',
       [mixte('Un code est formé de ${{p}}$ chiffres de $0$ à $9$, qui peuvent se répéter, suivis de $2$ lettres **différentes** choisies parmi ${{m}}$.\n\n'
              'Le nombre de codes possibles est $?$.', 'p=2..3 m=5..9', 'p=2 m=5', '2000', ['10', 'p'], ['m', '2'], [],
              ['Les chiffres : $10^{ {{p}} }={{eval:10^p}}$ possibilités. Les lettres : ${{m}}\\times{{eval:m-1}}={{eval:m*(m-1)}}$ possibilités.',
               '${{eval:10^p}}\\times{{eval:m*(m-1)}}={{eval:10^p*m*(m-1)}}$']),
        mixte('Un badge porte ${{p}}$ lettres choisies parmi ${{m}}$, qui peuvent se répéter, suivies de $3$ chiffres de $0$ à $9$ **tous différents**.\n\n'
              'Le nombre de badges possibles est $?$.', 'p=2 m=4..8', 'p=2 m=4', '11520', ['m', 'p'], ['10', '3'], [],
              ['Les lettres : ${{m}}^{ {{p}} }={{eval:m^p}}$ possibilités. Les chiffres : $10\\times9\\times8=720$ possibilités.',
               '${{eval:m^p}}\\times720={{eval:m^p*720}}$'])], level=3, delay=120, comb=True)

# --- Objectif 9 -------------------------------------------------------------------------------
M_NN = "Un objet déjà placé ne peut plus servir : il y a un choix de moins à chaque place."
M_NN2 = "Le choix de chaque place se combine avec les autres : on multiplie, on n'additionne pas."
M_CAR = "Après la première place, il reste d'autres places à remplir : continue le produit."
H9 = 'Combien de choix pour la première place ? Et ensuite ?'


def ranger(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:factorial(n)}}', E('{{eval:n^n}}', 'Répétitions permises', M_NN), E('{{eval:n*(n+1)/2}}', 'Addition', M_NN2),
                                     E('{{eval:n*(n-1)}}', 'Deux places seulement', M_CAR))], [quoi, '${{n}}!={{eval:factorial(n)}}$'], H9, vals, [juste])


modele('O9a-ranger', 'Compter les façons de ranger des objets : cas 1', 'Tous les objets, sans contrainte.', PERM, 'TSPE-311',
       [ranger('On aligne ${{n}}$ livres différents sur une étagère.\n\nLe nombre de façons de les ranger est $?$.', 'n=4..7', 'n=4', '24',
               'Un rangement est une permutation des ${{n}}$ livres : ${{n}}$ choix pour la première place, puis un de moins à chaque fois.'),
        ranger('Une anagramme d\'un mot est formée des mêmes lettres, dans un ordre quelconque. Elle peut n\'avoir aucun sens.\n\n'
               'Le nombre d\'anagrammes du mot {{if:n==4|LUNE|{{if:n==5|TIGRE|{{if:n==6|MARCHE|JONGLER}}}}}}, lui-même compris, est $?$.', 'n=4..7', 'n=5', '120',
               'Les ${{n}}$ lettres sont toutes différentes : une anagramme est une permutation de ces lettres.'),
        ranger('${{n}}$ coureurs arrivent l\'un après l\'autre, sans ex æquo.\n\nLe nombre de classements possibles est $?$.', 'n=5..8', 'n=6', '720',
               'Un classement est une permutation des ${{n}}$ coureurs : ${{n}}$ choix pour le premier, puis un de moins à chaque fois.')], comb=True)
M_LIB = "Tu as compté tous les rangements : une place est soumise à une condition."
M_DEUX = "Tu n'as compté qu'une des deux places permises."
M_PLA = "La place imposée est remplie : elle ne multiplie pas le nombre de rangements."
H9B = "Place d'abord l'objet qui a une contrainte, puis range les autres."


def impose(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:factorial(n-1)}}', E('{{eval:factorial(n)}}', 'Contrainte oubliée', M_LIB),
                                     E('{{eval:2*factorial(n-1)}}', 'Place imposée comptée', M_PLA))],
             [quoi, '${{eval:n-1}}!={{eval:factorial(n-1)}}$'], H9B, vals, [juste])


modele('O9b-ranger', 'Compter les façons de ranger des objets : cas 2', 'Un objet a une place imposée.', PERM, 'TSPE-311',
       [impose('On aligne ${{n}}$ livres différents sur une étagère. L\'un d\'eux est un dictionnaire : il doit être **le premier à gauche**.\n\n'
               'Le nombre de façons de les ranger est $?$.', 'n=5..8', 'n=5', '24',
               'Le dictionnaire est placé : il reste à ranger les ${{eval:n-1}}$ autres livres.'),
        impose('Une anagramme d\'un mot est formée des mêmes lettres, dans un ordre quelconque. Elle peut n\'avoir aucun sens.\n\n'
               'Le nombre d\'anagrammes du mot {{if:n==5|TIGRE|{{if:n==6|MARCHE|JONGLER}}}} qui commencent par la lettre {{if:n==5|G|{{if:n==6|C|L}}}} est $?$.',
               'n=5..7', 'n=6', '120', 'La première lettre est placée : il reste à ranger les ${{eval:n-1}}$ autres.'),
        M('On aligne ${{n}}$ personnes pour une photo. La plus grande doit être **à l\'une des deux extrémités**.\n\n'
          'Le nombre de façons de les placer est $?$.', 'n=5..8',
          [case('{{eval:2*factorial(n-1)}}', E('{{eval:factorial(n)}}', 'Contrainte oubliée', M_LIB), E('{{eval:factorial(n-1)}}', 'Une seule extrémité', M_DEUX))],
          ['La plus grande a $2$ places possibles. Il reste à ranger les ${{eval:n-1}}$ autres personnes.',
           '$2\\times{{eval:n-1}}!={{eval:2*factorial(n-1)}}$'], H9B, 'n=5', ['48'])], level=2, delay=90, comb=True)

# --- Objectif 10 ------------------------------------------------------------------------------
M_OC = "Tu as compté l'ordre : ici, le même groupe pris dans un autre ordre ne donne rien de nouveau."
M_OR = "Tu as compté l'ordre et permis les répétitions : ici, ni l'un ni l'autre ne convient."
H10 = "Changer l'ordre dans lequel on choisit donne-t-il un autre résultat ?"


def combi(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:binom(n,k)}}', E('{{eval:binom(n,k)*factorial(k)}}', 'Ordre compté', M_OC), E('{{eval:n^k}}', 'Ordre et répétitions', M_OR))],
             [quoi, '$\\dbinom{ {{n}} }{ {{k}} }={{eval:binom(n,k)}}$'], H10, vals, [juste])


modele('O10-choisir-sans-ordre', "Compter les façons de choisir quand l'ordre ne compte pas", 'Délégation, cartes, grille, poignées de main.', COMBI, 'TSPE-312',
       [combi('Dans une classe de ${{n}}$ élèves, on choisit ${{k}}$ élèves pour visiter une exposition.\n\nLe nombre de groupes possibles est $?$.',
              'n=24..35 k=3..4', 'n=30 k=3', '4060', "Un groupe est une partie à ${{k}}$ éléments de la classe : l'ordre ne compte pas."),
        combi('On prend en même temps ${{k}}$ cartes dans un jeu de ${{n}}$ cartes.\n\nLe nombre de mains possibles est $?$.', 'n=32|52 k=3..5', 'n=32 k=4', '35960',
              "Une main est une partie à ${{k}}$ éléments du jeu : l'ordre ne compte pas."),
        combi('Sur une grille de loterie, on coche ${{k}}$ numéros parmi ${{n}}$.\n\nLe nombre de grilles possibles est $?$.', 'n=20..49 k=4..5', 'n=20 k=5', '15504',
              "Une grille est une partie à ${{k}}$ éléments de l'ensemble des numéros : l'ordre ne compte pas."),
        combi('${{n}}$ personnes se retrouvent. Chacune serre une fois la main de chacune des autres.\n\nLe nombre de poignées de main est $?$.', 'n=6..20 k=2',
              'n=8 k=2', '28', 'Une poignée de main est une paire de personnes : « A avec B » et « B avec A », c\'est la même.')], comb=True)

# --- Objectif 11 ------------------------------------------------------------------------------
M_2N = "Tu as compté tous les mots : garde seulement ceux qui ont le bon nombre de chaque signe."
M_KK = "Tu as multiplié les deux nombres de signes : il faut plutôt choisir des places."
M_ORD = "Deux signes identiques échangés donnent le même mot : l'ordre dans lequel tu choisis les places ne compte pas."
H11 = 'Pour connaitre le mot, il suffit de savoir quelles places occupe une des deux lettres.'


def mots(texte, variables, vals, juste, quoi):
    return M(texte, variables, [case('{{eval:binom(n,k)}}', E('{{eval:2^n}}', 'Tous les mots', M_2N), E('{{eval:k*(n-k)}}', 'Produit', M_KK),
                                     E('{{eval:%s}}' % ARRA, 'Ordre compté', M_ORD))],
             [quoi, '$\\dbinom{ {{n}} }{ {{k}} }={{eval:binom(n,k)}}$'], H11, vals, [juste])


modele('O11a-mots-de-deux-lettres', 'Compter des mots écrits avec deux lettres', 'Lettres A et B, chiffres 0 et 1, succès et échecs.', COMBI, 'TSPE-545',
       [mots('Un mot de ${{n}}$ lettres est écrit avec ${{k}}$ lettres A et ${{eval:n-k}}$ lettres B.\n\nLe nombre de mots possibles est $?$.', 'n=6..10 k=2..4',
             'n=7 k=3', '35', 'Un mot est connu dès qu\'on a choisi les ${{k}}$ places des lettres A parmi les ${{n}}$ places.'),
        mots('Un message est formé de ${{n}}$ chiffres, tous égaux à $0$ ou à $1$.\n\nLe nombre de messages qui contiennent exactement ${{k}}$ fois le chiffre $1$ '
             'est $?$.', 'n=8..12 k=2..4', 'n=8 k=2', '28', 'Un message est connu dès qu\'on a choisi les ${{k}}$ places du chiffre $1$ parmi les ${{n}}$ places.')],
       comb=True)
M_CH = "Tu as multiplié les pas vers la droite par les pas vers le haut : cherche plutôt à quels rangs se placent les pas vers le haut."
M_CT = "Tous les chemins de cette longueur n'arrivent pas au bon point : le nombre de pas dans chaque direction est imposé."
M_OR0 = "Tu as compté les chemins depuis l'origine : regarde bien le point de départ."
H11B = 'Combien de pas vers la droite ? Combien vers le haut ? Il suffit de choisir le rang des uns.'
modele('O11b-chemins-sur-un-quadrillage', 'Compter des chemins sur un quadrillage', "Départ ailleurs qu'à l'origine.", COMBI, 'TSPE-546',
       [M('Sur un quadrillage, on va du point $A({{a}}\\,;{{b}})$ au point $B({{eval:a+p}}\\,;{{eval:b+q}})$. Chaque pas avance d\'une unité, vers la droite ou vers '
          'le haut.\n\nLe nombre de chemins de $A$ à $B$ est $?$.', 'a=1..3 b=1..3 p=2..5 q=2..4',
          [case('{{eval:binom(p+q,q)}}', E('{{eval:p*q}}', 'Produit', M_CH), E('{{eval:2^(p+q)}}', 'Tous les chemins', M_CT),
                E('{{eval:binom(a+p+b+q,b+q)}}', "Depuis l'origine", M_OR0))],
          ['De $A$ à $B$, il y a ${{p}}$ pas vers la droite et ${{q}}$ vers le haut, donc ${{eval:p+q}}$ pas.',
           'Un chemin est connu dès qu\'on a choisi les rangs des ${{q}}$ pas vers le haut : $\\dbinom{ {{eval:p+q}} }{ {{q}} }={{eval:binom(p+q,q)}}$.'],
          H11B, 'a=1 b=2 p=4 q=3', ['35'])], level=2, delay=90, comb=True)
