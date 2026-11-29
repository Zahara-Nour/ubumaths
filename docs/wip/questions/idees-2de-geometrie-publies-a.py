"""Ajoute les variations validées (fiches V1 à V8 de la phase 0) à huit modèles publiés de Seconde
(géométrie repérée et vecteurs), exportés de prod dans scripts/questions/idees-2de-geometrie-publies/
(chantier idees-2de-geometrie).

Phase 0 du 2026-11-29 (validée par David, « je te suis ») :
- V1 → 576e8aed « Distance entre deux points » : (d) C est-il sur le cercle de centre A passant par
  B ? cases AB² et AC², puis Oui / Non (la comparaison des deux cases porte la réponse) ; AC est le
  quart de tour de AB, décalé de 1 en ordonnée une fois sur deux ; (e) C est-il sur la médiatrice
  de [AB] ? cases CA² et CB², puis Oui / Non (même construction, centrée en C).
- V2 → 59f818c4 « Coordonnées du milieu » : (d) A en q1-ièmes, B en q2-ièmes (q1 ≠ q2 dans
  {2 ; 3 ; 4}, fractions irréductibles non entières), réponse en fraction ; le corrigé réduit au même
  dénominateur.
- V3 → 5a97d95a « Coordonnées du vecteur AB » : (d) A en tiers, B en quarts (dénominateur commun 12) ;
  (e) image A' de A par la translation de vecteur u ; (f) antécédent A connaissant A' et u ;
  (g) D tel que CD = k AB (k entier de −4 à 4, sauf −1, 0, 1).
- V4 → b9f06686 « Coordonnées d'une somme » : (e) AB + CD depuis quatre points, B ≠ C (pas de
  Chasles) ; (f) AB − CD ; (g) u + v à coordonnées fractionnaires (u en q1-ièmes, v en q2-ièmes).
- V5 → da5554a9 « Vecteurs colinéaires, sur la figure » : (c) un couple (u, v) sur quadrillage, choix à
  plusieurs bonnes réponses (égaux, opposés, colinéaires, de même norme, de même sens) ; cinq genres
  de couples tirés à égalité : v = u, v = −u, v = 2u, v = −2u (colinéaire de sens contraire, pas
  opposé), v de même norme et de même sens apparent, non colinéaire (coordonnées échangées dans le
  même quadrant).
- V6 → 51192dc4 « Représenter la somme de deux vecteurs » : geste `tracer: vecteur u + v depuis A` ;
  (b) u = PQ et v = RS dessinés loin de A ; (c) v = AC part de A, u = PQ est ailleurs.
- V7 → 6e074f0e « Équation par deux points » : (d) y_A = y_B, droite horizontale y = c.
- V8 → e6552232 « Équation par un point et sa pente » : d passe par A et est parallèle à
  d' : y = mx + p ; (c) pente entière, (d) pente fractionnaire (A d'abscisse multiple de q).

Règles (couvrir-un-niveau.md § 5 et § 7) : les variations s'ajoutent À LA FIN (les réponses des élèves
gardent l'indice de leur variation) ; seuls `variations` et `testSpecs` changent, `shared` et les options
restent ceux de prod. Chaque variation a un coup de pouce (`hint`) qui ne donne pas la réponse, et
chaque case de saisie ses erreurs prévues (trois), chacune avec sa spec `incorrect` qui nomme son
message, écrit sous sa forme réécrite (`$AB^2$`, `$x_B - x_A$`). Une case choix ou un geste ne porte
pas d'erreurs prévues : ses specs fausses n'ont que le statut.

Pièges :
- une erreur prévue qui tombe sur la bonne réponse d'un tirage (p = q = 1 : p + q = p² + q²) est
  ignorée par le juge ; les specs prennent des tirages où toutes les erreurs diffèrent ;
- fractions : numérateur construit (s·(q·k + 1 + r·(q − 2)), r ∈ {0 ; 1}) plutôt que filtré, sinon
  les conditions épuisent les 100 essais du générateur ; q1 ≠ q2 aussi construit (q2 = 2 + (q1 − 2 + dq)
  mod 3) et le PPCM calculé sans gcd (`L`) ;
- V6 : 22 % (b) et 34 % (c) des tirages passent les conditions (simulé), loin de l'échec.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le relancer
réécrit l'ajout sans le doubler. Il finit par prettier sur les fichiers écrits (format de l'export).

Usage : python3 docs/wip/questions/idees-2de-geometrie-publies-a.py scripts/questions/idees-2de-geometrie-publies
"""
import json
import os
import subprocess
import sys

DOSSIER = sys.argv[1]

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'576e8aed': (3, 8), '59f818c4': (3, 7), '5a97d95a': (3, 8), 'b9f06686': (4, 8),
           'da5554a9': (2, 8), '51192dc4': (1, 6), '6e074f0e': (3, 10), 'e6552232': (2, 7)}

ECRITS = []


def spec(desc, vi, variables_, status, answers, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, kind=None):
    c = {'expectedAnswer': attendue}
    if kind:
        c['answerKind'] = kind
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu, k=0):
    return '\\textcolor{{{color:primary.' + str(k) + '}}}{' + contenu + '}'


def sel(v, valeurs):
    """Expression qui vaut valeurs[k] quand v == k (pour une variable `eval:`)."""
    return '(' + '+'.join(f'({x})*(1-min(abs(({v})-({k})),1))' for k, x in enumerate(valeurs)) + ')'


def selon(v, textes, k=0):
    """`{{if:v==0|…|{{if:v==1|…|…}}}}` : le texte numéro v."""
    if k == len(textes) - 1:
        return textes[k]
    return '{{if:' + v + '==' + str(k) + '|' + textes[k] + '|' + selon(v, textes, k + 1) + '}}'


def frac(n, q):
    """Fraction signée n/q (variables), le signe devant la barre."""
    return '{{if:' + n + '<0|-}}\\dfrac{ {{eval:abs(' + n + ')}} }{ {{' + q + '}} }'


def frac_p(n, q):
    """La même, entre parenthèses si elle est négative (après un signe)."""
    return ('{{if:' + n + '<0|\\left(-\\dfrac{ {{eval:abs(' + n + ')}} }{ {{' + q + '}} }\\right)|'
            '\\dfrac{ {{' + n + '}} }{ {{' + q + '}} }}}')


def numerateur(nom, q, kmax):
    """Variables d'un numérateur irréductible non multiple de q (q ∈ {2 ; 3 ; 4} : r·(q − 2))."""
    return [var('s' + nom, '1|-1'), var('k' + nom, '0..' + str(kmax)), var('r' + nom, '0|1'),
            var(nom, 'eval:(s' + nom + ')*((' + q + ')*(k' + nom + ')+1+(r' + nom + ')*((' + q + ')-2))')]


def num(s, k, r, q):
    """Le numérateur de `numerateur` (pour écrire les specs)."""
    return s * (q * k + 1 + r * (q - 2))


def distincts(points):
    """Conditions : points deux à deux distincts (couples d'expressions)."""
    c = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            (x1, y1), (x2, y2) = points[i], points[j]
            c.append(f'abs(({x1})-({x2}))+abs(({y1})-({y2})) > 0')
    return c


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    ECRITS.append(chemin)
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


REPERE_ON = 'Dans un repère orthonormé $(O\\,;\\vec{i},\\vec{j})$, '
REPERE = 'Dans un repère $(O\\,;\\vec{i},\\vec{j})$, '
CHOIX_OUI_NON = '```choix\nmelanger: non\n- Oui\n- Non\n```'

# =============================================================================================
# V1 — 576e8aed (3 variations d'origine : indices 3, 4)
# =============================================================================================
# Le second vecteur est le quart de tour (−s·q ; s·p) du premier (p ; q), décalé de w = ±1 en
# ordonnée quand z = 1 : (s·p + w)² ≠ p² toujours (2sp + w est impair), donc z dit la réponse.


def erreurs_carre(nom, dx, dy):
    """Trois erreurs prévues de la case nom² = dx² + dy² (dx, dy : expressions)."""
    return [
        erreur('\\sqrt{ {{eval:(' + dx + ')^2+(' + dy + ')^2}} }',
               'Tu as calculé $' + nom + '$ ; on demande $' + nom + '^2$, sans racine carrée.',
               'Racine carrée prise'),
        erreur('{{eval:(' + dx + ')+(' + dy + ')}}',
               'Élève chaque différence au carré avant d\'additionner.',
               'Différences non élevées au carré'),
        erreur('{{eval:((' + dx + ')+(' + dy + '))^2}}',
               'On additionne les carrés des différences, pas le carré de leur somme.',
               'Carré de la somme'),
    ]


VARS_QUART = [var('p', '1..5;±'), var('q', '1..5;±'), var('s', '1|-1'), var('z', '0|1'), var('h', '1|-1'),
              var('w', 'eval:(z)*(h)')]
DX2 = '-(s)*(q)'
DY2 = '(s)*(p)+(w)'

V1D = variation(
    REPERE_ON + 'on considère les points $A({{ax}}\\,;\\,{{ay}})$, $B({{eval:(ax)+(p)}}\\,;\\,{{eval:(ay)+(q)}})$ '
    'et $C({{eval:(ax)-(s)*(q)}}\\,;\\,{{eval:(ay)+(s)*(p)+(w)}})$.\n\nPour savoir si le point $C$ est sur le '
    'cercle de centre $A$ passant par $B$, calcule $AB^2$ et $AC^2$.\n\n$AB^2=?$ et $AC^2=?$\n\nLe point $C$ '
    'est-il sur ce cercle ?\n\n' + CHOIX_OUI_NON,
    VARS_QUART + [var('ax', '-5..5'), var('ay', '-5..5')],
    [case('{{eval:(p)^2+(q)^2}}', erreurs_carre('AB', 'p', 'q')),
     case('{{eval:(' + DX2 + ')^2+(' + DY2 + ')^2}}', erreurs_carre('AC', DX2, DY2)),
     case('{{z}}')],
    ['Le cercle de centre $A$ passant par $B$ a pour rayon $AB$ : $C$ est sur ce cercle si et seulement si '
     '$AC=AB$. On compare $AB^2$ et $AC^2$ (sans racine, c\'est plus simple).',
     '$AB^2=(x_B-x_A)^2+(y_B-y_A)^2={{p;()}}^2+{{q;()}}^2=' + couleur('{{eval:(p)^2+(q)^2}}') + '$ et '
     '$AC^2={{eval:' + DX2 + ';()}}^2+{{eval:' + DY2 + ';()}}^2=' + couleur('{{eval:(' + DX2 + ')^2+(' + DY2
     + ')^2}}', 1) + '$.',
     '{{if:z==0|$AB^2=AC^2$, donc $AC=AB$ : **le point $C$ est sur le cercle**.|$AB^2\\neq AC^2$, donc '
     '$AC\\neq AB$ : **le point $C$ n\'est pas sur le cercle**.}}'],
    'Tous les points du cercle sont à la distance $AB$ de son centre $A$. En repère orthonormé, '
    '$AB^2=(x_B-x_A)^2+(y_B-y_A)^2$.',
)
# A(0 ; 0), B(3 ; 1), C(−1 ; 3) : AB² = AC² = 10
S_V1D = {'p': 3, 'q': 1, 's': 1, 'z': 0, 'h': 1, 'w': 0, 'ax': 0, 'ay': 0}
# A(1 ; −2), B(3 ; −5), C(−2 ; −5) : AC = (−3 ; −3), AB² = 13, AC² = 18
S_V1D2 = {'p': 2, 'q': -3, 's': -1, 'z': 1, 'h': -1, 'w': -1, 'ax': 1, 'ay': -2}
SPECS_V1D = [
    spec('AB² = AC² = 10 : sur le cercle', 0, S_V1D, 'correct', ['10', '10', '0']),
    spec('Erreur : « Non »', 0, S_V1D, 'incorrect', ['10', '10', '1']),
    spec('Erreur : AB (√10)', 0, S_V1D, 'incorrect', ['\\sqrt{10}', '10', '0'],
         'Tu as calculé $AB$ ; on demande $AB^2$, sans racine carrée.'),
    spec('Erreur : 3 + 1 = 4', 0, S_V1D, 'incorrect', ['4', '10', '0'],
         'Élève chaque différence au carré avant d\'additionner.'),
    spec('Erreur : (3 + 1)² = 16', 0, S_V1D, 'incorrect', ['16', '10', '0'],
         'On additionne les carrés des différences, pas le carré de leur somme.'),
    spec('AB² = 13, AC² = 18 : pas sur le cercle', 0, S_V1D2, 'correct', ['13', '18', '1']),
    spec('Erreur : AC (√18)', 0, S_V1D2, 'incorrect', ['13', '3\\sqrt{2}', '1'],
         'Tu as calculé $AC$ ; on demande $AC^2$, sans racine carrée.'),
    spec('Erreur : −3 − 3 = −6', 0, S_V1D2, 'incorrect', ['13', '-6', '1'],
         'Élève chaque différence au carré avant d\'additionner.'),
    spec('Erreur : (−6)² = 36', 0, S_V1D2, 'incorrect', ['13', '36', '1'],
         'On additionne les carrés des différences, pas le carré de leur somme.'),
]

V1E = variation(
    REPERE_ON + 'on considère les points $A({{eval:(cx)+(p)}}\\,;\\,{{eval:(cy)+(q)}})$, '
    '$B({{eval:(cx)-(s)*(q)}}\\,;\\,{{eval:(cy)+(s)*(p)+(w)}})$ et $C({{cx}}\\,;\\,{{cy}})$.\n\nPour savoir si le '
    'point $C$ est sur la médiatrice du segment $[AB]$, calcule $CA^2$ et $CB^2$.\n\n$CA^2=?$ et $CB^2=?$\n\n'
    'Le point $C$ est-il sur la médiatrice de $[AB]$ ?\n\n' + CHOIX_OUI_NON,
    VARS_QUART + [var('cx', '-4..4'), var('cy', '-4..4')],
    [case('{{eval:(p)^2+(q)^2}}', erreurs_carre('CA', 'p', 'q')),
     case('{{eval:(' + DX2 + ')^2+(' + DY2 + ')^2}}', erreurs_carre('CB', DX2, DY2)),
     case('{{z}}')],
    ['La médiatrice de $[AB]$ est l\'ensemble des points **à égale distance** de $A$ et de $B$ : $C$ est sur '
     'la médiatrice si et seulement si $CA=CB$. On compare $CA^2$ et $CB^2$ (sans racine, c\'est plus simple).',
     '$CA^2=(x_A-x_C)^2+(y_A-y_C)^2={{p;()}}^2+{{q;()}}^2=' + couleur('{{eval:(p)^2+(q)^2}}') + '$ et '
     '$CB^2={{eval:' + DX2 + ';()}}^2+{{eval:' + DY2 + ';()}}^2=' + couleur('{{eval:(' + DX2 + ')^2+(' + DY2
     + ')^2}}', 1) + '$.',
     '{{if:z==0|$CA^2=CB^2$, donc $CA=CB$ : **le point $C$ est sur la médiatrice de $[AB]$**.|$CA^2\\neq CB^2$, '
     'donc $CA\\neq CB$ : **le point $C$ n\'est pas sur la médiatrice de $[AB]$**.}}'],
    'Un point est sur la médiatrice de $[AB]$ quand il est à la même distance de $A$ et de $B$. En repère '
    'orthonormé, $CA^2=(x_A-x_C)^2+(y_A-y_C)^2$.',
)
# C(1 ; 2), A(3 ; 6), B(−3 ; 4) : CA = (2 ; 4), CB = (−4 ; 2), CA² = CB² = 20
S_V1E = {'p': 2, 'q': 4, 's': 1, 'z': 0, 'h': 1, 'w': 0, 'cx': 1, 'cy': 2}
# C(0 ; −1), A(−1 ; 2), B(3 ; −1) : CA = (−1 ; 3), CB = (3 ; 0), CA² = 10, CB² = 9
S_V1E2 = {'p': -1, 'q': 3, 's': 1, 'z': 1, 'h': 1, 'w': 1, 'cx': 0, 'cy': -1}
SPECS_V1E = [
    spec('CA² = CB² = 20 : sur la médiatrice', 1, S_V1E, 'correct', ['20', '20', '0']),
    spec('Erreur : « Non »', 1, S_V1E, 'incorrect', ['20', '20', '1']),
    spec('Erreur : CA (√20)', 1, S_V1E, 'incorrect', ['2\\sqrt{5}', '20', '0'],
         'Tu as calculé $CA$ ; on demande $CA^2$, sans racine carrée.'),
    spec('Erreur : 2 + 4 = 6', 1, S_V1E, 'incorrect', ['6', '20', '0'],
         'Élève chaque différence au carré avant d\'additionner.'),
    spec('Erreur : (2 + 4)² = 36', 1, S_V1E, 'incorrect', ['36', '20', '0'],
         'On additionne les carrés des différences, pas le carré de leur somme.'),
    spec('CA² = 10, CB² = 9 : pas sur la médiatrice', 1, S_V1E2, 'correct', ['10', '9', '1']),
    spec('Erreur : « Oui »', 1, S_V1E2, 'incorrect', ['10', '9', '0']),
    spec('Erreur : CB = 3', 1, S_V1E2, 'incorrect', ['10', '3', '1'],
         'Tu as calculé $CB$ ; on demande $CB^2$, sans racine carrée.'),
]
ajouter('576e8aed', [V1D, V1E], SPECS_V1D + SPECS_V1E)

# =============================================================================================
# V2 — 59f818c4 (3 variations d'origine : indice 3)
# =============================================================================================
# A en q1-ièmes, B en q2-ièmes, q1 ≠ q2 : deux fractions irréductibles de dénominateurs différents ne
# sont jamais égales (x_A ≠ x_B) et leur somme n'est jamais nulle.

PAIR = '(1-((Q)-2*floor((Q)/2)))'
VARS_DEUX_DEN = [var('q1', '2..4'), var('dq', '1..2'),
                 var('q2', 'eval:2+((q1)-2+(dq))-3*floor(((q1)-2+(dq))/3)'),
                 var('L', 'eval:(q1)*(q2)/(1+' + PAIR.replace('Q', 'q1') + '*' + PAIR.replace('Q', 'q2') + ')')]


def lcm(a, b):
    return {(2, 3): 6, (3, 2): 6, (2, 4): 4, (4, 2): 4, (3, 4): 12, (4, 3): 12}[(a, b)]


def somme_l(a, b):
    """a/q1 + b/q2 réduits au même dénominateur L (numérateurs ajoutés sur une seule barre)."""
    return (frac(a, 'q1') + '+' + frac_p(b, 'q2') + '=\\dfrac{ {{eval:(' + a + ')*(L)/(q1)}}+{{eval:(' + b
            + ')*(L)/(q2);()}} }{ {{L}} }')


def erreurs_milieu(a, b):
    """Erreurs prévues de la coordonnée du milieu de a/q1 et b/q2."""
    return [
        erreur('{{eval:((' + b + ')/(q2)-(' + a + ')/(q1))/2}}',
               'Le milieu se calcule avec la somme des coordonnées, pas avec leur différence.',
               'Différence au lieu de la somme'),
        erreur('{{eval:(' + a + ')/(q1)+(' + b + ')/(q2)}}',
               'N\'oublie pas de diviser la somme par $2$.',
               'Somme non divisée par 2'),
        erreur('{{eval:((' + a + ')+(' + b + '))/((q1)+(q2))/2}}',
               'On n\'additionne pas les dénominateurs : réduis d\'abord les deux fractions au même dénominateur.',
               'Numérateurs et dénominateurs additionnés'),
    ]


def coord_milieu(a, b, k):
    """x_A + x_B au même dénominateur, puis la moitié (S<a> : numérateur de la somme sur L)."""
    return (somme_l(a, b) + '=' + frac('S' + a, 'L') + '$, donc $' + ('x' if k == 0 else 'y')
            + '_I=\\dfrac{1}{2}\\times' + frac_p('S' + a, 'L') + '=' + couleur('{{eval:(S' + a + ')/(2*(L))}}', k))


V2D = variation(
    REPERE + 'on considère les points $A\\left(' + frac('xa', 'q1') + '\\,;\\,' + frac('ya', 'q1') + '\\right)$ et '
    '$B\\left(' + frac('xb', 'q2') + '\\,;\\,' + frac('yb', 'q2') + '\\right)$.\n\nDonne les coordonnées du milieu '
    '$I$ du segment $[AB]$, en valeurs exactes.\n\n$$I(?\\,;\\,?)$$',
    VARS_DEUX_DEN + numerateur('xa', 'q1', 1) + numerateur('ya', 'q1', 1) + numerateur('xb', 'q2', 1)
    + numerateur('yb', 'q2', 1)
    + [var('Sxa', 'eval:(xa)*(L)/(q1)+(xb)*(L)/(q2)'), var('Sya', 'eval:(ya)*(L)/(q1)+(yb)*(L)/(q2)')],
    [case('{{eval:((xa)/(q1)+(xb)/(q2))/2}}', erreurs_milieu('xa', 'xb')),
     case('{{eval:((ya)/(q1)+(yb)/(q2))/2}}', erreurs_milieu('ya', 'yb'))],
    ['Le milieu $I$ de $[AB]$ a pour coordonnées les **moyennes** de celles de $A$ et $B$ : '
     '$x_I=\\dfrac{x_A+x_B}{2}$ et $y_I=\\dfrac{y_A+y_B}{2}$. On additionne les fractions au même dénominateur '
     '${{L}}$.',
     '$x_A+x_B=' + coord_milieu('xa', 'xb', 0) + '$.',
     '$y_A+y_B=' + coord_milieu('ya', 'yb', 1) + '$.'],
    'Le milieu a pour coordonnées les moyennes de celles de $A$ et $B$. Pour additionner deux fractions, mets-les '
    'd\'abord au même dénominateur.',
)


def v2d(q1, dq, xa, ya, xb, yb):
    """xa… : (s, k, r) de chaque numérateur."""
    q2 = 2 + (q1 - 2 + dq) % 3
    L = lcm(q1, q2)
    d = {'q1': q1, 'dq': dq, 'q2': q2, 'L': L}
    n = {}
    for nom, (s, k, r), q in (('xa', xa, q1), ('ya', ya, q1), ('xb', xb, q2), ('yb', yb, q2)):
        d['s' + nom], d['k' + nom], d['r' + nom] = s, k, r
        n[nom] = d[nom] = num(s, k, r, q)
    d['Sxa'] = n['xa'] * L // q1 + n['xb'] * L // q2
    d['Sya'] = n['ya'] * L // q1 + n['yb'] * L // q2
    return d


# A(1/2 ; −3/2), B(2/3 ; −4/3) : x_I = 7/12, y_I = −17/12
S_V2D = v2d(2, 1, (1, 0, 0), (-1, 1, 0), (1, 0, 1), (-1, 1, 0))
# A(3/4 ; −1/4), B(1/2 ; 3/2) : x_I = 5/8, y_I = 5/8
S_V2D2 = v2d(4, 1, (1, 0, 1), (-1, 0, 0), (1, 0, 0), (1, 1, 0))
SPECS_V2D = [
    spec('A(1/2 ; −3/2), B(2/3 ; −4/3) → I(7/12 ; −17/12)', 0, S_V2D, 'correct',
         ['\\frac{7}{12}', '-\\frac{17}{12}']),
    spec('Écrit avec \\dfrac', 0, S_V2D, 'correct', ['\\dfrac{7}{12}', '-\\dfrac{17}{12}']),
    spec('Erreur : différence / 2 (1/12)', 0, S_V2D, 'incorrect', ['\\frac{1}{12}', '-\\frac{17}{12}'],
         'Le milieu se calcule avec la somme des coordonnées, pas avec leur différence.'),
    spec('Erreur : somme non divisée (7/6)', 0, S_V2D, 'incorrect', ['\\frac{7}{6}', '-\\frac{17}{12}'],
         'N\'oublie pas de diviser la somme par $2$.'),
    spec('Erreur : (1 + 2)/(2 + 3)/2 = 3/10', 0, S_V2D, 'incorrect', ['\\frac{3}{10}', '-\\frac{17}{12}'],
         'On n\'additionne pas les dénominateurs : réduis d\'abord les deux fractions au même dénominateur.'),
    spec('A(3/4 ; −1/4), B(1/2 ; 3/2) → I(5/8 ; 5/8)', 0, S_V2D2, 'correct', ['\\frac{5}{8}', '\\frac{5}{8}']),
    spec('En décimal (0,625)', 0, S_V2D2, 'correct', ['0.625', '0.625']),
    spec('Erreur : y, différence / 2 (7/8)', 0, S_V2D2, 'incorrect', ['\\frac{5}{8}', '\\frac{7}{8}'],
         'Le milieu se calcule avec la somme des coordonnées, pas avec leur différence.'),
]
ajouter('59f818c4', [V2D], SPECS_V2D)

# =============================================================================================
# V3 — 5a97d95a (3 variations d'origine : indices 3 à 6)
# =============================================================================================

ETAPE_AB = ('$\\overrightarrow{AB}\\begin{pmatrix}x_B-x_A\\\\y_B-y_A\\end{pmatrix}$ : on retranche les coordonnées '
            'de l\'origine $A$ à celles de l\'extrémité $B$.')


def erreurs_tiers_quarts(a, b):
    """Erreurs de b/4 − a/3."""
    return [
        erreur('{{eval:(' + a + ')/3-(' + b + ')/4}}',
               'Tu as calculé les coordonnées de $A$ moins celles de $B$ : c\'est l\'origine qu\'on retranche à '
               'l\'extrémité.',
               'A − B'),
        erreur('{{eval:(' + b + ')-(' + a + ')}}',
               'On ne soustrait pas les dénominateurs : réduis d\'abord les deux fractions au dénominateur $12$.',
               'Numérateurs et dénominateurs soustraits'),
        erreur('{{eval:((' + b + ')-(' + a + '))/12}}',
               'Pour passer au dénominateur $12$, multiplie aussi les numérateurs : par $3$ pour les quarts, par $4$ '
               'pour les tiers.',
               'Numérateurs non multipliés'),
    ]


def diff_12(a, b, k):
    return (frac(b, 'q4') + '-' + frac_p(a, 'q3') + '=\\dfrac{ {{eval:3*(' + b + ')}}-{{eval:4*(' + a + ');()}} }{12}='
            + couleur('{{eval:(' + b + ')/4-(' + a + ')/3}}', k))


V3D = variation(
    REPERE + 'on considère les points $A\\left(' + frac('xa', 'q3') + '\\,;\\,' + frac('ya', 'q3') + '\\right)$ et '
    '$B\\left(' + frac('xb', 'q4') + '\\,;\\,' + frac('yb', 'q4') + '\\right)$.\n\nDonne les coordonnées du vecteur '
    '$\\overrightarrow{AB}$, en valeurs exactes.\n\n$$\\overrightarrow{AB}\\begin{pmatrix}?\\\\?\\end{pmatrix}$$',
    [var('q3', '3'), var('q4', '4')] + numerateur('xa', 'q3', 2) + numerateur('ya', 'q3', 2)
    + numerateur('xb', 'q4', 2) + numerateur('yb', 'q4', 2),
    [case('{{eval:(xb)/4-(xa)/3}}', erreurs_tiers_quarts('xa', 'xb')),
     case('{{eval:(yb)/4-(ya)/3}}', erreurs_tiers_quarts('ya', 'yb'))],
    [ETAPE_AB + ' Les tiers et les quarts se retranchent au même dénominateur $12$.',
     '$x_B-x_A=' + diff_12('xa', 'xb', 0) + '$.',
     '$y_B-y_A=' + diff_12('ya', 'yb', 1) + '$.'],
    'Les coordonnées de $\\overrightarrow{AB}$ sont $x_B-x_A$ et $y_B-y_A$. Pour soustraire des tiers et des quarts, '
    'mets-les d\'abord au même dénominateur.',
)


def v3d(xa, ya, xb, yb):
    d = {'q3': 3, 'q4': 4}
    for nom, (s, k, r), q in (('xa', xa, 3), ('ya', ya, 3), ('xb', xb, 4), ('yb', yb, 4)):
        d['s' + nom], d['k' + nom], d['r' + nom] = s, k, r
        d[nom] = num(s, k, r, q)
    return d


# A(1/3 ; −4/3), B(3/4 ; −1/4) : AB(5/12 ; 13/12)
S_V3D = v3d((1, 0, 0), (-1, 1, 0), (1, 0, 1), (-1, 0, 0))
SPECS_V3D = [
    spec('A(1/3 ; −4/3), B(3/4 ; −1/4) → (5/12 ; 13/12)', 0, S_V3D, 'correct', ['\\frac{5}{12}', '\\frac{13}{12}']),
    spec('Erreur : A − B', 0, S_V3D, 'incorrect', ['-\\frac{5}{12}', '\\frac{13}{12}'],
         'Tu as calculé les coordonnées de $A$ moins celles de $B$ : c\'est l\'origine qu\'on retranche à '
         'l\'extrémité.'),
    spec('Erreur : (3 − 1)/(4 − 3) = 2', 0, S_V3D, 'incorrect', ['2', '\\frac{13}{12}'],
         'On ne soustrait pas les dénominateurs : réduis d\'abord les deux fractions au dénominateur $12$.'),
    spec('Erreur : (3 − 1)/12 = 1/6', 0, S_V3D, 'incorrect', ['\\frac{1}{6}', '\\frac{13}{12}'],
         'Pour passer au dénominateur $12$, multiplie aussi les numérateurs : par $3$ pour les quarts, par $4$ '
         'pour les tiers.'),
    spec('Erreur : y, (−1 + 4)/12 = 1/4', 0, S_V3D, 'incorrect', ['\\frac{5}{12}', '\\frac{1}{4}'],
         'Pour passer au dénominateur $12$, multiplie aussi les numérateurs : par $3$ pour les quarts, par $4$ '
         'pour les tiers.'),
]

# (e) image par une translation
V3E = variation(
    REPERE + 'on considère le point $A({{ax}}\\,;\\,{{ay}})$ et le vecteur '
    '$\\vec{u}\\begin{pmatrix}{{u1}}\\\\{{u2}}\\end{pmatrix}$.\n\nDonne les coordonnées du point $A\'$, image de $A$ '
    'par la translation de vecteur $\\vec{u}$.\n\n$$A\'(?\\,;\\,?)$$',
    [var('ax', '-6..6'), var('ay', '-6..6'), var('u1', '1..6;±'), var('u2', '1..6;±')],
    [case('{{eval:(ax)+(u1)}}', [
        erreur('{{eval:(ax)-(u1)}}', 'Tu as soustrait : on ajoute les coordonnées de $\\vec{u}$ à celles de $A$.',
               'Soustraction'),
        erreur('{{eval:(u1)-(ax)}}', 'On cherche un point, pas un vecteur : ajoute les coordonnées de $\\vec{u}$ à '
               'celles de $A$.', 'u − A'),
        erreur('{{eval:(ax)+(u2)}}', 'Abscisse avec abscisse : l\'abscisse de $A\'$ utilise la première coordonnée '
               'de $\\vec{u}$.', 'Coordonnées de u échangées')]),
     case('{{eval:(ay)+(u2)}}', [
        erreur('{{eval:(ay)-(u2)}}', 'Tu as soustrait : on ajoute les coordonnées de $\\vec{u}$ à celles de $A$.',
               'Soustraction'),
        erreur('{{eval:(u2)-(ay)}}', 'On cherche un point, pas un vecteur : ajoute les coordonnées de $\\vec{u}$ à '
               'celles de $A$.', 'u − A'),
        erreur('{{eval:(ay)+(u1)}}', 'Ordonnée avec ordonnée : l\'ordonnée de $A\'$ utilise la seconde coordonnée '
               'de $\\vec{u}$.', 'Coordonnées de u échangées')])],
    ['$A\'$ est l\'image de $A$ par la translation de vecteur $\\vec{u}$ : $\\overrightarrow{AA\'}=\\vec{u}$, donc '
     '$x_{A\'}-x_A={{u1}}$ et $y_{A\'}-y_A={{u2}}$. On **ajoute** les coordonnées de $\\vec{u}$ à celles de $A$.',
     '$x_{A\'}={{ax}}+{{u1;()}}=' + couleur('{{eval:(ax)+(u1)}}') + '$ et $y_{A\'}={{ay}}+{{u2;()}}='
     + couleur('{{eval:(ay)+(u2)}}', 1) + '$.'],
    'Translater $A$ de vecteur $\\vec{u}$, c\'est le déplacer de $\\vec{u}$ : $\\overrightarrow{AA\'}=\\vec{u}$.',
    conditions=['abs(ax+u1) <= 9', 'abs(ay+u2) <= 9'],
)
S_V3E = {'ax': 2, 'ay': -3, 'u1': -5, 'u2': 4}
SPECS_V3E = [
    spec('A(2 ; −3), u(−5 ; 4) → A\'(−3 ; 1)', 1, S_V3E, 'correct', ['-3', '1']),
    spec('Erreur : A − u (7 ; …)', 1, S_V3E, 'incorrect', ['7', '1'],
         'Tu as soustrait : on ajoute les coordonnées de $\\vec{u}$ à celles de $A$.'),
    spec('Erreur : u − A (−7 ; …)', 1, S_V3E, 'incorrect', ['-7', '1'],
         'On cherche un point, pas un vecteur : ajoute les coordonnées de $\\vec{u}$ à celles de $A$.'),
    spec('Erreur : 2 + 4 = 6', 1, S_V3E, 'incorrect', ['6', '1'],
         'Abscisse avec abscisse : l\'abscisse de $A\'$ utilise la première coordonnée de $\\vec{u}$.'),
    spec('Erreur : y, −3 − 4 = −7', 1, S_V3E, 'incorrect', ['-3', '-7'],
         'Tu as soustrait : on ajoute les coordonnées de $\\vec{u}$ à celles de $A$.'),
]

# (f) antécédent par une translation
V3F = variation(
    REPERE + 'le point $A\'({{bx}}\\,;\\,{{by}})$ est l\'image d\'un point $A$ par la translation de vecteur '
    '$\\vec{u}\\begin{pmatrix}{{u1}}\\\\{{u2}}\\end{pmatrix}$.\n\nDonne les coordonnées du point $A$.\n\n'
    '$$A(?\\,;\\,?)$$',
    [var('bx', '-6..6'), var('by', '-6..6'), var('u1', '1..6;±'), var('u2', '1..6;±')],
    [case('{{eval:(bx)-(u1)}}', [
        erreur('{{eval:(bx)+(u1)}}', 'Tu as appliqué la translation à $A\'$ : c\'est $A$ qu\'elle envoie sur '
               '$A\'$, il faut donc retirer $\\vec{u}$.', 'A\' + u'),
        erreur('{{eval:(u1)-(bx)}}', 'Tu as calculé $x_{\\vec{u}}-x_{A\'}$ : c\'est l\'inverse, '
               '$x_A=x_{A\'}-x_{\\vec{u}}$.', 'u − A\''),
        erreur('{{eval:(bx)-(u2)}}', 'Abscisse avec abscisse : l\'abscisse de $A$ utilise la première coordonnée '
               'de $\\vec{u}$.', 'Coordonnées de u échangées')]),
     case('{{eval:(by)-(u2)}}', [
        erreur('{{eval:(by)+(u2)}}', 'Tu as appliqué la translation à $A\'$ : c\'est $A$ qu\'elle envoie sur '
               '$A\'$, il faut donc retirer $\\vec{u}$.', 'A\' + u'),
        erreur('{{eval:(u2)-(by)}}', 'Tu as calculé $y_{\\vec{u}}-y_{A\'}$ : c\'est l\'inverse, '
               '$y_A=y_{A\'}-y_{\\vec{u}}$.', 'u − A\''),
        erreur('{{eval:(by)-(u1)}}', 'Ordonnée avec ordonnée : l\'ordonnée de $A$ utilise la seconde coordonnée '
               'de $\\vec{u}$.', 'Coordonnées de u échangées')])],
    ['La translation de vecteur $\\vec{u}$ envoie $A$ sur $A\'$ : $\\overrightarrow{AA\'}=\\vec{u}$, donc '
     '$x_{A\'}-x_A={{u1}}$, soit $x_A=x_{A\'}-({{u1}})$. On **retranche** les coordonnées de $\\vec{u}$ à celles '
     'de $A\'$.',
     '$x_A={{bx}}-{{u1;()}}=' + couleur('{{eval:(bx)-(u1)}}') + '$ et $y_A={{by}}-{{u2;()}}='
     + couleur('{{eval:(by)-(u2)}}', 1) + '$.'],
    'La translation envoie $A$ sur $A\'$ : $\\overrightarrow{AA\'}=\\vec{u}$. On connaît l\'extrémité $A\'$, on '
    'cherche l\'origine $A$.',
    conditions=['abs(bx-u1) <= 9', 'abs(by-u2) <= 9'],
)
S_V3F = {'bx': 1, 'by': -2, 'u1': 3, 'u2': -5}
SPECS_V3F = [
    spec('A\'(1 ; −2), u(3 ; −5) → A(−2 ; 3)', 2, S_V3F, 'correct', ['-2', '3']),
    spec('Erreur : A\' + u (4 ; −7)', 2, S_V3F, 'incorrect', ['4', '3'],
         'Tu as appliqué la translation à $A\'$ : c\'est $A$ qu\'elle envoie sur $A\'$, il faut donc retirer '
         '$\\vec{u}$.'),
    spec('Erreur : u − A\' (2)', 2, S_V3F, 'incorrect', ['2', '3'],
         'Tu as calculé $x_{\\vec{u}}-x_{A\'}$ : c\'est l\'inverse, $x_A=x_{A\'}-x_{\\vec{u}}$.'),
    spec('Erreur : 1 − (−5) = 6', 2, S_V3F, 'incorrect', ['6', '3'],
         'Abscisse avec abscisse : l\'abscisse de $A$ utilise la première coordonnée de $\\vec{u}$.'),
    spec('Erreur : y, A\' + u (−7)', 2, S_V3F, 'incorrect', ['-2', '-7'],
         'Tu as appliqué la translation à $A\'$ : c\'est $A$ qu\'elle envoie sur $A\'$, il faut donc retirer '
         '$\\vec{u}$.'),
]

# (g) CD = k AB
V3G = variation(
    REPERE + 'on considère les points $A({{ax}}\\,;\\,{{ay}})$, $B({{eval:(ax)+(u1)}}\\,;\\,{{eval:(ay)+(u2)}})$ et '
    '$C({{cx}}\\,;\\,{{cy}})$.\n\nDonne les coordonnées du point $D$ tel que '
    '$\\overrightarrow{CD}={{k}}\\overrightarrow{AB}$.\n\n$$D(?\\,;\\,?)$$',
    [var('ax', '-5..5'), var('ay', '-5..5'), var('u1', '1..3;±'), var('u2', '1..3;±'), var('cx', '-5..5'),
     var('cy', '-5..5'), var('k', '2..4;±')],
    [case('{{eval:(cx)+(k)*(u1)}}', [
        erreur('{{eval:(cx)+(u1)}}', 'N\'oublie pas le coefficient : $\\overrightarrow{CD}$ vaut ${{k}}$ fois '
               '$\\overrightarrow{AB}$.', 'Coefficient oublié'),
        erreur('{{eval:(k)*(u1)}}', 'Ce sont les coordonnées du vecteur $\\overrightarrow{CD}$ : ajoute-les à '
               'celles de $C$ pour avoir le point $D$.', 'Vecteur au lieu du point'),
        erreur('{{eval:(cx)-(k)*(u1)}}', '$\\overrightarrow{AB}$ se calcule $x_B-x_A$ : extrémité moins origine.',
               'AB à l\'envers')]),
     case('{{eval:(cy)+(k)*(u2)}}', [
        erreur('{{eval:(cy)+(u2)}}', 'N\'oublie pas le coefficient : $\\overrightarrow{CD}$ vaut ${{k}}$ fois '
               '$\\overrightarrow{AB}$.', 'Coefficient oublié'),
        erreur('{{eval:(k)*(u2)}}', 'Ce sont les coordonnées du vecteur $\\overrightarrow{CD}$ : ajoute-les à '
               'celles de $C$ pour avoir le point $D$.', 'Vecteur au lieu du point'),
        erreur('{{eval:(cy)-(k)*(u2)}}', '$\\overrightarrow{AB}$ se calcule $y_B-y_A$ : extrémité moins origine.',
               'AB à l\'envers')])],
    [ETAPE_AB + ' $\\overrightarrow{AB}\\begin{pmatrix}{{eval:(ax)+(u1)}}-{{ax;()}}\\\\{{eval:(ay)+(u2)}}-{{ay;()}}'
     '\\end{pmatrix}$, soit $\\overrightarrow{AB}\\begin{pmatrix}{{u1}}\\\\{{u2}}\\end{pmatrix}$.',
     '$\\overrightarrow{CD}={{k}}\\overrightarrow{AB}$ a pour coordonnées $\\begin{pmatrix}{{k}}\\times{{u1;()}}\\\\'
     '{{k}}\\times{{u2;()}}\\end{pmatrix}=\\begin{pmatrix}{{eval:(k)*(u1)}}\\\\{{eval:(k)*(u2)}}\\end{pmatrix}$.',
     '$x_D-x_C={{eval:(k)*(u1)}}$, donc $x_D={{cx}}+{{eval:(k)*(u1);()}}=' + couleur('{{eval:(cx)+(k)*(u1)}}')
     + '$ ; de même, $y_D={{cy}}+{{eval:(k)*(u2);()}}=' + couleur('{{eval:(cy)+(k)*(u2)}}', 1) + '$.'],
    'Calcule d\'abord les coordonnées de $\\overrightarrow{AB}$, puis celles de $\\overrightarrow{CD}$ : '
    '$D$ s\'obtient en les ajoutant à celles de $C$.',
    conditions=['abs(cx+(k)*(u1)) <= 14', 'abs(cy+(k)*(u2)) <= 14'],
)
# A(1 ; 2), B(3 ; 1), AB(2 ; −1), C(−1 ; 4), k = −3 : CD(−6 ; 3), D(−7 ; 7)
S_V3G = {'ax': 1, 'ay': 2, 'u1': 2, 'u2': -1, 'cx': -1, 'cy': 4, 'k': -3}
SPECS_V3G = [
    spec('CD = −3 AB → D(−7 ; 7)', 3, S_V3G, 'correct', ['-7', '7']),
    spec('Erreur : coefficient oublié (1 ; 3)', 3, S_V3G, 'incorrect', ['1', '7'],
         'N\'oublie pas le coefficient : $\\overrightarrow{CD}$ vaut $-3$ fois $\\overrightarrow{AB}$.'),
    spec('Erreur : vecteur CD (−6 ; 3)', 3, S_V3G, 'incorrect', ['-6', '7'],
         'Ce sont les coordonnées du vecteur $\\overrightarrow{CD}$ : ajoute-les à celles de $C$ pour avoir le '
         'point $D$.'),
    spec('Erreur : AB à l\'envers (5 ; 1)', 3, S_V3G, 'incorrect', ['5', '7'],
         '$\\overrightarrow{AB}$ se calcule $x_B - x_A$ : extrémité moins origine.'),
    spec('Erreur : y, AB à l\'envers (1)', 3, S_V3G, 'incorrect', ['-7', '1'],
         '$\\overrightarrow{AB}$ se calcule $y_B - y_A$ : extrémité moins origine.'),
]
ajouter('5a97d95a', [V3D, V3E, V3F, V3G], SPECS_V3D + SPECS_V3E + SPECS_V3F + SPECS_V3G)

# =============================================================================================
# V4 — b9f06686 (4 variations d'origine : indices 4 à 6)
# =============================================================================================

QUATRE_POINTS = (REPERE + 'on considère les points $A({{xa}}\\,;\\,{{ya}})$, $B({{xb}}\\,;\\,{{yb}})$, '
                 '$C({{xc}}\\,;\\,{{yc}})$ et $D({{xd}}\\,;\\,{{yd}})$.\n\nDonne les coordonnées du vecteur ')
VARS_QUATRE = [var(n, '-5..5') for n in ('xa', 'ya', 'xb', 'yb', 'xc', 'yc', 'xd', 'yd')]
COND_QUATRE = ['xb != xa', 'yb != ya', 'xd != xc', 'yd != yc', 'xc != xb']
ETAPE_DEUX_VECTEURS = ('$\\overrightarrow{AB}\\begin{pmatrix}{{xb}}-{{xa;()}}\\\\{{yb}}-{{ya;()}}\\end{pmatrix}$, soit '
                       '$\\overrightarrow{AB}\\begin{pmatrix}{{eval:(xb)-(xa)}}\\\\{{eval:(yb)-(ya)}}\\end{pmatrix}$, et '
                       '$\\overrightarrow{CD}\\begin{pmatrix}{{xd}}-{{xc;()}}\\\\{{yd}}-{{yc;()}}\\end{pmatrix}$, soit '
                       '$\\overrightarrow{CD}\\begin{pmatrix}{{eval:(xd)-(xc)}}\\\\{{eval:(yd)-(yc)}}\\end{pmatrix}$.')


def erreurs_ab_plus_cd(c):
    a, b, cc, d = 'xa', 'xb', 'xc', 'xd'
    if c == 'y':
        a, b, cc, d = 'ya', 'yb', 'yc', 'yd'
    return [
        erreur('{{eval:((' + b + ')-(' + a + '))+((' + cc + ')-(' + d + '))}}',
               '$\\overrightarrow{CD}$ se calcule extrémité moins origine : $' + c + '_D - ' + c + '_C$.',
               'CD à l\'envers'),
        erreur('{{eval:(' + d + ')-(' + a + ')}}',
               'Pas de relation de Chasles ici : $B$ et $C$ sont différents, la somme n\'est pas '
               '$\\overrightarrow{AD}$.',
               'Chasles appliquée à tort'),
        erreur('{{eval:((' + a + ')-(' + b + '))+((' + cc + ')-(' + d + '))}}',
               'Tu as calculé les deux vecteurs à l\'envers : extrémité moins origine.',
               'Deux vecteurs à l\'envers'),
    ]


def erreurs_ab_moins_cd(c):
    a, b, cc, d = 'xa', 'xb', 'xc', 'xd'
    if c == 'y':
        a, b, cc, d = 'ya', 'yb', 'yc', 'yd'
    return [
        erreur('{{eval:((' + b + ')-(' + a + '))+((' + d + ')-(' + cc + '))}}',
               'Tu as additionné : ici, on retranche les coordonnées de $\\overrightarrow{CD}$.',
               'Somme au lieu de la différence'),
        erreur('{{eval:((' + d + ')-(' + cc + '))-((' + b + ')-(' + a + '))}}',
               'Tu as calculé $\\overrightarrow{CD}-\\overrightarrow{AB}$ : l\'ordre compte.',
               'CD − AB'),
        erreur('{{eval:((' + b + ')-(' + a + '))-(' + d + ')-(' + cc + ')}}',
               'Retrancher $' + c + '_D - ' + c + '_C$, c\'est retrancher $' + c + '_D$ et ajouter $' + c + '_C$ : '
               'mets des parenthèses.',
               'Parenthèses oubliées'),
    ]


V4E = variation(
    QUATRE_POINTS + '$\\overrightarrow{AB}+\\overrightarrow{CD}$.\n\n'
    '$$\\overrightarrow{AB}+\\overrightarrow{CD}\\begin{pmatrix}?\\\\?\\end{pmatrix}$$',
    VARS_QUATRE,
    [case('{{eval:(xb)-(xa)+(xd)-(xc)}}', erreurs_ab_plus_cd('x')),
     case('{{eval:(yb)-(ya)+(yd)-(yc)}}', erreurs_ab_plus_cd('y'))],
    ['$B$ et $C$ sont différents : pas de relation de Chasles. On calcule les coordonnées de chaque vecteur, '
     'puis on les additionne **coordonnée par coordonnée**.',
     ETAPE_DEUX_VECTEURS,
     '$\\overrightarrow{AB}+\\overrightarrow{CD}\\begin{pmatrix}{{eval:(xb)-(xa)}}+{{eval:(xd)-(xc);()}}\\\\'
     '{{eval:(yb)-(ya)}}+{{eval:(yd)-(yc);()}}\\end{pmatrix}$, soit $\\overrightarrow{AB}+\\overrightarrow{CD}'
     + couleur('\\begin{pmatrix}{{eval:(xb)-(xa)+(xd)-(xc)}}\\\\{{eval:(yb)-(ya)+(yd)-(yc)}}\\end{pmatrix}') + '$.'],
    'Les deux vecteurs ne se suivent pas : calcule les coordonnées de $\\overrightarrow{AB}$ et de '
    '$\\overrightarrow{CD}$ (extrémité moins origine), puis additionne-les.',
    conditions=COND_QUATRE,
)
# A(1 ; 2), B(4 ; −1), C(−2 ; 3), D(0 ; 5) : AB(3 ; −3), CD(2 ; 2), somme (5 ; −1)
S_V4 = {'xa': 1, 'ya': 2, 'xb': 4, 'yb': -1, 'xc': -2, 'yc': 3, 'xd': 0, 'yd': 5}
SPECS_V4E = [
    spec('AB(3 ; −3) + CD(2 ; 2) = (5 ; −1)', 0, S_V4, 'correct', ['5', '-1']),
    spec('Erreur : CD à l\'envers (1)', 0, S_V4, 'incorrect', ['1', '-1'],
         '$\\overrightarrow{CD}$ se calcule extrémité moins origine : $x_D - x_C$.'),
    spec('Erreur : AD (−1)', 0, S_V4, 'incorrect', ['-1', '-1'],
         'Pas de relation de Chasles ici : $B$ et $C$ sont différents, la somme n\'est pas $\\overrightarrow{AD}$.'),
    spec('Erreur : les deux à l\'envers (−5)', 0, S_V4, 'incorrect', ['-5', '-1'],
         'Tu as calculé les deux vecteurs à l\'envers : extrémité moins origine.'),
    spec('Erreur : y, CD à l\'envers (−5)', 0, S_V4, 'incorrect', ['5', '-5'],
         '$\\overrightarrow{CD}$ se calcule extrémité moins origine : $y_D - y_C$.'),
]

V4F = variation(
    QUATRE_POINTS + '$\\overrightarrow{AB}-\\overrightarrow{CD}$.\n\n'
    '$$\\overrightarrow{AB}-\\overrightarrow{CD}\\begin{pmatrix}?\\\\?\\end{pmatrix}$$',
    VARS_QUATRE,
    [case('{{eval:(xb)-(xa)-((xd)-(xc))}}', erreurs_ab_moins_cd('x')),
     case('{{eval:(yb)-(ya)-((yd)-(yc))}}', erreurs_ab_moins_cd('y'))],
    ['On calcule les coordonnées de chaque vecteur, puis on retranche **coordonnée par coordonnée** celles de '
     '$\\overrightarrow{CD}$, avec leur signe.',
     ETAPE_DEUX_VECTEURS,
     '$\\overrightarrow{AB}-\\overrightarrow{CD}\\begin{pmatrix}{{eval:(xb)-(xa)}}-{{eval:(xd)-(xc);()}}\\\\'
     '{{eval:(yb)-(ya)}}-{{eval:(yd)-(yc);()}}\\end{pmatrix}$, soit $\\overrightarrow{AB}-\\overrightarrow{CD}'
     + couleur('\\begin{pmatrix}{{eval:(xb)-(xa)-((xd)-(xc))}}\\\\{{eval:(yb)-(ya)-((yd)-(yc))}}\\end{pmatrix}')
     + '$.'],
    'Calcule les coordonnées de $\\overrightarrow{AB}$ et de $\\overrightarrow{CD}$ (extrémité moins origine), '
    'puis retranche-les, abscisse avec abscisse, ordonnée avec ordonnée.',
    conditions=COND_QUATRE,
)
# même tirage : AB − CD = (1 ; −5)
SPECS_V4F = [
    spec('AB(3 ; −3) − CD(2 ; 2) = (1 ; −5)', 1, S_V4, 'correct', ['1', '-5']),
    spec('Erreur : somme (5)', 1, S_V4, 'incorrect', ['5', '-5'],
         'Tu as additionné : ici, on retranche les coordonnées de $\\overrightarrow{CD}$.'),
    spec('Erreur : CD − AB (−1)', 1, S_V4, 'incorrect', ['-1', '-5'],
         'Tu as calculé $\\overrightarrow{CD}-\\overrightarrow{AB}$ : l\'ordre compte.'),
    spec('Erreur : 3 − 0 − (−2) = 5… y : −3 − 5 − 3 = −11', 1, S_V4, 'incorrect', ['1', '-11'],
         'Retrancher $y_D - y_C$, c\'est retrancher $y_D$ et ajouter $y_C$ : mets des parenthèses.'),
]


def somme_frac(a, b, k):
    return (frac(a, 'q1') + '+' + frac_p(b, 'q2') + '=\\dfrac{ {{eval:(' + a + ')*(L)/(q1)}}+{{eval:(' + b
            + ')*(L)/(q2);()}} }{ {{L}} }=' + couleur('{{eval:(' + a + ')/(q1)+(' + b + ')/(q2)}}', k))


def erreurs_somme_frac(a, b):
    return [
        erreur('{{eval:((' + a + ')+(' + b + '))/((q1)+(q2))}}',
               'On n\'additionne pas les dénominateurs : réduis d\'abord les deux fractions au même dénominateur.',
               'Numérateurs et dénominateurs additionnés'),
        erreur('{{eval:((' + a + ')+(' + b + '))/(L)}}',
               'Au même dénominateur, multiplie aussi les numérateurs.',
               'Numérateurs non multipliés'),
        erreur('{{eval:(' + a + ')/(q1)-(' + b + ')/(q2)}}',
               'Tu as soustrait : pour $\\vec{u}+\\vec{v}$, on additionne les coordonnées.',
               'Différence au lieu de la somme'),
    ]


V4G = variation(
    REPERE + 'on considère les vecteurs $\\vec{u}\\begin{pmatrix}' + frac('u1', 'q1') + '\\\\' + frac('u2', 'q1')
    + '\\end{pmatrix}$ et $\\vec{v}\\begin{pmatrix}' + frac('v1', 'q2') + '\\\\' + frac('v2', 'q2')
    + '\\end{pmatrix}$.\n\nDonne les coordonnées du vecteur $\\vec{u}+\\vec{v}$, en valeurs exactes.\n\n'
    '$$\\vec{u}+\\vec{v}\\begin{pmatrix}?\\\\?\\end{pmatrix}$$',
    VARS_DEUX_DEN + numerateur('u1', 'q1', 1) + numerateur('u2', 'q1', 1) + numerateur('v1', 'q2', 1)
    + numerateur('v2', 'q2', 1),
    [case('{{eval:(u1)/(q1)+(v1)/(q2)}}', erreurs_somme_frac('u1', 'v1')),
     case('{{eval:(u2)/(q1)+(v2)/(q2)}}', erreurs_somme_frac('u2', 'v2'))],
    ['On calcule **coordonnée par coordonnée** : abscisse avec abscisse, ordonnée avec ordonnée. Les fractions '
     's\'additionnent au même dénominateur ${{L}}$.',
     'Abscisse : $' + somme_frac('u1', 'v1', 0) + '$.',
     'Ordonnée : $' + somme_frac('u2', 'v2', 1) + '$.'],
    'Additionne abscisse avec abscisse, ordonnée avec ordonnée. Pour additionner deux fractions, mets-les d\'abord '
    'au même dénominateur.',
)


def v4g(q1, dq, u1, u2, v1, v2):
    q2 = 2 + (q1 - 2 + dq) % 3
    d = {'q1': q1, 'dq': dq, 'q2': q2, 'L': lcm(q1, q2)}
    for nom, (s, k, r), q in (('u1', u1, q1), ('u2', u2, q1), ('v1', v1, q2), ('v2', v2, q2)):
        d['s' + nom], d['k' + nom], d['r' + nom] = s, k, r
        d[nom] = num(s, k, r, q)
    return d


# u(2/3 ; −1/3), v(3/4 ; 5/4) : u + v = (17/12 ; 11/12)
S_V4G = v4g(3, 1, (1, 0, 1), (-1, 0, 0), (1, 0, 1), (1, 1, 0))
SPECS_V4G = [
    spec('u(2/3 ; −1/3) + v(3/4 ; 5/4) = (17/12 ; 11/12)', 2, S_V4G, 'correct', ['\\frac{17}{12}', '\\frac{11}{12}']),
    spec('Erreur : (2 + 3)/(3 + 4) = 5/7', 2, S_V4G, 'incorrect', ['\\frac{5}{7}', '\\frac{11}{12}'],
         'On n\'additionne pas les dénominateurs : réduis d\'abord les deux fractions au même dénominateur.'),
    spec('Erreur : (2 + 3)/12 = 5/12', 2, S_V4G, 'incorrect', ['\\frac{5}{12}', '\\frac{11}{12}'],
         'Au même dénominateur, multiplie aussi les numérateurs.'),
    spec('Erreur : différence (−1/12)', 2, S_V4G, 'incorrect', ['-\\frac{1}{12}', '\\frac{11}{12}'],
         'Tu as soustrait : pour $\\vec{u}+\\vec{v}$, on additionne les coordonnées.'),
    spec('Erreur : y, (−1 + 5)/7 = 4/7', 2, S_V4G, 'incorrect', ['\\frac{17}{12}', '\\frac{4}{7}'],
         'On n\'additionne pas les dénominateurs : réduis d\'abord les deux fractions au même dénominateur.'),
]
ajouter('b9f06686', [V4E, V4F, V4G], SPECS_V4E + SPECS_V4F + SPECS_V4G)

# =============================================================================================
# V5 — da5554a9 (2 variations d'origine : indice 2)
# =============================================================================================
# Genre t : 0 égaux, 1 opposés, 2 v = 2u, 3 v = −2u, 4 même norme et même quadrant, non colinéaires
# (|a| ≠ |b|). Choix dans l'ordre : égaux, opposés, colinéaires, de même norme, de même sens.

VX = sel('t', ['(a)', '-(a)', '2*(a)', '-2*(a)', '(a)/abs(a)*abs(b)'])
VY = sel('t', ['(b)', '-(b)', '2*(b)', '-2*(b)', '(b)/abs(b)*abs(a)'])


def nom_fleche(ox, oy, dx, dy, nom):
    return ('texte({{eval:round(100*((' + ox + ')+(' + dx + ')/2-0.6*(' + dy + ')/sqrt((' + dx + ')^2+(' + dy
            + ')^2)))/100;d}}, {{eval:round(100*((' + oy + ')+(' + dy + ')/2+0.6*(' + dx + ')/sqrt((' + dx + ')^2+('
            + dy + ')^2)))/100;d}}, "' + nom + '")')


FIGURE_V5 = ('```figure\nfenetre: 0 ; 20 ; 0 ; 12\naxes: non\ngrille: 1\ntaille: moyenne\n'
             'description: Quadrillage ; à gauche la flèche u, à droite la flèche v.\n---\n'
             'vecteur({{a}}, {{b}}, ancre=({{oxu}}, {{oyu}}))\n' + nom_fleche('oxu', 'oyu', 'a', 'b', 'u⃗') + '\n'
             'vecteur({{vx}}, {{vy}}, ancre=({{oxv}}, {{oyv}}))\n' + nom_fleche('oxv', 'oyv', 'vx', 'vy', 'v⃗')
             + '\n```')
V5C = variation(
    'Les vecteurs $\\vec{u}$ et $\\vec{v}$ sont représentés ci-dessous.\n\n' + FIGURE_V5 + '\n\nCoche **toutes** '
    'les phrases vraies. Les vecteurs $\\vec{u}$ et $\\vec{v}$ sont…\n\n```choix\nplusieurs: oui\n- égaux\n'
    '- opposés\n- colinéaires\n- de même norme\n- de même sens\n```',
    [var('t', '0..4'), var('a', '1..3;±'), var('b', '1..3;±'), var('vx', 'eval:' + VX), var('vy', 'eval:' + VY),
     var('oxu', 'eval:5-floor((a)/2)'), var('oyu', 'eval:6-floor((b)/2)'),
     var('oxv', 'eval:15-floor((vx)/2)'), var('oyv', 'eval:6-floor((vy)/2)')],
    [case(selon('t', ['0;2;3;4', '1;2;3', '2;4', '2', '3']))],
    ['**Deux vecteurs non nuls sont colinéaires** lorsqu\'ils ont **la même direction** (des flèches parallèles) : '
     'l\'un est un multiple de l\'autre. Le **sens** ne se compare que pour des vecteurs colinéaires ; la **norme** '
     'est la longueur de la flèche.',
     '$\\vec{u}$ avance de ${{a}}$ horizontalement et de ${{b}}$ verticalement ; $\\vec{v}$ avance de ${{vx}}$ et '
     'de ${{vy}}$.',
     selon('t', [
         '$\\vec{v}=\\vec{u}$ : même direction, même sens, même norme. Les vecteurs sont **égaux**, donc aussi '
         '**colinéaires**, **de même sens** et **de même norme**.',
         '$\\vec{v}=-\\vec{u}$ : même direction, même norme, sens contraires. Les vecteurs sont **opposés**, donc '
         'aussi **colinéaires** et **de même norme**.',
         '$\\vec{v}=2\\vec{u}$ : les vecteurs sont **colinéaires** et **de même sens**, mais $\\vec{v}$ est deux fois '
         'plus long : ni égaux, ni de même norme.',
         '$\\vec{v}=-2\\vec{u}$ : les vecteurs sont **colinéaires**, de sens contraires, et $\\vec{v}$ est deux fois '
         'plus long : ni égaux, ni opposés, ni de même norme.',
         'Les deux déplacements ne sont pas multipliés par le même nombre : les vecteurs **ne sont pas colinéaires** '
         '(ni égaux, ni opposés, ni de même sens, même si les flèches penchent du même côté). Mais '
         '$\\|\\vec{u}\\|^2={{eval:(a)^2}}+{{eval:(b)^2}}={{eval:(a)^2+(b)^2}}$ et '
         '$\\|\\vec{v}\\|^2={{eval:(vx)^2}}+{{eval:(vy)^2}}={{eval:(vx)^2+(vy)^2}}$ : ils sont **de même norme**.'])],
    'Compare d\'abord les directions : les deux déplacements de $\\vec{v}$ sont-ils ceux de $\\vec{u}$ multipliés par '
    'un même nombre ? Puis compare les longueurs des flèches.',
    conditions=['abs(a) != abs(b)'],
)


def v5(t, a, b):
    vx = [a, -a, 2 * a, -2 * a, (1 if a > 0 else -1) * abs(b)][t]
    vy = [b, -b, 2 * b, -2 * b, (1 if b > 0 else -1) * abs(a)][t]
    return {'t': t, 'a': a, 'b': b, 'vx': vx, 'vy': vy, 'oxu': 5 - a // 2, 'oyu': 6 - b // 2,
            'oxv': 15 - vx // 2, 'oyv': 6 - vy // 2}


SPECS_V5C = [
    spec('Égaux : égaux, colinéaires, même norme, même sens', 0, v5(0, 2, -1), 'correct', ['0;2;3;4']),
    spec('Incomplet (½) : « égaux » seul', 0, v5(0, 2, -1), 'unoptimal_form', ['0']),
    spec('Opposés : opposés, colinéaires, même norme', 0, v5(1, -3, 1), 'correct', ['1;2;3']),
    spec('Incomplet (½) : opposés sans « même norme »', 0, v5(1, -3, 1), 'unoptimal_form', ['1;2']),
    spec('Erreur : opposés pris pour égaux', 0, v5(1, -3, 1), 'incorrect', ['0;2;3']),
    spec('v = 2u : colinéaires, même sens', 0, v5(2, 1, 2), 'correct', ['2;4']),
    spec('v = −2u : colinéaires seulement', 0, v5(3, 1, -2), 'correct', ['2']),
    spec('Erreur : v = −2u pris pour l\'opposé', 0, v5(3, 1, -2), 'incorrect', ['1;2']),
    spec('Même norme, non colinéaires', 0, v5(4, 3, 1), 'correct', ['3']),
    spec('Erreur : même sens apparent', 0, v5(4, 3, 1), 'incorrect', ['3;4']),
]
ajouter('da5554a9', [V5C], SPECS_V5C)

# =============================================================================================
# V6 — 51192dc4 (1 variation d'origine : indices 1, 2)
# =============================================================================================
# u = (a ; b), v = (c ; d) non colinéaires, D = A + u + v dans la fenêtre ; les flèches données partent
# loin de A (|Δx| + |Δy| ≥ 3) et tous les points nommés sont distincts.

VARS_SOMME = [var('xa', '-4..4'), var('ya', '-4..4'), var('a', '1..3;±'), var('b', '-3..3'), var('c', '-3..3'),
              var('d', '1..3;±'), var('px', '-5..5'), var('py', '-5..5')]
DANS = lambda e: f'abs({e}) <= 5'  # noqa: E731
COND_SOMME = ['(a)*(d)-(b)*(c) != 0', DANS('(xa)+(a)+(c)'), DANS('(ya)+(b)+(d)'), DANS('(px)+(a)'),
              DANS('(py)+(b)'), 'abs((px)-(xa))+abs((py)-(ya)) >= 3']
A_ = ('xa', 'ya')
P_ = ('px', 'py')
Q_ = ('(px)+(a)', '(py)+(b)')
D_ = ('(xa)+(a)+(c)', '(ya)+(b)+(d)')
ETAPE_COORD_SOMME = ('En coordonnées, on ajoute les déplacements : $\\vec{u}+\\vec{v}$ avance de ${{a}}{{eval:c;+}}='
                     + couleur('{{eval:(a)+(c)}}') + '$ horizontalement et de ${{b}}{{eval:d;+}}='
                     + couleur('{{eval:(b)+(d)}}', 1) + '$ verticalement : $D(' + couleur('{{eval:(xa)+(a)+(c)}}')
                     + '\\,;\\,' + couleur('{{eval:(ya)+(b)+(d)}}', 1) + ')$.')
CONSIGNE_SOMME = 'Trace le représentant d\'origine $A$ du vecteur $\\vec{u}+\\vec{v}$ : place son extrémité.'


def courbe_somme(points, vecteurs, description):
    return ('```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\npoints: ' + points + '\nvecteurs: ' + vecteurs
            + '\ntracer: vecteur u + v depuis A\ntaille: moyenne\ndescription: ' + description + '\n```')


R_ = ('rx', 'ry')
S_ = ('(rx)+(c)', '(ry)+(d)')
V6B = variation(
    'Dans le repère ci-dessous, les vecteurs $\\vec{u}=\\overrightarrow{PQ}$ et $\\vec{v}=\\overrightarrow{RS}$ sont '
    'tracés.\n\n' + CONSIGNE_SOMME + '\n\n'
    + courbe_somme('A({{xa}} ; {{ya}}), P({{px}} ; {{py}}), Q({{eval:(px)+(a)}} ; {{eval:(py)+(b)}}), '
                   'R({{rx}} ; {{ry}}), S({{eval:(rx)+(c)}} ; {{eval:(ry)+(d)}})', 'u = PQ, v = RS',
                   'Repère gradué de 1 en 1, de −6 à 6 ; le point A, les flèches u (de P à Q) et v (de R à S), '
                   'loin de A.'),
    VARS_SOMME + [var('rx', '-5..5'), var('ry', '-5..5')],
    None,
    ['Les flèches données ne partent pas de $A$. **Relation de Chasles** : on reproduit $\\vec{u}$ depuis $A$, '
     'puis $\\vec{v}$ depuis l\'extrémité obtenue ; la somme va de $A$ au bout du second déplacement.',
     ETAPE_COORD_SOMME],
    'Reproduis $\\vec{u}$ depuis $A$ (même déplacement que de $P$ à $Q$), puis $\\vec{v}$ depuis l\'extrémité '
    'obtenue.',
    conditions=COND_SOMME + [DANS('(rx)+(c)'), DANS('(ry)+(d)'), 'abs((rx)-(xa))+abs((ry)-(ya)) >= 3']
    + distincts([A_, P_, Q_, R_, S_])
    + [f'abs(({D_[0]})-({X[0]}))+abs(({D_[1]})-({X[1]})) > 0' for X in (P_, Q_, R_, S_)],
)
# A(−3 ; −2), u = PQ = (2 ; 1) de P(1 ; 2), v = RS = (1 ; 3) de R(−4 ; 1) : D(0 ; 2)
S_V6B = {'xa': -3, 'ya': -2, 'a': 2, 'b': 1, 'c': 1, 'd': 3, 'px': 1, 'py': 2, 'rx': -4, 'ry': 1}
SPECS_V6B = [
    spec('u + v depuis A : D(0 ; 2)', 0, S_V6B, 'correct', ['-3;-2/0;2']),
    spec('Erreur : u seul', 0, S_V6B, 'incorrect', ['-3;-2/-1;-1']),
    spec('Erreur : v seul', 0, S_V6B, 'incorrect', ['-3;-2/-2;1']),
    spec('Erreur : u − v', 0, S_V6B, 'incorrect', ['-3;-2/-2;-4']),
    spec('Erreur : extrémité non posée', 0, S_V6B, 'incorrect', ['-3;-2/']),
]

C_ = ('(xa)+(c)', '(ya)+(d)')
V6C = variation(
    'Dans le repère ci-dessous, les vecteurs $\\vec{u}=\\overrightarrow{PQ}$ et $\\vec{v}=\\overrightarrow{AC}$ sont '
    'tracés.\n\n' + CONSIGNE_SOMME + '\n\n'
    + courbe_somme('A({{xa}} ; {{ya}}), C({{eval:(xa)+(c)}} ; {{eval:(ya)+(d)}}), P({{px}} ; {{py}}), '
                   'Q({{eval:(px)+(a)}} ; {{eval:(py)+(b)}})', 'u = PQ, v = AC',
                   'Repère gradué de 1 en 1, de −6 à 6 ; les points A et C, la flèche v (de A à C) et la flèche u '
                   '(de P à Q), loin de A.'),
    VARS_SOMME,
    None,
    ['$\\vec{v}$ part déjà de $A$, mais pas $\\vec{u}$. On reproduit $\\vec{u}$ depuis $A$, puis on complète le '
     '**parallélogramme** (ou l\'on reproduit $\\vec{u}$ depuis $C$ : **relation de Chasles**, '
     '$\\overrightarrow{AC}+\\vec{u}$) ; la somme est la diagonale issue de $A$.',
     ETAPE_COORD_SOMME],
    'Reproduis $\\vec{u}$ (même déplacement que de $P$ à $Q$) depuis l\'extrémité $C$ de $\\vec{v}$, ou complète un '
    'parallélogramme depuis $A$.',
    conditions=COND_SOMME + [DANS('(xa)+(c)'), DANS('(ya)+(d)')] + distincts([A_, C_, P_, Q_])
    + [f'abs(({D_[0]})-({X[0]}))+abs(({D_[1]})-({X[1]})) > 0' for X in (P_, Q_)],
)
# A(−2 ; −3), v = AC = (−1 ; 2), C(−3 ; −1), u = PQ = (3 ; 0) de P(1 ; 2) : D(0 ; −1)
S_V6C = {'xa': -2, 'ya': -3, 'a': 3, 'b': 0, 'c': -1, 'd': 2, 'px': 1, 'py': 2}
SPECS_V6C = [
    spec('u + v depuis A : D(0 ; −1)', 1, S_V6C, 'correct', ['-2;-3/0;-1']),
    spec('Erreur : v seul (C)', 1, S_V6C, 'incorrect', ['-2;-3/-3;-1']),
    spec('Erreur : u seul', 1, S_V6C, 'incorrect', ['-2;-3/1;-3']),
    spec('Erreur : u − v', 1, S_V6C, 'incorrect', ['-2;-3/2;-5']),
]
ajouter('51192dc4', [V6B, V6C], SPECS_V6B + SPECS_V6C)

# =============================================================================================
# V7 — 6e074f0e (3 variations d'origine : indice 3)
# =============================================================================================

V7D = variation(
    'Dans un repère du plan, on considère les points $A({{ax}}\\,;\\,{{ay}})$ et '
    '$B({{eval:(ax)+(dx)}}\\,;\\,{{ay}})$.\n\nDonne une équation de la droite $(AB)$.\n\n$?$',
    [var('ax', '-5..5'), var('ay', '-5..5!0'), var('dx', '1..6;±')],
    [case('y={{ay}}', [
        erreur('x={{ay}}', 'La droite est horizontale : tous ses points ont la même ordonnée, son équation est de la '
               'forme $y = c$.', 'x = c au lieu de y = c'),
        erreur('y=0', 'La pente est nulle, mais pas l\'ordonnée à l\'origine : la droite passe par $A$.',
               'Pente nulle prise pour l\'équation'),
        erreur('x={{ax}}', '$A$ et $B$ n\'ont pas la même abscisse : la droite n\'est pas verticale.',
               'Droite verticale par A')], 'equation')],
    ['$A$ et $B$ ont la même ordonnée ${{ay}}$ : la droite $(AB)$ est parallèle à l\'axe des abscisses. Sa pente '
     'est nulle : $m=\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{0}{ {{dx}} }=0$.',
     'Tous ses points ont pour ordonnée ${{ay}}$ : une équation de $(AB)$ est $' + couleur('y={{ay}}') + '$.'],
    'Compare les ordonnées de $A$ et de $B$ : que vaut la pente de $(AB)$ ?',
)
S_V7D = {'ax': -2, 'ay': 3, 'dx': 4}
SPECS_V7D = [
    spec('y_A = y_B = 3 → y = 3', 0, S_V7D, 'correct', ['y=3']),
    spec('Cartésienne y − 3 = 0', 0, S_V7D, 'correct', ['y-3=0']),
    spec('Réduite y = 0x + 3', 0, S_V7D, 'correct', ['y=0x+3']),
    spec('Erreur : x = 3', 0, S_V7D, 'incorrect', ['x=3'],
         'La droite est horizontale : tous ses points ont la même ordonnée, son équation est de la forme $y = c$.'),
    spec('Erreur : y = 0', 0, S_V7D, 'incorrect', ['y=0'],
         'La pente est nulle, mais pas l\'ordonnée à l\'origine : la droite passe par $A$.'),
    spec('Erreur : x = −2', 0, S_V7D, 'incorrect', ['x=-2'],
         '$A$ et $B$ n\'ont pas la même abscisse : la droite n\'est pas verticale.'),
]
ajouter('6e074f0e', [V7D], SPECS_V7D)

# =============================================================================================
# V8 — e6552232 (2 variations d'origine : indices 2, 3)
# =============================================================================================

PENTE_M = '{{if:m==1|x}}{{if:m==-1|-x}}{{if:m>1|{{m}}x}}{{if:m< -1|{{m}}x}}'
P_PRIME = '{{if:pp>0|+{{pp}}}}{{if:pp< 0|{{pp}}}}'
P_ZERO = '{{if:p0>0|+{{p0}}}}{{if:p0< 0|{{p0}}}}'
PENTE_F = '{{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }{ {{q}} }'
CONSIGNE_PARALLELE = ('.\n\nLa droite $d$ passe par $A$ et elle est parallèle à $d\'$. Donne une équation de la droite '
                      '$d$.\n\n$?$')
HINT_PARALLELE = ('Deux droites parallèles ont la même pente. Il reste à trouver l\'ordonnée à l\'origine de $d$ avec '
                  'les coordonnées de $A$.')


def erreurs_parallele(pente):
    return [
        erreur('y=' + pente + 'x{{pp;+}}', 'C\'est l\'équation de $d\'$ : $d$ a la même pente, mais elle passe par '
               '$A$.', 'd\' recopiée'),
        erreur('y=' + pente + 'x{{ya;+}}', 'L\'ordonnée à l\'origine n\'est pas l\'ordonnée de $A$ : remplace $x$ et '
               '$y$ par les coordonnées de $A$ dans $y = mx + p$.', 'p = y_A'),
        erreur('y=' + pente + 'x{{eval:' + ('(ya)+(m)*(xa)' if pente == '{{m}}' else '(ya)+(n)*(t)') + ';+}}',
               'Attention au signe : $p = y_A - m x_A$.', 'p = y_A + m x_A'),
    ]


V8C = variation(
    'Dans un repère du plan, on considère la droite $d\'$ d\'équation $y=' + PENTE_M + P_PRIME + '$ et le point '
    '$A({{xa}}\\,;\\,{{ya}})$' + CONSIGNE_PARALLELE,
    [var('m', '1..4;±'), var('pp', '-6..6'), var('xa', '-5..5!0'), var('ya', '-6..6'),
     var('p0', 'eval:(ya)-(m)*(xa)')],
    [case('y={{m}}x{{eval:(ya)-(m)*(xa);+}}', erreurs_parallele('{{m}}'), 'equation')],
    ['Deux droites parallèles ont la même pente : $d$ a pour pente ${{m}}$, comme $d\'$. Son équation est de la forme '
     '$y=' + PENTE_M + '+p$. Elle passe par $A$, donc :',
     '$${{ya}}={{m}}\\times{{xa;()}}+p\\quad\\text{soit}\\quad p={{ya}}-{{eval:(m)*(xa);()}}={{eval:(ya)-(m)*(xa)}}$$',
     'Une équation de $d$ est $' + couleur('y=' + PENTE_M + P_ZERO) + '$.'],
    HINT_PARALLELE,
    conditions=['p0 != pp'],
)
# d' : y = −2x + 5, A(3 ; 1) → y = −2x + 7
S_V8C = {'m': -2, 'pp': 5, 'xa': 3, 'ya': 1, 'p0': 7}
SPECS_V8C = [
    spec('d\' : y = −2x + 5, A(3 ; 1) → y = −2x + 7', 0, S_V8C, 'correct', ['y=-2x+7']),
    spec('Cartésienne 2x + y − 7 = 0', 0, S_V8C, 'correct', ['2x+y-7=0']),
    spec('Erreur : d\' recopiée', 0, S_V8C, 'incorrect', ['y=-2x+5'],
         'C\'est l\'équation de $d\'$ : $d$ a la même pente, mais elle passe par $A$.'),
    spec('Erreur : p = y_A', 0, S_V8C, 'incorrect', ['y=-2x+1'],
         'L\'ordonnée à l\'origine n\'est pas l\'ordonnée de $A$ : remplace $x$ et $y$ par les coordonnées de $A$ '
         'dans $y = m x + p$.'),
    spec('Erreur : p = y_A + m x_A', 0, S_V8C, 'incorrect', ['y=-2x-5'],
         'Attention au signe : $p = y_A - m x_A$.'),
]

V8D = variation(
    'Dans un repère du plan, on considère la droite $d\'$ d\'équation $y=' + PENTE_F + 'x' + P_PRIME + '$ et le point '
    '$A({{eval:(q)*(t)}}\\,;\\,{{ya}})$' + CONSIGNE_PARALLELE,
    [var('q', '2|3'), var('n', '1..4;±'), var('t', '1..2;±'), var('pp', '-6..6'), var('ya', '-5..5'),
     var('p0', 'eval:(ya)-(n)*(t)')],
    [case('y={{eval:(n)/(q)}}x{{eval:(ya)-(n)*(t);+}}', erreurs_parallele('{{eval:(n)/(q)}}'), 'equation')],
    ['Deux droites parallèles ont la même pente : $d$ a pour pente $' + PENTE_F + '$, comme $d\'$. Son équation est '
     'de la forme $y=' + PENTE_F + 'x+p$. Elle passe par $A$, donc :',
     '$${{ya}}=' + PENTE_F + '\\times{{eval:(q)*(t);()}}+p\\quad\\text{soit}\\quad p={{ya}}-{{eval:(n)*(t);()}}='
     '{{eval:(ya)-(n)*(t)}}$$',
     'Une équation de $d$ est $' + couleur('y=' + PENTE_F + 'x' + P_ZERO) + '$.'],
    HINT_PARALLELE,
    conditions=['mod(n, q) != 0', 'p0 != pp'],
)
# d' : y = 2/3 x − 1, A(−3 ; 4) → y = 2/3 x + 6
S_V8D = {'q': 3, 'n': 2, 't': -1, 'pp': -1, 'ya': 4, 'p0': 6}
SPECS_V8D = [
    spec('d\' : y = 2/3 x − 1, A(−3 ; 4) → y = 2/3 x + 6', 1, S_V8D, 'correct', ['y=\\frac{2}{3}x+6']),
    spec('Cartésienne 2x − 3y + 18 = 0', 1, S_V8D, 'correct', ['2x-3y+18=0']),
    spec('Erreur : d\' recopiée', 1, S_V8D, 'incorrect', ['y=\\frac{2}{3}x-1'],
         'C\'est l\'équation de $d\'$ : $d$ a la même pente, mais elle passe par $A$.'),
    spec('Erreur : p = y_A', 1, S_V8D, 'incorrect', ['y=\\frac{2}{3}x+4'],
         'L\'ordonnée à l\'origine n\'est pas l\'ordonnée de $A$ : remplace $x$ et $y$ par les coordonnées de $A$ '
         'dans $y = m x + p$.'),
    spec('Erreur : p = y_A + m x_A', 1, S_V8D, 'incorrect', ['y=\\frac{2}{3}x+2'],
         'Attention au signe : $p = y_A - m x_A$.'),
]
ajouter('e6552232', [V8C, V8D], SPECS_V8C + SPECS_V8D)

# Format de l'export (prettier), pour que relancer ne change rien
subprocess.run(['pnpm', 'exec', 'prettier', '--write', '--log-level', 'warn', *ECRITS], check=True)
