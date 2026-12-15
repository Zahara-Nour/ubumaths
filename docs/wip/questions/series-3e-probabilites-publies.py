"""Ajoute les erreurs prévues (et leurs specs) à 7 modèles publiés repris dans les séries du chantier
series-3e-probabilites (3e), exportés de la prod dans scripts/questions/3-series-probabilites-publies/
(`export-question-templates.ts`) : cd2ffd9b, abd1eeb7, 302655b9 (séries du bloc), b28ed4fa (bloc et
Préparation), e73b947f, 247fddd1, bb4dc318 (Préparation).

Phase 0 validée par David (journal docs/wip/series-3e-probabilites-progress.md, § I). Seules les cases
listées changent : `expectedErrors` des cases et specs ajoutées en fin de `testSpecs` (description
préfixée « Erreur prévue : ») ; ni énoncés, ni variables, ni conditions, ni specs d'origine.

Chaque erreur est vérifiée sur TOUS les tirages (énumération des variables, conditions du modèle) :
le script refuse d'écrire si une erreur vaut la bonne réponse, ou une autre erreur de la même case,
sur un seul tirage. Une garde `{{if:…}}` remplace une erreur par une autre vraie erreur sur les
tirages où elle tomberait mal ; le message de la case ne dépend pas de la garde.

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs. Indentation :
tabulations, comme l'export.

Usage : python3 docs/wip/questions/series-3e-probabilites-publies.py scripts/questions/3-series-probabilites-publies
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '
BILAN = []


# =============================================================================================
# Outils
# =============================================================================================

def e(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def lire(nom):
    with open(os.path.join(DOSSIER, nom + '.json'), encoding='utf-8') as f:
        return json.load(f)


def ecrire(nom, m):
    with open(os.path.join(DOSSIER, nom + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


def cle(v):
    if isinstance(v, (set, frozenset)):
        return frozenset(v)
    return Fr(v)


def verifier(nom, tirages, juste, erreurs):
    """Refuse d'écrire si une erreur vaut la bonne réponse ou une autre erreur de la case."""
    tirages = list(tirages)
    if not tirages:
        sys.exit(f'⛔ {nom} : aucun tirage')
    for t in tirages:
        j = cle(juste(t))
        vus = []
        for label, f in erreurs:
            v = cle(f(t))
            if v == j:
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    BILAN.append((nom, len(tirages)))


def latex(v):
    """Valeur écrite comme l'élève la tape : entier, décimal `{,}` ou fraction irréductible."""
    if isinstance(v, (set, frozenset)):
        return '\\{ ' + ';'.join(str(x) for x in sorted(v)) + ' \\}'
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    if 10 ** 6 % v.denominator == 0:
        t = ('%.6f' % float(v)).rstrip('0')
        return t.replace('.', '{,}')
    signe = '-' if v < 0 else ''
    return signe + '\\frac{' + str(abs(v.numerator)) + '}{' + str(v.denominator) + '}'


def latex_frac(v):
    """Fraction irréductible, même quand le décimal est fini (cases « fraction »)."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    signe = '-' if v < 0 else ''
    return signe + '\\frac{' + str(abs(v.numerator)) + '}{' + str(v.denominator) + '}'


def poser(m, vi, erreurs):
    m['variations'][vi]['blanks'][0]['expectedErrors'] = erreurs


# Messages réécrits par le juge à la résolution : la spec nomme la forme réécrite.
REECRITURES = [('P(A)', 'P \\left( A \\right)'), ('P(B)', 'P \\left( B \\right)'),
               ('2+6=8', '2 + 6 = 8')]


def obtenu(message):
    """Le juge réécrit P(A) dans une formule, sauf si elle contient ∩ ou ∪ (laissée telle quelle)."""
    morceaux = message.split('$')
    for i in range(1, len(morceaux), 2):
        if '\\cap' not in morceaux[i] and '\\cup' not in morceaux[i]:
            for a, b in REECRITURES:
                morceaux[i] = morceaux[i].replace(a, b)
    message = '$'.join(morceaux)
    return re.sub(r'\\dfrac\{ (\S+) \}\{ (\S+) \}', r'\\dfrac{\1}{\2}', message)


def s(vi, variables, valeur, message, desc):
    message = obtenu(message)
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': [valeur],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def specs_propres(m, nouvelles):
    m['testSpecs'] = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    m['testSpecs'] += nouvelles


def produit(**plages):
    noms = list(plages)
    for vals in itertools.product(*plages.values()):
        yield dict(zip(noms, vals))


# =============================================================================================
# cd2ffd9b — Probabilité de A ou B, de A et B (3-033), v0 à v3
# =============================================================================================

m = lire('cd2ffd9b')


def tirages_abc(avec_w=False):
    for a in range(25, 61):
        for b in range(25, 61):
            for c in range(11, 20):
                u = a + b - c
                w = u - c
                ok = (c < a and c < b and 20 <= u <= 95 and a != b and a % 10 and b % 10 and u % 10)
                if avec_w:
                    ok = ok and w >= 11 and w % 10
                if ok:
                    yield {'a': a, 'b': b, 'c': c, 'u': u, 'w': w}


M0_SOMME = ('Les issues de $A \\cap B$ sont dans $P(A)$ et dans $P(B)$ : en additionnant, tu les comptes'
            ' deux fois. Retire $P(A \\cap B)$.')
M0_AJOUT = 'Tu as ajouté $P(A \\cap B)$ : il faut la retirer, car elle est comptée deux fois.'
M0_DEUX = 'Tu as retiré $P(A \\cap B)$ deux fois : on ne la retire qu\'une fois.'
poser(m, 0, [e('{{eval:(a+b)/100}}', M0_SOMME, 'P(A ∩ B) pas retirée'),
             e('{{eval:(a+b+c)/100}}', M0_AJOUT, 'P(A ∩ B) ajoutée'),
             e('{{eval:(a+b-2*c)/100}}', M0_DEUX, 'P(A ∩ B) retirée deux fois')])
verifier('cd2ffd9b v0', tirages_abc(), lambda t: Fr(t['u'], 100),
         [('somme', lambda t: Fr(t['a'] + t['b'], 100)),
          ('ajout', lambda t: Fr(t['a'] + t['b'] + t['c'], 100)),
          ('deux fois', lambda t: Fr(t['a'] + t['b'] - 2 * t['c'], 100))])
V = {'a': 45, 'b': 35, 'c': 15, 'u': 65}
nouvelles = [s(0, V, '0{,}8', M0_SOMME, 'v0, somme'), s(0, V, '0{,}95', M0_AJOUT, 'v0, ajout'),
             s(0, V, '0{,}5', M0_DEUX, 'v0, deux fois')]

M1_SIGNE = 'Une probabilité n\'est jamais négative : $P(A \\cap B) = P(A) + P(B) - P(A \\cup B)$.'
M1_UNE = ('Tu n\'as retiré qu\'une des deux probabilités : $P(A \\cap B) = P(A) + P(B) - P(A \\cup B)$.')
M1_SOMME = ('$P(A) + P(B)$ compte deux fois les issues de $A \\cap B$ : retire $P(A \\cup B)$ pour'
            ' trouver $P(A \\cap B)$.')
poser(m, 1, [e('{{eval:-c/100}}', M1_SIGNE, 'Soustraction à l\'envers'),
             e('{{if:b==2*c|{{eval:(a-c)/100}}|{{eval:(b-c)/100}}}}', M1_UNE, 'Une seule retirée'),
             e('{{eval:(a+b)/100}}', M1_SOMME, 'P(A) + P(B)')])
verifier('cd2ffd9b v1', tirages_abc(), lambda t: Fr(t['c'], 100),
         [('signe', lambda t: Fr(-t['c'], 100)),
          ('une seule', lambda t: Fr((t['a'] if t['b'] == 2 * t['c'] else t['b']) - t['c'], 100)),
          ('somme', lambda t: Fr(t['a'] + t['b'], 100))])
nouvelles += [s(1, V, '-0{,}15', M1_SIGNE, 'v1, signe'), s(1, V, '0{,}2', M1_UNE, 'v1, une seule'),
              s(1, {'a': 43, 'b': 26, 'c': 13, 'u': 56}, '0{,}3', M1_UNE, 'v1, une seule, garde b = 2c'),
              s(1, V, '0{,}8', M1_SOMME, 'v1, somme')]

# v2 : dé à douze faces ; |A|, |B|, |A ∩ B| selon j
CARD = {0: (6, 4, 2), 1: (3, 4, 1), 2: (5, 6, 2), 3: (5, 6, 4)}


def par_j(valeurs):
    return ('{{if:j==0|' + valeurs[0] + '|{{if:j==1|' + valeurs[1] + '|{{if:j==2|' + valeurs[2]
            + '|' + valeurs[3] + '}}}}}}')


M2_SOMME = ('Les issues de $A \\cap B$ sont à la fois dans $A$ et dans $B$ : tu les as comptées deux'
            ' fois. Retire-les une fois.')
M2_INTER = 'Tu as calculé la probabilité de « $A$ et $B$ » : « $A$ ou $B$ » compte les issues de l\'un au moins.'
M2_DEUX = ('Tu as retiré deux fois les issues de $A \\cap B$ : elles font partie de « $A$ ou $B$ », on ne'
           ' les retire qu\'une fois.')
poser(m, 2, [e('{{eval:' + par_j([str(a + b) for a, b, _ in CARD.values()]) + '/12}}', M2_SOMME,
               'Issues communes comptées deux fois'),
             e('{{eval:' + par_j([str(i) for _, _, i in CARD.values()]) + '/12}}', M2_INTER,
               '« et » au lieu de « ou »'),
             e('{{eval:' + par_j([str(a + b - 2 * i) for a, b, i in CARD.values()]) + '/12}}', M2_DEUX,
               'Issues communes retirées deux fois')])
verifier('cd2ffd9b v2', [{'j': j} for j in range(4)],
         lambda t: Fr(sum(CARD[t['j']][:2]) - CARD[t['j']][2], 12),
         [('somme', lambda t: Fr(sum(CARD[t['j']][:2]), 12)),
          ('inter', lambda t: Fr(CARD[t['j']][2], 12)),
          ('deux fois', lambda t: Fr(sum(CARD[t['j']][:2]) - 2 * CARD[t['j']][2], 12))])
for j, (a, b, i) in CARD.items():
    nouvelles += [s(2, {'j': j}, latex_frac(Fr(a + b, 12)), M2_SOMME, f'v2 j={j}, somme'),
                  s(2, {'j': j}, latex_frac(Fr(i, 12)), M2_INTER, f'v2 j={j}, et'),
                  s(2, {'j': j}, latex_frac(Fr(a + b - 2 * i, 12)), M2_DEUX, f'v2 j={j}, deux fois')]

M3_UNION = ('Tu as calculé $P(A \\cup B)$ : elle compte aussi les issues où $A$ et $B$ sont réalisés'
            ' tous les deux. Retire encore $P(A \\cap B)$.')
M3_SOMME = ('$P(A) + P(B)$ compte deux fois les issues de $A \\cap B$, qu\'il faut ici retirer'
            ' entièrement : retire deux fois $P(A \\cap B)$.')
M3_A = 'Tu as compté « $A$ mais pas $B$ » seulement : ajoute « $B$ mais pas $A$ ».'
poser(m, 3, [e('{{eval:u/100}}', M3_UNION, 'Réunion au lieu du « ou » exclusif'),
             e('{{eval:(a+b)/100}}', M3_SOMME, 'P(A) + P(B)'),
             e('{{eval:(a-c)/100}}', M3_A, 'A sans B seulement')])
verifier('cd2ffd9b v3', tirages_abc(True), lambda t: Fr(t['w'], 100),
         [('union', lambda t: Fr(t['u'], 100)), ('somme', lambda t: Fr(t['a'] + t['b'], 100)),
          ('A seul', lambda t: Fr(t['a'] - t['c'], 100))])
V3 = {'a': 43, 'b': 36, 'c': 12, 'u': 67, 'w': 55}
nouvelles += [s(3, V3, '0{,}67', M3_UNION, 'v3, union'), s(3, V3, '0{,}79', M3_SOMME, 'v3, somme'),
              s(3, V3, '0{,}31', M3_A, 'v3, A seul')]
specs_propres(m, nouvelles)
ecrire('cd2ffd9b', m)


# =============================================================================================
# abd1eeb7 — Contraire, réunion, intersection (4-047), v1 (A ∩ B) et v2 (A ∪ B)
# =============================================================================================

m = lire('abd1eeb7')
EVTS = {0: ({2, 4, 6, 8, 10, 12}, {3, 6, 9, 12}),
        1: ({2, 3, 5, 7, 11}, {8, 9, 10, 11, 12}),
        2: ({4, 8, 12}, {1, 2, 3, 4, 6, 12})}


def par_j3(valeurs):
    return '{{if:j==0|' + valeurs[0] + '|{{if:j==1|' + valeurs[1] + '|' + valeurs[2] + '}}}}'


M_INTER_UNION = ('Tu as écrit « $A$ ou $B$ » : « $A$ et $B$ » ne garde que les issues qui sont dans'
                 ' $A$ et dans $B$ à la fois.')
M_INTER_A = 'Tu as écrit $A$ : garde seulement les issues de $A$ qui sont aussi dans $B$.'
M_INTER_B = 'Tu as écrit $B$ : garde seulement les issues de $B$ qui sont aussi dans $A$.'
M_UNION_INTER = ('Tu as écrit « $A$ et $B$ » : « $A$ ou $B$ » réunit toutes les issues de $A$ et toutes'
                 ' celles de $B$.')
M_UNION_A = 'Tu as écrit $A$ : ajoute les issues de $B$ qui n\'y sont pas encore.'
M_UNION_B = 'Tu as écrit $B$ : ajoute les issues de $A$ qui n\'y sont pas encore.'
U = {j: latex(a | b) for j, (a, b) in EVTS.items()}
I = {j: latex(a & b) for j, (a, b) in EVTS.items()}
A_ = {j: latex(a) for j, (a, b) in EVTS.items()}
B_ = {j: latex(b) for j, (a, b) in EVTS.items()}
poser(m, 1, [e(par_j3([U[j] for j in range(3)]), M_INTER_UNION, 'Réunion au lieu de l\'intersection'),
             e(par_j3([A_[j] for j in range(3)]), M_INTER_A, 'A seul'),
             e(par_j3([B_[j] for j in range(3)]), M_INTER_B, 'B seul')])
poser(m, 2, [e(par_j3([I[j] for j in range(3)]), M_UNION_INTER, 'Intersection au lieu de la réunion'),
             e(par_j3([A_[j] for j in range(3)]), M_UNION_A, 'A seul'),
             e(par_j3([B_[j] for j in range(3)]), M_UNION_B, 'B seul')])
T = [{'j': j} for j in range(3)]
verifier('abd1eeb7 v1', T, lambda t: EVTS[t['j']][0] & EVTS[t['j']][1],
         [('union', lambda t: EVTS[t['j']][0] | EVTS[t['j']][1]), ('A', lambda t: EVTS[t['j']][0]),
          ('B', lambda t: EVTS[t['j']][1])])
verifier('abd1eeb7 v2', T, lambda t: EVTS[t['j']][0] | EVTS[t['j']][1],
         [('inter', lambda t: EVTS[t['j']][0] & EVTS[t['j']][1]), ('A', lambda t: EVTS[t['j']][0]),
          ('B', lambda t: EVTS[t['j']][1])])
nouvelles = []
for j in range(3):
    nouvelles += [s(1, {'j': j}, U[j], M_INTER_UNION, f'v1 j={j}, réunion'),
                  s(1, {'j': j}, A_[j], M_INTER_A, f'v1 j={j}, A'),
                  s(1, {'j': j}, B_[j], M_INTER_B, f'v1 j={j}, B'),
                  s(2, {'j': j}, I[j], M_UNION_INTER, f'v2 j={j}, intersection'),
                  s(2, {'j': j}, A_[j], M_UNION_A, f'v2 j={j}, A'),
                  s(2, {'j': j}, B_[j], M_UNION_B, f'v2 j={j}, B')]
specs_propres(m, nouvelles)
ecrire('abd1eeb7', m)


# =============================================================================================
# 302655b9 — Stabilisation des fréquences (3-035), v2
# =============================================================================================

m = lire('302655b9')
M_K = 'C\'est le nombre de fois : une probabilité s\'estime par une fréquence, entre $0$ et $1$.'
M_DEMI = ('Les deux issues n\'ont pas la même chance pour une punaise : estime la probabilité par la'
          ' fréquence observée.')
M_MILLE = 'Il y a eu $5\\,000$ lancers, pas $1\\,000$ : divise par $5\\,000$.'
poser(m, 2, [e('{{k}}', M_K, 'Effectif'), e('\\frac{1}{2}', M_DEMI, 'Une chance sur deux'),
             e('{{eval:k/1000}}', M_MILLE, 'Divisé par 1 000')])
verifier('302655b9 v2', [{'m': x} for x in range(30, 71) if x % 10], lambda t: Fr(t['m'], 100),
         [('k', lambda t: Fr(50 * t['m'])), ('1/2', lambda t: Fr(1, 2)),
          ('÷ 1 000', lambda t: Fr(50 * t['m'], 1000))])
V = {'m': 37, 'k': 1850}
specs_propres(m, [s(2, V, '1850', M_K, 'v2, effectif'), s(2, V, '\\frac{1}{2}', M_DEMI, 'v2, 1/2'),
                  s(2, V, '1{,}85', M_MILLE, 'v2, ÷ 1 000')])
ecrire('302655b9', m)


# =============================================================================================
# b28ed4fa — Deux épreuves (4-049), v0 à v3
# =============================================================================================

m = lire('b28ed4fa')
M_TROIS = ('Il y a quatre issues de même chance, pas trois : Pile-Pile, Pile-Face, Face-Pile et'
           ' Face-Face.')
M_DEMI2 = 'Écris les quatre issues des deux pièces et compte celles qui conviennent.'
M_COMPTE = 'Tu as compté les issues favorables : divise par le nombre total d\'issues.'
poser(m, 0, [e('{{if:k==0|\\frac{1}{3}|{{if:k==1|\\frac{2}{3}|\\frac{1}{3}}}}}', M_TROIS, 'Trois issues'),
             e('{{if:k==2|\\frac{1}{4}|\\frac{1}{2}}}', M_DEMI2, 'Une chance sur deux, un seul ordre'),
             e('{{if:k==0|1|{{if:k==1|3|2}}}}', M_COMPTE, 'Pas divisé')])
J0 = {0: Fr(1, 4), 1: Fr(3, 4), 2: Fr(1, 2)}
verifier('b28ed4fa v0', [{'k': k} for k in range(3)], lambda t: J0[t['k']],
         [('trois', lambda t: [Fr(1, 3), Fr(2, 3), Fr(1, 3)][t['k']]),
          ('demi', lambda t: Fr(1, 4) if t['k'] == 2 else Fr(1, 2)),
          ('compte', lambda t: [1, 3, 2][t['k']])])
nouvelles = []
for k, (a, b, c) in enumerate([('\\frac{1}{3}', '\\frac{1}{2}', '1'), ('\\frac{2}{3}', '\\frac{1}{2}', '3'),
                               ('\\frac{1}{3}', '\\frac{1}{4}', '2')]):
    nouvelles += [s(0, {'k': k}, a, M_TROIS, f'v0 k={k}, trois issues'),
                  s(0, {'k': k}, b, M_DEMI2, f'v0 k={k}, demi'),
                  s(0, {'k': k}, c, M_COMPTE, f'v0 k={k}, compte')]

M_ADD = ('Tu as additionné les probabilités des deux épreuves : compte les issues des deux épreuves'
         ' ensemble ($2\\times6=12$ issues).')
M_HUIT = 'Il y a $2\\times6=12$ issues de même chance, pas $2+6=8$.'
poser(m, 1, [e('{{if:k==0|\\frac{2}{3}|1}}', M_ADD, 'Probabilités additionnées'),
             e('{{if:k==0|\\frac{1}{8}|\\frac{3}{8}}}', M_HUIT, '2 + 6 issues'),
             e('{{if:k==0|1|3}}', M_COMPTE, 'Pas divisé')])
verifier('b28ed4fa v1', [{'k': k} for k in range(2)], lambda t: [Fr(1, 12), Fr(1, 4)][t['k']],
         [('add', lambda t: [Fr(2, 3), Fr(1)][t['k']]), ('huit', lambda t: [Fr(1, 8), Fr(3, 8)][t['k']]),
          ('compte', lambda t: [1, 3][t['k']])])
nouvelles += [s(1, {'k': 0, 'm': 4}, '\\frac{2}{3}', M_ADD, 'v1 k=0, additionné'),
              s(1, {'k': 0, 'm': 4}, '\\frac{1}{8}', M_HUIT, 'v1 k=0, 8 issues'),
              s(1, {'k': 0, 'm': 4}, '1', M_COMPTE, 'v1 k=0, compte'),
              s(1, {'k': 1, 'm': 4}, '1', M_ADD, 'v1 k=1, additionné'),
              s(1, {'k': 1, 'm': 4}, '\\frac{3}{8}', M_HUIT, 'v1 k=1, 8 issues'),
              s(1, {'k': 1, 'm': 4}, '3', M_COMPTE, 'v1 k=1, compte')]

M_ONZE = ('Il y a onze sommes possibles, mais elles n\'ont pas la même chance : compte les cases du'
          ' tableau, sur $36$.')
M_CASES = 'Tu as compté les cases du tableau : divise par le nombre total de cases, $36$.'
M_SOMME36 = 'Tu as divisé la somme par $36$ : compte plutôt les cases du tableau où elle apparaît.'
poser(m, 2, [e('\\frac{1}{11}', M_ONZE, 'Onze sommes'),
             e('{{eval:min(s-1,13-s)}}', M_CASES, 'Pas divisé'),
             e('{{eval:s/36}}', M_SOMME36, 'Somme sur 36')])
verifier('b28ed4fa v2', [{'s': x} for x in range(2, 13)], lambda t: Fr(min(t['s'] - 1, 13 - t['s']), 36),
         [('onze', lambda t: Fr(1, 11)), ('cases', lambda t: Fr(min(t['s'] - 1, 13 - t['s']))),
          ('s/36', lambda t: Fr(t['s'], 36))])
nouvelles += [s(2, {'s': 8}, '\\frac{1}{11}', M_ONZE, 'v2 s=8, onze'),
              s(2, {'s': 8}, '5', M_CASES, 'v2 s=8, cases'),
              s(2, {'s': 8}, '\\frac{2}{9}', M_SOMME36, 'v2 s=8, s/36')]

M_ADD3 = ('Tu as additionné les probabilités des branches : on lit les issues au bout des branches,'
          ' chacune de probabilité $\\dfrac{1}{6}$.')
M_PIECE = 'Tu as oublié la pièce : compte les issues au bout de l\'arbre, il y en a six.'
M_COMPTE3 = 'Tu as compté les issues qui conviennent : divise par le nombre total d\'issues, six.'
poser(m, 3, [e('{{if:k==0|\\frac{5}{6}|{{if:k==1|\\frac{7}{6}|\\frac{1}{6}}}}}', '{{if:k==2|'
               + 'Il y a deux issues avec une boule verte : Pile-Verte et Face-Verte.|' + M_ADD3 + '}}',
               'Branches additionnées, une seule issue'),
             e('{{if:k==0|\\frac{1}{3}|{{if:k==1|\\frac{2}{3}|\\frac{1}{2}}}}}', M_PIECE, 'Pièce oubliée'),
             e('{{if:k==0|1|2}}', M_COMPTE3, 'Pas divisé')])
verifier('b28ed4fa v3', [{'k': k} for k in range(3)], lambda t: [Fr(1, 6), Fr(1, 3), Fr(1, 3)][t['k']],
         [('add', lambda t: [Fr(5, 6), Fr(7, 6), Fr(1, 6)][t['k']]),
          ('pièce', lambda t: [Fr(1, 3), Fr(2, 3), Fr(1, 2)][t['k']]),
          ('compte', lambda t: [1, 2, 2][t['k']])])
M_VERTE = 'Il y a deux issues avec une boule verte : Pile-Verte et Face-Verte.'
nouvelles += [s(3, {'k': 0}, '\\frac{5}{6}', M_ADD3, 'v3 k=0, additionné'),
              s(3, {'k': 0}, '\\frac{1}{3}', M_PIECE, 'v3 k=0, pièce'),
              s(3, {'k': 0}, '1', M_COMPTE3, 'v3 k=0, compte'),
              s(3, {'k': 1}, '\\frac{7}{6}', M_ADD3, 'v3 k=1, additionné'),
              s(3, {'k': 2}, '\\frac{1}{6}', M_VERTE, 'v3 k=2, une issue'),
              s(3, {'k': 2}, '\\frac{1}{2}', M_PIECE, 'v3 k=2, pièce'),
              s(3, {'k': 2}, '2', M_COMPTE3, 'v3 k=2, compte')]
specs_propres(m, nouvelles)
ecrire('b28ed4fa', m)


# =============================================================================================
# e73b947f — Probabilité d'un évènement (4-048), v0 à v3
# =============================================================================================

m = lire('e73b947f')
M_DEFAV = ('Tu as divisé par le nombre de cas qui ne conviennent pas : divise par le nombre **total**'
           ' de cas.')
M_INV = 'Tu as écrit la fraction à l\'envers : favorables au numérateur, total au dénominateur.'
M_UNE = 'Compte toutes les issues qui conviennent, pas une seule.'
M_PAS_DIV = 'Tu as compté les cas qui conviennent : divise par le nombre total de cas.'
FAV0 = '{{if:k==0|v|r+b}}'
poser(m, 0, [e('{{eval:(' + FAV0 + ')/(r+v+b-(' + FAV0 + '))}}', M_DEFAV, 'Favorables sur défavorables'),
             e('{{eval:(r+v+b)/(' + FAV0 + ')}}', M_INV, 'Fraction à l\'envers'),
             e('{{eval:1/(r+v+b)}}', M_UNE, 'Une seule boule')])
T = [dict(k=k, r=r, v=v, b=b) for k in range(2) for r in range(2, 10) for v in range(2, 10)
     for b in range(2, 10) if len({r, v, b}) == 3]
FAV = lambda t: t['v'] if t['k'] == 0 else t['r'] + t['b']
N = lambda t: t['r'] + t['v'] + t['b']
verifier('e73b947f v0', T, lambda t: Fr(FAV(t), N(t)),
         [('défav', lambda t: Fr(FAV(t), N(t) - FAV(t))), ('inverse', lambda t: Fr(N(t), FAV(t))),
          ('une', lambda t: Fr(1, N(t)))])
V = {'k': 0, 'r': 3, 'v': 4, 'b': 5}
nouvelles = [s(0, V, '\\frac{1}{2}', M_DEFAV, 'v0, défavorables'), s(0, V, '3', M_INV, 'v0, envers'),
             s(0, V, '\\frac{1}{12}', M_UNE, 'v0, une seule')]

M_PAIR_N = 'Il y a plusieurs nombres pairs : compte-les tous.'
M_SEUIL = ('Les nombres supérieurs ou égaux à ${{m}}$ vont de ${{m}}$ à ${{n}}$, ${{m}}$ compris :'
           ' compte-les.')
M_TIERS = 'Un nombre est pair ou impair : il y a autant de nombres pairs que de nombres impairs.'
poser(m, 1, [e('{{if:k==0|{{eval:1/n}}|{{eval:(n-m)/n}}}}', '{{if:k==0|' + M_PAIR_N + '|' + M_SEUIL + '}}',
               'Un seul nombre ; m oublié'),
             e('{{if:k==0|{{eval:n/2}}|{{eval:n-m+1}}}}', M_PAS_DIV, 'Pas divisé'),
             e('{{if:k==0|\\frac{1}{3}|{{if:m==n|{{eval:(m-1)/n}}|{{if:n==2*m|{{eval:(m-1)/n}}|{{eval:m/n}}}}}}}}',
               '{{if:k==0|' + M_TIERS + '|' + M_SEUIL + '}}', 'Un tiers ; inférieurs à m')])
T = [dict(k=k, n=n, m=x) for k in range(2) for n in (6, 8, 10, 12) for x in range(2, n + 1)]


def e1_3(t):
    if t['k'] == 0:
        return Fr(1, 3)
    if t['m'] == t['n'] or t['n'] == 2 * t['m']:
        return Fr(t['m'] - 1, t['n'])
    return Fr(t['m'], t['n'])


verifier('e73b947f v1', T, lambda t: Fr(1, 2) if t['k'] == 0 else Fr(t['n'] - t['m'] + 1, t['n']),
         [('1/n ; m oublié', lambda t: Fr(1, t['n']) if t['k'] == 0 else Fr(t['n'] - t['m'], t['n'])),
          ('pas divisé', lambda t: Fr(t['n'], 2) if t['k'] == 0 else Fr(t['n'] - t['m'] + 1)),
          ('tiers ; m/n', e1_3)])
nouvelles += [s(1, {'k': 0, 'n': 8, 'm': 3}, '\\frac{1}{8}', M_PAIR_N, 'v1 k=0, un seul'),
              s(1, {'k': 0, 'n': 8, 'm': 3}, '4', M_PAS_DIV, 'v1 k=0, pas divisé'),
              s(1, {'k': 0, 'n': 8, 'm': 3}, '\\frac{1}{3}', M_TIERS, 'v1 k=0, un tiers'),
              s(1, {'k': 1, 'n': 10, 'm': 7}, '\\frac{3}{10}', M_SEUIL.replace('{{m}}', '7').replace('{{n}}', '10'),
                'v1 k=1, m oublié'),
              s(1, {'k': 1, 'n': 10, 'm': 7}, '4', M_PAS_DIV, 'v1 k=1, pas divisé'),
              s(1, {'k': 1, 'n': 10, 'm': 7}, '\\frac{7}{10}', M_SEUIL.replace('{{m}}', '7').replace('{{n}}', '10'),
                'v1 k=1, m/n'),
              s(1, {'k': 1, 'n': 10, 'm': 5}, '\\frac{2}{5}', M_SEUIL.replace('{{m}}', '5').replace('{{n}}', '10'),
                'v1 k=1, garde n = 2m')]

CARTES = {0: 4, 1: 8, 2: 12, 3: 2}
M_UNE_CARTE = 'Plusieurs cartes conviennent : compte-les toutes.'
poser(m, 2, [e('{{if:k==0|4|{{if:k==1|8|{{if:k==2|12|2}}}}}}', M_PAS_DIV, 'Pas divisé'),
             e('\\frac{1}{32}', M_UNE_CARTE, 'Une seule carte'),
             e('{{if:k==0|\\frac{1}{7}|{{if:k==1|\\frac{1}{3}|{{if:k==2|\\frac{3}{5}|\\frac{1}{15}}}}}}}', M_DEFAV,
               'Favorables sur défavorables')])
verifier('e73b947f v2', [{'k': k} for k in range(4)], lambda t: Fr(CARTES[t['k']], 32),
         [('compte', lambda t: Fr(CARTES[t['k']])), ('une', lambda t: Fr(1, 32)),
          ('défav', lambda t: Fr(CARTES[t['k']], 32 - CARTES[t['k']]))])
for k, c in CARTES.items():
    nouvelles += [s(2, {'k': k}, str(c), M_PAS_DIV, f'v2 k={k}, compte'),
                  s(2, {'k': k}, latex_frac(Fr(c, 32 - c)), M_DEFAV, f'v2 k={k}, défavorables')]
nouvelles.append(s(2, {'k': 0}, '\\frac{1}{32}', M_UNE_CARTE, 'v2 k=0, une carte'))

MOTS = {0: (11, 5, 2), 1: (13, 6, 2), 2: (9, 6, 2)}  # lettres, voyelles, lettre cherchée


def lettres(t):
    n, v, l = MOTS[t['k']]
    return n, (v if t['j'] == 0 else l)


M_LETTRES = 'Il y a une issue par carton, donc une par lettre, même répétée : compte les cartons qui conviennent.'
poser(m, 3, [e('{{if:k==0|{{if:j==0|5|2}}|{{if:k==1|{{if:j==0|6|2}}|{{if:j==0|6|2}}}}}}', M_PAS_DIV,
               'Pas divisé'),
             e('{{if:k==0|{{if:j==0|\\frac{5}{6}|\\frac{2}{9}}}|{{if:k==1|{{if:j==0|\\frac{6}{7}|\\frac{2}{11}}}'
               '|{{if:j==0|2|\\frac{2}{7}}}}}}}', M_DEFAV, 'Favorables sur défavorables'),
             e('{{if:k==0|\\frac{1}{11}|{{if:k==1|\\frac{1}{13}|\\frac{1}{9}}}}}', M_LETTRES, 'Un seul carton')])
T = [{'k': k, 'j': j} for k in range(3) for j in range(2)]
verifier('e73b947f v3', T, lambda t: Fr(lettres(t)[1], lettres(t)[0]),
         [('compte', lambda t: Fr(lettres(t)[1])),
          ('défav', lambda t: Fr(lettres(t)[1], lettres(t)[0] - lettres(t)[1])),
          ('un', lambda t: Fr(1, lettres(t)[0]))])
for t in T:
    n, f = lettres(t)
    nouvelles += [s(3, t, str(f), M_PAS_DIV, f'v3 k={t["k"]} j={t["j"]}, compte'),
                  s(3, t, latex_frac(Fr(f, n - f)), M_DEFAV, f'v3 k={t["k"]} j={t["j"]}, défavorables'),
                  s(3, t, latex_frac(Fr(1, n)), M_LETTRES, f'v3 k={t["k"]} j={t["j"]}, un carton')]
specs_propres(m, nouvelles)
ecrire('e73b947f', m)


# =============================================================================================
# 247fddd1 — Évènement contraire (4-079), v0 à v3
# =============================================================================================

m = lire('247fddd1')
M_MEME = 'Tu as recopié la probabilité de l\'évènement : celle du contraire est $1 - P(A)$.'
M_PLUS = 'Une probabilité ne dépasse pas $1$ : celle du contraire est $1 - P(A)$, pas $1 + P(A)$.'
M_CENT = 'Une probabilité est comprise entre $0$ et $1$ : calcule $1 - P(A)$, pas $100 - P(A)$.'
poser(m, 0, [e('{{eval:a/100;d}}', M_MEME, 'P(A) recopiée'), e('{{eval:1+a/100;d}}', M_PLUS, '1 + P(A)'),
             e('{{eval:100-a}}', M_CENT, '100 − P(A)')])
verifier('247fddd1 v0', [{'a': a} for a in range(11, 90) if a % 10], lambda t: Fr(100 - t['a'], 100),
         [('même', lambda t: Fr(t['a'], 100)), ('plus', lambda t: Fr(100 + t['a'], 100)),
          ('cent', lambda t: Fr(100 - t['a']))])
V = {'a': 35}
nouvelles = [s(0, V, '0{,}35', M_MEME, 'v0, recopiée'), s(0, V, '1{,}35', M_PLUS, 'v0, 1 + P'),
             s(0, V, '65', M_CENT, 'v0, 100 − P')]

M_NUM = 'Tu as gardé le seul numérateur : la probabilité de perdre est $1 - \\dfrac{ {{a}} }{ {{b}} }$.'
poser(m, 1, [e('{{eval:a/b}}', M_MEME, 'P(A) recopiée'), e('{{eval:(b+a)/b}}', M_PLUS, '1 + P(A)'),
             e('{{eval:b-a}}', M_NUM, 'Numérateur seul')])
T = [{'a': a, 'b': b} for b in range(5, 13) for a in range(1, b) if math.gcd(a, b) == 1]
verifier('247fddd1 v1', T, lambda t: Fr(t['b'] - t['a'], t['b']),
         [('même', lambda t: Fr(t['a'], t['b'])), ('plus', lambda t: Fr(t['b'] + t['a'], t['b'])),
          ('numérateur', lambda t: Fr(t['b'] - t['a']))])
V = {'a': 3, 'b': 7}
nouvelles += [s(1, V, '\\frac{3}{7}', M_MEME, 'v1, recopiée'), s(1, V, '\\frac{10}{7}', M_PLUS, 'v1, 1 + P'),
              s(1, V, '4', M_NUM.replace('{{a}}', '3').replace('{{b}}', '7'), 'v1, numérateur')]

M_FACE = 'Tu as donné la probabilité d\'obtenir le ${{m}}$ : on veut celle de **ne pas** l\'obtenir.'
M_FACES = 'Tu as compté les faces qui conviennent : divise par le nombre de faces, ${{n}}$.'
M_NUMERO = 'Le numéro ${{m}}$ ne compte pas : une seule face est exclue, il en reste ${{eval:n-1}}$.'
poser(m, 2, [e('{{eval:1/n}}', M_FACE, 'P(A) recopiée'), e('{{eval:n-1}}', M_FACES, 'Pas divisé'),
             e('{{if:m==1|{{eval:(n-2)/n}}|{{if:m==n-1|{{eval:(n-2)/n}}|{{eval:(n-m)/n}}}}}}', M_NUMERO,
               'Le numéro retiré')])
T = [{'n': n, 'm': x} for n in (6, 8, 10, 12, 20) for x in range(1, n + 1)]


def num2(t):
    if t['m'] in (1, t['n'] - 1):
        return Fr(t['n'] - 2, t['n'])
    return Fr(t['n'] - t['m'], t['n'])


verifier('247fddd1 v2', T, lambda t: Fr(t['n'] - 1, t['n']),
         [('1/n', lambda t: Fr(1, t['n'])), ('n − 1', lambda t: Fr(t['n'] - 1)), ('numéro', num2)])
nouvelles += [s(2, {'n': 8, 'm': 3}, '\\frac{1}{8}', M_FACE.replace('{{m}}', '3'), 'v2, recopiée'),
              s(2, {'n': 8, 'm': 3}, '7', M_FACES.replace('{{n}}', '8'), 'v2, pas divisé'),
              s(2, {'n': 8, 'm': 3}, '\\frac{5}{8}', M_NUMERO.replace('{{m}}', '3').replace('{{eval:n-1}}', '7'),
                'v2, numéro retiré'),
              s(2, {'n': 8, 'm': 1}, '\\frac{3}{4}', M_NUMERO.replace('{{m}}', '1').replace('{{eval:n-1}}', '7'),
                'v2, garde m = 1')]

M_ROUGE = 'Tu as donné la probabilité de tirer un jeton rouge : on veut celle de **ne pas** en tirer un.'
M_DEFAV3 = 'Tu as divisé par le nombre de jetons rouges : divise par le nombre **total** de jetons.'
M_UN = 'Compte tous les jetons qui ne sont pas rouges, pas un seul.'
poser(m, 3, [e('{{if:r==v+b|{{eval:1/(r+v+b)}}|{{eval:r/(r+v+b)}}}}', '{{if:r==v+b|' + M_UN + '|' + M_ROUGE + '}}',
               'P(rouge) recopiée'),
             e('{{eval:(v+b)/r}}', M_DEFAV3, 'Divisé par les rouges'),
             e('{{eval:v+b}}', M_PAS_DIV, 'Pas divisé')])
T = [dict(r=r, v=v, b=b) for r in range(2, 10) for v in range(2, 10) for b in range(2, 10) if len({r, v, b}) == 3]
verifier('247fddd1 v3', T, lambda t: Fr(t['v'] + t['b'], t['r'] + t['v'] + t['b']),
         [('rouge', lambda t: Fr(1 if t['r'] == t['v'] + t['b'] else t['r'], t['r'] + t['v'] + t['b'])),
          ('÷ rouges', lambda t: Fr(t['v'] + t['b'], t['r'])), ('compte', lambda t: Fr(t['v'] + t['b']))])
V = {'r': 3, 'v': 4, 'b': 5}
nouvelles += [s(3, V, '\\frac{1}{4}', M_ROUGE, 'v3, rouge'), s(3, V, '3', M_DEFAV3, 'v3, ÷ rouges'),
              s(3, V, '9', M_PAS_DIV, 'v3, compte'),
              s(3, {'r': 7, 'v': 2, 'b': 5}, '\\frac{1}{14}', M_UN, 'v3, garde r = v + b')]
specs_propres(m, nouvelles)
ecrire('247fddd1', m)


# =============================================================================================
# bb4dc318 — Fréquences et probabilités (4-050), v0
# =============================================================================================

m = lire('bb4dc318')
M_EFF = 'C\'est l\'effectif de la face $6$ : divise-le par le nombre de lancers, $500$.'
M_SIX = 'La fréquence se calcule avec les résultats observés, pas avec la probabilité $\\dfrac{1}{6}$.'
M_CENT2 = 'Il y a eu $500$ lancers : divise par $500$, pas par $100$.'
poser(m, 0, [e('{{n6}}', M_EFF, 'Effectif'), e('\\frac{1}{6}', M_SIX, 'Probabilité 1/6'),
             e('{{eval:n6/100}}', M_CENT2, 'Divisé par 100')])
verifier('bb4dc318 v0', [{'n6': x} for x in range(72, 96)], lambda t: Fr(t['n6'], 500),
         [('effectif', lambda t: Fr(t['n6'])), ('1/6', lambda t: Fr(1, 6)),
          ('÷ 100', lambda t: Fr(t['n6'], 100))])
V = {'n1': 80, 'n2': 85, 'n3': 78, 'n4': 90, 'n5': 82, 'n6': 85}
specs_propres(m, [s(0, V, '85', M_EFF, 'v0, effectif'), s(0, V, '\\frac{1}{6}', M_SIX, 'v0, 1/6'),
                  s(0, V, '0{,}85', M_CENT2, 'v0, ÷ 100')])
ecrire('bb4dc318', m)

for nom, n in BILAN:
    print(f'{nom} : {n} tirages vérifiés')
print('Aucune erreur ne vaut la bonne réponse ni une autre erreur de sa case.')
