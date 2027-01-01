"""Groupe « Situations concrètes » : O13a, O14a, O14b, O15a, O15b.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-affines/g4.py scripts/questions/3e-objectifs-fonctions-affines-situations
"""
import sys

from affines import *  # noqa: F403

modele = groupe(sys.argv[1], DROITE)


def eu(x):
    return '$%s~\\unit{€}$' % x


# --- O13a : le prix par unité d'abord --------------------------------------------------------------------------------------
H13 = 'Écris le calcul pour $2$, puis pour $3$ : quel nombre est multiplié à chaque fois, quel nombre ne change pas ?'
ORDRE = 'Nombres échangés', 'Cherche quel nombre se répète : c\'est lui qui multiplie $x$.'
TOUT = 'Tout multiplié', 'Une partie ne se compte qu\'une fois : elle ne multiplie pas $x$.'


def traduire(enonce, moins, variables, etape):
    attendu = '{{p}}-{{r}}x' if moins else '{{r}}x+{{p}}'
    autres = [err('{{p}}+{{r}}x', 'Sens de variation', 'La quantité diminue : il faut soustraire.'), err('{{r}}x-{{p}}', 'Ordre de la soustraction', 'On part de la quantité de départ, et on enlève ce qui disparaît.')] if moins else [err('{{p}}x+{{r}}', *ORDRE), err('{{eval:r+p}}x', *TOUT)]
    return variation(enonce + '\n\n$f(x)=?$', variables, [expression(attendu, autres)], [etape, '$f(x)=%s$.' % attendu], H13, ['p != r'])


modele('O13a-traduire-situation', 'Écrire la fonction affine qui traduit une situation', 'Le nombre qui se répète est donné en premier.', '3-066',
       [traduire('Une plombière demande ' + eu('{{r}}') + ' par heure de travail, plus ' + eu('{{p}}') + ' de déplacement. On note $f(x)$ le prix, en euros, pour $x$ heures de travail.', False, [var('r', '30..60'), var('p', '15..29')], 'Les $x$ heures coûtent ${{r}}\\times x$ ; le déplacement se paie une seule fois, ${{p}}$.'),
        traduire('Un site vend des affiches à ' + eu('{{r}}') + ' l\'une, avec ' + eu('{{p}}') + ' de frais de livraison pour toute la commande. On note $f(x)$ le prix, en euros, d\'une commande de $x$ affiches.', False, [var('r', '6..15'), var('p', '3..5')], 'Les $x$ affiches coûtent ${{r}}\\times x$ ; la livraison se paie une seule fois, ${{p}}$.'),
        traduire('Une pompe enlève ${{r}}$ litres d\'eau par minute. Au départ, le bassin contient ${{p}}$ litres. On note $f(x)$ le volume d\'eau, en litres, qui reste dans le bassin au bout de $x$ minutes.', True, [var('r', '5..20'), var('m', '20..40'), var('p', 'eval:r*m')], 'Au départ, il y a ${{p}}$ litres ; en $x$ minutes, la pompe enlève ${{r}}\\times x$.')],
       [{'r': 40, 'p': 25}, {'r': 9, 'p': 4}, {'r': 10, 'm': 30}],
       [spec('autre ordre', 0, '25+40x', 'correct', {'r': 40, 'p': 25}), spec('autre ordre', 2, '-10x+300', 'correct', {'r': 10, 'm': 30, 'p': 300})], delay=60)

# --- O14 : problèmes sans formule ---------------------------------------------------------------------------------------------
ESC = 'Une salle d\'escalade demande ' + eu('{{p}}') + ' d\'inscription, puis ' + eu('{{r}}') + ' par séance.'
BOU = 'Une bougie mesure ${{p}}$ cm. Allumée, elle raccourcit de ${{r}}$ cm par heure.'
TEM = 'Au pied d\'une montagne, il fait ${{p}}$ °C. La température baisse de $6$ °C à chaque kilomètre de montée.'
H14 = 'Note $x$ le nombre %s et écris la quantité étudiée en fonction de $x$. Que faut-il remplacer par ${{n}}$ ?'
OUBLI = 'Départ oublié', 'Tu as calculé seulement la partie qui change : il manque la valeur de départ.'
AJOUT = 'Sens de variation', 'La quantité diminue : il faut soustraire, pas ajouter.'
VE, VB, VT = [var('p', '20..50'), var('r', '6..12'), var('n', '4..15')], [var('p', '20..30'), var('r', '2|3'), var('n', '3..8')], [var('p', '5..20'), var('n', '2..4')]
modele('O14a-probleme-image', 'Résoudre un problème avec une fonction affine : calculer un résultat', 'Aucune formule donnée.', '3-066',
       [variation(ESC + '\n\nPour ${{n}}$ séances, on paie en tout $?$ €.', VE, [nombre('{{eval:r*n+p}}', [err('{{eval:r*n}}', 'Inscription oubliée', 'Tu as oublié l\'inscription : on l\'ajoute au prix des séances.'), err('{{eval:(r+p)*n}}', 'Inscription répétée', 'L\'inscription se paie une seule fois, pas à chaque séance.'), err('{{eval:r+p*n}}', 'Nombres échangés', 'C\'est le prix d\'une séance qu\'on multiplie par le nombre de séances.')])],
                  ['Pour $x$ séances, on paie ${{r}}x+{{p}}$ euros.', 'Pour $x={{n}}$, on paie ${{r}}\\times{{n}}+{{p}}={{eval:r*n+p}}$ euros.'], H14 % 'de séances', ['r != n']),
        variation(BOU + '\n\nAu bout de ${{n}}$ heures, elle mesure $?$ cm.', VB, [nombre('{{eval:p-r*n}}', [err('{{eval:p+r*n}}', *AJOUT), err('{{eval:r*n}}', 'Longueur brûlée', 'C\'est la longueur qui a brûlé : on demande celle qui reste.'), err('{{eval:p-r}}', 'Une seule heure', 'Tu as compté une seule heure : la bougie brûle pendant ${{n}}$ heures.')])],
                  ['Au bout de $x$ heures, la bougie mesure ${{p}}-{{r}}x$ cm.', 'Pour $x={{n}}$, elle mesure ${{p}}-{{r}}\\times{{n}}={{eval:p-r*n}}$ cm.'], H14 % 'd\'heures', ['p-r*n > 0', 'p-r*n != r*n']),
        variation(TEM + '\n\nAprès ${{n}}$ kilomètres de montée, il fait $?$ °C.', VT, [nombre('{{eval:p-6*n}}', [err('{{eval:p+6*n}}', *AJOUT), err('{{eval:6*n-p}}', 'Ordre de la soustraction', 'On part de la température du bas et on enlève la baisse : vérifie le signe.'), err('{{eval:p-6}}', 'Un seul kilomètre', 'Tu as compté un seul kilomètre : on en monte ${{n}}$.')])],
                  ['Après $x$ kilomètres de montée, il fait ${{p}}-6x$ degrés.', 'Pour $x={{n}}$, il fait ${{p}}-6\\times{{n}}={{eval:p-6*n}}$ degrés.'], H14 % 'de kilomètres', ['p != 6*n'])],
       [{'p': 30, 'r': 8, 'n': 10}, {'p': 24, 'r': 2, 'n': 5}, {'p': 10, 'n': 3}], delay=75)

H14B = 'Note $x$ le nombre cherché et écris la quantité étudiée en fonction de $x$. À quel nombre doit-elle être égale ?'
modele('O14b-probleme-antecedent', 'Résoudre un problème avec une fonction affine : retrouver le nombre de départ', 'Aucune formule donnée.', '3-066',
       [variation(ESC + '\n\nAvec ' + eu('{{y}}') + ' en tout, on a payé $?$ séances.', VE + [var('y', 'eval:r*n+p')], [nombre('{{n}}', [err('{{eval:y/r}}', 'Inscription oubliée', 'Enlève d\'abord l\'inscription du prix payé, puis divise.'), err('{{eval:y-p}}', 'Division oubliée', 'Tu as trouvé le prix des séances : divise-le par le prix d\'une séance.'), err('{{eval:(y+p)/r}}', 'Inscription ajoutée', 'Il faut enlever l\'inscription du prix payé, pas l\'ajouter.')])],
                  ['Pour $x$ séances, on paie ${{r}}x+{{p}}$ euros : on cherche $x$ tel que ${{r}}x+{{p}}={{y}}$.', '${{r}}x={{y}}-{{p}}={{eval:r*n}}$.', '$x=\\dfrac{ {{eval:r*n}} }{ {{r}} }={{n}}$.'], H14B, ['r != n']),
        variation(BOU + '\n\nElle mesure ${{y}}$ cm au bout de $?$ heures.', VB + [var('y', 'eval:p-r*n')], [nombre('{{n}}', [err('{{eval:y/r}}', 'Départ oublié', 'Cherche d\'abord la longueur qui a brûlé, puis divise.'), err('{{eval:p-y}}', 'Division oubliée', 'Tu as trouvé la longueur qui a brûlé : divise-la par la longueur brûlée en une heure.'), err('{{eval:(p+y)/r}}', 'Longueurs ajoutées', 'La longueur brûlée est la différence entre les deux longueurs, pas leur somme.')])],
                  ['Au bout de $x$ heures, elle mesure ${{p}}-{{r}}x$ cm : on cherche $x$ tel que ${{p}}-{{r}}x={{y}}$.', '${{r}}x={{p}}-{{y}}={{eval:r*n}}$.', '$x=\\dfrac{ {{eval:r*n}} }{ {{r}} }={{n}}$.'], H14B, ['y > 0', 'y != r*n']),
        variation(TEM + '\n\nIl fait ${{y}}$ °C après $?$ kilomètres de montée.', VT + [var('y', 'eval:p-6*n')], [nombre('{{n}}', [err('{{eval:p-y}}', 'Division oubliée', 'Tu as trouvé la baisse totale : divise-la par la baisse à chaque kilomètre.'), err('{{eval:(p+y)/6}}', 'Erreur de signe', 'La baisse est la différence entre les deux températures : attention au signe.')])],
                  ['Après $x$ kilomètres, il fait ${{p}}-6x$ degrés : on cherche $x$ tel que ${{p}}-6x={{y}}$.', '$6x={{p}}-{{eval:y;()}}={{eval:6*n}}$.', '$x=\\dfrac{ {{eval:6*n}} }{6}={{n}}$.'], H14B, ['y != 0', 'p+y != 0'])],
       [{'p': 30, 'r': 8, 'n': 10}, {'p': 24, 'r': 2, 'n': 5}, {'p': 10, 'n': 3}], delay=90)

# --- O15 : deux tarifs -----------------------------------------------------------------------------------------------------------
H15 = 'Note $x$ le nombre d\'entrées et écris les deux prix en fonction de $x$. À quelle condition sont-ils égaux ?'
modele('O15a-tarifs-egaux', 'Comparer deux tarifs : trouver quand ils sont égaux', 'Équation avec des x des deux côtés.', '3-066',
       [variation('Une piscine propose deux tarifs.\n\n- Tarif A : ' + eu('{{a}}') + ' par entrée.\n- Tarif B : un abonnement de ' + eu('{{b}}') + ', puis ' + eu('{{c}}') + ' par entrée.\n\nLes deux tarifs coûtent le même prix pour $?$ entrées.',
                  [var('c', '2..5'), var('w', '2..4'), var('n', '6..15'), var('a', 'eval:c+w'), var('b', 'eval:w*n')],
                  [nombre('{{n}}', [err('{{eval:b/a}}', 'Prix B oublié', 'Avec le tarif B, on paie aussi chaque entrée : compte-la dans l\'équation.'), err('{{eval:b/(a+c)}}', 'Prix ajoutés', 'Soustrais les deux prix d\'une entrée au lieu de les ajouter.'), err('{{b}}', 'Abonnement recopié', 'Ce nombre est un prix : on cherche un nombre d\'entrées.')])],
                  ['Pour $x$ entrées, on paie ${{a}}x$ euros avec le tarif A et ${{c}}x+{{b}}$ euros avec le tarif B.', '${{a}}x={{c}}x+{{b}}$ donne ${{w}}x={{b}}$.', '$x=\\dfrac{ {{b}} }{ {{w}} }={{n}}$ donc, pour ${{n}}$ entrées, on paie ${{eval:a*n}}$ euros avec chaque tarif.'], H15),
        variation('Un musée propose deux tarifs.\n\n- Tarif A : une carte à ' + eu('{{p}}') + ', puis ' + eu('{{a}}') + ' par entrée.\n- Tarif B : une carte à ' + eu('{{b}}') + ', puis ' + eu('{{c}}') + ' par entrée.\n\nLes deux tarifs coûtent le même prix pour $?$ entrées.',
                  [var('p', '5..15'), var('c', '2..5'), var('w', '2..4'), var('n', '6..15'), var('a', 'eval:c+w'), var('b', 'eval:p+w*n')],
                  [nombre('{{n}}', [err('{{eval:b/w}}', 'Carte A oubliée', 'Le tarif A a aussi une carte à payer : compte-la dans l\'équation.'), err('{{eval:(b+p)/w}}', 'Cartes ajoutées', 'Soustrais les prix des deux cartes au lieu de les ajouter.'), err('{{eval:b-p}}', 'Division oubliée', 'Tu as trouvé l\'écart entre les deux cartes : divise-le par l\'écart entre les prix d\'une entrée.')])],
                  ['Pour $x$ entrées, on paie ${{a}}x+{{p}}$ euros avec le tarif A et ${{c}}x+{{b}}$ euros avec le tarif B.', '${{a}}x+{{p}}={{c}}x+{{b}}$ donne ${{w}}x={{b}}-{{p}}={{eval:w*n}}$.', '$x=\\dfrac{ {{eval:w*n}} }{ {{w}} }={{n}}$ donc, pour ${{n}}$ entrées, on paie ${{eval:a*n+p}}$ euros avec chaque tarif.'], H15)],
       [{'c': 3, 'w': 2, 'n': 10}, {'p': 10, 'c': 3, 'w': 2, 'n': 8}], delay=120)


def graphique(lieu, a, ymax, grille_y, cs, ns):
    b = f'({a}-c)*n'
    corps = f'f(x) = {a}*x sur [0 ; 10]   bleu   nom=A\ng(x) = {{{{c}}}}*x+({{{{eval:{b}}}}}) sur [0 ; 10]   rouge   nom=B'
    repere = ('0 ; 10', f'0 ; {ymax}')
    axes = 'x = Entrées ; y = Prix (€)'
    return variation(f'{lieu} propose un tarif A, sans abonnement, et un tarif B, avec abonnement. Le prix à payer est tracé en fonction du nombre d\'entrées.\n\n' + courbe(*repere, corps, 'Deux droites A et B, qui se coupent : le prix avec chaque tarif en fonction du nombre d\'entrées.', f'1 ; {grille_y}', axes=axes)
                     + '\n\nLes deux tarifs coûtent le même prix pour $?$ entrées.\n\nPour ${{k}}$ entrées, le moins cher est :\n\n' + choix(['le tarif A', 'le tarif B'], melanger=False),
                     [var('c', cs), var('n', ns), var('d', '1..2;±'), var('k', 'eval:n+d')],
                     [nombre('{{n}}', [err(f'{{{{eval:{a}*n}}}}', 'Prix lu', 'Tu as lu le prix : le nombre d\'entrées se lit sur l\'axe horizontal.'), err(f'{{{{eval:{b}}}}}', 'Abonnement lu', 'C\'est le prix de l\'abonnement : cherche le point où les deux droites se coupent.')]),
                      case('{{if:d>0|1|0}}', [err('{{if:d>0|0|1}}', 'Droite du haut', 'Le tarif le moins cher est celui dont la droite est en dessous.')])],
                     [f'Les deux droites se coupent au point $({{{{n}}}}\\,;{{{{eval:{a}*n}}}})$ donc, pour ${{{{n}}}}$ entrées, on paie ${{{{eval:{a}*n}}}}$ euros avec chaque tarif.', 'Pour ${{k}}$ entrées, c\'est la droite {{if:d>0|B|A}} qui est en dessous : le tarif {{if:d>0|B|A}} est le moins cher.'],
                     'Cherche le point commun aux deux droites. Ensuite, place-toi au-dessus de ${{k}}$ : quelle droite est la plus basse ?')


modele('O15b-tarifs-graphique', 'Comparer deux tarifs sur un graphique', 'Point commun des deux droites, puis tarif le moins cher.', '3-066',
       [graphique('Un parc', 10, 100, 10, '2|4|5', '4|5|6|8'), graphique('Une patinoire', 5, 50, 5, '1|2|3', '4..8')],
       [[{'c': 5, 'n': 6, 'd': 2}, {'c': 4, 'n': 5, 'd': -1}], {'c': 2, 'n': 5, 'd': 1}], delay=75)
