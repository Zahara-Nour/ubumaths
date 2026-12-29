"""Objectifs 23 à 28 de « Raisonner sur les entiers » (2de) : implications et raisonnements. 12 modèles.

Usage, depuis la racine : python3 docs/wip/questions/objectifs-2de-multiples-raisonnements.py
- O23, O24 : toujours les quatre mêmes sortes de propositions (réciproque, contraposée, « si non P, alors non Q », « P et non Q »).
- O25, O27 : mêmes quatre choix dans tous les modèles de l'objectif.
- O26 : toute bonne réponse est acceptée (`rulesSuffice`), les règles viennent de `f98164b1`.
"""
from objectifs_multiples_commun import LOGIQUE, case, choix, err, ev, lot, poser, qcm, spec

IMPL = LOGIQUE + ' > Implication et équivalence'
RAIS = LOGIQUE + ' > Raisonnements'
modele = lot('raisonnements', IMPL)
REEL, ENTIER = 'Soit $x$ un réel. ', 'Soit $n$ un entier naturel. '

# --- 23 et 24. Réciproque et contraposée ----------------------------------------------------------------------------------
M_REC = {1: ('Contraposée', 'C\'est la contraposée : tu as échangé, mais aussi nié les deux parties.'), 2: ('Négations sans échange', 'Tu as nié les deux parties sans les échanger.'),
         3: ('Négation', 'C\'est la négation de l\'implication, pas une implication.')}
M_CON = {1: ('Réciproque', 'C\'est la réciproque : tu as échangé les deux parties sans les nier.'), 2: ('Négations sans échange', 'Tu as nié les deux parties sans les échanger.'),
         3: ('Négation', 'C\'est la négation de l\'implication, pas une implication.')}


def implication(nom, cadre, p, non_p, q, non_q, variables=(), conditions=()):
    rec, con, inv, neg = f'Si {q}, alors {p}.', f'Si {non_q}, alors {non_p}.', f'Si {non_p}, alors {non_q}.', f'{p[0].upper() + p[1:]}, et {non_q}.'
    contra = nom == 'contraposée'
    return qcm(f'{cadre}On considère l\'implication : « si {p}, alors {q} ».\n\nQuelle est sa {nom} ?', [con, rec, inv, neg] if contra else [rec, con, inv, neg], 0, M_CON if contra else M_REC, list(variables),
               ['La contraposée de « si $P$, alors $Q$ » est « si non $Q$, alors non $P$ » : on échange les deux parties et on les nie.' if contra else
                'La réciproque de « si $P$, alors $Q$ » est « si $Q$, alors $P$ » : on échange les deux parties, sans rien nier.', f'Ici : « {(con if contra else rec)[:-1].replace("Si", "si", 1)} ».'],
               'Repère la condition, après « si », et la conclusion, après « alors ». Que faut-il en faire ?', conditions, melanger=True)


T23 = 'Trouver la réciproque d\'une implication : cas %d'
modele('O23a-reciproque-1', T23 % 1, 'Nombres.', '2-214',
       [implication('réciproque', REEL, '$x={{a}}$', '$x\\neq{{a}}$', '$x^2=' + ev('a^2') + '$', '$x^2\\neq' + ev('a^2') + '$', [('a', '2..9')]),
        implication('réciproque', ENTIER, '$n$ est un multiple de ${{A}}$', '$n$ n\'est pas un multiple de ${{A}}$', '$n$ est un multiple de ${{m}}$', '$n$ n\'est pas un multiple de ${{m}}$', [('m', '2..5'), ('c', '2..4'), ('A', 'eval:m*c')]),
        implication('réciproque', REEL, '$x > {{b}}$', '$x\\leqslant{{b}}$', '$x > {{a}}$', '$x\\leqslant{{a}}$', [('a', '1..6'), ('b', '7..12')])], delay=40)
modele('O23b-reciproque-2', T23 % 2, 'Géométrie.', '2-214',
       [implication('réciproque', 'Soit $ABCD$ un quadrilatère. ', '$ABCD$ est un losange', '$ABCD$ n\'est pas un losange', 'ses diagonales sont perpendiculaires', 'ses diagonales ne sont pas perpendiculaires'),
        implication('réciproque', 'Soit $ABC$ un triangle. ', '$ABC$ est équilatéral', '$ABC$ n\'est pas équilatéral', '$ABC$ est isocèle', '$ABC$ n\'est pas isocèle'),
        implication('réciproque', 'Soit $A$, $B$ et $M$ trois points distincts. ', '$M$ est le milieu de $[AB]$', '$M$ n\'est pas le milieu de $[AB]$', '$MA=MB$', '$MA\\neq MB$')], delay=40)
modele('O24-contraposee-geometrie', 'Trouver la contraposée d\'une implication', 'Géométrie.', '2-411',
       [implication('contraposée', 'Soit $ABCD$ un quadrilatère. ', '$ABCD$ est un rectangle', '$ABCD$ n\'est pas un rectangle', 'ses diagonales ont la même longueur', 'ses diagonales n\'ont pas la même longueur'),
        implication('contraposée', 'Soit $ABC$ un triangle. ', '$ABC$ est rectangle en $A$', '$ABC$ n\'est pas rectangle en $A$', '$BC^2=AB^2+AC^2$', '$BC^2\\neq AB^2+AC^2$'),
        implication('contraposée', 'Soit $ABCD$ un quadrilatère. ', '$ABCD$ est un parallélogramme', '$ABCD$ n\'est pas un parallélogramme', '$AB=CD$', '$AB\\neq CD$')], delay=45)

# --- 25. Implication et réciproque, vraies ou fausses ---------------------------------------------------------------------------
C25 = ['L\'implication et sa réciproque sont vraies.', 'L\'implication est vraie, sa réciproque est fausse.', 'L\'implication est fausse, sa réciproque est vraie.', 'L\'implication et sa réciproque sont fausses.']
VALEURS = [(True, True), (True, False), (False, True), (False, False)]


def verite(cadre, p, q, verites, pourquoi, pourquoi_rec, variables, conditions=()):
    juste = VALEURS.index(verites)
    messages = {}
    for i, (a, b) in enumerate(VALEURS):
        if a != verites[0]:
            messages[i] = ('Implication mal jugée', 'L\'implication est ' + ('vraie : chaque fois que la condition est remplie, la conclusion l\'est aussi.' if verites[0] else 'fausse : elle a un contre-exemple.'))
        elif b != verites[1]:
            messages[i] = ('Réciproque mal jugée', 'La réciproque est ' + ('vraie : échange les deux parties et vérifie.' if verites[1] else 'fausse : elle a un contre-exemple.'))
    return qcm(f'{cadre}On considère l\'implication : « si {p}, alors {q} ».\n\nQue peut-on dire de cette implication et de sa réciproque ?', C25, juste, messages, variables,
               [f'L\'implication est {"vraie" if verites[0] else "fausse"} : {pourquoi}', f'La réciproque, « si {q}, alors {p} », est {"vraie" if verites[1] else "fausse"} : {pourquoi_rec}'],
               'Écris la réciproque. Cherche ensuite un contre-exemple à chacune des deux implications.', conditions)


T25 = 'Dire si une implication et sa réciproque sont vraies : cas %d'
MUL = '$n$ est un multiple de '
VM = [('m', '2..6'), ('c', '2..4'), ('A', 'eval:m*c')]
modele('O25a-verite-multiples', T25 % 1, 'Multiples.', '2-214',
       [verite(ENTIER, MUL + '${{A}}$', MUL + '${{m}}$', (True, False), 'si $n={{A}}k$, alors $n={{m}}\\times{{c}}k$.', '${{m}}$ est un multiple de ${{m}}$, mais pas de ${{A}}$.', VM),
        verite(ENTIER, MUL + '${{m}}$', MUL + '${{A}}$', (False, True), '${{m}}$ est un multiple de ${{m}}$, mais pas de ${{A}}$.', 'si $n={{A}}k$, alors $n={{m}}\\times{{c}}k$.', VM),
        verite(ENTIER, MUL + '${{m}}$', '$n+{{A}}$ est un multiple de ${{m}}$', (True, True), 'si $n={{m}}k$, alors $n+{{A}}={{m}}(k+{{c}})$.', 'si $n+{{A}}={{m}}k$, alors $n={{m}}(k-{{c}})$.', VM),
        verite(ENTIER, MUL + '${{a}}$', MUL + '${{b}}$', (False, False), '${{a}}$ est un multiple de ${{a}}$, mais pas de ${{b}}$.', '${{b}}$ est un multiple de ${{b}}$, mais pas de ${{a}}$.', [('a', '4..10'), ('b', '4..10')], ['mod(a,b) != 0', 'mod(b,a) != 0'])],
       combien=1, delay=75, level=2)
modele('O25b-verite-egalites', T25 % 2, 'Égalités et inégalités.', '2-214',
       [verite(REEL, '$x={{a}}$', '$x^2=' + ev('a^2') + '$', (True, False), '${{a}}^2=' + ev('a^2') + '$.', '$(-{{a}})^2=' + ev('a^2') + '$, mais $-{{a}}$ est différent de ${{a}}$.', [('a', '2..9')]),
        verite(REEL, '$x > {{a}}$', '$x > {{b}}$', (False, True), '${{b}}$ est strictement supérieur à ${{a}}$, mais pas à ${{b}}$.', 'un nombre plus grand que ${{b}}$ est aussi plus grand que ${{a}}$.', [('a', '1..6'), ('b', '7..12')]),
        verite(REEL, '${{c}}x=' + ev('a*c') + '$', '$x={{a}}$', (True, True), 'on divise les deux membres par ${{c}}$.', 'on multiplie les deux membres par ${{c}}$.', [('a', '2..9'), ('c', '2..9')]),
        verite(REEL, '$x > -{{a}}$', '$x^2 > ' + ev('a^2') + '$', (False, False), '$0$ est plus grand que $-{{a}}$, mais $0^2$ n\'est pas plus grand que $' + ev('a^2') + '$.', '$(-' + ev('a+1') + ')^2=' + ev('(a+1)^2') + '$ est plus grand que $' + ev('a^2') + '$, mais $-' + ev('a+1') + '$ est plus petit que $-{{a}}$.', [('a', '2..9')])],
       combien=1, delay=75, level=2)

# --- 26. Contre-exemple ------------------------------------------------------------------------------------------------------------
CE = RAIS + ' > contre-exemple'
T26 = 'Donner un contre-exemple : cas %d'


def regle(expression, description):
    return {'type': 'custom', 'expression': expression, 'description': description}


def contre(enonce, variables, juste, regles, etapes, hint, conditions=()):
    """Case jugée par ses règles : les erreurs prévues y sont refusées, c'est la règle qui porte le message."""
    return poser(enonce, variables, [case(juste, rulesSuffice=True, validationRules=regles)], etapes, hint, conditions)


def essais(vi, jeu, justes, fausses):
    return ([spec('autre réponse juste', vi, [x], 'correct', jeu) for x in justes] + [spec('pas un contre-exemple', vi, [x], 'incorrect', jeu) for x in fausses])


PAS = 'Ce nombre n\'est pas un contre-exemple : il vérifie l\'inégalité.'
Q26 = 'La proposition « pour tout réel $x$, %s » est fausse.\n\nUn contre-exemple est $x=?$.'
H26 = 'Cherche un nombre pour lequel c\'est faux : essaie $0$, $1$, $-1$, $2$…'
modele('O26a-contre-exemple-1', T26 % 1, '« Pour tout réel x, … » ; l\'élève écrit le nombre.', '2-212',
       [contre(Q26 % '$x^2\\geqslant{{a}}x$', [('a', '2..9')], '1', [regle('answer^2 < {{a}}*answer', PAS)],
               ['Pour $x=1$ : $x^2=1$ et ${{a}}x={{a}}$. Or $1 < {{a}}$ : l\'inégalité est fausse.', 'Tous les réels strictement compris entre $0$ et ${{a}}$ conviennent.'], H26),
        contre(Q26 % '$x^2\\geqslant-{{a}}x$', [('a', '2..9')], '-1', [regle('answer^2 < -{{a}}*answer', PAS)],
               ['Pour $x=-1$ : $x^2=1$ et $-{{a}}x={{a}}$. Or $1 < {{a}}$ : l\'inégalité est fausse.', 'Tous les réels strictement compris entre $-{{a}}$ et $0$ conviennent.'], H26),
        contre(Q26 % ('$(x+{{a}})^2=x^2+' + ev('a^2') + '$'), [('a', '2..9')], '1', [regle('answer != 0', 'Pour ce nombre, l\'égalité est vraie : ce n\'est pas un contre-exemple.')],
               ['Pour $x=1$ : $(1+{{a}})^2=' + ev('(1+a)^2') + '$, mais $1^2+' + ev('a^2') + '=' + ev('1+a^2') + '$. L\'égalité est fausse.', 'Tous les réels différents de $0$ conviennent.'], H26)], noeud=CE, delay=60,
       en_plus=[*essais(0, {'a': 4}, ['3', '0.5'], ['0', '-1', '4', '6']), *essais(1, {'a': 4}, ['-3'], ['0', '1', '-4']), *essais(2, {'a': 4}, ['-7'], ['0'])])
MULT = [{'type': 'range', 'min': '-1000000', 'max': '1000000', 'inclusive': True}]
H26B = 'Un contre-exemple remplit la condition, mais pas la conclusion.'
modele('O26b-contre-exemple-2', T26 % 2, '« Si…, alors… » sur des entiers ; l\'élève écrit le nombre.', '2-212',
       [contre('La proposition « si un entier $n$ est un multiple de ${{a}}$, alors $n$ est un multiple de ${{b}}$ » est fausse.\n\nUn contre-exemple est $n=?$.', [('a', '3..15'), ('b', '3..10')], '{{a}}',
               [*MULT, {'type': 'multiple', 'base': '{{a}}'}, regle('answer % {{b}} != 0', 'Ce nombre vérifie aussi la conclusion : ce n\'est pas un contre-exemple.')],
               ['${{a}}$ est un multiple de ${{a}}$ : la condition est remplie.', 'Mais ${{a}}$ n\'est pas un multiple de ${{b}}$ : la conclusion est fausse. $n={{a}}$ est un contre-exemple.'], H26B, ['mod(a,b) != 0', 'mod(b,a) != 0']),
        contre('La proposition « si un entier $n$ est un multiple de ${{a}}$, alors $n$ est impair » est fausse.\n\nUn contre-exemple est $n=?$.', [('a', '3|5|7|9|11|13|15')], ev('2*a'),
               [*MULT, {'type': 'multiple', 'base': '{{a}}'}, regle('answer % 2 == 0', 'Ce nombre est impair : la conclusion est vraie pour lui.')],
               ['$' + ev('2*a') + '={{a}}\\times2$ est un multiple de ${{a}}$ : la condition est remplie.', 'Mais $' + ev('2*a') + '$ est pair : la conclusion est fausse. $n=' + ev('2*a') + '$ est un contre-exemple.'], H26B)], noeud=CE, delay=60,
       en_plus=[*essais(0, {'a': 6, 'b': 4}, ['18', '-6'], ['4', '12', '24', '0', '7']), *essais(1, {'a': 5}, ['20', '0', '-10'], ['5', '2', '15', '-5'])])

# --- 27. Choisir le raisonnement --------------------------------------------------------------------------------------------------
C27 = ['donner un exemple', 'donner un contre-exemple', 'démontrer pour un nombre quelconque', 'vérifier sur quelques valeurs']
E27, X27, G27, V27 = 'Exemple', 'Contre-exemple', 'Démonstration générale', 'Quelques valeurs'
T27 = 'Choisir le raisonnement qui convient : cas %d'
IL_EXISTE = {1: (X27, 'La proposition est vraie : elle n\'a pas de contre-exemple.'), 2: (G27, 'La proposition ne parle pas de tous les nombres : un seul qui convient suffit.'), 3: (V27, 'Une seule valeur qui convient suffit : inutile d\'en essayer plusieurs.')}
FAUSSE = {0: (E27, 'Un exemple ne prouve rien quand la proposition parle de tous les nombres.'), 2: (G27, 'La proposition est fausse : on ne peut pas la démontrer.'), 3: (V27, 'Il suffit d\'une seule valeur, mais bien choisie : celle qui rend la proposition fausse.')}
VRAIE = {0: (E27, 'Un exemple ne prouve rien quand la proposition parle de tous les nombres.'), 1: (X27, 'La proposition est vraie : elle n\'a pas de contre-exemple.'), 3: (V27, 'Quelques valeurs ne disent rien de toutes les autres.')}


def raisonner(proposition, juste, messages, variables, etapes):
    return qcm(f'On considère la proposition : « {proposition} »\n\nPour prouver qu\'elle est vraie, ou qu\'elle est fausse, il faut :', C27, juste, messages, variables, etapes,
               'La proposition parle-t-elle de tous les nombres, ou d\'au moins un ? Est-elle vraie ?')


modele('O27a-il-existe-vraie', T27 % 1, '« Il existe », vraie.', '2-212',
       [raisonner('Il existe un réel $x$ tel que $x^2 < {{a}}x$.', 0, IL_EXISTE, [('a', '2..9')], ['Une proposition « il existe » se prouve avec un exemple.', '$x=1$ convient : $1^2=1$ est plus petit que ${{a}}$.']),
        raisonner('Il existe un entier naturel $n$ tel que $n^2={{a}}n+' + ev('a+1') + '$.', 0, IL_EXISTE, [('a', '2..8')], ['Une proposition « il existe » se prouve avec un exemple.', '$n=' + ev('a+1') + '$ convient : $n^2=' + ev('(a+1)^2') + '$ et ${{a}}\\times' + ev('a+1') + '+' + ev('a+1') + '=' + ev('(a+1)^2') + '$.']),
        raisonner('Il existe un entier multiple de ${{a}}$ et de $' + ev('a+1') + '$.', 0, IL_EXISTE, [('a', '4..11')], ['Une proposition « il existe » se prouve avec un exemple.', '$' + ev('a*(a+1)') + '={{a}}\\times' + ev('a+1') + '$ convient.'])], noeud=RAIS, delay=45)
modele('O27b-pour-tout-fausse', T27 % 2, '« Pour tout », fausse.', '2-212',
       [raisonner('Pour tout réel $x$, $x^2\\geqslant{{a}}x$.', 1, FAUSSE, [('a', '2..9')], ['Pour prouver qu\'une proposition « pour tout » est fausse, un contre-exemple suffit.', 'Pour $x=1$ : $1$ est plus petit que ${{a}}$.']),
        raisonner('Pour tout réel $x$, $(x+{{a}})^2=x^2+' + ev('a^2') + '$.', 1, FAUSSE, [('a', '2..9')], ['Pour prouver qu\'une proposition « pour tout » est fausse, un contre-exemple suffit.', 'Pour $x=1$ : $(1+{{a}})^2=' + ev('(1+a)^2') + '$, mais $1+' + ev('a^2') + '=' + ev('1+a^2') + '$.']),
        raisonner('Tout multiple de ${{a}}$ est un multiple de $' + ev('2*a') + '$.', 1, FAUSSE, [('a', '3..9')], ['Pour prouver qu\'une proposition qui parle de tous les nombres est fausse, un contre-exemple suffit.', '${{a}}$ est un multiple de ${{a}}$, mais pas de $' + ev('2*a') + '$.'])], noeud=RAIS, delay=45)
modele('O27c-pour-tout-vraie', T27 % 3, '« Pour tout », vraie.', '2-212',
       [raisonner('Pour tout réel $x$, $(x+{{a}})^2-(x-{{a}})^2=' + ev('4*a') + 'x$.', 2, VRAIE, [('a', '2..9')], ['La proposition parle de tous les réels : on la démontre pour un réel $x$ quelconque.', 'On développe les deux carrés : les $x^2$ et les $' + ev('a^2') + '$ se simplifient, il reste $' + ev('4*a') + 'x$.']),
        raisonner('Pour tout entier $n$, $' + ev('a*b') + 'n+' + ev('a*c') + '$ est un multiple de ${{a}}$.', 2, VRAIE, [('a', '3..9'), ('b', '2..5'), ('c', '1..7')], ['La proposition parle de tous les entiers : on la démontre pour un entier $n$ quelconque.', '$' + ev('a*b') + 'n+' + ev('a*c') + '={{a}}({{b}}n+{{c}})$, et ${{b}}n+{{c}}$ est un entier.']),
        raisonner('La somme de deux multiples de ${{a}}$ est un multiple de ${{a}}$.', 2, VRAIE, [('a', '3..12')], ['La proposition parle de tous les multiples de ${{a}}$ : on la démontre pour deux multiples quelconques, ${{a}}k$ et ${{a}}m$.', '${{a}}k+{{a}}m={{a}}(k+m)$, et $k+m$ est un entier.'])], noeud=RAIS, delay=45)

# --- 28. Disjonction des cas ---------------------------------------------------------------------------------------------------------
DC = RAIS + ' > disjonction de cas'
C28 = ['$n$ est pair, ou $n$ est impair', 'le reste de la division de $n$ par $3$ est $0$, $1$ ou $2$', '$n$ est premier, ou $n$ n\'est pas premier', '$n=0$, ou $n\\neq0$']
PREM, ZERO = ('Premier ou non', 'Savoir qu\'un nombre est premier ou non ne permet pas de l\'écrire avec une lettre.'), ('Zéro ou non', 'Le second cas contient presque tous les entiers : on n\'est pas plus avancé.')


def cas(proposition, juste, message, variables, etapes):
    return qcm(f'On veut démontrer, par disjonction des cas : « {proposition} »\n\nLes cas à distinguer sont :', C28, juste, {1 - juste: message, 2: PREM, 3: ZERO}, variables, etapes,
               'La conclusion parle-t-elle de multiples de $2$, ou de multiples de $3$ ?')


PAR3 = ('Reste par 3', 'La conclusion parle d\'un nombre pair : c\'est la parité qui compte.')
PAR2 = ('Parité', 'La conclusion parle d\'un multiple de 3 : la parité ne dit rien.')
modele('O28a-choisir-les-cas', 'Raisonner par disjonction des cas : cas 1', 'Choisir les cas à distinguer.', '2-216',
       [cas('Pour tout entier naturel $n$, $n^2+{{a}}n$ est pair.', 0, PAR3, [('a', '3|5|7|9')], ['La conclusion porte sur la parité : on distingue $n$ pair, $n=2k$, et $n$ impair, $n=2k+1$.', 'Ces deux cas couvrent tous les entiers naturels.']),
        cas('Pour tout entier naturel $n$, $n(n+1)(n+2)$ est un multiple de $3$.', 1, PAR2, [], ['La conclusion porte sur les multiples de $3$ : on distingue $n=3k$, $n=3k+1$ et $n=3k+2$.', 'Dans chaque cas, un des trois facteurs est un multiple de $3$.']),
        cas('Pour tout entier naturel $n$, $n(n+{{a}})+' + ev('2*c') + '$ est pair.', 0, PAR3, [('a', '1|3|5'), ('c', '1..9')], ['La conclusion porte sur la parité : on distingue $n$ pair, $n=2k$, et $n$ impair, $n=2k+1$.', 'Ces deux cas couvrent tous les entiers naturels.']),
        cas('Pour tout entier naturel $n$, $n(n+' + ev('3*a+1') + ')(n+' + ev('3*b+2') + ')$ est un multiple de $3$.', 1, PAR2, [('a', '1..3'), ('b', '0..3')], ['La conclusion porte sur les multiples de $3$ : on distingue $n=3k$, $n=3k+1$ et $n=3k+2$.', 'Dans chaque cas, un des trois facteurs est un multiple de $3$.'])],
       combien=1, noeud=DC, delay=50)
U = {'pattern': 'u'}
FIN28 = choix(['tout entier est pair ou impair', 'un des deux cas suffit', '$n$ et $n{{s}}{{a}}$ sont tous les deux pairs', 'on a vérifié deux exemples'])


def deux_cas(signe):
    reste = ev('(a+1)/2') if signe == '+' else ev('(a-1)/2')
    somme = ev('a+1') if signe == '+' else ev('a-1')
    produit = f'n(n{signe}{{{{a}}}})'
    return poser(f'On veut démontrer que, pour tout entier $n$, ${produit}$ est pair. Complète.\n\n**Premier cas** : $n$ est pair, $n=2k$.\n\n${produit}=2k(2k{signe}{{{{a}}}})$, donc\n\n${produit}=2\\times\\left(?\\right)$\n\n'
                 f'**Second cas** : $n$ est impair, $n=2k+1$.\n\n${produit}=(2k+1)(2k{signe}{somme})$, donc\n\n${produit}=2\\times\\left(?\\right)$\n\nLa démonstration est complète, car :\n\n' + FIN28.replace('{{s}}', signe), [('a', '5|7|9|11')],
                 [case(f'k(2k{signe}{{{{a}}}})', [err(f'2k(2k{signe}{{{{a}}}})', 'Rien divisé par 2', 'Le facteur 2 est déjà devant la parenthèse : ne le laisse pas dedans.'), err(f'2k{signe}{{{{a}}}}', 'Facteur k perdu', 'Il reste un facteur devant la parenthèse.')], U),
                  case(f'(2k+1)(k{signe}{reste})', [err(f'(2k+1)(2k{signe}{somme})', 'Rien divisé par 2', 'Le facteur 2 est déjà devant la parenthèse : ne le laisse pas dedans.'), err(f'k{signe}{reste}', 'Facteur impair perdu', 'Il reste aussi le premier facteur.')], U),
                  case('0', [err('1', 'Un seul cas', 'Un seul cas ne traite que la moitié des entiers.'), err('2', 'Deux facteurs pairs', 'Un des deux est pair, l\'autre est impair.'), err('3', 'Deux exemples', 'Avec la lettre, chaque cas traite une infinité d\'entiers : ce ne sont pas des exemples.')])],
                 [f'Premier cas : $2k(2k{signe}{{{{a}}}})=2\\times k(2k{signe}{{{{a}}}})$.', f'Second cas : $2k{signe}{somme}=2(k{signe}{reste})$, donc le produit est égal à $2\\times(2k+1)(k{signe}{reste})$.', 'Tout entier est pair ou impair : les deux cas couvrent tous les entiers.'],
                 'Dans chaque produit, un des facteurs contient $2$ : sors ce $2$, et garde tout le reste.')


modele('O28b-completer-les-cas', 'Raisonner par disjonction des cas : cas 2', 'Compléter les deux cas.', '2-216', [deux_cas('+'), deux_cas('-')], noeud=DC, delay=150, level=2)
