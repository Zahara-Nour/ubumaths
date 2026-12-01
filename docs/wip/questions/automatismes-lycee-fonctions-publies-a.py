"""Ajoute les variations validées à 7 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-fonctions-publies/ (chantier automatismes-lycee-fonctions :
fiches P1 à P7, lot A).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-fonctions/automatismes-lycee-fonctions-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère TOUS les
  tirages (verifier) et refuse une erreur qui vaut la bonne réponse, ou deux erreurs qui se
  confondent ; les conditions écartent les tirages où cela arrive. Les messages n'ont pas de
  variable ni de formule autre qu'un symbole ou un nombre (le résolveur réécrit les formules).
- Les cases choix n'ont pas d'erreurs prévues (pas permis) : leurs specs refusent chaque distracteur.
- P1 (cc88ebd3, 2de, cubique ax³ − mx décalée) : v3 « image d'un entier » (h de −1 à 1, k de −2 à 2,
  passe par des points entiers ; image non nulle ; erreurs : abscisse recopiée, signe perdu, image
  du nombre voisin) ; v4 « phrase juste » (point A marqué, sans ses coordonnées ; image et
  antécédent échangés ; f(b) != a pour que les phrases fausses le soient) ; v5 « f(a) + f(b), f(a) − f(b)
  ou f(a) × f(b) » (une image négative, l'autre positive ; erreurs : abscisses utilisées, signe
  perdu, autre opération). ÉCART À LA FICHE : l'erreur « antécédent donné pour l'image » de la v3
  devient « image du nombre voisin » (« l'ordonnée d'un autre point que celui de l'abscisse
  demandée ») : un antécédent d'une cubique n'a pas de valeur unique. « Valeur lue sur le mauvais axe » est l'abscisse recopiée.
- P2 (15ddcc75, 3e) : v5 « f(c) + f(d), f(c) − f(d) ou 2f(c) » (c positif, d négatif) ; erreurs : f
  de la combinaison, constante mal traitée (oubliée, comptée deux fois ou une fois), mauvaise opération.
  ÉCART À LA FICHE : pour f(c) − f(d) la constante b s'annule, « b oublié » vaut la bonne réponse ;
  l'erreur est « le signe moins ne porte que sur ax » (a(c − d) + 2b). v6 « b inconnu, f(c) = y » ; erreurs : b oublié,
  b trouvé avec le mauvais signe de a×c, y pris pour b.
- P3 (ddc60d24, 2de) : v6 coordonnées du point où y = mx + p coupe l'axe des abscisses (deux cases ;
  abscisse entière ou demi-entière, p != 0). ÉCART À LA FICHE : la case de l'ordonnée (0) n'a que DEUX
  erreurs prévues (p, abscisse recopiée) : une troisième serait inventée. La case de l'abscisse en a trois
  (0, signe perdu, quotient inversé ; le « (0 ; p) » de la fiche est l'erreur 0 pour l'abscisse et p
  pour l'ordonnée). v7 ordonnée d'un point d'abscisse ∓p/q (q = 2 ou 4) sur un trinôme ; erreurs :
  carré négatif, dénominateur oublié dans le carré, (ax)² au lieu de ax².
- P4 (0d43f797, 3e, choix Oui / Non, a et b de shared) : v10 (x + a)² − x² ou (x + a)(x − a) − x² (Oui) ;
  v11 √r·x + b ou x/√r, r premier (Oui) ; v12 (ax + b)/x (Non). Pas d'erreurs prévues (case choix).
- P5 (0612be84, 3e) : v4 « laquelle représente une fonction constante ? », quatre tracés (horizontale,
  linéaire, affine, parabole). ÉCART À LA FICHE : « (ou : affine non linéaire) » n'est pas retenu : une
  constante non nulle est aussi affine et non linéaire, la question aurait deux bonnes réponses.
- P6 (6e074f0e, 2de) : v5 f affine, f(a) = b et f(c) = d, pente entière 2 à 4 (en valeur absolue) :
  f(x) = mx + p ; a et c non nuls ; forme réduite par motif `u*$x+v`. Erreurs : pente Δx/Δy, f(a) pris
  pour l'ordonnée à l'origine, signe de la pente.
- P7 (7efd2e76, 2de) : v4 cubique f = g + cs·(x − z + 2)(x − z)(x − z − 2)/3 et droite g, trois intersections
  entières z − 2, z, z + 2, définies sur [z − 3 ; z + 3] ; f < g, ⩽, > ou ⩾. Erreurs : un intervalle
  oublié, crochets inversés, sens contraire. ÉCART À LA FICHE : la troisième erreur de la fiche
  (« intersection avec l'axe des abscisses prise pour celle des courbes ») devient « sens contraire » :
  les zéros de f ne sont pas entiers.

Usage : python3 docs/wip/questions/automatismes-lycee-fonctions-publies-a.py scripts/questions/automatismes-lycee-fonctions-publies
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'cc88ebd3': (2, 6), '15ddcc75': (4, 19), 'ddc60d24': (5, 23), '0d43f797': (9, 11),
           '0612be84': (3, 6), '6e074f0e': (4, 16), '7efd2e76': (3, 15)}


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


def variation(statement, variables, blanks, steps, hint, conditions=None, extra=None):
    v = {'statement': statement, 'variables': variables, 'conditions': conditions or [],
         'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}
    if extra:
        v.update(extra)
    return v


def couleur(contenu):
    return P0 + '{' + contenu + '}'


def choisir(nom, valeurs):
    """Expression `eval:` qui vaut valeurs[nom] (nom = 0, 1, 2…) : somme d'indicatrices"""
    return 'eval:' + '+'.join('(%s)*(1-min(abs(%s-%d),1))' % (v, nom, j) for j, v in enumerate(valeurs))


def distincts(noms):
    """Conditions « deux à deux différents »"""
    return ['%s != %s' % (x, y) for x, y in itertools.combinations(noms, 2)]


# ---------------------------------------------------------------------------------------------
# Vérification : énumère tous les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


def _pool(expression):
    """Valeurs d'une variable tirée au hasard : `a|b|c`, `a..b`, `a..b;±`, `a..b!0` (None si `eval:`)"""
    if expression.startswith('eval:'):
        return None
    signes = expression.endswith(';±')
    expression = expression.removesuffix(';±')
    exclus = []
    if '!' in expression:
        expression, ex = expression.split('!')
        exclus = [int(ex)]
    if '..' in expression:
        a, b = expression.split('..')
        valeurs = list(range(int(a), int(b) + 1))
    else:
        valeurs = [int(x) for x in expression.split('|')]
    if signes:
        valeurs = valeurs + [-v for v in valeurs]
    return [v for v in valeurs if v not in exclus]


ENV_FONCTIONS = {'floor': math.floor, 'ceil': math.ceil, 'abs': abs, 'min': min, 'max': max,
                 'gcd': math.gcd, 'mod': _mod, 'round': round}


def _evaluer(expression, valeurs):
    expression = expression.split(';')[0].replace('^', '**')
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


def _nombre(modele, valeurs, x=None):
    """Valeur numérique d'une réponse écrite avec des `{{…}}` (fractions `\\dfrac`, `%`) ; avec `x`,
    valeur de l'expression en x (écriture `{{m}}x{{p;+}}`)."""
    def remplacer(m):
        contenu = m.group(1).strip()
        base, _, modif = contenu.partition(';')
        if base.startswith('eval:'):
            val = _evaluer(base[5:], valeurs)
        else:
            val = valeurs[base]
        if modif == '+':
            return '+(%r)' % val
        return '(%r)' % val
    texte = re.sub(r'\{\{(.*?)\}\}', remplacer, modele)
    texte = texte.replace('\\%', '').replace('%', '').replace('{,}', '.')
    texte = re.sub(r'\\dfrac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    texte = texte.replace(')x', ')*x')
    return float(eval(texte, {'__builtins__': {}}, {'x': x}))


def _valeur(modele, valeurs, mode):
    if mode == 'expr':
        return tuple(round(_nombre(modele, valeurs, x), 9) for x in (0, 1, 2))
    return round(_nombre(modele, valeurs), 9)


def verifier(nom, v, mode='nombre', entiere=False):
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    total = 0
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if not all(_evaluer(c, valeurs) for c in v['conditions']):
            continue
        total += 1
        if mode == 'aucun':
            continue
        for i, b in enumerate(v['blanks']):
            bonne = _valeur(b['expectedAnswer'], valeurs, mode)
            if entiere and mode == 'nombre' and abs(bonne - round(bonne)) > 1e-9:
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for er in b.get('expectedErrors', []):
                val = _valeur(er['answer'], valeurs, mode)
                if val == bonne:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {er["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if val in vus:
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


def ajouter(court, variations, specs, modes=None, entieres=()):
    modes = modes or {}
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j + 1}', v, modes.get(j, 'nombre'), entiere=j in entieres)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


def tex(q):
    """Écriture LaTeX d'un rationnel (entier ou \\frac)"""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ('-' if q < 0 else '') + '\\frac{%d}{%d}' % (abs(q.numerator), q.denominator)


def dec(q):
    """Écriture décimale d'un rationnel à développement fini (virgule à l'écran, point saisi)"""
    return str(float(q))


# =============================================================================================
# cc88ebd3 — 2-491, images lues sur une courbe. P1.
# =============================================================================================
# f(x) = k + c ((x − h)³ − m (x − h)), définie sur [h − 2 ; h + 2], points entiers ; fenêtre
# [h − 3 ; h + 3] × [k − 5 ; k + 5] (|image − k| ≤ 4 pour m = 2 ou 3).

def f3(h, k, c, m, x):
    return k + c * ((x - h) ** 3 - m * (x - h))


def courbe_cubique(points=''):
    return ('```courbe\n'
            'x: {{eval:(h)-3}} ; {{eval:(h)+3}}\n'
            'y: {{eval:(k)-5}} ; {{eval:(k)+5}}\n'
            'grille: 1 ; 1\n'
            'f(x) = {{k}}+({{c}})*((x-({{h}}))^3-({{m}})*(x-({{h}}))) '
            'sur [{{eval:(h)-2}} ; {{eval:(h)+2}}]   bleu   nom=C_f\n'
            + points +
            'taille: moyenne\n'
            'description: Courbe d\'une fonction f.\n'
            '```')


DOMAINE_P1 = 'définie sur $\\left[{{eval:(h)-2}}\\,;{{eval:(h)+2}}\\right]$.'
VARS_CUBIQUE = [var('h', '-1..1'), var('k', '-2..2'), var('c', '1|-1'), var('m', '2|3')]
YF = '(k)+(c)*((%s)^3-(m)*(%s))'

# --- v3 : image d'un entier -------------------------------------------------------------------

MSG_P1_1 = ('Tu as donné l\'abscisse du point : l\'image est son ordonnée, qu\'on lit sur l\'axe '
            'vertical.')
MSG_P1_2 = ('Tu as lu la bonne valeur mais pas son signe : regarde si le point est au-dessus ou '
            'au-dessous de l\'axe des abscisses.')
MSG_P1_3 = ('Tu as lu l\'ordonnée d\'un point voisin : pars bien de l\'abscisse demandée, puis monte '
            'ou descends jusqu\'à la courbe.')

P1_IMAGE = variation(
    'La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$ ' + DOMAINE_P1 + '\n\n'
    + courbe_cubique() + '\n\nDétermine graphiquement l\'image de ${{x0}}$ par $f$.\n\n$f({{x0}})=?$',
    VARS_CUBIQUE + [
        var('u', '-2..2'), var('x0', 'eval:(h)+(u)'), var('y0', 'eval:' + YF % ('u', 'u')),
        var('ng', 'eval:-(y0)'), var('uv', 'eval:(u)+1-2*max(0,(u)-1)'),
        var('yv', 'eval:' + YF % ('uv', 'uv'))],
    [case('{{y0}}', [
        erreur('{{x0}}', MSG_P1_1, 'Abscisse recopiée'),
        erreur('{{ng}}', MSG_P1_2, 'Signe perdu'),
        erreur('{{yv}}', MSG_P1_3, 'Image du nombre voisin'),
    ])],
    [
        'On part de ${{x0}}$ sur l\'axe des abscisses, on va verticalement jusqu\'à $\\mathcal{C}_f$ '
        '(point $M$), puis horizontalement jusqu\'à l\'axe des ordonnées : l\'image est l\'**ordonnée** '
        'de $M$.',
        courbe_cubique('points: M({{x0}} ; {{y0}}), M\'({{x0}} ; 0){{if:x0==0| |, M\'\'(0 ; {{y0}})}}\n'),
        'Le point de $\\mathcal{C}_f$ d\'abscisse ${{x0}}$ est $M({{x0}}\\,;{{y0}})$ : '
        '$f({{x0}})=' + couleur('{{y0}}') + '$.',
    ],
    'Place-toi sur l\'axe horizontal à l\'abscisse demandée, puis rejoins la courbe en suivant la '
    'verticale : que lis-tu à la hauteur du point ?',
    ['y0 != 0', 'x0 != y0'] + distincts(['y0', 'x0', 'ng', 'yv'])[1:],
)
# distincts(...)[1:] : y0 != x0 est déjà là, on écarte la paire redondante


def p1_exemple(h, k, c, m, u):
    x0 = h + u
    uv = u + 1 - 2 * max(0, u - 1)
    return {'h': h, 'k': k, 'c': c, 'm': m, 'u': u}, x0, f3(h, k, c, m, x0), f3(h, k, c, m, h + uv)


def specs_p1_image():
    out = []
    for (h, k, c, m, u), nom in [((0, 0, 1, 2, 2), 'f(2) = 4'), ((1, -1, -1, 3, -1), 'f(0) = −3')]:
        v, x0, y0, yv = p1_exemple(h, k, c, m, u)
        out += [
            spec('Cubique : %s' % nom, 0, v, 'correct', [str(y0)]),
            spec('Cubique : %s, erreur abscisse recopiée (%d)' % (nom, x0), 0, v, 'incorrect',
                 [str(x0)], MSG_P1_1),
            spec('Cubique : %s, erreur signe perdu (%d)' % (nom, -y0), 0, v, 'incorrect',
                 [str(-y0)], MSG_P1_2),
            spec('Cubique : %s, erreur image du nombre voisin (%d)' % (nom, yv), 0, v, 'incorrect',
                 [str(yv)], MSG_P1_3),
        ]
    v, x0, y0, yv = p1_exemple(0, 0, 1, 2, 2)
    out += [
        spec('Cubique : f(2) = 4 saisi 4,0 : ½ point', 0, v, 'unoptimal_form', ['4{,}0'], None,
             ['zeros']),
        spec('Cubique : f(2) = 4 saisi 4.0 : ½ point', 0, v, 'unoptimal_form', ['4.0'], None,
             ['zeros']),
    ]
    v, x0, y0, yv = p1_exemple(-1, 2, 1, 3, 1)
    out.append(spec('Cubique : f(0) lu sur la courbe décalée à gauche', 0, v, 'correct', [str(y0)]))
    return out


# --- v4 : la phrase juste -------------------------------------------------------------------------

_PH0 = ['${{b}}$ est l\'image de ${{a}}$ par $f$.', '${{a}}$ est l\'image de ${{b}}$ par $f$.',
        '${{b}}$ est un antécédent de ${{a}}$ par $f$.', '${{b}}$ est l\'abscisse du point $A$.']
_PH1 = ['${{a}}$ est un antécédent de ${{b}}$ par $f$.', '${{b}}$ est un antécédent de ${{a}}$ par $f$.',
        '${{a}}$ est l\'image de ${{b}}$ par $f$.', '${{a}}$ est l\'ordonnée du point $A$.']

P1_PHRASE = variation(
    'La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$ ' + DOMAINE_P1
    + ' Le point $A$ est un point de $\\mathcal{C}_f$.\n\n'
    + courbe_cubique('points: A({{a}} ; {{b}})\n')
    + '\n\nQuelle phrase est juste ?\n\n```choix\n'
    + ''.join('- {{if:s==0|%s|%s}}\n' % (_PH0[j], _PH1[j]) for j in range(4)) + '```',
    VARS_CUBIQUE + [
        var('u', '-2..2'), var('s', '0|1'), var('a', 'eval:(h)+(u)'), var('b', 'eval:' + YF % ('u', 'u')),
        var('fb', 'eval:(k)+(c)*(((b)-(h))^3-(m)*((b)-(h)))')],
    [case('0')],
    [
        'Lis les coordonnées de $A$ : son abscisse est ${{a}}$ et son ordonnée est ${{b}}$, donc '
        '$f({{a}})={{b}}$.',
        courbe_cubique('points: A({{a}} ; {{b}}){{if:b==0| |, A\'({{a}} ; 0)}}{{if:a==0| |, A\'\'(0 ; {{b}})}}\n'),
        'L\'**image** de ${{a}}$ est ${{b}}$ ; ${{a}}$ est un **antécédent** de ${{b}}$. La phrase juste '
        'est : {{if:s==0|« ${{b}}$ est l\'image de ${{a}}$ par $f$ ».|« ${{a}}$ est un antécédent de '
        '${{b}}$ par $f$ ».}}',
    ],
    'L\'image d\'un nombre est l\'ordonnée du point de la courbe qui a ce nombre pour abscisse ; '
    'un antécédent est une abscisse.',
    ['b != a', 'fb != a'],
)


def specs_p1_phrase():
    out = []
    v0 = {'h': 0, 'k': 0, 'c': 1, 'm': 2, 'u': 2}   # A(2 ; 4), f(4) = 56
    for s, ok, faux in [(0, '${{b}}$ est l\'image de ${{a}}$', ['l\'image de ${{b}}$', 'antécédent de ${{a}}$', 'abscisse']),
                        (1, 'antécédent', ['antécédent de ${{a}}$', 'l\'image', 'ordonnée'])]:
        v = dict(v0, s=s)
        out.append(spec('Phrase juste, s = %d : A(2 ; 4)' % s, 0, v, 'correct', ['0']))
        for j in (1, 2, 3):
            out.append(spec('Phrase fausse n° %d, s = %d : refusée' % (j, s), 0, v, 'incorrect', [str(j)]))
    v = {'h': 1, 'k': -1, 'c': -1, 'm': 3, 'u': -2, 's': 0}   # A(-1 ; f(-1))
    out.append(spec('Phrase juste, A de coordonnées négatives', 0, v, 'correct', ['0']))
    out.append(spec('Phrase fausse (image et antécédent échangés), A de coordonnées négatives', 0, v,
                    'incorrect', ['1']))
    return out


# --- v5 : f(a) + f(b), f(a) − f(b), f(a) × f(b) --------------------------------------------------------

MSG_P1_4 = ('Tu as calculé avec les abscisses des points : il faut utiliser leurs images, c\'est-à-dire '
            'leurs ordonnées.')
MSG_P1_5 = ('Une des deux images est négative : garde son signe dans le calcul, en l\'écrivant entre '
            'parenthèses.')
MSG_P1_6 = 'Relis l\'énoncé : ce n\'est pas la bonne opération entre les deux images.'

OPS = ['{}+{}', '{}-{}', '{}*{}']


def op_str(noms):
    return [t.format(*noms) for t in OPS]


P1_DEUX_IMAGES = variation(
    'La courbe $\\mathcal{C}_f$ ci-dessous représente une fonction $f$ ' + DOMAINE_P1 + '\n\n'
    + courbe_cubique() + '\n\nDétermine graphiquement '
    '${{if:o==0|f({{a}})+f({{b}})|{{if:o==1|f({{a}})-f({{b}})|f({{a}})\\times f({{b}})}}}}$.\n\n'
    '${{if:o==0|f({{a}})+f({{b}})|{{if:o==1|f({{a}})-f({{b}})|f({{a}})\\times f({{b}})}}}}=?$',
    VARS_CUBIQUE + [
        var('ua', '-2..2'), var('ub', '-2..2'), var('o', '0..2'),
        var('a', 'eval:(h)+(ua)'), var('b', 'eval:(h)+(ub)'),
        var('ya', 'eval:' + YF % ('ua', 'ua')), var('yb', 'eval:' + YF % ('ub', 'ub')),
        var('r', choisir('o', op_str(['(ya)', '(yb)']))),
        var('e1', choisir('o', op_str(['(a)', '(b)']))),
        var('e2', choisir('o', op_str(['abs(ya)', 'abs(yb)']))),
        var('e3', choisir('o', ['(ya)-(yb)', '(ya)+(yb)', '(ya)+(yb)']))],
    [case('{{r}}', [
        erreur('{{e1}}', MSG_P1_4, 'Abscisses utilisées au lieu des images'),
        erreur('{{e2}}', MSG_P1_5, 'Signe d\'une image perdu'),
        erreur('{{e3}}', MSG_P1_6, 'Mauvaise opération'),
    ])],
    [
        'On lit chaque image sur la courbe : on part de l\'abscisse, on rejoint la courbe, puis '
        'l\'axe des ordonnées. $f({{a}})={{ya}}$ et $f({{b}})={{yb}}$.',
        courbe_cubique('points: A({{a}} ; {{ya}}), B({{b}} ; {{yb}})\n'),
        '${{if:o==0|f({{a}})+f({{b}})={{ya}}+{{eval:yb;()}}|{{if:o==1|f({{a}})-f({{b}})={{ya}}-{{eval:yb;()}}|'
        'f({{a}})\\times f({{b}})={{ya}}\\times{{eval:yb;()}}}}}}=' + couleur('{{r}}') + '$.',
    ],
    'Lis d\'abord chacune des deux images séparément, puis fais le calcul demandé en écrivant les '
    'nombres négatifs entre parenthèses.',
    ['ya*yb < 0', 'ua != ub'] + distincts(['r', 'e1', 'e2', 'e3']),
)


def _ops_p1(o, h, k, c, m, ua, ub):
    a, b = h + ua, h + ub
    ya, yb = f3(h, k, c, m, a), f3(h, k, c, m, b)
    fonc = [lambda x, y: x + y, lambda x, y: x - y, lambda x, y: x * y]
    return (a, b, ya, yb, fonc[o](ya, yb), fonc[o](a, b), fonc[o](abs(ya), abs(yb)),
            [ya - yb, ya + yb, ya + yb][o])


def _tirage_p1_valide(o, h, k, c, m, ua, ub):
    if ua == ub:
        return False
    a, b, ya, yb, r, e1, e2, e3 = _ops_p1(o, h, k, c, m, ua, ub)
    return ya * yb < 0 and len({r, e1, e2, e3}) == 4


def specs_p1_deux():
    out = []
    ops = ['somme', 'différence', 'produit']
    # un tirage (h, k, c, m, ua, ub) valable pour les trois opérations, au repos pour les erreurs
    choix = next(t for t in itertools.product((0, 1, -1), (0, -1, 2, 1, -2), (1, -1), (2, 3),
                                              (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2))
                 if all(_tirage_p1_valide(o, *t) for o in range(3)))
    autre = (0, 0, 1, 2, -2, -1)   # tirage où l'on ne teste que la bonne réponse
    for o, tir in [(o, tt) for tt in (choix, autre) for o in range(3)]:
        h, k, c, m, ua, ub = tir
        a, b, ya, yb, r, e1, e2, e3 = _ops_p1(o, *tir)
        assert ya * yb < 0, tir
        v = {'h': h, 'k': k, 'c': c, 'm': m, 'ua': ua, 'ub': ub, 'o': o}
        nom = '%s, f(%d) = %d et f(%d) = %d' % (ops[o], a, ya, b, yb)
        out.append(spec('Deux images : %s = %d' % (nom, r), 0, v, 'correct', [str(r)]))
        if tir == choix:
            out += [
                spec('Deux images, erreur abscisses (%d) : %s' % (e1, ops[o]), 0, v, 'incorrect',
                     [str(e1)], MSG_P1_4),
                spec('Deux images, erreur signe perdu (%d) : %s' % (e2, ops[o]), 0, v, 'incorrect',
                     [str(e2)], MSG_P1_5),
                spec('Deux images, erreur opération (%d) : %s' % (e3, ops[o]), 0, v, 'incorrect',
                     [str(e3)], MSG_P1_6),
            ]
    return out


# =============================================================================================
# 15ddcc75 — 3-066, image par une fonction affine. P2.
# =============================================================================================

MSG_P2_1 = ('Tu as appliqué $f$ à la combinaison des deux nombres : calcule d\'abord chaque image '
            'séparément, puis combine les deux résultats.')
MSG_P2_2 = ('Vérifie le terme constant : il fait partie de chaque image, et le signe moins devant '
            'une image s\'applique à toute l\'image.')
MSG_P2_3 = 'Ce n\'est pas l\'opération demandée : relis l\'énoncé (somme, différence ou double).'

FC = '((a)*(c)+(b))'
FD = '((a)*(d)+(b))'

P2_COMBINEES = variation(
    'On considère la fonction affine $f : x \\mapsto {{a}}x{{eval:b;+}}$.\n\n'
    '{{if:o==0|Calcule $f({{c}})+f({{d}})$.|{{if:o==1|Calcule $f({{c}})-f({{d}})$.|Calcule $2f({{c}})$.}}}}\n\n'
    '${{if:o==0|f({{c}})+f({{d}})|{{if:o==1|f({{c}})-f({{d}})|2f({{c}})}}}}=?$',
    [var('a', '2..9;±'), var('b', '1..9;±'), var('c', '1..4'), var('d', '-5..-1'), var('o', '0..2'),
     var('r', choisir('o', [FC + '+' + FD, FC + '-' + FD, '2*' + FC])),
     var('ea', choisir('o', ['(a)*((c)+(d))+(b)', '(a)*((c)-(d))+(b)', '(a)*(2*(c))+(b)'])),
     var('eb', choisir('o', ['(a)*((c)+(d))', '(a)*((c)-(d))+2*(b)', '2*(a)*(c)'])),
     var('ec', choisir('o', [FC + '*' + FD, FC + '+' + FD, FC + '*' + FC]))],
    [case('{{r}}', [
        erreur('{{ea}}', MSG_P2_1, 'f de la combinaison des nombres'),
        erreur('{{eb}}', MSG_P2_2, 'Terme constant mal traité'),
        erreur('{{ec}}', MSG_P2_3, 'Mauvaise opération'),
    ])],
    [
        'On calcule {{if:o==2|l\'image|chaque image}} : $f({{c}})={{a}}\\times{{eval:c;()}}{{eval:b;+}}='
        '{{eval:(a)*(c)+(b)}}${{if:o==2| | et $f({{d}})={{a}}\\times{{eval:d;()}}{{eval:b;+}}='
        '{{eval:(a)*(d)+(b)}}$}}.',
        '${{if:o==0|f({{c}})+f({{d}})={{eval:(a)*(c)+(b)}}+{{eval:(a)*(d)+(b);()}}|'
        '{{if:o==1|f({{c}})-f({{d}})={{eval:(a)*(c)+(b)}}-{{eval:(a)*(d)+(b);()}}|'
        '2f({{c}})=2\\times{{eval:(a)*(c)+(b);()}}}}}}=' + couleur('{{r}}') + '$.',
    ],
    'Calcule chaque image séparément, en remplaçant $x$ par le nombre (entre parenthèses s\'il est '
    'négatif), puis combine les deux résultats.',
    distincts(['r', 'ea', 'eb', 'ec']),
)


def specs_p2_combinees():
    out = []
    for o, a, b, c, d in [(0, 3, -4, 1, -2), (1, 3, -4, 1, -2), (2, 3, -4, 1, -2), (0, -2, 5, 2, -3),
                          (1, -5, 7, 3, -1), (2, -2, 5, 2, -3)]:
        fc, fd = a * c + b, a * d + b
        r = [fc + fd, fc - fd, 2 * fc][o]
        ea = [a * (c + d) + b, a * (c - d) + b, a * 2 * c + b][o]
        eb = [a * (c + d), a * (c - d) + 2 * b, 2 * a * c][o]
        ec = [fc * fd, fc + fd, fc * fc][o]
        v = {'a': a, 'b': b, 'c': c, 'd': d, 'o': o}
        nom = ['f(%d) + f(%d)' % (c, d), 'f(%d) − f(%d)' % (c, d), '2f(%d)' % c][o]
        out.append(spec('%s pour %dx %+d = %d' % (nom, a, b, r), 0, v, 'correct', [str(r)]))
        if (a, c) == (3, 1):
            out += [
                spec('%s, erreur f de la combinaison (%d)' % (nom, ea), 0, v, 'incorrect', [str(ea)], MSG_P2_1),
                spec('%s, erreur terme constant (%d)' % (nom, eb), 0, v, 'incorrect', [str(eb)], MSG_P2_2),
                spec('%s, erreur opération (%d)' % (nom, ec), 0, v, 'incorrect', [str(ec)], MSG_P2_3),
            ]
    return out


P2_B_INCONNU = variation(
    'On sait que $f$ est une fonction affine de la forme $f(x)={{a}}x+b$, où $b$ est un nombre '
    'inconnu, et que $f({{c}})={{y}}$.\n\nCalcule $f({{d}})$.\n\n$f({{d}})=?$',
    [var('a', '2..6;±'), var('b', '1..9;±'), var('c', '1..3;±'), var('d', '-5..5'),
     var('y', 'eval:(a)*(c)+(b)'),
     var('r', 'eval:(a)*(d)+(b)'), var('ea', 'eval:(a)*(d)'),
     var('eb', 'eval:(a)*(d)+(y)+(a)*(c)'), var('ec', 'eval:(a)*(d)+(y)')],
    [case('{{r}}', [
        erreur('{{ea}}', 'Tu as oublié le terme constant $b$ : il faut l\'ajouter au produit de '
               '${{a}}$ par ${{d}}$.', 'Terme constant b oublié'),
        erreur('{{eb}}', 'Pour trouver $b$, on retranche à ${{y}}$ le produit de ${{a}}$ par ${{c}}$ : '
               'on ne l\'ajoute pas.', 'Mauvais signe pour b'),
        erreur('{{ec}}', 'Tu as pris ${{y}}$ pour la valeur de $b$ : ${{y}}$ est l\'image de ${{c}}$ par $f$, il '
               'faut encore enlever le produit de ${{a}}$ par ${{c}}$.', 'f(c) pris pour b'),
    ])],
    [
        'Comme $f({{c}})={{y}}$ : ${{a}}\\times{{eval:c;()}}+b={{y}}$, donc $b={{y}}-{{eval:(a)*(c);()}}={{b}}$.',
        '$f(x)={{a}}x{{eval:b;+}}$, donc $f({{d}})={{a}}\\times{{eval:d;()}}{{eval:b;+}}=' + couleur('{{r}}') + '$.',
    ],
    'Remplace $x$ par ${{c}}$ dans ${{a}}x+b$ et utilise $f({{c}})={{y}}$ : tu obtiens une équation '
    'dont l\'inconnue est $b$.',
    ['d != c', 'y != 0', 'ea != r', 'ea != eb', 'ea != ec', 'eb != ec', 'eb != r', 'ec != r'],
)


def specs_p2_b_inconnu():
    out = []
    for a, b, c, d in [(3, -4, 2, -1), (-2, 5, -1, 3), (5, 2, 1, 4)]:
        y = a * c + b
        r = a * d + b
        ea, eb, ec = a * d, a * d + y + a * c, a * d + y
        v = {'a': a, 'b': b, 'c': c, 'd': d}
        nom = 'f(x) = %dx + b, f(%d) = %d' % (a, c, y)
        out.append(spec('%s : f(%d) = %d' % (nom, d, r), 1, v, 'correct', [str(r)]))
        if a == 3:
            out += [
                spec('%s : erreur b oublié (%d)' % (nom, ea), 1, v, 'incorrect', [str(ea)],
                     'Tu as oublié le terme constant $b$ : il faut l\'ajouter au produit de $%d$ par $%d$.' % (a, d)),
                spec('%s : erreur mauvais signe pour b (%d)' % (nom, eb), 1, v, 'incorrect', [str(eb)],
                     'Pour trouver $b$, on retranche à $%d$ le produit de $%d$ par $%d$ : on ne l\'ajoute pas.' % (y, a, c)),
                spec('%s : erreur f(c) pris pour b (%d)' % (nom, ec), 1, v, 'incorrect', [str(ec)],
                     'Tu as pris $%d$ pour la valeur de $b$ : $%d$ est l\'image de $%d$ par $f$, il faut encore enlever le produit de $%d$ par $%d$.' % (y, y, c, a, c)),
            ]
    return out


# =============================================================================================
# ddc60d24 — 2-447, coordonnées d'un point de la courbe. P3.
# =============================================================================================

MSG_P3_1 = ('Un point de l\'axe des abscisses a pour ordonnée $0$ : $0$ n\'est pas son abscisse, '
            'on la trouve en cherchant pour quel $x$ la fonction s\'annule.')
MSG_P3_2 = ('Attention au signe : on isole $x$ en passant le terme constant de l\'autre côté, '
            'il change de signe.')
MSG_P3_3 = 'Tu as inversé le quotient : on divise le terme constant par le coefficient de $x$.'
MSG_P3_4 = ('Ce point est sur l\'axe des abscisses : son ordonnée vaut $0$. L\'ordonnée à l\'origine '
            'est celle du point de l\'axe des ordonnées.')
MSG_P3_5 = ('Tu as recopié l\'abscisse : un point de l\'axe des abscisses a une ordonnée nulle.')

P3_AXE = variation(
    'On considère la fonction $f$ définie sur $\\mathbb{R}$ par $f(x)={{m}}x{{p;+}}$, et sa courbe '
    'représentative $\\mathcal{C}_f$.\n\nLa droite $\\mathcal{C}_f$ coupe l\'axe des abscisses au point '
    '$B$. Donne les coordonnées de $B$.\n\n$B(?\\,;\\,?)$',
    [var('m', '1..4;±'), var('p', '1..9;±'), var('xb', 'eval:-(p)/(m)'), var('e1', 'eval:(p)/(m)'),
     var('e2', 'eval:-(m)/(p)')],
    [
        case('{{xb}}', [
            erreur('0', MSG_P3_1, 'Abscisse 0 (axe des ordonnées)'),
            erreur('{{e1}}', MSG_P3_2, 'Signe perdu'),
            erreur('{{e2}}', MSG_P3_3, 'Quotient inversé'),
        ]),
        case('0', [
            erreur('{{p}}', MSG_P3_4, 'Ordonnée à l\'origine'),
            erreur('{{xb}}', MSG_P3_5, 'Abscisse recopiée'),
        ]),
    ],
    [
        'Un point de l\'axe des abscisses a pour ordonnée $0$ : son abscisse $x$ vérifie $f(x)=0$.',
        '$${{m}}x{{p;+}}=0\\iff\\ {{if:m==1||{{if:m==-1|-|{{m}}}}x={{eval:-(p)}}\\iff\\ }}x=' + couleur('{{xb}}') + '$$',
        'Le point $B$ a pour coordonnées $B\\left(' + couleur('{{xb}}') + '\\,;\\,' + couleur('0') + '\\right)$.',
    ],
    'Un point de l\'axe des abscisses a une ordonnée particulière : écris l\'équation que doit vérifier '
    'son abscisse, puis résous-la.',
    ['mod(2*(p), abs(m)) == 0', 'abs(m) != abs(p)'] + ['xb != e1', 'xb != e2', 'e1 != e2', 'xb != p'],
)


def specs_p3_axe():
    out = []
    for m, p in [(2, 3), (-3, 6), (4, -6), (-2, -5)]:
        xb = Fraction(-p, m)
        v = {'m': m, 'p': p}
        nom = 'y = %dx %+d' % (m, p)
        out.append(spec('%s coupe l\'axe des abscisses en (%s ; 0)' % (nom, tex(xb)), 0, v, 'correct',
                        [tex(xb), '0']))
        if m in (2, -3):
            if xb.denominator != 1:
                out.append(spec('%s : abscisse en décimal' % nom, 0, v, 'correct', [dec(xb), '0']))
            out += [
                spec('%s : erreur abscisse 0' % nom, 0, v, 'incorrect', ['0', '0'], MSG_P3_1),
                spec('%s : erreur signe perdu (%s)' % (nom, tex(-xb)), 0, v, 'incorrect', [tex(-xb), '0'], MSG_P3_2),
                spec('%s : erreur quotient inversé (%s)' % (nom, tex(Fraction(-m, p))), 0, v, 'incorrect',
                     [tex(Fraction(-m, p)), '0'], MSG_P3_3),
                spec('%s : erreur ordonnée p (%d)' % (nom, p), 0, v, 'incorrect', [tex(xb), str(p)], MSG_P3_4),
                spec('%s : erreur ordonnée = abscisse' % nom, 0, v, 'incorrect', [tex(xb), tex(xb)], MSG_P3_5),
            ]
    out.append(spec('Couple écrit à l\'envers (0 ; abscisse)', 0, {'m': 2, 'p': 3}, 'incorrect',
                    ['0', '-\\frac{3}{2}']))
    return out


MSG_P3_6 = ('Un carré n\'est jamais négatif : calcule $x^2$ avant de multiplier par le coefficient '
            'de $x^2$.')
MSG_P3_7 = ('Le carré d\'une fraction porte sur son numérateur et sur son dénominateur : élève les '
            'deux au carré.')
MSG_P3_8 = ('Dans le terme en $x^2$, seul $x$ est au carré : calcule $x^2$, puis multiplie par le '
            'coefficient.')

XQ = '((sg)*(p)/(q))'

P3_TRINOME = variation(
    'On considère la fonction $f$ définie sur $\\mathbb{R}$ par $f(x)={{a}}x^2{{b;+}}x{{c;+}}$, et sa courbe '
    'représentative $\\mathcal{C}_f$.\n\nLe point $A$ de $\\mathcal{C}_f$ a pour abscisse '
    '${{if:s==1|-|}}\\dfrac{ {{p}} }{ {{q}} }$. Calcule son ordonnée, en valeur exacte.\n\n$y_A=?$',
    [var('a', '2..3;±'), var('b', '1..5;±'), var('c', '1..9;±'), var('s', '0|1'),
     var('sg', 'eval:1-2*(s)'), var('q', '2|4'), var('p', '1|3|5|7'),
     var('r', 'eval:(a)*%s^2+(b)*%s+(c)' % (XQ, XQ)),
     var('e1', 'eval:-(a)*%s^2+(b)*%s+(c)' % (XQ, XQ)),
     var('e2', 'eval:(a)*(p)^2/(q)+(b)*%s+(c)' % XQ),
     var('e3', 'eval:((a)*%s)^2+(b)*%s+(c)' % (XQ, XQ))],
    [case('{{r}}', [
        erreur('{{e1}}', MSG_P3_6, 'Carré compté négatif'),
        erreur('{{e2}}', MSG_P3_7, 'Dénominateur oublié dans le carré'),
        erreur('{{e3}}', MSG_P3_8, '(ax)² au lieu de ax²'),
    ])],
    [
        '$A$ est sur $\\mathcal{C}_f$ : son ordonnée est l\'image de son abscisse, $y_A=f\\left({{if:s==1|-|}}'
        '\\dfrac{ {{p}} }{ {{q}} }\\right)$.',
        'On calcule d\'abord le carré : $\\left({{if:s==1|-|}}\\dfrac{ {{p}} }{ {{q}} }\\right)^2=\\dfrac{ {{eval:(p)^2}} }'
        '{ {{eval:(q)^2}} }${{if:s==1| ; il est positif, même si l\'abscisse est négative|}}.',
        '$$y_A={{a}}\\times\\dfrac{ {{eval:(p)^2}} }{ {{eval:(q)^2}} }{{b;+}}\\times\\left({{if:s==1|-|}}'
        '\\dfrac{ {{p}} }{ {{q}} }\\right){{c;+}}=' + couleur('{{r}}') + '$$',
    ],
    'Calcule d\'abord $x^2$ (le carré d\'une fraction se calcule au numérateur et au dénominateur), '
    'puis multiplie par ${{a}}$ ; ajoute ensuite les deux autres termes en réduisant au même dénominateur.',
    ['r != e1', 'r != e2', 'r != e3', 'e1 != e2', 'e1 != e3', 'e2 != e3'],
)


def specs_p3_trinome():
    out = []
    for a, b, c, s, p, q in [(2, 5, 8, 1, 5, 4), (-2, 3, -1, 0, 3, 2), (-3, -4, 5, 1, 1, 2),
                             (3, 2, -7, 0, 7, 4)]:
        x = Fraction((1 - 2 * s) * p, q)
        r = a * x * x + b * x + c
        e1 = -a * x * x + b * x + c
        e2 = Fraction(a * p * p, q) + b * x + c
        e3 = (a * x) ** 2 + b * x + c
        assert len({r, e1, e2, e3}) == 4, (a, b, c, s, p, q)
        v = {'a': a, 'b': b, 'c': c, 's': s, 'p': p, 'q': q}
        nom = '%dx² %+dx %+d en %s' % (a, b, c, tex(x))
        out.append(spec('%s : %s' % (nom, tex(r)), 1, v, 'correct', [tex(r)]))
        if (a, s) == (2, 1) or (a, s) == (-2, 0):
            if r.denominator != 1:
                out.append(spec('%s : écriture décimale' % nom, 1, v, 'correct', [dec(r)]))
            out += [
                spec('%s : erreur carré négatif (%s)' % (nom, tex(e1)), 1, v, 'incorrect', [tex(e1)], MSG_P3_6),
                spec('%s : erreur dénominateur oublié (%s)' % (nom, tex(e2)), 1, v, 'incorrect', [tex(e2)], MSG_P3_7),
                spec('%s : erreur (ax)² (%s)' % (nom, tex(e3)), 1, v, 'incorrect', [tex(e3)], MSG_P3_8),
            ]
    return out


# =============================================================================================
# 0d43f797 — 3-044, reconnaître une fonction affine. P4.
# =============================================================================================
# Variables a et b : celles de `shared` (1..9;±). Case choix : 0 = Oui, 1 = Non.

CHOIX_OUI_NON = '\n\n```choix\nmelanger: non\n- Oui\n- Non\n```'

P4_DEVELOPPEMENT = variation(
    'Cette fonction est-elle une fonction affine ?\n\n$$f(x)={{if:s==0|(x{{a;+}})^2-x^2|'
    '(x{{a;+}})(x{{eval:-(a);+}})-x^2}}$$' + CHOIX_OUI_NON,
    [var('s', '0|1')],
    [case('0')],
    [
        '{{solution:html}}, $f$ est une fonction affine : après développement, '
        '{{if:s==0|$f(x)=x^2{{eval:2*(a);+}}x{{eval:(a)^2;+}}-x^2={{eval:2*(a)}}x{{eval:(a)^2;+}}$, '
        'de la forme $ax+b$ avec $a={{eval:2*(a)}}$ et $b={{eval:(a)^2}}$.|'
        '$f(x)=x^2{{eval:-((a)^2);+}}-x^2={{eval:-((a)^2)}}$, de la forme $ax+b$ avec $a=0$ et '
        '$b={{eval:-((a)^2)}}$ : c\'est une fonction constante, donc affine.}}',
    ],
    'Développe l\'expression et réduis-la : que devient le terme en $x^2$ ?',
)

P4_RACINE = variation(
    'Cette fonction est-elle une fonction affine ?\n\n$$f(x)={{if:s==0|\\sqrt{ {{r}} }x{{b;+}}|'
    '\\dfrac{x}{\\sqrt{ {{r}} }}}}$$' + CHOIX_OUI_NON,
    [var('s', '0|1'), var('r', '2|3|5|7')],
    [case('0')],
    [
        '{{solution:html}}, $f$ est une fonction affine : '
        '{{if:s==0|$f(x)=\\sqrt{ {{r}} }\\times x{{b;+}}$ est de la forme $ax+b$ avec $a=\\sqrt{ {{r}} }$ '
        '(un nombre, même s\'il n\'est pas décimal) et $b={{b}}$.|'
        '$f(x)=\\dfrac{1}{\\sqrt{ {{r}} }}\\times x$ est de la forme $ax+b$ avec $a=\\dfrac{1}{\\sqrt{ {{r}} }}$ '
        'et $b=0$.}}',
    ],
    'Dans $ax+b$, les nombres $a$ et $b$ n\'ont pas besoin d\'être décimaux : une racine carrée est un '
    'nombre comme un autre.',
)

P4_QUOTIENT = variation(
    'Cette fonction est-elle une fonction affine ?\n\n$$f(x)=\\dfrac{ {{a}}x{{b;+}} }{x}$$' + CHOIX_OUI_NON,
    [],
    [case('1')],
    [
        '{{solution:html}}, $f$ n\'est pas une fonction affine : pour $x\\neq0$, '
        '$f(x)=\\dfrac{ {{a}}x }{x}+\\dfrac{ {{b}} }{x}={{a}}+\\dfrac{ {{b}} }{x}$, '
        'ce n\'est pas de la forme $ax+b$ (il reste un terme en $\\dfrac{1}{x}$).',
    ],
    'Sépare le quotient en deux termes, puis simplifie chacun : reste-t-il un terme en $x$ ?',
)


def specs_p4():
    out = []
    for s, a, b in [(0, 3, 2), (1, -2, 5), (0, -4, -1)]:
        out.append(spec('(x + a)² − x², s = %d : Oui' % s, 0, {'s': s, 'a': a, 'b': b}, 'correct', ['0']))
    out.append(spec('Forme développée : Non refusé', 0, {'s': 1, 'a': 2, 'b': 3}, 'incorrect', ['1']))
    out.append(spec('Forme développée (x + a)² − x² : Non refusé', 0, {'s': 0, 'a': 2, 'b': 3}, 'incorrect', ['1']))
    for s, r, b in [(0, 3, 4), (1, 5, -2), (0, 2, -3)]:
        out.append(spec('Racine, s = %d : Oui' % s, 1, {'s': s, 'r': r, 'a': 2, 'b': b}, 'correct', ['0']))
    out.append(spec('Racine : Non refusé (coefficient irrationnel)', 1, {'s': 0, 'r': 3, 'a': 2, 'b': 4}, 'incorrect', ['1']))
    out.append(spec('x/√r : Non refusé', 1, {'s': 1, 'r': 5, 'a': 2, 'b': 4}, 'incorrect', ['1']))
    for a, b in [(2, 3), (-4, 5), (3, -1)]:
        out.append(spec('(%dx %+d)/x : Non' % (a, b), 2, {'a': a, 'b': b}, 'correct', ['1']))
    out.append(spec('(ax + b)/x : Oui refusé', 2, {'a': 2, 'b': 3}, 'incorrect', ['0']))
    return out


# =============================================================================================
# 0612be84 — 3-041, reconnaître une fonction linéaire. P5.
# =============================================================================================


def nom_courbe(role):
    """Nom de la courbe de rôle `role` (0 : la bonne ; les autres tournent comme dans la v3)"""
    return ''.join('{{if:p==%d|d_%d|}}' % (j, (role + j) % 4 + 1) for j in range(4))


P5_CONSTANTE = variation(
    'Dans le repère ci-dessous, quel tracé représente une fonction **constante** ?\n\n'
    '```courbe\nx: -5 ; 5\ny: -5 ; 5\ngrille: 1 ; 1\n'
    'f(x) = {{k}}   bleu   nom=' + nom_courbe(0) + '\n'
    'g(x) = ({{m}})*x   rouge   nom=' + nom_courbe(1) + '\n'
    'h(x) = ({{c}})*x+({{b}})   vert   nom=' + nom_courbe(2) + '\n'
    'j(x) = 0.5*x^2-3   orange   nom=' + nom_courbe(3) + '\n'
    'taille: moyenne\ndescription: Quatre tracés : trois droites et une parabole, nommés d1 à d4.\n```\n\n\n\n'
    '```choix\n' + ''.join('- $' + nom_courbe(j) + '$\n' for j in range(4)) + '```',
    [var('k', '-2|-1|1|2|3'), var('m', '1|2|-1|-2'), var('c', '1|-1|2'), var('b', '2..3;±'),
     var('p', '0..3')],
    [case('0')],
    [
        'Une fonction **constante** prend la même valeur pour tous les $x$ : sa courbe est une '
        '**droite horizontale**.',
        '$\\textcolor{{{color:primary.0}}}{' + nom_courbe(0) + '}$ est une droite horizontale : c\'est elle.',
        '$' + nom_courbe(1) + '$ passe par l\'origine (fonction linéaire) et $' + nom_courbe(2)
        + '$ est une droite oblique (fonction affine non constante) ; $' + nom_courbe(3)
        + '$ n\'est pas une droite.',
    ],
    'Une fonction constante donne le même nombre pour toutes les valeurs de $x$ : à quoi ressemble '
    'sa courbe ?',
    ['c != m'],
)


def specs_p5():
    v = {'k': -2, 'm': 2, 'c': 1, 'b': 3, 'p': 1}
    return [
        spec('Constante : la droite horizontale', 0, v, 'correct', ['0']),
        spec('Erreur : la droite par l\'origine jugée constante', 0, v, 'incorrect', ['1']),
        spec('Erreur : la droite oblique jugée constante', 0, v, 'incorrect', ['2']),
        spec('Erreur : la parabole jugée constante', 0, v, 'incorrect', ['3']),
        spec('Constante, autre rotation des noms', 0, {'k': 3, 'm': -1, 'c': 2, 'b': -2, 'p': 3}, 'correct', ['0']),
    ]


# =============================================================================================
# 6e074f0e — 2-314, droite par deux points. P6.
# =============================================================================================
# f(x) = mx + p ; f(a) = b = ma + p et f(c) = d = mc + p. Erreurs : pente Δx/Δy (1/m), f(a) pris pour
# l'ordonnée à l'origine (mx + b), signe de la pente (−mx + b + ma).

P6_EXPRESSION = variation(
    'On sait que $f$ est une fonction affine telle que $f({{a}})={{b}}$ et $f({{c}})={{d}}$.\n\n'
    'Donne l\'expression de $f(x)$.\n\n$f(x)=?$',
    [var('m', '2..4;±'), var('p', '1..6;±'), var('a', '1..3;±'), var('dc', '1..3;±'),
     var('c', 'eval:(a)+(dc)'), var('b', 'eval:(m)*(a)+(p)'), var('d', 'eval:(m)*(c)+(p)'),
     var('p1', 'eval:(b)-(a)/(m)'), var('p3', 'eval:(b)+(m)*(a)')],
    [case('{{m}}x{{p;+}}', [
        erreur('{{eval:1/(m)}}x{{p1;+}}', 'Tu as inversé le quotient : la pente est la variation des images divisée '
               'par la variation des nombres.', 'Pente Δx/Δy'),
        erreur('{{m}}x{{b;+}}', 'Tu as pris ${{b}}$ pour l\'ordonnée à l\'origine : ${{b}}$ est '
               'l\'image de ${{a}}$, pas celle de $0$.', 'f(a) pris pour l\'ordonnée à l\'origine'),
        erreur('{{eval:-(m)}}x{{p3;+}}', 'Vérifie le signe de la pente : fais la différence dans le '
               'même ordre en haut et en bas.', 'Signe de la pente'),
    ], {'requiredForm': {'pattern': 'u*$x+v'}})],
    [
        'La pente est $m=\\dfrac{f({{c}})-f({{a}})}{ {{c}}-{{eval:a;()}} }=\\dfrac{ {{d}}-{{eval:b;()}} }'
        '{ {{eval:(c)-(a)}} }={{m}}$.',
        'Alors $f(x)={{m}}x+p$ et $f({{a}})={{b}}$ donne ${{m}}\\times{{eval:a;()}}+p={{b}}$, donc $p={{p}}$.',
        'Donc $f(x)=' + couleur('{{m}}x{{p;+}}') + '$.',
    ],
    'La pente est le quotient de la variation de $f(x)$ par la variation de $x$ ; l\'un des deux '
    'renseignements te donne ensuite l\'ordonnée à l\'origine.',
    ['a != 0', 'c != 0', 'c != a', 'b != 0', 'd != 0'] + ['p != b'],
)


def specs_p6():
    out = []
    for m, p, a, c in [(2, 3, 1, 3), (-3, 4, -2, 1), (4, -5, 2, -1)]:
        b, d = m * a + p, m * c + p
        v = {'m': m, 'p': p, 'a': a, 'dc': c - a}
        sg = '+' if p > 0 else '-'
        ok = '%dx%s%d' % (m, sg, abs(p))
        p1 = Fraction(b) - Fraction(a, m)
        e1 = '%s x %s %s' % (tex(Fraction(1, m)), '+' if p1 > 0 else '-', tex(abs(p1)))
        e1 = '%sx%s%s' % (tex(Fraction(1, m)), '+' if p1 > 0 else '-', tex(abs(p1)))
        e2 = '%dx%s%d' % (m, '+' if b > 0 else '-', abs(b))
        p3 = b + m * a
        e3 = '%dx%s%d' % (-m, '+' if p3 > 0 else '-', abs(p3))
        nom = 'f(%d) = %d, f(%d) = %d' % (a, b, c, d)
        out.append(spec('%s : f(x) = %s' % (nom, ok), 0, v, 'correct', [ok]))
        if m == 2:
            out += [
                spec('%s : espaces autour du signe' % nom, 0, v, 'correct', [ok.replace('+', ' + ')]),
                spec('%s : termes dans l\'autre ordre' % nom, 0, v, 'correct', ['%d+%dx' % (p, m)]),
                spec('%s : forme non réduite refusée' % nom, 0, v, 'bad_form', ['%dx+%d+1-1' % (m, p)]),
                spec('Erreur : pente Δx/Δy', 0, v, 'incorrect', [e1],
                     'Tu as inversé le quotient : la pente est la variation des images divisée par la variation des nombres.'),
                spec('Erreur : f(a) pris pour l\'ordonnée à l\'origine', 0, v, 'incorrect', [e2],
                     'Tu as pris $%d$ pour l\'ordonnée à l\'origine : $%d$ est l\'image de $%d$, pas celle de $0$.' % (b, b, a)),
                spec('Erreur : signe de la pente', 0, v, 'incorrect', [e3],
                     'Vérifie le signe de la pente : fais la différence dans le même ordre en haut et en bas.'),
            ]
    return out


# =============================================================================================
# 7efd2e76 — 2-453, f(x) < g(x). P7.
# =============================================================================================
# f = g + cs·(x − z + 2)(x − z)(x − z − 2)/3, g = ax + b ; domaine [z − 3 ; z + 3] ; solutions : deux
# intervalles. tx = 1 : [z − 3 ; z − 2] et [z ; z + 2] (« type X »), sinon [z − 2 ; z] et [z + 2 ; z + 3].
# z1 = 1 pour une inégalité stricte (racines exclues).


def bornes(T, Z, n, L='', R='', sep=';'):
    """Les deux intervalles solutions, écrits avec les variables n1 à n4 (préfixe `n`)"""
    lb1 = '{{if:%s|%s[|{{if:%s|%s]|%s[}}}}' % (T, L, Z, L, L)
    rb1 = '{{if:%s|%s[|%s]}}' % (Z, R, R)
    lb2 = '{{if:%s|%s]|%s[}}' % (Z, L, L)
    rb2 = '{{if:%s|{{if:%s|%s[|%s]}}|%s]}}' % (T, Z, R, R, R)
    return (lb1 + '{{%s1}}%s{{%s2}}' % (n, sep, n) + rb1 + '\\cup' + lb2 + '{{%s3}}%s{{%s4}}' % (n, sep, n) + rb2)


def premier_intervalle(T, Z, n, L='', R='', sep=';'):
    lb1 = '{{if:%s|%s[|{{if:%s|%s]|%s[}}}}' % (T, L, Z, L, L)
    rb1 = '{{if:%s|%s[|%s]}}' % (Z, R, R)
    return lb1 + '{{%s1}}%s{{%s2}}' % (n, sep, n) + rb1


def ligne_vert(nom, expr, T, Z, deux):
    """Ligne `sur …` d'un intervalle de la partie cherchée"""
    if deux == 1:
        lb = '{{if:%s|[|{{if:%s|]|[}}}}' % (T, Z)
        rb = '{{if:%s|[|]}}' % Z
        return '%s(x) = %s sur %s{{n1}} ; {{n2}}%s   vert' % (nom, expr, lb, rb)
    lb = '{{if:%s|]|[}}' % Z
    rb = '{{if:%s|{{if:%s|[|]}}|]}}' % (T, Z)
    return '%s(x) = %s sur %s{{n3}} ; {{n4}}%s   vert' % (nom, expr, lb, rb)


F7 = '({{a}})*x+({{b}})+({{cs}})*(x-({{u1}}))*(x-({{z}}))*(x-({{u2}}))/3'
G7 = '({{a}})*x+({{b}})'


def courbe_p7(extra=''):
    return ('```courbe\n'
            'x: {{eval:(z)-4}} ; {{eval:(z)+4}}\n'
            'y: {{eval:(a)*(z)+(b)-3*abs(a)-6}} ; {{eval:(a)*(z)+(b)+3*abs(a)+6}}\n'
            'grille: 1 ; 1\n'
            'f(x) = ' + F7 + ' sur [{{eval:(z)-3}} ; {{eval:(z)+3}}]   bleu   nom=C_f\n'
            'g(x) = ' + G7 + ' sur [{{eval:(z)-3}} ; {{eval:(z)+3}}]   rouge   nom=C_g\n'
            + extra +
            'taille: moyenne\n'
            'description: Une courbe C_f en forme de cubique et une droite C_g, qui se coupent en trois points.'
            + (' La partie cherchée de C_f est en vert. L\'ensemble des solutions est repassé en vert sur l\'axe des abscisses.' if extra else '')
            + '\n```')


T1, Z1 = 'tx==1', 'z1==1'
INEG = ('{{if:s==0|<|{{if:s==1|\\leqslant |{{if:s==2|>|\\geqslant }}}}}}')

MSG_P7_1 = ('Les courbes se croisent trois fois : il y a deux intervalles solutions, tu en as oublié un.')
MSG_P7_2 = ('Regarde l\'inégalité : les abscisses des points d\'intersection sont exclues quand elle est '
            'stricte, comprises quand elle est large.')
MSG_P7_3 = ('Tu as pris le mauvais sens : regarde où $\\mathcal{C}_f$ est au-dessus ou au-dessous de '
            '$\\mathcal{C}_g$, puis relis l\'inégalité.')

P7_CUBIQUE = variation(
    'Les courbes $\\mathcal{C}_f$ et $\\mathcal{C}_g$ ci-dessous représentent deux fonctions $f$ et $g$ '
    'définies sur $\\left[{{eval:(z)-3}}\\,;{{eval:(z)+3}}\\right]$.\n\n' + courbe_p7() + '\n\n'
    'Résous graphiquement l\'inéquation $f(x)' + INEG + 'g(x)$.\n\nL\'ensemble des solutions est $S=?$.',
    [var('z', '-2..2'), var('cs', '1|-1'), var('a', '-1..1'), var('b', '-2..2'), var('s', '0..3'),
     var('u1', 'eval:(z)-2'), var('u2', 'eval:(z)+2'),
     var('lt', 'eval:1-floor((s)/2)'), var('ps', 'eval:((cs)+1)/2'), var('tx', 'eval:1-abs((lt)-(ps))'),
     var('z1', 'eval:1-((s)-2*floor((s)/2))'),
     var('n1', 'eval:(z)-3+(1-(tx))'), var('n2', 'eval:(z)-2+2*(1-(tx))'),
     var('n3', 'eval:(z)+2*(1-(tx))'), var('n4', 'eval:(z)+2+(1-(tx))'),
     var('q1', 'eval:(z)-3+(tx)'), var('q2', 'eval:(z)-2+2*(tx)'),
     var('q3', 'eval:(z)+2*(tx)'), var('q4', 'eval:(z)+2+(tx)')],
    [case(bornes(T1, Z1, 'n'), [
        erreur(premier_intervalle(T1, Z1, 'n'), MSG_P7_1, 'Un intervalle oublié'),
        erreur(bornes(T1, 'z1==0', 'n'), MSG_P7_2, 'Crochets inversés'),
        erreur(bornes('tx==0', Z1, 'q'), MSG_P7_3, 'Sens contraire'),
    ])],
    [
        'On cherche les abscisses des points de $\\mathcal{C}_f$ situés '
        '{{if:s==0|**strictement sous**|{{if:s==1|**sous ou sur**|{{if:s==2|**strictement au-dessus de**|'
        '**au-dessus ou sur**}}}}}} $\\mathcal{C}_g$ ; les abscisses des points d\'intersection sont '
        '{{if:z1==1|**exclues**|**comprises**}}.',
        courbe_p7(
            ligne_vert('h', F7, T1, Z1, 1) + '\n' + ligne_vert('j', F7, T1, Z1, 2) + '\n'
            + ligne_vert('t', '0', T1, Z1, 1) + '\n' + ligne_vert('u', '0', T1, Z1, 2) + '\n'
            'points: A({{u1}} ; g({{u1}})), B({{z}} ; g({{z}})), C({{u2}} ; g({{u2}}))\n'),
        'Les courbes se coupent en $x={{u1}}$, $x={{z}}$ et $x={{u2}}$ ; $f$ est définie sur '
        '$\\left[{{eval:(z)-3}}\\,;{{eval:(z)+3}}\\right]$. $S=' + couleur(bornes(T1, Z1, 'n', '\\left', '\\right', '\\,;')) + '$.',
    ],
    'Repère les trois points d\'intersection, puis les deux endroits où la courbe $\\mathcal{C}_f$ est du '
    'bon côté de $\\mathcal{C}_g$ ; attention aux crochets.',
)


def intervalles_p7(z, cs, s, retourne_crochets=False, complement=False, un_seul=False):
    lt = s < 2
    pos = cs == 1
    tx = lt == pos
    if complement:
        tx = not tx
    strict = (s % 2 == 0)
    if retourne_crochets:
        strict = not strict
    if tx:
        i1, i2 = (z - 3, z - 2), (z, z + 2)
        g1, d1 = '[', ('[' if strict else ']')
        g2, d2 = (']' if strict else '['), ('[' if strict else ']')
    else:
        i1, i2 = (z - 2, z), (z + 2, z + 3)
        g1, d1 = (']' if strict else '['), ('[' if strict else ']')
        g2, d2 = (']' if strict else '['), ']'
    s1 = '%s%d;%d%s' % (g1, i1[0], i1[1], d1)
    s2 = '%s%d;%d%s' % (g2, i2[0], i2[1], d2)
    return s1 if un_seul else s1 + '\\cup' + s2


def specs_p7():
    out = []
    rel = ['<', '⩽', '>', '⩾']
    for z, cs, a, b, s in [(0, 1, 1, 0, 0), (-1, -1, 0, 1, 1), (1, 1, -1, -2, 2), (2, -1, 1, 2, 3),
                           (-2, 1, 0, -1, 1), (0, -1, -1, 0, 0)]:
        v = {'z': z, 'cs': cs, 'a': a, 'b': b, 's': s}
        ok = intervalles_p7(z, cs, s)
        nom = 'f %s g, %s·(x−%d)(x−%d)(x−%d)/3' % (rel[s], 'cs=' + str(cs), z - 2, z, z + 2)
        out.append(spec('Cubique : %s : S = %s' % (nom, ok), 0, v, 'correct', [ok]))
        if (z, s) in [(0, 0), (-1, 1), (1, 2), (2, 3)]:
            out += [
                spec('Cubique : %s : un intervalle oublié' % nom, 0, v, 'incorrect',
                     [intervalles_p7(z, cs, s, un_seul=True)], MSG_P7_1),
                spec('Cubique : %s : crochets inversés' % nom, 0, v, 'incorrect',
                     [intervalles_p7(z, cs, s, retourne_crochets=True)], MSG_P7_2),
                spec('Cubique : %s : sens contraire' % nom, 0, v, 'incorrect',
                     [intervalles_p7(z, cs, s, complement=True)], MSG_P7_3),
            ]
    z, cs, s = 0, 1, 0
    out.append(spec('Cubique : un seul intervalle donné en entier, entre les racines extrêmes', 0,
                    {'z': z, 'cs': cs, 'a': 1, 'b': 0, 's': s}, 'incorrect', [']-2;2[']))
    out.append(spec('Cubique : réunion écrite dans l\'autre ordre', 0, {'z': 0, 'cs': 1, 'a': 1, 'b': 0, 's': 0},
                    'correct', [']0;2[\\cup[-3;-2[']))
    return out


# =============================================================================================
# Écriture
# =============================================================================================

def reindexer(specs, vi):
    for s in specs:
        s['variationIndex'] = vi
    return specs


ajouter('cc88ebd3', [P1_IMAGE, P1_PHRASE, P1_DEUX_IMAGES],
        reindexer(specs_p1_image(), 0) + reindexer(specs_p1_phrase(), 1) + reindexer(specs_p1_deux(), 2),
        modes={1: 'aucun'})
ajouter('15ddcc75', [P2_COMBINEES, P2_B_INCONNU],
        reindexer(specs_p2_combinees(), 0) + reindexer(specs_p2_b_inconnu(), 1), entieres=(0, 1))
ajouter('ddc60d24', [P3_AXE, P3_TRINOME],
        reindexer(specs_p3_axe(), 0) + reindexer(specs_p3_trinome(), 1))
ajouter('0d43f797', [P4_DEVELOPPEMENT, P4_RACINE, P4_QUOTIENT], specs_p4(), modes={0: 'aucun', 1: 'aucun', 2: 'aucun'})
ajouter('0612be84', [P5_CONSTANTE], specs_p5(), modes={0: 'aucun'})
ajouter('6e074f0e', [P6_EXPRESSION], specs_p6(), modes={0: 'expr'})
ajouter('7efd2e76', [P7_CUBIQUE], specs_p7(), modes={0: 'aucun'})
