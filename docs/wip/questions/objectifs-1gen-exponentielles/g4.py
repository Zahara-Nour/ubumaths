"""Écrit les 8 modèles neufs du groupe « Modéliser une évolution continue » (objectifs 15 à 19).

Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (PLACE), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-1gen-exponentielles/g4.py scripts/questions/1gen-objectifs-exponentielles-modeliser
"""
import sys

from commun import AX, EXPO, G, LIB, SEUIL, approche, case, courbe, ecarts, err, groupe, lecture, qcm, spec, var, variation

modele = groupe(sys.argv[1], EXPO, G)

# --- Objectif 15 : suite géométrique ou fonction exponentielle --------------------------------------------------
SU, FX, NI = 'suite géométrique', 'fonction exponentielle', 'ni l\'une ni l\'autre'
PLACE = [{SU: '2', FX: '0', NI: '1'}, {SU: '0', FX: '2', NI: '1'}]
S15 = [[('Chaque 1er janvier, un loyer augmente de ${{t}}\\,\\%$ ; on note le loyer de chaque année.', SU), ('Un médicament s\'élimine en continu, de ${{eval:3*t}}\\,\\%$ par heure ; on note la quantité à tout instant.', FX),
        ('Un réservoir se vide de ${{m}}~\\unit{L}$ par minute ; on note le volume à tout instant.', NI), ('Une balle remonte aux trois quarts de sa hauteur à chaque rebond ; on note la hauteur de chaque rebond.', SU)],
       [('Une substance radioactive perd ${{t}}\\,\\%$ de sa masse par jour ; on note la masse à tout instant.', FX), ('À chaque tour d\'un tournoi, la moitié des joueurs est éliminée ; on note le nombre de joueurs à chaque tour.', SU),
        ('Un café refroidit : son écart avec la température de la pièce baisse de ${{eval:2*t}}\\,\\%$ par minute ; on note cet écart à tout instant.', FX), ('Chaque semaine, Noé épargne ${{m}}~\\unit{€}$ ; on note la somme de chaque semaine.', NI)]]
E15 = [['Loyer et balle : on multiplie toujours par le même nombre, étape par étape. C\'est une suite géométrique.', 'Médicament : l\'évolution est continue, en pourcentage constant. C\'est une fonction exponentielle.', 'Réservoir : on retire toujours ${{m}}$ litres. Ce n\'est ni l\'une ni l\'autre.'],
       ['Substance et café : l\'évolution est continue, en pourcentage constant. C\'est une fonction exponentielle.', 'Tournoi : on divise par deux à chaque tour. C\'est une suite géométrique.', 'Épargne : on ajoute toujours ${{m}}$ euros. Ce n\'est ni l\'une ni l\'autre.']]
J15 = {'t': 4, 'm': 20}
modele('O15a-suite-ou-fonction', 'Choisir entre une suite géométrique et une fonction exponentielle', 'Quatre situations à associer.', '1GEN-038',
       [variation('Associe chaque situation au modèle qui convient le mieux.\n\n```associer\ngeste: étiquettes\n' + ''.join(f'- {s} -> {x}\n' for s, x in sit) + '```', [var('t', '2..6'), var('m', '12..40')], [], e,
                  'Multiplie-t-on toujours par le même nombre ? Si oui, est-ce étape par étape, ou à tout instant ?') for sit, e in zip(S15, E15)], [J15, J15],
       [spec(nom, i, [p[x if juste else {SU: FX, FX: SU, NI: NI}[x]] for _, x in S15[i]], statut, J15) for i, p in enumerate(PLACE) for nom, juste, statut in (('juste', True, 'correct'), ('modèles échangés', False, 'incorrect'))], delay=75)

# --- Objectif 16 : écrire la fonction ---------------------------------------------------------------------------------
T16 = 'Écrire la fonction exponentielle qui modélise une situation : cas %d'
PART = 'C\'est seulement la part qui change : que devient la quantité entière ?'
LIN = 'Le pourcentage se prend sur la quantité du moment : on n\'ajoute pas toujours le même nombre.'
H16 = 'Quelle est la quantité de départ ? Par combien est-elle multipliée pour une unité de temps de plus ?'


def ecrire(enonce, variables, juste, erreurs, etapes, hint=H16):
    return variation(enonce + '\n\nEn fonction de $t$ : $f(t)=?$', variables, [case(juste, [err(*e) for e in erreurs], LIB)], etapes, hint)


def taux(enonce, signe, variables):
    q = '{{eval:1%sp/100;d}}' % signe
    return ecrire(enonce, variables, '{{k}}\\times%s^t' % q,
                  [('{{k}}\\times{{eval:p/100;d}}^t', 'Taux pris pour le coefficient', PART), ('{{k}}%s{{eval:k*p/100;d}}t' % signe, 'Évolution linéaire', LIN), ('{{k}}\\times{{eval:1%sp/100;d}}^t' % ('-' if signe == '+' else '+'), 'Sens', 'Relis l\'énoncé : la quantité augmente-t-elle ou diminue-t-elle ?')],
                  ['%s de ${{p}}\\,\\%%$, c\'est multiplier par $%s$.' % ('Augmenter' if signe == '+' else 'Baisser', q), 'Au départ, $f(0)={{k}}$ : $f(t)={{k}}\\times%s^t$.' % q])


KM = [var('m', '3..20'), var('k', 'eval:50*m')]
modele('O16a-par-unite', T16 % 1, 'Pourcentage ou facteur par unité de temps.', '1GEN-056',
       [taux('On injecte ${{k}}~\\unit{mg}$ d\'un médicament dans le sang. Cette quantité baisse de ${{p}}\\,\\%$ par heure. On note $f(t)$ la quantité, en milligrammes, au bout de $t$ heures.', '-', KM + [var('p', '8|12|15|18|22|30')]),
        taux('Une forêt a une surface de ${{k}}$ hectares. Cette surface augmente de ${{p}}\\,\\%$ par an. On note $f(t)$ la surface, en hectares, au bout de $t$ années.', '+', KM + [var('p', '2..9')]),
        ecrire('Une culture compte ${{k}}$ bactéries. Leur nombre est multiplié par ${{q}}$ chaque jour. On note $f(t)$ le nombre de bactéries au bout de $t$ jours.', KM + [var('q', '3..6')], '{{k}}\\times{{q}}^t',
               [('{{k}}\\times{{q}}t', 'Produit au lieu de puissance', 'On multiplie par ${{q}}$ chaque jour : c\'est une puissance.'), ('{{eval:k*q}}^t', 'Produit élevé à la puissance', 'Vérifie ta formule au départ : elle doit donner ${{k}}$.'), ('{{q}}^t', 'Quantité de départ oubliée', 'Vérifie ta formule au départ : elle doit donner ${{k}}$.')],
               ['Chaque jour, on multiplie par ${{q}}$.', 'Au départ, $f(0)={{k}}$ : $f(t)={{k}}\\times{{q}}^t$.'])],
       [{'m': 4, 'p': 12}, {'m': 10, 'p': 3}, {'m': 4, 'q': 3}], delay=75)
H16B = 'En $t$ %s, combien y a-t-il de périodes de ${{d}}$ %s ?'
UNITE = 'Vérifie au bout de ${{d}}$ %s : la quantité ne doit avoir changé qu\'une fois.'


def periode(enonce, unite, variables, q, autre, texte):
    return ecrire(enonce, variables, '{{k}}\\times%s^{t/{{d}} }' % q,
                  [('{{k}}\\times%s^t' % q, 'Durée de la période oubliée', UNITE % unite), ('{{k}}\\times%s^{ {{d}}t}' % q, 'Multiplication au lieu de division', UNITE % unite), autre],
                  ['En $t$ %s, il y a $\\dfrac{t}{ {{d}} }$ périodes de ${{d}}$ %s.' % (unite, unite), texte + ' : $f(t)={{k}}\\times%s^{t/{{d}} }$.' % q], H16B % (unite, unite))


modele('O16b-plusieurs-unites', T16 % 2, 'Facteur pour plusieurs unités de temps.', '1GEN-056',
       [periode('Un échantillon contient ${{k}}~\\unit{mg}$ d\'un produit radioactif. Cette masse est divisée par $2$ tous les ${{d}}$ jours. On note $f(t)$ la masse, en milligrammes, au bout de $t$ jours.', 'jours', KM + [var('d', '3..12')], '0.5',
                ('{{k}}\\times2^{t/{{d}} }', 'Multiplication au lieu de division', 'La masse diminue : diviser par $2$, c\'est multiplier par un nombre plus petit que $1$.'), 'À chaque période, la masse est multipliée par $0{,}5$'),
        periode('Une culture compte ${{k}}$ bactéries. Leur nombre double toutes les ${{d}}$ heures. On note $f(t)$ le nombre de bactéries au bout de $t$ heures.', 'heures', KM + [var('d', '3..12')], '2',
                ('2^{t/{{d}} }', 'Quantité de départ oubliée', 'Vérifie ta formule au départ : elle doit donner ${{k}}$.'), 'À chaque période, le nombre est multiplié par $2$'),
        periode('Une ville compte ${{k}}$ commerces. Leur nombre baisse de ${{p}}\\,\\%$ tous les ${{d}}$ ans. On note $f(t)$ le nombre de commerces au bout de $t$ années.', 'ans', KM + [var('d', '3..8'), var('p', '5|10|15|20')], '{{eval:1-p/100;d}}',
                ('{{k}}\\times{{eval:p/100;d}}^{t/{{d}} }', 'Taux pris pour le coefficient', PART), 'À chaque période, le nombre est multiplié par ${{eval:1-p/100;d}}$')],
       [{'m': 10, 'd': 8}, {'m': 4, 'd': 5}, {'m': 6, 'd': 5, 'p': 20}], delay=90)

# --- Objectif 17 : valeur à n'importe quel instant ------------------------------------------------------------------------
T17 = 'Calculer une valeur à n\'importe quel instant d\'une évolution exponentielle : cas %d'
H17 = 'Écris d\'abord toute la durée avec une seule unité, en nombre décimal.'
GLISSE = {'ans': 'Un an compte $12$ mois : ${{u}}$ mois, ce n\'est pas ${{u}}$ dixièmes d\'année.', 'heures': 'Une heure compte $60$ minutes : ${{u}}$ minutes, ce n\'est pas ${{u}}$ centièmes d\'heure.'}


def conversion(enonce, fin, signe, unite, variables, n):
    q = '(1%sp/100)' % signe
    diviseur, faux = (12, 10) if unite == 'ans' else (60, 100)
    f, g, h, li = (f'k*{q}^(a+u/{diviseur})', f'k*{q}^(a+u/{faux})', f'k*{q}^a', f'k*(1{signe}(a+u/{diviseur})*p/100)')
    c, petite = '{{eval:1%sp/100;d}}' % signe, 'mois' if unite == 'ans' else 'minutes'
    return variation(enonce + '\n\n' + fin, variables,
                     [approche(f, [(g, 'Conversion', GLISSE[unite]), (h, 'Fin de la durée oubliée', 'Tu n\'as compté que les %s : ajoute les %s.' % ('années entières' if unite == 'ans' else 'heures entières', petite)), (li, 'Évolution linéaire', 'Le pourcentage se prend sur la valeur du moment : calcule une puissance.')], n)],
                     ['${{u}}$ %s, c\'est $\\dfrac{ {{u}} }{%d}={{eval:u/%d;d}}$ %s : la durée est ${{eval:a+u/%d;d}}$ %s.' % (petite, diviseur, diviseur, 'an' if unite == 'ans' else 'heure', diviseur, unite),
                      '${{k}}\\times%s^{ {{eval:a+u/%d;d}} }\\approx%s$.' % (c, diviseur, '{{eval:round(%s)}}' % f if n == 0 else '{{eval:round(%d*(%s))/%d;a%d}}' % (10 ** n, f, 10 ** n, n))],
                     H17, ecarts({2: 0.02, 0: 1.5}[n], f, g, h, li))


modele('O17a-duree-a-convertir', T17 % 1, 'Durée à convertir, sans la formule.', '1GEN-032',
       [conversion('On place ${{k}}~\\unit{€}$ à intérêts composés, au taux de ${{p}}\\,\\%$ par an.', 'Au bout de ${{a}}$ ans et ${{u}}$ mois, le capital est d\'environ $?$ euros (arrondi au centime).', '+', 'ans', [var('k', '300|400|500|600|700'), var('p', '3..8'), var('a', '2..5'), var('u', '3|6|9')], 2),
        conversion('Un scooter vaut ${{k}}~\\unit{€}$. Sa valeur baisse de ${{p}}\\,\\%$ par an.', 'Au bout de ${{a}}$ ans et ${{u}}$ mois, il vaut environ $?$ euros (arrondi à l\'unité).', '-', 'ans', [var('k', '2000|2500|3000|4000'), var('p', '10|12|15|20'), var('a', '2..4'), var('u', '3|6|9')], 0),
        conversion('Une culture compte ${{k}}$ bactéries. Leur nombre augmente de ${{p}}\\,\\%$ par heure.', 'Au bout de ${{a}}$ h ${{u}}$ min, il y a environ $?$ bactéries (arrondi à l\'unité).', '+', 'heures', [var('k', '400|500|600|800'), var('p', '20|30|40|50'), var('a', '2..4'), var('u', '15|30|45')], 0)],
       [{'k': 500, 'p': 4, 'a': 2, 'u': 3}, {'k': 3000, 'p': 15, 'a': 2, 'u': 6}, {'k': 500, 'p': 30, 'a': 2, 'u': 15}], noeud=AX, delay=90)


def fraction_periode(enonce, fin, q, unite, variables):
    f, h = f'k*{q}^x', f'k*{q}^(floor(x))'
    erreurs = [(h, 'Périodes entières seulement', 'La dernière période n\'est pas finie, mais elle compte : l\'exposant n\'est pas entier.')]
    if q == '0.5':
        erreurs += [('k/(2*x)', 'Division par le double', 'À chaque période, on divise par $2$ ce qui reste : c\'est une puissance.'), (f'k-({f})', 'Masse disparue', 'C\'est ce qui a disparu : on demande ce qui reste.')]
    else:
        erreurs += [('k*2*x', 'Produit au lieu de puissance', 'À chaque période, on multiplie par $2$ : c\'est une puissance.')]
    return variation(enonce + '\n\n' + fin, variables + [var('x', '1.5|2.5|1.25|2.25|0.5'), var('T', 'eval:d*x')], [approche(f, erreurs, 0)],
                     ['En ${{T}}$ %s, il y a $\\dfrac{ {{T}} }{ {{d}} }={{x}}$ périodes de ${{d}}$ %s.' % (unite, unite), '${{k}}\\times%s^{ {{x}} }\\approx{{eval:round(%s)}}$.' % (q.replace('.', '{,}'), f)],
                     'Combien de périodes de ${{d}}$ %s cette durée contient-elle ?' % unite, ecarts(1.5, f, *[e[0] for e in erreurs]))


modele('O17b-fraction-de-demi-vie', T17 % 2, 'Fraction de demi-vie, sans la formule.', '1GEN-032',
       [fraction_periode('Un échantillon contient ${{k}}~\\unit{mg}$ d\'un produit radioactif de demi-vie ${{d}}$ jours : tous les ${{d}}$ jours, la masse est divisée par $2$.', 'Au bout de ${{T}}$ jours, il reste environ $?~\\unit{mg}$ (arrondi à l\'unité).', '0.5', 'jours', [var('k', '200|300|500|800'), var('d', '4|8|12|20')]),
        fraction_periode('Une culture compte ${{k}}$ bactéries. Leur nombre double toutes les ${{d}}$ heures.', 'Au bout de ${{T}}$ heures, il y a environ $?$ bactéries (arrondi à l\'unité).', '2', 'heures', [var('k', '100|150|200|300'), var('d', '4|8|12')])],
       [{'k': 500, 'd': 8, 'x': '2.5'}, {'k': 100, 'd': 4, 'x': '1.5'}], noeud=AX, delay=90)

# --- Objectif 18 : ordre de grandeur --------------------------------------------------------------------------------------------
H18 = '$2^{10}$ est proche de $10^3$.'
OUBLI = 'C\'est le nombre par lequel la quantité est %s : la quantité de départ manque.'
UN = 'Doubler $10$ fois, c\'est multiplier par environ $1000$, pas par $10$.'


def ordre(enonce, question, variables, options, erreurs, etapes, conditions=None):
    return qcm(enonce + '\n\n' + question, options, 0, erreurs, variables, etapes, H18, conditions, melanger=True)


HAUT = ['$10^{ {{eval:s+3*c}} }$', '$10^{ {{eval:3*c}} }$', '$10^{ {{eval:s+c}} }$', '$10^{ {{eval:3*s*c}} }$']
EH = {1: ('Quantité de départ oubliée', OUBLI % 'multipliée'), 2: ('Doublement pris pour une dizaine', UN), 3: ('Exposants multipliés', 'Pour un produit de puissances de $10$, on ajoute les exposants.')}
VS = [var('s', '2..5'), var('c', '1..3')]
modele('O18a-quantite-de-depart', 'Estimer un ordre de grandeur à partir d\'une quantité de départ', 'Doublements ou moitiés, départ donné.', '1GEN-043',
       [ordre('Une culture compte $10^{ {{s}} }$ bactéries. Leur nombre double toutes les heures.', 'Au bout de ${{eval:10*c}}$ heures, le nombre de bactéries est proche de :', VS, HAUT, EH,
              ['Le nombre double ${{eval:10*c}}$ fois : il est multiplié par $2^{ {{eval:10*c}} }\\approx10^{ {{eval:3*c}} }$, car $2^{10}\\approx10^3$.', '$10^{ {{s}} }\\times10^{ {{eval:3*c}} }=10^{ {{eval:s+3*c}} }$.'], ['s != 2*c']),
        ordre('Un échantillon contient $10^{ {{s}} }$ noyaux radioactifs. À chaque demi-vie, ce nombre est divisé par $2$.', 'Au bout de ${{eval:10*c}}$ demi-vies, le nombre de noyaux restants est proche de :', [var('s', '13..20'), var('c', '1..3')],
              ['$10^{ {{eval:s-3*c}} }$', '$10^{ {{eval:3*c}} }$', '$10^{ {{eval:s-c}} }$', '$10^{ {{eval:s+3*c}} }$'],
              {1: ('Quantité de départ oubliée', OUBLI % 'divisée'), 2: ('Moitié prise pour un dixième', 'Diviser $10$ fois par $2$, c\'est diviser par environ $1000$, pas par $10$.'), 3: ('Hausse au lieu de baisse', 'Le nombre de noyaux diminue.')},
              ['Le nombre est divisé par $2^{ {{eval:10*c}} }\\approx10^{ {{eval:3*c}} }$, car $2^{10}\\approx10^3$.', '$\\dfrac{10^{ {{s}} }}{10^{ {{eval:3*c}} }}=10^{ {{eval:s-3*c}} }$.'], ['s != 6*c']),
        ordre('Une vidéo a été vue $10^{ {{s}} }$ fois. Ce nombre double toutes les ${{d}}$ minutes.', 'Au bout de ${{eval:d*c/6}}$ heures, le nombre de vues est proche de :', VS + [var('d', '12|18|30')], HAUT, EH,
              ['${{eval:d*c/6}}$ heures, c\'est ${{eval:10*d*c}}$ minutes, donc ${{eval:10*c}}$ doublements : on multiplie par environ $10^{ {{eval:3*c}} }$.', '$10^{ {{s}} }\\times10^{ {{eval:3*c}} }=10^{ {{eval:s+3*c}} }$.'], ['s != 2*c'])],
       [{'s': 3, 'c': 2}, {'s': 15, 'c': 2}, {'s': 3, 'c': 2, 'd': 30}], delay=60)

# --- Objectif 19 : seuil sur un graphique ------------------------------------------------------------------------------------------
T19 = 'Lire sur un graphique quand une évolution exponentielle franchit un seuil : cas %d'
F = 'f(x) = {{k}}*{{a}}^x sur [0 ; 6]   bleu'
GRAD = 'Sur l\'axe des abscisses, une graduation vaut une demi-unité.'


def seuil(enonce, fin, axe, nature, variables, s, erreurs, etape, conditions):
    """`s` : expression du seuil ; l'élève trace lui-même (de tête) la droite horizontale."""
    t = f'ln(({s})/k)/ln(a)'
    toutes = erreurs + [('2*' + t, 'Graduations comptées', GRAD)]
    return variation(enonce + '\n\n' + courbe('-0.5 ; 6.5', '-5 ; 170', '0.5 ; 10', F, 'Courbe %s de f(x) = {{k}} × {{a}}^x sur [0 ; 6] ; abscisses graduées de 0,5 en 0,5, ordonnées de 10 en 10.' % nature, axes=axe) + '\n\n' + fin, variables,
                     [lecture(t, toutes, 0.25)], etape + ['On part de cette quantité sur l\'axe des ordonnées, on va horizontalement jusqu\'à la courbe, puis on lit l\'abscisse : environ ${{eval:round(10*%s)/10;d}}$.' % t],
                     'Le seuil est une ordonnée ; la durée cherchée est une abscisse.', conditions + [t + ' >= 0.8', t + ' <= 5.7'] + ecarts(0.55, t, *[e[0] for e in toutes]))


VSH, VSB = [var('k', '20|30|40'), var('a', '1.2|1.25|1.3|1.35|1.4')], [var('k', '100|120|150|160'), var('a', '0.6|0.7|0.75|0.8')]
RECOPIE = 'C\'est le seuil, lu sur l\'axe vertical : on demande la durée.'
MED = 'La courbe donne la quantité d\'un médicament dans le sang, en milligrammes, en fonction du temps, en heures.'
FORET = 'La courbe donne le nombre de cerfs d\'une réserve en fonction du temps, en années.'
modele('O19a-seuil-donne', T19 % 1, 'Seuil donné, droite à imaginer.', '1GEN-060',
       [seuil(MED, 'La quantité passe sous ${{s}}~\\unit{mg}$ au bout d\'environ $?$ heures (à une demi-graduation près).', 'x = Heures ; y = mg', 'décroissante', VSB + [var('s', '30|40|50|60|70|80')], 's', [('s', 'Seuil recopié', RECOPIE)], ['Le seuil est ${{s}}~\\unit{mg}$ ; la courbe descend.'], ['s < k']),
        seuil(FORET, 'La réserve dépasse ${{s}}$ cerfs au bout d\'environ $?$ ans (à une demi-graduation près).', 'x = Années ; y = Cerfs', 'croissante', VSH + [var('s', '40|50|60|70|80|90|100')], 's', [('s', 'Seuil recopié', RECOPIE)], ['Le seuil est ${{s}}$ cerfs ; la courbe monte.'], ['s > k', 'k*a^6 <= 165'])],
       [{'k': 160, 'a': '0.7', 's': 50}, {'k': 30, 'a': '1.3', 's': 70}], noeud=SEUIL, delay=45)
modele('O19b-seuil-a-calculer', T19 % 2, 'Seuil à calculer à partir d\'un pourcentage.', '1GEN-060',
       [seuil(MED, '${{p}}\\,\\%$ du médicament est éliminé au bout d\'environ $?$ heures (à une demi-graduation près).', 'x = Heures ; y = mg', 'décroissante', [var('k', '100|150'), var('a', '0.6|0.65|0.7|0.75'), var('p', '60|70|80')], 'k*(100-p)/100',
              [('ln(p/100)/ln(a)', 'Part perdue prise pour la part restante', 'Si ${{p}}$ pour cent sont éliminés, quelle part reste-t-il ?')],
              ['Il reste ${{eval:100-p}}\\,\\%$ de ${{k}}~\\unit{mg}$, donc ${{eval:k*(100-p)/100}}~\\unit{mg}$.'], []),
        seuil(FORET, 'Le nombre de cerfs a augmenté de ${{p}}\\,\\%$ au bout d\'environ $?$ ans (à une demi-graduation près).', 'x = Années ; y = Cerfs', 'croissante', [var('k', '20|40'), var('a', '1.2|1.25|1.3|1.35|1.4|1.5'), var('p', '150|200|250')], 'k*(100+p)/100',
              [('ln(p/100)/ln(a)', 'Quantité de départ oubliée', 'C\'est la hausse qu\'il faut ajouter à la quantité de départ.')],
              ['Au départ, il y a ${{k}}$ cerfs. Avec ${{p}}\\,\\%$ de plus, il y en a ${{eval:k*(100+p)/100}}$.'], ['k*a^6 <= 165'])],
       [{'k': 150, 'a': '0.7', 'p': 80}, {'k': 20, 'a': '1.3', 'p': 200}], noeud=SEUIL, delay=75)
