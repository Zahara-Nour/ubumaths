"""Écrit les 9 modèles neufs du groupe « Quartiles et écart type » (objectifs 6 à 9), 2de.

« Au moins … valeurs supérieures ou égales » : le minimum sûr est n/4 + 1, pas n/4 ; O6b ne demande donc que « ou moins ».

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g2.py scripts/questions/2de-objectifs-statistiques-quartiles-ecart-type
"""
import sys

from commun import ECART_TYPE, G, INDICATEURS, QUARTILES, arrondi, case, choix, distinctes, err, groupe, liste, qcm, tableau, trois, var, variation

modele = groupe(sys.argv[1], ECART_TYPE, G)

# --- Objectif 6 : ce que signifie un quartile -----------------------------------------------------------------------
H6 = 'Les quartiles partagent la série rangée en quatre parts : un quart des valeurs, puis la moitié, puis trois quarts.'
CONTRE = 'Tu as échangé un quart et trois quarts : de quel côté du quartile se trouve la plus grande part ?'
EGALES = 'Un quartile ne compte pas les valeurs qui lui sont égales : il partage la série rangée en deux parts.'


def phrase(n, options, erreurs, etape):
    return qcm('Dans un lycée, on a relevé la durée du trajet de chaque élève. Le %s quartile est $Q_%d={{q}}~\\unit{min}$.\n\nQuelle phrase est forcément juste ?' % ('premier' if n == 1 else 'troisième', n), options, 0,
               {i + 1: e for i, e in enumerate(erreurs)}, [var('q', '12..18' if n == 1 else '25..45')], [etape], H6, melanger=True)


def part(p, sens):
    return f'Au moins ${p}\\,\\%$ des élèves mettent ${{{{q}}}}~\\unit{{min}}$ ou {sens}.'


MOY = ('Moyenne', 'Un quartile n\'est pas une moyenne : il dépend seulement de la place des valeurs.')
modele('O6a-phrase-juste', 'Dire ce que signifie un quartile : cas 1', 'Choisir la phrase juste, en situation.', '2-402',
       [phrase(1, [part(25, 'moins'), part(75, 'moins'), 'Exactement $25\\,\\%$ des élèves mettent ${{q}}~\\unit{min}$.', 'En moyenne, un élève met ${{q}}~\\unit{min}$.'],
               [('Parts échangées', CONTRE), ('Valeurs égales', EGALES), MOY], 'Au moins un quart des valeurs sont inférieures ou égales au premier quartile.'),
        phrase(3, [part(75, 'moins'), part(75, 'plus'), 'Exactement $75\\,\\%$ des élèves mettent ${{q}}~\\unit{min}$.', 'En moyenne, un élève met ${{q}}~\\unit{min}$.'],
               [('Mauvais côté', CONTRE), ('Valeurs égales', EGALES), MOY], 'Au moins trois quarts des valeurs sont inférieures ou égales au troisième quartile.'),
        phrase(3, [part(25, 'plus'), part(75, 'plus'), part(50, 'plus'), 'L\'élève le plus loin met ${{q}}~\\unit{min}$.'],
               [('Parts échangées', CONTRE), ('Médiane', 'La moitié, c\'est pour la médiane : ici, on donne un quartile.'), ('Maximum', 'Le troisième quartile n\'est pas la plus grande valeur : des élèves peuvent mettre plus longtemps.')],
               'Au moins trois quarts des valeurs sont inférieures ou égales au troisième quartile, et au moins un quart lui sont supérieures ou égales.'),
        phrase(1, [part(75, 'plus'), part(75, 'moins'), part(50, 'moins'), 'L\'élève le plus proche met ${{q}}~\\unit{min}$.'],
               [('Mauvais côté', CONTRE), ('Médiane', 'La moitié, c\'est pour la médiane : ici, on donne un quartile.'), ('Minimum', 'Le premier quartile n\'est pas la plus petite valeur : des élèves peuvent mettre moins longtemps.')],
               'Au moins un quart des valeurs sont inférieures ou égales au premier quartile, et au moins trois quarts lui sont supérieures ou égales.')],
       [{'q': 15}, {'q': 30}, {'q': 35}, {'q': 14}], noeud=QUARTILES, delay=45)

MOITIE = 'La moitié des valeurs, c\'est pour la médiane : un quartile correspond à un quart ou à trois quarts.'
AUTRE = 'Tu as pris l\'autre quartile : au premier correspond un quart des valeurs, au troisième trois quarts.'


def combien(texte, c, variables, conditions=()):
    """c quarts des N valeurs ; N = 4k + r, donc on arrondit au-dessus quand r n'est pas nul."""
    r = 'floor((%d*N+3)/4)' % c
    a = 'floor((%d*N+3)/4)' % (4 - c)
    return variation(texte, variables, [case('{{eval:%s}}' % r, [err('{{eval:%s}}' % a, 'Autre quartile', AUTRE), err('{{eval:floor((N+1)/2)}}', 'Médiane', MOITIE), err('{{eval:%d}}' % (25 * c), 'Pourcentage recopié', 'C\'est le pourcentage : calcule ce qu\'il représente dans la série.')])],
                     ['%s des valeurs sont inférieures ou égales à $Q_%d$.' % ('Au moins un quart' if c == 1 else 'Au moins trois quarts', c), '$\\dfrac{%d}{4}\\times{{N}}={{eval:%d*N/4;d}}${{if:mod(N,4)==0|.| : il faut au moins ${{eval:%s}}$ valeurs.}}' % (c, c, r)], H6,
                     list(conditions) + distinctes(r, a, 'floor((N+1)/2)', str(25 * c)))


modele('O6b-combien-de-valeurs', 'Dire ce que signifie un quartile : cas 2', 'Donner le nombre minimal de valeurs concernées.', '2-402',
       [combien('Une association compte ${{N}}$ membres. Le premier quartile de leurs âges est $Q_1={{q}}$ ans.\n\nAu moins $?$ membres ont ${{q}}$ ans ou moins.', 1, [var('k', '8..60'), var('N', 'eval:4*k'), var('q', '18..29')]),
        combien('Une association compte ${{N}}$ membres. Le troisième quartile de leurs âges est $Q_3={{q}}$ ans.\n\nAu moins $?$ membres ont ${{q}}$ ans ou moins.', 3, [var('k', '8..60'), var('N', 'eval:4*k'), var('q', '45..63')]),
        combien('On a pesé ${{N}}$ colis. Le premier quartile des masses est $Q_1={{q}}~\\unit{kg}$.\n\nAu moins $?$ colis pèsent ${{q}}~\\unit{kg}$ ou moins.', 1, [var('k', '5..30'), var('r', '1|2|3'), var('N', 'eval:4*k+r'), var('q', '3..9')])],
       [{'k': 20, 'q': 24}, {'k': 20, 'q': 52}, {'k': 11, 'r': 2, 'q': 5}], noeud=QUARTILES, delay=60)

# --- Objectif 7 : écart interquartile -------------------------------------------------------------------------------
H7 = 'L\'écart interquartile mesure l\'étalement de la moitié centrale de la série : entre quelles valeurs se trouve-t-elle ?'
ETENDUE = 'C\'est l\'étendue, du minimum au maximum : l\'écart interquartile va d\'un quartile à l\'autre.'
SOMME = 'Tu as additionné les deux quartiles : on demande leur différence.'
INDIC = [var('lo', '2..12'), var('a', '3..9'), var('b', '2..9'), var('c', '2..9'), var('g', '3..12'), var('qa', 'eval:lo+a'), var('me', 'eval:qa+b'), var('qc', 'eval:me+c'), var('hi', 'eval:qc+g')]


def cinq(texte):
    return variation(texte, INDIC, [case('{{eval:qc-qa}}', [err('{{eval:hi-lo}}', 'Étendue', ETENDUE), err('{{eval:qc-me}}', 'Q3 − médiane', 'Tu es parti de la médiane : pars du premier quartile.'), err('{{eval:qa+qc}}', 'Somme', SOMME)])],
                     ['L\'écart interquartile est $Q_3-Q_1$.', '${{qc}}-{{qa}}={{eval:qc-qa}}$.'], H7, distinctes('qc-qa', 'hi-lo', 'qc-me', 'qa+qc'))


modele('O7a-indicateurs-donnes', 'Calculer un écart interquartile : cas 1', 'Minimum, quartiles, médiane et maximum donnés.', '2-483',
       [cinq('Voici un résumé du nombre de buts marqués par les joueurs d\'un club.\n\n' + tableau(['Indicateur', 'Buts'], [['Minimum', '${{lo}}$'], ['Premier quartile', '${{qa}}$'], ['Médiane', '${{me}}$'], ['Troisième quartile', '${{qc}}$'], ['Maximum', '${{hi}}$']]) + '\n\nL\'écart interquartile est $?$.'),
        cinq('Les temps d\'attente à un guichet vont de ${{lo}}$ à ${{hi}}~\\unit{min}$. La médiane est ${{me}}~\\unit{min}$, et les quartiles sont $Q_1={{qa}}~\\unit{min}$ et $Q_3={{qc}}~\\unit{min}$.\n\nL\'écart interquartile est de $?~\\unit{min}$.')],
       [{'lo': 3, 'a': 5, 'b': 4, 'c': 6, 'g': 7}] * 2, noeud=INDICATEURS, delay=45)

N5 = [var(f'n{i}', '2..9') for i in range(1, 6)]
CUM = [var('c1', 'eval:n1')] + [var(f'c{i}', f'eval:c{i - 1}+n{i}') for i in range(2, 6)]
IDX = lambda r: '+'.join(f'min(max({r}-c{i},0),1)' for i in range(1, 5))  # noqa: E731


def effectifs(contexte, entete, phrase_, unite, depart, pas):
    lignes = [['$' + ('{{x0}}' if i == 0 else '{{eval:x0+%d*s}}' % i) + '$', '${{n%d}}$' % (i + 1)] for i in range(5)]
    return variation(f'{contexte}\n\n{tableau(entete, lignes)}\n\n{phrase_}', [var('x0', depart), var('s', pas)] + N5 + CUM + [var('ra', 'eval:floor((c5+3)/4)'), var('rc', 'eval:floor((3*c5+3)/4)'), var('ia', 'eval:' + IDX('ra')), var('ic', 'eval:' + IDX('rc')), var('qa', 'eval:x0+ia*s'), var('qc', 'eval:x0+ic*s')],
                     [case('{{eval:qc-qa}}', [err('{{eval:4*s}}', 'Étendue', ETENDUE), err('{{eval:rc-ra}}', 'Différence des rangs', 'Tu as soustrait les rangs des quartiles : lis les valeurs qui sont à ces rangs, puis soustrais-les.'), err('{{eval:qa+qc}}', 'Somme', SOMME)])],
                     ['L\'effectif total est ${{c5}}$. Effectifs cumulés : ${{c1}}$ ; ${{c2}}$ ; ${{c3}}$ ; ${{c4}}$ ; ${{c5}}$.', '$\\dfrac{ {{c5}} }{4}={{eval:c5/4;d}}$ : $Q_1$ est la valeur de rang ${{ra}}$, donc $Q_1={{qa}}$.', '$\\dfrac{3\\times{{c5}} }{4}={{eval:3*c5/4;d}}$ : $Q_3$ est la valeur de rang ${{rc}}$, donc $Q_3={{qc}}$.', 'Écart interquartile : ${{qc}}-{{qa}}={{eval:qc-qa}}$.'],
                     'Calcule les effectifs cumulés, puis cherche les valeurs qui sont au quart et aux trois quarts de la série rangée.', ['qc - qa > 0'] + distinctes('qc-qa', '4*s', 'rc-ra', 'qa+qc'))


modele('O7b-tableau-d-effectifs', 'Calculer un écart interquartile : cas 2', 'La série est donnée par un tableau d\'effectifs.', '2-483',
       [effectifs('Voici les notes obtenues à un devoir.', ['Note', 'Effectif'], 'L\'écart interquartile des notes est $?$.', '', '6..9', '1|2'),
        effectifs('Voici les durées, en minutes, des films d\'un festival.', ['Durée (min)', 'Effectif'], 'L\'écart interquartile des durées est de $?~\\unit{min}$.', 'min', '80|85|90', '5|10')],
       [{'x0': 8, 's': 2, 'n1': 3, 'n2': 5, 'n3': 7, 'n4': 6, 'n5': 4}, {'x0': 80, 's': 10, 'n1': 4, 'n2': 6, 'n3': 5, 'n4': 7, 'n5': 3}], noeud=INDICATEURS, delay=150)

# --- Objectif 8 : écart type ----------------------------------------------------------------------------------------
H8 = 'Commence par la moyenne. Puis pour chaque valeur : son écart à la moyenne, et le carré de cet écart.'
VARIANCE = 'C\'est la moyenne des carrés des écarts : il reste à prendre sa racine carrée.'
SANS_CARRE = 'Tu as fait la moyenne des écarts sans les élever au carré.'


def signe(d):
    return '{{m}}' if d == 0 else '{{eval:m%+d*k}}' % d


def carres(ds):
    return '+'.join('{{eval:%d*k^2}}' % (d * d) for d in ds)


def petite(ds, sigma):
    """Série m + d·k (d dans `ds`, de somme nulle), d'écart type sigma·k."""
    n = len(ds)
    absolus = sum(map(abs, ds))
    return variation('$$' + '\\ ;\\ '.join(signe(d) for d in ds) + '$$\n\nL\'écart type de cette série est $\\sigma=?$.', [var('k', '1..3'), var('m', '22..40')],
                     [case('{{eval:%d*k}}' % sigma, [err('{{eval:%d*k^2}}' % sigma ** 2, 'Racine carrée oubliée', VARIANCE), err('{{eval:%d*k/%d;d}}' % (absolus, n) if n in (4, 5) else '{{eval:%d*k/%d}}' % (absolus, n), 'Écarts sans carrés', SANS_CARRE), err('{{eval:%d*k}}' % (max(ds) - min(ds)), 'Étendue', 'C\'est l\'étendue, la différence entre la plus grande et la plus petite valeur.')])],
                     ['Moyenne : ${{m}}$.', 'Carrés des écarts à la moyenne : ' + ' ; '.join('${{eval:%d*k^2}}$' % (d * d) for d in ds) + '.', f'Leur moyenne : $\\dfrac{{ {{{{eval:{n * sigma ** 2}*k^2}}}} }}{{{n}}}={{{{eval:{sigma ** 2}*k^2}}}}$.', '$\\sigma=\\sqrt{ {{eval:%d*k^2}} }={{eval:%d*k}}$.' % (sigma ** 2, sigma)],
                     H8, distinctes('%d*k' % sigma, '%d*k^2' % sigma ** 2, '%d*k/%d' % (absolus, n), '%d*k' % (max(ds) - min(ds))))


modele('O8a-petite-serie', 'Calculer l\'écart type d\'une série : cas 1', 'Une petite série écrite, moyenne non donnée.', '2-370',
       [petite([7, -1, -7, 1], 5), petite([1, -3, 3, 0, -1], 2), petite([2, -6, 3, 0, -1, 2], 3)],
       [{'k': 2, 'm': 25}, {'k': 3, 'm': 30}, {'k': 2, 'm': 24}], level=2, delay=150)


def avec_effectifs(contexte, entete, phrase_, depart, pas):
    lignes = [['$' + ('{{x0}}' if i == 0 else '{{eval:x0+%d*s}}' % i) + '$', '${{n%d}}$' % (i + 1)] for i in range(4)]
    r = 'round(10*s*sqrt(T)/N)/10'
    return variation(f'{contexte}\n\n{tableau(entete, lignes)}\n\n{phrase_}', [var('x0', depart), var('s', pas)] + [var(f'n{i}', '2..15') for i in range(1, 5)]
                     + [var('N', 'eval:n1+n2+n3+n4'), var('S', 'eval:n2+2*n3+3*n4'), var('T', 'eval:N*(n2+4*n3+9*n4)-S^2')],
                     [arrondi('{{eval:%s;d}}' % r, 1, [err('{{eval:round(10*s^2*T/N^2)/10;d}}', 'Racine carrée oubliée', VARIANCE), err('{{eval:round(10*(x0+s*S/N))/10;d}}', 'Moyenne', 'C\'est la moyenne : l\'écart type mesure l\'étalement des valeurs autour d\'elle.'), err('{{eval:round(10*s*sqrt(5)/2)/10;d}}', 'Effectifs oubliés', 'Tu as oublié les effectifs : chaque valeur compte autant de fois que son effectif.')])],
                     ['Avec la calculatrice : on entre les valeurs, puis leurs effectifs. L\'effectif total est ${{N}}$ et la moyenne environ ${{eval:round(100*(x0+s*S/N))/100;d}}$.', 'Elle donne $\\sigma\\approx{{eval:round(1000*s*sqrt(T)/N)/1000;d}}$, soit ${{eval:%s;d}}$ au dixième.' % r],
                     'Entre les valeurs et les effectifs dans deux listes de ta calculatrice. L\'écart type y est noté avec la lettre sigma.', ['abs(10*s*sqrt(T)/N-floor(10*s*sqrt(T)/N)-0.5) > 0.06', 'abs(sqrt(T)/N-1) > 0.05'] + distinctes(r, 'round(10*s^2*T/N^2)/10', 'round(10*(x0+s*S/N))/10', 'round(10*s*sqrt(5)/2)/10'))


modele('O8b-tableau-d-effectifs', 'Calculer l\'écart type d\'une série : cas 2', 'Un tableau d\'effectifs, avec la calculatrice.', '2-370',
       [avec_effectifs('Voici le nombre de livres lus cet été par des lycéens.', ['Livres lus', 'Effectif'], 'L\'écart type de cette série est $\\sigma\\approx?$ (arrondis au dixième).', '4..7', '1|2'),
        avec_effectifs('On a relevé la pointure des adhérents d\'un club.', ['Pointure', 'Effectif'], 'L\'écart type des pointures est $\\sigma\\approx?$ (arrondis au dixième).', '36..40', '1')],
       [{'x0': 5, 's': 2, 'n1': 4, 'n2': 9, 'n3': 7, 'n4': 3}, {'x0': 38, 's': 1, 'n1': 12, 'n2': 5, 'n3': 4, 'n4': 10}], delay=150)

UN = lambda quoi: [err('{{eval:%s}}' % quoi[0], quoi[1], quoi[2])]  # noqa: E731
modele('O8c-pas-a-pas', 'Calculer l\'écart type d\'une série : pas à pas', 'Moyenne, carrés des écarts, leur moyenne, puis racine carrée. Seulement pour s\'entraîner.', '2-370',
       [variation('$$' + '\\ ;\\ '.join(signe(d) for d in ds) + '$$\n\nLa moyenne de cette série est $\\overline{x}=?$.\n\nLe carré de l\'écart de la première valeur à la moyenne est $?$.\n\nLa somme des carrés des écarts des $%d$ valeurs est $?$.\n\nLa moyenne de ces carrés est $?$.\n\nL\'écart type est $\\sigma=?$.' % len(ds), [var('k', '1..3'), var('m', '22..40')],
                  [case('{{m}}', UN(('%d*m' % len(ds), 'Somme', 'C\'est la somme des valeurs : divise-la par leur nombre.'))),
                   case('{{eval:%d*k^2}}' % ds[0] ** 2, UN(('%d*k' % abs(ds[0]), 'Carré oublié', 'C\'est l\'écart : on demande son carré.'))),
                   case('{{eval:%d*k^2}}' % (len(ds) * sg ** 2), UN(('%d*k' % sum(map(abs, ds)), 'Écarts sans carrés', 'Tu as additionné les écarts : élève d\'abord chacun au carré.'))),
                   case('{{eval:%d*k^2}}' % sg ** 2, UN(('%d*k^2' % (len(ds) * sg ** 2), 'Division oubliée', 'C\'est la somme des carrés : divise-la par le nombre de valeurs.'))),
                   case('{{eval:%d*k}}' % sg, UN(('%d*k^2' % sg ** 2, 'Racine carrée oubliée', VARIANCE)))],
                  ['Moyenne : ${{m}}$.', 'Carrés des écarts : ' + ' ; '.join('${{eval:%d*k^2}}$' % (d * d) for d in ds) + '. Leur somme est ${{eval:%d*k^2}}$.' % (len(ds) * sg ** 2),
                   'Moyenne des carrés : $\\dfrac{ {{eval:%d*k^2}} }{%d}={{eval:%d*k^2}}$.' % (len(ds) * sg ** 2, len(ds), sg ** 2), '$\\sigma=\\sqrt{ {{eval:%d*k^2}} }={{eval:%d*k}}$.' % (sg ** 2, sg)],
                  'Un écart est la différence entre une valeur et la moyenne. Son carré n\'est jamais négatif.') for ds, sg in (([-7, 1, 7, -1], 5), ([3, -1, 0, 1, -3], 2))],
       [{'k': 2, 'm': 25}, {'k': 3, 'm': 30}], delay=180)

# --- Objectif 9 : le plus grand écart type --------------------------------------------------------------------------
H9 = 'L\'écart type ne dépend pas de la taille des valeurs, mais de leur éloignement de la moyenne.'
AB = choix(['la série A', 'la série B', 'aucune : elles ont le même écart type'], melanger=False)
AUTOUR = 'Regarde l\'éloignement des valeurs par rapport à la moyenne de leur série, pas leur taille.'
modele('O9a-deux-series-ecrites', 'Trouver la série qui a le plus grand écart type : cas 1', 'Deux séries écrites.', '2-370',
       [variation('Série A : ${{eval:m-a}}\\ ;\\ {{eval:m-c}}\\ ;\\ {{m}}\\ ;\\ {{eval:m+c}}\\ ;\\ {{eval:m+a}}$\n\nSérie B : ${{eval:p-b}}\\ ;\\ {{eval:p-f}}\\ ;\\ {{p}}\\ ;\\ {{eval:p+f}}\\ ;\\ {{eval:p+b}}$\n\nQuelle série a le plus grand écart type ?\n\n' + AB,
                  [var('t', '0|1|2'), var('c', '3..4'), var('z', '4..5'), var('a', 'eval:c+z'), var('k', '1..2'), var('h', 'eval:min(t,1)+min(2-t,1)-1'), var('w', 'eval:max(1-t,0)'), var('f', 'eval:c+(h-w)*k'), var('b', 'eval:a+(h-w)*k'), var('m', '12..20'), var('u', '15..40'), var('p', 'eval:m+u')],
                  [trois('t', AUTOUR)], ['Moyennes : ${{m}}$ pour A, ${{p}}$ pour B.', 'Écarts à la moyenne : jusqu\'à ${{a}}$ pour A, jusqu\'à ${{b}}$ pour B.', '{{if:t==0|Les valeurs de A sont plus éloignées de leur moyenne : A a le plus grand écart type.|{{if:t==1|Les valeurs de B sont plus éloignées de leur moyenne : B a le plus grand écart type.|Chaque valeur de B est celle de A augmentée de ${{u}}$ : les écarts à la moyenne sont les mêmes, l\'écart type aussi.}}}}'], H9),
        variation('Série A : ${{eval:m-a}}\\ ;\\ {{eval:m-t*c-(1-t)*a}}\\ ;\\ {{eval:m+t*c+(1-t)*a}}\\ ;\\ {{eval:m+a}}$\n\nSérie B : ${{eval:m-a}}\\ ;\\ {{eval:m-(1-t)*c-t*a}}\\ ;\\ {{eval:m+(1-t)*c+t*a}}\\ ;\\ {{eval:m+a}}$\n\nQuelle série a le plus grand écart type ?\n\n' + AB, [var('t', '0|1'), var('m', '20..40'), var('a', '6..12'), var('c', '1..3')],
                  [trois('t', 'Les deux séries ont la même étendue : compare aussi les valeurs du milieu à la moyenne.')], ['Les deux séries ont la même moyenne, ${{m}}$, et la même étendue.', 'Au milieu, les valeurs de {{if:t==0|A|B}} sont à ${{a}}$ de la moyenne, celles de {{if:t==0|B|A}} à ${{c}}$ seulement : {{if:t==0|A|B}} a le plus grand écart type.'], H9)],
       [[{'t': i, 'c': 3, 'z': 4, 'k': 2, 'm': 15, 'u': 20} for i in (0, 1, 2)], {'t': 1, 'm': 30, 'a': 8, 'c': 2}], delay=60)


def barres(nom, effectifs_, depart='x0'):
    return '```barres\ntitre: ' + nom + '\naxes: Note ; Effectif\n' + '\n'.join('{{eval:%s+%d}} = %s' % (depart, i, e) for i, e in enumerate(effectifs_)) + '\ndescription: Diagramme en barres des effectifs de chaque note, ' + nom.lower().replace('groupe a', 'groupe A').replace('groupe b', 'groupe B') + '.\n```'


GR = choix(['le groupe A', 'le groupe B', 'aucun : ils ont le même écart type'], melanger=False)
P = lambda i, w: '{{eval:%s*p%d+%s*q%d}}' % (w, i, '(1-%s)' % w, i)  # noqa: E731
modele('O9b-deux-diagrammes', 'Trouver la série qui a le plus grand écart type : cas 2', 'Deux diagrammes en barres.', '2-370',
       [variation('Voici les notes de deux groupes au même devoir.\n\n' + barres('Groupe A', [P(i, 't') for i in (1, 2, 3, 2, 1)]) + '\n\n' + barres('Groupe B', [P(i, '(1-t)') for i in (1, 2, 3, 2, 1)]) + '\n\nQuel groupe a le plus grand écart type ?\n\n' + GR,
                  [var('t', '0|1'), var('x0', '8..12'), var('p1', '1'), var('p2', '2..3'), var('p3', '7..9'), var('q1', '5..6'), var('q2', '2..3'), var('q3', 'eval:2*p1+2*p2+p3-2*q1-2*q2')],
                  [trois('t', 'La hauteur des barres ne suffit pas : regarde si les notes sont regroupées au milieu ou réparties sur les bords.')],
                  ['Les deux groupes ont la même moyenne, ${{eval:x0+2}}$.', 'Dans le groupe {{if:t==0|A|B}}, beaucoup de notes sont loin de la moyenne. Dans l\'autre, elles sont regroupées autour d\'elle.', 'Le groupe {{if:t==0|A|B}} a le plus grand écart type.'], H9, ['q3 >= 0', 'q3 <= q1']),
        variation('Voici les notes de deux groupes au même devoir.\n\n' + barres('Groupe A', ['{{n%d}}' % i for i in (1, 2, 3, 4)]) + '\n\n' + barres('Groupe B', ['{{n%d}}' % i for i in (1, 2, 3, 4)], 'x0+u') + '\n\nQuel groupe a le plus grand écart type ?\n\n' + GR,
                  [var('t', '2'), var('x0', '7..10'), var('u', '3..5')] + [var(f'n{i}', '2..8') for i in (1, 2, 3, 4)],
                  [trois('t', 'Les deux diagrammes ont la même forme : que deviennent les écarts à la moyenne quand toutes les notes augmentent du même nombre ?')],
                  ['Le groupe B a les mêmes effectifs que le groupe A, avec des notes plus hautes de ${{u}}$ points.', 'Les écarts à la moyenne sont les mêmes : les deux écarts types sont égaux.'], H9)],
       [{'t': 1, 'x0': 9, 'p1': 1, 'p2': 3, 'p3': 9, 'q1': 5, 'q2': 2}, {'t': 2, 'x0': 8, 'u': 4, 'n1': 3, 'n2': 6, 'n3': 5, 'n4': 2}], delay=60)
