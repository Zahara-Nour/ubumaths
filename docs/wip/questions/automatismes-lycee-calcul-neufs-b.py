"""Écrit les modèles neufs N4, N5, N6, H2, H3 du chantier automatismes-lycee-calcul dans
scripts/questions/automatismes-lycee-calcul-neufs/ (N1 à N3 et H1 : script -neufs-a, autre agent).

Fiches validées par David le 2026-11-30 (docs/wip/automatismes-lycee-calcul-fiches.md). Modèles
neufs, brouillons, sans id, sans theme / domain / subdomain ; level 1 pour l'instant (relevé en prod).
Points prévus (rangement par migration, après la création en brouillon) :
N4 1SPE-438 (1re spé) · N5 3-058 (3e) · N6 4-052 (4e) · H2 et H3 : hors programme, niveau 2.

Règles suivies (couvrir-un-niveau.md § 3 bis, § 5) : trois erreurs prévues par case d'écriture
ordinaire, chacune avec sa spec `incorrect` qui nomme son message (écrit sans mathématiques, ou avec
une seule lettre `$x$`, pour que la réécriture ne le déforme pas ; jamais de `{{if:}}` dans un
message) ; un coup de pouce par variation qui ne donne jamais la réponse ; la consigne dit ce que la
forme exigée refuse. Case choix : pas d'erreurs prévues (specs `incorrect` simples).

Décisions et pièges :
- N4 v1 : a = −2, −3, −4 ou ±1/2 ; p est un multiple du dénominateur de a, donc tous les coefficients
  du développement sont entiers sauf celui de x² (½x² + 4x + 5). Forme réduite = contrainte `form`
  stricte par défaut (ADR 0013).
- N4 v2 et v3 : forme factorisée = `form` stricte ; les tirages exigent que le second facteur n'ait
  pas de facteur numérique commun (`gcd == 1`), sinon une factorisation plus poussée serait refusée.
  Sens des facteurs libre : (a − x)(−5x − 2) est juste comme (x − a)(5x + 2).
- N4 v4 : QCM, une bonne réponse (index 0, le mélange est fait à l'affichage). Les trois leurres sont
  garantis différents de la bonne et entre eux (conditions sur les coefficients, voir v4).
- N5, N6 : réponses entières ou décimales simples ; les nombres de 4 chiffres et plus s'écrivent avec
  espace fine dans les specs (`1\\,500`).
- N6 : UNITÉ IMPOSÉE DONNÉE DANS L'ÉNONCÉ, case nombre (`$?~\\unit{km/h}$`) et non case à unité
  (`unit.required`) : le but est de convertir, pas de savoir écrire l'unité au clavier ; l'élève de 4e
  tape un nombre. v3 : deux cases nombre (g puis kg), chacune avec ses trois erreurs.
- N6 v3 : l'erreur « division » (masse = volume ÷ 0,92) n'est pas décimale finie ; l'attendu de
  l'erreur est l'entier le plus proche (`round`), que l'élève écrit 815.
- H2 v2 : « borne stricte » lu comme la partie entière du seuil (le seuil n'est jamais entier), qui
  n'est pas solution ; deux autres erreurs : b oublié, b soustrait au lieu d'être ajouté.
- H3 : jugée par équivalence (`requiredForm: {pattern: 'u'}`, comme ec690625 : toute écriture de même
  valeur est juste, forme complexe comprise).
- Pas de variable `e` (Euler) ni `i`.

Usage : python3 docs/wip/questions/automatismes-lycee-calcul-neufs-b.py scripts/questions/automatismes-lycee-calcul-neufs
"""
import json
import os
import re
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
X = {'name': 'x', 'expression': 'x|x'}


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations is not None:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def modele(title, description, grade, delay, variations, specs):
    return {'title': title, 'description': description, 'grades': [grade], 'level': 1,
            'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **reglages):
    c = {'expectedAnswer': attendue, **reglages}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


def resoudre(texte, v):
    """Remplace les {{nom}} simples d'un message par leur valeur (pour les specs)."""
    return re.sub(r'\{\{(\w+)\}\}', lambda mo: str(v[mo.group(1)]), texte)


def nb(c):
    """Nombre LaTeX d'une fraction (entier ou \\frac{n}{d}), sans signe."""
    c = abs(F(c))
    if c.denominator == 1:
        return str(c.numerator)
    return '\\frac{%d}{%d}' % (c.numerator, c.denominator)


def poly(termes):
    """Polynôme LaTeX d'élève : termes = liste de (coefficient, monôme), dans l'ordre d'écriture."""
    s = ''
    for c, mono in termes:
        c = F(c)
        if c == 0:
            continue
        signe = '-' if c < 0 else '+'
        a = abs(c)
        if mono == '':
            corps = nb(a)
        elif a == 1:
            corps = mono
        else:
            corps = nb(a) + mono
        if s == '':
            s = ('-' if signe == '-' else '') + corps
        else:
            s += signe + corps
    return s or '0'


def entier(n):
    """Entier LaTeX d'élève, espace fine dès 4 chiffres."""
    n = int(n)
    s = str(abs(n))
    if len(s) >= 4:
        s = '\\,'.join([s[:len(s) % 3]] * (len(s) % 3 > 0) + [s[i:i + 3] for i in range(len(s) % 3, len(s), 3)])
    return ('-' if n < 0 else '') + s


def decimal(x):
    """Décimal LaTeX d'élève (virgule `{,}`), espace fine dès 4 chiffres dans la partie entière."""
    x = F(x)
    signe = '-' if x < 0 else ''
    x = abs(x)
    ent = x.numerator // x.denominator
    reste = x - ent
    if reste == 0:
        return signe + entier(ent)
    chiffres = ''
    while reste != 0:
        reste *= 10
        chiffres += str(int(reste // 1))
        reste -= int(reste // 1)
        assert len(chiffres) < 12, 'pas décimal fini'
    return signe + entier(ent) + '{,}' + chiffres


def specs_erreurs(vi, v, erreurs_py, desc):
    """Une spec `incorrect` par erreur prévue : (réponse LaTeX, message gabarit, nom)."""
    return [spec(desc + ' : ' + nom, vi, v, 'incorrect', [rep], resoudre(msg, v))
            for rep, msg, nom in erreurs_py]




# =============================================================================================
# N4 — 1SPE-438 : développer, factoriser, réduire au niveau de la 1re (4 variations)
# =============================================================================================

CONSIGNE_DEV = ('Développe et réduis. Écris le résultat sous forme réduite : une expression qu\'on '
                'peut encore réduire est refusée.')
CONSIGNE_FACTO = ('Factorise. Écris le résultat sous forme d\'un produit de facteurs : une '
                  'expression développée, ou un produit dont un facteur peut encore se factoriser, '
                  'est refusée.')

M4_A_AU_CARRE = ('Le nombre devant la parenthèse ne se met pas au carré avec elle : on développe '
                 'le carré, puis on multiplie par ce nombre.')
M4_DP_OUBLI = ('Tu as oublié le double produit : le développement d\'un carré a trois termes, pas '
               'deux.')
M4_A_SEUL = ('Le nombre devant la parenthèse multiplie tous les termes du carré développé, pas '
             'seulement le premier.')
M4_V2_SOUSTRAIT = ('L\'opposé de ${{a}} - x$ est $x - {{a}}$ : le signe « − » qui précède le produit '
                   'se compense, donc les deux seconds facteurs s\'ajoutent, ils ne se soustraient '
                   'pas.')
M4_V2_UN_TERME = ('Les deux seconds facteurs s\'additionnent terme à terme : le terme sans $x$ aussi, '
                  'pas seulement le terme en $x$.')
M4_V2_SIGNE = ('Vérifie le signe de ton facteur commun : en développant mentalement, ton produit est '
               'l\'opposé de l\'expression de départ.')
M4_V3_CARRE = ('Pour reconnaître l\'identité remarquable, prends la racine carrée du terme en $x^2$ : '
               'c\'est le premier terme du facteur commun, pas son carré.')
M4_V3_SIGNE = ('L\'identité $A^2 - B^2 = \\left( A - B \\right) \\left( A + B \\right)$ donne le facteur $A - B$ : son terme constant est '
               'précédé du signe « − ».')
M4_V3_OUBLI = ('Tu as oublié le terme constant de l\'autre facteur de la différence de deux carrés : '
               'il faut le garder, avec son signe.')

# --- v1 : a(x − p)² + q, a négatif ou fractionnaire ---------------------------------------
# den = 1 : a = −u (−2, −3, −4) ; den = 2 : a = ±1/2. p = den × pp : coefficients entiers.
N4_V1 = variation(
    CONSIGNE_DEV + ' Un coefficient non entier s\'écrit en fraction : l\'écriture décimale est '
    'refusée.\n\n$${{eval:num/den}}(x{{eval:-p;+}})^2{{eval:q;+}}$$\n\n$?$',
    [X, var('den', '1|2'), var('u', '2..4'), var('sg', '1|-1'),
     var('num', 'eval:(2-den)*(-u)+(den-1)*sg'), var('pp', '1..4;±'), var('p', 'eval:den*pp'),
     var('q', '1..9;±')],
    [case('{{eval:num/den*x^2-2*num*pp*x+num*den*pp^2+q}}', [
        erreur('{{eval:num^2/den^2*x^2-2*num^2*pp/den*x+num^2*pp^2+q}}', M4_A_AU_CARRE,
               'Nombre devant la parenthèse mis au carré'),
        erreur('{{eval:num/den*x^2+num*den*pp^2+q}}', M4_DP_OUBLI, 'Double produit oublié'),
        erreur('{{eval:num/den*x^2-2*den*pp*x+den^2*pp^2+q}}', M4_A_SEUL,
               'Nombre multiplié sur le premier terme seulement'),
    ])],
    [
        'On développe d\'abord le carré : $(x{{eval:-p;+}})^2=x^2{{eval:-2*p*x;+}}{{eval:p^2;+}}$.',
        'On multiplie **chaque** terme par ${{eval:num/den}}$, puis on ajoute ${{q}}$ et on réduit.',
        '$${{eval:num/den}}(x{{eval:-p;+}})^2{{eval:q;+}}=' + couleur('{{solution}}') + '$$',
    ],
    'Développe le carré $(x{{eval:-p;+}})^2$ en entier (trois termes), multiplie ensuite chaque terme '
    'par le nombre placé devant, puis ajoute le terme constant.',
    ['num*den*pp^2+q!=0'],
)

# --- v2 : (x − a)(bx + c) − (a − x)(dx + e) -----------------------------------------------
N4_V2 = variation(
    CONSIGNE_FACTO + ' Écris-le avec $x-{{a}}$ en facteur.\n\n$$(x-{{a}})({{eval:b*x+c}})-({{a}}-x)({{eval:d*x+g}})$$\n\n$?$',
    [X, var('a', '1..6'), var('b', '1..4'), var('c', '1..9;±'), var('d', '1..4'),
     var('g', '1..9;±')],
    [case('(x-{{a}})({{eval:(b+d)*x+c+g}})', [
        erreur('(x-{{a}})({{eval:(b-d)*x+c-g}})', M4_V2_SOUSTRAIT,
               'Seconds facteurs soustraits'),
        erreur('(x-{{a}})({{eval:(b+d)*x+c-g}})', M4_V2_UN_TERME,
               'Terme constant soustrait au lieu d\'être ajouté'),
        erreur('({{a}}-x)({{eval:(b+d)*x+c+g}})', M4_V2_SIGNE, 'Signe du facteur commun'),
    ])],
    [
        'Les facteurs $x-{{a}}$ et ${{a}}-x$ sont opposés : ${{a}}-x=-(x-{{a}})$.',
        'Donc $-({{a}}-x)({{eval:d*x+g}})=(x-{{a}})({{eval:d*x+g}})$ : le facteur $x-{{a}}$ est commun '
        'aux deux termes.',
        '$$(x-{{a}})\\big(({{eval:b*x+c}})+({{eval:d*x+g}})\\big)=' + couleur('{{solution}}') + '$$',
    ],
    'Compare $x-{{a}}$ et ${{a}}-x$ : l\'un est l\'opposé de l\'autre. Réécris le second terme avec '
    'le même facteur que le premier avant de factoriser.',
    ['gcd(b+d,c+g)==1', 'c+g!=0', 'b!=d', 'c!=g'],
)

# --- v3 : (px + q)(mx + r) + p²x² − q² -----------------------------------------------------
N4_V3 = variation(
    CONSIGNE_FACTO + '\n\n$$({{eval:p*x+q}})({{eval:m*x+r}})+{{eval:p^2*x^2}}-{{eval:q^2}}$$\n\n$?$',
    [X, var('p', '2..4'), var('q', '1..5'), var('m', '1..3'), var('r', '1..9;±')],
    [case('({{eval:p*x+q}})({{eval:(m+p)*x+r-q}})', [
        erreur('({{eval:p*x+q}})({{eval:(m+p^2)*x+r-q}})', M4_V3_CARRE,
               'Carré du premier terme pris pour sa racine'),
        erreur('({{eval:p*x+q}})({{eval:(m+p)*x+r+q}})', M4_V3_SIGNE,
               'Signe du terme constant de A − B'),
        erreur('({{eval:p*x+q}})({{eval:(m+p)*x+r}})', M4_V3_OUBLI, 'Terme constant oublié'),
    ])],
    [
        'On reconnaît une différence de deux carrés : ${{eval:p^2*x^2}}-{{eval:q^2}}='
        '({{eval:p*x}})^2-{{q}}^2=({{eval:p*x-q}})({{eval:p*x+q}})$.',
        'Le facteur ${{eval:p*x+q}}$ est alors **commun** aux deux termes :',
        '$$({{eval:p*x+q}})\\big(({{eval:m*x+r}})+({{eval:p*x-q}})\\big)=' + couleur('{{solution}}')
        + '$$',
    ],
    'Repère une identité remarquable dans ${{eval:p^2*x^2}}-{{eval:q^2}}$ : elle contient un facteur '
    'qui apparaît déjà dans la première parenthèse.',
    ['gcd(p,q)==1', 'gcd(m+p,r-q)==1', 'r!=q'],
)

# --- v4 : QCM, la forme factorisée d'un trinôme (développement mental) ---------------------
# Bonne réponse (ax + b)(cx + d). Leurres : (ax − b)(cx − d), (ax + d)(cx + b), (ax + b)(cx − d).
# Différents de la bonne et entre eux : ad + bc ≠ 0 (L1), a ≠ c et b ≠ d (L2), b + d ≠ 0 (L1 ≠ L2) ;
# le terme constant de L3 est l'opposé de celui de la bonne.
N4_V4 = variation(
    'Parmi les expressions suivantes, laquelle est égale à :\n\n'
    '$${{eval:a*c*x^2+(a*d+b*c)*x+b*d}}$$\n\n'
    'Développe mentalement chaque proposition.\n\n'
    '```choix\n'
    '- $({{eval:a*x+b}})({{eval:c*x+d}})$\n'
    '- $({{eval:a*x-b}})({{eval:c*x-d}})$\n'
    '- $({{eval:a*x+d}})({{eval:c*x+b}})$\n'
    '- $({{eval:a*x+b}})({{eval:c*x-d}})$\n'
    '```',
    [X, var('a', '1..3'), var('b', '1..5;±'), var('c', '1..3'), var('d', '1..5;±')],
    [case('0')],
    [
        'On développe la bonne proposition : $({{eval:a*x+b}})({{eval:c*x+d}})='
        '{{eval:a*c*x^2}}{{eval:(a*d+b*c)*x;+}}{{eval:b*d;+}}$.',
        'Dans les autres, le terme en $x$ ou le terme constant n\'est pas le bon : '
        'seul ${{eval:a*c*x^2+(a*d+b*c)*x+b*d}}$ se retrouve.',
        'La forme factorisée est $' + couleur('({{eval:a*x+b}})({{eval:c*x+d}})') + '$.',
    ],
    'Pour chaque proposition, calcule le terme constant (produit des deux nombres) et le terme en '
    '$x$ (somme de deux produits croisés), puis compare avec l\'expression.',
    ['a*d+b*c!=0', 'a!=c', 'b!=d', 'b+d!=0'],
)


def specs_n4():
    s = []
    # v1 : −2(x − 3)² + 1 = −2x² + 12x − 17
    v = {'den': 1, 'u': 2, 'sg': 1, 'num': -2, 'pp': 3, 'p': 3, 'q': 1}
    s += [
        spec('v1 : −2(x − 3)² + 1', 0, v, 'correct', [poly([(-2, 'x^2'), (12, 'x'), (-17, '')])]),
        spec('v1 : ordre libre', 0, v, 'correct', [poly([(-17, ''), (12, 'x'), (-2, 'x^2')])]),
        spec('v1 : non réduit', 0, v, 'bad_form', ['-2x^2+12x-18+1'], violations=['form']),
    ]
    s += specs_erreurs(0, v, [
        (poly([(4, 'x^2'), (-24, 'x'), (37, '')]), M4_A_AU_CARRE, 'nombre au carré'),
        (poly([(-2, 'x^2'), (-17, '')]), M4_DP_OUBLI, 'double produit oublié'),
        (poly([(-2, 'x^2'), (-6, 'x'), (10, '')]), M4_A_SEUL, 'premier terme seulement'),
    ], 'v1')
    # ½(x + 4)² − 3 = ½x² + 4x + 5
    v = {'den': 2, 'u': 2, 'sg': 1, 'num': 1, 'pp': -2, 'p': -4, 'q': -3}
    s += [
        spec('v1 : ½(x + 4)² − 3', 0, v, 'correct', [poly([(F(1, 2), 'x^2'), (4, 'x'), (5, '')])]),
        spec('v1 : x²/2 écrit en fraction de x', 0, v, 'correct', ['\\frac{x^2}{2}+4x+5']),
        spec('v1 : coefficient décimal refusé (annoncé par la consigne)', 0, v, 'bad_form',
             ['0,5x^2+4x+5'], violations=['form']),
    ]
    s += specs_erreurs(0, v, [
        (poly([(F(1, 4), 'x^2'), (2, 'x'), (1, '')]), M4_A_AU_CARRE,
         'nombre au carré (fraction)'),
        (poly([(F(1, 2), 'x^2'), (5, '')]), M4_DP_OUBLI, 'double produit oublié (fraction)'),
        (poly([(F(1, 2), 'x^2'), (8, 'x'), (13, '')]), M4_A_SEUL, 'premier terme seulement (fraction)'),
    ], 'v1')
    # v2 : (x − 3)(2x − 1) − (3 − x)(3x + 4) = (x − 3)(5x + 3)
    v = {'a': 3, 'b': 2, 'c': -1, 'd': 3, 'g': 4}
    s += [
        spec('v2 : (x − 3)(5x + 3)', 1, v, 'correct', ['(x-3)(5x+3)']),
        spec('v2 : facteurs échangés', 1, v, 'correct', ['(5x+3)(x-3)']),
        spec('v2 : développé refusé', 1, v, 'bad_form', ['5x^2-12x-9'], violations=['form']),
    ]
    s += specs_erreurs(1, v, [
        ('(x-3)(-x-5)', M4_V2_SOUSTRAIT, 'seconds facteurs soustraits'),
        ('(x-3)(5x-5)', M4_V2_UN_TERME, 'terme constant soustrait'),
        ('(3-x)(5x+3)', M4_V2_SIGNE, 'signe du facteur commun'),
    ], 'v2')
    # v3 : (2x + 3)(x − 1) + 4x² − 9 = (2x + 3)(3x − 4)
    v = {'p': 2, 'q': 3, 'm': 1, 'r': -1}
    s += [
        spec('v3 : (2x + 3)(3x − 4)', 2, v, 'correct', ['(2x+3)(3x-4)']),
        spec('v3 : facteurs échangés', 2, v, 'correct', ['(3x-4)(2x+3)']),
        spec('v3 : développé refusé', 2, v, 'bad_form', ['6x^2+x-12'], violations=['form']),
    ]
    s += specs_erreurs(2, v, [
        ('(2x+3)(5x-4)', M4_V3_CARRE, 'carré pris pour la racine'),
        ('(2x+3)(3x+2)', M4_V3_SIGNE, 'signe du terme constant'),
        ('(2x+3)(3x-1)', M4_V3_OUBLI, 'terme constant oublié'),
    ], 'v3')
    v = {'p': 3, 'q': 2, 'm': 2, 'r': 5}
    s.append(spec('v3 : (3x + 2)(2x + 5) + 9x² − 4 = (3x + 2)(5x + 3)', 2, v, 'correct',
                  ['(3x+2)(5x+3)']))
    # v4 : 2x² − x − 3 = (2x − 3)(x + 1)
    v = {'a': 2, 'b': -3, 'c': 1, 'd': 1}
    s += [
        spec('v4 : bonne proposition', 3, v, 'correct', ['0']),
        spec('v4 : signes inversés', 3, v, 'incorrect', ['1']),
        spec('v4 : constantes échangées', 3, v, 'incorrect', ['2']),
        spec('v4 : signe du second facteur', 3, v, 'incorrect', ['3']),
    ]
    return s


N4 = modele(
    'Développer, factoriser, réduire (1re)',
    'Développer a(x − p)² + q avec a négatif ou fractionnaire, factoriser quand le facteur commun '
    'se cache (a − x = −(x − a), différence de deux carrés), reconnaître la forme factorisée d\'un '
    'trinôme : −2(x − 3)² + 1, ½(x + 4)² − 3, (x − a)(bx + c) − (a − x)(dx + e), '
    '(2x + 3)(x − 1) + 4x² − 9, 2x² − x − 3',
    '1_SPE', 120, [N4_V1, N4_V2, N4_V3, N4_V4], specs_n4())


# =============================================================================================
# N5 — 3-058 : calculer mentalement avec une identité remarquable (2 variations)
# =============================================================================================

CONSIGNE_N5 = ('Calcule de tête, sans calculatrice, en utilisant une identité remarquable '
               '(donne seulement le résultat).')

M5_CARRE_DIFF = ('Le carré d\'une différence n\'est pas la différence des carrés : pour une '
                 'différence de deux carrés, on multiplie la différence par la somme.')
M5_OUBLI_SOMME = ('Tu as oublié un facteur : une différence de deux carrés est le produit de la '
                  'différence par la somme.')
M5_CARRE_SOMME = ('Le carré d\'une somme n\'est pas la différence des carrés : pour une '
                  'différence de deux carrés, on multiplie la différence par la somme.')
M5_PLUS = ('Dans le produit d\'une somme par une différence, le carré du petit nombre se retire, '
           'il ne s\'ajoute pas.')
M5_OUBLI_K = 'Tu as oublié de retirer le carré du petit nombre.'
M5_K_PAS_CARRE = ('Il faut retirer le carré du petit nombre, pas le petit nombre lui-même.')

# --- v1 : n² − m², nombres proches ---------------------------------------------------------
N5_V1 = variation(
    CONSIGNE_N5 + '\n\n${{n}}^2-{{m}}^2=?$',
    [var('m', '20..90'), var('d', '1..6'), var('n', 'eval:m+d')],
    [case('{{eval:n^2-m^2}}', [
        erreur('{{eval:(n-m)^2}}', M5_CARRE_DIFF, 'Carré de la différence'),
        erreur('{{eval:n+m}}', M5_OUBLI_SOMME, 'Facteur oublié'),
        erreur('{{eval:(n+m)^2}}', M5_CARRE_SOMME, 'Carré de la somme'),
    ])],
    [
        'On reconnaît une différence de deux carrés : $a^2-b^2=(a-b)(a+b)$, avec $a={{n}}$ et '
        '$b={{m}}$.',
        '$({{n}}-{{m}})\\times({{n}}+{{m}})={{d}}\\times{{eval:n+m}}$.',
        '${{n}}^2-{{m}}^2=' + couleur('{{solution}}') + '$',
    ],
    'Au lieu de calculer les deux carrés, utilise $a^2-b^2=(a-b)(a+b)$ : la différence des deux '
    'nombres est petite.',
)

# --- v2 : (b + k)(b − k) = b² − k², b = 100 ou 50 -------------------------------------------
N5_V2 = variation(
    CONSIGNE_N5 + '\n\n${{eval:b+k}}\\times{{eval:b-k}}=?$',
    [var('b', '100|50'), var('k', '1..9')],
    [case('{{eval:b^2-k^2}}', [
        erreur('{{eval:b^2+k^2}}', M5_PLUS, 'Carré ajouté au lieu d\'être retiré'),
        erreur('{{eval:b^2}}', M5_OUBLI_K, 'Carré du petit nombre oublié'),
        erreur('{{eval:b^2-k}}', M5_K_PAS_CARRE, 'Petit nombre retiré sans être mis au carré'),
    ])],
    [
        '${{eval:b+k}}={{b}}+{{k}}$ et ${{eval:b-k}}={{b}}-{{k}}$ : on reconnaît $(a+b)(a-b)=a^2-b^2$ '
        'avec $a={{b}}$ et $b={{k}}$.',
        '${{b}}^2={{eval:b^2}}$ et ${{k}}^2={{eval:k^2}}$.',
        '${{eval:b+k}}\\times{{eval:b-k}}=' + couleur('{{solution}}') + '$',
    ],
    'Écris chaque facteur comme ${{b}}$ plus ou moins un petit nombre, puis utilise '
    '$(a+b)(a-b)=a^2-b^2$.',
)


def specs_n5():
    s = []
    # v1 : 53² − 47² = 600 (d = 6)
    v = {'m': 47, 'd': 6, 'n': 53}
    s += [spec('v1 : 53² − 47²', 0, v, 'correct', [entier(53**2 - 47**2)])]
    s += specs_erreurs(0, v, [
        (entier(36), M5_CARRE_DIFF, 'carré de la différence'),
        (entier(100), M5_OUBLI_SOMME, 'facteur oublié'),
        (entier(100**2), M5_CARRE_SOMME, 'carré de la somme'),
    ], 'v1')
    v = {'m': 20, 'd': 1, 'n': 21}
    s.append(spec('v1 : 21² − 20²', 0, v, 'correct', [entier(41)]))
    # v2 : 101 × 99 = 9 999
    v = {'b': 100, 'k': 1}
    s.append(spec('v2 : 101 × 99', 1, v, 'correct', [entier(9999)]))
    v = {'b': 100, 'k': 3}
    s.append(spec('v2 : 103 × 97', 1, v, 'correct', [entier(9991)]))
    s += specs_erreurs(1, v, [
        (entier(10009), M5_PLUS, 'carré ajouté'),
        (entier(10000), M5_OUBLI_K, 'carré oublié'),
        (entier(9997), M5_K_PAS_CARRE, 'petit nombre non élevé au carré'),
    ], 'v2')
    v = {'b': 50, 'k': 4}
    s.append(spec('v2 : 54 × 46', 1, v, 'correct', [entier(2484)]))
    return s


N5 = modele(
    'Calculer mentalement avec une identité remarquable',
    'Différence de deux carrés de nombres proches, produit (b + k)(b − k) avec b = 100 ou 50 : '
    '21² − 20², 53² − 47², 101 × 99, 54 × 46 (pièges : carré d\'une différence ou d\'une somme, '
    'facteur oublié, carré du petit nombre ajouté ou oublié)',
    '3', 60, [N5_V1, N5_V2], specs_n5())


# =============================================================================================
# N6 — 4-052 : convertir dans une grandeur quotient (3 variations)
# Unité imposée donnée dans l'énoncé, case nombre (voir l'en-tête).
# =============================================================================================

M6_MINUTES = ('Les durées ne sont pas dans la bonne unité : une vitesse en km/h se calcule avec une '
              'durée en heures.')
M6_CENT = ('Une minute n\'est pas un centième d\'heure : une heure vaut 60 minutes.')
M6_MULT = ('Pour obtenir la vitesse, on divise la distance par la durée : on ne les multiplie pas.')
M6_L_H = ('Tu as converti les minutes en heures, mais les litres sont encore des litres : '
          'un mètre cube vaut 1 000 litres.')
M6_H_OUBLIE = ('Tu as converti les litres en mètres cubes, mais il reste à passer des minutes aux '
               'heures : une heure vaut 60 minutes.')
M6_VIRGULE = ('Un mètre cube vaut 1 000 litres : la virgule se décale de trois rangs, pas de deux.')
M6_DIX = ('Tu as multiplié par un nombre dix fois trop petit : un millilitre d\'huile pèse '
          '0,92 g, un peu moins de 1 g.')
M6_VOLUME = ('La masse n\'est pas égale au volume : chaque millilitre d\'huile pèse moins d\'un '
             'gramme, utilise la masse volumique.')
M6_KG_TROP_TOT = ('Cette valeur est déjà en kilogrammes : la question demande d\'abord des '
                  'grammes.')
M6_G_PAS_CONV = ('Tu as laissé la masse en grammes : un kilogramme vaut 1 000 grammes.')
M6_KG_VIRGULE = ('Un kilogramme vaut 1 000 grammes : la virgule se décale de trois rangs, pas de '
                 'deux.')
M6_KG_MULT = ('Pour passer des grammes aux kilogrammes, on divise par 1 000 : on ne multiplie '
              'pas.')

# --- v1 : d km en t min → km/h -------------------------------------------------------------
N6_V1 = variation(
    'Un cycliste roule à vitesse constante : il parcourt ${{d}}~\\unit{km}$ en ${{t}}~\\unit{min}$. '
    'Quelle est sa vitesse, en kilomètres par heure ?\n\n$v=?~\\unit{km/h}$',
    [var('d', '3|6|9|12'), var('t', '6|10|12|15|20|30')],
    [case('{{eval:d*60/t;d}}', [
        erreur('{{eval:d/t;d}}', M6_MINUTES, 'Minutes non converties'),
        erreur('{{eval:100*d/t;d}}', M6_CENT, 'Minutes lues comme des centièmes d\'heure'),
        erreur('{{eval:d*t/60;d}}', M6_MULT, 'Distance et durée multipliées'),
    ])],
    [
        'La durée est en minutes : ${{t}}~\\unit{min}=\\dfrac{ {{t}} }{60}~\\unit{h}$.',
        'Une heure contient ${{eval:60/t;d}}$ fois cette durée : le cycliste parcourt '
        '${{eval:60/t;d}}\\times{{d}}~\\unit{km}$ en une heure.',
        '$v=' + couleur('{{solution}}') + '~\\unit{km/h}$',
    ],
    'Une vitesse en km/h est le nombre de kilomètres parcourus en une heure : combien de fois la '
    'durée donnée rentre-t-elle dans une heure ?',
)

# --- v2 : d L/min → m³/h --------------------------------------------------------------------
N6_V2 = variation(
    'Un robinet débite ${{d}}~\\unit{L/min}$. Quel est son débit, en mètres cubes par heure ?\n\n'
    '$q=?~\\unit{m^3/h}$',
    [var('d', '10|15|20|25|30|40|50')],
    [case('{{eval:d*60/1000;d}}', [
        erreur('{{eval:d*60;d}}', M6_L_H, 'Litres non convertis en mètres cubes'),
        erreur('{{eval:d/1000;d}}', M6_H_OUBLIE, 'Minutes non converties en heures'),
        erreur('{{eval:d*60/100;d}}', M6_VIRGULE, 'Virgule décalée de deux rangs au lieu de trois'),
    ])],
    [
        'En une heure ($60~\\unit{min}$), le robinet débite $60\\times{{d}}={{eval:d*60}}~\\unit{L}$.',
        'Comme $1~\\unit{m^3}=1\\,000~\\unit{L}$, on divise par $1\\,000$.',
        '$q=' + couleur('{{solution}}') + '~\\unit{m^3/h}$',
    ],
    'Calcule d\'abord le volume débité en une heure, en litres, puis convertis-le en mètres cubes.',
)

# --- v3 : V mL d'huile de masse volumique 0,92 g/mL : masse en g, puis en kg --------------
N6_V3 = variation(
    'Un flacon contient ${{vol}}~\\unit{mL}$ d\'huile, de masse volumique $0{,}92~\\unit{g/mL}$ '
    '(un millilitre d\'huile pèse $0{,}92~\\unit{g}$). Calcule la masse de l\'huile, d\'abord en '
    'grammes, puis en kilogrammes.\n\n'
    'En grammes : $?~\\unit{g}$\n\n'
    'En kilogrammes : $?~\\unit{kg}$',
    [var('k', '2..20'), var('vol', 'eval:50*k')],
    [case('{{eval:46*k}}', [
        erreur('{{eval:46*k/10;d}}', M6_DIX, 'Masse volumique dix fois trop petite'),
        erreur('{{eval:vol}}', M6_VOLUME, 'Masse égale au volume'),
        erreur('{{eval:46*k/1000;d}}', M6_KG_TROP_TOT, 'Résultat déjà converti en kilogrammes'),
    ]),
     case('{{eval:46*k/1000;d}}', [
        erreur('{{eval:46*k}}', M6_G_PAS_CONV, 'Grammes non convertis'),
        erreur('{{eval:46*k/100;d}}', M6_KG_VIRGULE, 'Virgule décalée de deux rangs'),
        erreur('{{eval:46*k*1000}}', M6_KG_MULT, 'Multiplication au lieu de la division'),
    ])],
    [
        '${{vol}}$ millilitres pèsent ${{vol}}\\times0{,}92~\\unit{g}=' + couleur('{{eval:46*k}}')
        + '~\\unit{g}$ (on **multiplie** : chaque millilitre pèse $0{,}92~\\unit{g}$).',
        'Un kilogramme vaut $1\\,000~\\unit{g}$ : on divise par $1\\,000$.',
        '${{eval:46*k}}~\\unit{g}=' + couleur('{{eval:46*k/1000;d}}') + '~\\unit{kg}$',
    ],
    'Un millilitre d\'huile pèse $0{,}92~\\unit{g}$ : que fais-tu pour {{vol}} millilitres ? '
    'Ensuite, convertis des grammes en kilogrammes.',
)


def specs_n6():
    s = []
    # v1 : 3 km en 12 min = 15 km/h
    v = {'d': 3, 't': 12}
    s.append(spec('v1 : 3 km en 12 min', 0, v, 'correct', ['15']))
    s += specs_erreurs(0, v, [
        (decimal(F(3, 12)), M6_MINUTES, 'minutes non converties'),
        (decimal(F(300, 12)), M6_CENT, 'centièmes d\'heure'),
        (decimal(F(36, 60)), M6_MULT, 'produit'),
    ], 'v1')
    v = {'d': 7, 't': 20}
    s.append(spec('v1 : 7 km en 20 min', 0, v, 'correct', ['21']))
    # v2 : 25 L/min = 1,5 m³/h
    v = {'d': 25}
    s.append(spec('v2 : 25 L/min', 1, v, 'correct', ['1{,}5']))
    s += specs_erreurs(1, v, [
        (entier(1500), M6_L_H, 'litres non convertis'),
        (decimal(F(25, 1000)), M6_H_OUBLIE, 'minutes non converties'),
        ('15', M6_VIRGULE, 'virgule décalée'),
    ], 'v2')
    v = {'d': 10}
    s.append(spec('v2 : 10 L/min', 1, v, 'correct', ['0{,}6']))
    # v3 : 750 mL = 690 g = 0,69 kg
    v = {'k': 15, 'vol': 750}
    s.append(spec('v3 : 750 mL', 2, v, 'correct', ['690', '0{,}69']))
    s += [spec('v3 : g : ' + nom, 2, v, 'incorrect', [rep, '0{,}69'], resoudre(msg, v))
          for rep, msg, nom in [
              ('69', M6_DIX, 'masse volumique dix fois trop petite'),
              ('750', M6_VOLUME, 'masse égale au volume'),
              ('0{,}69', M6_KG_TROP_TOT, 'déjà en kilogrammes'),
          ]]
    s += [spec('v3 : kg : ' + nom, 2, v, 'incorrect', ['690', rep], resoudre(msg, v))
          for rep, msg, nom in [
              ('690', M6_G_PAS_CONV, 'grammes non convertis'),
              ('6{,}9', M6_KG_VIRGULE, 'virgule décalée'),
              (entier(690000), M6_KG_MULT, 'multiplication'),
          ]]
    v = {'k': 4, 'vol': 200}
    s.append(spec('v3 : 200 mL', 2, v, 'correct', ['184', '0{,}184']))
    return s


N6 = modele(
    'Convertir dans une grandeur quotient',
    'Vitesse en km/h à partir de kilomètres et de minutes, débit en m³/h à partir de litres par '
    'minute, masse d\'un volume d\'huile en g puis en kg avec sa masse volumique : 3 km en 12 min, '
    '25 L/min, 750 mL d\'huile (pièges : minutes non converties, litres non convertis, masse '
    'obtenue par division)',
    '4', 90, [N6_V1, N6_V2, N6_V3], specs_n6())


# =============================================================================================
# H2 — hors programme, niveau 2 : raisonner sans tout résoudre (2 variations)
# =============================================================================================

M_H2_C_PAS_MULT = ('Si on multiplie le membre de gauche par un nombre, il faut multiplier celui de '
                   'droite par le même nombre.')
M_H2_B_PAS_MULT = ('Le terme sans $x$ est multiplié lui aussi : tout le membre de gauche est '
                   'multiplié par le même nombre.')
M_H2_B_DEUX_FOIS = ('Le terme sans $x$ est déjà compris dans le membre de gauche : tu l\'as compté '
                    'deux fois.')
M_H2_PARTIE_ENTIERE = ('Le seuil n\'est pas un entier : sa partie entière ne convient pas, '
                       'l\'entier d\'après est le premier qui convient.')
M_H2_B_OUBLIE = ('Le nombre retranché à gauche passe de l\'autre côté en s\'ajoutant : tu l\'as '
                 'oublié.')
M_H2_B_RETRANCHE = ('Le nombre retranché à gauche passe de l\'autre côté en s\'ajoutant, il ne '
                    's\'y retranche pas.')

# --- v1 : ax + b = c, que vaut (ka)x + kb (+ d) ? --------------------------------------------
# c = a×q + r + b avec 0 < r < a : x n'est jamais entier (inutile de le calculer).
N_H2_V1 = variation(
    'On sait que ${{a}}x+{{b}}={{c}}$.\n\nSans chercher à calculer $x$, donne la valeur de '
    '${{eval:k*a}}x+{{eval:k*b}}{{if:w==1|+{{d}}|}}$.\n\n${{eval:k*a}}x+{{eval:k*b}}'
    '{{if:w==1|+{{d}}|}}=?$',
    [var('a', '3..9'), var('b', '1..9'), var('q', '2..6'), var('r', '1..2'),
     var('c', 'eval:a*q+r+b'), var('k', '2..4'), var('w', '0|1'), var('d', '1..9')],
    [case('{{eval:k*c+w*d}}', [
        erreur('{{eval:c+w*d}}', M_H2_C_PAS_MULT, 'Second membre non multiplié'),
        erreur('{{eval:k*c-k*b+b+w*d}}', M_H2_B_PAS_MULT, 'Terme sans x non multiplié'),
        erreur('{{eval:k*c+k*b+w*d}}', M_H2_B_DEUX_FOIS, 'Terme sans x compté deux fois'),
    ])],
    [
        'Inutile de calculer $x$ (ce n\'est pas un entier). ${{eval:k*a}}x+{{eval:k*b}}$ est le '
        'produit par ${{k}}$ de ${{a}}x+{{b}}$ :',
        '${{eval:k*a}}x+{{eval:k*b}}={{k}}\\times({{a}}x+{{b}})={{k}}\\times{{c}}={{eval:k*c}}$.',
        '{{if:w==1|On ajoute ensuite ${{d}}$ : ${{eval:k*c}}+{{d}}$.|Le résultat est donc '
        '${{eval:k*c}}$.}}',
        '${{eval:k*a}}x+{{eval:k*b}}{{if:w==1|+{{d}}|}}=' + couleur('{{solution}}') + '$',
    ],
    'Compare l\'expression demandée à ${{a}}x+{{b}}$ : par quel nombre faut-il multiplier le '
    'membre de gauche pour passer de l\'une à l\'autre ?',
    ['r<a'],
)

# --- v2 : le plus petit entier n tel que a×n − b > c (seuil non entier) ---------------------
# a×n − b > c  ⟺  n > (b + c)/a = q + r/a ; c = a×q + r − b. Conditions : r < a, c > b, b ≥ 2a
# (les trois erreurs diffèrent de la bonne et entre elles).
N_H2_V2 = variation(
    'Quel est le plus petit entier $n$ tel que ${{a}}n-{{b}}>{{c}}$ ?\n\n$n=?$',
    [var('a', '3..8'), var('b', '6..20'), var('q', '8..20'), var('r', '1..7'),
     var('c', 'eval:a*q+r-b')],
    [case('{{eval:q+1}}', [
        erreur('{{eval:q}}', M_H2_PARTIE_ENTIERE, 'Partie entière du seuil'),
        erreur('{{eval:floor(c/a)+1}}', M_H2_B_OUBLIE, 'Nombre retranché oublié'),
        erreur('{{eval:floor((c-b)/a)+1}}', M_H2_B_RETRANCHE, 'Nombre retranché des deux côtés'),
    ])],
    [
        'On ajoute ${{b}}$ aux deux membres : ${{a}}n>{{eval:b+c}}$, soit $n>\\dfrac{ {{eval:b+c}} }'
        '{ {{a}} }$.',
        '${{a}}\\times{{q}}={{eval:a*q}}$ et ${{a}}\\times{{eval:q+1}}={{eval:a*(q+1)}}$ : '
        '${{eval:b+c}}$ est compris entre ces deux nombres, donc le seuil est entre ${{q}}$ et '
        '${{eval:q+1}}$. Le seuil n\'est pas entier : ${{q}}$ est trop petit, ${{eval:q+1}}$ convient.',
        'Le plus petit entier est $' + couleur('{{solution}}') + '$.',
    ],
    'Isole $n$ en ajoutant ${{b}}$ aux deux membres, puis repère entre quels entiers se trouve le '
    'seuil.',
    ['r<a', 'c>b', 'b>=2*a'],
)


def specs_h2():
    s = []
    # v1 : 3x + 5 = 14 (q = 2, r = 3 > a refusé) → 4x + 7 = 12 : a = 4, b = 7, q = 1... valeurs sûres
    v = {'a': 4, 'b': 3, 'q': 2, 'r': 1, 'c': 12, 'k': 3, 'w': 0, 'd': 5}
    s.append(spec('v1 : 4x + 3 = 12, 12x + 9 = 36', 0, v, 'correct', [entier(36)]))
    s += specs_erreurs(0, v, [
        ('12', M_H2_C_PAS_MULT, 'second membre non multiplié'),
        (entier(36 - 9 + 3), M_H2_B_PAS_MULT, 'terme sans x non multiplié'),
        (entier(36 + 9), M_H2_B_DEUX_FOIS, 'terme sans x compté deux fois'),
    ], 'v1')
    v = {'a': 7, 'b': 4, 'q': 2, 'r': 2, 'c': 20, 'k': 2, 'w': 1, 'd': 3}
    s.append(spec('v1 : 7x + 4 = 20, 14x + 8 + 3 = 43', 0, v, 'correct', [entier(43)]))
    s += specs_erreurs(0, v, [
        ('23', M_H2_C_PAS_MULT, 'second membre non multiplié (avec d)'),
        (entier(40 - 8 + 4 + 3), M_H2_B_PAS_MULT, 'terme sans x non multiplié (avec d)'),
        (entier(40 + 8 + 3), M_H2_B_DEUX_FOIS, 'terme sans x compté deux fois (avec d)'),
    ], 'v1')
    # v2 : 4n − 9 > 31 + ... : a = 4, b = 9, q = 12, r = 3, c = 4*12+3-9 = 42 → n > 12,75 → 13
    v = {'a': 4, 'b': 9, 'q': 12, 'r': 3, 'c': 42}
    s.append(spec('v2 : 4n − 9 > 42, n > 12,75', 1, v, 'correct', ['13']))
    s += specs_erreurs(1, v, [
        ('12', M_H2_PARTIE_ENTIERE, 'partie entière'),
        ('11', M_H2_B_OUBLIE, 'nombre oublié'),   # floor(42/4)+1 = 11
        ('9', M_H2_B_RETRANCHE, 'nombre retranché'),  # floor(33/4)+1 = 9
    ], 'v2')
    v = {'a': 5, 'b': 11, 'q': 10, 'r': 2, 'c': 41}
    s.append(spec('v2 : 5n − 11 > 41', 1, v, 'correct', ['11']))
    return s


N_H2 = modele(
    'Raisonner sans tout résoudre',
    'Utiliser une égalité ou une inégalité sans calculer l\'inconnue : la valeur de 6x + 10 quand '
    '3x + 5 = 14 (le multiple d\'une égalité), le plus petit entier n tel que an − b > c '
    '(seuil non entier) (pièges : second membre non multiplié, terme sans x oublié, borne stricte)',
    '2', 60, [N_H2_V1, N_H2_V2], specs_h2())


# =============================================================================================
# H3 — hors programme, niveau 2 : isoler une lettre dans une somme d'inverses (2 variations)
# Jugée par équivalence (requiredForm pattern 'u').
# =============================================================================================

CONSIGNE_H3 = ('Exprime la lettre demandée en fonction des autres, sans signe « − » en début '
               'de numérateur ni de dénominateur (toutes les lettres sont non nulles et '
               'aucun dénominateur ne s\'annule).')

M_H3_SANS_INVERSE = ('Tu as isolé l\'inverse sans l\'inverser : ce que tu as écrit est la valeur de '
                     'l\'inverse de la lettre, pas de la lettre.')
M_H3_TERME_A_TERME = ('L\'inverse d\'une différence n\'est pas la différence des inverses : on '
                      'réduit d\'abord au même dénominateur, puis on inverse.')
M_H3_SIGNE = ('Vérifie le signe : le terme qui passe de l\'autre côté change de signe, et la '
              'différence des deux inverses garde son ordre.')
M_H3_UN_SEUL = ('Tu as inversé un seul terme : il faut d\'abord écrire l\'inverse de la lettre '
                'comme un seul quotient, puis l\'inverser en entier.')
M_H3_TERMES = ('Tu as inversé chaque terme séparément : l\'inverse d\'une somme ou d\'une '
               'différence n\'est pas la somme ou la différence des inverses.')

# --- v1 : 1/f = 1/a + 1/b (lentille) : exprimer a (ou b) -----------------------------------
N_H3_V1 = variation(
    CONSIGNE_H3 + '\n\nPour une lentille, la distance focale $f$ et les distances $a$ et $b$ '
    '(objet et image) vérifient $\\dfrac{1}{f}=\\dfrac{1}{a}+\\dfrac{1}{b}$. Exprime '
    '${{if:w==0|a|b}}$ en fonction de $f$ et ${{if:w==0|b|a}}$.\n\n${{if:w==0|a|b}}=?$',
    [var('w', '0|1')],
    [case('{{if:w==0|\\frac{fb}{b-f}|\\frac{fa}{a-f}}}', [
        erreur('{{if:w==0|f-b|f-a}}', M_H3_TERME_A_TERME, 'Inverses retranchés terme à terme'),
        erreur('{{if:w==0|\\frac{b-f}{fb}|\\frac{a-f}{fa}}}', M_H3_SANS_INVERSE,
               'Inverse non inversé'),
        erreur('{{if:w==0|\\frac{fb}{f+b}|\\frac{fa}{f+a}}}', M_H3_SIGNE, 'Signe de la différence'),
    ], requiredForm={'pattern': 'u'})],
    [
        'On isole l\'inverse cherché : $\\dfrac{1}{ {{if:w==0|a|b}} }=\\dfrac{1}{f}-\\dfrac{1}'
        '{ {{if:w==0|b|a}} }$.',
        'On réduit au même dénominateur : $\\dfrac{1}{ {{if:w==0|a|b}} }={{if:w==0|\\dfrac{b-f}{fb}|'
        '\\dfrac{a-f}{fa}}}$.',
        'On inverse les deux membres : ${{if:w==0|a|b}}='
        + couleur('{{if:w==0|\\dfrac{fb}{b-f}|\\dfrac{fa}{a-f}}}') + '$.',
    ],
    'Isole d\'abord $\\dfrac{1}{ {{if:w==0|a|b}} }$ (c\'est lui qui est dans l\'égalité), réduis le '
    'second membre en un seul quotient, puis passe à l\'inverse.',
)

# --- v2 : 1/x + p/y = q/u : exprimer x -----------------------------------------------------
N_H3_V2 = variation(
    CONSIGNE_H3 + '\n\nOn donne $\\dfrac{1}{x}+\\dfrac{ {{p}} }{y}=\\dfrac{ {{q}} }{u}$. Exprime $x$ '
    'en fonction de $y$ et $u$.\n\n$x=?$',
    [var('p', '2..5'), var('q', '2..7')],
    [case('\\frac{uy}{{{q}}y-{{p}}u}', [
        erreur('\\frac{u}{{{q}}}-\\frac{{{p}}}{y}', M_H3_UN_SEUL, 'Un seul terme inversé'),
        erreur('\\frac{u}{{{q}}}-\\frac{y}{{{p}}}', M_H3_TERMES, 'Chaque terme inversé séparément'),
        erreur('\\frac{u}{{{q}}}+\\frac{y}{{{p}}}', M_H3_TERMES,
               'Chaque terme inversé séparément, signe changé'),
    ], requiredForm={'pattern': 'u'})],
    [
        'On isole $\\dfrac{1}{x}$ : $\\dfrac{1}{x}=\\dfrac{ {{q}} }{u}-\\dfrac{ {{p}} }{y}$.',
        'Même dénominateur : $\\dfrac{1}{x}=\\dfrac{ {{q}}y-{{p}}u }{uy}$.',
        'On inverse : $x=' + couleur('\\dfrac{uy}{ {{q}}y-{{p}}u }') + '$.',
    ],
    'Commence par isoler $\\dfrac{1}{x}$, mets le second membre sur un seul quotient, puis passe à '
    'l\'inverse des deux membres.',
    ['p!=q'],
)


def specs_h3():
    s = []
    v = {'w': 0}
    s += [
        spec('v1 : a = fb/(b − f)', 0, v, 'correct', ['\\frac{fb}{b-f}']),
        spec('v1 : écriture équivalente', 0, v, 'correct', ['\\frac{bf}{b-f}']),
        spec('v1 : inverse d\'un quotient', 0, v, 'correct', ['\\frac{1}{\\frac{1}{f}-\\frac{1}{b}}']),
    ]
    s += specs_erreurs(0, v, [
        ('f-b', M_H3_TERME_A_TERME, 'inverses retranchés'),
        ('\\frac{b-f}{fb}', M_H3_SANS_INVERSE, 'inverse non inversé'),
        ('\\frac{fb}{f+b}', M_H3_SIGNE, 'signe'),
    ], 'v1')
    v = {'w': 1}
    s.append(spec('v1 : b = fa/(a − f)', 0, v, 'correct', ['\\frac{fa}{a-f}']))
    v = {'p': 2, 'q': 3}
    s += [
        spec('v2 : x = uy/(3y − 2u)', 1, v, 'correct', ['\\frac{uy}{3y-2u}']),
        spec('v2 : écriture équivalente', 1, v, 'correct', ['\\frac{yu}{3y-2u}']),
    ]
    s += specs_erreurs(1, v, [
        ('\\frac{u}{3}-\\frac{2}{y}', M_H3_UN_SEUL, 'un seul terme inversé'),
        ('\\frac{u}{3}-\\frac{y}{2}', M_H3_TERMES, 'chaque terme inversé'),
        ('\\frac{u}{3}+\\frac{y}{2}', M_H3_TERMES, 'chaque terme inversé, signe changé'),
    ], 'v2')
    v = {'p': 3, 'q': 5}
    s.append(spec('v2 : x = uy/(5y − 3u)', 1, v, 'correct', ['\\frac{uy}{5y-3u}']))
    return s


N_H3 = modele(
    'Isoler une lettre dans une somme d\'inverses',
    'Isoler une lettre dans une égalité de somme d\'inverses : 1/f = 1/a + 1/b (lentille) → a, '
    '1/x + 2/y = 3/u → x (pièges : inverser chaque terme séparément, oublier d\'inverser)',
    '2', 90, [N_H3_V1, N_H3_V2], specs_h3())


if __name__ == '__main__':
    ecrire('n4-developper-factoriser-1re', N4)
    ecrire('n5-identites-calcul-mental', N5)
    ecrire('n6-grandeur-quotient', N6)
    ecrire('h2-raisonner-sans-resoudre', N_H2)
    ecrire('h3-somme-inverses', N_H3)
