"""Écrit les 12 modèles neufs du groupe « Moyenne et médiane d'une série qui change » (objectifs 1 à 5), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g1.py scripts/questions/2de-objectifs-statistiques-serie-qui-change
"""
import sys

from commun import EVOLUTION, G, MEDIANE, MOYENNE, case, choix, distinctes, err, groupe, liste, rangees, trois, var, variation

modele = groupe(sys.argv[1], MOYENNE, G)

# --- Objectif 1 : même transformation pour toutes les valeurs -------------------------------------------------------
INCHANGEE = 'Toutes les valeurs changent : la moyenne change avec elles.'
H1A = 'Si chaque valeur augmente du même nombre, que devient leur somme ? Et la moyenne ?'
modele('O1a-meme-nombre-ajoute', 'Calculer une moyenne quand toutes les valeurs changent : cas 1', 'Un même nombre ajouté ou retiré.', '2-369',
       [variation('Une entreprise compte ${{N}}$ salariés. Leur salaire moyen est de ${{S}}~\\unit{€}$. Chaque salarié reçoit une augmentation de ${{b}}~\\unit{€}$.\n\nLe nouveau salaire moyen est de $?~\\unit{€}$.',
                  [var('N', '10|20|40'), var('u', '185..245'), var('S', 'eval:10*u'), var('b', '40|60|80|120')],
                  [case('{{eval:S+b}}', [err('{{eval:S+b/N;d}}', 'Augmentation partagée', 'Chaque salarié reçoit toute l\'augmentation : elle ne se partage pas entre eux.'), err('{{S}}', 'Moyenne inchangée', INCHANGEE),
                                         err('{{eval:S+N*b}}', 'Augmentations additionnées', 'Tu as ajouté le total des augmentations : la moyenne augmente seulement de ce que reçoit chacun.')])],
                  ['On ajoute ${{b}}$ à chaque valeur, donc on ajoute ${{b}}$ à la moyenne.', '${{S}}+{{b}}={{eval:S+b}}$.'], H1A),
        variation('La moyenne des températures relevées par un thermomètre est de ${{eval:m/10;d}}~\\unit{°C}$. On découvre que ce thermomètre affiche toujours ${{b}}~\\unit{°C}$ de trop.\n\nLa moyenne des vraies températures est de $?~\\unit{°C}$.',
                  [var('m', '121..249'), var('b', '2|3|4')],
                  [case('{{eval:m/10-b;d}}', [err('{{eval:m/10+b;d}}', 'Ajouté au lieu de retiré', 'Le thermomètre affiche trop : les vraies températures sont plus basses.'), err('{{eval:m/10;d}}', 'Moyenne inchangée', INCHANGEE),
                                              err('{{eval:(m-b)/10;d}}', 'Dixièmes au lieu des unités', 'Tu as retiré des dixièmes : il faut retirer des degrés entiers.')])],
                  ['On retire ${{b}}$ à chaque valeur, donc on retire ${{b}}$ à la moyenne.', '${{eval:m/10;d}}-{{b}}={{eval:m/10-b;d}}$.'], H1A)],
       [{'N': 20, 'u': 200, 'b': 60}, {'m': 184, 'b': 3}], delay=45)

H1B = 'Si chaque valeur est multipliée par un même nombre, que devient leur somme ? Et la moyenne ?'
BASE = [var('w', '4..30'), var('m', 'eval:5*w'), var('t', '10|20|30|40')]


def pourcent(texte, s, mot, contraire):
    juste = 'm*(1%st/100)' % s
    return variation(texte, BASE, [case('{{eval:%s;d}}' % juste, [err('{{eval:m%st}}' % s, 'Pourcentage pris pour un nombre', 'Un pourcentage de chaque prix n\'est pas un nombre d\'euros : multiplie la moyenne par le coefficient de l\'évolution.'),
                                                                 err('{{eval:m*t/100;d}}', 'Évolution seule', 'C\'est seulement %s : il reste à calculer le nouveau prix moyen.' % mot), err('{{m}}', 'Moyenne inchangée', INCHANGEE)])],
                     ['Chaque prix est multiplié par ${{eval:1%st/100;d}}$, donc la moyenne aussi.' % s, '${{m}}\\times{{eval:1%st/100;d}}={{eval:%s;d}}$.' % (s, juste)], H1B,
                     distinctes(juste, 'm%st' % s, 'm*t/100', 'm') + (['m > t'] if s == '-' else []))


modele('O1b-meme-nombre-multiplie', 'Calculer une moyenne quand toutes les valeurs changent : cas 2', 'Toutes les valeurs multipliées, ou changées d\'un même pourcentage.', '2-369',
       [pourcent('Le prix moyen des articles d\'un magasin est de ${{m}}~\\unit{€}$. Tous les prix augmentent de ${{t}}\\,\\%$.\n\nLe nouveau prix moyen est de $?~\\unit{€}$.', '+', 'l\'augmentation', 'baisse'),
        pourcent('Pendant les soldes, un magasin baisse tous ses prix de ${{t}}\\,\\%$. Avant les soldes, le prix moyen d\'un article était de ${{m}}~\\unit{€}$.\n\nPendant les soldes, le prix moyen est de $?~\\unit{€}$.', '-', 'la baisse', 'hausse'),
        variation('Un devoir est noté sur ${{s}}$. La moyenne des notes est ${{m}}$. Le professeur ramène chaque note sur $20$.\n\nLa moyenne des notes sur $20$ est $?$.', [var('s', '40|50|80|100'), var('r', '9..15'), var('m', 'eval:r*s/20')],
                  [case('{{r}}', [err('{{m}}', 'Moyenne inchangée', INCHANGEE), err('{{eval:m*s/20;d}}', 'Rapport à l\'envers', 'Tu as multiplié par le rapport à l\'envers : une note sur vingt est plus petite que la note de départ.'),
                                  err('{{eval:m-s+20;d}}', 'Barème soustrait', 'On ne retire pas des points à chaque note : on la multiplie par un même nombre.')])],
                  ['Chaque note est multipliée par $\\dfrac{20}{ {{s}} }={{eval:20/s;d}}$, donc la moyenne aussi.', '${{eval:m;d}}\\times{{eval:20/s;d}}={{r}}$.'], H1B)],
       [{'w': 10, 't': 20}, {'w': 12, 't': 30}, {'s': 40, 'r': 12}], delay=60)

H1C = 'La moyenne subit la même transformation que chaque valeur : quel calcul fait-on sur une valeur ?'
modele('O1c-multiplier-puis-ajouter', 'Calculer une moyenne quand toutes les valeurs changent : cas 3', 'Toutes les valeurs multipliées, puis augmentées ou diminuées.', '2-369',
       [variation('Une course en taxi de $x~\\unit{km}$ coûte ${{a}}x+{{b}}$ euros. Un chauffeur a fait des courses de ${{m}}~\\unit{km}$ en moyenne.\n\nLe prix moyen de ses courses est de $?~\\unit{€}$.', [var('a', '2|3'), var('b', '3..7'), var('m', '6..18')],
                  [case('{{eval:a*m+b}}', [err('{{eval:a*m}}', 'Nombre ajouté oublié', 'Tu as oublié la partie fixe du prix : elle est comprise dans chaque course.'), err('{{eval:a*(m+b)}}', 'Ajouté avant de multiplier', 'Tu as ajouté avant de multiplier : la multiplication se fait d\'abord.'),
                                           err('{{eval:m+b}}', 'Multiplication oubliée', 'Tu as oublié de multiplier par le prix d\'un kilomètre.')])],
                  ['Chaque distance $x$ devient ${{a}}x+{{b}}$, donc la moyenne subit le même calcul.', '${{a}}\\times{{m}}+{{b}}={{eval:a*m+b}}$.'], H1C),
        variation('Une série de ${{N}}$ valeurs a pour moyenne ${{m}}$. On remplace chaque valeur $x$ par ${{eval:a/10;d}}x-{{b}}$.\n\nLa nouvelle moyenne est $?$.', [var('N', '12..40'), var('a', '12|15|18|25'), var('b', '2..9'), var('w', '2..8'), var('m', 'eval:10*w')],
                  [case('{{eval:a*m/10-b}}', [err('{{eval:a*m/10}}', 'Nombre retiré oublié', 'Tu as oublié de retirer le nombre : on le retire à chaque valeur, donc à la moyenne.'), err('{{eval:a*(m-b)/10;d}}', 'Retiré avant de multiplier', 'Tu as retiré avant de multiplier : la multiplication se fait d\'abord.'),
                                              err('{{eval:a*m/10-N*b}}', 'Retiré une fois par valeur', 'Tu as retiré le nombre autant de fois qu\'il y a de valeurs : cela vaut pour la somme, pas pour la moyenne.')])],
                  ['La moyenne subit le même calcul que chaque valeur.', '${{eval:a/10;d}}\\times{{m}}-{{b}}={{eval:a*m/10-b}}$.'], H1C)],
       [{'a': 2, 'b': 5, 'm': 11}, {'N': 20, 'a': 15, 'b': 4, 'w': 4}], delay=60)

# --- Objectif 2 : moyenne après un ajout ou un retrait --------------------------------------------------------------
H2 = 'Retrouve d\'abord la somme des valeurs de départ, avec la moyenne et le nombre de valeurs.'
EFFECTIF = 'Le nombre de valeurs a changé : divise la nouvelle somme par le nouveau nombre de valeurs.'
PESER = 'L\'ancienne moyenne et la nouvelle valeur ne comptent pas autant : la première résume plusieurs valeurs. Repars de la somme.'


def ajout(texte, n, m, h):
    """h demi-unités d'écart entre les deux moyennes, vers le haut (s = 1) ou vers le bas (s = 0)."""
    M = '(m+(2*s-1)*h/2)'
    return variation(texte, [var('n', n), var('m', m), var('h', h), var('s', '0|1'), var('v', 'eval:m+(2*s-1)*h*(n+1)/2')],
                     [case('{{eval:%s;d}}' % M, [err('{{eval:(m+v)/2;d}}', 'Moyenne des deux nombres', PESER), err('{{eval:(n*m+v)/n}}', 'Ancien nombre de valeurs', EFFECTIF),
                                                 err('{{m}}', 'Ancienne moyenne', 'C\'est l\'ancienne moyenne : la valeur ajoutée la fait changer.')])],
                     ['Somme des ${{n}}$ valeurs : ${{n}}\\times{{m}}={{eval:n*m}}$.', 'Nouvelle somme : ${{eval:n*m}}+{{v}}={{eval:n*m+v}}$, pour ${{eval:n+1}}$ valeurs.', 'Nouvelle moyenne : $\\dfrac{ {{eval:n*m+v}} }{ {{eval:n+1}} }={{eval:%s;d}}$.' % M],
                     H2, ['mod(h*(n+1),2) == 0', 'v > 0'] + distinctes(M, '(m+v)/2', '(n*m+v)/n', 'm'))


def retrait(texte, n, m, h):
    M = '(m-(2*s-1)*h/2)'
    return variation(texte, [var('n', n), var('m', m), var('h', h), var('s', '0|1'), var('v', 'eval:m+(2*s-1)*h*(n-1)/2')],
                     [case('{{eval:%s;d}}' % M, [err('{{eval:(n*m-v)/n}}', 'Ancien nombre de valeurs', EFFECTIF), err('{{eval:(n*m-v)/(n+1)}}', 'Une valeur de plus', 'Tu as compté une valeur de plus : quand on retire une valeur, il y en a une de moins.'),
                                                 err('{{m}}', 'Ancienne moyenne', 'C\'est l\'ancienne moyenne : le retrait de cette valeur la fait changer.')])],
                     ['Somme des ${{n}}$ valeurs : ${{n}}\\times{{m}}={{eval:n*m}}$.', 'Nouvelle somme : ${{eval:n*m}}-{{v}}={{eval:n*m-v}}$, pour ${{eval:n-1}}$ valeurs.', 'Nouvelle moyenne : $\\dfrac{ {{eval:n*m-v}} }{ {{eval:n-1}} }={{eval:%s;d}}$.' % M],
                     H2, ['mod(h*(n-1),2) == 0', 'v > 0'] + distinctes(M, '(n*m-v)/n', '(n*m-v)/(n+1)', 'm'))


modele('O2a-apres-un-ajout', 'Calculer une moyenne après un ajout ou un retrait : cas 1', 'Une valeur de plus.', '2-371',
       [ajout('Une série de ${{n}}$ valeurs a pour moyenne ${{m}}$. On lui ajoute la valeur ${{v}}$.\n\nLa nouvelle moyenne est $?$.', '4..9', '10..20', '1..4'),
        ajout('Dans un club, les ${{n}}$ membres ont en moyenne ${{m}}$ ans. Un nouveau membre de ${{v}}$ ans arrive.\n\nL\'âge moyen est maintenant de $?$ ans.', '9|11|14|19', '30..40', '1|2')],
       [{'n': 7, 'm': 12, 'h': 3, 's': 1}, {'n': 9, 'm': 32, 'h': 2, 's': 0}], delay=90)
modele('O2b-apres-un-retrait', 'Calculer une moyenne après un ajout ou un retrait : cas 2', 'Une valeur de moins.', '2-371',
       [retrait('Une série de ${{n}}$ valeurs a pour moyenne ${{m}}$. On en retire la valeur ${{v}}$.\n\nLa nouvelle moyenne est $?$.', '5..11', '12..24', '1..4'),
        retrait('Une équipe de ${{n}}$ joueurs a une taille moyenne de ${{m}}~\\unit{cm}$. Un joueur de ${{v}}~\\unit{cm}$ quitte l\'équipe.\n\nLa taille moyenne est maintenant de $?~\\unit{cm}$.', '9|11|13', '178..186', '1|2')],
       [{'n': 6, 'm': 15, 'h': 2, 's': 1}, {'n': 11, 'm': 182, 'h': 1, 's': 0}], delay=90)

# --- Objectif 3 : valeur à ajouter pour une moyenne donnée ----------------------------------------------------------
H3 = 'Quelle somme les valeurs doivent-elles avoir en tout, une fois la nouvelle ajoutée ?'
VISEE = 'C\'est la moyenne voulue : ajouter cette valeur ne suffit pas à l\'atteindre.'


def a_ajouter(texte, n, depart, cible):
    noms = [f'x{i}' for i in range(1, n + 1)]
    somme = '+'.join(noms)
    return variation(texte.replace('LISTE', liste(*noms)), [var(x, depart) for x in noms] + [var('S', 'eval:' + somme), var('M', cible), var('v', f'eval:{n + 1}*M-S')],
                     [case('{{v}}', [err('{{M}}', 'Moyenne voulue', VISEE), err('{{eval:%d*M-S}}' % n, 'Ancien nombre de valeurs', 'Tu as oublié de compter la nouvelle valeur : la somme voulue porte sur une valeur de plus.'),
                                     err('{{eval:2*M-S/%d}}' % n, 'Écart compté une seule fois', 'Dépasser la moyenne voulue du même écart ne suffit pas : les autres valeurs comptent plusieurs fois.')])],
                     [f'Il y aura ${n + 1}$ valeurs : leur somme doit être ${n + 1}\\times{{{{M}}}}={{{{eval:{n + 1}*M}}}}$.', 'Somme actuelle : $' + '+'.join('{{%s}}' % x for x in noms) + '={{S}}$.', f'Valeur à ajouter : ${{{{eval:{n + 1}*M}}}}-{{{{S}}}}={{{{v}}}}$.'],
                     H3, ['v >= 1', 'v <= 20' if n == 4 else 'v <= 40', f'S != {n}*M'] + distinctes('v', 'M', f'{n}*M-S', f'2*M-S/{n}'))


modele('O3a-serie-ecrite', 'Trouver la valeur à ajouter pour obtenir une moyenne : cas 1', 'La série est écrite.', '2-371',
       [a_ajouter('Nadia a eu quatre notes sur $20$ : LISTE.\n\nPour avoir exactement ${{M}}$ de moyenne, elle doit avoir $?$ à la cinquième.', 4, '7..17', '10..15'),
        a_ajouter('Un basketteur a marqué ces nombres de points à ses cinq premiers matchs : LISTE.\n\nPour avoir exactement ${{M}}$ points de moyenne, il doit marquer $?$ points au sixième match.', 5, '8..25', '13..22')],
       [{'x1': 9, 'x2': 13, 'x3': 11, 'x4': 12, 'M': 12}, {'x1': 12, 'x2': 18, 'x3': 9, 'x4': 21, 'x5': 14, 'M': 16}], delay=90)


def moyenne_connue(texte, n, m, k, conditions):
    return variation(texte, [var('n', n), var('m', m), var('k', k), var('M', 'eval:m+k'), var('v', 'eval:M+n*k')],
                     [case('{{v}}', [err('{{M}}', 'Moyenne voulue', VISEE), err('{{eval:n*k}}', 'Ancien nombre de valeurs', 'Tu as oublié de compter la nouvelle valeur : la somme voulue porte sur une valeur de plus.'),
                                     err('{{eval:M+k}}', 'Écart compté une seule fois', 'Dépasser la moyenne voulue du même écart ne suffit pas : l\'ancienne moyenne résume plusieurs valeurs.')])],
                     ['Somme actuelle : ${{n}}\\times{{m}}={{eval:n*m}}$.', 'Somme voulue, avec une valeur de plus : ${{eval:n+1}}\\times{{M}}={{eval:(n+1)*M}}$.', 'Valeur à ajouter : ${{eval:(n+1)*M}}-{{eval:n*m}}={{v}}$.'], H3, conditions + distinctes('v', 'M', 'n*k', 'M+k'))


modele('O3b-moyenne-connue', 'Trouver la valeur à ajouter pour obtenir une moyenne : cas 2', 'On connaît seulement la moyenne et le nombre de valeurs.', '2-371',
       [moyenne_connue('Après ${{n}}$ contrôles notés sur $20$, Hugo a ${{m}}$ de moyenne.\n\nPour avoir exactement ${{M}}$ de moyenne, il doit avoir $?$ au contrôle suivant.', '3..6', '8..15', '1|2', ['v <= 20']),
        moyenne_connue('Une libraire a vendu en moyenne ${{m}}$ livres par jour pendant ${{n}}$ jours.\n\nPour que la moyenne passe à ${{M}}$ livres par jour, elle doit vendre $?$ livres le jour suivant.', '4..9', '30..60', '2..5', [])],
       [{'n': 4, 'm': 12, 'k': 1}, {'n': 5, 'm': 40, 'k': 3}], delay=90)

# --- Objectif 4 : médiane après un ajout ou un retrait --------------------------------------------------------------
H4 = 'Écris la nouvelle série dans l\'ordre croissant, puis compte ses valeurs.'
ANCIENNE = 'C\'est la médiane de l\'ancienne série : range la nouvelle série et cherche son milieu.'
SEULE = 'Le nombre de valeurs est pair : la médiane est la moyenne des deux valeurs du milieu.'
PAS_RANGEE = 'Tu as pris le milieu de la liste sans la ranger : écris d\'abord les valeurs dans l\'ordre croissant.'
TOUTES5 = ['v - x%d != 0' % i for i in range(1, 6)]
modele('O4a-nombre-pair-de-valeurs', 'Trouver une médiane après un ajout ou un retrait : cas 1', 'La nouvelle série a un nombre pair de valeurs.', '2-479',
       [variation(f'On ajoute la valeur ${{{{v}}}}$ à cette série de $5$ valeurs :\n\n{liste("x4", "x1", "x5", "x2", "x3")}\n\nLa médiane de la nouvelle série est $?$.',
                  rangees(5, '4..9', '2..6') + [var('s', '0|1'), var('k', '1..12'), var('v', 'eval:x3+(2*s-1)*k'), var('w', 'eval:s*min(v,x4)+(1-s)*max(v,x2)')],
                  [case('{{eval:(x3+w)/2;d}}', [err('{{x3}}', 'Ancienne médiane', ANCIENNE), err('{{w}}', 'Une seule valeur du milieu', SEULE), err('{{eval:(x5+x2)/2;d}}', 'Liste non rangée', PAS_RANGEE)])],
                  ['La nouvelle série a $6$ valeurs. Dans l\'ordre croissant, les deux du milieu, la $3^\\text{e}$ et la $4^\\text{e}$, sont ${{eval:min(x3,w)}}$ et ${{eval:max(x3,w)}}$.', 'Médiane : $\\dfrac{ {{eval:min(x3,w)}}+{{eval:max(x3,w)}} }{2}={{eval:(x3+w)/2;d}}$.'],
                  H4, ['v > 0'] + TOUTES5 + distinctes('(x3+w)/2', 'x3', 'w', '(x5+x2)/2')),
        variation(f'On retire la valeur ${{{{v}}}}$ de cette série de $7$ valeurs :\n\n{liste("x3", "x7", "x1", "x5", "x2", "x6", "x4")}\n\nLa médiane de la nouvelle série est $?$.',
                  rangees(7, '4..9', '1..5') + [var('s', '0|1'), var('v', 'eval:s*x2+(1-s)*x6'), var('w', 'eval:s*x5+(1-s)*x3')],
                  [case('{{eval:(x4+w)/2;d}}', [err('{{x4}}', 'Ancienne médiane', ANCIENNE), err('{{w}}', 'Une seule valeur du milieu', SEULE), err('{{eval:(x4+x3+x5-w)/2;d}}', 'Valeur retirée du mauvais côté', 'Tu as pris une mauvaise paire de valeurs : barre la valeur retirée dans la série rangée, puis cherche le milieu.')])],
                  ['La nouvelle série a $6$ valeurs. Dans l\'ordre croissant, les deux du milieu, la $3^\\text{e}$ et la $4^\\text{e}$, sont ${{eval:min(x4,w)}}$ et ${{eval:max(x4,w)}}$.', 'Médiane : $\\dfrac{ {{eval:min(x4,w)}}+{{eval:max(x4,w)}} }{2}={{eval:(x4+w)/2;d}}$.'],
                  H4, distinctes('(x4+w)/2', 'x4', 'w'))],
       [{'x1': 5, 'd2': 3, 'd3': 4, 'd4': 6, 'd5': 3, 's': 1, 'k': 2}, {'x1': 4, 'd2': 2, 'd3': 3, 'd4': 2, 'd5': 4, 'd6': 1, 'd7': 5, 's': 0}], noeud=MEDIANE, delay=75)

R4B = 'min(max(v,x3),x4)'
modele('O4b-nombre-impair-de-valeurs', 'Trouver une médiane après un ajout ou un retrait : cas 2', 'La nouvelle série a un nombre impair de valeurs.', '2-479',
       [variation(f'On ajoute la valeur ${{{{v}}}}$ à cette série de $6$ valeurs :\n\n{liste("x4", "x1", "x6", "x2", "x5", "x3")}\n\nLa médiane de la nouvelle série est $?$.',
                  rangees(6, '4..9', '2..6') + [var('k', '1..18'), var('v', 'eval:x1+k'), var('w', 'eval:' + R4B)],
                  [case('{{w}}', [err('{{eval:(x3+x4)/2;d}}', 'Ancienne médiane', ANCIENNE), err('{{x2}}', 'Liste non rangée', PAS_RANGEE), err('{{eval:x3+x4-w}}', 'Valeur voisine', 'Tu es à une place près : la nouvelle série a sept valeurs, avec trois valeurs de chaque côté de la médiane.')])],
                  ['La nouvelle série a $7$ valeurs : la médiane est la $4^\\text{e}$ dans l\'ordre croissant.', 'Médiane : ${{w}}$.'],
                  H4, TOUTES5 + ['v - x6 != 0'] + distinctes('w', '(x3+x4)/2', 'x2', 'x3+x4-w')),
        variation(f'On retire la valeur ${{{{v}}}}$ de cette série de $6$ valeurs :\n\n{liste("x4", "x1", "x6", "x2", "x5", "x3")}\n\nLa médiane de la nouvelle série est $?$.',
                  rangees(6, '4..9', '1..6') + [var('s', '0|1'), var('v', 'eval:s*x2+(1-s)*x5'), var('w', 'eval:s*x4+(1-s)*x3')],
                  [case('{{w}}', [err('{{eval:(x3+x4)/2;d}}', 'Ancienne médiane', ANCIENNE), err('{{eval:x3+x4-w}}', 'Valeur voisine', 'Tu es à une place près : la nouvelle série a cinq valeurs, avec deux valeurs de chaque côté de la médiane.')])],
                  ['La nouvelle série a $5$ valeurs : la médiane est la $3^\\text{e}$ dans l\'ordre croissant.', 'Médiane : ${{w}}$.'], H4)],
       [{'x1': 5, 'd2': 3, 'd3': 4, 'd4': 4, 'd5': 3, 'd6': 2, 'k': 10}, {'x1': 4, 'd2': 2, 'd3': 3, 'd4': 2, 'd5': 4, 'd6': 1, 's': 1}], noeud=MEDIANE, delay=75)

# --- Objectif 5 : augmente, diminue ou ne change pas ----------------------------------------------------------------
TROIS = choix(EVOLUTION, melanger=False)
H5M = 'Ce qui compte, c\'est de savoir si les valeurs qui changent tirent la moyenne vers le haut ou vers le bas.'
C012 = [var('t', '0|1|2'), var('g', 'eval:1-t')]
modele('O5a-la-moyenne', 'Dire comment change la moyenne ou la médiane : cas 1', 'La moyenne.', '2-371',
       [variation('La moyenne d\'une série de ${{n}}$ valeurs est ${{m}}$. On ajoute à cette série la valeur ${{v}}$.\n\nLa moyenne…\n\n' + TROIS, [var('n', '6..30'), var('m', '20..60')] + C012 + [var('k', '1..15'), var('v', 'eval:m+g*k')],
                  [trois('t', 'Compare la valeur ajoutée à la moyenne : est-elle plus grande, plus petite ou égale ?')],
                  ['{{if:t==0|La valeur ajoutée, ${{v}}$, est plus grande que la moyenne, ${{m}}$ : la moyenne augmente.|{{if:t==1|La valeur ajoutée est égale à la moyenne : la moyenne ne change pas.|La valeur ajoutée, ${{v}}$, est plus petite que la moyenne, ${{m}}$ : la moyenne diminue.}}}}'], H5M),
        variation('La moyenne d\'une série de ${{n}}$ valeurs est ${{m}}$. On retire de cette série la valeur ${{v}}$.\n\nLa moyenne…\n\n' + TROIS, [var('n', '6..30'), var('m', '20..60')] + C012 + [var('k', '1..15'), var('v', 'eval:m-g*k')],
                  [trois('t', 'Imagine que l\'on retire une très petite valeur : la moyenne de celles qui restent est-elle plus grande ou plus petite ?')],
                  ['{{if:t==0|On retire une valeur plus petite que la moyenne : la moyenne augmente.|{{if:t==1|On retire une valeur égale à la moyenne : la moyenne ne change pas.|On retire une valeur plus grande que la moyenne : la moyenne diminue.}}}}'], H5M),
        variation(f'Dans la série {liste("x3", "x1", "x5", "x2", "x4")}, on remplace ${{{{x1}}}}$ par ${{{{p}}}}$ et ${{{{x4}}}}$ par ${{{{q}}}}$.\n\nLa moyenne…\n\n' + TROIS, rangees(5, '12..18', '2..6') + C012 + [var('a', '1..6'), var('k', '1..4'), var('p', 'eval:x1+a+max(g,0)*k'), var('q', 'eval:x4-a-max(-g,0)*k')],
                  [trois('t', 'Compare ce que l\'on ajoute à une valeur et ce que l\'on retire à l\'autre : que devient la somme ?')],
                  ['L\'une des valeurs augmente de ${{eval:p-x1}}$, l\'autre diminue de ${{eval:x4-q}}$.', '{{if:t==0|La somme augmente, donc la moyenne augmente.|{{if:t==1|La somme ne change pas, donc la moyenne non plus.|La somme diminue, donc la moyenne diminue.}}}}'],
                  'Le nombre de valeurs ne change pas : que devient la somme ?', ['q > 0'])],
       [{'n': 10, 'm': 30, 't': 0, 'k': 5}, {'n': 10, 'm': 30, 't': 0, 'k': 5}, {'x1': 12, 'd2': 3, 'd3': 4, 'd4': 2, 'd5': 5, 't': 1, 'a': 4, 'k': 2}], delay=45)

H5D = 'Seule la place des valeurs compte : combien y en a-t-il de chaque côté de la médiane, avant et après ?'
I = [var('t', '0|1|2'), var('h', 'eval:max(1-t,0)'), var('b', 'eval:max(t-1,0)')]
MESSAGE = 'Compare les nouvelles valeurs à la médiane : de quel côté se trouvent-elles ?'
modele('O5b-la-mediane', 'Dire comment change la moyenne ou la médiane : cas 2', 'La médiane.', '2-479',
       [variation(f'Dans la série {liste("x4", "x1", "x5", "x3", "x2")}, on remplace ${{{{u}}}}$ par ${{{{v}}}}$.\n\nLa médiane…\n\n' + TROIS,
                  rangees(5, '6..12', '2..6') + I + [var('k', '1..5'), var('u', 'eval:h*x1+(1-h)*x5'), var('v', 'eval:h*(x3+k)+b*(x3-k)+(1-h-b)*(x5+k)')],
                  [trois('t', MESSAGE)], ['La médiane de départ est ${{x3}}$, la $3^\\text{e}$ valeur dans l\'ordre croissant.',
                                          '{{if:t==0|Une valeur passe d\'en dessous à au-dessus de ${{x3}}$ : la médiane augmente.|{{if:t==1|Il y a toujours deux valeurs de chaque côté de ${{x3}}$ : la médiane ne change pas.|Une valeur passe d\'au-dessus à en dessous de ${{x3}}$ : la médiane diminue.}}}}'], H5D),
        variation(f'À la série {liste("x4", "x1", "x5", "x3", "x2")}, on ajoute les valeurs ${{{{u}}}}$ et ${{{{v}}}}$.\n\nLa médiane…\n\n' + TROIS,
                  rangees(5, '8..12', '2..6') + I + [var('k', '1..5'), var('l', '1..5'), var('u', 'eval:x3+h*k-(1-h)*k'), var('v', 'eval:x3+(1-b)*l-b*l')],
                  [trois('t', MESSAGE)], ['La médiane de départ est ${{x3}}$, la $3^\\text{e}$ valeur dans l\'ordre croissant.',
                                          '{{if:t==0|On ajoute deux valeurs plus grandes que ${{x3}}$ : la médiane augmente.|{{if:t==1|On ajoute une valeur de chaque côté de ${{x3}}$ : la médiane ne change pas.|On ajoute deux valeurs plus petites que ${{x3}}$ : la médiane diminue.}}}}'], H5D, ['u != v'])],
       [{'x1': 6, 'd2': 3, 'd3': 4, 'd4': 5, 'd5': 2, 't': 1, 'k': 3}, {'x1': 8, 'd2': 3, 'd3': 4, 'd4': 5, 'd5': 2, 't': 2, 'k': 3, 'l': 1}], noeud=MEDIANE, delay=60)

DEUX = 'La moyenne…\n\n' + TROIS + '\n\nLa médiane…\n\n' + TROIS


def extreme(texte, variables, unite):
    """c = 0 : le maximum grandit ; c = 1 : le minimum diminue ; c = 2 : le maximum passe sous la médiane."""
    c = [var('c', '0|1|2'), var('h', 'eval:max(1-c,0)'), var('b', 'eval:max(c-1,0)'), var('o', 'eval:1-h-b'), var('u', 'eval:o*x1+(1-o)*x5'), var('v', 'eval:' + unite), var('t', 'eval:2-2*h'), var('r', 'eval:1+b')]
    return variation(texte + '\n\n' + DEUX, variables + c,
                     [trois('t', 'La moyenne dépend de toutes les valeurs : la somme a-t-elle augmenté ou diminué ?'), trois('r', 'La médiane dépend de la place des valeurs : combien y en a-t-il encore de chaque côté ?')],
                     ['{{if:v>u|La somme augmente, donc la moyenne augmente.|La somme diminue, donc la moyenne diminue.}}', '{{if:c==2|La valeur changée passe sous la médiane, ${{x3}}$ : la médiane diminue.|Il y a toujours deux valeurs de chaque côté de ${{x3}}$ : la médiane ne change pas.}}'],
                     'Regarde séparément la somme des valeurs, puis la valeur du milieu.', ['v > 0', 'v - x1 != 0', 'v - x2 != 0'])


modele('O5c-les-deux', 'Dire comment change la moyenne ou la médiane : cas 3', 'La moyenne et la médiane, quand une seule valeur extrême change.', '2-371',
       [extreme(f'Dans la série {liste("x4", "x1", "x5", "x3", "x2")}, on remplace ${{{{u}}}}$ par ${{{{v}}}}$.', rangees(5, '9..14', '2..5') + [var('k', '1..6')], 'h*(x5+5*k)+o*(x1-k)+b*(x3-k)'),
        extreme('Voici les salaires, en euros, des cinq employés d\'un magasin :\n\n' + liste('x2', 'x5', 'x1', 'x3', 'x4') + '\n\nUn seul salaire change : celui de ${{u}}~\\unit{€}$ passe à ${{v}}~\\unit{€}$.', [var('y', '181..195'), var('x1', 'eval:10*y')]
                + [w for i in range(2, 6) for w in (var(f'd{i}', '5..15'), var(f'x{i}', f'eval:x{i - 1}+10*d{i}'))] + [var('k', '1..8')], 'h*(x5+100*k)+o*(x1-10*k)+b*(x3-10*k)')],
       [{'x1': 10, 'd2': 3, 'd3': 4, 'd4': 5, 'd5': 2, 'k': 3, 'c': 0}, {'y': 185, 'd2': 6, 'd3': 7, 'd4': 8, 'd5': 9, 'k': 3, 'c': 2}], delay=60)
