"""Écrit les 11 modèles neufs du groupe « Modéliser par une fonction » (objectifs 18 à 22).

Usage : python3 docs/wip/questions/objectifs-2de-fonctions/g4.py scripts/questions/2de-objectifs-fonctions-modeliser
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], GEN, N)
LIBRE = {'constraints': {'form': 'off', 'products': 'off'}}
FX = '\n\n$f(x)=?$'
AX = '\n\n$A(x)=?$'

# --- Objectif 18 : exprimer une grandeur en fonction d'une autre -----------------------------------------------------
H18 = 'Écris le calcul pour $x=1$, puis pour $x=2$ : que devient-il pour $x$ ?'
INVERSE = 'Tu as inversé les deux nombres : lequel est répété $x$ fois ?'


def monte(texte, variables, quoi):
    return variation(texte + FX, variables, [case('{{p}}+{{r}}x', [err('{{r}}+{{p}}x', 'Nombres inversés', INVERSE), err('{{r}}x', 'Part fixe oubliée', 'Tu as oublié la part fixe, celle de $x=0$.')])],
                     [quoi, '$f(x)={{p}}+{{r}}x$'], H18, ['p != r'])


def baisse(texte, variables, quoi):
    return variation(texte + FX, variables, [case('{{p}}-{{r}}x', [err('{{p}}+{{r}}x', 'Sens de variation', 'La grandeur augmente-t-elle ou diminue-t-elle ?'), err('{{r}}x-{{p}}', 'Soustraction à l\'envers', 'On part de ${{p}}$ et on retire : dans quel ordre s\'écrit la soustraction ?')])],
                     [quoi, '$f(x)={{p}}-{{r}}x$'], H18, ['p != r'])


modele('O18a-grandeur-affine', 'Exprimer une grandeur en fonction d\'une autre : cas 1', 'Une part fixe et une part variable.', '2-495',
       [monte('Un taxi demande ${{p}}~\\unit{€}$ de prise en charge, plus ${{r}}~\\unit{€}$ par kilomètre. On note $f(x)$ le prix, en euros, d\'une course de $x$ kilomètres.', [var('p', '4..9'), var('r', '2|3')], 'La prise en charge se paie une fois : ${{p}}$. Les $x$ kilomètres coûtent ${{r}}\\times x$.'),
        monte('Un bassin contient ${{p}}~\\unit{L}$ d\'eau. On ouvre un robinet qui verse ${{r}}~\\unit{L}$ par minute. On note $f(x)$ le volume d\'eau, en litres, au bout de $x$ minutes.', [var('p', '40..90'), var('r', '6..15')], 'Au départ, il y a ${{p}}~\\unit{L}$. En $x$ minutes, on ajoute ${{r}}\\times x$.'),
        baisse('Une bougie mesure ${{p}}~\\unit{cm}$. Allumée, elle raccourcit de ${{r}}~\\unit{cm}$ par heure. On note $f(x)$ sa hauteur, en centimètres, au bout de $x$ heures.', [var('p', '18..30'), var('r', '2..4')], 'Au départ, elle mesure ${{p}}~\\unit{cm}$. En $x$ heures, elle perd ${{r}}\\times x$.'),
        baisse('Une carte de cantine est chargée de ${{p}}~\\unit{€}$. Chaque repas coûte ${{r}}~\\unit{€}$. On note $f(x)$ la somme, en euros, qui reste sur la carte après $x$ repas.', [var('p', '60..100'), var('r', '3..6')], 'Au départ, il y a ${{p}}~\\unit{€}$. Les $x$ repas coûtent ${{r}}\\times x$.')],
       [{'p': 7, 'r': 2}, {'p': 50, 'r': 8}, {'p': 20, 'r': 3}, {'p': 80, 'r': 4}], options=LIBRE, delay=60)
PER = [var('s', '6..20'), var('P', 'eval:2*s')]
E18B = [err('x({{P}}-x)', 'Périmètre entier', 'Longueur et largeur font ensemble la moitié du périmètre.'), err('x({{P}}-2x)', 'Autre côté non divisé', 'Il y a deux longueurs : partage ce qui reste en deux.')]
modele('O18b-aire-rectangle', 'Exprimer une grandeur en fonction d\'une autre : cas 2', 'Aire d\'un rectangle dont on connaît le périmètre.', '2-495',
       [variation(t + AX, PER, [case('x({{s}}-x)', E18B)], ['Les deux dimensions font ensemble la moitié du périmètre : ${{s}}~\\unit{cm}$. L\'autre dimension mesure ${{s}}-x$.', '$A(x)=x({{s}}-x)$'], 'Exprime d\'abord l\'autre dimension avec $x$.')
        for t in ('Un rectangle a un périmètre de ${{P}}~\\unit{cm}$. On note $x$ sa largeur, en centimètres, et $A(x)$ son aire, en centimètres carrés.',
                  'Avec une ficelle de ${{P}}~\\unit{cm}$, on forme un rectangle. On note $x$ l\'une de ses dimensions, en centimètres, et $A(x)$ son aire, en centimètres carrés.')],
       [{'s': 9}] * 2, options=LIBRE, delay=75)
H18C = 'Calcule l\'aire totale, puis l\'aire qu\'on enlève.'
modele('O18c-aire-soustraction', 'Exprimer une grandeur en fonction d\'une autre : cas 3', 'Aire obtenue par soustraction.', '2-495',
       [variation('Dans un carré de côté ${{c}}~\\unit{cm}$, on découpe un carré de côté $x~\\unit{cm}$. On note $A(x)$ l\'aire qui reste, en centimètres carrés.' + AX, [var('c', '5..12')],
                  [case('{{eval:c^2}}-x^2', [err('({{c}}-x)^2', 'Carré de la différence', 'Calcule séparément les deux aires, puis soustrais.'), err('{{eval:c^2}}-4x', 'Périmètre au lieu de l\'aire', 'L\'aire d\'un carré, c\'est le côté multiplié par lui-même.')])],
                  ['Aire du grand carré : ${{eval:c^2}}$. Aire enlevée : $x^2$.', '$A(x)={{eval:c^2}}-x^2$'], H18C),
        variation('Un jardin rectangulaire mesure ${{l}}~\\unit{m}$ sur ${{h}}~\\unit{m}$. Le long d\'un côté de ${{h}}~\\unit{m}$, on trace une allée de largeur $x~\\unit{m}$. On note $A(x)$ l\'aire du jardin qui reste, en mètres carrés.' + AX, [var('l', '12..20'), var('h', '6..10')],
                  [case('{{eval:l*h}}-{{h}}x', [err('{{eval:l*h}}-{{l}}x', 'Mauvais côté', 'L\'allée longe le côté de ${{h}}$ mètres : quelle est sa longueur ?'), err('{{eval:l*h}}-x', 'Largeur au lieu de l\'aire', 'Il faut enlever l\'aire de l\'allée, pas sa largeur.')])],
                  ['Aire du jardin : ${{l}}\\times{{h}}={{eval:l*h}}$. Aire de l\'allée : ${{h}}\\times x$.', '$A(x)={{eval:l*h}}-{{h}}x$'], H18C),
        variation('Dans une plaque rectangulaire de ${{l}}~\\unit{cm}$ sur ${{h}}~\\unit{cm}$, on découpe {{if:n==2|deux|trois}} carrés de côté $x~\\unit{cm}$. On note $A(x)$ l\'aire qui reste, en centimètres carrés.' + AX, [var('l', '10..20'), var('h', '6..9'), var('n', '2|3')],
                  [case('{{eval:l*h}}-{{n}}x^2', [err('{{eval:l*h}}-x^2', 'Un seul carré', 'Combien de carrés découpe-t-on ?'), err('{{eval:l*h}}-{{eval:n^2}}x^2', 'Nombre élevé au carré', 'Chaque carré a pour aire $x^2$ : combien y en a-t-il ?')])],
                  ['Aire de la plaque : ${{l}}\\times{{h}}={{eval:l*h}}$. Aire enlevée : ${{n}}\\times x^2$.', '$A(x)={{eval:l*h}}-{{n}}x^2$'], H18C)],
       [{'c': 8}, {'l': 15, 'h': 8}, {'l': 12, 'h': 7, 'n': 3}], options=LIBRE, delay=75)

# --- Objectif 19 : valeurs possibles de la variable ----------------------------------------------------------------------
H19 = 'Quelle est la plus petite valeur possible ? Et la plus grande ?'
SANSBORNE = 'La variable peut-elle devenir aussi grande qu\'on veut ?'
modele('O19a-valeurs-longueur', 'Trouver les valeurs possibles de la variable : cas 1', 'Une longueur dans une figure.', '2-495',
       [variation('Un segment $[AB]$ mesure ${{l}}~\\unit{cm}$. Un point $M$ se déplace sur ce segment, de $A$ à $B$, extrémités comprises. On note $x$ la longueur $AM$, en centimètres.\n\nL\'ensemble des valeurs possibles de $x$ est $?$.', [var('l', '5..15')],
                  [ens('[0;{{l}}]', [err(']0;{{l}}[', 'Extrémités exclues', 'Le point $M$ peut-il être en $A$ ? En $B$ ?'), err('[0;+\\infty[', 'Pas de maximum', SANSBORNE)])],
                  ['Si $M$ est en $A$, $x=0$. Si $M$ est en $B$, $x={{l}}$.', 'Donc $x$ prend toutes les valeurs de $[0;{{l}}]$.'], H19),
        variation('Un rectangle a un périmètre de ${{P}}~\\unit{cm}$. On note $x$ l\'une de ses dimensions, en centimètres. Les deux dimensions sont strictement positives.\n\nL\'ensemble des valeurs possibles de $x$ est $?$.', PER,
                  [ens(']0;{{s}}[', [err(']0;{{P}}[', 'Périmètre entier', 'Les deux dimensions font ensemble la moitié du périmètre.'), err('[0;{{s}}]', 'Bornes comprises', 'Avec cette valeur, l\'une des dimensions serait nulle.')])],
                  ['Les deux dimensions font ensemble ${{s}}~\\unit{cm}$ : l\'autre mesure ${{s}}-x$.', 'Il faut $x>0$ et ${{s}}-x>0$ : $x$ est dans $]0;{{s}}[$.'], H19),
        variation('Dans chaque coin d\'une feuille carrée de côté ${{c}}~\\unit{cm}$, on découpe un carré de côté $x~\\unit{cm}$, puis on relève les bords pour faire une boîte. La hauteur et le fond de la boîte ne sont pas nuls.\n\nL\'ensemble des valeurs possibles de $x$ est $?$.', [var('m', '4..12'), var('c', 'eval:2*m')],
                  [ens(']0;{{m}}[', [err(']0;{{c}}[', 'Un seul carré compté', 'Sur chaque côté de la feuille, on enlève deux carrés.'), err('[0;{{m}}]', 'Bornes comprises', 'Avec cette valeur, la boîte n\'aurait pas de hauteur ou pas de fond.')])],
                  ['Sur chaque côté, on enlève deux fois $x$ : il reste ${{c}}-2x$.', 'Il faut $x>0$ et ${{c}}-2x>0$, donc $x<{{m}}$ : $x$ est dans $]0;{{m}}[$.'], H19)],
       [{'l': 8}, {'s': 9}, {'m': 6}], delay=60)
modele('O19b-valeurs-duree', 'Trouver les valeurs possibles de la variable : cas 2', 'Une durée.', '2-495',
       [variation('Un réservoir contient ${{V}}~\\unit{L}$ d\'eau. On le vide à raison de ${{r}}~\\unit{L}$ par minute. On note $f(t)$ le volume qui reste, en litres, au bout de $t$ minutes. On étudie $f$ du début de la vidange jusqu\'au moment où le réservoir est vide.\n\nL\'ensemble des valeurs possibles de $t$ est $?$.', [var('r', '5..12'), var('T', '15..40'), var('V', 'eval:r*T')],
                  [ens('[0;{{T}}]', [err('[0;{{V}}]', 'Volume au lieu de la durée', '${{V}}$ est un volume : combien de temps faut-il pour tout vider ?'), err('[0;+\\infty[', 'Pas de maximum', 'Que se passe-t-il quand le réservoir est vide ?')])],
                  ['La vidange dure $\\dfrac{ {{V}} }{ {{r}} }={{T}}$ minutes.', 'Donc $t$ prend toutes les valeurs de $[0;{{T}}]$.'], H19),
        variation('Un bassin de ${{C}}~\\unit{L}$ contient déjà ${{d}}~\\unit{L}$ d\'eau. On le remplit à raison de ${{r}}~\\unit{L}$ par minute. On note $f(t)$ le volume d\'eau, en litres, au bout de $t$ minutes. On étudie $f$ du début du remplissage jusqu\'au moment où le bassin est plein.\n\nL\'ensemble des valeurs possibles de $t$ est $?$.', [var('r', '5..12'), var('T', '15..40'), var('m', '2..9'), var('d', 'eval:r*m'), var('C', 'eval:r*T+d')],
                  [ens('[0;{{T}}]', [err('[0;{{eval:T+m}}]', 'Eau déjà présente oubliée', 'Le bassin n\'est pas vide au départ : combien de litres reste-t-il à verser ?'), err('[0;{{C}}]', 'Volume au lieu de la durée', '${{C}}$ est un volume : combien de temps faut-il pour finir de remplir ?')])],
                  ['Il reste ${{C}}-{{d}}={{eval:r*T}}$ litres à verser, en $\\dfrac{ {{eval:r*T}} }{ {{r}} }={{T}}$ minutes.', 'Donc $t$ prend toutes les valeurs de $[0;{{T}}]$.'], H19)],
       [{'r': 6, 'T': 20}, {'r': 6, 'T': 20, 'm': 5}], delay=60)

# --- Objectif 20 : traduire un programme de calcul --------------------------------------------------------------------------
H20 = 'Écris le résultat de chaque étape, dans l\'ordre.'


def programme(etapes, juste, erreurs, variables, corrige, conditions=None):
    return variation('Voici un programme de calcul :\n\n- choisir un nombre ;\n' + ' ;\n'.join('- ' + e for e in etapes) + '.\n\nOn note $f(x)$ le résultat obtenu avec le nombre $x$.' + FX, variables, [case(juste, erreurs)], corrige, H20, conditions)


PARENT = 'On multiplie tout le résultat précédent, pas seulement une partie.'
MUL = [var('a', '2..9'), var('b', '2..9')]
modele('O20a-programme-parentheses', 'Traduire un programme de calcul par une fonction : cas 1', 'Ajouter ou soustraire, puis multiplier.', '2-495',
       [programme(['ajouter ${{a}}$', 'multiplier le résultat par ${{b}}$'], '{{b}}(x+{{a}})', [err('x+{{eval:a*b}}', 'Seul le nombre ajouté multiplié', PARENT), err('{{b}}x+{{a}}', 'Seul x multiplié', PARENT)], MUL, ['On obtient $x+{{a}}$, puis on multiplie toute la parenthèse par ${{b}}$.', '$f(x)={{b}}(x+{{a}})={{b}}x+{{eval:a*b}}$']),
        programme(['soustraire ${{a}}$', 'multiplier le résultat par ${{b}}$'], '{{b}}(x-{{a}})', [err('x-{{eval:a*b}}', 'Seul le nombre soustrait multiplié', PARENT), err('{{b}}x-{{a}}', 'Seul x multiplié', PARENT)], MUL, ['On obtient $x-{{a}}$, puis on multiplie toute la parenthèse par ${{b}}$.', '$f(x)={{b}}(x-{{a}})={{b}}x-{{eval:a*b}}$']),
        programme(['le multiplier par ${{c}}$', 'ajouter ${{a}}$', 'multiplier le résultat par ${{b}}$'], '{{b}}({{c}}x+{{a}})', [err('{{c}}x+{{eval:a*b}}', 'Seul le nombre ajouté multiplié', PARENT), err('{{eval:b*c}}x+{{a}}', 'Seul le terme en x multiplié', PARENT)], MUL + [var('c', '2..5')],
                  ['On obtient ${{c}}x$, puis ${{c}}x+{{a}}$, puis on multiplie toute la parenthèse par ${{b}}$.', '$f(x)={{b}}({{c}}x+{{a}})={{eval:b*c}}x+{{eval:a*b}}$'], ['a != c', 'b != c', 'a != b'])],
       [{'a': 4, 'b': 3}, {'a': 4, 'b': 3}, {'a': 4, 'b': 3, 'c': 5}], options=LIBRE, delay=60)
modele('O20b-programme-carre', 'Traduire un programme de calcul par une fonction : cas 2', 'Avec un carré.', '2-495',
       [programme(['ajouter ${{a}}$', 'élever le résultat au carré'], '(x+{{a}})^2', [err('x^2+{{a}}', 'Seul x au carré', 'C\'est tout le résultat précédent qu\'on élève au carré.'), err('x^2+{{eval:a^2}}', 'Carré d\'une somme', 'Le carré d\'une somme n\'est pas la somme des carrés.')], MUL[:1], ['On obtient $x+{{a}}$, puis on élève toute la parenthèse au carré.', '$f(x)=(x+{{a}})^2$']),
        programme(['l\'élever au carré', 'multiplier le résultat par ${{b}}$', 'soustraire ${{a}}$'], '{{b}}x^2-{{a}}', [err('({{b}}x)^2-{{a}}', 'Produit au carré', 'On élève d\'abord $x$ au carré : seul $x$ est au carré.'), err('{{b}}(x^2-{{a}})', 'Ordre des étapes', 'On multiplie avant de soustraire : seul le carré est multiplié.')], MUL, ['On obtient $x^2$, puis ${{b}}x^2$, puis on soustrait ${{a}}$.', '$f(x)={{b}}x^2-{{a}}$']),
        programme(['soustraire ${{a}}$', 'élever le résultat au carré', 'ajouter ${{b}}$'], '(x-{{a}})^2+{{b}}', [err('x^2-{{a}}+{{b}}', 'Seul x au carré', 'C\'est tout le résultat précédent qu\'on élève au carré.'), err('(x-{{a}}+{{b}})^2', 'Ordre des étapes', 'On ajoute ${{b}}$ après avoir élevé au carré.')], MUL, ['On obtient $x-{{a}}$, puis $(x-{{a}})^2$, puis on ajoute ${{b}}$.', '$f(x)=(x-{{a}})^2+{{b}}$'], ['a != b'])],
       [{'a': 4}, {'a': 4, 'b': 3}, {'a': 4, 'b': 3}], options=LIBRE, delay=60)

# --- Objectif 21 : interpréter une courbe --------------------------------------------------------------------------------------
TEMP = ('Voici la température $T(t)$, en degrés Celsius, d\'une serre $t$ heures après minuit.', 'T', 'Température (°C)', '{{m}}+0.5*(x-({{h}}))^2', '-1 ; {{eval:m+20}}', [var('m', '6|8|10')], 'température', '\\unit{°C}', 'Courbe de la température : elle baisse, puis remonte.')
EAU = ('Voici la hauteur d\'eau $H(t)$, en centimètres, dans un bassin, $t$ heures après l\'ouverture d\'une vanne.', 'H', 'Hauteur (cm)', '{{m}}-0.5*(x-({{h}}))^2', '-1 ; {{eval:m+3}}', [var('m', '20|22|24')], 'hauteur', '\\unit{cm}', 'Courbe de la hauteur d\'eau : elle monte, puis redescend.')


def situation(s):
    return s[0] + '\n\n' + courbe('-1 ; 11', s[4], 'f(x) = ' + s[3] + ' sur [0 ; 10]   bleu', s[8], '1 ; 2', 'grande', f'x = Temps (h) ; y = {s[2]}')


H21 = 'Le temps se lit sur l\'axe horizontal, l\'autre grandeur sur l\'axe vertical.'


def lire(s, signe):
    nom, grandeur, unite = s[1], s[6], s[7]
    return variation(situation(s) + f'\n\nAu bout de ${{{{n}}}}$ heures, la {grandeur} est de $?~{unite}$. Elle vaut ${{{{v}}}}~{unite}$ pour la première fois au bout de $?~\\unit{{h}}$.',
                     s[5] + [var('h', '4|6'), var('w', '2|4'), var('u', '2|4|-2|-4'), var('n', 'eval:h+u'), var('y', f'eval:m{signe}u*u/2'), var('v', f'eval:m{signe}w*w/2')],
                     [case('{{y}}', [err('{{n}}', 'Temps recopié', 'Lis la réponse sur l\'axe vertical.')]), case('{{eval:h-w}}', [err('{{eval:h+w}}', 'Deuxième instant', 'La courbe atteint cette valeur une première fois plus tôt.')])],
                     [f'Le point d\'abscisse ${{{{n}}}}$ a pour ordonnée ${{{{y}}}}$ : ${nom}({{{{n}}}})={{{{y}}}}$.', f'Deux points ont pour ordonnée ${{{{v}}}}$, aux abscisses ${{{{eval:h-w}}}}$ et ${{{{eval:h+w}}}}$. Le premier instant est ${{{{eval:h-w}}}}~\\unit{{h}}$.'],
                     H21, ['h != w', 'abs(u) != w', 'y != n', 'n != 0'])


modele('O21a-lire-valeur-instant', 'Interpréter la courbe d\'une situation : cas 1', 'Une valeur, puis un instant.', '2-495',
       [lire(TEMP, '+'), lire(EAU, '-')], [{'m': 8, 'h': 6, 'w': 2, 'u': 4}, {'m': 20, 'h': 6, 'w': 2, 'u': 4}], delay=75)


def duree(s, signe, haut):
    grandeur, unite = s[6], s[7]
    milieu = haut == (signe == '-')
    juste, faux = ('{{eval:2*w}}', '{{eval:10-2*w}}') if milieu else ('{{eval:10-2*w}}', '{{eval:2*w}}')
    fin = 'L\'écart est de ${{eval:h+w}}-{{eval:h-w}}={{eval:2*w}}$ heures.' if milieu else 'La durée est de ${{eval:h-w}}+(10-{{eval:h+w}})={{eval:10-2*w}}$ heures.'
    sens = ('supérieure' if haut else 'inférieure') + ' ou égale à'
    return variation(situation(s) + f'\n\nEntre $t=0$ et $t=10$, la {grandeur} est {sens} ${{{{v}}}}~{unite}$ pendant $?~\\unit{{h}}$ en tout.', s[5] + [var('h', '4|5|6'), var('w', '2|4'), var('v', f'eval:m{signe}w*w/2')],
                     [case(juste, [err(faux, 'Moments où c\'est faux', f'La {grandeur} doit être {sens} ${{{{v}}}}$ : regarde l\'autre partie de la courbe.'), err('{{v}}', 'Seuil recopié', 'On cherche une durée, sur l\'axe horizontal.')])],
                     [f'La {grandeur} vaut ${{{{v}}}}$ aux instants ${{{{eval:h-w}}}}$ et ${{{{eval:h+w}}}}$ ; elle est {sens} ${{{{v}}}}$ ' + ('entre ces deux instants.' if milieu else 'avant le premier et après le second.'), fin],
                     'Repère les instants où la courbe est à la hauteur ${{v}}$.', ['v != 10-2*w', 'v != 2*w', 'h != w', 'h+w != 10'])


modele('O21b-duree-seuil', 'Interpréter la courbe d\'une situation : cas 2', 'Durée au-dessus ou en dessous d\'un seuil.', '2-495',
       [duree(s, signe, haut) for s, signe in ((TEMP, '+'), (EAU, '-')) for haut in (True, False)], [{'m': m, 'h': 5, 'w': 4} for m in (8, 8, 20, 20)], delay=75)

# --- Objectif 22 : résoudre un problème ------------------------------------------------------------------------------------------
H22 = 'Choisis une inconnue, exprime la grandeur en fonction d\'elle, puis écris une équation.'
modele('O22a-probleme-affine', 'Résoudre un problème avec une fonction : cas 1', 'Par le calcul, fonction affine.', '2-495',
       [variation('Une citerne contient ${{V}}~\\unit{L}$ d\'eau. Une pompe en retire ${{r}}~\\unit{L}$ par minute. Il reste ${{k}}~\\unit{L}$ d\'eau dans la citerne au bout de $?$ minutes.', [var('r', '12..25'), var('t', '11..30'), var('k', '40..90'), var('V', 'eval:r*t+k')],
                  [case('{{t}}', [err('{{eval:V-r*k}}', 'Image calculée', '${{k}}$ est le volume qui reste, pas la durée.'), err('{{eval:r*t}}', 'Volume retiré', 'Tu as trouvé le volume retiré : en combien de minutes est-il retiré ?')])],
                  ['Au bout de $x$ minutes, il reste $f(x)={{V}}-{{r}}x$ litres. On résout ${{V}}-{{r}}x={{k}}$.', '${{r}}x={{V}}-{{k}}={{eval:r*t}}$, donc $x={{t}}$.'], H22, distinctes('t', 'V-r*k', 'r*t')),
        variation('Une piscine propose deux tarifs : ${{p}}~\\unit{€}$ par entrée, ou bien une carte à ${{c}}~\\unit{€}$ puis ${{q}}~\\unit{€}$ par entrée. On paie autant avec les deux tarifs pour $?$ entrées.', [var('q', '2..4'), var('d', '2..4'), var('p', 'eval:q+d'), var('t', '6..15'), var('c', 'eval:d*t')],
                  [deci('{{t}}', [err('{{eval:c/(p+q)}}', 'Prix ajoutés', 'Avec la carte, on économise combien par entrée ?'), err('{{eval:c/p}}', 'Prix réduit oublié', 'Avec la carte, chaque entrée coûte encore ${{q}}$ euros.')])],
                  ['Pour $x$ entrées, on paie ${{p}}x$ sans la carte et ${{c}}+{{q}}x$ avec. On résout ${{p}}x={{c}}+{{q}}x$.', '${{d}}x={{c}}$, donc $x={{t}}$.'], H22),
        variation('Un club de tennis demande ${{c}}~\\unit{€}$ d\'inscription, puis ${{q}}~\\unit{€}$ par cours. Avec ${{B}}~\\unit{€}$, on peut suivre au maximum $?$ cours.', [var('q', '7..12'), var('t', '8..20'), var('z', '1..6'), var('c', '25..60'), var('B', 'eval:q*t+z+c')],
                  [case('{{t}}', [err('{{eval:t+1}}', 'Arrondi au-dessus', 'Vérifie : a-t-on assez d\'argent pour le dernier cours ?'), err('{{eval:q*t+z}}', 'Somme restante', 'Tu as trouvé la somme qui reste pour les cours : combien de cours paie-t-elle ?')])],
                  ['Pour $x$ cours, on paie $f(x)={{c}}+{{q}}x$ euros. Après l\'inscription, il reste ${{B}}-{{c}}={{eval:q*t+z}}$ euros.', '${{q}}\\times{{t}}={{eval:q*t}}$ et ${{q}}\\times{{eval:t+1}}={{eval:q*(t+1)}}$ : on peut suivre ${{t}}$ cours au maximum.'], H22)],
       [{'r': 15, 't': 20, 'k': 60}, {'q': 3, 'd': 2, 't': 10}, {'q': 9, 't': 12, 'z': 4, 'c': 40}], delay=120)


def aire(moins):
    dessin = courbe('-1 ; {{eval:s+1}}', '-1 ; {{eval:s*s/4+3}}', 'f(x) = x*({{s}}-x) sur ]0 ; {{s}}[   bleu', 'Courbe en cloche de l\'aire selon la largeur.', '1 ; 4', 'grande', 'x = Largeur (cm) ; y = Aire (cm²)')
    juste, faux = '[{{p}};{{eval:s-p}}]', ']0;{{p}}]\\cup[{{eval:s-p}};{{s}}['
    if moins:
        juste, faux = faux, juste
    mot = 'au plus' if moins else 'au moins'
    return variation('On forme des rectangles de périmètre ${{eval:2*s}}~\\unit{cm}$. La courbe donne leur aire selon leur largeur $x$, qui varie dans $]0;{{s}}[$.\n\n' + dessin + f'\n\nL\'ensemble des largeurs pour lesquelles l\'aire est d\'{mot} ${{{{v}}}}~\\unit{{cm^2}}$ est $?$.',
                     [var('s', '8|10|12'), var('p', '2|4'), var('v', 'eval:p*(s-p)')], [ens(juste, [err(faux, 'Mauvais côté', f'L\'aire doit être d\'{mot} ${{{{v}}}}$ : regarde l\'autre partie de la courbe.'), err(ensemble('{{p}}', '{{eval:s-p}}'), 'Égalité seulement', 'Tu as les largeurs où l\'aire vaut exactement ${{v}}$ : lesquelles conviennent encore ?')])],
                     ['L\'aire vaut ${{v}}$ pour $x={{p}}$ et $x={{eval:s-p}}$.', f'Elle est d\'{mot} ${{{{v}}}}$ quand la courbe est {"en dessous de" if moins else "au-dessus de"} cette hauteur, bornes comprises : ${juste}$.'], 'Repère la hauteur ${{v}}$ sur l\'axe vertical, puis les abscisses des points de la courbe.', ['p < s-p', 'mod(v,4) == 0'])


modele('O22b-probleme-courbe', 'Résoudre un problème avec une fonction : cas 2', 'Sur une courbe donnée, une aire.', '2-495', [aire(False), aire(True)], [{'s': 10, 'p': 2}] * 2, delay=120)
