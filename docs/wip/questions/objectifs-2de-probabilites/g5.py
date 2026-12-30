"""Écrit les 8 modèles neufs du groupe « Tests de dépistage » (objectifs 26 à 29), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-probabilites/g5.py scripts/questions/2de-objectifs-probabilites-depistage
"""
import sys

from commun import arrondi, case, dossier, err, qcm, var, variation

modele = dossier(sys.argv[1])
INVERSION = 'Probabilités > Probabilités conditionnelles > inversion du conditionnement'


def test(cachees=False, li=('Malades', 'Non malades'), co=('Positif', 'Négatif'), coin='État \\ Test'):
    """Tableau d'un test ; variables vp, fn, fp, vn."""
    t = '```tableau-croise\nlignes: %s ; %s\ncolonnes: %s ; %s\n%s = {{vp}} ; {{fn}}\n%s = {{fp}} ; {{vn}}\ncoin: %s\n' % (*li, *co, *li, coin)
    if cachees:
        t += 'masquer: ' + ' ; '.join('%s/%s' % (x, c) for x in (*li, 'Total') for c in (*co, 'Total')) + '\n'
    return t + '```'


# --- Objectif 26 : sensibilité, spécificité, faux positifs, faux négatifs ----------------------------------------------------------
MESURES = ['la sensibilité du test', 'la spécificité du test', 'la part des malades dans la population', 'la probabilité d\'être malade quand le test est positif']
M = ['La sensibilité concerne les malades seulement : relis de quel groupe parle la phrase.', 'La spécificité concerne les personnes non malades : relis de quel groupe parle la phrase.',
     'La part des malades se calcule sur toute la population : relis de quel groupe parle la phrase.', 'Cette probabilité concerne les personnes dont le test est positif : relis de quel groupe parle la phrase.']
H26 = 'De quel groupe parle la phrase : les malades, les non malades, les tests positifs, ou toute la population ?'


def mesure(phrase, juste, etape, variables):
    return qcm(phrase + '\n\nCe pourcentage est…', MESURES, juste, {i: M[i] for i in range(4) if i != juste}, [etape], H26, variables)


modele('O26a-que-mesure-ce-pourcentage', 'Reconnaître ce que mesure un nombre dans un test de dépistage : cas 1', 'Un pourcentage est donné par une phrase.', INVERSION, '2-400',
       [mesure('Parmi les personnes malades, ${{s}}\\,\\%$ ont un test positif.', 0, 'La phrase parle des malades, et de ceux que le test repère : c\'est la sensibilité.', [var('s', '85..99')]),
        mesure('Parmi les personnes qui ne sont pas malades, ${{s}}\\,\\%$ ont un test négatif.', 1, 'La phrase parle des personnes non malades, et de celles que le test ne signale pas : c\'est la spécificité.', [var('s', '85..99')]),
        mesure('${{s}}\\,\\%$ des habitants d\'un pays ont la maladie.', 2, 'La phrase parle de tous les habitants : c\'est la part des malades dans la population.', [var('s', '1..12')]),
        mesure('Parmi les personnes dont le test est positif, ${{s}}\\,\\%$ sont malades.', 3, 'La phrase parle des tests positifs : c\'est la probabilité d\'être malade quand le test est positif.', [var('s', '15..80')]),
        mesure('Le test est positif pour ${{s}}\\,\\%$ des malades.', 0, 'La phrase parle des malades, et de ceux que le test repère : c\'est la sensibilité.', [var('s', '85..99')])],
       [{'s': 95}, {'s': 92}, {'s': 3}, {'s': 40}, {'s': 90}], delay=45)

ESSAI = [var('vp', '80..190'), var('fn', '5..30'), var('fp', '40..75'), var('vn', '700..900')]
INTRO = 'Un test de dépistage est essayé sur un groupe de personnes.\n\n' + test() + '\n\n'
H26B = '« Positif » ou « négatif » : ce que dit le test. « Vrai » ou « faux » : le test a-t-il raison ?'
FAUX = {'vp': ('Vrais positifs', 'Ces personnes sont malades et leur test est positif : le test a raison.'), 'vn': ('Vrais négatifs', 'Ces personnes ne sont pas malades et leur test est négatif : le test a raison.'),
        'fp': ('Faux positifs', 'Le test de ces personnes est positif : ce sont les faux positifs.'), 'fn': ('Faux négatifs', 'Le test de ces personnes est négatif : ce sont les faux négatifs.')}


def compter(nom, juste, erreurs, etape):
    return variation(INTRO + 'Le nombre de %s est $?$.' % nom, ESSAI, [case('{{%s}}' % juste, [err('{{%s}}' % x, *FAUX[x]) for x in erreurs])], [etape], H26B)


modele('O26b-lire-dans-un-tableau', 'Reconnaître ce que mesure un nombre dans un test de dépistage : cas 2', 'Trouver les faux positifs ou les faux négatifs dans un tableau.', INVERSION, '2-400',
       [compter('faux positifs', 'fp', ['fn', 'vp', 'vn'], 'Un faux positif a un test positif, mais n\'est pas malade : ligne « Non malades », colonne « Positif ». Il y en a ${{fp}}$.'),
        compter('faux négatifs', 'fn', ['fp', 'vn', 'vp'], 'Un faux négatif a un test négatif, mais est malade : ligne « Malades », colonne « Négatif ». Il y en a ${{fn}}$.')],
       [{'vp': 140, 'fn': 12, 'fp': 55, 'vn': 793}] * 2, delay=45)

# --- Objectif 27 : construire le tableau d'effectifs -----------------------------------------------------------------------------------
H27 = 'Calcule d\'abord les deux groupes, puis applique à chacun son pourcentage.'
TOTAL = 'Tu as pris le pourcentage de tout l\'effectif : il porte sur un seul groupe.'
VARS = [var('p', '1..8'), var('s', '80..98'), var('t', '85..97'), var('vp', 'eval:p*s'), var('fn', 'eval:p*(100-s)'), var('fp', 'eval:(100-p)*(100-t)'), var('vn', 'eval:(100-p)*t')]
CONDS = ['s != t', 's+t != 180', 'fp != vp', 'fp != fn', '100*p != fp', '100*p != 10000-100*t']


def cases(malades, sains, positifs, negatifs, faux):
    """Vrais positifs, faux positifs, total des positifs."""
    return [case('{{vp}}', [err('{{eval:100*s}}', 'Pourcentage pris sur le total', TOTAL), err('{{eval:100*p}}', 'Total de la ligne', 'C\'est l\'effectif total de ce groupe : prends-en le pourcentage.'), err('{{fn}}', 'Autre colonne', 'Tu as compté %s du même groupe.' % negatifs)]),
            case('{{fp}}', [err('{{eval:100*(100-t)}}', 'Pourcentage pris sur le total', TOTAL), err('{{vn}}', 'Autre colonne', faux), err('{{eval:p*(100-t)}}', 'Mauvais groupe', 'Tu as pris le pourcentage du mauvais groupe : il porte sur %s.' % sains)]),
            case('{{eval:vp+fp}}', [err('{{vp}}', 'Une seule ligne', 'Ajoute %s qui viennent de l\'autre groupe.' % positifs), err('{{eval:fn+vn}}', 'Autre colonne', 'C\'est le nombre total : %s.' % negatifs), err('{{eval:100*p}}', 'Total de la ligne', 'C\'est le nombre total : %s.' % malades)])]


ETAPES = ['Les deux groupes : ${{p}}\\,\\%$ de $10\\,000$, soit ${{eval:100*p}}$, et les autres, soit ${{eval:10000-100*p}}$.']
modele('O27a-test-medical', 'Construire le tableau d\'effectifs d\'un test : cas 1', 'Test médical : sensibilité et spécificité données.', INVERSION, '2-400',
       [variation('Une maladie touche ${{p}}\\,\\%$ d\'une population. La sensibilité d\'un test est ${{s}}\\,\\%$ et sa spécificité est ${{t}}\\,\\%$. On imagine $10\\,000$ personnes testées.\n\n' + test(True) + '\n\nComplète le tableau.\n\nMalades au test positif : $?$\n\nNon malades au test positif : $?$\n\nTotal des tests positifs : $?$', VARS,
                  cases('les malades', 'les non malades', 'les tests positifs', 'les tests négatifs', 'Ce sont les non malades au test négatif : la spécificité compte les tests négatifs.'),
                  ETAPES + ['Malades au test positif : ${{s}}\\,\\%$ de ${{eval:100*p}}$, soit ${{vp}}$.', 'Non malades au test positif : $100-{{t}}={{eval:100-t}}$, donc ${{eval:100-t}}\\,\\%$ de ${{eval:10000-100*p}}$, soit ${{fp}}$.', test()], H27, CONDS)],
       [{'p': 2, 's': 95, 't': 90}], delay=180)
MSG = dict(li=('Fraudes', 'Honnêtes'), co=('Alerte', 'Rien'), coin='Achats \\ Logiciel')
modele('O27b-autre-situation', 'Construire le tableau d\'effectifs d\'un test : cas 2', 'Alerte, contrôle : le pourcentage d\'alertes à tort est donné.', INVERSION, '2-400',
       [variation('Une banque estime que ${{p}}\\,\\%$ des achats sont des fraudes. Son logiciel donne l\'alerte pour ${{s}}\\,\\%$ des fraudes, et à tort pour ${{w}}\\,\\%$ des achats honnêtes. On imagine $10\\,000$ achats.\n\n' + test(True, **MSG) + '\n\nComplète le tableau.\n\nFraudes avec alerte : $?$\n\nAchats honnêtes avec alerte : $?$\n\nTotal des alertes : $?$',
                  VARS + [var('w', 'eval:100-t')], cases('les fraudes', 'les achats honnêtes', 'les alertes', 'les achats sans alerte', 'Ce sont les achats honnêtes sans alerte : l\'énoncé donne le pourcentage d\'alertes.'),
                  ETAPES + ['Fraudes avec alerte : ${{s}}\\,\\%$ de ${{eval:100*p}}$, soit ${{vp}}$.', 'Achats honnêtes avec alerte : ${{w}}\\,\\%$ de ${{eval:10000-100*p}}$, soit ${{fp}}$.', test(**MSG)], H27, CONDS),
        variation('Dans un aéroport, ${{p}}\\,\\%$ des valises contiennent un objet interdit. Le portique sonne pour ${{s}}\\,\\%$ de ces valises, et à tort pour ${{w}}\\,\\%$ des autres. On imagine $10\\,000$ valises.\n\n' + test(True, ('Interdites', 'Autorisées'), ('Sonne', 'Rien'), 'Valises \\ Portique') + '\n\nComplète le tableau.\n\nInterdites, le portique sonne : $?$\n\nAutorisées, le portique sonne : $?$\n\nTotal des valises qui sonnent : $?$',
                  VARS + [var('w', 'eval:100-t')], cases('les valises interdites', 'les valises autorisées', 'les valises qui sonnent', 'les valises qui ne sonnent pas', 'Ce sont les valises autorisées qui ne sonnent pas : l\'énoncé donne le pourcentage de celles qui sonnent.'),
                  ETAPES + ['Interdites, le portique sonne : ${{s}}\\,\\%$ de ${{eval:100*p}}$, soit ${{vp}}$.', 'Autorisées, le portique sonne : ${{w}}\\,\\%$ de ${{eval:10000-100*p}}$, soit ${{fp}}$.', test(False, ('Interdites', 'Autorisées'), ('Sonne', 'Rien'), 'Valises \\ Portique')], H27, CONDS)],
       [{'p': 2, 's': 95, 't': 90}, {'p': 3, 's': 90, 't': 94}], delay=180)

# --- Objectif 28 : probabilité d'être malade quand le test est positif -------------------------------------------------------------------
PT = '100*vp/(vp+fp);a1'
SENS = 'C\'est la part des tests positifs parmi les malades : on cherche la part des malades parmi les tests positifs.'
modele('O28b-tableau-donne', 'Calculer la probabilité d\'être malade quand le test est positif : cas 1', 'Le tableau d\'effectifs est donné.', INVERSION, '2-400',
       [variation('Un test de dépistage est essayé sur un groupe de personnes.\n\n' + test() + '\n\nUne personne du groupe a un test positif. La probabilité qu\'elle soit malade est d\'environ $?\\,\\%$ (arrondis au dixième).', ESSAI,
                  [arrondi('{{eval:%s}}' % PT, 1, [err('{{eval:100*vp/(vp+fn);a1}}', 'Sensibilité', SENS), err('{{eval:100*vp/(vp+fn+fp+vn);a1}}', 'Divisé par le total', 'Tu as divisé par toutes les personnes : on sait déjà que le test est positif.'), err('{{eval:100*fp/(vp+fp);a1}}', 'Non malades', 'C\'est la probabilité que la personne ne soit pas malade.')])],
                  ['On sait que le test est positif : on regarde la colonne « Positif », soit ${{vp}}+{{fp}}={{eval:vp+fp}}$ personnes.', '$\\dfrac{ {{vp}} }{ {{eval:vp+fp}} }\\approx{{eval:vp/(vp+fp);a3}}$, soit environ ${{eval:%s}}\\,\\%%$.' % PT],
                  'On sait déjà que le test est positif : quelle colonne regarder ?', ['fp != fn', 'fp != vp'])],
       [{'vp': 140, 'fn': 12, 'fp': 55, 'vn': 793}], delay=90)
FIN = ' (arrondis au dixième).'


def seule(texte, qui, tous):
    return variation(texte, VARS, [arrondi('{{eval:%s}}' % PT, 1, [err('{{s}}', 'Sensibilité', 'Tu as recopié un pourcentage de l\'énoncé : il porte sur un autre groupe.'), err('{{eval:vp/100;a1}}', 'Divisé par le total', 'Tu as divisé par tout l\'effectif : on cherche une part %s seulement.' % tous),
                                                                    err('{{eval:100*fp/(vp+fp);a1}}', 'Contraire', 'C\'est la probabilité du contraire.')])],
                     ['On imagine $10\\,000$ cas : ${{eval:100*p}}$ %s et ${{eval:10000-100*p}}$ autres.' % qui, 'Positifs : ${{s}}\\,\\%$ de ${{eval:100*p}}$, soit ${{vp}}$, et ${{eval:100-t}}\\,\\%$ de ${{eval:10000-100*p}}$, soit ${{fp}}$. En tout : ${{eval:vp+fp}}$.', '$\\dfrac{ {{vp}} }{ {{eval:vp+fp}} }$ : environ ${{eval:' + PT + '}}\\,\\%$.'],
                     'Imagine $10\\,000$ cas et construis le tableau d\'effectifs.', CONDS + ['round(1000*vp/(vp+fp)) != 500', 'round(1000*vp/(vp+fp)) != 10*s'])


modele('O28c-pourcentages-seuls', 'Calculer la probabilité d\'être malade quand le test est positif : cas 2', 'Seuls les pourcentages sont donnés.', INVERSION, '2-400',
       [seule('Une maladie touche ${{p}}\\,\\%$ d\'une population. La sensibilité d\'un test est ${{s}}\\,\\%$ et sa spécificité est ${{t}}\\,\\%$.\n\nUne personne a un test positif. La probabilité qu\'elle soit malade est d\'environ $?\\,\\%$' + FIN, 'malades', 'des tests positifs'),
        seule('${{p}}\\,\\%$ des sportifs d\'une course sont dopés. Le contrôle est positif pour ${{s}}\\,\\%$ des sportifs dopés, et négatif pour ${{t}}\\,\\%$ des autres.\n\nUn sportif a un contrôle positif. La probabilité qu\'il soit dopé est d\'environ $?\\,\\%$' + FIN, 'sportifs dopés', 'des contrôles positifs')],
       [{'p': 2, 's': 95, 't': 90}, {'p': 3, 's': 90, 't': 94}], delay=240)

# --- Objectif 29 : une affirmation confond-elle les deux sens ? ----------------------------------------------------------------------------
AVIS = ['juste : elle dit la même chose que la donnée', 'fausse : elle échange les deux groupes', 'fausse : elle parle de toute la population, et non d\'un seul groupe']
H29 = 'Dans chaque phrase, cherche le groupe dont on prend une part : est-ce le même ?'


def avis(donnee, conclusion, juste, etape, variables):
    m = {0: 'Compare les groupes dont on prend une part : ils ne sont pas les mêmes.', 1: 'Les deux groupes ne sont pas échangés : relis la conclusion.', 2: 'La conclusion parle bien d\'un seul groupe : relis-la.'}
    return qcm('Donnée : « %s »\n\nConclusion d\'un journal : « %s »\n\nCette conclusion est…' % (donnee, conclusion), AVIS, juste, {i: m[i] for i in range(3) if i != juste}, [etape], H29, variables)


Q = [var('q', '70..95')]
modele('O29b-donnee-et-conclusion', 'Dire si une affirmation est juste : cas 1', 'Une donnée, puis une conclusion.', INVERSION, '2-400',
       [avis('${{q}}\\,\\%$ des malades ont un test positif.', '${{q}}\\,\\%$ des personnes au test positif sont malades.', 1, 'La donnée prend une part des malades ; la conclusion, une part des tests positifs. Les deux groupes sont échangés : ce n\'est pas la même probabilité.', Q),
        avis('${{q}}\\,\\%$ des accidents ont lieu près du domicile.', 'Si un accident a lieu, la probabilité que ce soit près du domicile est ${{eval:q/100;d}}$.', 0, 'Les deux phrases prennent une part des accidents : elles disent la même chose.', Q),
        avis('Parmi les abonnés d\'une salle de sport, ${{q}}\\,\\%$ ont moins de $40$ ans.', '${{q}}\\,\\%$ des habitants de la ville sont abonnés et ont moins de $40$ ans.', 2, 'La donnée prend une part des abonnés ; la conclusion, une part de tous les habitants.', Q),
        avis('${{q}}\\,\\%$ des basketteurs professionnels mesurent plus de $1{,}90$ m.', '${{q}}\\,\\%$ des personnes de plus de $1{,}90$ m sont des basketteurs professionnels.', 1, 'La donnée prend une part des basketteurs ; la conclusion, une part des personnes de plus de $1{,}90$ m. Les deux groupes sont échangés.', Q),
        avis('Quand l\'alarme sonne, il y a un vrai cambriolage dans ${{w}}\\,\\%$ des cas.', 'Parmi les fois où l\'alarme sonne, ${{w}}\\,\\%$ correspondent à un cambriolage.', 0, 'Les deux phrases prennent une part des fois où l\'alarme sonne : elles disent la même chose.', [var('w', '5..30')])],
       [{'q': 90}, {'q': 75}, {'q': 80}, {'q': 85}, {'w': 12}], delay=60)

CENT = [var('m', '2..4'), var('x', '7..9'), var('y', '2..6')]
modele('O29c-affirmation-vraie', 'Dire si une affirmation est juste : cas 2', 'Un tableau : choisir l\'affirmation vraie.', INVERSION, '2-400',
       [qcm('Un test de dépistage est essayé sur un groupe de personnes.\n\n' + test() + '\n\nQuelle affirmation est vraie ?',
            ['${{x}}0\\,\\%$ des malades ont un test positif.', '${{x}}0\\,\\%$ des personnes au test positif sont malades.', '${{x}}0\\,\\%$ des personnes testées sont malades et ont un test positif.', '${{x}}0\\,\\%$ des tests positifs sont des faux positifs.'], 0,
            {1: 'Tu as échangé les deux groupes : divise par le nombre de tests positifs pour vérifier.', 2: 'Divise par toutes les personnes testées pour vérifier : la part est bien plus petite.', 3: 'Les faux positifs sont les non malades au test positif : calcule leur part dans la colonne.'},
            ['Il y a ${{vp}}+{{fn}}={{eval:100*m}}$ malades, dont ${{vp}}$ ont un test positif.', '$\\dfrac{ {{vp}} }{ {{eval:100*m}} }={{eval:x/10;d}}$, soit ${{x}}0\\,\\%$ des malades.'], 'Pour chaque phrase, cherche le groupe dont on prend une part : son effectif est le dénominateur.',
            CENT + [var('vp', 'eval:10*m*x'), var('fn', 'eval:100*m-vp'), var('fp', 'eval:100*y'), var('vn', 'eval:2000-100*m-fp')], ['m*x != 10*y'], melanger=True),
        qcm('Un test de dépistage est essayé sur un groupe de personnes.\n\n' + test() + '\n\nQuelle affirmation est vraie ?',
            ['${{x}}0\\,\\%$ des personnes au test positif sont malades.', '${{x}}0\\,\\%$ des malades ont un test positif.', '${{x}}0\\,\\%$ des personnes testées sont malades.', '${{x}}0\\,\\%$ des tests positifs sont des faux positifs.'], 0,
            {1: 'Tu as échangé les deux groupes : divise par le nombre de malades pour vérifier.', 2: 'Divise le nombre de malades par toutes les personnes testées pour vérifier.', 3: 'Les faux positifs sont les non malades au test positif : calcule leur part dans la colonne.'},
            ['Il y a ${{vp}}+{{fp}}={{eval:100*m}}$ tests positifs, dont ${{vp}}$ chez des malades.', '$\\dfrac{ {{vp}} }{ {{eval:100*m}} }={{eval:x/10;d}}$, soit ${{x}}0\\,\\%$ des personnes au test positif.'], 'Pour chaque phrase, cherche le groupe dont on prend une part : son effectif est le dénominateur.',
            [var('m', '2..4'), var('x', '2..4'), var('y', '1..5'), var('vp', 'eval:10*m*x'), var('fp', 'eval:100*m-vp'), var('fn', 'eval:3*y'), var('vn', 'eval:2000-100*m-fn')], melanger=True)],
       [{'m': 3, 'x': 9, 'y': 4}, {'m': 3, 'x': 3, 'y': 3}], delay=75)
