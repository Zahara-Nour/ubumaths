"""Écrit les 7 modèles neufs du groupe « Taux d'évolution » (objectifs 11 à 14).

Usage : python3 docs/wip/questions/objectifs-1gen-exponentielles/g3.py scripts/questions/1gen-objectifs-exponentielles-taux
"""
import sys

from commun import EXPO, G, TAUX, approche, case, choix, dec, ecarts, err, groupe, var, variation

modele = groupe(sys.argv[1], TAUX, G)

# --- Objectif 11 : pourcentage d'une évolution modélisée par k × aˣ ------------------------------------------
T11 = 'Trouver le pourcentage d\'une évolution modélisée par une fonction exponentielle : cas %d'
H11 = 'Pour une unité de temps de plus, par combien multiplie-t-on ? Compare ce nombre à $1$.'


def pourcentage(contexte, formule, periode, sens, variables, attendu, erreurs, etapes):
    return variation(contexte + ' $f(x)=%s$.\n\n%s :\n\n' % (formule, periode) + choix(['augmente', 'diminue'], melanger=False) + '\n\nde $?\\,\\%$.', variables,
                     [case(str(sens), [err(str(1 - sens), 'Sens', 'Compare à $1$ le nombre élevé à la puissance $x$.')]), dec(attendu, [err(*e) for e in erreurs])], etapes, H11)


DEVIENT = 'C\'est ce que devient la quantité entière : quelle part a été ajoutée ou retirée ?'
DECIMAL = 'Écris ce nombre en pourcentage.'
K11 = [var('m', '2..9'), var('k', 'eval:100*m')]
modele('O11a-par-unite', T11 % 1, 'Par unité de temps, hausse ou baisse.', '1GEN-038',
       [pourcentage('Le nombre d\'abonnés d\'une chaîne au bout de $x$ mois est modélisé par', '{{k}}\\times{{eval:1+t/100;d}}^x', 'Chaque mois, le nombre d\'abonnés', 0, K11 + [var('t', '3|4|7|12|15|25|40')], '{{t}}',
                    [('{{eval:100+t}}', 'Coefficient en pourcentage', DEVIENT), ('{{eval:t/100;d}}', 'Écriture décimale', DECIMAL)],
                    ['${{eval:1+t/100;d}}=1+{{eval:t/100;d}}$, et ${{eval:t/100;d}}={{t}}\\,\\%$.', 'Le nombre d\'abonnés augmente de ${{t}}\\,\\%$ par mois.']),
        pourcentage('La valeur d\'une machine, en euros, au bout de $x$ années est modélisée par', '{{k}}\\times{{eval:1-t/100;d}}^x', 'Chaque année, la valeur de la machine', 1, K11 + [var('t', '4|8|12|15|20|30|35')], '{{t}}',
                    [('{{eval:100-t}}', 'Coefficient en pourcentage', DEVIENT), ('{{eval:t/100;d}}', 'Écriture décimale', DECIMAL)],
                    ['${{eval:1-t/100;d}}=1-{{eval:t/100;d}}$, et ${{eval:t/100;d}}={{t}}\\,\\%$.', 'La valeur diminue de ${{t}}\\,\\%$ par an.']),
        pourcentage('Le nombre de bactéries d\'une culture au bout de $x$ heures est modélisé par', '{{k}}\\times{{q}}^x', 'Chaque heure, le nombre de bactéries', 0, K11 + [var('q', '2|3')], '{{eval:100*q-100}}',
                    [('{{eval:100*q}}', 'Coefficient en pourcentage', DEVIENT), ('{{q}}', 'Coefficient recopié', 'C\'est le nombre par lequel on multiplie, pas un pourcentage.')],
                    ['Multiplier par ${{q}}$, c\'est ajouter ${{eval:q-1}}$ fois la quantité, donc ${{eval:100*q-100}}\\,\\%$.', 'Le nombre de bactéries augmente de ${{eval:100*q-100}}\\,\\%$ par heure.'])],
       [{'m': 5, 't': 7}, {'m': 5, 't': 15}, {'m': 2, 'q': 2}], noeud=EXPO, delay=45)
H11B = 'Par combien la quantité est-elle multipliée pendant toute la durée ?'


def sur_duree(contexte, signe, fin, variables):
    q = '(1%st/100)' % signe
    juste = f'100*({q}^n-1)' if signe == '+' else f'100*(1-{q}^n)'
    ecrit = '{{eval:1%st/100;d}}' % signe
    return variation(contexte + ' $f(x)={{k}}\\times%s^x$.\n\n%s d\'environ $?\\,\\%%$ (arrondi à l\'unité).' % (ecrit, fin), K11 + variables,
                     [approche(juste, [('t*n', 'Taux multiplié par la durée', 'Chaque pourcentage se prend sur une nouvelle valeur : les taux ne s\'ajoutent pas.'), (f'100*{q}^n', 'Coefficient en pourcentage', DEVIENT)], 0)],
                     ['En ${{n}}$ ans, on multiplie par $%s^{ {{n}} }\\approx{{eval:round(100*%s^n)/100;a2}}$.' % (ecrit, q), '%s d\'environ ${{eval:round(%s)}}\\,\\%%$.' % (fin.replace('{{n}}', '{{n}}'), juste)], H11B, ecarts(1.5, juste, 't*n', f'100*{q}^n'))


modele('O11b-sur-une-duree', T11 % 2, 'Sur plusieurs années.', '1GEN-038',
       [sur_duree('Le nombre d\'habitants d\'une ville au bout de $x$ années est modélisé par', '+', 'En ${{n}}$ ans, il augmente', [var('t', '2..8'), var('n', '5|8|10|12')]),
        sur_duree('La valeur d\'un vélo, en euros, au bout de $x$ années est modélisée par', '-', 'En ${{n}}$ ans, elle diminue', [var('t', '5|8|10|15|20'), var('n', '3..6')])],
       [{'m': 5, 't': 3, 'n': 10}, {'m': 5, 't': 10, 'n': 5}], noeud=EXPO, delay=60)

# --- Objectif 12 : taux moyen entre un départ et une arrivée -------------------------------------------------------
PARTAGE = 'Les évolutions successives se multiplient : on ne divise pas le taux global.'
RETRANCHE = 'C\'est le coefficient multiplicateur moyen, en pourcentage : quelle part a été ajoutée ou retirée ?'
GLOBAL = 'C\'est l\'évolution sur toute la durée : on demande le taux moyen.'
SIGNE = 'La quantité diminue : le taux est négatif.'
H12 = 'Cherche le nombre qui, multiplié par lui-même ${{n}}$ fois de suite, donne le coefficient multiplicateur global.'.replace('multiplié par lui-même ${{n}}$ fois de suite', 'élevé à la puissance ${{n}}$')


def moyen(enonce, periode, M, N, variables, etape, hint, extra=(), n=2, conditions=(), baisse=False, sans_global=False):
    """Taux moyen de N évolutions de coefficient global M."""
    t = f'100*(({M})^(1/({N}))-1)'
    erreurs = [(f'100*(({M})-1)/({N})', 'Taux global divisé', PARTAGE), (f'100*({M})^(1/({N}))', 'Coefficient en pourcentage', RETRANCHE)]
    if not sans_global:
        erreurs.append((f'100*(({M})-1)', 'Taux global', GLOBAL))
    if baisse:
        erreurs.append((f'0-({t})', 'Signe oublié', SIGNE))
    erreurs += list(extra)
    rang = {2: 'centième', 3: 'millième'}[n]
    return variation(enonce + '\n\nLe taux d\'évolution moyen par %s est $t\\approx ?\\,\\%%$ (arrondi au %s%s).' % (periode, rang, ' ; négatif pour une baisse' if baisse else ''), variables, [approche(t, erreurs, n)],
                     [etape, 'Donc $1+\\dfrac{t}{100}={{eval:%s;d}}^{1{/}{{eval:%s}} }$.' % (M, N), 'À la calculatrice : $t\\approx{{eval:round(%d*(%s))/%d;a%d}}$.' % (10 ** n, t, 10 ** n, n)], hint, list(conditions) + ecarts(0.03, t, *[e[0] for e in erreurs]))


T12 = 'Calculer un taux d\'évolution moyen entre un départ et une arrivée : cas %d'
VAL = [var('m', '4..18'), var('v', 'eval:100*m')]


def deux_valeurs(phrase, periode, variables, baisse):
    M = '1-h/100' if baisse else '1+h/100'
    return moyen(phrase, periode, M, 'n', VAL + variables + [var('w', 'eval:v*(%s)' % M)], 'Le coefficient multiplicateur global est $\\dfrac{ {{w}} }{ {{v}} }={{eval:%s;d}}$, pour ${{n}}$ évolutions.' % M, H12, baisse=baisse)


modele('O12a-deux-valeurs', T12 % 1, 'Deux valeurs données, hausse ou baisse.', '1GEN-040',
       [deux_valeurs('En ${{n}}$ ans, le nombre d\'adhérents d\'une association est passé de ${{v}}$ à ${{w}}$.', 'an', [var('h', '15|20|30|45|60|80'), var('n', '3..8')], False),
        deux_valeurs('En ${{n}}$ mois, le stock d\'un magasin est passé de ${{v}}$ à ${{w}}$ articles.', 'mois', [var('h', '15|20|30|40|55'), var('n', '3..8')], True)],
       [{'m': 10, 'h': 30, 'n': 5}, {'m': 10, 'h': 40, 'n': 4}], delay=90)
modele('O12b-evolution-globale', T12 % 2, 'Évolution globale donnée.', '1GEN-040',
       [moyen('En ${{n}}$ ans, le prix d\'un terrain a augmenté de ${{h}}\\,\\%$.', 'an', '1+h/100', 'n', [var('h', '12|25|35|40|70|90'), var('n', '3..10')], 'Le coefficient multiplicateur global est $1+\\dfrac{ {{h}} }{100}={{eval:1+h/100;d}}$, pour ${{n}}$ évolutions.', H12),
        moyen('En ${{n}}$ mois, la fréquentation d\'un site a baissé de ${{h}}\\,\\%$.', 'mois', '1-h/100', 'n', [var('h', '12|25|35|50|60'), var('n', '3..10')], 'Le coefficient multiplicateur global est $1-\\dfrac{ {{h}} }{100}={{eval:1-h/100;d}}$, pour ${{n}}$ évolutions.', H12, baisse=True),
        moyen('En ${{n}}$ ans, la population d\'une ville a été multipliée par ${{c}}$.', 'an', 'c', 'n', [var('c', '2|3'), var('n', '5|10|15|20')], 'Le coefficient multiplicateur global est ${{c}}$, pour ${{n}}$ évolutions.', H12)],
       [{'h': 25, 'n': 6}, {'h': 35, 'n': 6}, {'c': 2, 'n': 10}], delay=90)

# --- Objectif 13 : évolutions successives -------------------------------------------------------------------------------
H13 = 'Compte toutes les évolutions, une par période. Par combien multiplie-t-on à chaque fois ?'
COMPTE = 'Il y a plus de deux évolutions : celle qui se répète compte à chaque fois.'


def repetee(enonce, periode, fois1, fois2, variables):
    (s, x, p), (s2, y, r) = fois1, fois2
    M, N = f'(1{s}{x}/100)^{p}*(1{s2}{y}/100)^{r}', f'{p}+{r}'
    t = f'100*(({M})^(1/({N}))-1)'
    erreurs = [(f'100*(((1{s}{x}/100)*(1{s2}{y}/100))^(1/2)-1)', 'Répétition oubliée', COMPTE), (f'({p}*(0{s}{x})+{r}*(0{s2}{y}))/({N})', 'Moyenne des taux', 'Les évolutions se multiplient : on ne fait pas la moyenne des pourcentages.'),
               (f'100*(({M})-1)', 'Taux global', GLOBAL)]
    puiss = lambda sg, z, e: '{{eval:1%s%s/100;d}}' % (sg, z) + ('' if e == '1' else '^{ {{%s}} }' % e if e.isalpha() else '^%s' % e)  # noqa: E731
    return variation(enonce + '\n\nLe taux d\'évolution moyen par %s est $t\\approx ?\\,\\%%$ (arrondi au centième ; négatif pour une baisse).' % periode, variables, [approche(t, erreurs)],
                     ['Coefficient multiplicateur global : $%s\\times%s\\approx{{eval:round(10000*%s)/10000;a4}}$.' % (puiss(s, x, p), puiss(s2, y, r), M), 'Il y a ${{eval:%s}}$ évolutions : $1+\\dfrac{t}{100}\\approx{{eval:round(10000*%s)/10000;a4}}^{1{/}{{eval:%s}} }$.' % (N, M, N),
                      'À la calculatrice : $t\\approx{{eval:round(100*(%s))/100;a2}}$.' % t], H13, ecarts(0.03, t, *[e[0] for e in erreurs]) + [f'abs({t}) > 0.1'])


modele('O13a-evolution-repetee', 'Calculer le taux moyen quand une évolution se répète', 'Une évolution répétée, puis une autre.', '1GEN-037',
       [repetee('Un loyer augmente de ${{a}}\\,\\%$ par an pendant ${{n}}$ ans, puis baisse de ${{b}}\\,\\%$ l\'année suivante.', 'an', ('+', 'a', 'n'), ('-', 'b', '1'), [var('a', '3..8'), var('b', '5..20'), var('n', '3..5')]),
        repetee('Le nombre de visiteurs d\'un musée baisse de ${{b}}\\,\\%$ par mois pendant $2$ mois, puis augmente de ${{a}}\\,\\%$ par mois pendant ${{n}}$ mois.', 'mois', ('-', 'b', '2'), ('+', 'a', 'n'), [var('a', '4..15'), var('b', '5..20'), var('n', '3..5')])],
       [{'a': 5, 'b': 8, 'n': 3}, {'a': 10, 'b': 15, 'n': 4}], delay=120)

# --- Objectif 14 : taux annuel et taux mensuel -------------------------------------------------------------------------------
T14 = 'Passer d\'un taux annuel à un taux mensuel, et inversement : cas %d'


def mensuel(enonce, baisse, taux):
    s = '-' if baisse else '+'
    t = f'100*((1{s}c/100)^(1/12)-1)'
    erreurs = [(f'(0{s}c)/12', 'Taux divisé par 12', 'Les douze évolutions se multiplient : on ne divise pas le taux annuel.'), (f'100*(1{s}c/100)^(1/12)', 'Coefficient en pourcentage', RETRANCHE)]
    if baisse:
        erreurs.append((f'0-({t})', 'Signe oublié', SIGNE))
    return variation(enonce + '\n\nLe taux mensuel équivalent est $t\\approx ?\\,\\%%$ (arrondi au millième%s).' % (' ; négatif pour une baisse' if baisse else ''), [var('c', taux)], [approche(t, erreurs, 3)],
                     ['Sur un an, on multiplie par ${{eval:1%sc/100;d}}$, en douze évolutions mensuelles.' % s, 'Donc $1+\\dfrac{t}{100}={{eval:1%sc/100;d}}^{1{/}12}$ : $t\\approx{{eval:round(1000*(%s))/1000;a3}}$.' % (s, t)],
                     'Quel nombre, élevé à la puissance $12$, donne le coefficient multiplicateur annuel ?', ecarts(0.003, t, *[e[0] for e in erreurs]))


def annuel(enonce, baisse, taux):
    s = '-' if baisse else '+'
    t = f'100*((1{s}c/100)^12-1)'
    erreurs = [(f'12*(0{s}c)', 'Taux multiplié par 12', 'Les douze évolutions se multiplient : on n\'ajoute pas les taux.'), (f'100*(1{s}c/100)^12', 'Coefficient en pourcentage', RETRANCHE)]
    if baisse:
        erreurs.append((f'0-({t})', 'Signe oublié', SIGNE))
    return variation(enonce + '\n\nLe taux annuel équivalent est $t\\approx ?\\,\\%%$ (arrondi au centième%s).' % (' ; négatif pour une baisse' if baisse else ''), [var('c', taux)], [approche(t, erreurs)],
                     ['Un an, c\'est douze évolutions mensuelles : on multiplie par ${{eval:1%sc/100;d}}^{12}$.' % s, 'Donc $1+\\dfrac{t}{100}={{eval:1%sc/100;d}}^{12}$ : $t\\approx{{eval:round(100*(%s))/100;a2}}$.' % (s, t)],
                     'Combien d\'évolutions mensuelles y a-t-il en un an ? Par combien multiplie-t-on à chaque fois ?', ecarts(0.03, t, *[e[0] for e in erreurs]))


modele('O14a-annuel-vers-mensuel', T14 % 1, 'Du taux annuel au taux mensuel.', '1GEN-040',
       [mensuel('Un livret rapporte ${{c}}\\,\\%$ par an, à intérêts composés.', False, '3|4|5|6|7|8|9'), mensuel('Le nombre d\'abonnés d\'un journal baisse de ${{c}}\\,\\%$ par an.', True, '5|8|10|12|15|20|25')], [{'c': 6}, {'c': 15}], delay=75)
modele('O14b-mensuel-vers-annuel', T14 % 2, 'Du taux mensuel au taux annuel.', '1GEN-040',
       [annuel('Un crédit coûte ${{c}}\\,\\%$ par mois, à intérêts composés.', False, '0.5|0.8|1|1.2|1.5|2'), annuel('Les ventes d\'un jeu baissent de ${{c}}\\,\\%$ par mois.', True, '1|2|3|4|5|6|8')], [{'c': '1.5'}, {'c': 4}], delay=75)
