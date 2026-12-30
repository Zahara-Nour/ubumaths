"""Écrit les 10 modèles neufs du groupe « Représenter une série regroupée en classes » (objectifs 10 à 14), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g3.py scripts/questions/2de-objectifs-statistiques-classes-graphiques
"""
import sys

from commun import DONNEES, G, borne, case, choix_figures, classes, distinctes, err, figure, groupe, intervalle, tableau, var, variation

modele = groupe(sys.argv[1], DONNEES, G)
X = [var('x0', '0|10|20|30'), var('h', '5|10')]
PAIRS = [w for i in range(1, 6) for w in (var(f's{i}', '1..7'), var(f'n{i}', f'eval:2*s{i}'))]
N5 = ['{{n%d}}' % i for i in range(1, 6)]
TOT = 'n1+n2+n3+n4+n5'

# --- Objectif 10 : effectif de plusieurs classes --------------------------------------------------------------------
H10 = 'Quels rectangles sont du bon côté de la valeur donnée ? Ajoute leurs hauteurs.'
COTE = 'Tu as compté l\'autre côté : repère la valeur sur l\'axe horizontal, puis relis de quel côté on cherche.'
SEULE = 'Tu as lu un seul rectangle : il faut ajouter les effectifs de toutes les classes de ce côté.'
TROP = 'Tu as pris un rectangle de trop : chaque classe s\'arrête à sa borne de droite.'
HISTO = figure('histogramme', 'Durée (min) ; Effectif', classes(N5), 'Histogramme de cinq classes de même amplitude.')
K = [var('k', '2|3'), var('b', 'eval:x0+k*h'), var('T', 'eval:' + TOT), var('G', 'eval:n1+n2+(k-2)*n3'), var('D', 'eval:T-G')]
AP, AV = '(3-k)*n3+(k-2)*n4', '(3-k)*n2+(k-2)*n3'
modele('O10b-plusieurs-classes', 'Lire un histogramme : effectif de plusieurs classes', 'Moins de, ou au moins, une valeur donnée.', '2-372',
       [variation('Cet histogramme donne la durée du trajet des élèves d\'un lycée jusqu\'à leur salle de sport.\n\n' + HISTO + '\n\n$?$ élèves mettent moins de ${{b}}~\\unit{min}$.', X + PAIRS + K,
                  [case('{{G}}', [err('{{D}}', 'Autre côté', COTE), err('{{eval:%s}}' % AV, 'Une seule classe', SEULE), err('{{eval:G+%s}}' % AP, 'Une classe de trop', TROP)])],
                  ['On ajoute les effectifs des classes situées avant ${{b}}$.', '${{n1}}+{{n2}}{{if:k==3|+{{n3}}|}}={{G}}$.'], H10, distinctes('G', 'D', AV, 'G+' + AP)),
        variation('Cet histogramme donne la durée des appels reçus par un standard téléphonique.\n\n' + HISTO + '\n\n$?$ appels ont duré au moins ${{b}}~\\unit{min}$.', X + PAIRS + K,
                  [case('{{D}}', [err('{{G}}', 'Autre côté', COTE), err('{{eval:%s}}' % AP, 'Une seule classe', SEULE), err('{{eval:D+%s}}' % AV, 'Une classe de trop', TROP)])],
                  ['On ajoute les effectifs des classes situées à partir de ${{b}}$.', '${{if:k==2|{{n3}}+|}}{{n4}}+{{n5}}={{D}}$.'], H10, distinctes('G', 'D', AP, 'D+' + AV))],
       [{'x0': 0, 'h': 5, 's1': 3, 's2': 3, 's3': 6, 's4': 4, 's5': 1, 'k': 2}, {'x0': 10, 'h': 10, 's1': 2, 's2': 3, 's3': 6, 's4': 4, 's5': 1, 'k': 2}], delay=60)

# --- Objectif 11 : fréquences cumulées croissantes ------------------------------------------------------------------
H11 = 'Ajoute les fréquences depuis la première classe, jusqu\'à celle demandée.'
PROPRE = 'C\'est la fréquence de cette classe seule : ajoute aussi celles des classes précédentes.'
MANQUE = 'Tu t\'es arrêté une classe trop tôt : la classe demandée compte aussi.'
FIN = 'Tu as cumulé en partant de la fin : pour des fréquences cumulées croissantes, on part de la première classe.'
F5 = [var('f1', '4..14'), var('f2', '12..24'), var('f3', '15..28'), var('f4', '12..24'), var('f5', 'eval:100-f1-f2-f3-f4'), var('k', '3|4'), var('R', 'eval:f1+f2+f3+(k-3)*f4'), var('q', 'eval:(4-k)*f3+(k-3)*f4'), var('g', 'eval:x0+(k-1)*h'), var('d', 'eval:x0+k*h')]


def tab(entete, valeurs):
    return tableau(entete, [[intervalle(i), f'${v}$'] for i, v in enumerate(valeurs)])


def cumulee(texte, fin):
    return variation(texte + '\n\n' + tab(['Classe', 'Fréquence (%)'], ['{{f%d}}' % i for i in range(1, 6)]) + '\n\n' + fin, X + F5,
                     [case('{{R}}', [err('{{q}}', 'Fréquence de la classe', PROPRE), err('{{eval:R-q}}', 'Une classe oubliée', MANQUE), err('{{eval:100-R+q}}', 'Cumul par la fin', FIN)])],
                     ['On ajoute les fréquences des ${{k}}$ premières classes.', '${{f1}}+{{f2}}+{{f3}}{{if:k==4|+{{f4}}|}}={{R}}$.'], H11, ['f5 >= 3'] + distinctes('R', 'q', 'R-q', '100-R+q'))


modele('O11b-depuis-les-frequences', 'Calculer une fréquence cumulée croissante : cas 1', 'Les fréquences des classes sont données.', '2-480',
       [cumulee('On a relevé la distance, en kilomètres, parcourue par des cyclistes.', 'La fréquence cumulée croissante de la classe $\\left[{{g}}\\,;{{d}}\\right[$ est $?\\,\\%$.'),
        cumulee('On a relevé la masse, en grammes, des lettres distribuées par un facteur.', '$?\\,\\%$ des lettres pèsent moins de ${{d}}~\\unit{g}$.')],
       [{'x0': 10, 'h': 10, 'f1': 8, 'f2': 20, 'f3': 25, 'f4': 22, 'k': 3}, {'x0': 0, 'h': 5, 'f1': 8, 'f2': 20, 'f3': 25, 'f4': 22, 'k': 4}], delay=60)


def depuis_effectifs(texte, fin, N, bornes):
    q = 100 // N
    return variation(texte + '\n\n' + tab(['Classe', 'Effectif'], N5) + '\n\n' + fin, X + [var(f'n{i}', bornes) for i in range(1, 5)] + [var('n5', f'eval:{N}-n1-n2-n3-n4'), var('k', '2|3'), var('C', 'eval:n1+n2+(k-2)*n3'), var('m', 'eval:(3-k)*n2+(k-2)*n3'), var('g', 'eval:x0+(k-1)*h'), var('d', 'eval:x0+k*h')],
                     [case('{{eval:%d*C}}' % q, [err('{{C}}', 'Effectif cumulé', 'C\'est l\'effectif cumulé : compare-le à l\'effectif total pour avoir un pourcentage.'), err('{{eval:%d*m}}' % q, 'Fréquence de la classe', PROPRE), err('{{eval:100-%d*(C-m)}}' % q, 'Cumul par la fin', FIN)])],
                     [f'L\'effectif total est ${N}$.', 'Effectif cumulé : ${{n1}}+{{n2}}{{if:k==3|+{{n3}}|}}={{C}}$.', '$\\dfrac{ {{C}} }{%d}=\\dfrac{ {{eval:%d*C}} }{100}$, soit ${{eval:%d*C}}\\,\\%%$.' % (N, q, q)],
                     'Calcule d\'abord l\'effectif total, puis l\'effectif cumulé jusqu\'à la classe demandée.', ['n5 >= 1', 'n5 <= %d' % (N // 3)] + distinctes(f'{q}*C', 'C', f'{q}*m', f'100-{q}*(C-m)'))


DEMANDE = 'La fréquence cumulée croissante de la classe $\\left[{{g}}\\,;{{d}}\\right[$ est $?\\,\\%$.'
modele('O11c-depuis-les-effectifs', 'Calculer une fréquence cumulée croissante : cas 2', 'Les effectifs des classes sont donnés.', '2-480',
       [depuis_effectifs('On a relevé la durée, en minutes, des visites d\'un musée.', DEMANDE, 50, '6..14'), depuis_effectifs('On a relevé la distance, en kilomètres, parcourue en un mois par des coureurs.', '$?\\,\\%$ des coureurs ont parcouru moins de ${{d}}~\\unit{km}$.', 25, '3..7'),
        depuis_effectifs('On a mesuré la taille, en centimètres, de jeunes arbres.', DEMANDE, 20, '2..5')],
       [{'x0': 10, 'h': 10, 'n1': 7, 'n2': 12, 'n3': 13, 'n4': 9, 'k': 3}, {'x0': 10, 'h': 10, 'n1': 4, 'n2': 6, 'n3': 7, 'n4': 5, 'k': 2}, {'x0': 0, 'h': 10, 'n1': 2, 'n2': 5, 'n3': 4, 'n4': 5, 'k': 3}], delay=90)

# --- Objectif 12 : reconnaître un histogramme ou un polygone --------------------------------------------------------


def reconnaitre(kind, axes, quoi, tableau_, ordre, suite, variables, etapes, hint, conditions, messages):
    def option(indices, d):
        return figure(kind, axes, classes([suite % i for i in indices]), d, retrait='  ', petite=True)
    return variation(tableau_ + '\n\n' + quoi + '\n\n' + choix_figures([option(o, d) for o, d in ordre]), variables,
                     [case('0', [err('1', 'Classes dans l\'ordre inverse', messages[0]), err('2', 'Deux classes échangées', messages[1])])], etapes, hint, conditions)


E4 = [var(f's{i}', '1..7') for i in range(1, 5)] + [var(f'n{i}', f'eval:2*s{i}') for i in range(1, 5)]
D4 = lambda o: 'Quatre classes, de gauche à droite : ' + ' ; '.join('{{n%d}}' % i for i in o) + '.'  # noqa: E731
modele('O12a-histogramme', 'Reconnaître un graphique d\'une série en classes : cas 1', 'Retrouver l\'histogramme d\'un tableau d\'effectifs.', '2-372',
       [reconnaitre('histogramme', 'Durée (min) ; Effectif', 'Quel histogramme représente cette série ?', tableau(['Durée (min)', 'Effectif'], [[intervalle(i), '${{n%d}}$' % (i + 1)] for i in range(4)]),
                    [(o, D4(o)) for o in ((1, 2, 3, 4), (4, 3, 2, 1), (1, 3, 2, 4))], '{{n%d}}', X + E4, ['Première classe : effectif ${{n1}}$. On contrôle ensuite les autres hauteurs, de gauche à droite : ${{n2}}$, ${{n3}}$ et ${{n4}}$.'],
                    'Compare la hauteur du premier rectangle à l\'effectif de la première classe, puis passe au suivant.', ['abs(s1-s4) >= 2', 'abs(s2-s3) >= 2'],
                    ('Les effectifs sont à l\'envers : la première classe du tableau est à gauche.', 'Contrôle les deux rectangles du milieu : leurs effectifs sont échangés.'))],
       [{'x0': 0, 'h': 10, 's1': 2, 's2': 6, 's3': 4, 's4': 5}], delay=60)

P4 = [var('c1', '1..3'), var('c2', '1..4'), var('c3', '1..4'), var('c4', 'eval:10-c1-c2-c3')] + [var(f'f{i}', f'eval:10*c{i}') for i in range(1, 5)]
F4 = lambda o: 'Polygone de quatre classes de fréquences, de gauche à droite : ' + ' ; '.join('{{f%d}}' % i for i in o) + '.'  # noqa: E731
modele('O12b-polygone', 'Reconnaître un graphique d\'une série en classes : cas 2', 'Retrouver le polygone des fréquences cumulées croissantes.', '2-480',
       [reconnaitre('frequences-cumulees', 'Âge ; Fréquence cumulée', 'Quel est le polygone des fréquences cumulées croissantes de cette série ?', tableau(['Âge', 'Fréquence (%)'], [[intervalle(i), '${{f%d}}$' % (i + 1)] for i in range(4)]),
                    [(o, F4(o)) for o in ((1, 2, 3, 4), (4, 3, 2, 1), (1, 3, 2, 4))], '{{f%d}}', [var('x0', '10|20'), var('h', '10')] + P4,
                    ['Fréquences cumulées croissantes : ${{f1}}$ ; ${{eval:f1+f2}}$ ; ${{eval:f1+f2+f3}}$ ; $100$.', 'Le polygone passe par les points d\'abscisses ' + ' ; '.join('$%s$' % borne(i) for i in (1, 2, 3, 4)) + ' qui ont ces ordonnées.'],
                    'Calcule les fréquences cumulées : chacune se lit à la borne de droite de sa classe.', ['c4 >= 1', 'abs(c1-c4) >= 1', 'abs(c2-c3) >= 1'],
                    ('Les fréquences ont été cumulées en partant de la dernière classe.', 'Contrôle la fréquence cumulée au milieu du graphique : deux classes sont échangées.'))],
       [{'x0': 10, 'h': 10, 'c1': 2, 'c2': 4, 'c3': 1}], delay=75)

# --- Objectif 13 : lire un pourcentage sur un polygone --------------------------------------------------------------
C5 = [var('c1', '1..2'), var('e2', '1..3'), var('e3', '1..3'), var('e4', '1..2'), var('c2', 'eval:c1+e2'), var('c3', 'eval:c2+e3'), var('c4', 'eval:c3+e4')]


def polygone(axe, cumuls):
    precedents = ['0'] + cumuls
    return figure('frequences-cumulees', axe + ' ; Fréquence cumulée', classes(['{{eval:10*(%s)}}' % (cumuls[0])] + ['{{eval:10*((%s)-(%s))}}' % (c, p) for p, c in zip(precedents[1:], cumuls[1:] + ['10'])]), 'Polygone des fréquences cumulées croissantes de cinq classes.')


POLY = polygone('Durée (min)', ['c1', 'c2', 'c3', 'c4'])
KK = [var('k', '2|3'), var('b', 'eval:x0+k*h'), var('F', 'eval:10*((3-k)*c2+(k-2)*c3)'), var('p', 'eval:10*((3-k)*e2+(k-2)*e3)'), var('u', 'eval:10*((3-k)*e3+(k-2)*e4)')]
H13 = 'Le polygone donne le pourcentage de valeurs situées avant chaque abscisse.'
COMPLEMENT = 'Tu as pris l\'autre côté : le polygone donne le pourcentage de valeurs plus petites, relis ce que l\'on demande.'
XP = [var('x0', '0|10|20'), var('h', '10|20')]
modele('O13a-moins-de', 'Lire un pourcentage sur un polygone des fréquences cumulées : cas 1', 'Moins d\'une valeur.', '2-480',
       [variation('Voici la durée des films proposés par un cinéma de courts métrages.\n\n' + POLY + '\n\n$?\\,\\%$ des films durent moins de ${{b}}~\\unit{min}$.', XP + C5 + KK,
                  [case('{{F}}', [err('{{eval:100-F}}', 'Complément', COMPLEMENT), err('{{p}}', 'Une seule classe', 'Tu as donné la fréquence d\'une seule classe : le polygone cumule déjà toutes celles qui précèdent.'), err('{{eval:F+u}}', 'Borne suivante', 'Tu as lu une borne trop loin sur l\'axe horizontal.')])],
                  ['Le point du polygone d\'abscisse ${{b}}$ a pour ordonnée ${{F}}\\,\\%$.'], H13, ['c4 <= 9'] + distinctes('F', '100-F', 'p', 'F+u'))],
       [{'x0': 0, 'h': 10, 'c1': 1, 'e2': 2, 'e3': 3, 'e4': 2, 'k': 2}], delay=45)
modele('O13b-au-moins', 'Lire un pourcentage sur un polygone des fréquences cumulées : cas 2', 'Au moins une valeur.', '2-480',
       [variation('Voici la durée d\'attente des patients d\'un cabinet médical.\n\n' + POLY + '\n\n$?\\,\\%$ des patients attendent au moins ${{b}}~\\unit{min}$.', XP + C5 + KK,
                  [case('{{eval:100-F}}', [err('{{F}}', 'Lecture directe', 'C\'est le pourcentage de ceux qui attendent moins longtemps : on cherche les autres.'), err('{{u}}', 'Une seule classe', 'Tu as donné la fréquence de la classe suivante seulement : compte aussi celles d\'après.'), err('{{eval:100-F-u}}', 'Borne suivante', 'Tu as lu une borne trop loin sur l\'axe horizontal.')])],
                  ['Le polygone donne ${{F}}\\,\\%$ de valeurs plus petites que ${{b}}$.', '$100-{{F}}={{eval:100-F}}$.'], H13 + ' Quel pourcentage reste-t-il ?', ['c4 <= 9'] + distinctes('F', '100-F', 'u', '100-F-u'))],
       [{'x0': 0, 'h': 10, 'c1': 1, 'e2': 1, 'e3': 3, 'e4': 2, 'k': 2}], delay=60)
modele('O13c-entre-deux-valeurs', 'Lire un pourcentage sur un polygone des fréquences cumulées : cas 3', 'Entre deux valeurs.', '2-480',
       [variation('Voici la durée des séances de travail des élèves d\'un internat.\n\n' + POLY + '\n\n$?\\,\\%$ des séances durent entre ${{g}}$ et ${{d}}~\\unit{min}$.', XP + C5 + [var('k', '1|2'), var('g', 'eval:x0+k*h'), var('d', 'eval:x0+(k+2)*h'), var('A', 'eval:10*((2-k)*c1+(k-1)*c2)'), var('B', 'eval:10*((2-k)*c3+(k-1)*c4)')],
                  [case('{{eval:B-A}}', [err('{{B}}', 'Seconde lecture seule', 'C\'est le pourcentage de toutes les séances plus courtes que la plus grande des deux durées : retire celles qui sont trop courtes.'), err('{{A}}', 'Première lecture seule', 'C\'est le pourcentage des séances plus courtes que la première durée.'), err('{{eval:A+B}}', 'Somme des lectures', 'Tu as additionné les deux lectures : les séances les plus courtes seraient comptées deux fois.')])],
                  ['On lit ${{A}}\\,\\%$ pour ${{g}}$ et ${{B}}\\,\\%$ pour ${{d}}$.', '${{B}}-{{A}}={{eval:B-A}}$.'], 'Fais deux lectures, une pour chaque durée, puis pense aux séances comprises entre les deux.', ['c4 <= 9'] + distinctes('B-A', 'A', 'B', 'A+B'))],
       [{'x0': 0, 'h': 10, 'c1': 1, 'e2': 2, 'e3': 3, 'e4': 2, 'k': 2}], delay=60)

# --- Objectif 14 : lire la médiane et les quartiles sur un polygone -------------------------------------------------
AXE = 'Tu as pris le milieu de l\'axe horizontal : la médiane se lit à partir de l\'axe vertical, à la moitié des valeurs.'
BORNE = 'Tu as pris une borne de classe : pars de l\'axe vertical, rejoins le polygone, puis descends.'
POURCENT = 'C\'est un pourcentage, lu sur l\'axe vertical : on cherche la valeur correspondante sur l\'axe horizontal.'
H14 = 'Pars de l\'axe vertical, à la bonne hauteur, rejoins le polygone, puis descends jusqu\'à l\'axe horizontal.'


def lecture(texte, cumuls, extra, juste, erreurs, etape, conditions=(), axe='Durée (min)'):
    return variation(texte[0] + '\n\n' + polygone(axe, cumuls) + '\n\n' + texte[1], [var('x0', '0|10|20|40'), var('h', '10|20')] + extra, [case('{{eval:%s}}' % juste, [err('{{eval:%s}}' % a, n, m) for a, n, m in erreurs])],
                     [etape + ' On lit ${{eval:%s}}$.' % juste], H14, list(conditions) + distinctes(juste, *[a for a, _, _ in erreurs]))


ACTE = 'La médiane se lit à l\'ordonnée $50\\,\\%$.'
W = var('w', '1|2')
modele('O14a-mediane', 'Lire la médiane ou un quartile sur un polygone : cas 1', 'La médiane.', '2-480',
       [lecture(('Voici la durée du trajet des élèves d\'un lycée.', 'La médiane des durées est de $?~\\unit{min}$.'), ['c1', '5', 'c3', '9'], [var('c1', '1..3'), var('c3', '7..8')], 'x0+2*h', [('x0+5*h/2', 'Milieu de l\'axe', AXE), ('x0+3*h', 'Autre borne', BORNE), ('50', 'Pourcentage', POURCENT)], ACTE),
        lecture(('Voici la durée des parties d\'un tournoi d\'échecs.', 'La médiane des durées est de $?~\\unit{min}$.'), ['5-w', '5+w', '8', '9'], [W], 'x0+3*h/2', [('x0+5*h/2', 'Milieu de l\'axe', AXE), ('x0+2*h', 'Borne de la classe', BORNE), ('50', 'Pourcentage', POURCENT)], ACTE),
        lecture(('Voici la masse des colis livrés par un camion.', 'La masse médiane est de $?~\\unit{kg}$.'), ['1', '2', '5-w', '5+w'], [W], 'x0+7*h/2', [('x0+5*h/2', 'Milieu de l\'axe', AXE), ('x0+4*h', 'Borne de la classe', BORNE), ('50', 'Pourcentage', POURCENT)], ACTE, axe='Masse (kg)')],
       [{'x0': 0, 'h': 10, 'c1': 2, 'c3': 8}, {'x0': 20, 'h': 10, 'w': 2}, {'x0': 20, 'h': 10, 'w': 1}], delay=60)
QU = [var('p', '1|2'), var('r', '6|7')]
CQ = ['p', '5-p', 'r', '15-r']
AUTRE = 'Tu as lu l\'autre quartile : le premier correspond à un quart des valeurs, le troisième à trois quarts.'
modele('O14b-quartile', 'Lire la médiane ou un quartile sur un polygone : cas 2', 'Un quartile.', '2-480',
       [lecture(('Voici la durée du trajet des salariés d\'une entreprise.', 'Le premier quartile des durées est $Q_1=?~\\unit{min}$.'), CQ, QU, 'x0+3*h/2', [('x0+7*h/2', 'Autre quartile', AUTRE), ('x0+2*h', 'Borne de la classe', BORNE), ('25', 'Pourcentage', POURCENT)], '$Q_1$ se lit à l\'ordonnée $25\\,\\%$.'),
        lecture(('Voici la durée des vidéos d\'une chaîne.', 'Le troisième quartile des durées est $Q_3=?~\\unit{min}$.'), CQ, QU, 'x0+7*h/2', [('x0+3*h/2', 'Autre quartile', AUTRE), ('x0+4*h', 'Borne de la classe', BORNE), ('75', 'Pourcentage', POURCENT)], '$Q_3$ se lit à l\'ordonnée $75\\,\\%$.')],
       [{'x0': 0, 'h': 20, 'p': 1, 'r': 6}, {'x0': 0, 'h': 20, 'p': 2, 'r': 7}], delay=60)
