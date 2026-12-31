"""Écrit les 12 modèles neufs du groupe « Effectifs cumulés, médiane et quartiles » (objectifs 1 à 5), 3e.

Usage : python3 docs/wip/questions/objectifs-3e-statistiques/g1.py scripts/questions/3e-objectifs-statistiques-mediane-quartiles
"""
import sys

from commun import CUMULES, G, MEDIANE, QUARTILES, barres, case, cumuls, distinctes, effectifs, err, ev, groupe, liste_cumuls, m, qcm, rang, val, var, variation

modele = groupe(sys.argv[1], QUARTILES, G)


def ns(n, bornes='2..9'):
    return [var(f'n{i}', bornes) for i in range(1, n + 1)]


# --- Objectif 1 : effectifs cumulés croissants ----------------------------------------------------------------------
H1 = 'L\'effectif cumulé d\'une valeur compte cette valeur et toutes celles qui sont plus petites.'
SEUL = 'C\'est l\'effectif de cette valeur seule : ajoute-lui les effectifs des valeurs plus petites.'
AVANT = 'Tu t\'es arrêté une valeur trop tôt : l\'effectif cumulé compte aussi cette valeur.'
DECROIT = 'Tu as compté cette valeur et les plus grandes : compte cette valeur et les plus petites.'


def cumul(i, n):
    """Case de l'effectif cumulé de la i-ième valeur sur n (i ≥ 2) ; le dernier n'a pas d'erreur « plus grandes » distincte."""
    e = [err('{{n%d}}' % i, 'Effectif seul', SEUL), err('{{c%d}}' % (i - 1), 'Cumul arrêté trop tôt', AVANT)]
    if i < n:
        e.append(err(ev('c%d-c%d' % (n, i - 1)), 'Cumul des plus grandes', DECROIT))
    return case('{{c%d}}' % i, e)


def sans_doublon(i, n):
    return distinctes(*(['c%d' % i, 'n%d' % i, 'c%d' % (i - 1)] + (['c%d-c%d' % (n, i - 1)] if i < n else [])))


def a_completer(texte, entete, x0, n=5):
    return variation(f'{texte}\n\nComplète la colonne des effectifs cumulés croissants.\n\n' + effectifs(entete, n, [('Effectif cumulé', ['${{n1}}$'] + ['$?$'] * (n - 1))]),
                     [var('x0', x0), var('s', '1|1')] + ns(n) + cumuls(n), [cumul(i, n) for i in range(2, n + 1)],
                     ['On ajoute les effectifs un par un, de haut en bas.'] + ['${{c%d}}+{{n%d}}={{c%d}}$' % (i - 1, i, i) for i in range(2, n + 1)]
                     + ['Le dernier effectif cumulé, ${{c%d}}$, est l\'effectif total.' % n], H1, [c for i in range(2, n + 1) for c in sans_doublon(i, n)])


J5 = {'n1': 5, 'n2': 8, 'n3': 6, 'n4': 3, 'n5': 2}
modele('O1a-tableau', 'Calculer des effectifs cumulés croissants : cas 1', 'Compléter la colonne des effectifs cumulés d\'un tableau.', '3-028',
       [a_completer('On a demandé à des élèves de 3e combien de livres ils ont lus cet été.', 'Livres lus', '0|1'),
        a_completer('Voici les pointures des adhérents d\'un club de basket.', 'Pointure', '36..41')],
       [{'x0': 0, 's': 1, **J5}, {'x0': 38, 's': 1, **J5}], noeud=CUMULES, delay=90)


def sur_barres(texte, titre, axes, phrase, i, x0, n=5):
    return variation(f'{texte}\n\n{barres(titre, axes, n)}\n\n{phrase % m(val(i - 1))}', [var('x0', x0), var('s', '1|1')] + ns(n) + cumuls(n), [cumul(i, n)],
                     ['L\'effectif cumulé croissant compte cette valeur et les valeurs plus petites.', '$' + '+'.join('{{n%d}}' % k for k in range(1, i + 1)) + '={{c%d}}$' % i], H1, sans_doublon(i, n))


modele('O1b-diagramme', 'Calculer des effectifs cumulés croissants : cas 2', 'Depuis un diagramme en barres.', '3-028',
       [sur_barres('Le diagramme donne le nombre de buts marqués à chaque match d\'un tournoi.', 'Buts par match', 'Nombre de buts ; Nombre de matchs', 'L\'effectif cumulé croissant de la valeur %s est $?$.', 3, '0|1'),
        sur_barres('Le diagramme donne l\'âge des élèves d\'un club de théâtre.', 'Âge des élèves', 'Âge (ans) ; Nombre d\'élèves', 'L\'effectif cumulé croissant de la valeur %s est $?$.', 4, '10..12'),
        sur_barres('Le diagramme donne le nombre de frères et sœurs des élèves d\'une classe.', 'Frères et sœurs', 'Nombre de frères et sœurs ; Nombre d\'élèves', 'L\'effectif cumulé croissant de la valeur %s est $?$.', 2, '0|0')],
       [{'x0': 0, 's': 1, **J5}, {'x0': 11, 's': 1, **J5}, {'x0': 0, 's': 1, **J5}], noeud=CUMULES)

# --- Objectif 2 : combien de valeurs plus petites ou plus grandes ---------------------------------------------------
COLONNE = [('Effectif cumulé', ['${{c%d}}$' % i for i in range(1, 6)])]


def combien(texte, entete, x0, phrase, i, sens):
    """`i` : rang (dès 1) de la valeur k. sens : 'ou moins', 'moins', 'ou plus', 'plus'."""
    juste = {'ou moins': f'c{i}', 'moins': f'c{i - 1}', 'ou plus': f'c5-c{i - 1}', 'plus': f'c5-c{i}'}
    k = m(val(i - 1))
    avant = m(val(i - 2))
    borne = 'n%d' % i
    if sens in ('ou moins', 'moins'):
        autre = 'moins' if sens == 'ou moins' else 'ou moins'
        cote = 'ou plus' if sens == 'ou moins' else 'plus'
        etapes = [f'On compte {k} et les valeurs plus petites : c\'est l\'effectif cumulé de {k}, donc {m(juste[sens])}.' if sens == 'ou moins'
                  else f'La valeur {k} n\'est pas comptée : on s\'arrête à {avant}. L\'effectif cumulé de {avant} est {m(juste[sens])}.']
        hint = 'Quelles lignes du tableau faut-il compter ? L\'effectif cumulé d\'une valeur compte cette valeur et les plus petites.'
    else:
        autre = 'plus' if sens == 'ou plus' else 'ou plus'
        cote = 'moins' if sens == 'ou plus' else 'ou moins'
        retires = juste[cote]
        etapes = [f'Effectif total : ${{{{c5}}}}$. ' + (f'Il faut retirer les valeurs plus petites que {k} : il y en a {m(retires)}.' if sens == 'ou plus' else f'Il faut retirer {k} et les valeurs plus petites : il y en a {m(retires)}.'),
                  '${{c5}}-%s=%s$' % (ev(retires), ev(juste[sens]))]
        hint = 'Le dernier effectif cumulé est l\'effectif total. Quelles valeurs faut-il en retirer ?'
    compte = sens in ('ou moins', 'ou plus')
    limite = 'La valeur limite est comprise : il faut la compter.' if compte else 'La valeur limite n\'est pas comprise : il ne faut pas la compter.'
    erreurs = [err(ev(juste[autre]), 'Valeur limite oubliée' if compte else 'Valeur limite comptée', limite),
               err(ev(juste[cote]), 'Mauvais côté', 'Tu as compté de l\'autre côté : relis si l\'on cherche les plus petites valeurs ou les plus grandes.'),
               err('{{%s}}' % borne, 'Une seule ligne', 'C\'est l\'effectif d\'une seule valeur : il y en a d\'autres à compter.')]
    return variation(f'{texte}\n\n{effectifs(entete, 5, COLONNE)}\n\n{phrase % k}', [var('x0', x0), var('s', '1|1')] + ns(5) + cumuls(5), [case(ev(juste[sens]), erreurs)], etapes, hint,
                     distinctes(juste[sens], juste[autre], juste[cote], borne))


LIVRES = ('On a demandé à des élèves combien de livres ils ont lus cet été.', 'Livres lus', '0|1')
NOTES = ('Voici les notes d\'une classe à un contrôle noté sur $20$.', 'Note', '9..14')
FILMS = ('On a demandé à des élèves combien de films ils ont vus ce mois-ci.', 'Films vus', '1|2')
AGES = ('Voici les âges des participants à un tournoi d\'échecs.', 'Âge (ans)', '11..14')
modele('O2a-plus-petites', 'Dire combien de valeurs sont plus petites ou plus grandes : cas 1', '« k ou moins » et « moins de k ».', '3-028',
       [combien(*LIVRES, 'Il y a $?$ élèves qui ont lu %s livres ou moins.', 3, 'ou moins'),
        combien(*NOTES, 'Il y a $?$ élèves qui ont moins de %s.', 4, 'moins'),
        combien(*FILMS, 'Il y a $?$ élèves qui ont vu au plus %s films.', 4, 'ou moins'),
        combien(*AGES, 'Il y a $?$ participants qui ont moins de %s ans.', 3, 'moins')],
       [{'x0': 1, 's': 1, **J5}, {'x0': 10, 's': 1, **J5}, {'x0': 1, 's': 1, **J5}, {'x0': 12, 's': 1, 'n1': 5, 'n2': 8, 'n3': 6, 'n4': 3, 'n5': 4}], noeud=CUMULES)
modele('O2b-plus-grandes', 'Dire combien de valeurs sont plus petites ou plus grandes : cas 2', '« k ou plus » et « plus de k ».', '3-028',
       [combien(*NOTES, 'Il y a $?$ élèves qui ont %s ou plus.', 3, 'ou plus'),
        combien(*LIVRES, 'Il y a $?$ élèves qui ont lu plus de %s livres.', 3, 'plus'),
        combien(*FILMS, 'Il y a $?$ élèves qui ont vu au moins %s films.', 4, 'ou plus'),
        combien(*AGES, 'Il y a $?$ participants qui ont plus de %s ans.', 2, 'plus')],
       [{'x0': 10, 's': 1, **J5}, {'x0': 1, 's': 1, **J5}, {'x0': 1, 's': 1, **J5}, {'x0': 12, 's': 1, **J5}], noeud=CUMULES)

# --- Objectif 3 : médiane -------------------------------------------------------------------------------------------
H3 = 'Calcule l\'effectif total, puis cherche la valeur qui est au milieu de la série rangée. Les effectifs cumulés aident à la trouver.'
MILIEU = 'C\'est la valeur du milieu du tableau : il faut tenir compte des effectifs.'
MODE = 'C\'est la valeur qui a le plus grand effectif : la médiane partage la série rangée en deux moitiés.'
RANG = 'C\'est le rang de la médiane dans la série rangée : donne la valeur qui est à ce rang.'
MX = var('mx', 'eval:max(max(max(max(n1,n2),n3),n4),n5)')
IMODE = var('im', 'eval:' + '+'.join('%d*(1-min(mx-n%d,1))' % (i - 1, i) for i in range(2, 6)))
UNIQUE = '+'.join('(1-min(mx-n%d,1))' % i for i in range(1, 6)) + ' == 1'


def mediane(texte, donnees, phrase, x0, parite, s='1|1', diagramme=False):
    """Effectif total impair (parite 1) ou pair avec deux valeurs centrales égales (parite 0). n5 fixe la parité."""
    # n3 petit : la valeur du milieu du tableau n'est alors presque jamais la médiane
    v = [var('x0', x0), var('s', s), var('n1', '2..10'), var('n2', '2..10'), var('n3', '2..4'), var('n4', '2..10')] + [var('h', '1..4'), var('n5', 'eval:2*h+mod(n1+n2+n3+n4+%d,2)' % parite)] + cumuls(5)
    v += [var('ra', 'eval:floor((c5+1)/2)'), var('ia', 'eval:' + rang('ra', 5)), var('ib', 'eval:' + rang('(ra+1)', 5)), var('me', 'eval:x0+ia*s'), MX, IMODE]
    milieu = MILIEU.replace('du tableau', 'du diagramme') if diagramme else MILIEU
    e1 = ('L\'effectif total est ${{c5}}$, un nombre impair. Comme $\\dfrac{ {{c5}}+1 }{2}={{ra}}$, la médiane est la valeur de rang ${{ra}}$.' if parite
          else 'L\'effectif total est ${{c5}}$, un nombre pair : la médiane est au milieu des valeurs de rangs ${{ra}}$ et ${{eval:ra+1}}$.')
    e3 = 'La valeur de rang ${{ra}}$ est ${{me}}$, c\'est la médiane.' if parite else 'Ces deux valeurs sont égales à ${{me}}$, c\'est la médiane.'
    return variation(f'{texte}\n\n{donnees}\n\n{phrase}', v,
                     [case('{{me}}', [err(ev(val(2)), 'Valeur du milieu', milieu), err(ev('x0+im*s'), 'Plus grand effectif', MODE), err('{{ra}}', 'Rang', RANG)])],
                     [e1, f'Effectifs cumulés : {liste_cumuls(5)}.', e3], H3,
                     [UNIQUE] + ([] if parite else ['ia == ib']) + distinctes('me', val(2), 'x0+im*s', 'ra'))


def entre_deux(texte, entete, phrase, x0, i, s):
    """La moitié exacte de l'effectif total est atteinte après la i-ième valeur : médiane entre deux valeurs différentes."""
    # La première (i = 2) ou la dernière (i = 3) valeur reçoit ce qui équilibre les deux côtés
    if i == 2:
        v = [var('n2', '1..9'), var('n3', '2..7'), var('n4', '2..6'), var('n5', '1..4'), var('n1', 'eval:n3+n4+n5-n2')]
        positif = 'n1 >= 1'
    else:
        v = [var('n1', '1..4'), var('n2', '2..6'), var('n3', '2..7'), var('n4', '1..9'), var('n5', 'eval:n1+n2+n3-n4')]
        positif = 'n5 >= 1'
    v = [var('x0', x0), var('s', s)] + v + cumuls(5) + [var('ra', 'eval:c5/2')]
    a, b = val(i - 1), val(i)
    return variation(f'{texte}\n\n{effectifs(entete, 5)}\n\n{phrase}', v,
                     [case('{{eval:(%s+%s)/2;d}}' % (a, b), [err(ev(a), 'Première des deux valeurs', 'La moitié des valeurs ne suffit pas : l\'effectif total est pair, regarde aussi la valeur suivante.'),
                                                            err(ev(b), 'Seconde des deux valeurs', 'L\'effectif total est pair : regarde les deux valeurs du milieu de la série rangée.'),
                                                            err('{{ra}}', 'Rang', RANG)])],
                     ['L\'effectif total est ${{c5}}$, un nombre pair : la médiane est au milieu des valeurs de rangs ${{ra}}$ et ${{eval:ra+1}}$.', f'Effectifs cumulés : {liste_cumuls(5)}.',
                      f'La valeur de rang ${{{{ra}}}}$ est {m(a)}, la suivante est {m(b)}.', '$\\dfrac{ %s+%s }{2}={{eval:(%s+%s)/2;d}}$' % (ev(a), ev(b), a, b)], H3,
                     [positif, '%s <= 16' % ('n1' if i == 2 else 'n5')] + distinctes('(%s+%s)/2' % (a, b), a, b, 'ra'))


modele('O3a-tableau', 'Trouver la médiane d\'une série : cas 1', 'Un tableau d\'effectifs : une valeur centrale, ou deux valeurs centrales égales.', '3-056',
       [mediane('On a demandé à des élèves combien de livres ils ont lus cet été.', effectifs('Livres lus', 5), 'Le nombre médian de livres lus est $?$.', '0|1', 1),
        mediane('Voici les pointures des adhérents d\'un club de basket.', effectifs('Pointure', 5), 'La pointure médiane est $?$.', '36..41', 0)],
       [{'x0': 1, 's': 1, 'n1': 9, 'n2': 3, 'n3': 2, 'n4': 7, 'h': 4}, {'x0': 38, 's': 1, 'n1': 9, 'n2': 3, 'n3': 2, 'n4': 8, 'h': 4}], noeud=MEDIANE, delay=90)
modele('O3b-tableau-entre-deux-valeurs', 'Trouver la médiane d\'une série : cas 2', 'Un tableau d\'effectifs : la médiane est entre deux valeurs différentes.', '3-056',
       [entre_deux('Voici les notes d\'une classe à un contrôle noté sur $20$.', 'Note', 'La note médiane est $?$.', '8..12', 3, '1|2'),
        entre_deux('On a demandé à des élèves combien de livres ils ont lus cet été.', 'Livres lus', 'Le nombre médian de livres lus est $?$.', '0|1', 2, '1|1')],
       [{'x0': 8, 's': 1, 'n1': 2, 'n2': 4, 'n3': 6, 'n4': 7}, {'x0': 0, 's': 1, 'n2': 5, 'n3': 6, 'n4': 4, 'n5': 2}], noeud=MEDIANE, delay=90)
modele('O3c-diagramme', 'Trouver la médiane d\'une série : cas 3', 'Un diagramme en barres.', '3-056',
       [mediane('Le diagramme donne le nombre de buts marqués à chaque match d\'un tournoi.', barres('Buts par match', 'Nombre de buts ; Nombre de matchs', 5), 'Le nombre médian de buts par match est $?$.', '0|1', 1, diagramme=True),
        mediane('Le diagramme donne les pointures des adhérents d\'un club de basket.', barres('Pointures', 'Pointure ; Nombre d\'adhérents', 5), 'La pointure médiane est $?$.', '36..41', 0, diagramme=True)],
       [{'x0': 0, 's': 1, 'n1': 9, 'n2': 3, 'n3': 2, 'n4': 7, 'h': 4}, {'x0': 38, 's': 1, 'n1': 9, 'n2': 3, 'n3': 2, 'n4': 8, 'h': 4}], noeud=MEDIANE, delay=90)

# --- Objectif 4 : quartiles -----------------------------------------------------------------------------------------
H4 = 'Un quart de l\'effectif total donne la place de $Q_1$, trois quarts celle de $Q_3$. Sers-toi des effectifs cumulés.'
AUTRE = 'Tu as échangé les deux quartiles : le premier est vers le début de la série rangée, le troisième vers la fin.'
RANG_Q = 'C\'est le rang du quartile dans la série rangée : donne la valeur qui est à ce rang.'
MED = 'C\'est la médiane : elle partage la série en deux moitiés, pas en quarts.'
DESSOUS = 'Tu as pris un rang trop petit : quand le calcul ne tombe pas juste, on prend le rang juste au-dessus.'
RANGS = [var('ra', 'eval:floor((c5+3)/4)'), var('rc', 'eval:floor((3*c5+3)/4)'), var('ia', 'eval:' + rang('ra', 5)), var('ic', 'eval:' + rang('rc', 5)),
         var('qa', 'eval:x0+ia*s'), var('qc', 'eval:x0+ic*s'), var('ib', 'eval:' + rang('floor((c5+1)/2)', 5)), var('ie', 'eval:' + rang('(floor(c5/2)+1)', 5)), var('me', 'eval:x0+ib*s')]


def etape_rang(c, r, q):
    calcul = '\\dfrac{ {{c5}} }{4}={{eval:c5/4;d}}' if c == 1 else '\\dfrac{ 3\\times {{c5}} }{4}={{eval:3*c5/4;d}}'
    return 'Pour $Q_%d$ : $%s$, on prend la valeur de rang ${{%s}}$, donc $Q_%d={{%s}}$.' % (c, calcul, r, c, q)


def quartiles(texte, donnees, effectifs_, x0, s, conditions=(), dessous=0):
    """`dessous` : 1 ou 3, le quartile qui change quand on arrondit le rang au-dessous (il porte alors cette erreur)."""
    extra = {1: [], 3: []}
    v = [var('x0', x0), var('s', s)] + effectifs_ + cumuls(5) + RANGS
    d1, d3 = ['qa', 'qc', 'ra', 'me'], ['qc', 'qa', 'rc', 'me']
    if dessous:
        extra[dessous] = [err(ev(f'{"qa" if dessous == 1 else "qc"}-s'), 'Rang arrondi au-dessous', DESSOUS)]
    med = [err('{{me}}', 'Médiane', MED)]
    if dessous:  # la valeur juste au-dessous peut être la médiane : on garde l'erreur du cas
        d1, d3 = d1[:3], d3[:3]
        (d1 if dessous == 1 else d3).append('qa-s' if dessous == 1 else 'qc-s')
        med = []
        conditions = list(conditions)
    else:
        conditions = list(conditions) + ['ib == ie']
    return variation(f'{texte}\n\n{donnees}\n\nLe premier quartile est $Q_1=?$ et le troisième quartile est $Q_3=?$.', v,
                     [case('{{qa}}', extra[1] + [err('{{qc}}', 'Quartiles échangés', AUTRE), err('{{ra}}', 'Rang', RANG_Q)] + med),
                      case('{{qc}}', extra[3] + [err('{{qa}}', 'Quartiles échangés', AUTRE), err('{{rc}}', 'Rang', RANG_Q)] + med)],
                     [f'L\'effectif total est ${{{{c5}}}}$. Effectifs cumulés : {liste_cumuls(5)}.', etape_rang(1, 'ra', 'qa'), etape_rang(3, 'rc', 'qc')], H4,
                     conditions + distinctes(*d1) + distinctes(*d3))


MULTIPLE = ns(4) + [var('h', '1..2'), var('n5', 'eval:4*h-mod(n1+n2+n3+n4,4)')]
QUELCONQUE = ns(5)
# Q1 : le quart (k + r/4) dépasse de peu l'effectif cumulé de la deuxième valeur, k
BORD1 = [var('n1', '1..4'), var('n2', '2..4'), var('r', '1|2|3'), var('k', 'eval:n1+n2'), var('n3', '3..8'), var('n4', '3..8'), var('n5', 'eval:3*k+r-n3-n4')]
# Q3 : les trois quarts dépassent de peu l'effectif cumulé de la troisième valeur
BORD3 = [var('n4', '2..4'), var('n5', '1..3'), var('r', '1|2|3'), var('k', 'eval:n4+n5-1'), var('n1', '1..5'), var('n2', '2..7'), var('n3', 'eval:3*k+floor(3*r/4)-n1-n2')]
modele('O4a-tableau-multiple-de-4', 'Trouver les quartiles d\'une série : cas 1', 'Un tableau d\'effectifs, effectif total multiple de 4.', '3-029',
       [quartiles('Voici les notes d\'une classe à un contrôle noté sur $20$.', effectifs('Note', 5), MULTIPLE, '8..12', '1|2'),
        quartiles('Voici les pointures des adhérents d\'un club de basket.', effectifs('Pointure', 5), MULTIPLE, '36..41', '1|1')],
       [{'x0': 9, 's': 2, 'n1': 5, 'n2': 6, 'n3': 7, 'n4': 6, 'h': 1}, {'x0': 38, 's': 1, 'n1': 3, 'n2': 6, 'n3': 9, 'n4': 8, 'h': 1}], delay=120)
modele('O4b-tableau-rang-a-arrondir', 'Trouver les quartiles d\'une série : cas 2', 'Un tableau d\'effectifs, effectif total non multiple de 4 : rang à arrondir au-dessus.', '3-029',
       [quartiles('Voici les notes d\'une classe à un contrôle noté sur $20$.', effectifs('Note', 5), BORD1, '8..12', '1|2', ['n5 >= 1', 'n5 <= 9'], 1),
        quartiles('On a demandé à des élèves combien de livres ils ont lus cet été.', effectifs('Livres lus', 5), BORD3, '0|1', '1|1', ['n3 >= 1', 'n3 <= 9'], 3)],
       [{'x0': 9, 's': 1, 'n1': 2, 'n2': 3, 'r': 2, 'n3': 6, 'n4': 5}, {'x0': 0, 's': 1, 'n4': 3, 'n5': 2, 'r': 1, 'n1': 3, 'n2': 5}], delay=120)
modele('O4c-diagramme', 'Trouver les quartiles d\'une série : cas 3', 'Un diagramme en barres.', '3-029',
       [quartiles('Le diagramme donne le nombre de buts marqués à chaque match d\'un tournoi.', barres('Buts par match', 'Nombre de buts ; Nombre de matchs', 5), QUELCONQUE, '0|1', '1|1'),
        quartiles('Le diagramme donne l\'âge des élèves d\'un club de théâtre.', barres('Âge des élèves', 'Âge (ans) ; Nombre d\'élèves', 5), QUELCONQUE, '10..12', '1|1')],
       [{'x0': 0, 's': 1, 'n1': 3, 'n2': 6, 'n3': 9, 'n4': 8, 'n5': 3}, {'x0': 11, 's': 1, 'n1': 4, 'n2': 6, 'n3': 9, 'n4': 8, 'n5': 2}], delay=120)

# --- Objectif 5 : ce que signifient la médiane et les quartiles ------------------------------------------------------
H5 = 'La médiane partage la série rangée en deux moitiés. Les quartiles la partagent en quarts : le premier vers le début, le troisième vers la fin.'
COTE = 'Tu as échangé un quart et trois quarts : de quel côté du quartile se trouve la plus grande part ?'
MOYENNE = 'C\'est une phrase sur la moyenne : la médiane et les quartiles dépendent seulement de la place des valeurs.'
EXACT = 'La médiane et les quartiles ne disent pas combien d\'élèves ont exactement cette durée : ils partagent la série rangée.'


def part(p, sens):
    return 'Au moins %s des élèves mettent ${{q}}$ minutes ou %s.' % (p, sens)


def phrase(nom, options, erreurs, bornes, etape):
    return qcm(f'On a relevé la durée du trajet de chaque élève d\'un collège. {nom} de ces durées est ${{{{q}}}}$ minutes.\n\nQuelle phrase est forcément juste ?', options, 0,
               {i + 1: e for i, e in enumerate(erreurs)}, [var('q', bornes)], [etape], H5)


EXACTEMENT = 'Exactement la moitié des élèves mettent ${{q}}$ minutes.'
EN_MOYENNE = 'En moyenne, un élève met ${{q}}$ minutes.'
QUART, MOITIE, TROIS = 'un quart', 'la moitié', 'les trois quarts'
C_MED = ('Médiane', 'La moitié, c\'est pour la médiane : ici, on donne un quartile.')
modele('O5a-phrase-juste', 'Dire ce que signifient la médiane et les quartiles : cas 1', 'Choisir la phrase juste, en situation.', '3-029',
       [phrase('La médiane', [part(MOITIE, 'moins'), EN_MOYENNE, EXACTEMENT, part(TROIS, 'moins')], [('Moyenne', MOYENNE), ('Valeurs égales', EXACT), ('Troisième quartile', 'Les trois quarts, c\'est pour un quartile : ici, on donne la médiane.')], '14..22', 'Au moins la moitié des valeurs sont inférieures ou égales à la médiane.'),
        phrase('Le premier quartile', [part(QUART, 'moins'), part(TROIS, 'moins'), part(MOITIE, 'moins'), EN_MOYENNE], [('Parts échangées', COTE), C_MED, ('Moyenne', MOYENNE)], '8..13', 'Au moins un quart des valeurs sont inférieures ou égales au premier quartile.'),
        phrase('Le troisième quartile', [part(TROIS, 'moins'), part(TROIS, 'plus'), part(MOITIE, 'plus'), EN_MOYENNE], [('Mauvais côté', COTE), C_MED, ('Moyenne', MOYENNE)], '23..35', 'Au moins trois quarts des valeurs sont inférieures ou égales au troisième quartile.'),
        phrase('Le premier quartile', [part(TROIS, 'plus'), part(TROIS, 'moins'), part(MOITIE, 'moins'), EN_MOYENNE], [('Mauvais côté', COTE), C_MED, ('Moyenne', MOYENNE)], '8..13', 'Au moins un quart des valeurs sont inférieures ou égales au premier quartile, et au moins trois quarts lui sont supérieures ou égales.')],
       [{'q': 18}, {'q': 10}, {'q': 28}, {'q': 11}], delay=45)

R = {1: 'floor((N+3)/4)', 2: 'floor((N+1)/2)', 3: 'floor((3*N+3)/4)'}
NOMS = {1: 'Le premier quartile', 2: 'La médiane', 3: 'Le troisième quartile'}
FRACTION = {1: 'Au moins un quart', 2: 'Au moins la moitié', 3: 'Au moins trois quarts'}
MSG = {1: 'Tu as pris un quart : c\'est pour le premier quartile.', 2: 'Tu as pris la moitié : c\'est pour la médiane.', 3: 'Tu as pris trois quarts : c\'est pour le troisième quartile.'}


def au_moins(c, bornes, r):
    calcul = {1: '\\dfrac{ {{N}} }{4}={{eval:N/4;d}}', 2: '\\dfrac{ {{N}} }{2}={{eval:N/2;d}}', 3: '\\dfrac{ 3\\times {{N}} }{4}={{eval:3*N/4;d}}'}[c]
    entier = 'mod(%d*N,4)==0' % c
    return variation(f'${{{{N}}}}$ élèves ont passé un contrôle noté sur $20$. {NOMS[c]} des notes est ${{{{q}}}}$.\n\nAu moins $?$ élèves ont ${{{{q}}}}$ ou moins.', [var('k', '6..40'), var('r', r), var('N', 'eval:4*k+r'), var('q', bornes)],
                     [case(ev(R[c]), [err(ev(R[a]), {1: 'Un quart', 2: 'La moitié', 3: 'Trois quarts'}[a], MSG[a]) for a in (1, 2, 3) if a != c] + [err(str(25 * c), 'Pourcentage', 'C\'est le pourcentage : calcule ce qu\'il représente parmi ces élèves.')])],
                     ['%s des notes sont inférieures ou égales à cette valeur.' % FRACTION[c], '$%s${{if:%s|.| : il faut donc au moins %s élèves.}}' % (calcul, entier, m(R[c]))], H5, distinctes(R[1], R[2], R[3], str(25 * c)))


modele('O5b-au-moins-combien', 'Dire ce que signifient la médiane et les quartiles : cas 2', 'Donner le nombre minimal d\'élèves concernés.', '3-029',
       [au_moins(2, '9..12', '0|1|2|3'), au_moins(1, '6..9', '0|0|2'), au_moins(3, '13..16', '0|0|2')],
       [{'k': 7, 'r': 1, 'q': 11}, {'k': 8, 'r': 0, 'q': 8}, {'k': 7, 'r': 2, 'q': 14}], delay=60)
