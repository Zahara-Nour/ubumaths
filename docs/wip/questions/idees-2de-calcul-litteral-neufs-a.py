"""Écrit les modèles neufs N1 à N4 du chantier idees-2de-calcul-litteral dans
scripts/questions/idees-2de-calcul-litteral-neufs/ (n5 à n8 : script -neufs-b.py).

Phase 0 validée par David le 2026-11-29 (« je te suis » ; journal
docs/archive/wip/idees-2de-calcul-litteral/idees-2de-calcul-litteral-progress.md, § Décisions de David). Fiches N1 à N4 dans
docs/archive/wip/idees-2de-calcul-litteral/idees-2de-calcul-litteral-fiches.md. Tous en Seconde (grades ["2"]), point prévu 2-262
(rangement par migration, après la création en brouillon) :
N1 2-262, N2 2-262, N3 2-262, N4 2-262.

Ni theme, ni domain, ni subdomain, ni id : create-questions --publier écrit l'id.

Règles suivies (couvrir-un-niveau.md § 5) : trois erreurs prévues par case d'écriture ordinaire,
chacune avec sa spec `incorrect` qui nomme son message (écrit sans mathématiques ou avec une
seule variable `${{k}}$`, pour que la réécriture ne le déforme pas) ; un coup de pouce par
variation, qui ne donne jamais la réponse ; la consigne dit ce que la forme exigée refuse.

Choix d'écriture :
- N1, N2 : polynômes écrits par `{{eval:…}}` avec x = 'x|x' ; forme réduite = contrainte `form`
  stricte par défaut (ADR 0013). Coefficients fractionnaires écrits `{{eval:p/q}}x` (fraction
  LaTeX) ; ordre des termes libre.
- N3 : `requiredForm` motif `u/v` (racine = une division) : un seul quotient, numérateur
  développé ou factorisé ; deux fractions côte à côte (somme ou produit) = `bad_form`.
- N4 : v0 entiers (forme par défaut) ; v1 à v3 `exactReduced` (fraction irréductible ou entier,
  a + b√n sans calcul restant).

Usage : python3 docs/wip/questions/idees-2de-calcul-litteral-neufs-a.py scripts/questions/idees-2de-calcul-litteral-neufs
"""
import json
import os
import re
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
X = {'name': 'x', 'expression': 'x|x'}
LEVEL_N1, LEVEL_N2, LEVEL_N3, LEVEL_N4 = 5, 6, 7, 5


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


def modele(title, description, level, delay, variations, specs):
    return {'title': title, 'description': description, 'grades': ['2'], 'level': level,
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
    """Polynôme LaTeX d'élève : termes = liste de (coefficient, monôme), dans l'ordre d'écriture.
    Le monôme est '' pour une constante ('x^2', 'x', 'xy', 'y^2'… sinon)."""
    s = ''
    for i, (c, mono) in enumerate(termes):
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


def specs_erreurs(vi, v, erreurs_py, desc):
    """Une spec `incorrect` par erreur prévue : (réponse LaTeX, message gabarit, nom)."""
    return [spec(desc + ' : ' + nom, vi, v, 'incorrect', [rep], resoudre(msg, v))
            for rep, msg, nom in erreurs_py]


# =============================================================================================
# N1 — 2-262 : développer avec une identité remarquable, coefficients négatifs ou fractions.
# Une case, forme réduite exigée.
# =============================================================================================

CONSIGNE_N1 = ('Développe avec une identité remarquable et écris le résultat sous forme '
               'réduite : une expression qu\'on peut encore réduire est refusée.')

M1_OUBLI = ('Tu as oublié le double produit : le développement d\'un carré a trois termes, pas '
            'deux.')
M1_SIGNE_DP = ('Regarde le signe du double produit : c\'est le produit des signes des deux '
               'termes de la parenthèse.')
M1_CARRE_NEG = ('Le carré d\'un nombre négatif est positif : le terme en $x^2$ ne peut pas être '
                'négatif.')
M1_CARRE_FRAC = ('Le carré d\'une fraction se calcule en élevant le numérateur ET le '
                 'dénominateur au carré.')
M1_FRAC_DP = 'Dans le double produit, le terme avec la fraction garde son dénominateur.'
M1_B2_PLUS = ('Dans $a^2 - b^2$, le carré de $b$ se soustrait : le résultat n\'a pas de signe '
              '« + » pour ce terme.')
M1_B_PAS_CARRE = ('Le second terme de $a^2 - b^2$ est le carré de $b$ : il faut élever au carré '
                  'le numérateur ET le dénominateur de la fraction.')
M1_K_PAS_CARRE = ('Dans $a^2 - b^2$, le premier terme est le carré de $a$ : le coefficient de $x$ '
                  'est aussi élevé au carré.')
M1_DP2 = ('Dans le double produit, n\'oublie pas le facteur $2$ : c\'est deux fois le produit '
          'des deux termes.')

# --- v0 : (kx ± a)², k de −5 à −2 ---------------------------------------------------------
N1_V0 = variation(
    CONSIGNE_N1 + '\n\n$$({{eval:k*x+s*a}})^2$$\n\n$?$',
    [X, var('k', '-5..-2'), var('s', '1|-1'), var('a', '1..9')],
    [case('{{eval:k^2*x^2+2*s*a*k*x+a^2}}', [
        erreur('{{eval:k^2*x^2+a^2}}', M1_OUBLI, 'Double produit oublié'),
        erreur('{{eval:k^2*x^2-2*s*a*k*x+a^2}}', M1_SIGNE_DP, 'Signe du double produit'),
        erreur('{{eval:-k^2*x^2+2*s*a*k*x+a^2}}', M1_CARRE_NEG, 'Carré négatif'),
    ])],
    [
        '**Carré d\'une {{if:s==1|somme|différence}}** : $(A{{if:s==1|+|-}}B)^2=A^2'
        '{{if:s==1|+|-}}2AB+B^2$, avec $A={{eval:k*x}}$ et $B={{a}}$.',
        '$$({{eval:k*x+s*a}})^2=({{eval:k*x}})^2{{if:s==1|+|-}}2\\times({{eval:k*x}})\\times{{a}}'
        '+{{a}}^2={{eval:k^2*x^2}}{{eval:2*s*a*k*x;+}}{{eval:a^2;+}}$$',
        'Le carré de ${{eval:k*x}}$ est positif, et le double produit prend le signe de '
        '${{eval:k*s*a}}$ : $${{eval:k^2*x^2+2*s*a*k*x+a^2}}$$',
        '$$({{eval:k*x+s*a}})^2=' + couleur('{{solution}}') + '$$',
    ],
    'Le premier terme de la parenthèse est ${{eval:k*x}}$, le second ${{eval:s*a;+}}$ : utilise '
    '$(A+B)^2=A^2+2AB+B^2$ en gardant le signe de chaque terme.',
)

# --- v1 : (px/q ± a)² ---------------------------------------------------------------------
N1_V1 = variation(
    CONSIGNE_N1 + ' Les coefficients sont des fractions irréductibles.\n\n'
    '$$\\left(\\dfrac{ {{eval:p*x}} }{ {{q}} }{{eval:s*a;+}}\\right)^2$$\n\n$?$',
    [X, var('p', '1..3'), var('q', '2..4'), var('s', '1|-1'), var('a', '1..6')],
    [case('{{eval:p^2/q^2}}x^2{{eval:2*s*a*p/q;+}}x{{eval:a^2;+}}', [
        erreur('{{eval:p^2/q}}x^2{{eval:2*s*a*p/q;+}}x{{eval:a^2;+}}', M1_CARRE_FRAC,
               'Carré de la fraction mal calculé'),
        erreur('{{eval:p^2/q^2}}x^2{{eval:a^2;+}}', M1_OUBLI, 'Double produit oublié'),
        erreur('{{eval:p^2/q^2}}x^2{{eval:2*s*a*p;+}}x{{eval:a^2;+}}', M1_FRAC_DP,
               'Dénominateur oublié dans le double produit'),
    ])],
    [
        '**Carré d\'une {{if:s==1|somme|différence}}** : $(A{{if:s==1|+|-}}B)^2=A^2'
        '{{if:s==1|+|-}}2AB+B^2$, avec $A=\\dfrac{ {{eval:p*x}} }{ {{q}} }$ et $B={{a}}$.',
        '$A^2=\\dfrac{ {{eval:p^2*x^2}} }{ {{eval:q^2}} }$ (on élève le numérateur et le '
        'dénominateur au carré) et $2AB={{eval:2*a*p/q}}x$.',
        '$$\\left(\\dfrac{ {{eval:p*x}} }{ {{q}} }{{eval:s*a;+}}\\right)^2='
        + couleur('{{solution}}') + '$$',
    ],
    'Pour le carré de $\\dfrac{ {{eval:p*x}} }{ {{q}} }$, élève le numérateur ET le dénominateur '
    'au carré ; pour le double produit, multiplie $2$, la fraction et ${{a}}$.',
    ['gcd(p,q)==1', '2*a*p!=q'],
)

# --- v2 : (kx − a/q)(kx + a/q) ------------------------------------------------------------
N1_V2 = variation(
    CONSIGNE_N1 + '\n\n$$\\left({{eval:k*x}}-\\dfrac{ {{m}} }{ {{q}} }\\right)'
    '\\left({{eval:k*x}}+\\dfrac{ {{m}} }{ {{q}} }\\right)$$\n\n$?$',
    [X, var('k', '2..5;±'), var('m', '1..4'), var('q', '2..5')],
    [case('{{eval:k^2}}x^2-{{eval:m^2/q^2}}', [
        erreur('{{eval:k^2}}x^2+{{eval:m^2/q^2}}', M1_B2_PLUS, 'Signe du carré de b'),
        erreur('{{eval:k^2}}x^2-{{eval:m/q}}', M1_B_PAS_CARRE, 'Fraction non élevée au carré'),
        erreur('{{eval:k}}x^2-{{eval:m^2/q^2}}', M1_K_PAS_CARRE, 'Coefficient non élevé au carré'),
    ])],
    [
        '**Produit d\'une somme par une différence** : $(A-B)(A+B)=A^2-B^2$, avec '
        '$A={{eval:k*x}}$ et $B=\\dfrac{ {{m}} }{ {{q}} }$.',
        '$A^2={{eval:k^2}}x^2$ et $B^2=\\dfrac{ {{eval:m^2}} }{ {{eval:q^2}} }$.',
        '$$\\left({{eval:k*x}}-\\dfrac{ {{m}} }{ {{q}} }\\right)\\left({{eval:k*x}}+'
        '\\dfrac{ {{m}} }{ {{q}} }\\right)=' + couleur('{{solution}}') + '$$',
    ],
    'Reconnais $(A-B)(A+B)$ : $A$ est le terme en $x$, $B$ la fraction. Élève chacun au carré.',
    ['gcd(m,q)==1'],
)

# --- v3 : (px ± ry)², deux lettres tirées -------------------------------------------------
N1_V3 = variation(
    CONSIGNE_N1 + '\n\n$$({{eval:p*x+r*y}})^2$$\n\n$?$',
    [var('x', 'x|m|t'), var('y', 'y|n|u'), var('p', '2..5;±'), var('r', '2..5;±')],
    [case('{{eval:p^2*x^2+2*p*r*x*y+r^2*y^2}}', [
        erreur('{{eval:p^2*x^2+r^2*y^2}}', M1_OUBLI, 'Double produit oublié'),
        erreur('{{eval:p^2*x^2-2*p*r*x*y+r^2*y^2}}', M1_SIGNE_DP, 'Signe du double produit'),
        erreur('{{eval:p^2*x^2+p*r*x*y+r^2*y^2}}', M1_DP2, 'Facteur 2 du double produit oublié'),
    ])],
    [
        '**Carré d\'une somme** : $(A+B)^2=A^2+2AB+B^2$, avec $A={{eval:p*x}}$ et $B={{eval:r*y}}$ '
        '(chaque terme garde son signe).',
        '$$({{eval:p*x+r*y}})^2={{eval:p^2*x^2}}+2\\times({{eval:p*x}})\\times({{eval:r*y}})'
        '{{eval:r^2*y^2;+}}$$',
        '$$({{eval:p*x+r*y}})^2=' + couleur('{{solution}}') + '$$',
    ],
    'Le premier terme de la parenthèse est ${{eval:p*x}}$ et le second ${{eval:r*y;+}}$ : élève '
    'chaque terme au carré, puis calcule le double produit avec son signe.',
    ['p!=r'],
)


def specs_n1():
    s = []
    # v0 : (−3x + 2)² = 9x² − 12x + 4
    v = {'k': -3, 's': 1, 'a': 2}
    juste = poly([(9, 'x^2'), (-12, 'x'), (4, '')])
    s += [
        spec('v0 : (−3x + 2)²', 0, v, 'correct', [juste]),
        spec('v0 : ordre libre', 0, v, 'correct', [poly([(4, ''), (-12, 'x'), (9, 'x^2')])]),
        spec('v0 : non réduit', 0, v, 'bad_form', ['9x^2-6x-6x+4'], violations=['form']),
    ]
    s += specs_erreurs(0, v, [
        (poly([(9, 'x^2'), (4, '')]), M1_OUBLI, 'double produit oublié'),
        (poly([(9, 'x^2'), (12, 'x'), (4, '')]), M1_SIGNE_DP, 'signe du double produit'),
        (poly([(-9, 'x^2'), (-12, 'x'), (4, '')]), M1_CARRE_NEG, 'carré négatif'),
    ], 'v0')
    # (−5x − 3)² = 25x² + 30x + 9
    v = {'k': -5, 's': -1, 'a': 3}
    s.append(spec('v0 : (−5x − 3)²', 0, v, 'correct', [poly([(25, 'x^2'), (30, 'x'), (9, '')])]))
    # v1 : (2x/3 − 1)² = 4/9 x² − 4/3 x + 1
    v = {'p': 2, 'q': 3, 's': -1, 'a': 1}
    s += [
        spec('v1 : (2x/3 − 1)²', 1, v, 'correct',
             [poly([(F(4, 9), 'x^2'), (F(-4, 3), 'x'), (1, '')])]),
        spec('v1 : ordre libre', 1, v, 'correct',
             [poly([(1, ''), (F(-4, 3), 'x'), (F(4, 9), 'x^2')])]),
        spec('v1 : coefficient écrit en fraction de x', 1, v, 'correct',
             ['\\frac{4x^2}{9}-\\frac{4x}{3}+1']),
        spec('v1 : non réduit', 1, v, 'bad_form',
             ['\\frac{4}{9}x^2-\\frac{2}{3}x-\\frac{2}{3}x+1'], violations=['form']),
    ]
    s += specs_erreurs(1, v, [
        (poly([(F(4, 3), 'x^2'), (F(-4, 3), 'x'), (1, '')]), M1_CARRE_FRAC, 'carré de la fraction'),
        (poly([(F(4, 9), 'x^2'), (1, '')]), M1_OUBLI, 'double produit oublié'),
        (poly([(F(4, 9), 'x^2'), (-4, 'x'), (1, '')]), M1_FRAC_DP, 'dénominateur oublié'),
    ], 'v1')
    v = {'p': 1, 'q': 2, 's': 1, 'a': 3}
    s.append(spec('v1 : (x/2 + 3)²', 1, v, 'correct',
                  [poly([(F(1, 4), 'x^2'), (3, 'x'), (9, '')])]))
    # v2 : (−3x − 2/5)(−3x + 2/5) = 9x² − 4/25
    v = {'k': -3, 'm': 2, 'q': 5}
    s += [
        spec('v2 : (−3x − 2/5)(−3x + 2/5)', 2, v, 'correct',
             [poly([(9, 'x^2'), (F(-4, 25), '')])]),
        spec('v2 : ordre libre', 2, v, 'correct', [poly([(F(-4, 25), ''), (9, 'x^2')])]),
    ]
    s += specs_erreurs(2, v, [
        (poly([(9, 'x^2'), (F(4, 25), '')]), M1_B2_PLUS, 'signe de b²'),
        (poly([(9, 'x^2'), (F(-2, 5), '')]), M1_B_PAS_CARRE, 'fraction non élevée'),
        (poly([(-3, 'x^2'), (F(-4, 25), '')]), M1_K_PAS_CARRE, 'coefficient non élevé'),
    ], 'v2')
    v = {'k': 4, 'm': 3, 'q': 4}
    s.append(spec('v2 : (4x − 3/4)(4x + 3/4)', 2, v, 'correct',
                  [poly([(16, 'x^2'), (F(-9, 16), '')])]))
    # v3 : (−3x + 2y)² = 9x² − 12xy + 4y²
    v = {'x': 'x|x', 'y': 'y|y', 'p': -3, 'r': 2}
    s += [
        spec('v3 : (−3x + 2y)²', 3, v, 'correct',
             [poly([(9, 'x^2'), (-12, 'xy'), (4, 'y^2')])]),
        spec('v3 : ordre libre', 3, v, 'correct', [poly([(4, 'y^2'), (-12, 'yx'), (9, 'x^2')])]),
        spec('v3 : non réduit', 3, v, 'bad_form', ['9x^2-6xy-6xy+4y^2'], violations=['form']),
    ]
    s += specs_erreurs(3, v, [
        (poly([(9, 'x^2'), (4, 'y^2')]), M1_OUBLI, 'double produit oublié'),
        (poly([(9, 'x^2'), (12, 'xy'), (4, 'y^2')]), M1_SIGNE_DP, 'signe du double produit'),
        (poly([(9, 'x^2'), (-6, 'xy'), (4, 'y^2')]), M1_DP2, 'facteur 2 oublié'),
    ], 'v3')
    v = {'x': 'm|m', 'y': 'n|n', 'p': 4, 'r': -5}
    s.append(spec('v3 : (4m − 5n)²', 3, v, 'correct',
                  [poly([(16, 'm^2'), (-40, 'mn'), (25, 'n^2')])]))
    return s


N1 = modele(
    'Développer avec une identité remarquable : coefficients négatifs ou fractions',
    'Carré d\'une somme ou d\'une différence, produit somme par différence, avec des coefficients '
    'négatifs, fractionnaires ou deux lettres : (−3x + 2)², (2x/3 − 1)², (−3x − 2/5)(−3x + 2/5), '
    '(−3x + 2y)² (pièges : double produit oublié ou de mauvais signe, carré d\'un nombre négatif, '
    'carré d\'une fraction)',
    LEVEL_N1, 90, [N1_V0, N1_V1, N1_V2, N1_V3], specs_n1())


# =============================================================================================
# N2 — 2-262 : développer et réduire une somme de produits et de carrés. Une case, forme réduite
# exigée. Coefficients de x de 1 à 5 (de −5 à 5 pour le facteur extérieur), constantes de −9 à 9.
# =============================================================================================

CONSIGNE_N2 = ('Développe et réduis. Écris le résultat sous forme réduite : une expression '
               'qu\'on peut encore réduire est refusée.')

M2_MOINS_CARRE = ('Le signe « − » devant le carré change le signe de TOUS les termes du carré '
                  'développé, pas seulement du premier.')
M2_SIGNE_DP2 = ('Le double produit du second carré a le signe du produit de ses deux termes, '
                'multiplié par le signe qui précède ce carré.')
M2_DP_OUBLI = ('Tu as oublié le double produit : le développement d\'un carré a trois termes, '
               'pas deux.')
M2_DP_ET_MOINS = ('Tu as laissé le double produit sans changer son signe : le signe « − » '
                  'devant le carré change le signe de chacun de ses termes.')
M2_MOINS_SECOND = ('Le signe « − » devant le second carré change le signe de tous ses termes, '
                   'pas seulement du premier.')
M2_MOINS_PRODUIT = ('Le signe « − » devant la parenthèse change le signe de TOUS les termes '
                    'du produit développé, y compris le dernier.')
M2_C_PAS_CARRE = ('Quand on élève $x$ multiplié par un nombre au carré, le nombre est aussi '
                  'élevé au carré : le coefficient de $x^2$ est le carré du coefficient de $x$.')
M2_CROISES = ('Il manque des termes en $x$ : chaque terme de la première parenthèse multiplie '
              'chaque terme de la seconde, cela fait quatre produits.')
M2_E_UN_TERME = ('Tu n\'as multiplié par le facteur extérieur que le premier terme : il '
                 'multiplie toute la parenthèse.')
M2_DG_OUBLI = ('Tu as oublié le produit des deux nombres : le dernier des quatre produits est '
               'le produit des deux constantes.')
M2_FRAC_PROD = ('Tu as oublié le produit de la fraction par le second terme de la seconde '
                'parenthèse : il y a bien quatre produits.')
M2_X_ENONCE = ('Tu as oublié le terme en $x$ de l\'énoncé : il s\'ajoute aux autres termes en '
               '$x$.')
M2_SIGNE_CONST = ('Le dernier produit est celui de deux nombres de signes contraires : il est '
                  'négatif.')

# --- v0 : c − (ax + b)² -------------------------------------------------------------------
N2_V0 = variation(
    CONSIGNE_N2 + '\n\n$${{c}}-({{eval:a*x+b}})^2$$\n\n$?$',
    [X, var('c', '1..9;±'), var('a', '2..5'), var('b', '1..9;±')],
    [case('{{eval:c-a^2*x^2-2*a*b*x-b^2}}', [
        erreur('{{eval:c-a^2*x^2+2*a*b*x+b^2}}', M2_MOINS_CARRE, 'Moins appliqué au seul premier terme'),
        erreur('{{eval:c-a^2*x^2-b^2}}', M2_DP_OUBLI, 'Double produit oublié'),
        erreur('{{eval:c-a^2*x^2+2*a*b*x-b^2}}', M2_DP_ET_MOINS,
               'Double produit gardé sans changer son signe'),
    ])],
    [
        'On développe le carré : $({{eval:a*x+b}})^2={{eval:a^2*x^2}}{{eval:2*a*b*x;+}}'
        '{{eval:b^2;+}}$.',
        'Le signe « − » devant le carré change le signe de chacun de ses termes :',
        '$${{c}}-\\left({{eval:a^2*x^2+2*a*b*x+b^2}}\\right)=' + couleur('{{solution}}') + '$$',
    ],
    'Développe d\'abord le carré $({{eval:a*x+b}})^2$ avec son double produit, puis retire le '
    'résultat de ${{c}}$ en changeant le signe de chacun de ses termes.',
    ['c!=b^2'],
)

# --- v1 : (ax + b)² ± (cx + d)² -----------------------------------------------------------
N2_V1 = variation(
    CONSIGNE_N2 + '\n\n$$({{eval:a*x+b}})^2{{if:s==1|+|-}}({{eval:c*x+d}})^2$$\n\n$?$',
    [X, var('s', '1|-1'), var('a', '1..5'), var('b', '1..9;±'), var('c', '1..5'),
     var('d', '1..9;±')],
    [case('{{eval:(a^2+s*c^2)*x^2+2*(a*b+s*c*d)*x+b^2+s*d^2}}', [
        erreur('{{eval:(a^2+s*c^2)*x^2+b^2+s*d^2}}', M2_DP_OUBLI, 'Double produit oublié'),
        erreur('{{eval:(a^2+s*c^2)*x^2+2*(a*b-s*c*d)*x+b^2+s*d^2}}', M2_SIGNE_DP2,
               'Signe du double produit du second carré'),
        erreur('{{eval:(a+s*c)*x^2+2*(a*b+s*c*d)*x+b^2+s*d^2}}', M2_C_PAS_CARRE,
               'Coefficient de x non élevé au carré'),
    ])],
    [
        'On développe chaque carré :',
        '$$({{eval:a*x+b}})^2={{eval:a^2*x^2}}{{eval:2*a*b*x;+}}{{eval:b^2;+}}$$',
        '$$({{eval:c*x+d}})^2={{eval:c^2*x^2}}{{eval:2*c*d*x;+}}{{eval:d^2;+}}$$',
        '{{if:s==1|On additionne les deux résultats et on réduit.|Le signe « − » devant le '
        'second carré change le signe de chacun de ses termes ; on réduit ensuite.}}',
        '$$({{eval:a*x+b}})^2{{if:s==1|+|-}}({{eval:c*x+d}})^2=' + couleur('{{solution}}') + '$$',
    ],
    'Développe chaque carré à part (avec son double produit), puis {{if:s==1|additionne|soustrais}} '
    'les deux résultats et regroupe les termes de même degré.',
    ['a^2+s*c^2!=0', 'a*b+s*c*d!=0', 'b^2+s*d^2!=0', 'a!=c'],
)

# --- v2 : (ax + b)² − (cx − d)(cx + d) ----------------------------------------------------
N2_V2 = variation(
    CONSIGNE_N2 + '\n\n$$({{eval:a*x+b}})^2-({{eval:c*x-d}})({{eval:c*x+d}})$$\n\n$?$',
    [X, var('a', '2..6'), var('b', '1..9;±'), var('c', '2..5'), var('d', '1..9')],
    [case('{{eval:(a^2-c^2)*x^2+2*a*b*x+b^2+d^2}}', [
        erreur('{{eval:(a^2-c^2)*x^2+2*a*b*x+b^2-d^2}}', M2_MOINS_PRODUIT,
               'Moins non distribué sur le dernier terme'),
        erreur('{{eval:(a^2-c^2)*x^2+b^2+d^2}}', M2_DP_OUBLI, 'Double produit oublié'),
        erreur('{{eval:(a^2-c)*x^2+2*a*b*x+b^2+d^2}}', M2_C_PAS_CARRE,
               'Coefficient de x non élevé au carré'),
    ])],
    [
        'Premier terme, carré d\'une somme : $({{eval:a*x+b}})^2={{eval:a^2*x^2}}'
        '{{eval:2*a*b*x;+}}{{eval:b^2;+}}$.',
        'Second terme, produit d\'une différence par une somme : $({{eval:c*x-d}})({{eval:c*x+d}})'
        '={{eval:c^2*x^2}}-{{eval:d^2}}$.',
        'Le signe « − » devant le produit change le signe de chacun de ses termes :',
        '$${{eval:a^2*x^2+2*a*b*x+b^2}}-\\left({{eval:c^2*x^2-d^2}}\\right)='
        + couleur('{{solution}}') + '$$',
    ],
    'Les deux parenthèses du second terme forment une identité remarquable ; développe chaque '
    'terme à part, puis soustrais en changeant le signe de chacun des termes du second.',
    ['a!=c', 'a*b!=0'],
)

# --- v3 : m(ax + b) + (cx + d)(fx + g) ----------------------------------------------------
N2_V3 = variation(
    CONSIGNE_N2 + '\n\n$${{m}}({{eval:a*x+b}})+({{eval:c*x+d}})({{eval:f*x+g}})$$\n\n$?$',
    [X, var('m', '2..6;±'), var('a', '1..5'), var('b', '1..9;±'), var('c', '1..4'),
     var('d', '1..9;±'), var('f', '1..4'), var('g', '1..9;±')],
    [case('{{eval:c*f*x^2+(m*a+c*g+d*f)*x+m*b+d*g}}', [
        erreur('{{eval:c*f*x^2+m*a*x+m*b+d*g}}', M2_CROISES, 'Produits croisés oubliés'),
        erreur('{{eval:c*f*x^2+(m*a+c*g+d*f)*x+b+d*g}}', M2_E_UN_TERME,
               'Facteur extérieur sur un seul terme'),
        erreur('{{eval:c*f*x^2+(m*a+c*g+d*f)*x+m*b}}', M2_DG_OUBLI, 'Produit des constantes oublié'),
    ])],
    [
        'Distributivité simple : ${{m}}({{eval:a*x+b}})={{eval:m*a*x+m*b}}$.',
        'Double distributivité : $({{eval:c*x+d}})({{eval:f*x+g}})={{eval:c*f*x^2}}'
        '{{eval:c*g*x;+}}{{eval:d*f*x;+}}{{eval:d*g;+}}={{eval:c*f*x^2+(c*g+d*f)*x+d*g}}$.',
        'On additionne et on réduit les termes de même degré :',
        '$${{eval:m*a*x+m*b}}+\\left({{eval:c*f*x^2+(c*g+d*f)*x+d*g}}\\right)='
        + couleur('{{solution}}') + '$$',
    ],
    'Développe chaque morceau séparément : ${{m}}$ multiplie toute la première parenthèse, et la '
    'seconde demande quatre produits.',
    ['m*a+c*g+d*f!=0', 'm*b+d*g!=0', 'c*g+d*f!=0', 'm*a+c*g+d*f!=1', 'm*a+c*g+d*f!=-1'],
)

# --- v4 : (x/q + a)(x − b) + ex, coefficients fractionnaires ------------------------------
N2_V4 = variation(
    CONSIGNE_N2 + ' Les coefficients sont des fractions irréductibles.\n\n'
    '$$\\left(\\dfrac{x}{ {{q}} }+{{a}}\\right)({{eval:x-b}}){{eval:m*x;+}}$$\n\n$?$',
    [X, var('q', '2..4'), var('a', '1..6'), var('b', '1..6'), var('m', '1..5;±')],
    [case('{{eval:1/q}}x^2{{eval:a+m-b/q;+}}x{{eval:-a*b;+}}', [
        erreur('{{eval:1/q}}x^2{{eval:a-b/q;+}}x{{eval:-a*b;+}}', M2_X_ENONCE,
               'Terme en x de l\'énoncé oublié'),
        erreur('{{eval:1/q}}x^2{{eval:a+m;+}}x{{eval:-a*b;+}}', M2_FRAC_PROD,
               'Terme avec la fraction mal multiplié'),
        erreur('{{eval:1/q}}x^2{{eval:a+m-b/q;+}}x{{eval:a*b;+}}', M2_SIGNE_CONST,
               'Signe du produit des constantes'),
    ])],
    [
        'Double distributivité : $\\left(\\dfrac{x}{ {{q}} }+{{a}}\\right)({{eval:x-b}})='
        '\\dfrac{x^2}{ {{q}} }-\\dfrac{ {{b}}x}{ {{q}} }+{{a}}x-{{eval:a*b}}$.',
        'On réduit les termes en $x$ (on ajoute aussi celui de l\'énoncé) :',
        '$$\\left(\\dfrac{x}{ {{q}} }+{{a}}\\right)({{eval:x-b}}){{eval:m*x;+}}='
        + couleur('{{solution}}') + '$$',
    ],
    'Développe le produit des deux parenthèses (quatre produits), puis regroupe tous les termes '
    'en $x$ avec celui de l\'énoncé, sur un même dénominateur.',
    ['q*(a+m)-b!=q', 'q*(a+m)-b!=-q', 'q*(a+m)-b!=0'],
)


def specs_n2():
    s = []
    # v0 : 5 − (2x + 3)² = −4x² − 12x − 4
    v = {'c': 5, 'a': 2, 'b': 3}
    s += [
        spec('v0 : 5 − (2x + 3)²', 0, v, 'correct', [poly([(-4, 'x^2'), (-12, 'x'), (-4, '')])]),
        spec('v0 : ordre libre', 0, v, 'correct', [poly([(-4, ''), (-12, 'x'), (-4, 'x^2')])]),
        spec('v0 : non réduit', 0, v, 'bad_form', ['5-4x^2-12x-9'], violations=['form']),
    ]
    s += specs_erreurs(0, v, [
        (poly([(-4, 'x^2'), (12, 'x'), (14, '')]), M2_MOINS_CARRE, 'moins au premier terme'),
        (poly([(-4, 'x^2'), (-4, '')]), M2_DP_OUBLI, 'double produit oublié'),
        (poly([(-4, 'x^2'), (12, 'x'), (-4, '')]), M2_DP_ET_MOINS, 'double produit non changé'),
    ], 'v0')
    # v1 : (2x − 3)² − (x + 4)² = 3x² − 20x − 7
    v = {'s': -1, 'a': 2, 'b': -3, 'c': 1, 'd': 4}
    s += [
        spec('v1 : (2x − 3)² − (x + 4)²', 1, v, 'correct',
             [poly([(3, 'x^2'), (-20, 'x'), (-7, '')])]),
        spec('v1 : ordre libre', 1, v, 'correct', [poly([(-7, ''), (3, 'x^2'), (-20, 'x')])]),
        spec('v1 : non réduit', 1, v, 'bad_form', ['4x^2-12x+9-x^2-8x-16'], violations=['form']),
    ]
    s += specs_erreurs(1, v, [
        (poly([(3, 'x^2'), (-4, 'x'), (-7, '')]), M2_SIGNE_DP2, 'signe du double produit du second carré'),
        (poly([(3, 'x^2'), (-7, '')]), M2_DP_OUBLI, 'double produit oublié'),
        (poly([(1, 'x^2'), (-20, 'x'), (-7, '')]), M2_C_PAS_CARRE, 'coefficient non carré'),
    ], 'v1')
    v = {'s': 1, 'a': 3, 'b': 1, 'c': 2, 'd': -5}
    s.append(spec('v1 : (3x + 1)² + (2x − 5)²', 1, v, 'correct',
                  [poly([(13, 'x^2'), (-14, 'x'), (26, '')])]))
    # v2 : (3x − 2)² − (2x − 5)(2x + 5) = 5x² − 12x + 29
    v = {'a': 3, 'b': -2, 'c': 2, 'd': 5}
    s += [
        spec('v2 : (3x − 2)² − (2x − 5)(2x + 5)', 2, v, 'correct',
             [poly([(5, 'x^2'), (-12, 'x'), (29, '')])]),
        spec('v2 : ordre libre', 2, v, 'correct', [poly([(29, ''), (5, 'x^2'), (-12, 'x')])]),
        spec('v2 : non réduit', 2, v, 'bad_form', ['9x^2-12x+4-4x^2+25'], violations=['form']),
    ]
    s += specs_erreurs(2, v, [
        (poly([(5, 'x^2'), (-12, 'x'), (-21, '')]), M2_MOINS_PRODUIT, 'moins non distribué'),
        (poly([(5, 'x^2'), (29, '')]), M2_DP_OUBLI, 'double produit oublié'),
        (poly([(7, 'x^2'), (-12, 'x'), (29, '')]), M2_C_PAS_CARRE, 'coefficient non carré'),
    ], 'v2')
    # v3 : 3(2x − 1) + (x + 4)(2x − 3) = 2x² + 11x − 15
    v = {'m': 3, 'a': 2, 'b': -1, 'c': 1, 'd': 4, 'f': 2, 'g': -3}
    s += [
        spec('v3 : 3(2x − 1) + (x + 4)(2x − 3)', 3, v, 'correct',
             [poly([(2, 'x^2'), (11, 'x'), (-15, '')])]),
        spec('v3 : ordre libre', 3, v, 'correct', [poly([(-15, ''), (11, 'x'), (2, 'x^2')])]),
        spec('v3 : non réduit', 3, v, 'bad_form', ['6x-3+2x^2+5x-12'], violations=['form']),
    ]
    s += specs_erreurs(3, v, [
        (poly([(2, 'x^2'), (6, 'x'), (-15, '')]), M2_CROISES, 'produits croisés oubliés'),
        (poly([(2, 'x^2'), (11, 'x'), (-13, '')]), M2_E_UN_TERME, 'facteur sur un seul terme'),
        (poly([(2, 'x^2'), (11, 'x'), (-3, '')]), M2_DG_OUBLI, 'produit des constantes oublié'),
    ], 'v3')
    # v4 : (x/3 + 2)(x − 4) − x = x²/3 + (2 − 4/3 − 1)x − 8 = x²/3 − x/3 − 8
    v = {'q': 3, 'a': 2, 'b': 4, 'm': -1}
    s += [
        spec('v4 : (x/3 + 2)(x − 4) − x', 4, v, 'correct',
             [poly([(F(1, 3), 'x^2'), (F(-1, 3), 'x'), (-8, '')])]),
        spec('v4 : ordre libre', 4, v, 'correct',
             [poly([(-8, ''), (F(-1, 3), 'x'), (F(1, 3), 'x^2')])]),
        spec('v4 : coefficients en fraction de x', 4, v, 'correct',
             ['\\frac{x^2}{3}-\\frac{x}{3}-8']),
        spec('v4 : non réduit', 4, v, 'bad_form',
             ['\\frac{1}{3}x^2-\\frac{4}{3}x+2x-x-8'], violations=['form']),
    ]
    s += specs_erreurs(4, v, [
        (poly([(F(1, 3), 'x^2'), (F(2, 3), 'x'), (-8, '')]), M2_X_ENONCE, 'terme de l\'énoncé oublié'),
        (poly([(F(1, 3), 'x^2'), (1, 'x'), (-8, '')]), M2_FRAC_PROD, 'produit avec la fraction oublié'),
        (poly([(F(1, 3), 'x^2'), (F(-1, 3), 'x'), (8, '')]), M2_SIGNE_CONST, 'signe du produit'),
    ], 'v4')
    return s


N2 = modele(
    'Développer et réduire une somme de produits et de carrés',
    'Développement réduit d\'une somme ou d\'une différence de carrés et de produits : '
    '5 − (2x + 3)², (2x − 3)² − (x + 4)², (3x − 2)² − (2x − 5)(2x + 5), 3(2x − 1) + (x + 4)(2x − 3), '
    '(x/3 + 2)(x − 4) − x (pièges : le moins ne change que le premier terme du carré, double '
    'produit oublié, produits croisés oubliés, facteur extérieur sur un seul terme)',
    LEVEL_N2, 120, [N2_V0, N2_V1, N2_V2, N2_V3, N2_V4], specs_n2())


# =============================================================================================
# N3 — 2-262 (« en particulier sur des expressions fractionnaires ») : écrire en un seul quotient.
# Une case. requiredForm motif `u/v` : l'expression est UNE division ; deux fractions côte à côte
# (somme, produit) sont refusées ; numérateur et dénominateur développés ou factorisés.
# =============================================================================================

MSG_QUOTIENT = ('Écris le résultat en un seul quotient : une seule barre de fraction, avec le '
                'numérateur en haut et le dénominateur en bas.')
FORME_QUOTIENT = {'pattern': 'u/v', 'acceptable': '-(u/v)', 'message': MSG_QUOTIENT}
CONSIGNE_N3 = ('Écris cette expression comme **un seul quotient** (une seule barre de fraction). '
               'Le numérateur et le dénominateur peuvent être développés ou factorisés ; deux '
               'fractions côte à côte sont refusées. Si le résultat est négatif, écris le signe − au '
               'numérateur, pas devant la barre de fraction.')

M3_X_OUBLIE = ('Tu n\'as pas mis le terme sans fraction sur le même dénominateur : $x$ multiplie '
               'aussi ce terme-là, pour que son dénominateur devienne celui de la fraction.')
M3_X_FRAC = ('Seul le terme sans fraction est transformé : la fraction garde son numérateur '
             'quand on la met sur le dénominateur commun.')
M3_DEN_X2 = ('Le dénominateur commun est celui de la fraction : il ne change pas, seul le terme '
             'sans fraction est transformé.')
M3_NUM_SEUL = ('Tu as additionné les numérateurs sans mettre les termes sur le même '
               'dénominateur : le terme sans fraction doit d\'abord être multiplié par le '
               'dénominateur.')
M3_A_UN_TERME = ('Le nombre multiplie toute l\'expression du dénominateur, pas seulement le '
                 'terme en $x$.')
M3_SIGNE_B = ('Regarde le signe de la fraction : il ne change pas quand on met au même '
              'dénominateur.')
M3_SOUSTRAIT = ('Tu as soustrait les numérateurs sans mettre les fractions sur le même '
                'dénominateur : chaque numérateur doit être multiplié par le dénominateur de '
                'l\'autre fraction.')
M3_B_SANS_X = ('Pour mettre la seconde fraction sur le dénominateur commun, son numérateur est '
               'multiplié par $x$ : tu as oublié ce facteur.')
M3_PLUS_AU_LIEU = ('Le signe « − » devant la seconde fraction doit rester : tu as ajouté au lieu '
                   'de soustraire.')
M3_ADD_DEN = ('On n\'additionne pas les dénominateurs : le dénominateur commun est leur produit.')
M3_NUM_NON_MULT = ('Tu as additionné les numérateurs sans les multiplier par le dénominateur de '
                   'l\'autre fraction.')
M3_SON_DEN = ('Chaque numérateur se multiplie par le dénominateur de l\'AUTRE fraction, pas par '
              'son propre dénominateur.')

N3_V0 = variation(
    CONSIGNE_N3 + ' ($x\\neq0$)\n\n$${{eval:b*x}}{{if:s==1|+|-}}\\dfrac{ {{a}} }{x}$$\n\n$?$',
    [X, var('b', '2..5;±'), var('s', '1|-1'), var('a', '1..9')],
    [case('\\frac{ {{eval:b*x^2+s*a}} }{x}', [
        erreur('\\frac{ {{eval:b*x+s*a}} }{x}', M3_X_OUBLIE, 'Terme sans fraction non multiplié'),
        erreur('\\frac{ {{eval:b*x^2+s*a*x}} }{x}', M3_X_FRAC, 'Fraction multipliée par x'),
        erreur('\\frac{ {{eval:b*x^2+s*a}} }{x^2}', M3_DEN_X2, 'Dénominateur multiplié par x'),
    ], requiredForm=FORME_QUOTIENT)],
    [
        'On met le terme sans fraction sur le dénominateur $x$ : ${{eval:b*x}}=\\dfrac{ '
        '{{eval:b*x}}\\times x}{x}=\\dfrac{ {{eval:b*x^2}} }{x}$.',
        'Les deux fractions ont le même dénominateur : on additionne les numérateurs.',
        '$${{eval:b*x}}{{if:s==1|+|-}}\\dfrac{ {{a}} }{x}=' + couleur('\\dfrac{ {{eval:b*x^2+s*a}} }{x}')
        + '$$',
    ],
    'Le terme sans fraction peut s\'écrire sur le dénominateur $x$ : multiplie son numérateur par '
    '$x$ en même temps que son dénominateur. Additionne ensuite les numérateurs.',
)

N3_V1 = variation(
    CONSIGNE_N3 + ' ($x\\neq{{eval:-d/c}}$)\n\n$${{a}}{{if:sb==1|+|-}}\\dfrac{ {{b}} }{ {{eval:c*x+d}} }$$'
    '\n\n$?$',
    [X, var('a', '2..9;±'), var('sb', '1|-1'), var('b', '1..9'), var('c', '1..4'),
     var('d', '1..9;±')],
    [case('\\frac{ {{eval:a*c*x+a*d+sb*b}} }{ {{eval:c*x+d}} }', [
        erreur('\\frac{ {{eval:a+sb*b}} }{ {{eval:c*x+d}} }', M3_NUM_SEUL,
               'Numérateurs additionnés tels quels'),
        erreur('\\frac{ {{eval:a*c*x+sb*b}} }{ {{eval:c*x+d}} }', M3_A_UN_TERME,
               'Nombre multiplié par un seul terme du dénominateur'),
        erreur('\\frac{ {{eval:a*c*x+a*d-sb*b}} }{ {{eval:c*x+d}} }', M3_SIGNE_B, 'Signe de la fraction'),
    ], requiredForm=FORME_QUOTIENT)],
    [
        'On met ${{a}}$ sur le dénominateur ${{eval:c*x+d}}$ : ${{a}}=\\dfrac{ {{a}}({{eval:c*x+d}}) }'
        '{ {{eval:c*x+d}} }=\\dfrac{ {{eval:a*c*x+a*d}} }{ {{eval:c*x+d}} }$.',
        'Les deux fractions ont le même dénominateur : on additionne les numérateurs.',
        '$${{a}}{{if:sb==1|+|-}}\\dfrac{ {{b}} }{ {{eval:c*x+d}} }='
        + couleur('\\dfrac{ {{eval:a*c*x+a*d+sb*b}} }{ {{eval:c*x+d}} }') + '$$',
    ],
    'Écris ${{a}}$ comme une fraction de dénominateur ${{eval:c*x+d}}$ : multiplie son numérateur '
    'par cette expression, entre parenthèses.',
    ['a*d+sb*b!=0'],
)

N3_V2 = variation(
    CONSIGNE_N3 + ' ($x\\neq0$ et $x\\neq{{eval:-d/c}}$)\n\n$$\\dfrac{ {{a}} }{x}-\\dfrac{ {{b}} }'
    '{ {{eval:c*x+d}} }$$\n\n$?$',
    [X, var('a', '2..9'), var('b', '2..9'), var('c', '1..4'), var('d', '1..9;±')],
    [case('\\frac{ {{eval:(a*c-b)*x+a*d}} }{x({{eval:c*x+d}})}', [
        erreur('\\frac{ {{eval:a-b}} }{x({{eval:c*x+d}})}', M3_SOUSTRAIT,
               'Numérateurs soustraits sans dénominateur commun'),
        erreur('\\frac{ {{eval:(a*c+b)*x+a*d}} }{x({{eval:c*x+d}})}', M3_PLUS_AU_LIEU,
               'Fraction ajoutée au lieu de soustraite'),
        erreur('\\frac{ {{eval:a*c*x+a*d-b}} }{x({{eval:c*x+d}})}', M3_B_SANS_X,
               'Numérateur de la seconde fraction non multiplié'),
    ], requiredForm=FORME_QUOTIENT)],
    [
        'Le dénominateur commun est $x({{eval:c*x+d}})$. On multiplie le numérateur de chaque '
        'fraction par le dénominateur de l\'autre :',
        '$$\\dfrac{ {{a}} }{x}-\\dfrac{ {{b}} }{ {{eval:c*x+d}} }=\\dfrac{ {{a}}({{eval:c*x+d}}) }'
        '{x({{eval:c*x+d}})}-\\dfrac{ {{b}}x}{x({{eval:c*x+d}})}$$',
        '$$=' + couleur('\\dfrac{ {{eval:(a*c-b)*x+a*d}} }{x({{eval:c*x+d}})}') + '$$',
    ],
    'Prends pour dénominateur commun le produit des deux dénominateurs ; multiplie chaque '
    'numérateur par le dénominateur de l\'autre fraction, puis soustrais.',
    ['a*c!=b', 'a!=b'],
)

N3_V3 = variation(
    CONSIGNE_N3 + ' ($x\\neq{{eval:-p}}$ et $x\\neq{{eval:-q}}$)\n\n$$\\dfrac{ {{a}} }{ {{eval:x+p}} }'
    '{{if:sb==1|+|-}}\\dfrac{ {{b}} }{ {{eval:x+q}} }$$\n\n$?$',
    [X, var('a', '2..9'), var('b', '2..9'), var('sb', '1|-1'), var('p', '1..6;±'),
     var('q', '1..6;±')],
    [case('\\frac{ {{eval:(a+sb*b)*x+a*q+sb*b*p}} }{({{eval:x+p}})({{eval:x+q}})}', [
        erreur('\\frac{ {{eval:a+sb*b}} }{ {{eval:2*x+p+q}} }', M3_ADD_DEN,
               'Numérateurs et dénominateurs additionnés'),
        erreur('\\frac{ {{eval:a+sb*b}} }{({{eval:x+p}})({{eval:x+q}})}', M3_NUM_NON_MULT,
               'Numérateurs non multipliés'),
        erreur('\\frac{ {{eval:a*(x+p)+sb*b*(x+q)}} }{({{eval:x+p}})({{eval:x+q}})}', M3_SON_DEN,
               'Numérateurs multipliés par leur propre dénominateur'),
    ], requiredForm=FORME_QUOTIENT)],
    [
        'Le dénominateur commun est $({{eval:x+p}})({{eval:x+q}})$. On multiplie le numérateur de '
        'chaque fraction par le dénominateur de l\'autre :',
        '$$\\dfrac{ {{a}} }{ {{eval:x+p}} }{{if:sb==1|+|-}}\\dfrac{ {{b}} }{ {{eval:x+q}} }='
        '\\dfrac{ {{a}}({{eval:x+q}}){{if:sb==1|+|-}}{{b}}({{eval:x+p}}) }'
        '{({{eval:x+p}})({{eval:x+q}})}$$',
        '$$=' + couleur('\\dfrac{ {{eval:(a+sb*b)*x+a*q+sb*b*p}} }{({{eval:x+p}})({{eval:x+q}})}')
        + '$$',
    ],
    'Prends pour dénominateur commun le produit des deux dénominateurs ; multiplie chaque '
    'numérateur par le dénominateur de l\'AUTRE fraction, puis {{if:sb==1|additionne|soustrais}}.',
    ['p!=q', 'a!=b', 'a*q+sb*b*p!=0'],
)


def specs_n3():
    s = []

    def forme(vi, v, d, juste, autres, deux_fractions):
        out = [spec(d + ' : un quotient', vi, v, 'correct', [juste])]
        for nom, rep in autres:
            out.append(spec(d + ' : ' + nom, vi, v, 'correct', [rep]))
        out.append(spec(d + ' : deux fractions côte à côte', vi, v, 'bad_form',
                        [deux_fractions], violations=['form']))
        return out

    # v0 : 3x + 2/x = (3x² + 2)/x
    v = {'b': 3, 's': 1, 'a': 2}
    s += forme(0, v, 'v0 : 3x + 2/x', '\\frac{3x^2+2}{x}',
               [('barre à la main', '(3x^2+2)/x')],
               '\\frac{3x^2}{x}+\\frac{2}{x}')
    v_neg = {'b': -3, 's': 1, 'a': 2}
    s += [
        spec('v0 : − devant la barre', 0, v_neg, 'unoptimal_form', ['-\\frac{3x^2-2}{x}'],
             violations=['form']),
        spec('v0 : − au numérateur', 0, v_neg, 'correct', ['\\frac{-3x^2+2}{x}']),
    ]
    s += specs_erreurs(0, v, [
        ('\\frac{3x+2}{x}', M3_X_OUBLIE, 'terme sans fraction non multiplié'),
        ('\\frac{3x^2+2x}{x}', M3_X_FRAC, 'fraction multipliée par x'),
        ('\\frac{3x^2+2}{x^2}', M3_DEN_X2, 'dénominateur multiplié par x'),
    ], 'v0')
    v = {'b': -4, 's': -1, 'a': 5}
    s.append(spec('v0 : −4x − 5/x', 0, v, 'correct', ['\\frac{-4x^2-5}{x}']))
    # v1 : 3 − 2/(x + 4) = (3x + 10)/(x + 4)
    v = {'a': 3, 'sb': -1, 'b': 2, 'c': 1, 'd': 4}
    s += forme(1, v, 'v1 : 3 − 2/(x + 4)', '\\frac{3x+10}{x+4}',
               [('numérateur factorisé', '\\frac{3(x+4)-2}{x+4}')],
               '\\frac{3(x+4)}{x+4}-\\frac{2}{x+4}')
    s += specs_erreurs(1, v, [
        ('\\frac{1}{x+4}', M3_NUM_SEUL, 'numérateurs additionnés tels quels'),
        ('\\frac{3x-2}{x+4}', M3_A_UN_TERME, 'nombre sur un seul terme'),
        ('\\frac{3x+14}{x+4}', M3_SIGNE_B, 'signe de la fraction'),
    ], 'v1')
    v = {'a': -2, 'sb': 1, 'b': 5, 'c': 3, 'd': -1}
    s.append(spec('v1 : −2 + 5/(3x − 1)', 1, v, 'correct', ['\\frac{-6x+7}{3x-1}']))
    # v2 : 2/x − 3/(x + 5)  : (2(x+5) − 3x) / (x(x+5)) = (−x + 10)/(x(x+5))
    v = {'a': 2, 'b': 3, 'c': 1, 'd': 5}
    s += forme(2, v, 'v2 : 2/x − 3/(x + 5)', '\\frac{-x+10}{x(x+5)}',
               [('dénominateur développé', '\\frac{-x+10}{x^2+5x}'),
                ('numérateur non réduit', '\\frac{2(x+5)-3x}{x(x+5)}')],
               '\\frac{2}{x}-\\frac{3}{x+5}')
    s += [
        spec('v2 : − devant la barre', 2, v, 'unoptimal_form', ['-\\frac{x-10}{x(x+5)}'],
             violations=['form']),
        spec('v2 : − au numérateur', 2, v, 'correct', ['\\frac{-x+10}{x(x+5)}']),
    ]
    s += specs_erreurs(2, v, [
        ('\\frac{-1}{x(x+5)}', M3_SOUSTRAIT, 'numérateurs soustraits'),
        ('\\frac{5x+10}{x(x+5)}', M3_PLUS_AU_LIEU, 'fraction ajoutée'),
        ('\\frac{2x+7}{x(x+5)}', M3_B_SANS_X, 'numérateur sans x'),
    ], 'v2')
    # v3 : 2/(x + 1) − 3/(x − 4) = (2(x−4) − 3(x+1)) / ... = (−x − 11)/((x+1)(x−4))
    v = {'a': 2, 'b': 3, 'sb': -1, 'p': 1, 'q': -4}
    s += forme(3, v, 'v3 : 2/(x + 1) − 3/(x − 4)', '\\frac{-x-11}{(x+1)(x-4)}',
               [('dénominateur développé', '\\frac{-x-11}{x^2-3x-4}'),
                ('numérateur factorisé', '\\frac{2(x-4)-3(x+1)}{(x+1)(x-4)}')],
               '\\frac{2}{x+1}-\\frac{3}{x-4}')
    s += specs_erreurs(3, v, [
        ('\\frac{-1}{2x-3}', M3_ADD_DEN, 'numérateurs et dénominateurs additionnés'),
        ('\\frac{-1}{(x+1)(x-4)}', M3_NUM_NON_MULT, 'numérateurs non multipliés'),
        ('\\frac{2(x+1)-3(x-4)}{(x+1)(x-4)}', M3_SON_DEN, 'propre dénominateur'),
    ], 'v3')
    v = {'a': 4, 'b': 1, 'sb': 1, 'p': -2, 'q': 3}
    s.append(spec('v3 : 4/(x − 2) + 1/(x + 3)', 3, v, 'correct',
                  ['\\frac{5x+10}{(x-2)(x+3)}']))
    return s


N3 = modele(
    'Écrire une expression en un seul quotient',
    'Réduire au même dénominateur et écrire un seul quotient : 3x + 2/x, 3 − 2/(x + 4), '
    '2/x − 3/(x + 5), 2/(x + 1) − 3/(x − 4) (pièges : terme sans fraction non multiplié, '
    'numérateurs ou dénominateurs additionnés, numérateur non multiplié par le dénominateur de '
    'l\'autre fraction, signe)',
    LEVEL_N3, 120, [N3_V0, N3_V1, N3_V2, N3_V3], specs_n3())


# =============================================================================================
# N4 — 2-262 : calculer une expression pour un x négatif, fractionnaire ou irrationnel.
# Une case. v0 entiers ; v1 à v3 `exactReduced` (entier, fraction irréductible, a + b√n).
# =============================================================================================

EXACT = 'exactReduced'

M4_CARRE_NEG = ('Le carré d\'un nombre négatif est positif : remplace $x$ par ${{v}}$, entre '
                'parenthèses, puis élève au carré.')
M4_SIGNE_BX = ('Regarde le signe de $b x$ : le coefficient de $x$ multiplie ${{v}}$, la règle des '
               'signes s\'applique.')
M4_COEF_CARRE = ('Dans le terme en $x^2$, seul $x$ est élevé au carré : le coefficient ne l\'est '
                 'pas.')
M4_FRAC_CARRE = ('Le carré d\'une fraction s\'obtient en élevant le numérateur ET le '
                 'dénominateur au carré.')
M4_SIGNE_FRAC = ('Regarde le signe du terme en $x$ : le coefficient multiplie la fraction, la '
                 'règle des signes s\'applique.')
M4_RAC_CARRE = ('Le carré de la racine carrée d\'un nombre est ce nombre lui-même, pas son '
                'carré.')
M4_RAC_SOMME = ('On ne peut pas additionner un nombre entier et un nombre avec une racine : ils '
                'restent deux termes.')
M4_BX_OUBLIE = 'Tu as oublié le terme en $x$ : il contient la racine, il reste dans le résultat.'
M4_DIFF_CARRES = ('Le carré d\'une différence n\'est pas la différence des carrés : il y a un '
                  'double produit.')
M4_DP_OUBLI = ('Tu as oublié le double produit : le carré d\'une différence a trois termes.')
M4_COEF_PAREN = ('Le coefficient devant la parenthèse n\'est pas élevé au carré : seule la '
                 'parenthèse l\'est.')

N4_V0 = variation(
    'Calcule la valeur de $A={{eval:a*x^2+b*x+c}}$ pour $x={{v}}$.\n\n$A=?$',
    [X, var('a', '2..4;±'), var('b', '1..9;±'), var('c', '1..9;±'), var('v', '-5..-2')],
    [case('{{eval:a*v^2+b*v+c}}', [
        erreur('{{eval:-a*v^2+b*v+c}}', M4_CARRE_NEG, 'Carré négatif'),
        erreur('{{eval:a*v^2-b*v+c}}', M4_SIGNE_BX, 'Signe du produit bx'),
        erreur('{{eval:a^2*v^2+b*v+c}}', M4_COEF_CARRE, 'Coefficient élevé au carré'),
    ])],
    [
        'On remplace $x$ par ${{v}}$, **entre parenthèses** :',
        '$$A={{a}}\\times({{v}})^2{{eval:b;+}}\\times({{v}}){{eval:c;+}}'
        '={{a}}\\times{{eval:v^2}}{{eval:b*v;+}}{{eval:c;+}}=' + couleur('{{eval:a*v^2+b*v+c}}')
        + '$$',
    ],
    'Remplace $x$ par ${{v}}$ en mettant ${{v}}$ entre parenthèses, puis calcule d\'abord le '
    'carré, ensuite les produits.',
    ['a*v^2+b*v+c!=0'],
)

N4_V1 = variation(
    'Calcule la valeur de $A={{eval:a*x^2+b*x+c}}$ pour $x={{eval:s*p/q}}$. Écris le résultat '
    'sous la forme d\'un entier ou d\'une fraction irréductible.\n\n$A=?$',
    [X, var('a', '2..4;±'), var('b', '1..6;±'), var('c', '1..9;±'), var('s', '1|-1'),
     var('p', '1..3'), var('q', '2..4')],
    [case('{{eval:a*(s*p/q)^2+b*(s*p/q)+c}}', [
        erreur('{{eval:a*p^2/q+b*(s*p/q)+c}}', M4_FRAC_CARRE, 'Carré de la fraction mal calculé'),
        erreur('{{eval:a*(s*p/q)^2-b*(s*p/q)+c}}', M4_SIGNE_FRAC, 'Signe du produit bx'),
        erreur('{{eval:a^2*(s*p/q)^2+b*(s*p/q)+c}}', M4_COEF_CARRE, 'Coefficient élevé au carré'),
    ], requiredForm=EXACT)],
    [
        'On remplace $x$ par ${{eval:s*p/q}}$, **entre parenthèses**, et on élève la fraction au '
        'carré : le numérateur et le dénominateur.',
        '$$A={{a}}\\times\\left({{eval:s*p/q}}\\right)^2{{eval:b;+}}\\times\\left({{eval:s*p/q}}'
        '\\right){{eval:c;+}}={{a}}\\times{{eval:p^2/q^2}}{{eval:b*s*p/q;+}}{{eval:c;+}}='
        + couleur('{{eval:a*(s*p/q)^2+b*(s*p/q)+c}}') + '$$',
    ],
    'Remplace $x$ par la fraction entre parenthèses ; le carré de la fraction a pour numérateur '
    'le carré du numérateur et pour dénominateur le carré du dénominateur.',
    ['gcd(p,q)==1', 'a*p^2+b*s*p*q+c*q^2!=0'],
)

N4_V2 = variation(
    'Calcule la valeur de $A={{eval:a*x^2+b*x+c}}$ pour $x=\\sqrt{ {{n}} }$. Donne le résultat '
    'exact, sous la forme $m+k\\sqrt{ {{n}} }$ (sans calcul à faire).\n\n$A=?$',
    [X, var('a', '2..4;±'), var('b', '2..5;±'), var('c', '1..9;±'), var('n', '2|3|5')],
    [case('{{eval:a*n+c}}{{eval:b;+}}\\sqrt{ {{n}} }', [
        erreur('{{eval:a*n^2+c}}{{eval:b;+}}\\sqrt{ {{n}} }', M4_RAC_CARRE,
               'Carré de la racine mal calculé'),
        erreur('{{eval:a*n}}{{eval:b+c;+}}\\sqrt{ {{n}} }', M4_RAC_SOMME,
               'Nombre et terme en racine additionnés'),
        erreur('{{eval:a*n+c}}', M4_BX_OUBLIE, 'Terme en racine oublié'),
    ], requiredForm=EXACT)],
    [
        'On remplace $x$ par $\\sqrt{ {{n}} }$ : $\\left(\\sqrt{ {{n}} }\\right)^2={{n}}$.',
        '$$A={{a}}\\times\\left(\\sqrt{ {{n}} }\\right)^2{{eval:b;+}}\\sqrt{ {{n}} }{{eval:c;+}}'
        '={{eval:a*n}}{{eval:b;+}}\\sqrt{ {{n}} }{{eval:c;+}}='
        + couleur('{{eval:a*n+c}}{{eval:b;+}}\\sqrt{ {{n}} }') + '$$',
    ],
    'Le carré de $\\sqrt{ {{n}} }$ est le nombre ${{n}}$ lui-même. Garde le terme avec la racine '
    'à part des nombres entiers.',
    ['a*n+c!=0'],
)

N4_V3 = variation(
    'Calcule la valeur de $A={{a}}(x-{{b}})^2{{eval:c;+}}$ pour $x={{eval:s*p/q}}$. Écris le '
    'résultat sous la forme d\'un entier ou d\'une fraction irréductible.\n\n$A=?$',
    [X, var('a', '2..4;±'), var('b', '1..4'), var('c', '1..9;±'), var('s', '1|-1'),
     var('p', '1..3'), var('q', '2..4')],
    [case('{{eval:a*(s*p/q-b)^2+c}}', [
        erreur('{{eval:a*((s*p/q)^2-b^2)+c}}', M4_DIFF_CARRES, 'Différence des carrés'),
        erreur('{{eval:a*((s*p/q)^2+b^2)+c}}', M4_DP_OUBLI, 'Double produit oublié'),
        erreur('{{eval:a^2*(s*p/q-b)^2+c}}', M4_COEF_PAREN, 'Coefficient élevé au carré'),
    ], requiredForm=EXACT)],
    [
        'On remplace $x$ par ${{eval:s*p/q}}$ : on calcule d\'abord la parenthèse, puis son carré.',
        '$$A={{a}}\\left({{eval:s*p/q}}-{{b}}\\right)^2{{eval:c;+}}={{a}}\\times\\left({{eval:s*p/q-b}}'
        '\\right)^2{{eval:c;+}}=' + couleur('{{eval:a*(s*p/q-b)^2+c}}') + '$$',
    ],
    'Calcule d\'abord la valeur de la parenthèse $x-{{b}}$ avec la fraction, puis élève-la au '
    'carré, et enfin multiplie par ${{a}}$.',
    ['gcd(p,q)==1', 'a*(s*p/q-b)^2+c!=0'],
)


def lat(c):
    """Nombre exact en LaTeX (entier ou fraction, avec signe)."""
    c = F(c)
    return ('-' if c < 0 else '') + nb(c)


def specs_n4():
    s = []

    def evalue(a, b, c, x):
        return a * x * x + b * x + c

    # v0 : 3x² − 4x + 5 pour x = −2
    v = {'a': 3, 'b': -4, 'c': 5, 'v': -2}
    a, b, c, x = 3, -4, 5, F(-2)
    s.append(spec('v0 : 3x² − 4x + 5 pour x = −2', 0, v, 'correct', [lat(evalue(a, b, c, x))]))
    s += specs_erreurs(0, v, [
        (lat(evalue(-a, b, c, x)), M4_CARRE_NEG, 'carré négatif'),
        (lat(evalue(a, -b, c, x)), M4_SIGNE_BX, 'signe de bx'),
        (lat(evalue(a * a, b, c, x)), M4_COEF_CARRE, 'coefficient au carré'),
    ], 'v0')
    v = {'a': -2, 'b': 3, 'c': -1, 'v': -5}
    s.append(spec('v0 : −2x² + 3x − 1 pour x = −5', 0, v, 'correct', [lat(evalue(-2, 3, -1, F(-5)))]))
    # v1 : 2x² − 3x + 1 pour x = −2/3 (a = 2 ≠ q : les trois erreurs ont trois valeurs)
    v = {'a': 2, 'b': -3, 'c': 1, 's': -1, 'p': 2, 'q': 3}
    a, b, c, x = 2, -3, 1, F(-2, 3)
    s.append(spec('v1 : 2x² − 3x + 1 pour x = −2/3', 1, v, 'correct', [lat(evalue(a, b, c, x))]))
    s += specs_erreurs(1, v, [
        (lat(a * F(4, 3) + b * x + c), M4_FRAC_CARRE, 'carré de la fraction'),
        (lat(evalue(a, -b, c, x)), M4_SIGNE_FRAC, 'signe de bx'),
        (lat(evalue(a * a, b, c, x)), M4_COEF_CARRE, 'coefficient au carré'),
    ], 'v1')
    v = {'a': 3, 'b': 2, 'c': -4, 's': 1, 'p': 1, 'q': 4}
    s += [
        spec('v1 : 3x² + 2x − 4 pour x = 1/4', 1, v, 'correct', [lat(evalue(3, 2, -4, F(1, 4)))]),
        spec('v1 : fraction non réduite refusée', 1, v, 'bad_form',
             ['-\\frac{%d}{%d}' % (-2 * evalue(3, 2, -4, F(1, 4)).numerator,
                                    2 * evalue(3, 2, -4, F(1, 4)).denominator)],
             violations=['form']),
    ]
    # v2 : x² − 3x + 4 pour x = √2 : 6 − 3√2
    v = {'a': 1, 'b': -3, 'c': 4, 'n': 2}
    s += [
        spec('v2 : x² − 3x + 4 pour x = √2', 2, v, 'correct', ['6-3\\sqrt{2}']),
        spec('v2 : ordre libre', 2, v, 'correct', ['-3\\sqrt{2}+6']),
        spec('v2 : calcul laissé', 2, v, 'bad_form', ['2+4-3\\sqrt{2}'], violations=['form']),
    ]
    s += specs_erreurs(2, v, [
        ('8-3\\sqrt{2}', M4_RAC_CARRE, 'carré de la racine'),
        ('2+\\sqrt{2}', M4_RAC_SOMME, 'nombre et racine additionnés'),
        ('6', M4_BX_OUBLIE, 'terme en racine oublié'),
    ], 'v2')
    v = {'a': -2, 'b': 4, 'c': 1, 'n': 3}
    s.append(spec('v2 : −2x² + 4x + 1 pour x = √3', 2, v, 'correct', ['-5+4\\sqrt{3}']))
    # v3 : 2(x − 1)² + 3 pour x = 1/2
    v = {'a': 2, 'b': 1, 'c': 3, 's': 1, 'p': 1, 'q': 2}
    a, b, c, x = 2, 1, 3, F(1, 2)
    s.append(spec('v3 : 2(x − 1)² + 3 pour x = 1/2', 3, v, 'correct', [lat(a * (x - b) ** 2 + c)]))
    s += specs_erreurs(3, v, [
        (lat(a * (x * x - b * b) + c), M4_DIFF_CARRES, 'différence des carrés'),
        (lat(a * (x * x + b * b) + c), M4_DP_OUBLI, 'double produit oublié'),
        (lat(a * a * (x - b) ** 2 + c), M4_COEF_PAREN, 'coefficient au carré'),
    ], 'v3')
    v = {'a': -3, 'b': 2, 'c': 1, 's': -1, 'p': 2, 'q': 3}
    x = F(-2, 3)
    s.append(spec('v3 : −3(x − 2)² + 1 pour x = −2/3', 3, v, 'correct', [lat(-3 * (x - 2) ** 2 + 1)]))
    return s


N4 = modele(
    'Calculer une expression pour une valeur donnée',
    'Calcul de ax² + bx + c ou a(x − b)² + c pour x négatif, fractionnaire ou racine carrée, '
    'résultat exact : 3x² − 4x + 5 pour x = −2, 2x² − 3x + 1 pour x = −1/2, x² − 3x + 4 pour '
    'x = √2, 2(x − 1)² + 3 pour x = 1/2 (pièges : carré d\'un nombre négatif, carré d\'une '
    'fraction, carré d\'une racine, différence des carrés)',
    LEVEL_N4, 90, [N4_V0, N4_V1, N4_V2, N4_V3], specs_n4())


if __name__ == '__main__':
    ecrire('n1-developper-identites-coefficients-negatifs-fractions', N1)
    ecrire('n2-developper-reduire-somme-carres-produits', N2)
    ecrire('n3-ecrire-en-un-seul-quotient', N3)
    ecrire('n4-calculer-expression-valeur-donnee', N4)
