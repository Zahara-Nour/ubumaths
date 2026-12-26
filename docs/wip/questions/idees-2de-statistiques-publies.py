"""Ajoute les variations validées à sept modèles publiés, exportés de prod dans
scripts/questions/idees-2de-statistiques-publies/ (chantier idees-2de-statistiques).

Phase 0 du 2026-11-29 (validée en bloc par David, journal docs/wip/idees-2de-statistiques-progress.md) :
- F1 → 7a56029d « Lire un polygone des fréquences cumulées » (2de, 2-480) : lire Q1 ou Q3 ; lire
  l'écart interquartile. Les fréquences cumulées passent par 25 % et 75 % sur un SOMMET du polygone :
  la lecture est exacte (pas de tolérance à inventer).
- F2 → 6b2b7055 « Comparer deux séries : médiane et écart interquartile » (2de, 2-483) : écart
  interquartile d'une série donnée en tableau d'effectifs (convention de 3e, c4-2 : Q1 = plus petite
  valeur dont l'effectif cumulé atteint le quart de l'effectif total).
- F3 → ef92701a « Écart type d'une série » (2de, 2-370) : série en tableau d'effectifs, moyenne à
  calculer, écart type exact. Jamais la variance demandée (hors bornes de 2de).
- F4 → 6acde723 « Effectifs cumulés croissants » (3e, 3-028) : « moins de k » (inégalité stricte).
- F5 → 4604b429 « Calculer une étendue » (4e, 4-041) : étendue lue sur une courbe de données.
- F6 → 593cb70b « Lire un diagramme circulaire » (5e, 5-111) : de l'angle d'un secteur au pourcentage.
- F7 → b73677c8 « Comparer deux séries sur leurs boîtes à moustaches » (2de, 2-484) : Q3 de l'une face
  à la médiane de l'autre.

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case choix ne porte pas d'erreurs prévues (questions.md).

Le hasard est construit, pas filtré, quand c'est possible. Le script repart du contenu de prod
(variations et specs d'origine, comptées dans ORIGINE) : le relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-2de-statistiques-publies.py scripts/questions/idees-2de-statistiques-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'7a56029d': (2, 4), '6b2b7055': (2, 4), 'ef92701a': (3, 7), '6acde723': (3, 7),
           '4604b429': (3, 7), '593cb70b': (2, 6), 'b73677c8': (3, 6)}


def spec(desc, vi, variables_, status, answers, message=None):
    attendu = {'status': status}
    if message is not None:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def erreur(reponse, message, label):
    return {'answer': reponse, 'message': message, 'label': label}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'blanks': blanks, 'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon(v, textes, k=0):
    """`{{if:v==0|…|{{if:v==1|…|…}}}}` : le texte numéro v."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def sel(v, valeurs, depart=0):
    """Expression qui vaut valeurs[k] quand v == depart + k (pour une variable `eval:`)."""
    return '+'.join(f'({x})*(1-min(abs({v}-{depart + k}),1))' for k, x in enumerate(valeurs))


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, melanger=True):
    tete = [] if melanger else ['melanger: non']
    return bloc('choix', *tete, *['- ' + o for o in options])


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# =============================================================================================
# F1 — 7a56029d (2 variations d'origine : indices 2 et 3 ajoutés)
# =============================================================================================
# Cinq classes [x0 + k·h ; x0 + (k+1)·h[, 100 appels. Les fréquences cumulées F1 < F2 < F3 < F4
# (multiples de 5) valent 25 au sommet q (1 ou 2) et 75 au sommet r (3 ou 4) :
#   (q, r) = (1, 3) : 25, 25 + 5b, 75, 75 + 5c
#   (1, 4) : 25, 25 + 5b, 25 + 5b + 5b2, 75      (b 1..4, b2 1..5 : F3 ⩽ 70)
#   (2, 3) : 5a, 25, 75, 75 + 5c
#   (2, 4) : 5a, 25, 25 + 5b, 75
# Q1 = x0 + q·h, Q3 = x0 + r·h, écart interquartile (r − q)·h : h, 2h ou 3h.
F1_VARS = [
    var('x0', '0|10|20|30|40'), var('h', '5|10|20'),
    var('q', '1..2'), var('r', '3..4'),
    var('a', '1..4'), var('b', '1..4'), var('b2', '1..5'), var('c', '1..4'),
    var('F1', '{{if:q==1|25|{{eval:5*a}}}}'),
    var('F2', '{{if:q==2|25|{{eval:25+5*b}}}}'),
    var('F3', '{{if:r==3|75|{{if:q==1|{{eval:25+5*b+5*b2}}|{{eval:25+5*b}}}}}}'),
    var('F4', '{{if:r==4|75|{{eval:75+5*c}}}}'),
    var('n1', 'eval:F1'), var('n2', 'eval:F2-F1'), var('n3', 'eval:F3-F2'),
    var('n4', 'eval:F4-F3'), var('n5', 'eval:100-F4'),
    var('Q1', 'eval:(x0)+(q)*(h)'), var('Q3', 'eval:(x0)+(r)*(h)'),
    var('ME', 'eval:(x0)+(q+1)*(h)'),
]


def polygone(lecture=None):
    lignes = ['axes: Durée (min) ; Fréquence cumulée']
    if lecture:
        lignes.append('lecture: ' + lecture)
    for k in range(5):
        lignes.append('[{{eval:(x0)+' + str(k) + '*(h)}} ; {{eval:(x0)+' + str(k + 1) + '*(h)}}[ = {{n'
                      + str(k + 1) + '}}')
    lignes.append('description: Polygone des fréquences cumulées croissantes de cinq classes.')
    return bloc('frequences-cumulees', *lignes)


INTRO_F1 = ('On a relevé la durée (en minutes) de $100$ appels téléphoniques. Voici le polygone des '
            'fréquences cumulées croissantes.\n\n')

# (2) Q1 ou Q3, tiré par g
MSG_F1_50 = 'Tu as lu la médiane, à $50\\,\\%$. Le quartile demandé se lit à {{if:g==0|$25\\,\\%$|$75\\,\\%$}}.'
MSG_F1_AUTRE = 'Tu as lu l\'autre quartile : {{if:g==0|$Q_1$ se lit à $25\\,\\%$|$Q_3$ se lit à $75\\,\\%$}}.'
MSG_F1_FREQ = ('Tu as donné une fréquence cumulée. Le quartile est une durée : lis-le sur l\'axe '
               'horizontal.')
F1_A = variation(
    INTRO_F1 + polygone() + '\n\nLis le {{if:g==0|premier quartile $Q_1$|troisième quartile $Q_3$}} '
    'de la durée des appels.\n\n{{if:g==0|$Q_1$|$Q_3$}} : $?$ minutes',
    F1_VARS + [var('g', '0..1'), var('X', 'eval:(1-g)*(Q1)+(g)*(Q3)'),
               var('Y', 'eval:(g)*(Q1)+(1-g)*(Q3)'), var('P', 'eval:25+50*g')],
    [case('{{X}}', [
        erreur('{{ME}}', MSG_F1_50, 'Médiane lue à 50 % au lieu du quartile'),
        erreur('{{Y}}', MSG_F1_AUTRE, 'L\'autre quartile'),
        erreur('{{P}}', MSG_F1_FREQ, 'La fréquence cumulée (25 ou 75) au lieu de la durée'),
    ])],
    ['{{if:g==0|$Q_1$|$Q_3$}} est l\'abscisse du point du polygone d\'ordonnée '
     '{{if:g==0|$25\\,\\%$|$75\\,\\%$}} : au moins {{if:g==0|un quart|trois quarts}} des appels ont '
     'duré moins longtemps.',
     polygone('quartiles'),
     'On lit $' + couleur('{{X}}') + '$ minutes.'],
    'Pars de {{if:g==0|$25\\,\\%$|$75\\,\\%$}} sur l\'axe vertical, va jusqu\'au polygone, puis descends '
    'lire la durée sur l\'axe horizontal.',
)
V_F1_13 = {'x0': '10', 'h': '10', 'q': '1', 'r': '3', 'a': '1', 'b': '3', 'b2': '1', 'c': '2'}
V_F1_24 = {'x0': '0', 'h': '5', 'q': '2', 'r': '4', 'a': '2', 'b': '4', 'b2': '1', 'c': '1'}
SPECS_F1_A = [
    spec('(1, 3), h = 10, Q1 : 20', 2, {**V_F1_13, 'g': '0'}, 'correct', ['20']),
    spec('Erreur : la médiane (30)', 2, {**V_F1_13, 'g': '0'}, 'incorrect', ['30'],
         'Tu as lu la médiane, à $50\\,\\%$. Le quartile demandé se lit à $25\\,\\%$.'),
    spec('Erreur : Q3 (40) au lieu de Q1', 2, {**V_F1_13, 'g': '0'}, 'incorrect', ['40'],
         'Tu as lu l\'autre quartile : $Q_1$ se lit à $25\\,\\%$.'),
    spec('Erreur : 25 (la fréquence)', 2, {**V_F1_13, 'g': '0'}, 'incorrect', ['25'], MSG_F1_FREQ),
    spec('(2, 4), h = 5, Q3 : 20', 2, {**V_F1_24, 'g': '1'}, 'correct', ['20']),
    spec('Erreur : 75 (la fréquence)', 2, {**V_F1_24, 'g': '1'}, 'incorrect', ['75'], MSG_F1_FREQ),
    spec('Erreur : Q1 (10) au lieu de Q3', 2, {**V_F1_24, 'g': '1'}, 'incorrect', ['10'],
         'Tu as lu l\'autre quartile : $Q_3$ se lit à $75\\,\\%$.'),
]

# (3) l'écart interquartile, une case
MSG_F1_Q3 = 'Tu as donné $Q_3$. L\'écart interquartile est la différence $Q_3 - Q_1$.'
MSG_F1_SOMME = 'Tu as additionné $Q_1$ et $Q_3$. L\'écart interquartile est leur différence $Q_3 - Q_1$.'
MSG_F1_50B = ('Tu as donné l\'écart des fréquences cumulées ($75 - 25$). L\'écart interquartile est '
              'une durée : la différence des deux quartiles, lus sur l\'axe horizontal.')
F1_B = variation(
    INTRO_F1 + polygone() + '\n\nLis le premier quartile $Q_1$ et le troisième quartile $Q_3$ de la '
    'durée des appels, puis donne l\'écart interquartile.\n\nÉcart interquartile : $?$ minutes',
    F1_VARS + [var('E', 'eval:(Q3)-(Q1)'), var('S', 'eval:(Q3)+(Q1)')],
    [case('{{E}}', [
        erreur('{{Q3}}', MSG_F1_Q3, '$Q_3$ seul'),
        erreur('{{S}}', MSG_F1_SOMME, 'Somme des quartiles'),
        erreur('50', MSG_F1_50B, 'Écart des fréquences (50) au lieu des durées'),
    ])],
    ['$Q_1$ se lit à $25\\,\\%$ et $Q_3$ à $75\\,\\%$ :',
     polygone('quartiles'),
     '$Q_1 = {{Q1}}$ et $Q_3 = {{Q3}}$, donc l\'écart interquartile vaut $Q_3 - Q_1 = {{Q3}} - {{Q1}} = '
     + couleur('{{E}}') + '$ minutes.'],
    'Lis $Q_1$ à $25\\,\\%$ et $Q_3$ à $75\\,\\%$ sur l\'axe vertical, puis fais la différence des deux '
    'durées.',
    conditions=['E != 50'],
)
SPECS_F1_B = [
    spec('(1, 3), h = 10 : 40 − 20 = 20', 3, V_F1_13, 'correct', ['20']),
    spec('Erreur : Q3 seul (40)', 3, V_F1_13, 'incorrect', ['40'], MSG_F1_Q3),
    spec('Erreur : Q1 + Q3 (60)', 3, V_F1_13, 'incorrect', ['60'], MSG_F1_SOMME),
    spec('Erreur : 75 − 25 = 50', 3, V_F1_13, 'incorrect', ['50'], MSG_F1_50B),
    spec('(2, 4), h = 5 : 20 − 10 = 10', 3, V_F1_24, 'correct', ['10']),
    spec('(1, 4), h = 20, x0 = 40 : 120 − 60 = 60', 3,
         {'x0': '40', 'h': '20', 'q': '1', 'r': '4', 'a': '1', 'b': '2', 'b2': '3', 'c': '1'}, 'correct',
         ['60']),
]
ajouter('7a56029d', [F1_A, F1_B], SPECS_F1_A + SPECS_F1_B)


# =============================================================================================
# F2 — 6b2b7055 (2 variations d'origine : indice 2 ajouté)
# =============================================================================================
# Durées de trajet v_k = d + s·k (k = 0..6), effectifs en cloche. Q1 et Q3 par la convention de 3e :
# indice de Q1 = nombre d'effectifs cumulés C_k strictement plus petits que N/4, soit
# Σ [4·C_k < N] (indicatrice entière min(1, max(0, N − 4·C_k))) ; de même pour Q3 avec 3N.
EFF = [('0', '1..4'), ('1', '3..7'), ('2', '5..10'), ('3', '6..12'), ('4', '5..10'), ('5', '3..7'),
       ('6', '1..4')]
F2_VARS = [var('d', '5|10|15'), var('s', '5')]
F2_VARS += [var('n' + k, e) for k, e in EFF]
for k in range(7):
    F2_VARS.append(var('C' + str(k), 'eval:' + '+'.join('n' + str(j) for j in range(k + 1))))
F2_VARS += [var('N', 'eval:C6')]
F2_VARS += [
    var('i1', 'eval:' + '+'.join(f'min(1,max(0,N-4*C{k}))' for k in range(6))),
    var('i3', 'eval:' + '+'.join(f'min(1,max(0,3*N-4*C{k}))' for k in range(6))),
    var('Q1', 'eval:d+s*i1'), var('Q3', 'eval:d+s*i3'), var('E', 'eval:Q3-Q1'),
    var('ET', 'eval:6*s'), var('R', 'eval:Q3+Q1'),
]
MSG_F2_ET = ('Tu as calculé l\'étendue (plus grande valeur moins plus petite). L\'écart interquartile '
             'est $Q_3 - Q_1$.')
MSG_F2_Q3 = 'Tu as donné $Q_3$. L\'écart interquartile est la différence $Q_3 - Q_1$.'
MSG_F2_R = 'Tu as additionné $Q_1$ et $Q_3$. L\'écart interquartile est leur différence $Q_3 - Q_1$.'
LIGNE_VALEURS = ['{{eval:d+s*' + str(k) + '}} = {{n' + str(k) + '}}' for k in range(7)]
F2 = variation(
    'On a relevé la durée (en minutes) du trajet entre le domicile et le lycée des élèves de 2de.\n\n'
    + bloc('effectifs', 'titre: Durée du trajet (min)', *LIGNE_VALEURS, 'lignes: effectifs')
    + '\n\nCalcule l\'écart interquartile de cette série.\n\nÉcart interquartile : $?$ minutes',
    F2_VARS,
    [case('{{E}}', [
        erreur('{{ET}}', MSG_F2_ET, 'Étendue au lieu de l\'écart interquartile'),
        erreur('{{Q3}}', MSG_F2_Q3, '$Q_3$ seul'),
        erreur('{{R}}', MSG_F2_R, 'Somme des quartiles'),
    ])],
    ['L\'effectif total est $N = {{N}}$. On calcule les effectifs cumulés croissants :\n\n'
     + bloc('effectifs', 'titre: Durée du trajet (min)', *LIGNE_VALEURS,
            'lignes: effectifs ; effectifs cumulés'),
     '$\\dfrac{N}{4} = \\dfrac{{{N}}}{4} = {{eval:N/4}}$ : $Q_1$ est la plus petite valeur dont l\'effectif '
     'cumulé atteint ${{eval:N/4}}$, soit $Q_1 = {{Q1}}$.',
     '$\\dfrac{3N}{4} = {{eval:3*N/4}}$ : $Q_3$ est la plus petite valeur dont l\'effectif cumulé atteint '
     '${{eval:3*N/4}}$, soit $Q_3 = {{Q3}}$.',
     'Écart interquartile : $Q_3 - Q_1 = {{Q3}} - {{Q1}} = ' + couleur('{{E}}') + '$ minutes.'],
    'Calcule les effectifs cumulés : $Q_1$ est la première valeur dont l\'effectif cumulé atteint le quart '
    'de l\'effectif total, $Q_3$ les trois quarts.',
)
# n = 2, 5, 7, 9, 6, 4, 2 : N = 35, C = 2, 7, 14, 23, 29, 33, 35 ; N/4 = 8,75 → Q1 = v2 ;
# 3N/4 = 26,25 → Q3 = v4. d = 10 : Q1 = 20, Q3 = 30, E = 10.
V_F2 = {'d': '10', 's': '5', 'n0': '2', 'n1': '5', 'n2': '7', 'n3': '9', 'n4': '6', 'n5': '4', 'n6': '2'}
# n = 4, 7, 10, 12, 5, 3, 1 : N = 42, C = 4, 11, 21, 33, 38, 41, 42 ; N/4 = 10,5 → Q1 = v1 ;
# 3N/4 = 31,5 → Q3 = v3. d = 5 : Q1 = 10, Q3 = 20, E = 10.
V_F2_B = {'d': '5', 's': '5', 'n0': '4', 'n1': '7', 'n2': '10', 'n3': '12', 'n4': '5', 'n5': '3', 'n6': '1'}
# n = 1, 3, 5, 6, 10, 7, 4 : N = 36, C = 1, 4, 9, 15, 25, 32, 36 ; N/4 = 9 → Q1 = v2 (C2 = 9) ;
# 3N/4 = 27 → Q3 = v5. d = 15 : Q1 = 25, Q3 = 40, E = 15.
V_F2_C = {'d': '15', 's': '5', 'n0': '1', 'n1': '3', 'n2': '5', 'n3': '6', 'n4': '10', 'n5': '7', 'n6': '4'}
SPECS_F2 = [
    spec('N = 35 : 30 − 20 = 10', 2, V_F2, 'correct', ['10']),
    spec('Erreur : étendue (30)', 2, V_F2, 'incorrect', ['30'], MSG_F2_ET),
    spec('Erreur : Q3 seul (30) — même valeur que l\'étendue', 2, V_F2_B, 'incorrect', ['20'], MSG_F2_Q3),
    spec('Erreur : Q1 + Q3 (50)', 2, V_F2, 'incorrect', ['50'], MSG_F2_R),
    spec('N = 42 : 20 − 10 = 10', 2, V_F2_B, 'correct', ['10']),
    spec('N = 36, effectif cumulé égal à N/4 : 40 − 25 = 15', 2, V_F2_C, 'correct', ['15']),
]
ajouter('6b2b7055', [F2], SPECS_F2)


# =============================================================================================
# F3 — ef92701a (3 variations d'origine : indice 3 ajouté)
# =============================================================================================
# Valeurs c − 2p, c − p, c, c + p, c + 2p, effectifs symétriques (e2, e1, e0, e1, e2) : moyenne c.
# Variance p²(8e2 + 2e1)/N. Deux familles à écart type exact :
#   f = 0 : (1, k, 6, k, 1), k de 1 à 6, N = 8 + 2k : variance p², écart type p ;
#   f = 1 : (10, 5, 10, 5, 10), N = 40 : variance 2,25p², écart type 1,5p.
# p ∈ {2, 3} : la variance n'est jamais égale à l'écart type. c de 8 à 14 : notes de 2 à 20.
F3_VARS = [
    var('f', '0..1'), var('k', '1..6'), var('c', '8..14'), var('p', '2..3'),
    var('e2', 'eval:1+9*f'), var('e1', 'eval:(1-f)*k+5*f'), var('e0', 'eval:6+4*f'),
    var('N', 'eval:2*e2+2*e1+e0'),
    var('S', 'eval:(1-f)*p+1.5*f*p'), var('V', 'eval:S*S'),
    var('D', 'eval:2*p'),
    var('SC', 'eval:e2*4*p*p*2+e1*p*p*2'),
]
VAL = ['c-2*p', 'c-p', 'c', 'c+p', 'c+2*p']
EFF3 = ['e2', 'e1', 'e0', 'e1', 'e2']
LIGNES_F3 = ['{{eval:' + v + '}} = {{' + e + '}}' for v, e in zip(VAL, EFF3)]
MSG_F3_V = 'Tu as donné la variance. L\'écart type est sa racine carrée.'
MSG_F3_M = 'Tu as donné la moyenne. L\'écart type mesure la dispersion des valeurs autour d\'elle.'
MSG_F3_D = ('Tu as donné le plus grand écart à la moyenne. L\'écart type est la racine de la moyenne '
            'des carrés des écarts, chaque valeur comptée autant de fois que son effectif.')
F3 = variation(
    'Voici les notes (sur $20$) obtenues par les élèves d\'une classe à un contrôle.\n\n'
    + bloc('effectifs', 'titre: Note', *LIGNES_F3, 'lignes: effectifs')
    + '\n\nCalcule la moyenne de cette série, puis son écart type.\n\n$\\sigma = ?$',
    F3_VARS,
    [case('{{S}}', [
        erreur('{{V}}', MSG_F3_V, 'Variance au lieu de l\'écart type'),
        erreur('{{c}}', MSG_F3_M, 'La moyenne'),
        erreur('{{D}}', MSG_F3_D, 'Le plus grand écart à la moyenne'),
    ])],
    ['**Moyenne.** L\'effectif total est $N = {{N}}$. Les effectifs sont symétriques autour de ${{c}}$ : '
     '$\\bar{x} = \\dfrac{' + ' + '.join('{{' + e + '}} \\times {{eval:' + v + '}}' for v, e in zip(VAL, EFF3))
     + '}{{{N}}} = {{c}}$.',
     '**Écarts à la moyenne.** Ils valent $-{{D}}$, $-{{p}}$, $0$, ${{p}}$ et ${{D}}$ ; leurs carrés '
     '${{eval:D*D}}$, ${{eval:p*p}}$, $0$, ${{eval:p*p}}$ et ${{eval:D*D}}$.',
     '**Variance.** $V = \\dfrac{{{e2}} \\times {{eval:D*D}} + {{e1}} \\times {{eval:p*p}} + {{e0}} \\times 0 '
     '+ {{e1}} \\times {{eval:p*p}} + {{e2}} \\times {{eval:D*D}}}{{{N}}} = \\dfrac{{{SC}}}{{{N}}} = {{V}}$.',
     '**Écart type.** $\\sigma = \\sqrt{V} = \\sqrt{{{V}}} = ' + couleur('{{S}}') + '$.'],
    'Commence par la moyenne. Ensuite, fais la moyenne des carrés des écarts à la moyenne, en comptant '
    'chaque note autant de fois que son effectif ; l\'écart type est sa racine carrée.',
)
SPECS_F3 = [
    spec('f = 0, k = 3, c = 12, p = 2 : σ = 2', 3, {'f': '0', 'k': '3', 'c': '12', 'p': '2'}, 'correct',
         ['2']),
    spec('Erreur : la variance (4)', 3, {'f': '0', 'k': '3', 'c': '12', 'p': '2'}, 'incorrect', ['4'],
         MSG_F3_V),
    spec('Erreur : la moyenne (12)', 3, {'f': '0', 'k': '3', 'c': '12', 'p': '2'}, 'incorrect', ['12'],
         MSG_F3_M),
    spec('Erreur : le plus grand écart (4) — même valeur que la variance', 3,
         {'f': '0', 'k': '3', 'c': '12', 'p': '3'}, 'incorrect', ['6'], MSG_F3_D),
    spec('f = 1, c = 10, p = 3 : σ = 4,5', 3, {'f': '1', 'k': '1', 'c': '10', 'p': '3'}, 'correct',
         ['4,5']),
    spec('f = 1, c = 10, p = 3 : 4.5 accepté', 3, {'f': '1', 'k': '1', 'c': '10', 'p': '3'}, 'correct',
         ['4.5']),
    spec('Erreur : variance 20,25', 3, {'f': '1', 'k': '1', 'c': '10', 'p': '3'}, 'incorrect', ['20,25'],
         MSG_F3_V),
    spec('f = 1, p = 2 : σ = 3', 3, {'f': '1', 'k': '1', 'c': '14', 'p': '2'}, 'correct', ['3']),
]
ajouter('ef92701a', [F3], SPECS_F3)


# =============================================================================================
# F4 — 6acde723 (3 variations d'origine : indice 3 ajouté)
# =============================================================================================
# « Moins de k livres » (k de 2 à 4) : au plus k − 1, l'effectif cumulé de k − 1.
F4_VARS = [var('n' + str(i), '2..12') for i in range(6)]
F4_VARS += [var('C' + str(i), 'eval:' + '+'.join('n' + str(j) for j in range(i + 1))) for i in range(6)]
F4_VARS += [
    var('N', 'eval:C5'), var('k', '2..4'),
    var('A', 'eval:' + sel('k', ['C1', 'C2', 'C3'], 2)),
    var('B', 'eval:' + sel('k', ['C2', 'C3', 'C4'], 2)),
    var('U', 'eval:' + sel('k', ['n1', 'n2', 'n3'], 2)),
    var('Z', 'eval:N-A'),
]
MSG_F4_B = ('Tu as compté les élèves qui ont lu au plus ${{k}}$ livres. « Moins de ${{k}}$ » exclut ceux '
            'qui en ont lu exactement ${{k}}$.')
MSG_F4_U = ('Tu as compté seulement les élèves qui ont lu ${{eval:k-1}}$ livres. « Moins de ${{k}}$ », '
            'c\'est $0$, $1$, … jusqu\'à ${{eval:k-1}}$ livres.')
MSG_F4_Z = 'Tu as compté les élèves qui ont lu au moins ${{k}}$ livres, le contraire de la question.'
F4 = variation(
    'On a demandé aux élèves d\'un collège combien de livres ils ont lus pendant les vacances.\n\n'
    + bloc('effectifs', 'titre: Nombre de livres lus', *['{} = {{{{n{}}}}}'.format(i, i) for i in range(6)],
           'lignes: effectifs ; effectifs cumulés')
    + '\n\nCombien d\'élèves ont lu **moins de** ${{k}}$ livres ?\n\n$?$',
    F4_VARS,
    [case('{{A}}', [
        erreur('{{B}}', MSG_F4_B, 'Au plus k au lieu de moins de k'),
        erreur('{{U}}', MSG_F4_U, 'Effectif de k − 1 seul'),
        erreur('{{Z}}', MSG_F4_Z, 'Le complément (au moins k)'),
    ])],
    ['« Moins de ${{k}}$ » : strictement moins de ${{k}}$, donc **au plus** ${{eval:k-1}}$ livres '
     '(${{k}}$ est exclu).',
     'On lit l\'effectif cumulé de ${{eval:k-1}}$ : $' + couleur('{{A}}') + '$ élèves.'],
    '« Moins de ${{k}}$ » ne compte pas ceux qui en ont lu exactement ${{k}}$ : quelle valeur de la ligne '
    'des effectifs cumulés faut-il lire ?',
    conditions=['N != 2*A'],
)
V_F4 = {'n0': '3', 'n1': '5', 'n2': '7', 'n3': '4', 'n4': '2', 'n5': '6', 'k': '3'}
SPECS_F4 = [
    spec('Moins de 3 : C2 = 15', 3, V_F4, 'correct', ['15']),
    spec('Erreur : au plus 3 (19)', 3, V_F4, 'incorrect', ['19'],
         'Tu as compté les élèves qui ont lu au plus $3$ livres. « Moins de $3$ » exclut ceux qui en ont '
         'lu exactement $3$.'),
    spec('Erreur : 2 livres seulement (7)', 3, V_F4, 'incorrect', ['7'],
         'Tu as compté seulement les élèves qui ont lu $2$ livres. « Moins de $3$ », c\'est $0$, $1$, … '
         'jusqu\'à $2$ livres.'),
    spec('Erreur : au moins 3 (12)', 3, V_F4, 'incorrect', ['12'],
         'Tu as compté les élèves qui ont lu au moins $3$ livres, le contraire de la question.'),
    spec('Moins de 2 : C1 = 8', 3, {**V_F4, 'k': '2'}, 'correct', ['8']),
    spec('Moins de 4 : C3 = 19', 3, {**V_F4, 'k': '4'}, 'correct', ['19']),
]
ajouter('6acde723', [F4], SPECS_F4)


# =============================================================================================
# F5 — 4604b429 (3 variations d'origine : indice 3 ajouté)
# =============================================================================================
# Températures relevées de 6 h à 18 h toutes les 2 h : montée jusqu'à 14 h, puis descente.
# t5 (14 h) est le maximum ; le minimum est t1 (6 h) ou t7 (18 h). Valeurs entières de −5 à 16 °C.
F5_VARS = [
    var('t1', '-5..4'), var('u2', '1..3'), var('u3', '2..4'), var('u4', '1..3'), var('u5', '0..2'),
    var('u6', '1..3'), var('u7', '2..4'),
    var('t2', 'eval:t1+u2'), var('t3', 'eval:t2+u3'), var('t4', 'eval:t3+u4'), var('t5', 'eval:t4+u5'),
    var('t6', 'eval:t5-u6'), var('t7', 'eval:t6-u7'),
    var('M', 'eval:t5'), var('m', 'eval:min(t1,t7)'), var('E', 'eval:M-m'), var('W', 'eval:M+m'),
]
HEURES = [6, 8, 10, 12, 14, 16, 18]
COURBE_F5 = bloc(
    'courbe', 'x: 5 ; 19', 'y: -7 ; 17', 'grille: 2 ; 1',
    'axes: x = Heure (h) ; y = Température (°C)',
    'données: ' + ' ; '.join('({} ; {{{{t{}}}}})'.format(h, i + 1) for i, h in enumerate(HEURES)),
    'taille: moyenne')
MSG_F5_M = 'Tu as donné la plus haute température. L\'étendue est la plus haute moins la plus basse.'
MSG_F5_W = ('Attention au signe : la plus basse température est ${{m}}$ °C. Soustraire un nombre négatif, '
            'c\'est ajouter son opposé.')
MSG_F5_H = ('Tu as calculé l\'écart entre les heures ($18 - 6$). L\'étendue porte sur les températures, '
            'lues sur l\'axe vertical.')
F5 = variation(
    'La courbe donne la température relevée dans une ville, de $6$ h à $18$ h, toutes les deux heures.\n\n'
    + COURBE_F5 + '\n\nCalcule l\'étendue des températures relevées.\n\n$?$ °C',
    F5_VARS,
    [case('{{E}}', [
        erreur('{{M}}', MSG_F5_M, 'Le maximum seul'),
        erreur('{{W}}', MSG_F5_W, 'Max + min (signe du minimum)'),
        erreur('12', MSG_F5_H, 'Étendue des heures (18 − 6)'),
    ])],
    ['**Étendue.** C\'est la différence entre la plus grande et la plus petite valeur de la série.',
     'Sur la courbe, le point le plus haut est à $14$ h : ${{M}}$ °C ; le plus bas est à '
     '{{if:t1<t7|$6$ h|$18$ h}} : ${{m}}$ °C.',
     '$${{M}} - ({{m}}) = ' + couleur('{{E}}') + '$$'],
    'Repère le point le plus haut et le point le plus bas de la courbe, puis lis leurs températures sur '
    'l\'axe vertical.',
    conditions=['m != 0', 'E != 12'],
)
V_F5 = {'t1': '-3', 'u2': '2', 'u3': '3', 'u4': '2', 'u5': '1', 'u6': '2', 'u7': '3'}
# t = −3, −1, 2, 4, 5, 3, 0 : M = 5, m = −3, E = 8
V_F5_D = {'t1': '4', 'u2': '1', 'u3': '2', 'u4': '1', 'u5': '0', 'u6': '3', 'u7': '4'}
# t = 4, 5, 7, 8, 8, 5, 1 : M = 8, m = 1, E = 7
SPECS_F5 = [
    spec('−3 à 5 : 8', 3, V_F5, 'correct', ['8']),
    spec('Erreur : le maximum (5)', 3, V_F5, 'incorrect', ['5'], MSG_F5_M),
    spec('Erreur : 5 + (−3) = 2', 3, V_F5, 'incorrect', ['2'],
         'Attention au signe : la plus basse température est $-3$ °C. Soustraire un nombre négatif, '
         'c\'est ajouter son opposé.'),
    spec('Erreur : les heures (12)', 3, V_F5, 'incorrect', ['12'], MSG_F5_H),
    spec('Minimum à 18 h : 8 − 1 = 7', 3, V_F5_D, 'correct', ['7']),
]
ajouter('4604b429', [F5], SPECS_F5)


# =============================================================================================
# F6 — 593cb70b (2 variations d'origine : indice 2 ajouté)
# =============================================================================================
# Composition (en masse) d'un alliage : pourcentages multiples de 5, angles multiples de 18°.
# Le secteur demandé a son angle écrit dans l'énoncé ; la réponse est θ / 3,6.
METAUX = ['Cuivre', 'Zinc', 'Étain', 'Nickel']
F6_VARS = [
    var('b', '2..6'), var('c', '1..4'), var('d', '1..3'), var('a', 'eval:20-b-c-d'),
    var('k', '0..3'),
    var('p', 'eval:5*(' + sel('k', ['a', 'b', 'c', 'd']) + ')'),
    var('t', 'eval:3.6*p'), var('P2', 'eval:2*p'), var('PC', 'eval:p/100'),
]
NOM_F6 = selon('k', METAUX)
LE_F6 = selon('k', ['le cuivre', 'le zinc', 'l\'étain', 'le nickel'])
MSG_F6_T = 'Tu as pris l\'angle pour un pourcentage. Le disque entier, $360 °$, représente $100\\,\\%$.'
MSG_F6_2 = 'Tu as divisé par $180$. Le disque entier fait $360 °$, pas $180 °$.'
MSG_F6_PC = 'Tu as donné la proportion en écriture décimale. Elle est demandée en pourcentage.'
F6 = variation(
    'Le diagramme circulaire donne la composition (en masse) d\'un alliage.\n\n'
    + bloc('circulaire', 'titre: Composition de l\'alliage', 'Cuivre = {{eval:5*a}}', 'Zinc = {{eval:5*b}}',
           'Étain = {{eval:5*c}}', 'Nickel = {{eval:5*d}}', 'étiquettes: angles')
    + '\n\nLe secteur « ' + NOM_F6 + ' » mesure ${{t}}°$. Quel pourcentage de l\'alliage représente '
    + LE_F6 + ' ?\n\n$?\\,\\%$',
    F6_VARS,
    [case('{{p}}', [
        erreur('{{t}}', MSG_F6_T, 'L\'angle pris pour le pourcentage'),
        erreur('{{P2}}', MSG_F6_2, 'Divisé par 180 au lieu de 360'),
        erreur('{{PC}}', MSG_F6_PC, 'Proportion décimale au lieu du pourcentage'),
    ])],
    ['Le disque entier, $360°$, représente $100\\,\\%$ de l\'alliage : $1\\,\\%$ correspond à '
     '$\\dfrac{360}{100} = 3{,}6°$.',
     '$$\\dfrac{{{t}}}{3{,}6} = ' + couleur('{{p}}') + '$$',
     selon('k', ['Le cuivre', 'Le zinc', 'L\'étain', 'Le nickel']) + ' représente $' + couleur('{{p}}\\,\\%') + '$ de l\'alliage.'],
    'Le disque entier fait $360°$ et représente $100\\,\\%$ : combien de degrés pour $1\\,\\%$ ?',
    conditions=['a >= 6'],
)
# a, b, c, d = 12, 4, 3, 1 → 60 %, 20 %, 15 %, 5 % ; angles 216°, 72°, 54°, 18°
V_F6 = {'b': '4', 'c': '3', 'd': '1'}
SPECS_F6 = [
    spec('Étain, 54° : 15 %', 2, {**V_F6, 'k': '2'}, 'correct', ['15']),
    spec('Erreur : 54 (l\'angle)', 2, {**V_F6, 'k': '2'}, 'incorrect', ['54'], MSG_F6_T),
    spec('Erreur : 30 (÷ 180)', 2, {**V_F6, 'k': '2'}, 'incorrect', ['30'], MSG_F6_2),
    spec('Erreur : 0,15', 2, {**V_F6, 'k': '2'}, 'incorrect', ['0,15'], MSG_F6_PC),
    spec('Cuivre, 216° : 60 %', 2, {**V_F6, 'k': '0'}, 'correct', ['60']),
    spec('Nickel, 18° : 5 %', 2, {**V_F6, 'k': '3'}, 'correct', ['5']),
]
ajouter('593cb70b', [F6], SPECS_F6)


# =============================================================================================
# F7 — b73677c8 (3 variations d'origine : indice 3 ajouté)
# =============================================================================================
# Classe A plus faible : Q3 de A au plus égal à la médiane de B (meb = q3a + 5·ec, ec de 0 à 2).
#   g = 0 : au moins quel pourcentage des notes de A sont inférieures ou égales à la médiane de B ? 75
#   g = 1 : au moins quel pourcentage des notes de B sont supérieures ou égales au Q3 de A ? 50
F7_VARS = [
    var('m0a', '0|5'), var('g1a', '1..2'), var('g2a', '1..2'), var('g3a', '1..2'), var('g4a', '1..3'),
    var('q1a', 'eval:(m0a)+5*(g1a)'), var('mea', 'eval:(q1a)+5*(g2a)'), var('q3a', 'eval:(mea)+5*(g3a)'),
    var('mxa', 'eval:(q3a)+5*(g4a)'),
    var('ec', '0..2'), var('h1', '1..3'), var('h0', '1..2'), var('h3', '1..3'), var('h4', '1..3'),
    var('meb', 'eval:(q3a)+5*(ec)'), var('q1b', 'eval:(meb)-5*(h1)'), var('m0b', 'eval:(q1b)-5*(h0)'),
    var('q3b', 'eval:(meb)+5*(h3)'), var('mxb', 'eval:(q3b)+5*(h4)'),
    var('g', '0..1'), var('R', 'eval:75-25*g'), var('X', 'eval:50+25*g'),
]
BOITES_F7 = bloc(
    'boite-a-moustaches', 'axe: 0 à 75, de 5 en 5', 'titre: Note sur 75',
    'Classe A = {{m0a}} ; {{q1a}} ; {{mea}} ; {{q3a}} ; {{mxa}}',
    'Classe B = {{m0b}} ; {{q1b}} ; {{meb}} ; {{q3b}} ; {{mxb}}',
    'description: Deux boîtes à moustaches, classes A et B.')
MSG_F7_X = ('Tu as confondu les deux quartiles : {{if:g==0|au moins $75\\,\\%$ des notes de A sont '
            'inférieures ou égales à $Q_3$|au moins $50\\,\\%$ des notes de B sont supérieures ou égales '
            'à la médiane}}.')
MSG_F7_25 = ('$25\\,\\%$, c\'est la part que garantit $Q_1$. {{if:g==0|$Q_3$ de A est sous la médiane de B'
             '|La médiane de B est au-dessus de $Q_3$ de A}} : compare avec la bonne case de la boîte.')
MSG_F7_100 = ('Rien ne garantit $100\\,\\%$ : {{if:g==0|des notes de A dépassent $Q_3$|des notes de B '
              'sont sous la médiane}}.')
F7 = variation(
    'Les boîtes à moustaches ci-dessous résument les notes (sur $75$) de deux classes à un concours.\n\n'
    + BOITES_F7
    + '\n\n{{if:g==0|Au moins quel pourcentage des notes de la classe A sont inférieures ou égales à la '
    'médiane de la classe B ?|Au moins quel pourcentage des notes de la classe B sont supérieures ou égales '
    'au troisième quartile de la classe A ?}}\n\nAu moins $?\\,\\%$',
    F7_VARS,
    [case('{{R}}', [
        erreur('{{X}}', MSG_F7_X, 'Confusion médiane / troisième quartile'),
        erreur('25', MSG_F7_25, 'La part de Q1 (25 %)'),
        erreur('100', MSG_F7_100, 'Toutes les notes (100 %)'),
    ])],
    ['On lit : $Q_3$ de A vaut ${{q3a}}$ et la médiane de B vaut ${{meb}}$, donc $Q_3$ de A $\\leqslant$ '
     'médiane de B.',
     '{{if:g==0|Au moins $75\\,\\%$ des notes de A sont inférieures ou égales à $Q_3 = {{q3a}}$, donc à '
     '${{meb}}$|Au moins $50\\,\\%$ des notes de B sont supérieures ou égales à leur médiane ${{meb}}$, '
     'donc à ${{q3a}}$}} : au moins $' + couleur('{{R}}\\,\\%') + '$.'],
    'Rappelle-toi ce que garantissent $Q_1$, la médiane et $Q_3$ : au moins $25\\,\\%$, $50\\,\\%$ et '
    '$75\\,\\%$ des valeurs leur sont inférieures ou égales. Compare ensuite les deux boîtes.',
    conditions=['m0b >= 0', 'mxb <= 75'],
)
V_F7 = {'m0a': '5', 'g1a': '1', 'g2a': '2', 'g3a': '1', 'g4a': '2', 'ec': '1', 'h1': '2', 'h0': '1',
        'h3': '2', 'h4': '1'}
# A : 5 ; 10 ; 20 ; 25 ; 35 — B : 15 ; 20 ; 30 ; 40 ; 45
SPECS_F7 = [
    spec('A sous la médiane de B : 75', 3, {**V_F7, 'g': '0'}, 'correct', ['75']),
    spec('Erreur : 50', 3, {**V_F7, 'g': '0'}, 'incorrect', ['50'],
         'Tu as confondu les deux quartiles : au moins $75\\,\\%$ des notes de A sont inférieures ou '
         'égales à $Q_3$.'),
    spec('Erreur : 25', 3, {**V_F7, 'g': '0'}, 'incorrect', ['25'],
         '$25\\,\\%$, c\'est la part que garantit $Q_1$. $Q_3$ de A est sous la médiane de B : compare '
         'avec la bonne case de la boîte.'),
    spec('Erreur : 100', 3, {**V_F7, 'g': '0'}, 'incorrect', ['100'],
         'Rien ne garantit $100\\,\\%$ : des notes de A dépassent $Q_3$.'),
    spec('B au-dessus de Q3 de A : 50', 3, {**V_F7, 'g': '1'}, 'correct', ['50']),
    spec('Erreur : 75 (g = 1)', 3, {**V_F7, 'g': '1'}, 'incorrect', ['75'],
         'Tu as confondu les deux quartiles : au moins $50\\,\\%$ des notes de B sont supérieures ou '
         'égales à la médiane.'),
]
ajouter('b73677c8', [F7], SPECS_F7)

print('Variations ajoutées : 7a56029d +2, 6b2b7055 +1, ef92701a +1, 6acde723 +1, 4604b429 +1, '
      '593cb70b +1, b73677c8 +1')
