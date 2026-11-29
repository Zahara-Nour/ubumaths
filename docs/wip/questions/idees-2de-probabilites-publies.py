"""Ajoute les variations validées aux 3 modèles publiés exportés de prod dans
scripts/questions/idees-2de-probabilites-publies/ (chantier idees-2de-probabilites).

Phase 0 : fiches de docs/wip/idees-2de-probabilites-progress.md, validées par David le 2026-11-29 :
- F1 : 3 variations de cd2ffd9b « Probabilité de A ou B, de A et B » (3-033) : P(A) depuis
  P(A ∪ B), A et B incompatibles, depuis P(Ā) et P(B̄) (2P10-6, cas 3 à 5) ;
- F2 : 1 variation de e73b947f « Probabilité d'un évènement » (4-048) : urne numérotée, nombre
  premier ou nombre qui contient le chiffre c (2P10-9, 2P10-3 cas 2) ;
- F3 : 1 variation de e73b947f : retrouver un effectif depuis une probabilité (2P10-3 cas 5) ;
- F4 : 1 variation de 247fddd1 « Évènement contraire » (4-079) : « ne pas perdre », « perdre »
  (2P10-3 cas 1).
Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler. Options et partagé des modèles inchangés
(fraction non réduite : ambre, comme les variations d'origine).

Usage : python3 docs/wip/questions/idees-2de-probabilites-publies.py scripts/questions/idees-2de-probabilites-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
REPONSE = 'Donne le résultat sous la forme d\'une fraction irréductible ou d\'un nombre décimal.'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'cd2ffd9b': (4, 12), 'e73b947f': (5, 22), '247fddd1': (5, 18)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    elif status in ('unoptimal_form', 'bad_form'):
        expected['constraintViolations'] = ['form']
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def variation(statement, variables, attendue, erreurs, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': [{'expectedAnswer': attendue, 'expectedErrors': erreurs}],
            'correction': {'steps': steps}, 'hint': hint}


def ajouter(court, variations, specs, rangement=None):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    if rangement:
        m['rangement'] = rangement
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(court, ':', len(variations), 'variations,', len(specs), 'specs ajoutées')


def fr(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return '\\frac{' + str(x.numerator) + '}{' + str(x.denominator) + '}'


def brut(n, d):
    return '\\frac{' + str(n) + '}{' + str(d) + '}'


def dec(x):
    """Décimal exact en LaTeX d'élève (virgule)."""
    x = Fr(x)
    for n in range(0, 9):
        if (x * 10 ** n).denominator == 1:
            s = str(abs((x * 10 ** n).numerator)).rjust(n + 1, '0')
            ent, frac = s[:len(s) - n], s[len(s) - n:]
            return ('-' if x < 0 else '') + ent + ('{,}' + frac if n else '')
    raise ValueError(x)


def choix(nom, valeurs):
    """{{if:nom==1|v1|{{if:nom==2|v2|…}}}} sur les indices 1..len(valeurs)."""
    s = str(valeurs[-1])
    for i in range(len(valeurs) - 1, 0, -1):
        s = '{{if:' + nom + '==' + str(i) + '|' + str(valeurs[i - 1]) + '|' + s + '}}'
    return s


# Variables et conditions des variations d'origine de cd2ffd9b (probabilités en centièmes, à deux
# chiffres non nuls)
VARS_AB = [var('a', '25..60'), var('b', '25..60'), var('c', '11..19'), var('u', 'eval:a+b-c')]
CONDS_AB = ['c<a', 'c<b', 'u<=95', 'u>=20', 'a!=b', 'a-10*floor(a/10)!=0', 'b-10*floor(b/10)!=0',
            'u-10*floor(u/10)!=0']
RELATION = ('On utilise la relation $P(A \\cup B) + P(A \\cap B) = P(A) + P(B)$.')

# =============================================================================================
# F1 — cd2ffd9b « Probabilité de A ou B, de A et B » : 3 variations (3-033).
# =============================================================================================

vc, sc = [], []

# v4 — trouver P(A) connaissant P(B), P(A ∩ B) et P(A ∪ B)
ERR_SANS_C = ('Tu as oublié $P(A \\cap B)$ : $P(A) = P(A \\cup B) - P(B) + P(A \\cap B)$.')
ERR_SIGNE = ('Tu as retiré $P(A \\cap B)$ au lieu de l\'ajouter : $P(A) = P(A \\cup B) - P(B) + '
             'P(A \\cap B)$.')
ERR_SANS_B = ('Tu as oublié de retirer $P \\left( B \\right)$ : $P(A) = P(A \\cup B) - P(B) + P(A \\cap B)$.')
vc.append(variation(
    'Lors d\'une expérience aléatoire, $A$ et $B$ sont deux évènements tels que $P(B)=0{,}{{b}}$, '
    '$P(A \\cap B)=0{,}{{c}}$ et $P(A \\cup B)=0{,}{{u}}$.\n\nCalcule $P(A)$.\n\n$P(A)=?$',
    VARS_AB,
    '{{eval:a/100}}',
    [erreur('{{eval:(u-b)/100}}', ERR_SANS_C, 'P(A ∩ B) oubliée'),
     erreur('{{eval:(u-b-c)/100}}', ERR_SIGNE, 'P(A ∩ B) retirée'),
     erreur('{{eval:(u+c)/100}}', ERR_SANS_B, 'P(B) oubliée')],
    [RELATION + ' On en tire $P(A) = P(A \\cup B) - P(B) + P(A \\cap B)$.',
     '$P(A) = 0{,}{{u}} - 0{,}{{b}} + 0{,}{{c}} = ' + PRIMAIRE + '{0{,}{{a}}}$.'],
    'Écris la relation entre $P(A \\cup B)$, $P(A \\cap B)$, $P(A)$ et $P(B)$, puis isole $P(A)$.',
    CONDS_AB + ['u-b-c > 0', 'u+c < 100']))
v = {'a': 45, 'b': 35, 'c': 15}  # u = 65
sc += [spec('P(A) : 0,45', 0, v, 'correct', ['0{,}45']),
       spec('P(A) : fraction 9/20', 0, v, 'correct', [fr(Fr(9, 20))]),
       spec('P(A) : sans P(A∩B)', 0, v, 'incorrect', ['0{,}3'], ERR_SANS_C),
       spec('P(A) : P(A∩B) retirée', 0, v, 'incorrect', ['0{,}15'], ERR_SIGNE),
       spec('P(A) : P(B) oubliée', 0, v, 'incorrect', ['0{,}8'], ERR_SANS_B)]

# v5 — A et B incompatibles : P(A ∪ B) = P(A) + P(B), probabilités de 0,01 à 0,40
ERR_PRODUIT = ('Tu as multiplié : des évènements incompatibles n\'ont aucune issue commune, '
               '$P(A \\cap B) = 0$ et $P(A \\cup B) = P(A) + P(B)$.')
ERR_ZERO = ('$0$, c\'est $P(A \\cap B)$ : $A$ et $B$ n\'ont aucune issue commune, mais la réunion '
            'contient les issues de $A$ et celles de $B$.')
ERR_CONTRAIRE = ('Tu as calculé la probabilité que ni $A$ ni $B$ ne soit réalisé : on demande '
                 '$P(A \\cup B)$.')
vc.append(variation(
    'Lors d\'une expérience aléatoire, $A$ et $B$ sont deux évènements **incompatibles** tels que '
    '$P(A)={{eval:a/100;d}}$ et $P(B)={{eval:b/100;d}}$.\n\nCalcule $P(A \\cup B)$.\n\n'
    '$P(A \\cup B)=?$',
    [var('a', '1..40'), var('b', '1..40')],
    '{{eval:(a+b)/100}}',
    [erreur('{{eval:a*b/10000}}', ERR_PRODUIT, 'Produit des probabilités'),
     erreur('0', ERR_ZERO, 'P(A ∩ B) au lieu de P(A ∪ B)'),
     erreur('{{eval:1-(a+b)/100}}', ERR_CONTRAIRE, 'Contraire de la réunion')],
    ['$A$ et $B$ sont incompatibles : ils n\'ont aucune issue commune, donc $P(A \\cap B) = 0$.',
     RELATION + ' Ici, $P(A \\cup B) = P(A) + P(B)$.',
     '$P(A \\cup B) = {{eval:a/100;d}} + {{eval:b/100;d}} = ' + PRIMAIRE
     + '{ {{eval:(a+b)/100;d}} }$.'],
    'Deux évènements incompatibles ne peuvent pas se réaliser en même temps : que vaut '
    '$P(A \\cap B)$ ?',
    ['a != b', 'a+b != 50']))
v = {'a': 12, 'b': 35}
sc += [spec('Incompatibles : 0,47', 1, v, 'correct', ['0{,}47']),
       spec('Incompatibles : produit', 1, v, 'incorrect', ['0{,}042'], ERR_PRODUIT),
       spec('Incompatibles : 0', 1, v, 'incorrect', ['0'], ERR_ZERO),
       spec('Incompatibles : contraire', 1, v, 'incorrect', ['0{,}53'], ERR_CONTRAIRE)]

# v6 — depuis P(Ā), P(B̄) et P(A ∩ B) : trouver P(A ∪ B)
ERR_BARRES = ('Tu as utilisé $P(\\bar{A})$ et $P(\\bar{B})$ à la place de $P \\left( A \\right)$ et $P \\left( B \\right)$ : '
              'commence par $P(A) = 1 - P(\\bar{A})$.')
ERR_DOUBLE = ('Tu as additionné $P \\left( A \\right)$ et $P \\left( B \\right)$ sans retirer $P(A \\cap B)$ : ses issues sont '
              'comptées deux fois.')
ERR_COMPL = ('Tu as calculé $1 - P(A \\cup B)$ : on demande $P(A \\cup B)$.')
vc.append(variation(
    'Lors d\'une expérience aléatoire, $A$ et $B$ sont deux évènements tels que '
    '$P(\\bar{A})=0{,}{{eval:100-a}}$, $P(\\bar{B})=0{,}{{eval:100-b}}$ et '
    '$P(A \\cap B)=0{,}{{c}}$.\n\nCalcule $P(A \\cup B)$.\n\n$P(A \\cup B)=?$',
    VARS_AB,
    '{{eval:u/100}}',
    [erreur('{{eval:(200-a-b-c)/100}}', ERR_BARRES, 'P(Ā) prise pour P(A)'),
     erreur('{{eval:(a+b)/100}}', ERR_DOUBLE, 'P(A ∩ B) non retirée'),
     erreur('{{eval:(100-u)/100}}', ERR_COMPL, 'Contraire de la réunion')],
    ['$P(A) = 1 - P(\\bar{A}) = 1 - 0{,}{{eval:100-a}} = 0{,}{{a}}$ et $P(B) = 1 - 0{,}{{eval:100-b}} '
     '= 0{,}{{b}}$.',
     RELATION + ' Donc $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$.',
     '$P(A \\cup B) = 0{,}{{a}} + 0{,}{{b}} - 0{,}{{c}} = ' + PRIMAIRE + '{0{,}{{u}}}$.'],
    'Retrouve d\'abord $P(A)$ et $P(B)$ à partir des probabilités des évènements contraires.',
    CONDS_AB + ['a+b != 100', '2*u != 100']))
v = {'a': 45, 'b': 35, 'c': 15}  # u = 65 ; P(Ā) = 0,55, P(B̄) = 0,65
sc += [spec('Contraires : 0,65', 2, v, 'correct', ['0{,}65']),
       spec('Contraires : fraction 13/20', 2, v, 'correct', [fr(Fr(13, 20))]),
       spec('Contraires : P(Ā) prise pour P(A)', 2, v, 'incorrect', ['1{,}05'], ERR_BARRES),
       spec('Contraires : sans retirer', 2, v, 'incorrect', ['0{,}8'], ERR_DOUBLE),
       spec('Contraires : contraire', 2, v, 'incorrect', ['0{,}35'], ERR_COMPL)]

ajouter('cd2ffd9b', vc, sc)

# =============================================================================================
# F2, F3 — e73b947f « Probabilité d'un évènement » : 2 variations (4-048).
# =============================================================================================

ve, se = [], []


def premiers(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]


def liste(nombres):
    return ' ; '.join('$' + str(x) + '$' for x in nombres)


# v5 — urne numérotée de 1 à N : j de 1 à 7 « nombre premier », j de 8 à 14 « contient le chiffre
# c ». Les couples (N, c) retenus séparent les trois erreurs prévues (nombre cc ⩽ N).
CAS_PREMIERS = [20, 25, 30, 36, 40, 45, 50]
CAS_CHIFFRE = [(25, 1), (25, 2), (36, 3), (40, 2), (45, 4), (50, 3), (50, 4)]
CAS = [('p', n, None) for n in CAS_PREMIERS] + [('c', n, c) for n, c in CAS_CHIFFRE]


def favorables(cas):
    k, n, c = cas
    if k == 'p':
        return premiers(n)
    return [x for x in range(1, n + 1) if str(c) in str(x)]


def erreurs_cas(cas):
    """(1 compté premier ou c en unités seulement, 2 oublié ou c en dizaines seulement, impairs
    ou cc compté deux fois) : nombres de cas favorables comptés par l'élève."""
    k, n, c = cas
    if k == 'p':
        return len(premiers(n)) + 1, len(premiers(n)) - 1, (n + 1) // 2
    unites = len([x for x in range(1, n + 1) if x % 10 == c])
    dizaines = len([x for x in range(1, n + 1) if x // 10 == c or x == c])
    return unites, dizaines, unites + len([x for x in range(1, n + 1) if x // 10 == c])


for cas in CAS:
    assert len({len(favorables(cas)), *erreurs_cas(cas)}) == 4, cas

N_ = choix('j', [n for _, n, _ in CAS])
C_ = choix('j', [c or 0 for _, _, c in CAS])
FAV = choix('j', [len(favorables(x)) for x in CAS])
E1, E2, E3 = (choix('j', [erreurs_cas(x)[i] for x in CAS]) for i in range(3))
LISTE = choix('j', [liste(favorables(x)) for x in CAS])
PREMIER = 'j<=7'
ERR_UN = ('{{if:' + PREMIER + '|$1$ n\'est pas un nombre premier : il n\'a qu\'un seul diviseur.|Tu '
          'as compté les nombres dont le chiffre des unités est ${{c}}$ : ceux de ${{eval:10*c}}$ à '
          '${{eval:10*c+9}}$ contiennent aussi le chiffre ${{c}}$.}}')
ERR_DEUX = ('{{if:' + PREMIER + '|$2$ est un nombre premier : ses seuls diviseurs sont $1$ et $2$.|'
            'Tu as oublié des nombres dont le chiffre des unités est ${{c}}$, comme ${{eval:c+20}}$.}}')
ERR_TROIS = ('{{if:' + PREMIER + '|Un nombre impair n\'est pas forcément premier : $9 = 3 \\times 3$. '
             'Et $2$, pair, est premier.|Tu as compté ${{eval:11*c}}$ deux fois : il contient le '
             'chiffre ${{c}}$ deux fois, mais c\'est une seule boule.}}')
ve.append(variation(
    'Une urne contient ${{n}}$ boules numérotées de $1$ à ${{n}}$, indiscernables au toucher. On '
    'tire une boule au hasard.\n\nQuelle est la probabilité que le numéro tiré '
    '{{if:' + PREMIER + '|soit un nombre premier|contienne le chiffre ${{c}}$}} ? ' + REPONSE
    + '\n\n$$?$$',
    # Décomptes dans des variables : 14 {{if}} imbriqués dans la réponse dépassaient le plafond
    # d'imbrication de la liste blanche des réponses (student-answer-safety)
    [var('j', '1..14'), var('n', 'eval:' + N_), var('c', 'eval:' + C_), var('nf', 'eval:' + FAV),
     var('e1', 'eval:' + E1), var('e2', 'eval:' + E2), var('e3', 'eval:' + E3)],
    '{{eval:nf/n}}',
    [erreur('{{eval:e1/n}}', ERR_UN,
            '1 compté comme premier, ou chiffre des unités seulement'),
     erreur('{{eval:e2/n}}', ERR_DEUX, '2 oublié, ou chiffre des dizaines seulement'),
     erreur('{{eval:e3/n}}', ERR_TROIS, 'Nombres impairs, ou ' + 'cc compté deux fois')],
    ['Les ${{n}}$ boules ont la même chance d\'être tirées : '
     '$P=\\dfrac{\\text{nombre d\'issues favorables}}{\\text{nombre d\'issues}}$.',
     '{{if:' + PREMIER + '|Les nombres premiers de $1$ à ${{n}}$|Les numéros qui contiennent le '
     'chiffre ${{c}}$}} sont : ' + LISTE + '. Il y en a ${{nf}}$.',
     '$P=\\dfrac{ {{nf}} }{ {{n}} }=' + PRIMAIRE + '{ {{solution}} }$.'],
    '{{if:' + PREMIER + '|Un nombre premier a exactement deux diviseurs, $1$ et lui-même. Écris la '
    'liste de ceux qui vont jusqu\'à ${{n}}$.|Pense aux numéros dont ${{c}}$ est le chiffre des '
    'unités, et à ceux dont c\'est le chiffre des dizaines.}}'))
# n et c sont tirés par l'eval : la spec ne donne que j
for j, (k, n, c) in enumerate(CAS, start=1):
    if j not in (1, 4, 8, 13):
        continue
    nf = len(favorables((k, n, c)))
    e1, e2, e3 = erreurs_cas((k, n, c))
    v = {'j': j}
    nom = f'Urne de 1 à {n}, ' + ('premier' if k == 'p' else f'chiffre {c}')
    juste = Fr(nf, n)
    se += [spec(nom, 0, v, 'correct', [fr(juste)])]
    if juste.denominator != n:
        se += [spec(nom + ' : non réduite', 0, v, 'unoptimal_form', [brut(nf, n)],
                    violations=['reducedFractions'])]
    if k == 'p':
        m1 = '$1$ n\'est pas un nombre premier : il n\'a qu\'un seul diviseur.'
        m2 = '$2$ est un nombre premier : ses seuls diviseurs sont $1$ et $2$.'
        m3 = ('Un nombre impair n\'est pas forcément premier : $9 = 3 \\times 3$. Et $2$, pair, est '
              'premier.')
    else:
        m1 = (f'Tu as compté les nombres dont le chiffre des unités est ${c}$ : ceux de ${10 * c}$ '
              f'à ${10 * c + 9}$ contiennent aussi le chiffre ${c}$.')
        m2 = f'Tu as oublié des nombres dont le chiffre des unités est ${c}$, comme ${c + 20}$.'
        m3 = (f'Tu as compté ${11 * c}$ deux fois : il contient le chiffre ${c}$ deux fois, mais '
              f'c\'est une seule boule.')
    se += [spec(nom + ' : erreur 1', 0, v, 'incorrect', [fr(Fr(e1, n))], m1),
           spec(nom + ' : erreur 2', 0, v, 'incorrect', [fr(Fr(e2, n))], m2),
           spec(nom + ' : erreur 3', 0, v, 'incorrect', [fr(Fr(e3, n))], m3)]

# v6 — retrouver le nombre de boules bleues depuis P(verte) = p/q et le nombre de vertes k × p
FRACTIONS = [(1, 3), (2, 5), (3, 7), (3, 8), (2, 9), (1, 4), (3, 5), (4, 7), (5, 8), (2, 7)]
P_ = choix('f', [p for p, _ in FRACTIONS])
Q_ = choix('f', [q for _, q in FRACTIONS])
ERR_TOTAL = ('Tu as donné le nombre total de boules : retire les ${{eval:k*p}}$ vertes pour avoir '
             'les bleues.')
ERR_SANS_K = ('La fraction $\\dfrac{ {{p}} }{ {{q}} }$ ne donne pas le nombre de boules : l\'urne '
              'a ${{eval:k*p}}$ vertes, pas ${{p}}$.')
ERR_DENOM = ('${{q}}$ n\'est pas le nombre de boules : la fraction $\\dfrac{ {{p}} }{ {{q}} }$ '
             'est simplifiée. L\'urne a ${{eval:k*p}}$ vertes.')
ve.append(variation(
    'Une urne contient des boules vertes et des boules bleues, indiscernables au toucher. On tire '
    'une boule au hasard : la probabilité qu\'elle soit verte est $\\dfrac{ {{p}} }{ {{q}} }$.\n\n'
    'L\'urne contient ${{eval:k*p}}$ boules vertes. Combien contient-elle de boules bleues ?\n\n'
    '$$?$$',
    [var('f', '1..10'), var('k', '2..10'), var('p', 'eval:' + P_), var('q', 'eval:' + Q_)],
    '{{eval:k*(q-p)}}',
    [erreur('{{eval:k*q}}', ERR_TOTAL, 'Nombre total de boules'),
     erreur('{{eval:q-p}}', ERR_SANS_K, 'Fraction lue comme des effectifs'),
     erreur('{{q}}', ERR_DENOM, 'Dénominateur donné')],
    ['$P(\\text{verte})=\\dfrac{\\text{nombre de vertes}}{\\text{nombre de boules}}$, donc '
     '$\\dfrac{ {{eval:k*p}} }{\\text{nombre de boules}}=\\dfrac{ {{p}} }{ {{q}} }$.',
     '${{eval:k*p}} = {{k}} \\times {{p}}$ : le nombre de boules est ${{k}} \\times {{q}} = '
     '{{eval:k*q}}$.',
     'Il y a donc ${{eval:k*q}} - {{eval:k*p}} = ' + PRIMAIRE + '{ {{solution}} }$ boules bleues.'],
    'Cherche d\'abord le nombre total de boules : les ${{eval:k*p}}$ vertes en représentent '
    '$\\dfrac{ {{p}} }{ {{q}} }$.'))
for f, k in [(3, 4), (4, 2)]:
    p, q = FRACTIONS[f - 1]
    v = {'f': f, 'k': k}
    nom = f'Bleues, P(verte) = {p}/{q}, {k * p} vertes'
    se += [spec(nom, 1, v, 'correct', [str(k * (q - p))]),
           spec(nom + ' : total', 1, v, 'incorrect', [str(k * q)],
                f'Tu as donné le nombre total de boules : retire les ${k * p}$ vertes pour avoir '
                'les bleues.'),
           spec(nom + ' : sans k', 1, v, 'incorrect', [str(q - p)],
                f'La fraction $\\dfrac{{{p}}}{{{q}}}$ ne donne pas le nombre de boules : l\'urne '
                f'a ${k * p}$ vertes, pas ${p}$.'),
           spec(nom + ' : dénominateur', 1, v, 'incorrect', [str(q)],
                f'${q}$ n\'est pas le nombre de boules : la fraction $\\dfrac{{{p}}}{{{q}}}$ '
                f'est simplifiée. L\'urne a ${k * p}$ vertes.')]

ajouter('e73b947f', ve, se)

# =============================================================================================
# F4 — 247fddd1 « Évènement contraire » : 1 variation (4-079).
# =============================================================================================

vt, st = [], []

# v5 — gagner (g), match nul (n), perdre ; k = 0 « ne pas perdre », k = 1 « perdre »
JUSTE_T = '{{if:k==0|(g+n)/100|1-(g+n)/100}}'
ERR_T1 = ('{{if:k==0|« Ne pas perdre », c\'est gagner **ou** faire match nul : ce n\'est pas le '
          'contraire de « gagner ».|Tu as oublié le match nul : « perdre » est le contraire de '
          '« gagner ou faire match nul ».}}')
ERR_T2 = ('{{if:k==0|Tu as oublié le match nul : « ne pas perdre », c\'est gagner **ou** faire '
          'match nul.|Tu as calculé la probabilité de ne pas perdre : « perdre » en est le '
          'contraire.}}')
ERR_T3 = ('{{if:k==0|Tu as calculé la probabilité de perdre : « ne pas perdre » en est le '
          'contraire.|Tu as fait $1$ moins la probabilité du match nul seulement : retire aussi '
          'celle de gagner.}}')
vt.append(variation(
    'Lors d\'un match, une équipe peut gagner, faire match nul ou perdre. La probabilité qu\'elle '
    'gagne est ${{eval:g/100;d}}$ et celle qu\'elle fasse match nul est ${{eval:n/100;d}}$.\n\n'
    'Quelle est la probabilité qu\'elle {{if:k==0|ne perde pas|perde}} ? ' + REPONSE + '\n\n$$?$$',
    [var('k', '0..1'), var('g', '40..65'), var('n', '10..30')],
    '{{eval:' + JUSTE_T + '}}',
    [erreur('{{eval:1-g/100;d}}', ERR_T1,
            '1 − gagner (contraire de gagner, ou match nul oublié)'),
     erreur('{{eval:{{if:k==0|g/100|(g+n)/100}};d}}', ERR_T2,
            'Gagner seul, ou ne pas perdre au lieu de perdre'),
     erreur('{{eval:{{if:k==0|1-(g+n)/100|1-n/100}};d}}', ERR_T3,
            'Perdre au lieu de ne pas perdre, ou 1 − nul')],
    ['« Ne pas perdre », c\'est gagner ou faire match nul : deux issues qui ne peuvent pas se '
     'produire ensemble, donc $P(\\text{ne pas perdre}) = {{eval:g/100;d}} + {{eval:n/100;d}} = '
     '{{eval:(g+n)/100;d}}$.',
     '{{if:k==0|La probabilité cherchée est $' + PRIMAIRE + '{ {{eval:(g+n)/100;d}} }$.|« Perdre » est '
     'l\'évènement contraire de « ne pas perdre » : $P(\\text{perdre}) = 1 - {{eval:(g+n)/100;d}} '
     '= ' + PRIMAIRE + '{ {{eval:1-(g+n)/100;d}} }$.}}'],
    '{{if:k==0|Quelles issues du match réalisent « ne pas perdre » ?|Commence par la probabilité de '
    'ne pas perdre, puis passe à l\'évènement contraire.}}',
    ['g+n <= 90', 'g+n != 50', '2*g+n != 100', 'g-10*floor(g/10)!=0 || n-10*floor(n/10)!=0']))
for k, g, n in [(0, 52, 18), (1, 52, 18), (1, 45, 25)]:
    v = {'k': k, 'g': g, 'n': n}
    juste = Fr(g + n, 100) if k == 0 else 1 - Fr(g + n, 100)
    nom = ('Ne pas perdre' if k == 0 else 'Perdre') + f' g={g} n={n}'
    st += [spec(nom, 0, v, 'correct', [dec(juste)]),
           spec(nom + ' : fraction', 0, v, 'correct', [fr(juste)])]
    if k == 0:
        st += [spec(nom + ' : contraire de gagner', 0, v, 'incorrect', [dec(1 - Fr(g, 100))],
                    '« Ne pas perdre », c\'est gagner **ou** faire match nul : ce n\'est pas le '
                    'contraire de « gagner ».'),
               spec(nom + ' : nul oublié', 0, v, 'incorrect', [dec(Fr(g, 100))],
                    'Tu as oublié le match nul : « ne pas perdre », c\'est gagner **ou** faire '
                    'match nul.'),
               spec(nom + ' : perdre', 0, v, 'incorrect', [dec(1 - Fr(g + n, 100))],
                    'Tu as calculé la probabilité de perdre : « ne pas perdre » en est le '
                    'contraire.')]
    else:
        st += [spec(nom + ' : nul oublié', 0, v, 'incorrect', [dec(1 - Fr(g, 100))],
                    'Tu as oublié le match nul : « perdre » est le contraire de « gagner ou faire '
                    'match nul ».'),
               spec(nom + ' : ne pas perdre', 0, v, 'incorrect', [dec(Fr(g + n, 100))],
                    'Tu as calculé la probabilité de ne pas perdre : « perdre » en est le '
                    'contraire.'),
               spec(nom + ' : 1 − nul', 0, v, 'incorrect', [dec(1 - Fr(n, 100))],
                    'Tu as fait $1$ moins la probabilité du match nul seulement : retire aussi '
                    'celle de gagner.')]

# Q1 : le modèle gagne le niveau 2 et le point 2-498 (même nœud « probabilité simple »)
ajouter('247fddd1', vt, st, {'niveauxAjoutes': ['2'], 'pointsAjoutes': ['2-498']})
