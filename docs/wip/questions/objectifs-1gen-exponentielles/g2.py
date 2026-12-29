"""Écrit les 8 modèles neufs du groupe « Sens de variation et courbe » (objectifs 5 à 10).

Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette (PLACE), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-1gen-exponentielles/g2.py scripts/questions/1gen-objectifs-exponentielles-courbe
"""
import sys

from commun import AX, G, cocher, courbe, dec, ecarts, err, fonction, groupe, lecture, qcm, spec, var, variation

modele = groupe(sys.argv[1], AX, G)

# --- Objectif 5 : sens de variation -----------------------------------------------------------------------------
M5 = {0: ('Croissante', 'Le nombre élevé à la puissance $x$ est plus petit que $1$.'), 1: ('Décroissante', 'Le nombre élevé à la puissance $x$ est plus grand que $1$.'), 2: ('Constante', 'Elle ne serait constante que pour le nombre $1$ : compare avec soin.')}


def sens(formule, juste, variables, etape, conditions=None):
    return qcm(fonction(formule) + '\n\nLa fonction $f$ est :', ['croissante', 'décroissante', 'constante'], juste, {i: e for i, e in M5.items() if i != juste}, variables,
               [etape, 'La fonction $f$ est donc %s.' % ('croissante' if juste == 0 else 'décroissante')], 'Compare à $1$ le nombre élevé à la puissance $x$.', conditions)


FR = '\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^x'
modele('O5a-sens-de-variation', 'Donner le sens de variation d\'une fonction x ↦ aˣ', 'Nombre proche de 1 ou fraction.', '1GEN-034',
       [sens('{{a}}^x', 0, [var('a', '1.02|1.005|1.1|1.01|1.3')], '${{a}}>1$.'), sens('{{a}}^x', 1, [var('a', '0.97|0.995|0.9|0.99|0.7')], '$0<{{a}}<1$.'),
        sens(FR, 0, [var('q', '3..9'), var('d', '1|2'), var('p', 'eval:q+d')], '$\\dfrac{ {{p}} }{ {{q}} }>1$, car ${{p}}>{{q}}$.', ['gcd(p,q) == 1']),
        sens(FR, 1, [var('p', '2..9'), var('d', '1|2'), var('q', 'eval:p+d')], '$0<\\dfrac{ {{p}} }{ {{q}} }<1$, car ${{p}}<{{q}}$.', ['gcd(p,q) == 1'])],
       [{'a': '1.02'}, {'a': '0.97'}, {'q': 4, 'd': 1}, {'p': 2, 'd': 1}], delay=30)

# --- Objectif 6 : comparer --------------------------------------------------------------------------------------------
H6 = 'Compare d\'abord les exposants. Puis demande-toi si la fonction est croissante ou décroissante.'
RANGE = 'Ici la fonction est %s : elle %s l\'ordre des exposants.'
VIRGULE = 'Compare bien les deux exposants : regarde le chiffre des dixièmes.'
V6 = [var('u', '1..4'), var('a', '1.2|1.7|2|3'), var('c', '0.3|0.5|0.8|0.9'), var('b', '1.1|1.5|4|5')]
modele('O6a-comparer', 'Comparer deux puissances d\'un même nombre', 'Exposants décimaux.', '1GEN-034',
       [cocher('Coche les comparaisons justes.', ['${{a}}^{ {{eval:u+0.5;d}} }<{{a}}^{ {{eval:u+1.2;d}} }$', '${{c}}^{ {{eval:u+0.5;d}} }>{{c}}^{ {{eval:u+1.2;d}} }$', '${{b}}^{ {{eval:u+0.4;d}} }>{{b}}^{ {{eval:u+0.9;d}} }$', '$0.6^{ {{eval:u+0.3;d}} }<0.6^{ {{eval:u+0.8;d}} }$', '${{b}}^{ {{eval:u+0.4;d}} }<{{b}}^{ {{eval:u+0.25;d}} }$'],
               [('Croissante prise pour décroissante', RANGE % ('croissante', 'garde')), ('Décroissante prise pour croissante', RANGE % ('décroissante', 'change')), ('Décimaux mal comparés', VIRGULE)], V6,
               ['Pour un nombre plus grand que $1$, la fonction est croissante : la plus grande puissance a le plus grand exposant.', 'Pour un nombre entre $0$ et $1$, elle est décroissante : c\'est le contraire.'], H6),
        cocher('Coche les comparaisons justes.', ['${{a}}^{ {{eval:u+0.4;d}} }>{{a}}^{ {{eval:u+0.35;d}} }$', '${{c}}^{ {{eval:u+0.7;d}} }<{{c}}^{ {{eval:u+0.65;d}} }$', '${{b}}^{ {{eval:u+1.1;d}} }<{{b}}^{ {{eval:u+0.6;d}} }$', '$0.4^{ {{eval:u+0.9;d}} }>0.4^{ {{eval:u+0.2;d}} }$', '${{b}}^{ {{eval:u+0.3;d}} }<{{b}}^{ {{eval:u+0.15;d}} }$'],
               [('Croissante prise pour décroissante', RANGE % ('croissante', 'garde')), ('Décroissante prise pour croissante', RANGE % ('décroissante', 'change')), ('Décimaux mal comparés', VIRGULE)], V6,
               ['Pour un nombre plus grand que $1$, la fonction est croissante : la plus grande puissance a le plus grand exposant.', 'Pour un nombre entre $0$ et $1$, elle est décroissante : c\'est le contraire.'], H6)],
       [{'u': 2, 'a': '1.2', 'c': '0.8', 'b': '1.5'}] * 2, delay=75)

# --- Objectif 7 : placer des points ----------------------------------------------------------------------------------------
H7 = 'Calcule les images de $0$, $1$, $2$ et $3$ : la puissance d\'abord, puis la multiplication.'


def placer(a, k, variables, haut, sens7):
    f = lambda x: '{{eval:k*%s^%d;d}}' % (a, x)  # noqa: E731
    points = ' ; '.join('%s=(%d ; {{eval:k*%s^%d}})' % (n, x, a, x) for x, n in enumerate('ABCD'))
    return variation(fonction('{{k}}\\times%s^x' % a) + '\n\nPlace les points $A$, $B$, $C$ et $D$ de la courbe de $f$ d\'abscisses $0$, $1$, $2$ et $3$.\n\n'
                     + courbe('-1 ; 4', '-{{g}} ; {{eval:g*%d}}' % haut, '1 ; {{g}}', 'placer: ' + points, 'Repère : abscisses de 1 en 1, ordonnées de {{g}} en {{g}}.'),
                     variables + [var('k', 'eval:%s' % k)], [],
                     ['$f(0)=%s$, $f(1)=%s$, $f(2)=%s$, $f(3)=%s$.' % tuple(f(x) for x in range(4)), 'On place $A(0\\,;%s)$, $B(1\\,;%s)$, $C(2\\,;%s)$ et $D(3\\,;%s)$ : la courbe %s.' % (*(f(x) for x in range(4)), sens7)], H7)


def specs7(vi, jeu, k, a):
    p = lambda ys: ['%d;%g' % (x, y) for x, y in enumerate(ys)]  # noqa: E731
    return [spec('juste', vi, p([k * a ** x for x in range(4)]), 'correct', jeu), spec('valeur en 0 oubliée', vi, p([0] + [k * a ** x for x in range(1, 4)]), 'incorrect', jeu),
            spec('évolution linéaire', vi, p([k + k * (a - 1) * x if a > 1 else max(k - k / 4 * x, 0) for x in range(4)]), 'incorrect', jeu)]


VG = [var('g', '1|2|5')]
# le rang des cases d'un geste n'a pas de jeu calculé : specs écrites ici
modele('O7a-placer-des-points', 'Placer des points de la courbe d\'une fonction k × aˣ', 'Images à calculer.', '1GEN-042',
       [placer('1.5', '8*g', VG, 29, 'monte de plus en plus vite'), placer('0.5', '16*g', VG, 18, 'descend de moins en moins vite'), placer('3', 'g', [var('g', '2|3|5')], 29, 'monte de plus en plus vite')],
       [{'g': 1}, {'g': 1}, {'g': 2}], specs7(0, {'g': 1, 'k': 8}, 8, 1.5) + specs7(1, {'g': 1, 'k': 16}, 16, 0.5) + specs7(2, {'g': 2, 'k': 2}, 2, 3), delay=90)

# --- Objectif 8 : image et antécédent -------------------------------------------------------------------------------------------
F = 'f(x) = {{k}}*{{a}}^x sur [0 ; 6]   bleu   nom=\\mathcal{C}_f'
BACT = 'La courbe donne le nombre de bactéries d\'une culture, en milliers, en fonction du temps, en heures.'
MEDI = 'La courbe donne la quantité d\'un médicament dans le sang, en milligrammes, en fonction du temps, en heures.'
D8 = 'Courbe %s de f(x) = {{k}} × {{a}}^x sur [0 ; 6] ; abscisses graduées de PAS, ordonnées de 1 en 1.'
VH, VB = [var('k', '1|2|3'), var('a', '1.3|1.4|1.5')], [var('k', '11|12|14|16'), var('a', '0.6|0.7|0.8')]
VOISIN = 'Tu as lu une heure trop %s : pars de ${{x}}$ sur l\'axe des abscisses.'


def lire_image(situation, unite, axe, variables, conditions):
    f = 'k*a^x'
    return variation(situation + '\n\n' + courbe('-0.5 ; 6.5', '-0.5 ; 17', '1 ; 1', F, D8.replace('PAS', '1 en 1') % ('croissante' if variables is VH else 'décroissante'), axes='x = Heures ; y = ' + axe)
                     + '\n\nAu bout de ${{x}}$ heures, on lit environ $?$ %s (à une demi-graduation près).' % unite, variables + [var('x', '2..5')],
                     [lecture(f, [('k*a^(x-1)', 'Abscisse précédente', VOISIN % 'tôt'), ('k*a^(x+1)', 'Abscisse suivante', VOISIN % 'tard'), ('k', 'Valeur de départ', 'C\'est la valeur au départ : pars de ${{x}}$ sur l\'axe des abscisses.')], 0.5)],
                     ['On part de ${{x}}$ sur l\'axe des abscisses et on va verticalement jusqu\'à la courbe.', 'On lit l\'ordonnée du point : environ ${{eval:round(10*k*a^x)/10;d}}$.'], 'La durée est une abscisse ; on cherche l\'ordonnée du point de la courbe.',
                     conditions + ecarts(0.55, f, 'k*a^(x-1)', 'k*a^(x+1)', 'k'))


modele('O8a-lire-une-image', 'Lire une image sur la courbe d\'une fonction exponentielle', 'Dans une situation, hausse ou baisse.', '1GEN-059',
       [lire_image(BACT, 'milliers de bactéries', 'Milliers', VH, ['k*a^6 <= 16.5']), lire_image(MEDI, 'milligrammes', 'mg', VB, [])],
       [{'k': 2, 'a': '1.4', 'x': 4}, {'k': 16, 'a': '0.7', 'x': 2}], delay=45)


def lire_antecedent(situation, unite, axe, variables, conditions):
    t = 'ln(y/k)/ln(a)'
    return variation(situation + '\n\n' + courbe('-0.5 ; 6.5', '-0.5 ; 17', '0.5 ; 1', F, D8.replace('PAS', '0,5 en 0,5') % ('croissante' if variables is VH else 'décroissante'), axes='x = Heures ; y = ' + axe)
                     + '\n\nOn lit ${{y}}$ %s au bout d\'environ $?$ heures (à une demi-graduation près).' % unite, variables + [var('y', '3..13')],
                     [lecture(t, [('y', 'Ordonnée recopiée', 'C\'est la quantité, lue sur l\'axe vertical : on demande la durée.'), ('2*' + t, 'Graduations comptées', 'Sur l\'axe des abscisses, une graduation vaut une demi-heure.')], 0.25)],
                     ['On part de ${{y}}$ sur l\'axe des ordonnées et on va horizontalement jusqu\'à la courbe.', 'On lit l\'abscisse du point : environ ${{eval:round(10*%s)/10;d}}$ heures.' % t], 'La quantité est une ordonnée ; on cherche l\'abscisse du point de la courbe.',
                     conditions + [t + ' >= 0.8', t + ' <= 5.7'] + ecarts(0.55, t, 'y', '2*' + t))


modele('O8b-lire-un-antecedent', 'Lire un antécédent sur la courbe d\'une fonction exponentielle', 'Dans une situation, hausse ou baisse.', '1GEN-059',
       [lire_antecedent(BACT, 'milliers de bactéries', 'Milliers', VH, ['k*a^6 <= 16.5', 'y > k']), lire_antecedent(MEDI, 'milligrammes', 'mg', VB, ['y < k'])],
       [{'k': 1, 'a': '1.5', 'y': 8}, {'k': 16, 'a': '0.7', 'y': 5}], delay=45)

# --- Objectif 9 : reconnaître la courbe -----------------------------------------------------------------------------------------
PLACE = [['3', '0', '1', '2'], ['3', '0', '1', '2']]


def relier(valeurs, noms):
    bloc = '````associer\n'
    for i, n in enumerate(noms):
        bloc += ('- ```courbe\n  x: -0.5 ; 4.5\n  y: -0.5 ; 6\n  grille: 1 ; 1\n  f(x) = {{%s}}^x sur [0 ; 4]   bleu\n  description: Courbe %d d\'une fonction x ↦ aˣ sur [0 ; 4], passant par (0 ; 1).\n  ```\n  -> $x\\mapsto{{%s}}^x$\n' % (n, i + 1, n))
    return variation('Relie chaque courbe à sa fonction.\n\n' + bloc + '````', [var(n, v) for n, v in zip(noms, valeurs)], [],
                     ['L\'ordonnée du point d\'abscisse $1$ est $a^1=a$ : on la lit sur chaque courbe.'] + ['Courbe %d : $x\\mapsto{{%s}}^x$, %s.' % (i + 1, n, t) for i, (n, t) in enumerate(zip(noms, TEXTE[noms[1] == 'd']))],
                     'La courbe monte-t-elle ou descend-elle ? Quelle est l\'ordonnée du point d\'abscisse $1$ ?')


TEXTE = {False: ['croissante, la moins rapide', 'croissante, la plus rapide', 'décroissante, la moins rapide', 'décroissante, la plus rapide'], True: ['décroissante', 'constante', 'croissante, la moins rapide', 'croissante, la plus rapide']}
J9 = [{'a': '1.2', 'b': '2', 'c': '0.8', 'd': '0.4'}, {'a': '0.5', 'd': '1', 'b': '1.5', 'c': '3'}]
modele('O9a-relier-courbes-fonctions', 'Relier des courbes à des fonctions x ↦ aˣ', 'Aucun point marqué.', '1GEN-035',
       [relier(['1.2|1.3', '2|2.5', '0.8|0.9', '0.4|0.5'], ['a', 'b', 'c', 'd']), relier(['0.5|0.6|0.7', '1', '1.4|1.5', '2.5|3'], ['a', 'd', 'b', 'c'])], J9,
       [s for i in (0, 1) for s in (spec('juste', i, PLACE[i], 'correct', J9[i]), spec('deux courbes échangées', i, PLACE[i][:2] + PLACE[i][:1:-1], 'incorrect', J9[i]))], delay=75)

# --- Objectif 10 : expression à partir de la courbe ---------------------------------------------------------------------------------
H10 = 'Que vaut $a^0$ ? Que vaut $a^1$ ?'


def lire_a(y, grille, valeurs, haut, tolerance, nature):
    return variation('La courbe représente une fonction $f$ de la forme $f(x)=a^x$.\n\n' + courbe('-0.5 ; 4.5', y, grille, 'f(x) = {{a}}^x sur [0 ; 4]   bleu   nom=\\mathcal{C}_f', 'Courbe %s d\'une fonction x ↦ aˣ sur [0 ; 4], passant par (0 ; 1).' % nature) + '\n\n$a=?$',
                     [var('a', valeurs)],
                     [lecture('a', [('1', 'Point d\'abscisse 0', 'Toutes ces courbes passent par ce point : lis l\'ordonnée du point d\'abscisse $1$.'), ('a^2', 'Point d\'abscisse 2', 'C\'est l\'image de $2$ : lis l\'ordonnée du point d\'abscisse $1$.')], tolerance)],
                     ['$f(1)=a^1=a$ : on lit l\'ordonnée du point d\'abscisse $1$.', '$a={{a}}$.'], H10)


T10 = 'Trouver l\'expression d\'une fonction exponentielle à partir de sa courbe : cas %d'
modele('O10a-lire-a', T10 % 1, 'Fonction aˣ : lire a.', '1GEN-059',
       [lire_a('-0.5 ; 8', '1 ; 0.5', '1.5|2|2.5|3', 8, 0.2, 'croissante'), lire_a('-0.1 ; 1.2', '1 ; 0.1', '0.4|0.5|0.6|0.7|0.8', 1.2, 0.04, 'décroissante')], [{'a': '2.5'}, {'a': '0.7'}], delay=40)


def lire_k_a(kas, haut, nature):
    ka = 'k*a'
    return variation('La courbe représente une fonction $f$ de la forme $f(x)=k\\times a^x$.\n\n' + courbe('-0.5 ; 4.5', '-0.5 ; %d' % haut, '1 ; 1', 'f(x) = {{k}}*{{a;d}}^x sur [0 ; 4]   bleu   nom=\\mathcal{C}_f', 'Courbe %s d\'une fonction x ↦ k × aˣ sur [0 ; 4], passant par (0 ; {{k}}) et (1 ; {{eval:k*a}}).' % nature)
                     + '\n\n$k=?$ et $a=?$', [var('k', kas[0]), var('m', kas[1]), var('a', 'eval:m/k')],
                     [dec('{{k}}', [err('1', 'a⁰ pris pour k', 'La courbe coupe l\'axe des ordonnées plus haut : $f(0)=k\\times a^0=k$.'), err('{{m}}', 'Image de 1', 'C\'est l\'image de $1$ : on lit $k$ au point d\'abscisse $0$.')]),
                      dec('{{a;d}}', [err('{{m}}', 'Image de 1', 'C\'est $k\\times a$ : il reste à diviser par $k$.'), err('{{eval:m-k}}', 'Écart au lieu du quotient', 'On passe de l\'image de $0$ à celle de $1$ en multipliant, pas en ajoutant.')])],
                     ['$f(0)=k\\times a^0=k$ : on lit $k={{k}}$.', '$f(1)=k\\times a={{m}}$, donc $a=\\dfrac{ {{m}} }{ {{k}} }={{a;d}}$.'], H10 + ' Calcule ensuite $f(0)$ et $f(1)$ avec $k$ et $a$.', ['abs(m/k-(m-k)) > 0.05'] + (['m > k', 'k*a^4 <= 17'] if nature == 'croissante' else ['m < k', 'm >= 0.4*k']))


modele('O10b-lire-k-et-a', T10 % 2, 'Fonction k × aˣ : lire k et a.', '1GEN-059',
       [lire_k_a(('2|4', '3..5'), 18, 'croissante'), lire_k_a(('5|8|10', '3..9'), 11, 'décroissante')], [{'k': 4, 'm': 5}, {'k': 10, 'm': 7}], delay=75)
