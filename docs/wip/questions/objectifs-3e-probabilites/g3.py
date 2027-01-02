"""Écrit les 2 modèles neufs du groupe « Fréquence et probabilité » (objectif 13), 3e. Les autres viennent de la 2de.

Usage : python3 docs/wip/questions/objectifs-3e-probabilites/g3.py scripts/questions/3e-objectifs-probabilites-frequences
"""
import sys

from briques_probas_3e import FREQUENCES, dossier, qcm, tableau, var

modele = dossier(sys.argv[1])
T13 = 'Dire si des résultats observés font douter d\'une probabilité : cas %d'
H13 = 'Calcule la fréquence et compare-la à la probabilité annoncée. Regarde aussi le nombre d\'essais : sur une courte série, la fréquence varie beaucoup.'
GROS = 'Le nombre d\'essais est grand : la fréquence est alors, en général, proche de la probabilité.'


def conclure(enonce, objet, essais, p, juste, messages, etapes, variables, conditions=()):
    return qcm(enonce + '\n\nQue peut-on dire ?', ['On ne peut pas conclure, car il y a trop peu de %s.' % essais, 'Rien ne fait douter de %s, car la fréquence est proche de $%s$.' % (objet, p),
                                                  '%s, car la fréquence est loin de $%s$.' % ({'la pièce': 'La pièce est sans doute truquée', 'l\'annonce': 'L\'annonce est sans doute fausse'}[objet], p)],
               juste, messages, etapes, H13, variables, conditions)


LOIN = 'La fréquence observée est proche de la probabilité : compare les deux nombres.'
PRES = 'Calcule la fréquence : sur autant d\'essais, elle devrait être bien plus proche de la probabilité.'
COURT = 'Sur une série aussi courte, un tel écart arrive souvent avec le seul hasard.'
COURT2 = 'La série est trop courte : même une fréquence proche ne prouve rien.'
modele('O13a-conclure', T13 % 1, 'Que conclure d\'une série d\'essais : trop courte, conforme ou suspecte.', FREQUENCES, '3-035',
       [conclure('On lance une pièce $20$ fois et on obtient ${{k}}$ fois Pile.', 'la pièce', 'lancers', '0{,}5', 0, {1: COURT2, 2: COURT},
                 ['La fréquence de Pile est $\\dfrac{ {{k}} }{20}={{eval:k/20;d}}$, mais $20$ lancers, c\'est peu.', 'Avec une pièce équilibrée, un tel résultat n\'a rien d\'étonnant. On ne peut pas conclure.'], [var('k', '12|13')]),
        conclure('On lance une pièce $10\\,000$ fois et on obtient {{if:s==0|$5\\,0{{q}}$|$4\\,9{{q}}$}} fois Pile.', 'la pièce', 'lancers', '0{,}5', 1, {0: GROS, 2: LOIN},
                 ['La fréquence de Pile est {{if:s==0|$0{,}50{{q}}$|$0{,}49{{q}}$}}.', 'Sur $10\\,000$ lancers, elle est tout près de $0{,}5$ comme attendu : rien ne fait douter de la pièce.'], [var('s', '0..1'), var('q', '11..89')], ['(1-s)*q + s*(100-q) < 70', 'mod(q,10) != 0']),
        conclure('On lance une pièce $10\\,000$ fois et on obtient ${{m}}\\,{{q}}$ fois Pile.', 'la pièce', 'lancers', '0{,}5', 2, {0: GROS, 1: PRES},
                 ['La fréquence de Pile est $0{,}{{m}}{{q}}$.', 'Sur $10\\,000$ lancers, une pièce équilibrée donne une fréquence tout près de $0{,}5$. L\'écart est trop grand : la pièce est sans doute truquée.'], [var('m', '3|4|5|6'), var('q', '201..799')], ['mod(q,10) != 0', '(1000*m+q-5000)*(1000*m+q-5000) > 160000']),
        conclure('Un forain annonce que sa roue fait gagner une fois sur quatre. Sur $2\\,000$ parties, on a compté ${{k}}$ parties gagnées.', 'l\'annonce', 'parties', '0{,}25', 2, {0: GROS, 1: PRES},
                 ['La fréquence des parties gagnées est $\\dfrac{ {{k}} }{2\\,000}={{eval:k/2000;d}}$.', 'Sur $2\\,000$ parties, elle devrait être proche de $0{,}25$. L\'écart est trop grand : l\'annonce est sans doute fausse.'], [var('k', '240..360')], ['mod(k,10) = 0'])],
       [{'k': 13}, {'s': 0, 'q': 37}, {'m': 6, 'q': 214}, {'k': 300}], delay=60)

AUCUN = 'Un des trois a un résultat vraiment loin de ce qu\'on attend, sur une longue série.'
PEU = 'La fréquence est loin de la probabilité, mais la série est bien trop courte pour conclure.'
OK = 'Sur une longue série, ce résultat est tout près de ce qu\'on attend.'


def suspect(enonce, entetes, lignes, objets, juste, messages, etapes, variables):
    return qcm(enonce + '\n\n' + tableau(entetes, lignes) + '\n\nUn seul des trois est sans doute truqué. Lequel ?'.replace('truqué', objets[1]).replace('Un seul', objets[2]).replace('Lequel', objets[3]), [objets[0] % x for x in 'ABC'],
               juste, messages, etapes, 'Calcule les fréquences et compare-les à la probabilité. Méfie-toi de la série la plus courte.', variables)


DE = ('le dé %s', 'truqué', 'Un seul', 'Lequel')
PIECE = ('la pièce %s', 'truquée', 'Une seule', 'Laquelle')
ROUE = ('la roue %s', 'truquée', 'Une seule', 'Laquelle')
modele('O13b-lequel-est-suspect', T13 % 2, 'Trois dés, pièces ou roues : lequel est suspect ?', FREQUENCES, '3-035',
       [suspect('On a lancé trois dés à six faces et compté les $6$.', ['Dé', 'Lancers', 'Nombre de $6$'], [['A', '$6\\,000$', '$1\\,0{{x}}$'], ['B', '$6\\,000$', '$1\\,{{y}}$'], ['C', '$20$', '${{z}}$']], DE, 1, {0: OK, 2: PEU},
                ['Avec un dé équilibré, le $6$ sort environ une fois sur six, donc environ $1\\,000$ fois sur $6\\,000$ lancers.', 'Le dé A est tout près de $1\\,000$. Le dé C n\'a été lancé que $20$ fois : on ne peut rien conclure.', 'Le dé B est bien au-dessus : il est sans doute truqué.'],
                [var('x', '11..39'), var('y', '320..680'), var('z', '5|6')]),
        suspect('On a lancé trois pièces et calculé la fréquence de Pile.', ['Pièce', 'Lancers', 'Fréquence de Pile'], [['A', '$10$', '$0{,}{{z}}$'], ['B', '$5\\,000$', '$0{,}50{{x}}$'], ['C', '$5\\,000$', '$0{,}{{y}}$']], PIECE, 2, {0: PEU, 1: OK},
                ['Avec une pièce équilibrée, la fréquence de Pile est proche de $0{,}5$ sur un grand nombre de lancers.', 'La pièce B est tout près de $0{,}5$. La pièce A n\'a été lancée que $10$ fois : on ne peut rien conclure.', 'La pièce C a été lancée $5\\,000$ fois et sa fréquence est loin de $0{,}5$ : elle est sans doute truquée.'],
                [var('x', '1..9'), var('y', '41|42|43|57|58|59'), var('z', '3|7|8')]),
        suspect('Trois roues devraient faire gagner une fois sur cinq. On a compté les parties gagnées.', ['Roue', 'Parties', 'Gagnées'], [['A', '$5\\,000$', '${{y}}$'], ['B', '$15$', '${{z}}$'], ['C', '$5\\,000$', '$1\\,0{{x}}$']], ROUE, 0, {1: PEU, 2: OK},
                ['Une fois sur cinq, cela fait environ $1\\,000$ parties gagnées sur $5\\,000$.', 'La roue C est tout près de $1\\,000$. La roue B n\'a tourné que $15$ fois : on ne peut rien conclure.', 'La roue A est bien en dessous : elle est sans doute truquée.'],
                [var('x', '11..39'), var('y', '610..790'), var('z', '1|5|6')])],
       [{'x': 23, 'y': 450, 'z': 6}, {'x': 4, 'y': 58, 'z': 7}, {'x': 18, 'y': 700, 'z': 5}], delay=60)
