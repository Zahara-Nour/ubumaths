"""Écrit les 10 modèles neufs du groupe « Comparer deux séries » (objectifs 19 à 23), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g5.py scripts/questions/2de-objectifs-statistiques-comparer
"""
import sys

from commun import G, INDICATEURS, case, case_quatre, choix, classes, deux, distinctes, err, figure, groupe, quatre, qcm, tableau, var, variation

modele = groupe(sys.argv[1], INDICATEURS, G)

# --- Objectif 19 : choisir les indicateurs --------------------------------------------------------------------------
QUOI = ['les moyennes', 'les écarts types', 'les effectifs', 'les valeurs maximales']
H19A = 'Un indicateur de position résume le niveau de la série ; un indicateur de dispersion dit si les valeurs sont regroupées ou étalées.'
NIV = ('Position au lieu de dispersion', 'Les moyennes comparent les niveaux : ici, on veut savoir si les valeurs sont regroupées ou étalées.')
DIS = ('Dispersion au lieu de position', 'Les écarts types comparent l\'étalement des valeurs : ici, on veut comparer les niveaux.')
EFF = ('Effectifs', 'Les effectifs disent seulement combien il y a de valeurs dans chaque série.')
MAXI = ('Maximums', 'Une seule valeur ne résume pas toute la série.')


def choisir(texte, juste):
    return qcm(texte + '\n\nPour répondre, on compare…', QUOI, juste, {1 - juste: NIV if juste else DIS, 2: EFF, 3: MAXI}, [], ['On compare %s : %s.' % (('les niveaux', 'c\'est le rôle des moyennes') if juste == 0 else ('l\'étalement des valeurs', 'c\'est le rôle des écarts types'))], H19A)


modele('O19b-niveau-ou-regularite', 'Choisir les indicateurs pour comparer deux séries : cas 1', 'Comparer un niveau ou une régularité.', '2-382',
       [choisir('Deux joueuses de basket ont noté les points marqués à chaque match. On veut savoir laquelle est la plus régulière.', 1),
        choisir('Deux classes ont passé le même contrôle. On veut savoir laquelle a, dans l\'ensemble, le mieux réussi.', 0),
        choisir('Deux machines remplissent des paquets de $500~\\unit{g}$. On veut savoir laquelle remplit des paquets de masses très proches les unes des autres.', 1),
        choisir('On a relevé chaque jour la température de deux villes en juillet. On veut savoir dans quelle ville il a fait, en général, le plus chaud.', 0)], [{}, {}, {}, {}], delay=45)

COUPLE = ['la moyenne et l\'écart type', 'la médiane et l\'écart interquartile', 'le minimum et le maximum']
H19B = 'Lesquels de ces indicateurs changent beaucoup quand une seule valeur devient très grande ?'
SENSIBLE = ('Couple sensible', 'La moyenne et l\'écart type dépendent de toutes les valeurs : quelques valeurs très grandes suffisent à les faire beaucoup augmenter.')
TOUTES = ('Couple qui ignore les valeurs', 'La médiane et les quartiles dépendent seulement de la place des valeurs : ils ne tiennent pas compte de chacune.')
BORNES = ('Valeurs extrêmes', 'Le minimum et le maximum sont justement les valeurs extrêmes : ils ne résument pas l\'ensemble.')


def couple(texte, juste):
    return qcm(texte, COUPLE, juste, {1 - juste: SENSIBLE if juste else TOUTES, 2: BORNES}, [],
               ['La médiane et l\'écart interquartile changent très peu quand quelques valeurs sont très grandes.' if juste else 'La moyenne et l\'écart type tiennent compte de toutes les valeurs.'], H19B)


FIN = '\n\nPour comparer les deux séries sans que ces quelques valeurs faussent la comparaison, on choisit\u00a0:'
modele('O19c-valeurs-tres-grandes', 'Choisir les indicateurs pour comparer deux séries : cas 2', 'Choisir un couple d\'indicateurs quand quelques valeurs sont très grandes.', '2-483',
       [couple('On compare les salaires de deux entreprises. Dans chacune, deux dirigeants gagnent dix fois plus que les autres.' + FIN, 1),
        couple('On compare le prix des maisons de deux communes. Dans l\'une d\'elles, il y a trois châteaux.' + FIN, 1),
        couple('On compare les notes de deux classes. Aucune note n\'est très éloignée des autres, et on veut que chaque note compte dans la comparaison.\n\nPour comparer les niveaux et les dispersions, on choisit\u00a0:', 0)], [{}, {}, {}], delay=45)

# --- Objectif 20 : moyenne et écart type ----------------------------------------------------------------------------
NR = [var('u', '0|1'), var('r', '0|1')]
REG = 'Le plus régulier est celui dont l\'écart type est le plus petit.'
SERIE2 = [var('ma', '10..15'), var('dm', '1..3'), var('mb', 'eval:ma+(2*u-1)*dm'), var('sa', '15..45'), var('ds', '6..12'), var('sb', 'eval:sa+(1-2*r)*ds')]


def tab(entetes, a, b):
    return tableau(entetes, [a, b])


def lequel(lettre):
    return lambda a, b: '{{if:%s==0|%s|%s}}' % (lettre, a, b)


def moyennes(contexte, entete, a, b, meilleur, regulier, grand, variables, niveau_message, conditions):
    U, R = lequel('u')(a, b), lequel('r')(a, b)
    return variation(contexte + '\n\n' + tab([entete, 'Moyenne', 'Écart type'], [a, '${{ma}}$', '${{eval:sa/10;d}}$'], [b, '${{mb}}$', '${{eval:sb/10;d}}$']) + '\n\nQuelle réponse est juste ?\n\n' + quatre(meilleur, regulier, a, b), NR + variables,
                     [case_quatre('u', 'r', niveau_message, REG)],
                     ['Niveau : ' + U + ' a la moyenne la plus ' + grand + '.', 'Régularité : ' + R + ' a le plus petit écart type.'],
                     'Compare d\'abord les moyennes, puis les écarts types : que veut dire un petit écart type ?', conditions)


COND = ['sb >= 8', 'mb > 0']
modele('O20b-phrase-juste', 'Comparer deux séries avec la moyenne et l\'écart type : cas 1', 'Choisir la phrase juste sur le niveau et la régularité.', '2-382',
       [moyennes('Voici un résumé des notes de deux élèves.', 'Élève', 'Lina', 'Marius', 'meilleur niveau', 'notes les plus régulières', 'haute', SERIE2, 'Le meilleur niveau correspond à la moyenne la plus haute.', COND),
        moyennes('Voici un résumé des points marqués à chaque match par deux équipes.', 'Équipe', 'l\'équipe A', 'l\'équipe B', 'le plus de points en moyenne', 'la plus régulière', 'haute', [var('ma', '55..80'), var('dm', '3..9')] + [SERIE2[2], var('sa', '50..110'), var('ds', '20..35'), SERIE2[5]], 'Le plus de points en moyenne : c\'est la moyenne la plus haute.', COND)],
       [[{'u': 0, 'r': 1, 'ma': 13, 'dm': 2, 'sa': 35, 'ds': 10}, {'u': 1, 'r': 1, 'ma': 11, 'dm': 2, 'sa': 35, 'ds': 10}], {'u': 0, 'r': 0, 'ma': 70, 'dm': 5, 'sa': 60, 'ds': 25}], delay=60)
RAPIDE = 'Dans une course, le plus rapide est celui qui met le moins de temps : la meilleure moyenne est la plus petite.'
VITE = [var('ma', '52..68'), var('dm', '1..3'), var('mb', 'eval:ma-(2*u-1)*dm'), var('sa', '15..35'), var('ds', '6..12'), SERIE2[5]]
modele('O20c-le-plus-petit-est-le-meilleur', 'Comparer deux séries avec la moyenne et l\'écart type : cas 2', 'Des temps de course : le meilleur est le plus petit.', '2-382',
       [moyennes('Voici un résumé des temps, en secondes, de deux nageurs sur $100~\\unit{m}$.', 'Nageur', 'Yanis', 'Tom', 'le plus rapide en moyenne', 'le plus régulier', 'basse', VITE, RAPIDE, COND),
        moyennes('Voici un résumé des temps, en minutes, de deux coureuses sur $10~\\unit{km}$.', 'Coureuse', 'Inès', 'Jade', 'la plus rapide en moyenne', 'la plus régulière', 'basse', VITE, RAPIDE, COND)],
       [{'u': 0, 'r': 1, 'ma': 58, 'dm': 2, 'sa': 30, 'ds': 10}, {'u': 1, 'r': 0, 'ma': 58, 'dm': 2, 'sa': 20, 'ds': 8}], delay=60)

# --- Objectif 21 : médiane et écart interquartile -------------------------------------------------------------------
ORDRE = 'Tu as pris l\'autre série : la plus dispersée est celle du plus grand écart interquartile, pas du plus grand quartile.'


def ecarts(contexte, a, b, fin):
    """w = 0 : A est la plus dispersée ; l'autre série a toujours le plus grand Q3."""
    v = [var('w', '0|1'), var('p', '10..30'), var('g', '14..24'), var('y', '6..12'), var('s', '3..9'), var('t', 'eval:p+g'), var('q', 'eval:t+s-y'), var('z', 'eval:t+s')]
    A = ['{{eval:(1-w)*p+w*q}}', '{{eval:(1-w)*t+w*z}}']
    B = ['{{eval:w*p+(1-w)*q}}', '{{eval:w*t+(1-w)*z}}']
    ia, ib = '((1-w)*g+w*y)', '(w*g+(1-w)*y)'
    som = lambda c: err('{{eval:%s}}' % c, 'Somme', 'Tu as additionné les quartiles : l\'écart est leur différence.')  # noqa: E731
    return variation(contexte + '\n\n' + tableau(['Série', '$Q_1$', '$Q_3$'], [[a, *(f'${x}$' for x in A)], [b, *(f'${x}$' for x in B)]]) + f'\n\nÉcart interquartile pour {a} : $?$.\n\nÉcart interquartile pour {b} : $?$.\n\n{fin}\n\n' + choix([a, b], melanger=False), v,
                     [case('{{eval:%s}}' % ia, [som('(1-w)*(p+t)+w*(q+z)')]), case('{{eval:%s}}' % ib, [som('w*(p+t)+(1-w)*(q+z)')]), deux('w', ORDRE, 'Plus grand quartile')],
                     [f'{a} : $' + A[1] + '-' + A[0] + '={{eval:%s}}$.' % ia, f'{b} : $' + B[1] + '-' + B[0] + '={{eval:%s}}$.' % ib, 'La série la plus dispersée est celle du plus grand écart interquartile : {{if:w==0|%s|%s}}.' % (a, b)],
                     'L\'écart interquartile est la distance entre les deux quartiles.', ['q > p'])


modele('O21b-la-plus-dispersee', 'Comparer deux séries avec la médiane et l\'écart interquartile : cas 1', 'Calculer les écarts, puis trouver la série la plus dispersée.', '2-483',
       [ecarts('Voici les quartiles des durées d\'attente, en minutes, dans deux gares.', 'la gare A', 'la gare B', 'Les durées sont les plus dispersées dans\u00a0:'),
        ecarts('Voici les quartiles des âges, en années, des adhérents de deux clubs.', 'le club A', 'le club B', 'Les âges sont les plus dispersés dans\u00a0:')],
       [{'w': 0, 'p': 12, 'g': 18, 'y': 8, 's': 5}, {'w': 1, 'p': 20, 'g': 20, 'y': 10, 's': 6}], delay=90)

IQ = [var('me', '20..40'), var('dm', '2..5'), var('mb', 'eval:me+(2*u-1)*dm'), var('g', '3..6'), var('k', '4..7'), var('l', '3..6'),
      var('qa', 'eval:me-g-r*k'), var('ta', 'eval:me+l+r*k'), var('qb', 'eval:mb-g-(1-r)*k'), var('tb', 'eval:mb+l+(1-r)*k')]


def medianes(contexte, a, b, meilleur, regulier):
    U, R = lequel('u')(a, b), lequel('r')(a, b)
    return variation(contexte + '\n\n' + tableau(['Série', '$Q_1$', 'Médiane', '$Q_3$'], [[a, '${{qa}}$', '${{me}}$', '${{ta}}$'], [b, '${{qb}}$', '${{mb}}$', '${{tb}}$']]) + '\n\nQuelle réponse est juste ?\n\n' + quatre(meilleur, regulier, a, b), NR + IQ,
                     [case_quatre('u', 'r', 'Pour comparer les niveaux, compare les médianes.', 'Les valeurs les plus regroupées correspondent au plus petit écart interquartile.')],
                     ['Médianes : ${{me}}$ et ${{mb}}$. La plus grande est pour ' + U + '.', 'Écarts interquartiles : ${{ta}}-{{qa}}={{eval:ta-qa}}$ et ${{tb}}-{{qb}}={{eval:tb-qb}}$. Le plus petit est pour ' + R + '.'],
                     'Compare les médianes pour le niveau, puis les écarts interquartiles pour la dispersion.')


modele('O21c-phrase-juste', 'Comparer deux séries avec la médiane et l\'écart interquartile : cas 2', 'Choisir la phrase juste sur le niveau et la dispersion.', '2-483',
       [medianes('Voici un résumé des notes sur $60$ de deux classes.', 'la classe A', 'la classe B', 'meilleure médiane', 'notes les plus regroupées'),
        medianes('Voici un résumé du nombre de clients par heure dans deux magasins.', 'le magasin A', 'le magasin B', 'le plus de clients en général', 'activité la plus régulière')],
       [{'u': 0, 'r': 1, 'me': 32, 'dm': 4, 'g': 4, 'k': 5, 'l': 5}, {'u': 1, 'r': 1, 'me': 28, 'dm': 3, 'g': 4, 'k': 5, 'l': 5}], delay=75)

# --- Objectif 22 : boîtes à moustaches ------------------------------------------------------------------------------


def boites(titre, a, b, A, B):
    return '```boite-a-moustaches\naxe: 0 à 75, de 5 en 5\ntitre: %s\n%s = %s\n%s = %s\ndescription: Deux boîtes à moustaches : %s et %s.\n```' % (titre, a, ' ; '.join('{{%s}}' % x for x in A), b, ' ; '.join('{{%s}}' % x for x in B), a, b)


def pas(p, depart, bornes):
    v, prec = [var(p + '0', depart)], p + '0'
    for i, b in enumerate(bornes, 1):
        v += [var(f'{p}h{i}', b), var(f'{p}{i}', f'eval:{prec}+5*{p}h{i}')]
        prec = f'{p}{i}'
    return v


BA, BB = ['a0', 'a1', 'a2', 'a3', 'a4'], ['b0', 'b1', 'b2', 'b3', 'b4']


def lire_boites(contexte, titre, a, b, na, nb, meilleur, regulier):
    ia, ib = 'a3-a1', 'b3-b1'
    e = lambda p: [err('{{eval:%s4-%s0}}' % (p, p), 'Étendue', 'C\'est l\'étendue, d\'un bout à l\'autre des moustaches : l\'écart interquartile est la longueur de la boîte.'), err('{{eval:%s3-%s2}}' % (p, p), 'Moitié de la boîte', 'Tu es parti de la médiane : pars du bord gauche de la boîte.')]  # noqa: E731
    return variation(contexte + '\n\n' + boites(titre, na, nb, BA, BB) + f'\n\nÉcart interquartile pour {a} : $?$.\n\nÉcart interquartile pour {b} : $?$.\n\nQuelle réponse est juste ?\n\n' + quatre(meilleur, regulier, a, b), pas('a', '0|5|10|15', ['1..3'] * 4) + pas('b', '0|5|10|15', ['1..3'] * 4)
                     + [var('u', 'eval:max(0,min(1,b2-a2))'), var('r', 'eval:max(0,min(1,(a3-a1)-(b3-b1)))')],
                     [case('{{eval:%s}}' % ia, e('a')), case('{{eval:%s}}' % ib, e('b')), case_quatre('u', 'r', 'Pour comparer les niveaux, compare les traits à l\'intérieur des boîtes : ce sont les médianes.', 'Les valeurs les plus regroupées correspondent à la boîte la plus courte.')],
                     ['Médianes : ${{a2}}$ et ${{b2}}$. La plus grande est pour {{if:u==0|%s|%s}}.' % (a, b), 'Écarts interquartiles : ${{a3}}-{{a1}}={{eval:a3-a1}}$ et ${{b3}}-{{b1}}={{eval:b3-b1}}$. Le plus petit est pour {{if:r==0|%s|%s}}.' % (a, b)],
                     'Les bords de la boîte sont les quartiles, et le trait à l\'intérieur est la médiane.', ['a2 != b2', 'a3 - a1 != b3 - b1', 'a3 - a1 != a4 - a0'])


JA = {'a0': 5, 'ah1': 2, 'ah2': 1, 'ah3': 3, 'ah4': 2, 'b0': 0, 'bh1': 2, 'bh2': 1, 'bh3': 1, 'bh4': 3}
modele('O22b-mediane-et-ecart', 'Comparer deux boîtes à moustaches : cas 1', 'Lire les médianes et les écarts interquartiles, puis conclure.', '2-484',
       [lire_boites('Ces boîtes à moustaches résument les notes, sur $75$, de deux classes à un concours.', 'Note sur 75', 'la classe A', 'la classe B', 'Classe A', 'Classe B', 'meilleure médiane', 'notes les plus regroupées'),
        lire_boites('Ces boîtes à moustaches résument la durée des trajets, en minutes, des salariés de deux entreprises.', 'Durée (min)', 'l\'entreprise A', 'l\'entreprise B', 'Entreprise A', 'Entreprise B', 'plus grande durée médiane', 'durées les plus regroupées')],
       [JA, {**JA, 'bh2': 3, 'bh1': 3, 'bh3': 3}], delay=120)


def situer(sens_, R, autre):
    """Un quartile de A (Q1 si w = 0, Q3 si w = 1) est égal à la médiane (g = 0) ou au troisième quartile (g = 1) de B."""
    x = '((1-w)*a1+w*a3)'
    v = pas('a', '10|15|20', ['1..3'] * 4) + [var('w', '0|1'), var('g', '0|1'), var('c', 'eval:' + x), var('y', '1..2'), var('j', '1..2'), var('l', '1..2'), var('m', '1..2'),
                                              var('b3', 'eval:c+(1-g)*5*y'), var('b2', 'eval:c-g*5*y'), var('b1', 'eval:b2-5*j'), var('b0', 'eval:b1-5*l'), var('b4', 'eval:b3+5*m')]
    return variation('Ces boîtes à moustaches résument les notes, sur $75$, de deux classes à un concours.\n\n' + boites('Note sur 75', 'Classe A', 'Classe B', BA, BB) + f'\n\nAu moins $?\\,\\%$ des notes de la classe A sont {sens_} ou égales {{{{if:g==0|à la médiane|au troisième quartile}}}} de la classe B.', v,
                     [case('{{eval:%s}}' % R, [err('{{eval:100-(%s)}}' % R, 'Mauvais côté', 'Tu as pris l\'autre côté : relis si l\'on cherche les notes les plus grandes ou les plus petites.'), err('50', 'Médiane de A', 'La moitié, c\'est la part donnée par la médiane de la classe A : regarde plutôt quel repère de A est aligné avec celui de B.'), err('100', 'Toutes les notes', 'Des notes de la classe A sont de l\'autre côté : regarde ses moustaches.')])],
                     ['{{if:g==0|La médiane|Le troisième quartile}} de la classe B vaut ${{c}}$ : c\'est aussi le {{if:w==0|premier|troisième}} quartile de la classe A.', 'Au moins ${{eval:%s}}\\,\\%%$ des notes de A sont %s ou égales à ce quartile.' % (R, sens_)],
                     'Repère la valeur demandée sur la boîte de B, puis cherche à quel repère de la boîte de A elle correspond.', ['b0 >= 0', 'a4 <= 75', 'b4 <= 75'])


JB = {'a0': 20, 'ah1': 2, 'ah2': 1, 'ah3': 2, 'ah4': 2, 'w': 0, 'g': 0, 'y': 2, 'j': 1, 'l': 2, 'm': 1}
modele('O22c-situer-un-pourcentage', 'Comparer deux boîtes à moustaches : cas 2', 'Situer un pourcentage par rapport à un repère de l\'autre série.', '2-484',
       [situer('supérieures', '75-50*w', None), situer('inférieures', '25+50*w', None)], [JB, {**JB, 'w': 1, 'g': 1}], delay=75)

# --- Objectif 23 : deux histogrammes, deux polygones ----------------------------------------------------------------
X = [var('x0', '0|10|20'), var('h', '5|10')]
DEUXG = lambda a, b: choix([a, b], melanger=False)  # noqa: E731


def profil(w, c):
    """Effectifs de 7 classes : série étalée (w = 1) ou regroupée (w = 0), centrée sur la classe c (3 ou 5)."""
    def val(d):
        s, p = {0: 's3', 1: 's2', 2: 's1'}.get(d, '0'), {0: 'p3', 1: 'p2'}.get(d, '0')
        return f'({w}*{s}+(1-{w})*{p})'
    return ['{{eval:(5-%s)/2*%s+(%s-3)/2*%s}}' % (c, val(abs(i - 3)), c, val(abs(i - 5))) for i in range(1, 8)]


def sept(kind, axes, noms, extra, conditions, questions, etapes, hint, contexte):
    v = X + [var('u', '0|1'), var('w', '0|1'), var('ca', 'eval:5-2*u'), var('cb', 'eval:3+2*u'), var('wb', 'eval:1-w')] + extra
    fa, fb = (figure(kind, axes, classes(profil(w, c)), 'Sept classes, série %s.' % t[-1], titre=t[3].upper() + t[4:]) for w, c, t in (('w', 'ca', noms[0]), ('wb', 'cb', noms[1])))
    q1, m1, q2, m2 = questions
    return variation(contexte + '\n\n' + fa + '\n\n' + fb + '\n\n' + q1 + '\n\n' + DEUXG(*noms) + '\n\n' + q2 + '\n\n' + DEUXG(*noms), v,
                     [deux('u', m1, 'Niveau échangé'), case('{{eval:1-w}}', [err('{{w}}', 'Dispersion échangée', m2)])], etapes(*noms), hint, conditions)


HI = [var('s1', '2..3'), var('s2', '4..5'), var('s3', '5..6'), var('p2', '3..4'), var('p3', 'eval:s3+2*s2+2*s1-2*p2')]
modele('O23a-deux-histogrammes', 'Comparer deux séries à partir de leurs graphiques : cas 1', 'Deux histogrammes.', '2-484',
       [sept('histogramme', 'Durée (min) ; Effectif', n, HI, ['p3 >= s3+2'], (q, 'Repère sur l\'axe horizontal où se trouve le centre de chaque histogramme : sa hauteur ne dit rien du niveau.', 'Les durées sont les plus dispersées pour\u00a0:', 'Regarde combien de classes sont occupées : des rectangles étalés veulent dire des valeurs dispersées.'),
             lambda a, b: ['L\'histogramme centré le plus à droite : {{if:u==0|%s|%s}}.' % (a, b), 'L\'histogramme qui occupe cinq classes, contre trois pour l\'autre, a les valeurs les plus dispersées : {{if:w==1|%s|%s}}.' % (a, b)],
             'Regarde d\'abord l\'axe horizontal : où chaque histogramme est-il centré, et sur combien de classes s\'étale-t-il ?', ctx)
        for n, q, ctx in ((['la ligne A', 'la ligne B'], 'En moyenne, les trajets sont les plus longs pour\u00a0:', 'Voici la durée des trajets sur deux lignes de bus.'), (['le groupe A', 'le groupe B'], 'En moyenne, les séances sont les plus longues pour\u00a0:', 'Voici la durée des séances de sport de deux groupes.'))],
       [{'x0': 0, 'h': 10, 'u': 1, 'w': 1, 's1': 2, 's2': 4, 's3': 6, 'p2': 4}, {'x0': 10, 'h': 5, 'u': 0, 'w': 0, 's1': 3, 's2': 5, 's3': 5, 'p2': 3}], delay=75)
PO = [var('s1', '10|15'), var('s2', '20'), var('s3', 'eval:60-2*s1'), var('p2', '10|15|20'), var('p3', 'eval:100-2*p2')]
modele('O23b-deux-polygones', 'Comparer deux séries à partir de leurs graphiques : cas 2', 'Deux polygones des fréquences cumulées.', '2-484',
       [sept('frequences-cumulees', 'Durée (min) ; Fréquence cumulée', n, PO, [], (q, 'Lis chaque médiane : pars de la moitié sur l\'axe vertical, rejoins le polygone, puis descends.', 'L\'écart interquartile est le plus grand pour\u00a0:', 'Lis les deux quartiles sur chaque polygone : plus il monte vite, plus les valeurs sont regroupées.'),
             lambda a, b: ['Médianes lues à l\'ordonnée $50\\,\\%%$ : la plus grande est pour {{if:u==0|%s|%s}}.' % (a, b), 'Entre les ordonnées $25\\,\\%%$ et $75\\,\\%%$, un polygone monte moins vite, son écart interquartile est le plus grand : {{if:w==1|%s|%s}}.' % (a, b)],
             'Lis la médiane et les quartiles sur chaque polygone, à partir de l\'axe vertical.', ctx)
        for n, q, ctx in ((['la ligne A', 'la ligne B'], 'La durée médiane est la plus grande pour\u00a0:', 'Voici la durée des trajets sur deux lignes de bus.'), (['le groupe A', 'le groupe B'], 'La durée médiane est la plus grande pour\u00a0:', 'Voici la durée des séances de sport de deux groupes.'))],
       [{'x0': 0, 'h': 10, 'u': 1, 'w': 1, 's1': 10, 's2': 20, 'p2': 15}, {'x0': 10, 'h': 5, 'u': 0, 'w': 0, 's1': 15, 's2': 20, 'p2': 20}], delay=90)
