"""Ajoute les variations validées à 6 modèles publiés exportés de prod dans
scripts/questions/idees-2de-calcul-litteral-publies/ (chantier idees-2de-calcul-litteral, partie A).

Phase 0 validée par David le 2026-11-29 (« je te suis ») : fiches F1, F3, F4, F5, F6, F7 de
docs/archive/wip/idees-2de-calcul-litteral/idees-2de-calcul-litteral-fiches.md. La partie B (autres modèles du même dossier) est dans
idees-2de-calcul-litteral-publies-b.py : ce script ne réécrit que ses 6 fichiers.
Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
seuls `variations` et `testSpecs` changent, jamais `shared` ni `options`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- La forme (réduite, factorisée, `{ … }`) est exigée par la contrainte `form` (strict par défaut,
  ADR 0013) ou le `requiredForm` du modèle : une écriture juste mais non finie a la MÊME valeur que
  la réponse, ce n'est pas une erreur prévue mais une spec `bad_form`.
- Une erreur qui n'a de sens que pour une partie des tirages est écrite
  `{{if:…|<erreur>|<bonne réponse>}}` : sur les autres tirages elle tombe sur la bonne réponse
  et elle est ignorée.
- Pas de variable `e` (Euler) ni `i` : coefficients a, b, c, d, m, n, p, q, r, s ; sélecteurs t, w, k.
- Lettre de l'inconnue dans un `{{eval:…}}` : variable `x|x` (une variation qui la redéfinit n'est
  pas gênée par les variables partagées du modèle : seules `variables` fusionnent, par nom).
- Ensembles de solutions et case « résolution » : nature sans erreurs prévues, erreurs typiques en
  specs `incorrect`.

Usage : python3 docs/wip/questions/idees-2de-calcul-litteral-publies-a.py scripts/questions/idees-2de-calcul-litteral-publies
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'
IMPOSSIBLE = '\x1fimpossible'  # valeur de la case quand l'élève appuie sur le bouton

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'d1648508': (2, 16), 'ec690625': (5, 12), '834c734f': (3, 10), 'bb3b8e76': (2, 7),
           'ac9579d6': (4, 12), '9ed8c72e': (3, 6)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations is None and status == 'bad_form':
        violations = ['form']
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def si(condition, alors, sinon):
    return '{{if:' + condition + '|' + alors + '|' + sinon + '}}'


def couleur(contenu, c=P0):
    return c + '{' + contenu + '}'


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
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


X = var('x', 'x|x')

# =============================================================================================
# d1648508 — 2-262, factoriser. F1 : (v2) facteur commun qui est une parenthèse ; (v3) ax² + bx,
# facteur numérique commun ; (v4) (ax + b)² − c² et (ax + b)² − (cx + d)² ; (v5) x² − a (√a) et
# x² − p²/q² ; (v6) x² ± 2ax + a², x² − a², x² + a² (bouton « pas factorisable »).
# Réponse : la contrainte `form` (factorisée, finie) du modèle ; aucun requiredForm ajouté.
# =============================================================================================

CONSIGNE_FACTO = 'Factorise l\'expression.'
ERR_F1_SIGNE_AUCUN = ('Quand le facteur commun est suivi de $-$, le signe s\'applique à TOUS les '
                      'termes du second facteur, pas seulement au premier.')
ERR_F1_SIGNE_PREMIER = ('Il y a un signe $-$ devant le second produit : il faut le retrancher '
                        'en entier, constante comprise.')
ERR_F1_UN = ('Quand on met $A$ en facteur dans $A^2$, il reste $A$ (et pas $1$) : '
             '$A^2 = A \\times A$.')

# (v2) k = 1 : le premier produit est (ax + b)². w = 0 : +, w = 1 : −.
# Second facteur : (u + s·m)x + (v + s·n), u/v = cx + d ou ax + b selon k.
F1_COMMUN = variation(
    CONSIGNE_FACTO + ' Écris chaque facteur sous sa forme la plus simple.\n\n'
    '$$' + si('k==1', '({{eval:a*x+(b)}})^2', '({{eval:a*x+(b)}})({{eval:c*x+(d)}})')
    + si('w==0', '+', '-') + '({{eval:a*x+(b)}})({{eval:m*x+(n)}})$$\n\n$?$',
    [X, var('k', '0..1'), var('w', '0..1'), var('s', 'eval:1-2*w'), var('a', '2..5'),
     var('b', '1..6;±'), var('c', '1..5;±'), var('d', '1..6;±'), var('m', '1..5;±'),
     var('n', '1..6;±'), var('u', 'eval:c*(1-k)+a*k'), var('v', 'eval:d*(1-k)+b*k'),
     var('g', 'eval:u+s*m'), var('h', 'eval:v+s*n')],
    [case('({{eval:a*x+(b)}})({{eval:g*x+(h)}})', [
        erreur(si('w==1', '({{eval:a*x+(b)}})({{eval:(u+m)*x+(v+n)}})',
                  '({{eval:a*x+(b)}})({{eval:g*x+(h)}})'), ERR_F1_SIGNE_AUCUN,
               'Signe − non appliqué au second facteur'),
        erreur(si('w==1', '({{eval:a*x+(b)}})({{eval:g*x+(v+n)}})',
                  '({{eval:a*x+(b)}})({{eval:g*x+(h)}})'), ERR_F1_SIGNE_PREMIER,
               'Signe − appliqué au seul terme en x'),
        erreur(si('k==1', '({{eval:a*x+(b)}})({{eval:s*m*x+(1+s*n)}})',
                  '({{eval:a*x+(b)}})({{eval:g*x+(h)}})'), ERR_F1_UN,
               'Il reste 1 à la place de (ax + b)'),
    ])],
    [
        'Les deux termes ont un facteur commun : la parenthèse $' + couleur('({{eval:a*x+(b)}})')
        + '$. On la met en facteur.',
        '$$\\begin{align} ' + si('k==1', '({{eval:a*x+(b)}})^2', '({{eval:a*x+(b)}})({{eval:c*x+(d)}})')
        + si('w==0', '+', '-') + '({{eval:a*x+(b)}})({{eval:m*x+(n)}}) &= '
        + couleur('({{eval:a*x+(b)}})') + '\\big(' + si('k==1', '({{eval:a*x+(b)}})', '({{eval:c*x+(d)}})')
        + si('w==0', '+', '-') + '({{eval:m*x+(n)}})\\big) \\\\ &= {{solution}} \\end{align}$$',
        'Dans le second facteur, on a réduit la somme : les termes en $x$ ensemble, les nombres '
        'ensemble.',
    ],
    'Repère la parenthèse qui apparaît dans les deux termes : c\'est le facteur commun. Ce qui '
    'reste de chaque terme, tu l\'écris dans une seconde parenthèse, puis tu la réduis.',
    ['g != 0', 'h != 0', 'g*b != h*a', 'gcd(abs(a),abs(b)) == 1', 'gcd(abs(g),abs(h)) == 1'],
)

# (v3) ax² + bx = g·x·(ax + b) avec g de 2 à 5 et gcd(a, b) = 1 : « le plus possible ».
ERR_F1_X_RESTE = ('Après avoir mis $x$ en facteur, le terme en $x$ devient un simple nombre : on '
                  'divise chaque terme par $x$.')
ERR_F1_G_RESTE = ('Quand on met ${{g}}$ en facteur, on divise chaque terme par ${{g}}$ : ce '
                  'nombre ne doit pas rester dans la parenthèse.')
ERR_F1_X_OUBLIE = ('Ton produit n\'a plus de terme en $x^2$ : il manque le facteur $x$, commun '
                   'aux deux termes.')
BON_AXBX = '{{eval:g*x}}({{eval:a*x+(b)}})'
F1_AXBX = variation(
    'Factorise le plus possible : le facteur commun comprend un nombre et la lettre.\n\n'
    '$${{eval:g*a*x^2+(g*b)*x}}$$\n\n$?$',
    [X, var('g', '2..5'), var('a', '1..4'), var('b', '1..6;±')],
    [case(BON_AXBX, [
        erreur('{{eval:g*x}}({{eval:a*x}}{{eval:b*x;+}})', ERR_F1_X_RESTE,
               'Terme en x non divisé par x'),
        erreur('{{eval:g*x}}({{eval:a*x+(g*b)}})', ERR_F1_G_RESTE,
               'Nombre commun resté dans la parenthèse'),
        erreur('{{eval:g*(a*x+(b))}}', ERR_F1_X_OUBLIE, 'Facteur x oublié'),
    ])],
    [
        'Les deux termes sont des multiples de ${{g}}$ et de $x$ : le facteur commun est '
        '$' + couleur('{{eval:g*x}}') + '$.',
        '$$\\begin{align} {{eval:g*a*x^2+(g*b)*x}} &= ' + couleur('{{eval:g*x}}') + '\\times'
        '({{eval:a*x+(b)}}) \\\\ &= {{solution}} \\end{align}$$',
        'Le second facteur n\'a plus de facteur commun : la factorisation est finie.',
    ],
    'Cherche le plus grand nombre qui divise les deux coefficients, et regarde la puissance de $x$ '
    'la plus petite dans les deux termes.',
    ['gcd(abs(a),abs(b)) == 1'],
)

# (v4) t = 0 : (ax + b)² − n² ; t = 1 : (ax + b)² − (cx + d)².
ERR_F1_DIST = ('Le signe $-$ devant $\\left( c x + d \\right)$ s\'applique aux deux termes de la parenthèse : '
               '$-\\left( c x + d \\right) = -c x - d$.')
ERR_F1_CARRE_DIFF = ('$A^2 - B^2$ se factorise en $\\left( A - B \\right) \\left( A + B \\right)$ : un produit '
                     'd\'une différence par une somme, pas un carré.')
ERR_F1_X_PERDU = ('Dans $\\left( c x + d \\right)^2$, le terme en $x$ compte aussi : $c x + d$ n\'est pas un '
                  'simple nombre.')
ERR_F1_B_PERDU = ('Le terme $b$ de $\\left( a x + b \\right)$ fait partie de $A$ : il faut le garder dans chaque '
                  'facteur.')
F1_CARRES = variation(
    CONSIGNE_FACTO + ' Écris chaque facteur sous sa forme la plus simple.\n\n'
    '$$({{eval:a*x+(b)}})^2-' + si('t==0', '{{n}}^2', '({{eval:c*x+(d)}})^2') + '$$\n\n$?$',
    [X, var('t', '0..1'), var('a', '2..5'), var('b', '1..8;±'), var('n', '2..9'),
     var('c', '1..5;±'), var('d', '1..8;±'), var('p', 'eval:t*c'), var('q', 'eval:(1-t)*n+t*d'),
     var('u1', 'eval:a-p'), var('u2', 'eval:a+p'), var('v1', 'eval:b-q'), var('v2', 'eval:b+q')],
    [case('({{eval:u1*x+(v1)}})({{eval:u2*x+(v2)}})', [
        erreur(si('t==1', '({{eval:u1*x+(b+q)}})({{eval:u2*x+(v2)}})',
                  '({{eval:u1*x+(v1)}})({{eval:u2*x+(v2)}})'), ERR_F1_DIST,
               'Signe − non distribué'),
        erreur('({{eval:u1*x+(v1)}})^2', ERR_F1_CARRE_DIFF, 'Carré de la différence'),
        erreur(si('t==1', '({{eval:a*x+(v1)}})({{eval:a*x+(v2)}})',
                  '({{eval:u1*x+(v1)}})({{eval:u2*x+(v2)}})'), ERR_F1_X_PERDU,
               'Terme en x de la seconde parenthèse oublié'),
        erreur(si('t==0', '({{eval:a*x-(n)}})({{eval:a*x+(n)}})',
                  '({{eval:u1*x+(v1)}})({{eval:u2*x+(v2)}})'), ERR_F1_B_PERDU,
               'Constante de la parenthèse oubliée'),
    ])],
    [
        'C\'est une différence de deux carrés, $A^2 - B^2 = (A - B)(A + B)$, avec $A = '
        + couleur('{{eval:a*x+(b)}}') + '$ et $B = '
        + couleur(si('t==0', '{{n}}', '{{eval:c*x+(d)}}'), P1) + '$.',
        '$$\\begin{align} ({{eval:a*x+(b)}})^2-' + si('t==0', '{{n}}^2', '({{eval:c*x+(d)}})^2')
        + ' &= ({{eval:a*x+(b)}}-' + si('t==0', '{{n}}', '({{eval:c*x+(d)}})')
        + ')({{eval:a*x+(b)}}+' + si('t==0', '{{n}}', '({{eval:c*x+(d)}})')
        + ') \\\\ &= {{solution}} \\end{align}$$',
        'On a ôté les parenthèses intérieures (en changeant les signes après le $-$) puis réduit '
        'chaque facteur.',
    ],
    'Reconnais une différence de deux carrés $A^2 - B^2$ : repère $A$ et $B$, écris $(A - B)(A + B)$ '
    'puis réduis chaque parenthèse.',
    ['u1 != 0', 'u2 != 0', 'v1 != 0', 'v2 != 0', 'gcd(abs(u1),abs(v1)) == 1',
     'gcd(abs(u2),abs(v2)) == 1'],
)

# (v5) t = 0 : x² − a avec a non carré (racine) ; t = 1 : x² − p²/q² (fractions).
ERR_F1_RACINE = ('Le nombre ${{a}}$ est le carré de $\\sqrt{ {{a}} }$ : ce sont $\\sqrt{ {{a}} }$ '
                 'et $-\\sqrt{ {{a}} }$ qui apparaissent dans les facteurs, pas ${{a}}$.')
ERR_F1_FRAC = ('La fraction $\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }$ est le carré de '
               '$\\dfrac{ {{p}} }{ {{q}} }$ : c\'est $\\dfrac{ {{p}} }{ {{q}} }$ qui apparaît dans '
               'les facteurs.')
ERR_F1_FRAC_NUM = ('Pour retrouver le nombre dont on a pris le carré, on prend la racine du '
                   'numérateur ET celle du dénominateur.')
ERR_F1_CARRE_RAC = ('$x^2 - a^2$ se factorise en $\\left( x - a \\right) \\left( x + a \\right)$ : un produit '
                    'd\'une différence par une somme, pas un carré.')
RAC = '\\sqrt{ {{a}} }'
FRC = '{{eval:p/q}}'
F1_RACINE = variation(
    CONSIGNE_FACTO + ' Les nombres écrits dans les facteurs sont exacts (racine carrée ou fraction '
    'irréductible).\n\n$$x^2-' + si('t==0', '{{a}}', '\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }')
    + '$$\n\n$?$',
    [var('t', '0..1'), var('a', '2|3|5|6|7|10|11|13|14|15'), var('p', '1..9'), var('q', '2..9')],
    [case(si('t==0', '(x-' + RAC + ')(x+' + RAC + ')', '(x-' + FRC + ')(x+' + FRC + ')'), [
        erreur(si('t==0', '(x-{{a}})(x+{{a}})', '(x-{{eval:p^2/q^2}})(x+{{eval:p^2/q^2}})'),
               si('t==0', ERR_F1_RACINE, ERR_F1_FRAC), 'Le carré au lieu de sa racine'),
        erreur(si('t==0', '(x-' + RAC + ')^2', '(x-' + FRC + ')^2'), ERR_F1_CARRE_RAC,
               'Carré de la différence'),
        erreur(si('t==1', '(x-{{eval:p/q^2}})(x+{{eval:p/q^2}})',
                  '(x-' + RAC + ')(x+' + RAC + ')'), ERR_F1_FRAC_NUM,
               'Racine du numérateur seul'),
    ])],
    [
        'On écrit le nombre comme un carré : ' + si(
            't==0', '${{a}} = ' + couleur('(\\sqrt{ {{a}} })^2') + '$.',
            '$\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} } = ' + couleur('\\left(\\dfrac{ {{p}} }{ {{q}} '
                                                                    '}\\right)^2') + '$.'),
        '$$\\begin{align} x^2-' + si('t==0', '{{a}}', '\\dfrac{ {{eval:p^2}} }{ {{eval:q^2}} }')
        + ' &= x^2-' + si('t==0', '(\\sqrt{ {{a}} })^2', '\\left(\\dfrac{ {{p}} }{ {{q}} }\\right)^2')
        + ' \\\\ &= {{solution}} \\end{align}$$',
        'On a utilisé $A^2 - B^2 = (A - B)(A + B)$ avec $A = x$.',
    ],
    'Écris d\'abord le nombre qui est soustrait comme le carré d\'un nombre, puis pense à '
    '$A^2 - B^2$.',
    ['gcd(p,q) == 1'],
)

# (v6) t = 0 : x² ± 2ax + a² ; t = 1 : x² − a² ; t = 2 : x² + a² (« pas factorisable »).
# z = 1 si t = 0 ; k = −1 si t = 1 (constante −a²).
ERR_F1_SIGNE_DP = ('Dans la parenthèse, le signe est celui du double produit $2 a x$ : '
                   '$\\left( x + a \\right)^2$ donne $+2 a x$, $\\left( x - a \\right)^2$ donne '
                   '$-2 a x$.')
ERR_F1_PAS_CARRE = ('$\\left( x - a \\right) \\left( x + a \\right)$ donne $x^2 - a^2$ : ce '
                    'n\'est pas un carré parfait, il y a un terme en $x$ dans $x^2 + 2 a x + a^2$.')
ERR_F1_CARRE_DIFF2 = ('$\\left( x - a \\right)^2$ contient un double produit $-2 a x$ : ici il '
                      'n\'y a pas de terme en $x$, c\'est une différence de deux carrés.')
ERR_F1_SOMME_CARRES = ('$\\left( x + a \\right)^2 = x^2 + 2 a x + a^2$ : il y a un double produit '
                       'qui manque ici. Une somme de deux carrés ne se factorise pas.')
ERR_F1_SOMME_CARRES2 = ('$\\left( x - a \\right) \\left( x + a \\right) = x^2 - a^2$ : le signe '
                        'devant $a^2$ n\'est pas le même. Une somme de deux carrés ne se '
                        'factorise pas.')
BON_F1_TYPE = si('t==0', '(x{{eval:s*a;+}})^2',
                 si('t==1', '(x-{{a}})(x+{{a}})', 'impossible'))
F1_TYPES = variation(
    'Factorise, si c\'est possible, l\'expression. Si elle n\'est pas factorisable, appuie sur le '
    'bouton « pas factorisable ».\n\n$${{eval:x^2+(z*2*s*a)*x+(kc)*a^2}}$$\n\n$?$',
    [X, var('t', '0..2'), var('w', '0..1'), var('s', 'eval:1-2*w'), var('a', '1..9'),
     var('z', 'eval:(1-t)*(2-t)/2'), var('kc', 'eval:1-2*t*(2-t)')],
    [case(BON_F1_TYPE, [
        erreur(si('t==0', '(x{{eval:-s*a;+}})^2', si('t==1', '(x-{{a}})^2', '(x+{{a}})^2')),
               si('t==0', ERR_F1_SIGNE_DP, si('t==1', ERR_F1_CARRE_DIFF2, ERR_F1_SOMME_CARRES)),
               'Carré au lieu de la bonne identité'),
        erreur(si('t==1', BON_F1_TYPE, '(x-{{a}})(x+{{a}})'),
               si('t==0', ERR_F1_PAS_CARRE, ERR_F1_SOMME_CARRES2),
               'Produit somme-différence au lieu de la bonne identité'),
    ], {'impossibleLabel': 'pas factorisable'})],
    [
        si('t==0', 'C\'est le développement d\'un carré : $A^2 + 2AB + B^2 = (A + B)^2$ (ou '
           '$A^2 - 2AB + B^2 = (A - B)^2$), avec $A = x$ et $B = {{a}}$ ; le signe de la '
           'parenthèse est celui du terme en $x$.',
           si('t==1', 'C\'est une différence de deux carrés : $x^2 - {{eval:a^2}} = x^2 - {{a}}^2 '
              '= (x - {{a}})(x + {{a}})$.',
              'C\'est une **somme** de deux carrés, $x^2 + {{a}}^2$ : il n\'y a pas de terme en $x$ '
              'pour faire un carré, et le signe $+$ interdit la différence de deux carrés.')),
        si('t==2', '$x^2 + {{eval:a^2}}$ n\'est pas factorisable (dans les réels) : on appuie sur '
           'le bouton « pas factorisable ».',
           'La réponse est $' + couleur('{{solution}}') + '$.'),
    ],
    'Regarde les trois formes : $A^2 + 2AB + B^2$, $A^2 - 2AB + B^2$, $A^2 - B^2$. Si aucune ne '
    'convient, l\'expression peut ne pas être factorisable.',
)

V_COM1 = {'x': 'x|x', 'k': 0, 'w': 0, 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}
V_COM2 = {'x': 'x|x', 'k': 0, 'w': 1, 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}
V_COM3 = {'x': 'x|x', 'k': 1, 'w': 0, 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 1, 'n': 5}
V_COM4 = {'x': 'x|x', 'k': 1, 'w': 1, 'a': 3, 'b': -2, 'c': 1, 'd': -2, 'm': 2, 'n': 1}
V_AXBX = {'x': 'x|x', 'g': 3, 'a': 2, 'b': 3}
V_AXBX2 = {'x': 'x|x', 'g': 4, 'a': 1, 'b': -5}
V_CAR1 = {'x': 'x|x', 't': 0, 'a': 3, 'b': -2, 'n': 5, 'c': 1, 'd': 1}
V_CAR2 = {'x': 'x|x', 't': 1, 'a': 3, 'b': -2, 'n': 5, 'c': 2, 'd': 1}
V_RAC1 = {'t': 0, 'a': 7, 'p': 3, 'q': 2}
V_RAC2 = {'t': 1, 'a': 7, 'p': 3, 'q': 4}
V_TYP0 = {'x': 'x|x', 't': 0, 'w': 0, 'a': 5}
V_TYP0B = {'x': 'x|x', 't': 0, 'w': 1, 'a': 4}
V_TYP1 = {'x': 'x|x', 't': 1, 'w': 0, 'a': 6}
V_TYP2 = {'x': 'x|x', 't': 2, 'w': 0, 'a': 3}

SPECS_D16 = [
    # F1 facteur commun : (2x+3)(x−2) + (2x+3)(3x+4) = (2x+3)(4x+2)
    spec('F1 commun : (2x+3)(x−2) + (2x+3)(3x+4) = (2x+3)(4x+2)', 0, V_COM1, 'correct',
         ['(2x+3)(4x+2)']),
    spec('F1 commun : facteurs dans l\'autre ordre', 0, V_COM1, 'correct', ['(4x+2)(2x+3)']),
    spec('F1 commun : second facteur non réduit', 0, V_COM1, 'bad_form', ['(2x+3)(x-2+3x+4)']),
    spec('F1 commun : développé recopié', 0, V_COM1, 'bad_form', ['8x^2+16x+6']),
    spec('F1 commun : facteur numérique sorti (tirage écarté par les conditions)', 0, V_COM1,
         'bad_form', ['2(2x+3)(2x+1)']),
    spec('F1 commun : (2x+3)(x−2) − (2x+3)(3x+4) = (2x+3)(−2x−6)', 0, V_COM2, 'correct',
         ['(2x+3)(-2x-6)']),
    spec('F1 commun : − non appliqué au second facteur', 0, V_COM2, 'incorrect', ['(2x+3)(4x+2)'],
         ERR_F1_SIGNE_AUCUN),
    spec('F1 commun : − appliqué au seul terme en x', 0, V_COM2, 'incorrect', ['(2x+3)(-2x+2)'],
         ERR_F1_SIGNE_PREMIER),
    spec('F1 commun : (2x+3)² + (2x+3)(x+5) = (2x+3)(3x+8)', 0, V_COM3, 'correct',
         ['(2x+3)(3x+8)']),
    spec('F1 commun : il reste 1 au lieu de (2x+3)', 0, V_COM3, 'incorrect', ['(2x+3)(x+6)'],
         ERR_F1_UN),
    spec('F1 commun : (3x−2)² − (3x−2)(2x+1) = (3x−2)(x−3)', 0, V_COM4, 'correct',
         ['(3x-2)(x-3)']),
    spec('F1 commun : − non appliqué (carré)', 0, V_COM4, 'incorrect', ['(3x-2)(5x-1)'],
         ERR_F1_SIGNE_AUCUN),
    # F1 ax² + bx : 6x² + 9x = 3x(2x+3)
    spec('F1 ax²+bx : 6x² + 9x = 3x(2x+3)', 1, V_AXBX, 'correct', ['3x(2x+3)']),
    spec('F1 ax²+bx : x(6x+9) non fini', 1, V_AXBX, 'bad_form', ['x(6x+9)']),
    spec('F1 ax²+bx : 3(2x²+3x) non fini', 1, V_AXBX, 'bad_form', ['3(2x^2+3x)']),
    spec('F1 ax²+bx : terme en x non divisé par x', 1, V_AXBX, 'incorrect', ['3x(2x+3x)'],
         ERR_F1_X_RESTE),
    spec('F1 ax²+bx : 3 resté dans la parenthèse', 1, V_AXBX, 'incorrect', ['3x(2x+9)'],
         'Quand on met $3$ en facteur, on divise chaque terme par $3$ : ce nombre ne doit pas '
         'rester dans la parenthèse.'),
    spec('F1 ax²+bx : facteur x oublié', 1, V_AXBX, 'incorrect', ['3(2x+3)'], ERR_F1_X_OUBLIE),
    spec('F1 ax²+bx : 4x² − 20x = 4x(x − 5)', 1, V_AXBX2, 'correct', ['4x(x-5)']),
    # F1 (ax+b)² − c²
    spec('F1 carrés : (3x−2)² − 5² = (3x−7)(3x+3)', 2, V_CAR1, 'correct', ['(3x-7)(3x+3)']),
    spec('F1 carrés : autre ordre', 2, V_CAR1, 'correct', ['(3x+3)(3x-7)']),
    spec('F1 carrés : (3x−2−5)(3x−2+5) non réduit', 2, V_CAR1, 'bad_form',
         ['(3x-2-5)(3x-2+5)']),
    spec('F1 carrés : facteur numérique sorti (tirage écarté par les conditions)', 2,
         {'x': 'x|x', 't': 0, 'a': 2, 'b': 1, 'n': 5, 'c': 1, 'd': 1}, 'bad_form',
         ['4(x-2)(x+3)']),
    spec('F1 carrés : carré de la différence', 2, V_CAR1, 'incorrect', ['(3x-7)^2'],
         ERR_F1_CARRE_DIFF),
    spec('F1 carrés : constante b oubliée', 2, V_CAR1, 'incorrect', ['(3x-5)(3x+5)'],
         ERR_F1_B_PERDU),
    spec('F1 carrés : (3x−2)² − (2x+1)² = (x−3)(5x−1)', 2, V_CAR2, 'correct', ['(x-3)(5x-1)']),
    spec('F1 carrés : signe − non distribué', 2, V_CAR2, 'incorrect', ['(x-1)(5x-1)'],
         ERR_F1_DIST),
    spec('F1 carrés : terme en x de (2x+1) oublié', 2, V_CAR2, 'incorrect', ['(3x-3)(3x-1)'],
         ERR_F1_X_PERDU),
    # F1 racines et fractions
    spec('F1 racine : x² − 7 = (x − √7)(x + √7)', 3, V_RAC1, 'correct',
         ['(x-\\sqrt{7})(x+\\sqrt{7})']),
    spec('F1 racine : autre ordre', 3, V_RAC1, 'correct', ['(x+\\sqrt{7})(x-\\sqrt{7})']),
    spec('F1 racine : (x − 7)(x + 7)', 3, V_RAC1, 'incorrect', ['(x-7)(x+7)'],
         'Le nombre $7$ est le carré de $\\sqrt{7}$ : ce sont $\\sqrt{7}$ et $-\\sqrt{7}$ qui '
         'apparaissent dans les facteurs, pas $7$.'),
    spec('F1 racine : carré de la différence', 3, V_RAC1, 'incorrect', ['(x-\\sqrt{7})^2'],
         ERR_F1_CARRE_RAC),
    spec('F1 fractions : x² − 9/16 = (x − 3/4)(x + 3/4)', 3, V_RAC2, 'correct',
         ['(x-\\frac{3}{4})(x+\\frac{3}{4})']),
    spec('F1 fractions : fraction non réduite', 3, V_RAC2, 'unoptimal_form',
         ['(x-\\frac{6}{8})(x+\\frac{6}{8})'],
         violations=['reducedFractions']),
    spec('F1 fractions : le carré au lieu de sa racine', 3, V_RAC2, 'incorrect',
         ['(x-\\frac{9}{16})(x+\\frac{9}{16})'],
         'La fraction $\\dfrac{9}{16}$ est le carré de $\\dfrac{3}{4}$ : c\'est $\\dfrac{3}{4}$ qui '
         'apparaît dans les facteurs.'),
    spec('F1 fractions : racine du numérateur seul', 3, V_RAC2, 'incorrect',
         ['(x-\\frac{3}{16})(x+\\frac{3}{16})'], ERR_F1_FRAC_NUM),
    # F1 trois formes
    spec('F1 types : x² + 10x + 25 = (x + 5)²', 4, V_TYP0, 'correct', ['(x+5)^2']),
    spec('F1 types : x² − 8x + 16 = (x − 4)²', 4, V_TYP0B, 'correct', ['(x-4)^2']),
    spec('F1 types : produit de deux facteurs égaux', 4, V_TYP0, 'bad_form', ['(x+5)(x+5)']),
    spec('F1 types : signe du double produit', 4, V_TYP0B, 'incorrect', ['(x+4)^2'],
         ERR_F1_SIGNE_DP),
    spec('F1 types : produit somme-différence pour un carré', 4, V_TYP0, 'incorrect',
         ['(x-5)(x+5)'], ERR_F1_PAS_CARRE),
    spec('F1 types : x² − 36 = (x − 6)(x + 6)', 4, V_TYP1, 'correct', ['(x-6)(x+6)']),
    spec('F1 types : carré au lieu de somme-différence', 4, V_TYP1, 'incorrect', ['(x-6)^2'],
         ERR_F1_CARRE_DIFF2),
    spec('F1 types : x² + 9, bouton « pas factorisable »', 4, V_TYP2, 'correct', [IMPOSSIBLE]),
    spec('F1 types : x² + 9 factorisé en carré', 4, V_TYP2, 'incorrect', ['(x+3)^2'],
         ERR_F1_SOMME_CARRES),
    spec('F1 types : x² + 9 factorisé en somme-différence', 4, V_TYP2, 'incorrect',
         ['(x-3)(x+3)'], ERR_F1_SOMME_CARRES2),
    spec('F1 types : bouton cliqué sur un carré parfait', 4, V_TYP0, 'incorrect', [IMPOSSIBLE]),
    spec('F1 types : bouton cliqué sur x² − 36', 4, V_TYP1, 'incorrect', [IMPOSSIBLE]),
]

ajouter('d1648508', [F1_COMMUN, F1_AXBX, F1_CARRES, F1_RACINE, F1_TYPES], SPECS_D16)


# =============================================================================================
# ec690625 — 2-273, isoler une grandeur. F3 : (v5) trapèze A = (B + b)h/2 (h ou B) ; (v6)
# périmètre du rectangle P = 2(a + b) (côtés a et b, au lieu de ℓ : une lettre ℓ se lit mal) ;
# (v7) taux d'évolution t = (V₁ − V₀)/V₀ ; (v8) littéral pur a = b − cd ou a = (b + c)/d.
# Réponse jugée par équivalence (modèle) : toute écriture juste passe, les erreurs sont des valeurs.
# =============================================================================================

ERR_F3_PAREN = ('Quand on divise par $B + b$, la somme est un seul diviseur : elle reste '
                'entière dans le dénominateur.')
ERR_F3_DEUX = ('Le facteur $2$ du dénominateur de la formule passe de l\'autre côté : on '
               'multiplie par $2$ avant de diviser.')
ERR_F3_INVERSE = ('Tu as inversé le quotient : $h$ est multiplié par $B + b$ dans la formule, '
                  'donc on divise par $B + b$ (et non l\'inverse).')
ERR_F3_SIGNE_B = ('Pour passer $b$ de l\'autre côté, on le retranche aux deux membres (on ne '
                  'l\'ajoute pas).')
ERR_F3_B_DEUX = ('Il y a un $2$ dans la formule : c\'est $2 A$, et non $A$, qui est divisé par $h$.')
ERR_F3_B_DIV = ('On ne divise que $2 A$ par $h$ : le terme $b$ se retranche ensuite, sans être '
                'divisé.')

# w = 0 : exprimer h ; w = 1 : exprimer B.
BON_F3_TRAP = si('w==0', '\\frac{2A}{B+b}', '\\frac{2A}{h}-b')
F3_TRAPEZE = variation(
    'L\'aire d\'un trapèze de grande base $B$, de petite base $b$ et de hauteur $h$ est '
    '$A=\\dfrac{(B+b)\\times h}{2}$. Exprime ' + si('w==0', '$h$', '$B$') + ' en fonction des autres '
    'grandeurs (toutes non nulles).\n\n' + si('w==0', '$h', '$B') + '=?$',
    [var('w', '0..1')],
    [case(BON_F3_TRAP, [
        erreur(si('w==0', '\\frac{2A}{B}+b', '\\frac{2A}{h}+b'),
               si('w==0', ERR_F3_PAREN, ERR_F3_SIGNE_B), 'Parenthèses oubliées ou signe perdu'),
        erreur(si('w==0', '\\frac{A}{B+b}', '\\frac{A}{h}-b'),
               si('w==0', ERR_F3_DEUX, ERR_F3_B_DEUX), 'Facteur 2 oublié'),
        erreur(si('w==0', '\\frac{B+b}{2A}', '\\frac{2A-b}{h}'),
               si('w==0', ERR_F3_INVERSE, ERR_F3_B_DIV), 'Quotient inversé ou terme mal divisé'),
    ], {'requiredForm': {'pattern': 'u'}})],
    [
        'On part de $A=\\dfrac{(B+b)\\times h}{2}$ et on isole ' + si('w==0', '$h', '$B')
        + '$ en défaisant les opérations dans l\'ordre inverse.',
        si('w==0',
           'On multiplie par $2$ : $2A=(B+b)h$. On divise par la somme $B+b$ (non nulle) : '
           '$' + couleur('h=\\dfrac{2A}{B+b}') + '$.',
           'On multiplie par $2$ : $2A=(B+b)h$. On divise par $h$ : $B+b=\\dfrac{2A}{h}$. On '
           'retranche $b$ : $' + couleur('B=\\dfrac{2A}{h}-b') + '$.'),
    ],
    'Défais les opérations de la formule dans l\'ordre inverse de celui où on les effectue pour '
    'calculer $A$.',
)

ERR_F3_RECT_PLUS = ('Pour passer $a$ de l\'autre côté, on le retranche aux deux membres (on ne '
                    'l\'ajoute pas) : $\\dfrac{P}{2} = a + b$.')
ERR_F3_RECT_DIV = ('Le $2$ divise tout le périmètre, mais $a$ se retranche ensuite sans être '
                   'divisé : $\\dfrac{P}{2} - a$.')
ERR_F3_RECT_DEUX = ('Tu as oublié de diviser par $2$ : le périmètre est $2$ fois la somme des '
                    'côtés.')
F3_RECTANGLE = variation(
    'Un rectangle de côtés $a$ et $b$ a pour périmètre $P=2(a+b)$. Exprime ' +
    si('w==0', '$b$', '$a$') + ' en fonction de $P$ et de ' + si('w==0', '$a$', '$b$')
    + '.\n\n' + si('w==0', '$b', '$a') + '=?$',
    [var('w', '0..1')],
    [case(si('w==0', '\\frac{P}{2}-a', '\\frac{P}{2}-b'), [
        erreur(si('w==0', '\\frac{P}{2}+a', '\\frac{P}{2}+b'), ERR_F3_RECT_PLUS,
               'Signe perdu en changeant de membre'),
        erreur(si('w==0', '\\frac{P-a}{2}', '\\frac{P-b}{2}'), ERR_F3_RECT_DIV,
               'Seul le périmètre divisé par 2'),
        erreur(si('w==0', 'P-2a', 'P-2b'), ERR_F3_RECT_DEUX, 'Division par 2 oubliée'),
    ], {'requiredForm': {'pattern': 'u'}})],
    [
        'On divise les deux membres par $2$ : $\\dfrac{P}{2}=a+b$.',
        'On retranche ' + si('w==0', '$a$', '$b$') + ' aux deux membres : $'
        + couleur(si('w==0', 'b=\\dfrac{P}{2}-a', 'a=\\dfrac{P}{2}-b')) + '$.',
    ],
    'Commence par te débarrasser du facteur $2$, puis isole la grandeur cherchée.',
)

ERR_F3_TAUX_OUBLI = ('Il manque la valeur de départ : $V_1 = V_0 + t V_0$, pas seulement '
                     '$t V_0$.')
ERR_F3_TAUX_PLUS = ('Le taux est une proportion de $V_0$ : $t V_0$ s\'ajoute à $V_0$, '
                    'on n\'ajoute pas $t$ tout seul.')
ERR_F3_TAUX_MOINS = ('Une augmentation de taux $t$ s\'ajoute à $V_0$ : le facteur est '
                     '$1 + t$, pas $1 - t$.')
ERR_F3_TAUX0_RESTE = ('$V_0$ est encore dans ta réponse : regroupe d\'abord les termes en '
                      '$V_0$ pour obtenir un produit.')
ERR_F3_TAUX0_MOINS = ('Le facteur est $1 + t$ : on divise $V_1$ par $1 + t$, pas par $1 - t$.')
ERR_F3_TAUX0_MULT = ('Pour isoler $V_0$ dans un produit, on divise par l\'autre facteur : on ne '
                     'multiplie pas.')
BON_F3_TAUX = si('w==0', 'V_0(1+t)', '\\frac{V_1}{1+t}')
F3_TAUX = variation(
    'Le taux d\'évolution $t$ d\'une grandeur qui passe de la valeur $V_0$ à la valeur $V_1$ est '
    '$t=\\dfrac{V_1-V_0}{V_0}$ (avec $V_0\\neq 0$). Exprime ' + si('w==0', '$V_1$', '$V_0$')
    + ' en fonction des autres grandeurs.\n\n' + si('w==0', '$V_1', '$V_0') + '=?$',
    [var('w', '0..1')],
    [case(BON_F3_TAUX, [
        erreur(si('w==0', 'tV_0', 'V_1-tV_0'), si('w==0', ERR_F3_TAUX_OUBLI, ERR_F3_TAUX0_RESTE),
               'Valeur de départ oubliée ou V₀ resté à droite'),
        erreur(si('w==0', 'V_0+t', '\\frac{V_1}{1-t}'),
               si('w==0', ERR_F3_TAUX_PLUS, ERR_F3_TAUX0_MOINS), 'Facteur t mal placé ou 1 − t'),
        erreur(si('w==0', 'V_0(1-t)', 'V_1(1+t)'),
               si('w==0', ERR_F3_TAUX_MOINS, ERR_F3_TAUX0_MULT), 'Signe inversé ou multiplication'),
    ], {'requiredForm': {'pattern': 'u'}})],
    [
        si('w==0',
           'On multiplie par $V_0$ : $tV_0=V_1-V_0$, puis on ajoute $V_0$ : $V_1=V_0+tV_0$.',
           'On multiplie par $V_0$ : $tV_0=V_1-V_0$. On regroupe les termes en $V_0$ : '
           '$V_1=V_0+tV_0=V_0(1+t)$.'),
        si('w==0', '$' + couleur('V_1=V_0(1+t)') + '$ (ou $V_0+tV_0$).',
           'On divise par $1+t$ (non nul) : $' + couleur('V_0=\\dfrac{V_1}{1+t}') + '$.'),
    ],
    'Libère d\'abord la grandeur du dénominateur en multipliant les deux membres par $V_0$.',
)

# (v8) littéral pur : quatre lettres tirées (une par position parmi a p u / b q v / c r m / d s n) ; w = 0 : L0 = L1 − L2 L3,
# w = 1 : L0 = (L1 + L2) / L3. On isole L2.
JEUX = [['a', 'b', 'c', 'd'], ['p', 'q', 'r', 's'], ['u', 'v', 'm', 'n']]


def lettre(i):
    return '{{g' + 'abcd'[i] + '}}'


GLETTRES = [var('g' + 'abcd'[i], '|'.join(jeu[i] for jeu in JEUX)) for i in range(4)]


def lv(jeu, w):
    """Variables d'une spec : les quatre lettres du jeu et le sélecteur w."""
    d = {'g' + 'abcd'[i]: JEUX[jeu][i] + '|' + JEUX[jeu][i] for i in range(4)}
    d['w'] = w
    return d


def avec(texte, jeu=None):
    """Remplace §0…§3 par la lettre (gabarit si `jeu` est None, sinon lettres du tirage)."""
    for i in range(4):
        texte = texte.replace(f'§{i}', lettre(i) if jeu is None else JEUX[jeu][i])
    return texte


G_ERR_0A = ('Dans $§0 = §1 - §2 §3$, on isole $§2 §3 = §1 - §0$ (et non $§0 - §1$), puis on '
            'divise par $§3$.')
G_ERR_0B = ('Après avoir isolé $§2 §3 = §1 - §0$, on divise le membre entier par $§3$ : '
            '$§1$ est lui aussi divisé.')
G_ERR_0C = ('Pour passer $§1$ de l\'autre côté, on le retranche aux deux membres (on ne '
            'l\'ajoute pas).')
G_ERR_1A = ('Pour isoler $§2$, on retranche $§1$ aux deux membres (on ne l\'ajoute pas).')
G_ERR_1B = ('Le dénominateur $§3$ passe de l\'autre côté en multipliant (et non en divisant).')
G_ERR_1C = ('Le nombre $§1$ ne se multiplie pas par $§3$ : on multiplie d\'abord les deux '
            'membres par $§3$, puis on retranche $§1$.')
F3_LITTERAL = variation(
    'Exprime $' + lettre(2) + '$ en fonction des autres lettres (toutes non nulles), sachant que\n\n'
    '$$' + si('w==0', avec('§0 = §1 - §2 §3'), avec('§0 = \\dfrac{ §1 + §2 }{ §3 }'))
    + '$$\n\n$' + lettre(2) + '=?$',
    [var('w', '0..1')] + GLETTRES,
    [case(si('w==0', avec('\\frac{ §1-§0 }{ §3 }'), avec('§0 §3-§1')), [
        erreur(si('w==0', avec('\\frac{ §0-§1 }{ §3 }'), avec('§0 §3+§1')),
               si('w==0', avec(G_ERR_0A), avec(G_ERR_1A)), 'Signe perdu en changeant de membre'),
        erreur(si('w==0', avec('§1-\\frac{ §0 }{ §3 }'), avec('\\frac{ §0 }{ §3 }-§1')),
               si('w==0', avec(G_ERR_0B), avec(G_ERR_1B)), 'Mauvais terme divisé'),
        erreur(si('w==0', avec('\\frac{ §1+§0 }{ §3 }'), avec('( §0-§1 ) §3')),
               si('w==0', avec(G_ERR_0C), avec(G_ERR_1C)), 'Opération inverse mal choisie'),
    ], {'requiredForm': {'pattern': 'u'}})],
    [
        'On isole $' + lettre(2) + '$ en défaisant les opérations dans l\'ordre inverse.',
        si('w==0',
           avec('$§0 = §1 - §2 §3$ donne $§2 §3 = §1 - §0$, puis on divise par $§3$ (non nul) : $'
                + couleur('§2 = \\dfrac{ §1 - §0 }{ §3 }') + '$.'),
           avec('On multiplie par $§3$ : $§0 §3 = §1 + §2$, puis on retranche $§1$ : $'
                + couleur('§2 = §0 §3 - §1') + '$.')),
    ],
    'Repère ce qu\'on fait à la lettre cherchée dans la formule, puis défais ces opérations dans '
    'l\'ordre inverse.',
)

V_TRA0 = {'w': 0}
V_TRA1 = {'w': 1}
SPECS_EC = [
    spec('F3 trapèze : h = 2A/(B+b)', 0, V_TRA0, 'correct', ['\\frac{2A}{B+b}']),
    spec('F3 trapèze : somme dans l\'autre ordre', 0, V_TRA0, 'correct', ['\\frac{2A}{b+B}']),
    spec('F3 trapèze : parenthèses oubliées', 0, V_TRA0, 'incorrect', ['\\frac{2A}{B}+b'],
         ERR_F3_PAREN),
    spec('F3 trapèze : facteur 2 oublié', 0, V_TRA0, 'incorrect', ['\\frac{A}{B+b}'], ERR_F3_DEUX),
    spec('F3 trapèze : quotient inversé', 0, V_TRA0, 'incorrect', ['\\frac{B+b}{2A}'],
         ERR_F3_INVERSE),
    spec('F3 trapèze : B = 2A/h − b', 0, V_TRA1, 'correct', ['\\frac{2A}{h}-b']),
    spec('F3 trapèze : B = (2A − bh)/h', 0, V_TRA1, 'correct', ['\\frac{2A-bh}{h}']),
    spec('F3 trapèze : signe de b perdu', 0, V_TRA1, 'incorrect', ['\\frac{2A}{h}+b'],
         ERR_F3_SIGNE_B),
    spec('F3 trapèze : 2 oublié pour B', 0, V_TRA1, 'incorrect', ['\\frac{A}{h}-b'], ERR_F3_B_DEUX),
    spec('F3 trapèze : b divisé aussi', 0, V_TRA1, 'incorrect', ['\\frac{2A-b}{h}'], ERR_F3_B_DIV),
    spec('F3 rectangle : b = P/2 − a', 1, V_TRA0, 'correct', ['\\frac{P}{2}-a']),
    spec('F3 rectangle : b = (P − 2a)/2', 1, V_TRA0, 'correct', ['\\frac{P-2a}{2}']),
    spec('F3 rectangle : signe perdu', 1, V_TRA0, 'incorrect', ['\\frac{P}{2}+a'],
         ERR_F3_RECT_PLUS),
    spec('F3 rectangle : a non divisé... mal placé', 1, V_TRA0, 'incorrect', ['\\frac{P-a}{2}'],
         ERR_F3_RECT_DIV),
    spec('F3 rectangle : division par 2 oubliée', 1, V_TRA0, 'incorrect', ['P-2a'],
         ERR_F3_RECT_DEUX),
    spec('F3 rectangle : a = P/2 − b', 1, V_TRA1, 'correct', ['\\frac{P}{2}-b']),
    spec('F3 taux : V₁ = V₀(1 + t)', 2, V_TRA0, 'correct', ['V_0(1+t)']),
    spec('F3 taux : V₁ = V₀ + tV₀', 2, V_TRA0, 'correct', ['V_0+tV_0']),
    spec('F3 taux : V₁ = (1 + t)V₀', 2, V_TRA0, 'correct', ['(1+t)V_0']),
    spec('F3 taux : valeur de départ oubliée', 2, V_TRA0, 'incorrect', ['tV_0'],
         ERR_F3_TAUX_OUBLI),
    spec('F3 taux : t ajouté seul', 2, V_TRA0, 'incorrect', ['V_0+t'], ERR_F3_TAUX_PLUS),
    spec('F3 taux : 1 − t', 2, V_TRA0, 'incorrect', ['V_0(1-t)'], ERR_F3_TAUX_MOINS),
    spec('F3 taux : V₀ = V₁/(1 + t)', 2, V_TRA1, 'correct', ['\\frac{V_1}{1+t}']),
    spec('F3 taux : V₀ resté à droite', 2, V_TRA1, 'incorrect', ['V_1-tV_0'], ERR_F3_TAUX0_RESTE),
    spec('F3 taux : divisé par 1 − t', 2, V_TRA1, 'incorrect', ['\\frac{V_1}{1-t}'],
         ERR_F3_TAUX0_MOINS),
    spec('F3 taux : multiplié au lieu de divisé', 2, V_TRA1, 'incorrect', ['V_1(1+t)'],
         ERR_F3_TAUX0_MULT),
    # littéral pur : f = 0 (a b c d), w = 0 : a = b − cd → c = (b − a)/d
    spec('F3 littéral : a = b − cd → c = (b − a)/d', 3, lv(0, 0), 'correct',
         ['\\frac{b-a}{d}']),
    spec('F3 littéral : c = b/d − a/d', 3, lv(0, 0), 'correct', ['\\frac{b}{d}-\\frac{a}{d}']),
    spec('F3 littéral : signe perdu', 3, lv(0, 0), 'incorrect', ['\\frac{a-b}{d}'],
         avec(G_ERR_0A, 0)),
    spec('F3 littéral : mauvais terme divisé', 3, lv(0, 0), 'incorrect', ['b-\\frac{a}{d}'],
         avec(G_ERR_0B, 0)),
    spec('F3 littéral : b ajouté', 3, lv(0, 0), 'incorrect', ['\\frac{b+a}{d}'],
         avec(G_ERR_0C, 0)),
    # f = 1 (p q r s), w = 1 : p = (q + r)/s → r = ps − q
    spec('F3 littéral : p = (q + r)/s → r = ps − q', 3, lv(1, 1), 'correct', ['ps-q']),
    spec('F3 littéral : r = sp − q', 3, lv(1, 1), 'correct', ['sp-q']),
    spec('F3 littéral : q ajouté', 3, lv(1, 1), 'incorrect', ['ps+q'], avec(G_ERR_1A, 1)),
    spec('F3 littéral : dénominateur passé en divisant', 3, lv(1, 1), 'incorrect',
         ['\\frac{p}{s}-q'], avec(G_ERR_1B, 1)),
    spec('F3 littéral : q multiplié', 3, lv(1, 1), 'incorrect', ['(p-q)s'],
         avec(G_ERR_1C, 1)),
    # f = 2 (u v m n), w = 0 : u = v − mn → m = (v − u)/n
    spec('F3 littéral : u = v − mn → m = (v − u)/n', 3, lv(2, 0), 'correct',
         ['\\frac{v-u}{n}']),
]

ajouter('ec690625', [F3_TRAPEZE, F3_RECTANGLE, F3_TAUX, F3_LITTERAL], SPECS_EC)


# =============================================================================================
# 834c734f — 2-279, équation du premier degré. F4 : (v3) k − (ax + b) = cx + d ; (v4)
# (ax + b)/c = d/e, solution fraction irréductible ; (v5) x² + a = (x + b)², le x² disparaît ;
# (v6) a(bx + c) = dx + e dans la case « résolution » (une équation par ligne, chaque ligne jugée
# équivalente à la précédente ; la dernière ligne est x = valeur : solution entière par construction,
# la case ne finit que sur « x = valeur »).
# Ensembles de solutions (`intervalles`, hérité du modèle) : pas d'erreurs prévues ; erreurs
# typiques en specs `incorrect`.
# =============================================================================================

F4_MOINS = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{k}}-({{eval:a*x+(b)}})={{eval:c*x+(d)}}$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('k', '1..9;±'), var('a', '1..6;±'), var('b', '1..9;±'), var('c', '1..6;±'),
     var('d', '1..9;±'), var('s', 'eval:(k-b-d)/(a+c)')],
    [case('\\{ {{s}} \\}')],
    [
        'Le signe $-$ devant la parenthèse change le signe de chacun de ses termes : '
        '${{k}}-({{eval:a*x+(b)}})={{k}}' + couleur('{{eval:-(a)*x;+}}{{eval:-(b);+}}') + '$.',
        '$$\\begin{align} {{k}}{{eval:-(a)*x;+}}{{eval:-(b);+}}={{eval:c*x+(d)}} & \\iff '
        '{{eval:-(a+c)*x}}={{eval:d-(k)+(b)}} \\\\ & \\iff x={{s}} \\end{align}$$',
        'L\'équation a une seule solution. $S=' + couleur('\\{ {{s}} \\}') + '$.',
    ],
    'Commence par enlever la parenthèse précédée de $-$ : change le signe de chacun de ses termes, '
    'puis regroupe les termes en $x$ d\'un côté.',
    ['a+c != 0', 'k-b-d != 0'],
)

F4_QUOTIENT = variation(
    'Résous dans $\\mathbb{R}$ l\'équation $\\dfrac{ {{eval:a*x+(b)}} }{ {{c}} }=\\dfrac{ {{d}} }{ {{q}} }$.'
    '\n\nL\'ensemble des solutions est $S=?$ (solution en fraction irréductible).',
    [X, var('a', '2..6'), var('b', '1..9;±'), var('c', '2..9'), var('d', '1..9;±'),
     var('q', '2..9!c'), var('s', 'eval:((c)*(d)-(b)*(q))/((a)*(q))')],
    [case('\\{ {{s}} \\}')],
    [
        'On multiplie en croix : $\\dfrac{A}{B}=\\dfrac{C}{D}\\iff A\\times D=B\\times C$.',
        '$$\\begin{align} \\dfrac{ {{eval:a*x+(b)}} }{ {{c}} }=\\dfrac{ {{d}} }{ {{q}} } & \\iff '
        '({{eval:a*x+(b)}})\\times{{q}}={{c}}\\times{{eval:d;()}} \\\\ & \\iff {{eval:(a)*(q)*x}}'
        '={{eval:(c)*(d)-(b)*(q)}} \\\\ & \\iff x={{s}} \\end{align}$$',
        'L\'équation a une seule solution, écrite en fraction irréductible. '
        '$S=' + couleur('\\{ {{s}} \\}') + '$.',
    ],
    'Utilise le produit en croix pour te débarrasser des dénominateurs, puis résous une équation '
    'du premier degré.',
    ['(c)*(d) != (b)*(q)', 'gcd(abs(d),q) == 1'],
)

F4_CARRE = variation(
    'Résous dans $\\mathbb{R}$ l\'équation $x^2{{eval:a;+}}=(x{{eval:b;+}})^2$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('a', '1..12;±'), var('b', '1..6;±'), var('s', 'eval:((a)-(b)^2)/(2*(b))')],
    [case('\\{ {{s}} \\}')],
    [
        'On développe le carré : $(x{{eval:b;+}})^2=x^2{{eval:2*b*x;+}}{{eval:b^2;+}}$.',
        '$$\\begin{align} x^2{{eval:a;+}}=x^2{{eval:2*b*x;+}}{{eval:b^2;+}} & \\iff {{a}}'
        '={{eval:2*b*x}}{{eval:b^2;+}} \\\\ & \\iff {{eval:2*b*x}}={{eval:(a)-(b)^2}} \\\\ '
        '& \\iff x={{s}} \\end{align}$$',
        'Le terme en $x^2$ est le même des deux côtés : il disparaît, et il reste une équation du '
        'premier degré. $S=' + couleur('\\{ {{s}} \\}') + '$.',
    ],
    'Développe d\'abord le carré avec une identité remarquable, puis regarde ce qui se simplifie.',
    ['(a) != (b)^2'],
)

F4_RESOLUTION = variation(
    'Résous l\'équation ${{a}}({{eval:b*x+(c)}})={{eval:d*x+(r)}}$ en écrivant ta résolution ligne '
    'par ligne (une équation par ligne, la dernière sous la forme $x=\\dots$ avec la valeur de '
    '$x$ : un nombre entier ou une fraction irréductible).\n\n$$?$$',
    [X, var('a', '2..4'), var('b', '1..3;±'), var('c', '1..6;±'), var('d', '1..6;±'),
     var('k', '1..6;±'), var('r', 'eval:((a)*(b)-(d))*(k)+(a)*(c)')],
    [case('x={{k}}', extra={'answerKind': 'resolution', 'minLines': 2,
                            'equation': '{{a}}({{eval:b*x+(c)}})={{eval:d*x+(r)}}'})],
    [],
    'Développe d\'abord la parenthèse, puis regroupe les termes en $x$ d\'un côté et les nombres '
    'de l\'autre. Écris une équation par ligne.',
    ['a*b != d', 'r != 0', 'abs(r) <= 30'],
)
F4_RESOLUTION['correction'] = {'generatedSteps': {
    'kind': 'linear-equation', 'equation': '{{a}}({{eval:b*x+(c)}})={{eval:d*x+(r)}}'}}

SPECS_834 = [
    spec('F4 − : 4 − (3x − 2) = 2x + 5 : S = {1/5}', 0, {'x': 'x|x', 'k': 4, 'a': 3, 'b': -2,
                                                           'c': 2, 'd': 5}, 'correct',
         ['\\{\\frac{1}{5}\\}']),
    spec('F4 − : signe de b gardé : {−3/5}', 0, {'x': 'x|x', 'k': 4, 'a': 3, 'b': -2, 'c': 2,
                                                  'd': 5}, 'incorrect', ['\\{-\\frac{3}{5}\\}']),
    spec('F4 − : inverse {5}', 0, {'x': 'x|x', 'k': 4, 'a': 3, 'b': -2, 'c': 2, 'd': 5},
         'incorrect', ['\\{5\\}']),
    spec('F4 − : 5 − (2x + 3) = x − 1 : S = {1}', 0, {'x': 'x|x', 'k': 5, 'a': 2, 'b': 3, 'c': 1,
                                                      'd': -1}, 'correct', ['\\{1\\}']),
    spec('F4 − : le signe − appliqué au seul premier terme', 0,
         {'x': 'x|x', 'k': 5, 'a': 2, 'b': 3, 'c': 1, 'd': -1}, 'incorrect', ['\\{3\\}']),
    spec('F4 quotient : (3x + 1)/4 = 1/2 : S = {1/3}', 1, {'x': 'x|x', 'a': 3, 'b': 1, 'c': 4,
                                                           'd': 1, 'q': 2}, 'correct',
         ['\\{\\frac{1}{3}\\}']),
    spec('F4 quotient : c oublié : {−1/6}', 1, {'x': 'x|x', 'a': 3, 'b': 1, 'c': 4, 'd': 1,
                                                 'q': 2}, 'incorrect', ['\\{-\\frac{1}{6}\\}']),
    spec('F4 quotient : produit en croix inversé : {7/3}', 1, {'x': 'x|x', 'a': 3, 'b': 1, 'c': 4,
                                                                'd': 1, 'q': 2}, 'incorrect',
         ['\\{\\frac{7}{3}\\}']),
    spec('F4 quotient : (2x − 3)/5 = 4/3 : S = {29/6}', 1, {'x': 'x|x', 'a': 2, 'b': -3, 'c': 5,
                                                            'd': 4, 'q': 3}, 'correct',
         ['\\{\\frac{29}{6}\\}']),
    spec('F4 carré : x² + 5 = (x + 2)² : S = {1/4}', 2, {'x': 'x|x', 'a': 5, 'b': 2}, 'correct',
         ['\\{\\frac{1}{4}\\}']),
    spec('F4 carré : (x + 2)² = x² + 4 oublié le double produit : ∅', 2,
         {'x': 'x|x', 'a': 5, 'b': 2}, 'incorrect', ['\\varnothing']),
    spec('F4 carré : x² − 3 = (x − 1)² : S = {2}', 2, {'x': 'x|x', 'a': -3, 'b': -1}, 'correct',
         ['\\{2\\}']),
    spec('F4 carré : tous les réels', 2, {'x': 'x|x', 'a': 5, 'b': 2}, 'incorrect',
         ['\\mathbb{R}']),
    spec('F4 résolution : 2(3x − 1) = 4x + 2, toutes les étapes', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'correct',
         ['2(3x-1)=4x+2\\\\6x-2=4x+2\\\\2x=4\\\\x=2']),
    spec('F4 résolution : étapes réduites à deux lignes', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'correct',
         ['2x=4\\\\x=2']),
    spec('F4 résolution : x = 4/2 non simplifié', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'unoptimal_form',
         ['2x=4\\\\x=\\frac{4}{2}'], violations=['reducedFractions']),
    spec('F4 résolution : x = 2 seul, sans étape', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'incorrect', ['x=2']),
    spec('F4 résolution : distribution oubliée sur c (ligne fausse)', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'incorrect',
         ['6x-1=4x+2\\\\2x=3\\\\x=\\frac{3}{2}']),
    spec('F4 résolution : deux erreurs qui se compensent', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'incorrect',
         ['6x-2=4x+2\\\\2x=6\\\\x=2']),
    spec('F4 résolution : conclusion fausse', 3,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': -1, 'd': 4, 'k': 2, 'r': 2}, 'incorrect',
         ['6x-2=4x+2\\\\2x=4\\\\x=-2']),
]

ajouter('834c734f', [F4_MOINS, F4_QUOTIENT, F4_CARRE, F4_RESOLUTION], SPECS_834)


# =============================================================================================
# bb3b8e76 — 2-267, équation produit nul. F5 : (v2) ax(bx + c) = 0 ; (v3) (ax + b)(cx + d) +
# (ax + b)(mx + n) = 0, facteur commun à mettre d'abord ; (v4) x² = kx et ax² = bx ; (v5)
# (ax + b)² − c² = 0. Ensembles de solutions (`intervalles`, hérité) : pas d'erreurs prévues,
# erreurs typiques en specs `incorrect`.
# =============================================================================================

F5_FACTEUR_X = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{eval:a*x}}({{eval:b*x+(c)}})=0$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('a', '2..6'), var('b', '2..5'), var('c', '1..9;±')],
    [case('\\{ 0 ; {{eval:-(c)/(b)}} \\}')],
    [
        '**Un produit est nul si et seulement si l\'un au moins de ses facteurs est nul.** '
        'Ici les facteurs sont ${{eval:a*x}}$ et ${{eval:b*x+(c)}}$.',
        '$$\\begin{align} {{eval:a*x}}({{eval:b*x+(c)}})=0 & \\iff {{eval:a*x}}=0 \\text{ ou } '
        '{{eval:b*x+(c)}}=0 \\\\ & \\iff x=0 \\text{ ou } x={{eval:-(c)/(b)}} \\end{align}$$',
        'L\'équation a deux solutions. $S=' + couleur('\\{ 0 ; {{eval:-(c)/(b)}} \\}') + '$.',
    ],
    'Le membre de gauche est déjà un produit : écris que chaque facteur peut être nul. Ne divise '
    'pas par $x$ : tu perdrais une solution.',
)

F5_COMMUN = variation(
    'Résous dans $\\mathbb{R}$ l\'équation $({{eval:a*x+(b)}})({{eval:c*x+(d)}})+({{eval:a*x+(b)}})'
    '({{eval:m*x+(n)}})=0$.\n\nL\'ensemble des solutions est $S=?$.',
    [X, var('a', '1..4'), var('b', '1..6;±'), var('c', '1..5;±'), var('d', '1..6;±'),
     var('m', '1..5;±'), var('n', '1..6;±'), var('g', 'eval:c+m'), var('h', 'eval:d+n')],
    [case('\\{ {{eval:-(b)/(a)}} ; {{eval:-(h)/(g)}} \\}')],
    [
        'Les deux termes ont un facteur commun, $({{eval:a*x+(b)}})$ : on le met en facteur pour se '
        'ramener à un produit.',
        '$$({{eval:a*x+(b)}})({{eval:c*x+(d)}})+({{eval:a*x+(b)}})({{eval:m*x+(n)}})='
        '({{eval:a*x+(b)}})\\big(({{eval:c*x+(d)}})+({{eval:m*x+(n)}})\\big)='
        '({{eval:a*x+(b)}})({{eval:g*x+(h)}})$$',
        '$$\\begin{align} ({{eval:a*x+(b)}})({{eval:g*x+(h)}})=0 & \\iff {{eval:a*x+(b)}}=0 '
        '\\text{ ou } {{eval:g*x+(h)}}=0 \\\\ & \\iff x={{eval:-(b)/(a)}} \\text{ ou } '
        'x={{eval:-(h)/(g)}} \\end{align}$$',
        'L\'équation a deux solutions. $S=' + couleur('\\{ {{eval:-(b)/(a)}} ; {{eval:-(h)/(g)}} \\}')
        + '$.',
    ],
    'Ne développe pas : repère le facteur commun aux deux termes et mets-le en facteur pour obtenir '
    'un produit égal à $0$.',
    ['g != 0', 'g*b != h*a'],
)

F5_X_FOIS = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{eval:a*x^2}}={{eval:b*x}}$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('t', '0..1'), var('u', '1..4'), var('a', 'eval:1+t*u'), var('b', '1..9;±')],
    [case('\\{ 0 ; {{eval:(b)/(a)}} \\}')],
    [
        'On passe tout dans le même membre pour obtenir $0$ à droite, puis on factorise : '
        '$$\\begin{align} {{eval:a*x^2}}={{eval:b*x}} & \\iff {{eval:a*x^2-(b)*x}}=0 \\\\ & \\iff '
        'x({{eval:a*x-(b)}})=0 \\end{align}$$',
        'Un produit est nul si et seulement si l\'un de ses facteurs est nul : $x=0$ ou '
        '${{eval:a*x-(b)}}=0$, c\'est-à-dire $x={{eval:(b)/(a)}}$.',
        '$S=' + couleur('\\{ 0 ; {{eval:(b)/(a)}} \\}') + '$.',
    ],
    'Ne simplifie pas par $x$ : passe tout dans un membre, factorise, puis annule chaque facteur.',
)

F5_CARRE_C = variation(
    'Résous dans $\\mathbb{R}$ l\'équation $({{eval:a*x+(b)}})^2-{{c}}^2=0$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('a', '2..5'), var('b', '1..9;±'), var('c', '1..9')],
    [case('\\{ {{eval:(-(b)-(c))/(a)}} ; {{eval:(-(b)+(c))/(a)}} \\}')],
    [
        'C\'est une différence de deux carrés, $A^2-B^2=(A-B)(A+B)$, avec $A={{eval:a*x+(b)}}$ et '
        '$B={{c}}$.',
        '$$\\begin{align} ({{eval:a*x+(b)}})^2-{{c}}^2=0 & \\iff ({{eval:a*x+(b)}}-{{c}})'
        '({{eval:a*x+(b)}}+{{c}})=0 \\\\ & \\iff {{eval:a*x+(b)-(c)}}=0 \\text{ ou } '
        '{{eval:a*x+(b)+(c)}}=0 \\\\ & \\iff x={{eval:(-(b)+(c))/(a)}} \\text{ ou } '
        'x={{eval:(-(b)-(c))/(a)}} \\end{align}$$',
        'L\'équation a deux solutions. $S=' + couleur('\\{ {{eval:(-(b)-(c))/(a)}} ; '
                                                       '{{eval:(-(b)+(c))/(a)}} \\}') + '$.',
    ],
    'Factorise le membre de gauche avec $A^2-B^2=(A-B)(A+B)$, puis annule chaque facteur.',
)

SPECS_BB = [
    spec('F5 ax(bx+c) : 3x(2x − 5) = 0 : S = {0 ; 5/2}', 0, {'x': 'x|x', 'a': 3, 'b': 2, 'c': -5},
         'correct', ['\\{0;\\frac{5}{2}\\}']),
    spec('F5 ax(bx+c) : ordre inverse', 0, {'x': 'x|x', 'a': 3, 'b': 2, 'c': -5}, 'correct',
         ['\\{\\frac{5}{2};0\\}']),
    spec('F5 ax(bx+c) : division par x, 0 perdu', 0, {'x': 'x|x', 'a': 3, 'b': 2, 'c': -5},
         'incorrect', ['\\{\\frac{5}{2}\\}']),
    spec('F5 ax(bx+c) : signe de la seconde solution', 0, {'x': 'x|x', 'a': 3, 'b': 2, 'c': -5},
         'incorrect', ['\\{0;-\\frac{5}{2}\\}']),
    spec('F5 ax(bx+c) : a pris pour solution', 0, {'x': 'x|x', 'a': 3, 'b': 2, 'c': -5},
         'incorrect', ['\\{3;\\frac{5}{2}\\}']),
    spec('F5 ax(bx+c) : 2x(3x + 6) = 0 : S = {0 ; −2}', 0, {'x': 'x|x', 'a': 2, 'b': 3, 'c': 6},
         'correct', ['\\{0;-2\\}']),
    spec('F5 commun : (2x+3)(x−2) + (2x+3)(3x+4) = 0 : S = {−3/2 ; −1/2}', 1,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}, 'correct',
         ['\\{-\\frac{3}{2};-\\frac{1}{2}\\}']),
    spec('F5 commun : facteur commun perdu', 1,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}, 'incorrect',
         ['\\{-\\frac{1}{2}\\}']),
    spec('F5 commun : une seule solution, l\'autre facteur', 1,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}, 'incorrect',
         ['\\{-\\frac{3}{2}\\}']),
    spec('F5 commun : somme des facteurs mal faite', 1,
         {'x': 'x|x', 'a': 2, 'b': 3, 'c': 1, 'd': -2, 'm': 3, 'n': 4}, 'incorrect',
         ['\\{-\\frac{3}{2};-3\\}']),
    spec('F5 x² = kx : x² = −4x : S = {0 ; −4}', 2, {'x': 'x|x', 't': 0, 'u': 1, 'b': -4},
         'correct', ['\\{0;-4\\}']),
    spec('F5 x² = kx : division par x, 0 perdu', 2, {'x': 'x|x', 't': 0, 'u': 1, 'b': -4},
         'incorrect', ['\\{-4\\}']),
    spec('F5 ax² = bx : 3x² = 5x : S = {0 ; 5/3}', 2, {'x': 'x|x', 't': 1, 'u': 2, 'b': 5},
         'correct', ['\\{0;\\frac{5}{3}\\}']),
    spec('F5 ax² = bx : a/b au lieu de b/a', 2, {'x': 'x|x', 't': 1, 'u': 2, 'b': 5},
         'incorrect', ['\\{0;\\frac{3}{5}\\}']),
    spec('F5 ax² = bx : 0 perdu', 2, {'x': 'x|x', 't': 1, 'u': 2, 'b': 5}, 'incorrect',
         ['\\{\\frac{5}{3}\\}']),
    spec('F5 carré : (2x+1)² − 3² = 0 : S = {−2 ; 1}', 3, {'x': 'x|x', 'a': 2, 'b': 1, 'c': 3},
         'correct', ['\\{-2;1\\}']),
    spec('F5 carré : une seule racine', 3, {'x': 'x|x', 'a': 2, 'b': 1, 'c': 3}, 'incorrect',
         ['\\{1\\}']),
    spec('F5 carré : signe de b', 3, {'x': 'x|x', 'a': 2, 'b': 1, 'c': 3}, 'incorrect',
         ['\\{-1;2\\}']),
    spec('F5 carré : x = ±c, sans (ax + b)', 3, {'x': 'x|x', 'a': 2, 'b': 1, 'c': 3},
         'incorrect', ['\\{-3;3\\}']),
]

ajouter('bb3b8e76', [F5_FACTEUR_X, F5_COMMUN, F5_X_FOIS, F5_CARRE_C], SPECS_BB)


# =============================================================================================
# ac9579d6 — 2-281, équation x² = a. F6 : (v4) ax² − b = 0 qui se ramène à x² = p² (b = a·p²) ;
# (v5) ax² + b = 0 : deux solutions, une seule (b = 0) ou aucune ; (v6) (x − c)² = k avec k carré
# parfait, nul ou négatif. Ensembles de solutions (`intervalles`) : pas d'erreurs prévues, erreurs
# typiques en specs `incorrect`.
# =============================================================================================

F6_CARRE_B = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{eval:a*x^2-(b)}}=0$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('a', '1..5'), var('p', '1..9'), var('b', 'eval:a*p^2')],
    [case('\\{ -{{p}} ; {{p}} \\}')],
    [
        'On isole $x^2$ : ${{eval:a*x^2-(b)}}=0\\iff {{eval:a*x^2}}={{b}}\\iff x^2={{eval:p^2}}$.',
        'Les nombres dont le carré vaut ${{eval:p^2}}>0$ sont $\\sqrt{ {{eval:p^2}} }={{p}}$ et '
        '$-{{p}}$ : **deux** solutions.',
        '$S=' + couleur('\\{ -{{p}} ; {{p}} \\}') + '$.',
    ],
    'Commence par isoler $x^2$ dans un membre : il faut passer le nombre de l\'autre côté, puis '
    'diviser par le coefficient de $x^2$.',
)

# m = 0 : deux solutions ±p ; m = 1 : b = 0, une solution ; m = 2 : b > 0, aucune solution.
BON_F6_AX2 = si('m==0', '\\{ -{{p}} ; {{p}} \\}', si('m==1', '\\{ 0 \\}', '\\varnothing'))
F6_AX2_PLUS_B = variation(
    'Résous dans $\\mathbb{R}$ l\'équation ${{eval:a*x^2+(b)}}=0$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('m', '0..2'), var('a', '1..5'), var('p', '1..6'), var('r', '1..9'),
     var('z0', 'eval:(1-m)*(2-m)/2'), var('z2', 'eval:m*(m-1)/2'),
     var('b', 'eval:-z0*a*p^2+z2*r')],
    [case(BON_F6_AX2)],
    [
        'On isole $x^2$ : ${{eval:a*x^2+(b)}}=0\\iff {{eval:a*x^2}}={{eval:-(b)}}\\iff '
        + si('m==0', 'x^2={{eval:p^2}}', si('m==1', 'x^2=0', 'x^2={{eval:-(b)/(a)}}')) + '$.',
        si('m==0', 'Les nombres dont le carré vaut ${{eval:p^2}}>0$ sont ${{p}}$ et $-{{p}}$ : '
           '**deux** solutions.',
           si('m==1', 'Le seul nombre dont le carré est nul est $0$ : **une** solution.',
              '${{eval:-(b)/(a)}}<0$ et un carré n\'est jamais négatif : **aucune** solution.')),
        '$S=' + couleur(BON_F6_AX2) + '$.',
    ],
    'Isole $x^2$, puis regarde le signe du nombre obtenu : un carré ne peut pas être négatif.',
)

# m = 0 : k = p² (deux solutions c ± p) ; m = 1 : k = 0 (une solution c) ; m = 2 : k < 0 (aucune).
BON_F6_C = si('m==0', '\\{ {{eval:c-p}} ; {{eval:c+p}} \\}',
              si('m==1', '\\{ {{c}} \\}', '\\varnothing'))
F6_CARRE_C = variation(
    'Résous dans $\\mathbb{R}$ l\'équation $(x{{eval:-(c);+}})^2={{k}}$.\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('m', '0..2'), var('c', '1..9;±'), var('p', '1..6'), var('r', '1..9'),
     var('k', 'eval:(1-m)*(2-m)/2*p^2-m*(m-1)/2*r')],
    [case(BON_F6_C)],
    [
        si('m==0', '$(x{{eval:-(c);+}})^2={{k}}>0$ : $x{{eval:-(c);+}}={{eval:sqrt(k)}}$ ou '
           '$x{{eval:-(c);+}}=-{{eval:sqrt(k)}}$.',
           si('m==1', '$(x{{eval:-(c);+}})^2=0$ : le seul nombre dont le carré est nul est $0$, '
              'donc $x{{eval:-(c);+}}=0$.',
              '${{k}}<0$ et un carré n\'est jamais négatif : l\'équation n\'a **aucune** '
              'solution.')),
        si('m==0', '$x={{c}}+{{p}}={{eval:c+p}}$ ou $x={{c}}-{{p}}={{eval:c-p}}$.',
           si('m==1', '$x={{c}}$.', 'Aucun nombre ne convient.')),
        '$S=' + couleur(BON_F6_C) + '$.',
    ],
    'Un carré égal à un nombre : regarde d\'abord le signe de ce nombre. S\'il est positif, la '
    'quantité entre parenthèses peut valoir deux nombres opposés.',
)

SPECS_AC = [
    spec('F6 ax²−b : 2x² − 18 = 0 : S = {−3 ; 3}', 0, {'x': 'x|x', 'a': 2, 'p': 3}, 'correct',
         ['\\{-3;3\\}']),
    spec('F6 ax²−b : une seule solution', 0, {'x': 'x|x', 'a': 2, 'p': 3}, 'incorrect',
         ['\\{3\\}']),
    spec('F6 ax²−b : non divisé par a : ±3√2', 0, {'x': 'x|x', 'a': 2, 'p': 3}, 'incorrect',
         ['\\{-3\\sqrt{2};3\\sqrt{2}\\}']),
    spec('F6 ax²−b : x = b/a : {−9 ; 9}', 0, {'x': 'x|x', 'a': 2, 'p': 3}, 'incorrect',
         ['\\{-9;9\\}']),
    spec('F6 ax²−b : x² − 25 = 0 : S = {−5 ; 5}', 0, {'x': 'x|x', 'a': 1, 'p': 5}, 'correct',
         ['\\{-5;5\\}']),
    spec('F6 ax²+b : 3x² − 12 = 0 : S = {−2 ; 2}', 1, {'x': 'x|x', 'm': 0, 'a': 3, 'p': 2, 'r': 1},
         'correct', ['\\{-2;2\\}']),
    spec('F6 ax²+b : 3x² − 12 = 0 : une seule', 1, {'x': 'x|x', 'm': 0, 'a': 3, 'p': 2, 'r': 1},
         'incorrect', ['\\{2\\}']),
    spec('F6 ax²+b : 4x² = 0 : S = {0}', 1, {'x': 'x|x', 'm': 1, 'a': 4, 'p': 2, 'r': 1},
         'correct', ['\\{0\\}']),
    spec('F6 ax²+b : 4x² = 0 : ∅ au lieu de {0}', 1,
         {'x': 'x|x', 'm': 1, 'a': 4, 'p': 2, 'r': 1}, 'incorrect', ['\\varnothing']),
    spec('F6 ax²+b : 2x² + 8 = 0 : S = ∅', 1, {'x': 'x|x', 'm': 2, 'a': 2, 'p': 2, 'r': 8},
         'correct', ['\\varnothing']),
    spec('F6 ax²+b : des solutions quand il n\'y en a pas', 1,
         {'x': 'x|x', 'm': 2, 'a': 2, 'p': 2, 'r': 8}, 'incorrect', ['\\{-2;2\\}']),
    spec('F6 (x−c)² : (x − 3)² = 4 : S = {1 ; 5}', 2, {'x': 'x|x', 'm': 0, 'c': 3, 'p': 2, 'r': 1},
         'correct', ['\\{1;5\\}']),
    spec('F6 (x−c)² : seule c + √k', 2, {'x': 'x|x', 'm': 0, 'c': 3, 'p': 2, 'r': 1}, 'incorrect',
         ['\\{5\\}']),
    spec('F6 (x−c)² : c oublié : {−2 ; 2}', 2, {'x': 'x|x', 'm': 0, 'c': 3, 'p': 2, 'r': 1},
         'incorrect', ['\\{-2;2\\}']),
    spec('F6 (x−c)² : signe de c : {−5 ; −1}', 2, {'x': 'x|x', 'm': 0, 'c': 3, 'p': 2, 'r': 1},
         'incorrect', ['\\{-5;-1\\}']),
    spec('F6 (x−c)² : (x + 4)² = 9 : S = {−7 ; −1}', 2,
         {'x': 'x|x', 'm': 0, 'c': -4, 'p': 3, 'r': 1}, 'correct', ['\\{-7;-1\\}']),
    spec('F6 (x−c)² : (x − 5)² = 0 : S = {5}', 2, {'x': 'x|x', 'm': 1, 'c': 5, 'p': 2, 'r': 1},
         'correct', ['\\{5\\}']),
    spec('F6 (x−c)² : (x − 5)² = 0 : ∅', 2, {'x': 'x|x', 'm': 1, 'c': 5, 'p': 2, 'r': 1},
         'incorrect', ['\\varnothing']),
    spec('F6 (x−c)² : (x − 2)² = −4 : S = ∅', 2, {'x': 'x|x', 'm': 2, 'c': 2, 'p': 2, 'r': 4},
         'correct', ['\\varnothing']),
    spec('F6 (x−c)² : (x − 2)² = −4 : une solution donnée', 2,
         {'x': 'x|x', 'm': 2, 'c': 2, 'p': 2, 'r': 4}, 'incorrect', ['\\{0;4\\}']),
]

ajouter('ac9579d6', [F6_CARRE_B, F6_AX2_PLUS_B, F6_CARRE_C], SPECS_AC)


# =============================================================================================
# 9ed8c72e — 2-269, équation quotient. F7 : (v3) (x + p)(x + q)/(x + p) = 0 : la valeur interdite
# est une racine du numérateur, S = {−q} ; (v4) u/(ax + b) = v/(cx + d) : deux valeurs interdites
# (ensemble), puis S ; (v5) (ax + b)/(cx + d) = 0, avec ou sans solution écartée.
# Cases : valeur interdite (nombre), ensemble des valeurs interdites et S (`intervalles`) : pas
# d'erreurs prévues, erreurs typiques en specs `incorrect` (une réponse par case, dans l'ordre).
# =============================================================================================

F7_RACINE_INTERDITE = variation(
    'On veut résoudre l\'équation $\\dfrac{(x{{eval:p;+}})(x{{eval:q;+}})}{x{{eval:p;+}}}=0$.\n\n'
    'Valeur interdite : $x\\neq ?$\n\nL\'ensemble des solutions est $S=?$.',
    [X, var('p', '1..9;±'), var('q', '1..9;±!p')],
    [case('{{eval:-(p)}}'), case('\\{ {{eval:-(q)}} \\}', extra={'answerKind': 'intervalles'})],
    [
        '**Valeur interdite** : le dénominateur ne doit pas s\'annuler, $x{{eval:p;+}}\\neq 0$, '
        'donc $x\\neq ' + couleur('{{eval:-(p)}}') + '$.',
        'Un quotient est nul si et seulement si son numérateur est nul et son dénominateur non '
        'nul. Le numérateur est nul pour $x={{eval:-(p)}}$ ou $x={{eval:-(q)}}$.',
        '$x={{eval:-(p)}}$ est la valeur interdite : on l\'écarte. Il reste $x={{eval:-(q)}}$ : '
        '$S=' + couleur('\\{ {{eval:-(q)}} \\}', P1) + '$.',
    ],
    'Cherche d\'abord le nombre qui annule le dénominateur. Ensuite, résous « numérateur = 0 » et '
    'vérifie que chaque solution est permise.',
)

F7_DEUX_QUOTIENTS = variation(
    'On veut résoudre l\'équation $\\dfrac{ {{u}} }{ {{eval:a*x+(b)}} }=\\dfrac{ {{v}} }'
    '{ {{eval:c*x+(d)}} }$.\n\nL\'ensemble des valeurs interdites est $E=?$ (les nombres qui '
    'annulent un dénominateur).\n\nL\'ensemble des solutions est $S=?$.',
    [X, var('a', '1..4'), var('b', '1..6;±'), var('c', '1..4'), var('d', '1..6;±'),
     var('u', '2..6;±'), var('v', '2..6;±'), var('s', 'eval:((v)*(b)-(u)*(d))/((u)*(c)-(v)*(a))')],
    [case('\\{ {{eval:-(b)/(a)}} ; {{eval:-(d)/(c)}} \\}', extra={'answerKind': 'intervalles'}),
     case('\\{ {{s}} \\}', extra={'answerKind': 'intervalles'})],
    [
        '**Valeurs interdites** : les deux dénominateurs ne doivent pas s\'annuler, '
        '${{eval:a*x+(b)}}\\neq 0$ et ${{eval:c*x+(d)}}\\neq 0$, donc $x\\neq {{eval:-(b)/(a)}}$ '
        'et $x\\neq {{eval:-(d)/(c)}}$ : $E=' + couleur('\\{ {{eval:-(b)/(a)}} ; {{eval:-(d)/(c)}} '
                                                        '\\}') + '$.',
        'Pour $x\\notin E$, on multiplie en croix : $$\\begin{align} \\dfrac{ {{u}} }'
        '{ {{eval:a*x+(b)}} }=\\dfrac{ {{v}} }{ {{eval:c*x+(d)}} } & \\iff {{u}}({{eval:c*x+(d)}})'
        '={{v}}({{eval:a*x+(b)}}) \\\\ & \\iff {{eval:((u)*(c)-(v)*(a))*x}}='
        '{{eval:(v)*(b)-(u)*(d)}} \\\\ & \\iff x={{s}} \\end{align}$$',
        '${{s}}$ n\'est pas une valeur interdite : $S=' + couleur('\\{ {{s}} \\}', P1) + '$.',
    ],
    'Commence par écrire les nombres qui annulent chacun des deux dénominateurs. Ensuite, le '
    'produit en croix te ramène à une équation du premier degré.',
    ['(u)*(c) != (v)*(a)', '(b)*(c) != (d)*(a)'],
)

# t = 0 : solution acceptée ; t = 1 : numérateur = k × dénominateur, aucune solution.
F7_NUL = variation(
    'On veut résoudre l\'équation $\\dfrac{ ' + si('t==0', '{{eval:a*x+(b)}}',
                                                    '{{eval:k*c*x+(k*d)}}')
    + ' }{ {{eval:c*x+(d)}} }=0$.\n\nValeur interdite : $x\\neq ?$\n\n'
    'L\'ensemble des solutions est $S=?$.',
    [X, var('t', '0..1'), var('a', '1..5;±'), var('b', '1..9;±'), var('c', '1..4'),
     var('d', '1..9;±'), var('k', '2..4')],
    [case('{{eval:-(d)/(c)}}'),
     case(si('t==0', '\\{ {{eval:-(b)/(a)}} \\}', '\\varnothing'),
          extra={'answerKind': 'intervalles'})],
    [
        '**Valeur interdite** : le dénominateur ne doit pas s\'annuler, '
        '${{eval:c*x+(d)}}\\neq 0$, donc $x\\neq ' + couleur('{{eval:-(d)/(c)}}') + '$.',
        si('t==0',
           'Un quotient est nul si et seulement si son numérateur est nul (et son dénominateur '
           'non nul) : ${{eval:a*x+(b)}}=0$ donne $x={{eval:-(b)/(a)}}$, qui n\'est pas la valeur '
           'interdite : $S=' + couleur('\\{ {{eval:-(b)/(a)}} \\}', P1) + '$.',
           'Le numérateur ${{eval:k*c*x+(k*d)}}={{k}}({{eval:c*x+(d)}})$ ne s\'annule que pour '
           '$x={{eval:-(d)/(c)}}$ : c\'est la valeur interdite, on l\'écarte. $S='
           + couleur('\\varnothing', P1) + '$ (le quotient vaut toujours ${{k}}$).'),
    ],
    'Cherche d\'abord le nombre qui annule le dénominateur, puis celui qui annule le numérateur : '
    'est-ce le même ?',
    ['t == 1 || (a)*(d) != (b)*(c)'],
)

SPECS_9E = [
    spec('F7 racine : (x−4)(x+3)/(x−4) = 0 : x ≠ 4, S = {−3}', 0, {'x': 'x|x', 'p': -4, 'q': 3},
         'correct', ['4', '\\{-3\\}']),
    spec('F7 racine : valeur interdite gardée', 0, {'x': 'x|x', 'p': -4, 'q': 3}, 'incorrect',
         ['4', '\\{-3;4\\}']),
    spec('F7 racine : solution du mauvais numérateur', 0, {'x': 'x|x', 'p': -4, 'q': 3},
         'incorrect', ['4', '\\{4\\}']),
    spec('F7 racine : valeur interdite de signe opposé', 0, {'x': 'x|x', 'p': -4, 'q': 3},
         'incorrect', ['-4', '\\{-3\\}']),
    spec('F7 racine : (x+2)(x−5)/(x+2) = 0 : x ≠ −2, S = {5}', 0, {'x': 'x|x', 'p': 2, 'q': -5},
         'correct', ['-2', '\\{5\\}']),
    spec('F7 quotients : 3/(x+1) = 2/(x−2) : E = {−1 ; 2}, S = {8}', 1,
         {'x': 'x|x', 'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}, 'correct',
         ['\\{-1;2\\}', '\\{8\\}']),
    spec('F7 quotients : ordre inverse des valeurs interdites', 1,
         {'x': 'x|x', 'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}, 'correct',
         ['\\{2;-1\\}', '\\{8\\}']),
    spec('F7 quotients : une valeur interdite oubliée', 1,
         {'x': 'x|x', 'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}, 'incorrect',
         ['\\{-1\\}', '\\{8\\}']),
    spec('F7 quotients : valeurs interdites de signe opposé', 1,
         {'x': 'x|x', 'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}, 'incorrect',
         ['\\{1;-2\\}', '\\{8\\}']),
    spec('F7 quotients : produit en croix mal posé', 1,
         {'x': 'x|x', 'a': 1, 'b': 1, 'c': 1, 'd': -2, 'u': 3, 'v': 2}, 'incorrect',
         ['\\{-1;2\\}', '\\{-7\\}']),
    spec('F7 quotients : 2/(2x+1) = 3/(x−4) : E = {−1/2 ; 4}, S = {−11/4}', 1,
         {'x': 'x|x', 'a': 2, 'b': 1, 'c': 1, 'd': -4, 'u': 2, 'v': 3}, 'correct',
         ['\\{-\\frac{1}{2};4\\}', '\\{-\\frac{11}{4}\\}']),
    spec('F7 nul : (2x+6)/(x+3) = 0 : x ≠ −3, S = ∅', 2,
         {'x': 'x|x', 't': 1, 'a': 1, 'b': 1, 'c': 1, 'd': 3, 'k': 2}, 'correct',
         ['-3', '\\varnothing']),
    spec('F7 nul : la valeur interdite gardée comme solution', 2,
         {'x': 'x|x', 't': 1, 'a': 1, 'b': 1, 'c': 1, 'd': 3, 'k': 2}, 'incorrect',
         ['-3', '\\{-3\\}']),
    spec('F7 nul : (2x−6)/(x+1) = 0 : x ≠ −1, S = {3}', 2,
         {'x': 'x|x', 't': 0, 'a': 2, 'b': -6, 'c': 1, 'd': 1, 'k': 2}, 'correct',
         ['-1', '\\{3\\}']),
    spec('F7 nul : dénominateur annulé pris pour solution', 2,
         {'x': 'x|x', 't': 0, 'a': 2, 'b': -6, 'c': 1, 'd': 1, 'k': 2}, 'incorrect',
         ['-1', '\\{-1\\}']),
    spec('F7 nul : fraction (3x+1)/(2x−5) = 0 : x ≠ 5/2, S = {−1/3}', 2,
         {'x': 'x|x', 't': 0, 'a': 3, 'b': 1, 'c': 2, 'd': -5, 'k': 2}, 'correct',
         ['\\frac{5}{2}', '\\{-\\frac{1}{3}\\}']),
]

ajouter('9ed8c72e', [F7_RACINE_INTERDITE, F7_DEUX_QUOTIENTS, F7_NUL], SPECS_9E)
