"""Écrit les 10 modèles neufs du groupe « Évolutions » (objectifs 11 à 16), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-information-chiffree/g3.py scripts/questions/2de-objectifs-information-chiffree-evolutions
"""
import sys

from commun import EVOLUTION, G, case, choix, cocher, deux, distinctes, err, groupe, qcm, var, variation

modele = groupe(sys.argv[1], EVOLUTION, G)

# --- Objectif 11 : proportion ou évolution ----------------------------------------------------------------------------
H11 = 'Le pourcentage compare-t-il une partie à un tout, ou une valeur à sa valeur d\'avant ?'
P = 'Ce pourcentage compare une partie à un tout : c\'est une proportion.'
E = 'Ce pourcentage compare une valeur à sa valeur d\'avant : c\'est une évolution.'
MOTS = {'une évolution': (P, 'Proportion'), 'une proportion': (E, 'Évolution')}


def trier(quoi, justes, fausses):
    message, nom = MOTS[quoi]
    return cocher(f'Dans quelles phrases le pourcentage exprime-t-il **{quoi}** ? Coche toutes les bonnes réponses.', [f'« {x} »' for x in justes + fausses], [(nom, message)] * len(fausses), [var('p', '12|15|18|24|32|35')],
                  [f'Pour les phrases à cocher : {(E if quoi == "une évolution" else P)[0].lower()}{(E if quoi == "une évolution" else P)[1:]}', f'Pour les autres : {message[0].lower()}{message[1:]}'], H11)


modele('O11a-proportion-ou-evolution', 'Dire si un pourcentage exprime une proportion ou une évolution', 'Phrases à trier.', '2-367',
       [trier('une évolution', ['Le loyer a pris ${{p}}\\,\\%$ en trois ans.', 'La fréquentation du musée recule de ${{p}}\\,\\%$.'], ['${{p}}\\,\\%$ des élèves sont internes.', 'La forêt couvre ${{p}}\\,\\%$ du pays.']),
        trier('une proportion', ['Les moins de $20$ ans forment ${{p}}\\,\\%$ de la population.', 'Ce fromage contient ${{p}}\\,\\%$ de matières grasses.'], ['Tout le magasin est à moins ${{p}}\\,\\%$.', 'Le nombre d\'abonnés a gagné ${{p}}\\,\\%$ ce mois-ci.']),
        trier('une évolution', ['Ce téléphone a perdu ${{p}}\\,\\%$ de sa valeur en un an.', 'Les ventes de vélos ont bondi de ${{p}}\\,\\%$.'], ['Le candidat a obtenu ${{p}}\\,\\%$ des voix.', 'Un salarié sur quatre, soit $25\\,\\%$, vient à vélo.'])],
       [{'p': 18}, {'p': 18}, {'p': 18}], delay=60)

# --- Objectif 13 : variation absolue et taux ----------------------------------------------------------------------------
H13 = 'Variation absolue : arrivée moins départ. Taux d\'évolution : cette variation, divisée par la valeur de départ.'
SENS = 'La valeur baisse : la variation est négative.'
DEPART = 'Tu as divisé par la valeur d\'arrivée : on compare toujours à la valeur de départ.'


def variation_et_taux(texte, unite, grandeur, variables, conditions):
    fin = f'\n\nVariation absolue : $?{unite}$\n\nTaux d\'évolution : $?\\,\\%$'
    return variation(texte + fin, variables + [var('W', 'eval:V*(100-t)/100')],
                     [case('{{eval:W-V}}', [err('{{eval:V-W}}', 'Signe oublié', SENS), err('-{{t}}', 'Taux donné', 'C\'est le taux d\'évolution : la variation absolue est une différence.')]),
                      case('-{{t}}', [err('{{t}}', 'Signe oublié', 'La valeur baisse : le taux d\'évolution est négatif.'), err('-\\dfrac{ {{eval:100*(V-W)}} }{ {{W}} }', 'Division par la valeur d\'arrivée', DEPART), err('{{eval:-t/100;d}}', 'Écriture décimale', 'C\'est le taux en écriture décimale : on attend un pourcentage.')])],
                     [f'Variation absolue : ${{{{W}}}}-{{{{V}}}}={{{{eval:W-V}}}}$ {grandeur}.', 'Taux d\'évolution : $\\dfrac{ {{eval:W-V}} }{ {{V}} }={{eval:-t/100;d}}$, soit $-{{t}}\\,\\%$.'], H13, conditions)


modele('O13a-variation-et-taux', 'Calculer une variation absolue et un taux d\'évolution : cas 1', 'Entre deux valeurs.', '2-367',
       [variation_et_taux('Le prix d\'un manteau passe de ${{V}}~\\unit{€}$ à ${{W}}~\\unit{€}$.', '~\\unit{€}', 'euros', [var('m', '3..12'), var('V', 'eval:20*m'), var('t', '10|15|20|25|30|35|40|45')], ['V-W != t']),
        variation_et_taux('Le nombre d\'adhérents d\'un club passe de ${{V}}$ à ${{W}}$.', '~\\text{adhérents}', 'adhérents', [var('m', '2..9'), var('V', 'eval:100*m'), var('t', '3..18')], None)],
       [{'m': 6, 't': 25}, {'m': 4, 't': 6}], delay=75)

modele('O13b-grande-hausse', 'Calculer une variation absolue et un taux d\'évolution : cas 2', 'La valeur fait plus que doubler.', '2-367',
       [variation('Le nombre d\'abonnés d\'une chaîne passe de ${{V}}$ à ${{W}}$.\n\nSon taux d\'évolution est $?\\,\\%$.', [var('m', '3..20'), var('V', 'eval:20*m'), var('t', '110|120|125|140|150|175|180|220|250|300'), var('W', 'eval:V*(100+t)/100')],
                  [case('{{t}}', [err('{{eval:100+t}}', 'Coefficient lu comme un taux', 'C\'est ce que représente l\'arrivée par rapport au départ : le taux ne compte que ce qui a été ajouté.'), err('{{eval:t/100;d}}', 'Écriture décimale', 'C\'est le taux en écriture décimale : on attend un pourcentage.'), err('{{eval:W-V}}', 'Variation absolue', 'C\'est la variation absolue : divise-la par la valeur de départ.')])],
                  ['$\\dfrac{ {{W}}-{{V}} }{ {{V}} }=\\dfrac{ {{eval:W-V}} }{ {{V}} }={{eval:t/100;d}}$, soit ${{t}}\\,\\%$.', 'Une hausse de plus de $100\\,\\%$ veut dire que la valeur a plus que doublé.'], H13, ['W-V != t']),
        variation('En dix ans, la production d\'une usine a été multipliée par ${{eval:k/10;d}}$.\n\nSon taux d\'évolution est $?\\,\\%$.', [var('k', '21..60')],
                  [case('{{eval:10*k-100}}', [err('{{eval:10*k}}', 'Coefficient lu comme un taux', 'Multiplier par un, ce n\'est pas augmenter : le taux ne compte que ce qui a été ajouté.'), err('{{eval:(k-10)/10;d}}', 'Écriture décimale', 'C\'est le taux en écriture décimale : on attend un pourcentage.'), err('{{eval:k/10;d}}', 'Coefficient recopié', 'C\'est le coefficient multiplicateur : retire un, puis passe en pourcentage.')])],
                  ['Taux $=$ coefficient $-1$ : ${{eval:k/10;d}}-1={{eval:(k-10)/10;d}}$, soit ${{eval:10*k-100}}\\,\\%$.'], 'Pour une production de départ de $100$, quelle est la production d\'arrivée ? Qu\'a-t-on ajouté ?')],
       [{'m': 4, 't': 150}, {'k': 35}], delay=60)

H13C = 'Pour chacun, calcule la hausse en euros, puis divise-la par le prix de départ.'
ART = choix(['l\'article A', 'l\'article B'], melanger=False)


def plus_forte(petit):
    grand = 1 - petit
    noms = 'AB'
    prix = {petit: ('{{a}}', '{{eval:a*(100+s)/100}}'), grand: ('{{b}}', '{{eval:b*(100+t)/100}}')}
    hausse = {petit: ('{{eval:a*s/100}}', '{{s}}'), grand: ('{{eval:b*t/100}}', '{{t}}')}
    return variation('Le prix de l\'article A passe de $%s~\\unit{€}$ à $%s~\\unit{€}$, celui de l\'article B de $%s~\\unit{€}$ à $%s~\\unit{€}$.\n\nLa plus forte hausse en euros est celle de :\n\n%s\n\nLa plus forte hausse en pourcentage est celle de :\n\n%s' % (*prix[0], *prix[1], ART, ART),
                     [var('a', '20|40|60|80'), var('s', '25|30|40|50'), var('b', '200|300|400|500'), var('t', '10|12|15|20')],
                     [deux(grand, 'Compare les deux différences de prix, en euros.', 'Mauvais article'), deux(petit, 'La plus forte hausse en euros n\'est pas forcément la plus forte en pourcentage : divise chaque hausse par le prix de départ.', 'Hausse en euros')],
                     [f'Article {noms[i]} : ${hausse[i][0]}~\\unit{{€}}$ de plus, soit $\\dfrac{{ {hausse[i][0]} }}{{ {prix[i][0]} }}$, donc ${hausse[i][1]}\\,\\%$.' for i in (0, 1)], H13C, ['a*s < b*t'])


modele('O13c-euros-ou-pourcentage', 'Comparer deux hausses, en euros et en pourcentage', 'La plus forte en euros n\'est pas la plus forte en pourcentage.', '2-365',
       [plus_forte(0), plus_forte(1)], [{'a': 40, 's': 50, 'b': 300, 't': 10}] * 2, delay=90)

# --- Objectif 14 : valeur après une évolution ------------------------------------------------------------------------
H14 = 'Par quel nombre multiplie-t-on la valeur de départ ?'
MONTANT = 'C\'est seulement le montant du changement : on cherche la valeur d\'arrivée.'
AJOUT = 'Un pourcentage n\'est pas une quantité fixe : il se prend sur la valeur de départ.'
DIXIEMES = 'Écris le pourcentage sous la forme d\'un nombre décimal : il y a des centièmes, pas des dixièmes.'


def apres(texte, variables, s, petit):
    """s : '+' ou '-' ; petit : le taux n'a qu'un chiffre (virgule mal placée)."""
    c = '{{eval:1%st/100;d}}' % s
    troisieme = err('{{eval:V*(10%st)/10}}' % s, 'Virgule mal placée', DIXIEMES) if petit else err('{{eval:V*(100%st)/100;d}}' % '+-'[s == '+'], 'Sens inversé', 'La valeur %s : relis l\'énoncé.' % ('augmente' if s == '+' else 'baisse'))
    return variation(texte, variables, [case('{{eval:V*(100%st)/100;d}}' % s, [err('{{eval:V*t/100;d}}', 'Montant du changement', MONTANT), err('{{eval:V%st}}' % s, 'Pourcentage pris pour une quantité', AJOUT), troisieme])],
                     [f'{"Augmenter" if s == "+" else "Baisser"} de ${{{{t}}}}\\,\\%$, c\'est multiplier par $1{s}{{{{eval:t/100;d}}}}={c}$.', f'${{{{V}}}}\\times{c}={{{{eval:V*(100{s}t)/100;d}}}}$.'], H14)


CENT, PT = [var('m', '4..15'), var('V', 'eval:100*m')], var('t', '2..9')
DIX, GT = [var('m', '3..20'), var('V', 'eval:20*m')], var('t', '15|20|25|30|35|40|45')
modele('O14a-apres-une-hausse', 'Calculer une valeur après une évolution : cas 1', 'Hausse en pourcentage.', '2-377',
       [apres('Un loyer de ${{V}}~\\unit{€}$ augmente de ${{t}}\\,\\%$.\n\nLe nouveau loyer est de $?~\\unit{€}$.', CENT + [PT], '+', True),
        apres('Une association compte ${{V}}$ membres. En un an, ce nombre augmente de ${{t}}\\,\\%$.\n\nL\'association compte alors $?$ membres.', DIX + [GT], '+', False)],
       [{'m': 7, 't': 3}, {'m': 12, 't': 35}], delay=45)
modele('O14b-apres-une-baisse', 'Calculer une valeur après une évolution : cas 2', 'Baisse en pourcentage.', '2-377',
       [apres('Un billet d\'avion à ${{V}}~\\unit{€}$ baisse de ${{t}}\\,\\%$.\n\nLe nouveau prix est de $?~\\unit{€}$.', DIX + [GT], '-', False),
        apres('Un village compte ${{V}}$ habitants. En dix ans, sa population baisse de ${{t}}\\,\\%$.\n\nLe village compte alors $?$ habitants.', CENT + [PT], '-', True)],
       [{'m': 12, 't': 35}, {'m': 8, 't': 6}], delay=45)

# --- Objectif 15 : valeur de départ -------------------------------------------------------------------------------------
H15 = 'Appelle $x$ la valeur de départ : par quel nombre l\'a-t-on multipliée ?'
RETOUR = 'Le pourcentage se prend sur la valeur de départ, pas sur la valeur d\'arrivée : divise par le coefficient.'
ENCORE = 'Tu as appliqué l\'évolution une deuxième fois : on cherche la valeur d\'avant.'


def avant(texte, variables, s, conditions=None):
    c = '{{eval:1%st/100;d}}' % s
    o = '+-'[s == '+']
    return variation(texte, variables + [var('R', 'eval:X*(100%st)/100' % s)],
                     [case('{{X}}', [err('{{eval:R*(100%st)/100;d}}' % o, 'Taux inverse appliqué', RETOUR), err('{{eval:R*(100%st)/100;d}}' % s, 'Évolution appliquée deux fois', ENCORE), err('{{eval:R%st}}' % o, 'Pourcentage pris pour une quantité', 'Un pourcentage n\'est pas une quantité fixe : il se prend sur la valeur de départ.')])],
                     [f'La valeur de départ a été multipliée par $1{s}{{{{eval:t/100;d}}}}={c}$.', f'Valeur de départ : $\\dfrac{{ {{{{R}}}} }}{{ {c} }}={{{{X}}}}$.'], H15, conditions)


X = [var('m', '3..30'), var('X', 'eval:20*m')]
modele('O15a-avant-une-hausse', 'Retrouver une valeur de départ : cas 1', 'Avant une hausse.', '2-377',
       [avant('Après une hausse de ${{t}}\\,\\%$, un abonnement coûte ${{R}}~\\unit{€}$ par an.\n\nAvant la hausse, il coûtait $?~\\unit{€}$.', X + [var('t', '10|15|20|25|30|40|50')], '+', ['R-t != X']),
        avant('En vingt ans, la population d\'un village a augmenté de ${{t}}\\,\\%$ : il compte maintenant ${{R}}$ habitants.\n\nIl y a vingt ans, il en comptait $?$.', X + [var('t', '60|75|80|120|150')], '+', ['R-t != X', 't < 100 or m > 6'])],
       [{'m': 12, 't': 25}, {'m': 20, 't': 60}], delay=60)
modele('O15b-avant-une-baisse', 'Retrouver une valeur de départ : cas 2', 'Avant une baisse.', '2-377',
       [avant('Après une remise de ${{t}}\\,\\%$, une console est vendue ${{R}}~\\unit{€}$.\n\nAvant la remise, elle coûtait $?~\\unit{€}$.', X + [var('t', '10|15|20|25|30|40')], '-', ['R+t != X']),
        avant('En un an, le nombre d\'abonnés d\'un journal a baissé de ${{t}}\\,\\%$. Il en reste ${{R}}$.\n\nUn an plus tôt, le journal avait $?$ abonnés.', X + [var('t', '35|45|55|60|65')], '-', ['R+t != X'])],
       [{'m': 12, 't': 25}, {'m': 20, 't': 60}], delay=60)

# --- Objectif 16 : graphique de taux --------------------------------------------------------------------------------------
H16 = 'Un point donne le taux de l\'année, pas la valeur de la grandeur. Que dit le signe du taux ?'


def graphique(quoi, description):
    points = ' ; '.join('({{eval:Y+%d}} ; {{eval:t%d/2;d}})' % (i, i) for i in range(8))
    return (f'Le graphique donne le taux d\'évolution annuel {quoi} : chaque point compare une année à la précédente.\n\n```courbe\nx: {{{{eval:Y-1}}}} ; {{{{eval:Y+8}}}}\ny: -4 ; 5\ngrille: 1 ; 0.5\n'
            f'axes: x = Année ; y = Taux d\'évolution (%)\ntaille: grande\ndescription: {description}, de {{{{Y}}}} à {{{{eval:Y+7}}}}.\ndonnées: {points}\n```')


Y = var('Y', '2012..2017')

def place(i, *valeurs):
    """Taux du point i : une valeur imposée si i est le point voulu, u_i sinon. `valeurs` : (indice, expression)."""
    return var('t%d' % i, 'eval:u%d' % i + ''.join('+max(0,1-abs(%s-%d))*(%s-u%d)' % (j, i, v, i) for j, v in valeurs))



def lire(quoi, sujet, description, signe):
    """Le taux de l'année demandée a le signe voulu ; les années voisines donnent d'autres nombres."""
    autres = [place(i, ('k', 'r'), ('k-1', 'l'), ('k+1', 'n')) for i in range(8)]
    return variation(graphique(quoi, description) + f'\n\nEntre {{{{eval:Y+k-1}}}} et {{{{eval:Y+k}}}}, {sujet} :\n\n' + choix(['a augmenté', 'a baissé'], melanger=False) + '\n\nLe changement est de $?\\,\\%$.',
                     [Y, var('k', '1..6'), var('r', '2..8' if signe > 0 else '-7..-2'), var('l', '-6..-1' if signe > 0 else '1..8'), var('n', '1..8')] + [var('u%d' % i, '-6..8') for i in range(8)] + autres,
                     [deux(0 if signe > 0 else 1, 'C\'est le signe du taux qui dit si la grandeur augmente ou baisse, pas la pente entre deux points.'),
                      case('{{eval:abs(r)/2;d}}', [err('{{eval:-abs(r)/2;d}}', 'Signe gardé', 'Le sens est déjà dit : le pourcentage s\'écrit sans signe.'), err('{{eval:abs(l)/2;d}}', 'Année d\'avant', 'Tu as lu le point de l\'année d\'avant.'), err('{{eval:abs(n)/2;d}}', 'Année d\'après', 'Tu as lu le point de l\'année d\'après.')])],
                     ['Le point de {{eval:Y+k}} donne le taux entre {{eval:Y+k-1}} et {{eval:Y+k}} : ${{eval:r/2;d}}\\,\\%$.', f'Le taux est {"positif : la grandeur a augmenté" if signe > 0 else "négatif : la grandeur a baissé"} de ${{{{eval:abs(r)/2;d}}}}\\,\\%$.'],
                     H16, ['abs(l) != abs(r)', 'abs(n) != abs(r)', 'abs(l) != abs(n)'])


GAZ = ('du prix du gaz', 'le prix du gaz', 'Taux d\'évolution annuel du prix du gaz, en pourcentage')
ZOO = ('du nombre de visiteurs d\'un zoo', 'le nombre de visiteurs', 'Taux d\'évolution annuel du nombre de visiteurs, en pourcentage')
modele('O16a-lire-une-annee', 'Lire un graphique de taux d\'évolution : cas 1', 'Sens et pourcentage d\'une année.', '2-367',
       [lire(*GAZ, 1), lire(*ZOO, -1)], [{'Y': 2014, 'k': 3, 'r': 4, 'l': -3, 'n': 6, **{'u%d' % i: 2 for i in range(8)}}, {'Y': 2014, 'k': 3, 'r': -4, 'l': 3, 'n': 6, **{'u%d' % i: 2 for i in range(8)}}], delay=60)

OPT = ['augmente chaque année', 'baisse chaque année', 'augmente, puis baisse', 'baisse, puis augmente']


def trois_ans(quoi, sujet, description, signe):
    s = '' if signe > 0 else '-'
    ts = [place(i, ('k', f'{s}(3*w-g)'), ('k+1', f'{s}2*w'), ('k+2', f'{s}w')) for i in range(8)]
    juste, contraire = (0, 1) if signe > 0 else (1, 0)
    pente = 'Les points %s, mais ce sont des taux : regarde leur signe, pas leur pente.' % ('descendent' if signe > 0 else 'montent')
    erreurs = {contraire: ('Pente lue au lieu du signe', pente), 2: ('Changement de sens inventé', 'Les trois taux ont le même signe : le sens ne change pas.'), 3: ('Changement de sens inventé', 'Les trois taux ont le même signe : le sens ne change pas.')}
    return qcm(graphique(quoi, description) + f'\n\nDe {{{{eval:Y+k-1}}}} à {{{{eval:Y+k+2}}}}, {sujet} :', OPT, juste, erreurs, [Y, var('k', '1..5'), var('w', '1..2'), var('g', '0..1')] + [var('u%d' % i, '-6..8') for i in range(8)] + ts,
               ['Les taux des trois années sont ${{eval:%s(3*w-g)/2;d}}\\,\\%%$, ${{eval:%s2*w/2;d}}\\,\\%%$ et ${{eval:%sw/2;d}}\\,\\%%$.' % (s, s, s),
                'Ils sont tous %s : la grandeur %s chaque année, de moins en moins vite.' % (('positifs', 'augmente') if signe > 0 else ('négatifs', 'baisse'))], H16, ['3*w-g > 2*w'])


modele('O16b-sur-trois-ans', 'Lire un graphique de taux d\'évolution : cas 2', 'Ce que fait la grandeur sur plusieurs années.', '2-367',
       [trois_ans(*GAZ, 1), trois_ans(*ZOO, -1)], [{'Y': 2014, 'k': 3, 'w': 2, 'g': 0, **{'u%d' % i: 2 for i in range(8)}}] * 2, delay=60)
