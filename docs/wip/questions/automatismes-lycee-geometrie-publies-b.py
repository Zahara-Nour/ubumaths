"""Ajoute les variations validées à 5 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-geometrie-publies/ (chantier automatismes-lycee-geometrie :
fiches P5 à P9, lot B).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-geometrie/automatismes-lycee-geometrie-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`. Le script repart du contenu de prod (variations et specs d'origine, comptées dans
ORIGINE) : le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Chaque variation a un coup de pouce qui ne donne pas la réponse.
- Les cases de nombre ont trois erreurs prévues avec leur message ; le script énumère TOUS les tirages
  (verifier) et refuse une erreur qui vaut la bonne réponse ou deux erreurs qui se confondent ; les
  conditions écartent les tirages où cela arrive. Messages sans variable ni formule.
- P5 (cfb4c692, 6e) : v4 périmètre exact d'un disque, rayon ou diamètre tracé (kπ ; erreurs : compté deux
  fois le diamètre, aire, π × R sans le 2). v5 demi-disque de rayon R (3 à 10), valeurs approchées au
  centième de πR, πD, πR², πR/2 ; périmètre = πR + 2R, au dixième. Erreurs : diamètre oublié (πR), cercle
  entier (πD), rayon au lieu du diamètre (πR + R).
- P6 (28d7ad74, 5e) : v3 disque (rayon ou diamètre tracé), valeurs approchées de πR, πR², πD² : aire au
  dixième ; erreurs : πD², πR (arrondi du périmètre au demi), 2πR. v4 demi-disque : πR²/2 ; erreurs :
  disque entier, πD²/2, πR.
  Les valeurs approchées de P5 v5 et P6 sont des arrondis AU CENTIÈME justes de π × (rayon) ; une valeur
  de R n'est gardée que si la réponse au dixième, calculée à partir des valeurs données (par chacune des
  routes possibles), est celle de la vraie valeur et qu'aucun arrondi n'est à égalité (le script l'énumère).
- P7 (47971d3d, 5e) : v3 diamètre en dm (2 à 6), hauteur en cm (20 à 80, multiple de 10), volume exact
  en cm³ ; erreurs : diamètre pris pour le rayon, dm non convertis, 2πrh.
- P8 (35002b15, 4e) : v7 diamètre et hauteur dans deux unités différentes parmi mm, cm, dm (six couples) ;
  volume exact en cm³ ; erreurs : unités non converties, diamètre pris pour le rayon, ÷ 3 oublié. La
  réponse est un multiple entier de π (condition R²H multiple de 3) ; les erreurs peuvent être des fractions.
- P9 (9dea9199, 5e) : v3 base pentagone d'aire B (30 à 90 cm²), hauteur en dm (2 à 6) : volume en cm³ ;
  erreurs : dm non convertis, ÷ 3, conversion par 100. B × h multiple de 3 pour que l'erreur ÷ 3 soit entière.

Usage : python3 docs/wip/questions/automatismes-lycee-geometrie-publies-b.py scripts/questions/automatismes-lycee-geometrie-publies
"""
import itertools
import json
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP, getcontext

getcontext().prec = 50
DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'cfb4c692': (3, 13), '28d7ad74': (2, 5), '47971d3d': (2, 7), '35002b15': (6, 19),
           '9dea9199': (2, 5)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations is None and status == 'bad_form':
        violations = ['form']
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: fmt(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def fmt(x):
    if isinstance(x, float) and abs(x - round(x)) < 1e-9:
        x = round(x)
    return str(x)


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return P0 + '{' + contenu + '}'


def choisir(nom, valeurs):
    """Expression `eval:` qui vaut valeurs[nom] (nom = 0, 1, 2…) : somme d'indicatrices"""
    return 'eval:' + '+'.join('(%s)*(1-min(abs(%s-%d),1))' % (v, nom, j) for j, v in enumerate(valeurs))


# ---------------------------------------------------------------------------------------------
# Vérification : énumère tous les tirages d'une variation (variables, conditions) et compare
# chaque erreur prévue à la bonne réponse de sa case.
# ---------------------------------------------------------------------------------------------

def _pool(expression):
    if expression.startswith('eval:'):
        return None
    if '..' in expression:
        a, b = expression.split('..')
        return list(range(int(a), int(b) + 1))
    return [int(x) for x in expression.split('|')]


ENV = {'floor': math.floor, 'ceil': math.ceil, 'abs': abs, 'min': min, 'max': max,
       'gcd': lambda a, b: math.gcd(int(round(a)), int(round(b))), 'round': lambda x: math.floor(x + 0.5), 'pi': math.pi}


def _evaluer(expression, valeurs):
    expression = (expression.split(';')[0].replace('^', '**').replace('\\pi', 'pi')
                  .replace('||', ' or ').replace('&&', ' and '))
    return eval(expression, {'__builtins__': {}}, dict(ENV, **valeurs))


def _nombre(modele, valeurs):
    def remplacer(m):
        base = m.group(1).strip().partition(';')[0]
        val = _evaluer(base[5:], valeurs) if base.startswith('eval:') else valeurs[base]
        return '(%r)' % val
    texte = re.sub(r'\{\{(.*?)\}\}', remplacer, modele)
    texte = texte.replace('{,}', '.')
    texte = re.sub(r'\\dfrac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    texte = texte.replace('\\pi', '*pi')
    return float(eval(texte, {'__builtins__': {}}, {'pi': math.pi}))


def tirages(v):
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if all(_evaluer(c, valeurs) for c in v['conditions']):
            yield valeurs


def verifier(nom, v, entiere=False):
    total = 0
    for valeurs in tirages(v):
        total += 1
        for i, b in enumerate(v['blanks']):
            bonne = round(_nombre(b['expectedAnswer'], valeurs), 9)
            if entiere and abs(bonne - round(bonne)) > 1e-9 * max(1, abs(bonne)):
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for er in b.get('expectedErrors', []):
                val = round(_nombre(er['answer'], valeurs), 9)
                if val == bonne:
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {er["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if val in vus:
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


def ajouter(court, variations, specs, entieres=()):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    assert len(m['variations']) >= nv and len(m['testSpecs']) >= ns, court
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j + 1}', v, entiere=j in entieres)
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


def tirage(v, **base):
    """Valeurs de toutes les variables (tirées et calculées) d'une variation pour un tirage donné"""
    valeurs = dict(base)
    for x in v['variables']:
        if x['expression'].startswith('eval:'):
            valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
    for c in v['conditions']:
        assert _evaluer(c, valeurs), ('condition fausse', c, valeurs)
    return valeurs


def tex(x):
    """Écriture saisie d'un nombre : virgule entre accolades"""
    x = float(x)
    if abs(x - round(x)) < 1e-9:
        return str(round(x))
    return str(round(x, 6)).replace('.', '{,}')


# --- arrondis exacts (Decimal) pour choisir les rayons des valeurs approchées -------------------------

PI = Decimal('3.14159265358979323846264338327950288419716939937510')


def arrondi(x, chiffres):
    return Decimal(x).quantize(Decimal(1).scaleb(-chiffres), rounding=ROUND_HALF_UP)


def egalite(x):
    """Vrai si x, arrondi au dixième, est à égalité (…5 exactement au centième)"""
    return (Decimal(x) * 10) % 1 == Decimal('0.5')


def sans_egalite_centieme(vrai):
    """Arrondi au centième sans égalité (le millième n'est pas 5 pile)"""
    return (Decimal(vrai) * 100) % 1 != Decimal('0.5')


def centieme(x):
    return arrondi(x, 2)


def dixieme(x):
    return arrondi(x, 1)


# =============================================================================================
# Figures
# =============================================================================================

FIGURE_DISQUE = (
    '```figure\n'
    'fenetre: {{eval:-r-1}} ; {{eval:r+1}} ; {{eval:-r-1}} ; {{eval:r+1}}\n'
    'description: Un disque de centre O ; un segment tracé de longueur {{n}} cm '
    '{{if:g==0|va du centre au cercle|passe par le centre et joint deux points du cercle}}.\n'
    '---\n'
    'O = point(0, 0)\n'
    'cercle(O, rayon={{r}}, couleur="noir", epaisseur=2, remplissage="bleu", opacite_fond=0.2)\n'
    'G = point({{eval:-r*g}}, 0, visible=faux)\n'
    'H = point({{r}}, 0, visible=faux)\n'
    'segment(G, H, couleur="noir", epaisseur=2)\n'
    'texte({{eval:r*(1-g)/2;d}}, {{eval:0.5-1.3*g;d}}, "{{n}} cm")\n'
    '```')

FIGURE_DEMI_DISQUE = (
    '```figure\n'
    'fenetre: {{eval:-r-1}} ; {{eval:r+1}} ; -1.5 ; {{eval:r+1}}\n'
    'description: Un demi-disque de centre O et de rayon {{r}} cm ; son diamètre est horizontal, en bas.\n'
    '---\n'
    'O = point(0, 0)\n'
    'A = point({{eval:-r}}, 0, visible=faux)\n'
    'B = point({{r}}, 0, visible=faux)\n'
    'arc(O, rayon={{r}}, debut=0, fin=180, couleur="noir", epaisseur=2)\n'
    'segment(A, B, couleur="noir", epaisseur=2)\n'
    'texte({{eval:r/2;d}}, -0.8, "R = {{r}} cm")\n'
    '```')

# =============================================================================================
# cfb4c692 — 6-147, périmètre d'un disque. P5.
# =============================================================================================

MSG_P5_1 = ('Tu as compté deux fois le diamètre : avec le diamètre, $P = \\pi \\times D$ ; '
            'avec le rayon, $P = 2 \\times \\pi \\times R$.')
MSG_P5_2 = 'Tu as calculé $\\pi \\times R \\times R$ : c\'est l\'aire du disque, pas son périmètre.'
MSG_P5_3 = ('Tu as multiplié le rayon par $\\pi$ : c\'est le diamètre qu\'on multiplie par $\\pi$, '
            'soit $2 \\times \\pi \\times R$.')

RAPPEL_DISQUE = ('**Périmètre d\'un disque.** Avec le diamètre $D$ : $P = \\pi \\times D$. '
                 'Avec le rayon $R$ (la moitié du diamètre) : $P = 2 \\times \\pi \\times R$.')

P5_EXACT = variation(
    'Donne la valeur **exacte** du périmètre de ce disque de centre $O$ (en fonction de $\\pi$).\n\n'
    + FIGURE_DISQUE + '\n\n$?~\\unit{cm}$',
    [var('g', '0..1'), var('r', '3..9'), var('d', 'eval:2*r'), var('n', 'eval:r*(1+g)')],
    [case('{{eval:2*r}}\\pi', [
        erreur('{{eval:4*r}}\\pi', MSG_P5_1, 'Diamètre compté deux fois'),
        erreur('{{eval:r^2}}\\pi', MSG_P5_2, 'Aire'),
        erreur('{{eval:r}}\\pi', MSG_P5_3, 'π × R'),
    ])],
    [
        RAPPEL_DISQUE,
        'Le segment tracé {{if:g==0|va du centre au cercle : c\'est un rayon|passe par le centre : '
        'c\'est un diamètre}}. Le rayon mesure ${{r}}~\\unit{cm}$, le diamètre ${{d}}~\\unit{cm}$.',
        '$$P = \\pi \\times {{d}} = ' + couleur('{{eval:2*r}}\\pi~\\unit{cm}') + '$$',
        'La valeur exacte du périmètre est ${{eval:2*r}}\\pi~\\unit{cm}$ : on garde $\\pi$, sans '
        'valeur approchée.',
    ],
    'Le segment tracé est-il un rayon ou un diamètre ? Choisis la formule qui va avec, et garde $\\pi$ '
    'dans la réponse.',
    ['r != 4'],
)


def specs_p5_exact():
    v = tirage(P5_EXACT, g=0, r=5)
    w = tirage(P5_EXACT, g=1, r=7)
    return [
        spec('Rayon 5 tracé : 10π', 0, v, 'correct', ['10\\pi']),
        spec('Rayon 5 tracé : π × 10, nombre à écrire en premier', 0, v, 'unoptimal_form',
             ['\\pi\\times10'], None, ['numberFirst']),
        spec('Rayon 5 tracé : 20π (diamètre compté deux fois)', 0, v, 'incorrect', ['20\\pi'], MSG_P5_1),
        spec('Rayon 5 tracé : 25π (aire)', 0, v, 'incorrect', ['25\\pi'], MSG_P5_2),
        spec('Rayon 5 tracé : 5π (π × R)', 0, v, 'incorrect', ['5\\pi'], MSG_P5_3),
        spec('Rayon 5 tracé : valeur approchée au lieu de la valeur exacte', 0, v, 'incorrect',
             ['31{,}4']),
        spec('Diamètre 14 tracé : 14π', 0, w, 'correct', ['14\\pi']),
        spec('Diamètre 14 tracé : 28π (diamètre compté deux fois)', 0, w, 'incorrect', ['28\\pi'], MSG_P5_1),
        spec('Diamètre 14 tracé : 49π (aire)', 0, w, 'incorrect', ['49\\pi'], MSG_P5_2),
        spec('Diamètre 14 tracé : 7π (π × R)', 0, w, 'incorrect', ['7\\pi'], MSG_P5_3),
    ]


# --- v5 : demi-disque, valeurs approchées données -------------------------------------------------

def r_valides_p5_demi():
    """Rayons dont les valeurs approchées donnent le bon dixième par les deux routes (πR ou πD ÷ 2)"""
    bons = []
    for r in range(3, 11):
        vrai = PI * r + 2 * r
        a, b = centieme(PI * r), centieme(PI * 2 * r)
        if not all(sans_egalite_centieme(x) for x in (PI * r * 100 / 100 * 1, PI * 2 * r, PI * r * r,
                                                      PI * r / 2)):
            continue
        p1 = dixieme(a + 2 * r)
        p2 = dixieme(b / 2 + 2 * r)
        erreurs = [dixieme(a), dixieme(b), dixieme(a + r)]
        if p1 != dixieme(vrai) or p2 != p1:
            continue
        if any(egalite(x) for x in (a + 2 * r, b / 2 + 2 * r, a, b, a + r)):
            continue
        bons.append(r)
    return bons


R_P5 = r_valides_p5_demi()

MSG_P5_4 = ('Tu as donné seulement la longueur du demi-cercle : le contour du demi-disque comprend '
            'aussi le diamètre.')
MSG_P5_5 = ('Tu as pris le périmètre du disque entier : le demi-disque n\'a que la moitié du cercle, '
            'plus son diamètre.')
MSG_P5_6 = ('Le bord rectiligne du demi-disque est son diamètre, pas son rayon : il mesure deux fois '
            'le rayon.')

VALEURS_APPROCHEES = (
    'Voici des valeurs approchées au centième :\n\n'
    '- $\\pi \\times R \\approx {{eval:a;d2}}$\n'
    '- $\\pi \\times D \\approx {{eval:b;d2}}$\n'
    '- $\\pi \\times R^2 \\approx {{eval:c;d2}}$\n'
    '- $\\dfrac{\\pi \\times R}{2} \\approx {{eval:q;d2}}$\n\n')

P5_DEMI = variation(
    'Voici un demi-disque de centre $O$ et de rayon $R = {{r}}~\\unit{cm}$ ; $D$ est son diamètre.\n\n'
    + FIGURE_DEMI_DISQUE + '\n\n' + VALEURS_APPROCHEES
    + 'Certaines de ces valeurs ne servent pas. Sans calculatrice, calcule le périmètre du '
    'demi-disque, arrondi au dixième.\n\n$?~\\unit{cm}$',
    [var('r', '|'.join(str(x) for x in R_P5)),
     var('a', 'eval:round(r*\\pi*100)/100'), var('b', 'eval:round(2*r*\\pi*100)/100'),
     var('c', 'eval:round(r*r*\\pi*100)/100'), var('q', 'eval:round(r*\\pi*50)/100'),
     var('p', 'eval:round(10*(a+2*r))/10'), var('s1', 'eval:round(10*a)/10'),
     var('s2', 'eval:round(10*b)/10'), var('s3', 'eval:round(10*(a+r))/10')],
    [case('{{eval:p;d}}', [
        erreur('{{eval:s1;d}}', MSG_P5_4, 'Diamètre oublié'),
        erreur('{{eval:s2;d}}', MSG_P5_5, 'Cercle entier'),
        erreur('{{eval:s3;d}}', MSG_P5_6, 'Rayon au lieu du diamètre'),
    ])],
    [
        '**Périmètre d\'un demi-disque.** Son contour est fait d\'un demi-cercle, de longueur '
        '$\\pi \\times R$, et de son diamètre, de longueur $2 \\times R$.',
        'Parmi les valeurs données, seule $\\pi \\times R \\approx {{eval:a;d2}}$ sert pour le '
        'demi-cercle. Le diamètre mesure $2 \\times {{r}} = {{eval:2*r}}~\\unit{cm}$.',
        '$$P \\approx {{eval:a;d2}} + {{eval:2*r}} = {{eval:a+2*r;d2}} \\approx '
        + couleur('{{eval:p;d}}~\\unit{cm}') + '$$',
        'Le périmètre du demi-disque vaut environ ${{eval:p;d}}~\\unit{cm}$, au dixième près.',
    ],
    'Dessine le contour du demi-disque : de quoi est-il fait ? Cherche, parmi les valeurs données, '
    'celle qui donne la longueur du demi-cercle.',
)


def specs_p5_demi():
    out = []
    for r in (R_P5[0], R_P5[-1]):
        v = tirage(P5_DEMI, r=r)
        out += [
            spec('Demi-disque de rayon %d : %s' % (r, tex(v['p'])), 0, v, 'correct', [tex(v['p'])]),
            spec('Demi-disque de rayon %d : %s (diamètre oublié)' % (r, tex(v['s1'])), 0, v,
                 'incorrect', [tex(v['s1'])], MSG_P5_4),
            spec('Demi-disque de rayon %d : %s (cercle entier)' % (r, tex(v['s2'])), 0, v,
                 'incorrect', [tex(v['s2'])], MSG_P5_5),
            spec('Demi-disque de rayon %d : %s (rayon au lieu du diamètre)' % (r, tex(v['s3'])), 0, v,
                 'incorrect', [tex(v['s3'])], MSG_P5_6),
        ]
    return out


# =============================================================================================
# 28d7ad74 — 5-052, aire d'un disque avec π ≈ 3,14. P6.
# =============================================================================================

def r_valides_p6(demi):
    bons = []
    for r in range(3, 11):
        vrai = PI * r * r / (2 if demi else 1)
        a, c, f = centieme(PI * r), centieme(PI * r * r), centieme(PI * 4 * r * r)
        if not all(sans_egalite_centieme(x) for x in (PI * r, PI * r * r, PI * 4 * r * r)):
            continue
        bonne = dixieme(c / 2) if demi else dixieme(c)
        if bonne != dixieme(vrai):
            continue
        suspects = [c / 2, f / 2, a, c, f, 2 * a] if demi else [c, f, a, 2 * a]
        if any(egalite(x) for x in suspects):
            continue
        bons.append(r)
    return bons


R_P6_ENTIER, R_P6_DEMI = r_valides_p6(False), r_valides_p6(True)

MSG_P6_1 = ('Tu as pris la valeur avec le diamètre : l\'aire s\'obtient avec le rayon, '
            '$\\pi \\times R \\times R$, et non avec $\\pi \\times D \\times D$.')
MSG_P6_2 = ('Tu as utilisé $\\pi \\times R$ : c\'est une longueur (la moitié du périmètre), pas une '
            'aire.')
MSG_P6_3 = ('Tu as donné le périmètre du disque : l\'aire se calcule avec $\\pi \\times R \\times R$, '
            'en cm carrés.')
MSG_P6_4 = ('Tu as donné l\'aire du disque entier : le demi-disque en est la moitié.')
MSG_P6_5 = ('Tu as pris la valeur avec le diamètre, puis la moitié : c\'est avec le rayon qu\'on '
            'calcule l\'aire, $\\pi \\times R \\times R$.')

VALEURS_P6 = (
    'Voici des valeurs approchées au centième :\n\n'
    '- $\\pi \\times R \\approx {{eval:a;d2}}$\n'
    '- $\\pi \\times R^2 \\approx {{eval:c;d2}}$\n'
    '- $\\pi \\times D^2 \\approx {{eval:f;d2}}$\n\n')

VARS_P6 = [var('g', '0..1'), var('a', 'eval:round(r*\\pi*100)/100'),
           var('c', 'eval:round(r*r*\\pi*100)/100'), var('f', 'eval:round(4*r*r*\\pi*100)/100'),
           var('d', 'eval:2*r'), var('n', 'eval:r*(1+g)')]

RAPPEL_AIRE = ('**Aire d\'un disque.** $\\text{Aire} = \\pi \\times R \\times R$, où $R$ est le rayon, '
               'la moitié du diamètre $D$.')

P6_DISQUE = variation(
    'Voici un disque de centre $O$ ; on note $R$ son rayon et $D$ son diamètre.\n\n'
    + FIGURE_DISQUE + '\n\n' + VALEURS_P6
    + 'Certaines de ces valeurs ne servent pas. Sans calculatrice, donne l\'aire du disque, arrondie '
    'au dixième.\n\n$?~\\unit{cm^2}$',
    [var('r', '|'.join(str(x) for x in R_P6_ENTIER))] + VARS_P6
    + [var('p', 'eval:round(10*c)/10'), var('s1', 'eval:round(10*f)/10'),
       var('s2', 'eval:round(10*a)/10'), var('s3', 'eval:round(20*a)/10')],
    [case('{{eval:p;d}}', [
        erreur('{{eval:s1;d}}', MSG_P6_1, 'π × D × D'),
        erreur('{{eval:s2;d}}', MSG_P6_2, 'π × R'),
        erreur('{{eval:s3;d}}', MSG_P6_3, 'Périmètre'),
    ])],
    [
        RAPPEL_AIRE,
        'Le segment tracé {{if:g==0|va du centre au cercle : c\'est un rayon|passe par le centre : '
        'c\'est un diamètre}}. On a donc $R = {{r}}~\\unit{cm}$ et $D = {{d}}~\\unit{cm}$.',
        'Il faut la valeur de $\\pi \\times R^2$, c\'est-à-dire $\\pi \\times R \\times R$ : '
        '$\\pi \\times R^2 \\approx {{eval:c;d2}}$.',
        '$$\\text{Aire} \\approx {{eval:c;d2}} \\approx ' + couleur('{{eval:p;d}}~\\unit{cm^2}') + '$$',
    ],
    'Dans la formule de l\'aire, quelle longueur est multipliée par elle-même : le rayon ou le diamètre ? '
    'Cherche la valeur donnée qui correspond.',
)

P6_DEMI = variation(
    'Voici un demi-disque de centre $O$ ; on note $R$ son rayon et $D$ son diamètre.\n\n'
    + FIGURE_DEMI_DISQUE + '\n\n' + VALEURS_P6
    + 'Certaines de ces valeurs ne servent pas. Sans calculatrice, donne l\'aire du demi-disque, '
    'arrondie au dixième.\n\n$?~\\unit{cm^2}$',
    [var('r', '|'.join(str(x) for x in R_P6_DEMI))] + VARS_P6[1:4]
    + [var('p', 'eval:round(10*c/2)/10'), var('s1', 'eval:round(10*c)/10'),
       var('s2', 'eval:round(5*f)/10'), var('s3', 'eval:round(10*a)/10')],
    [case('{{eval:p;d}}', [
        erreur('{{eval:s1;d}}', MSG_P6_4, 'Disque entier'),
        erreur('{{eval:s2;d}}', MSG_P6_5, 'π × D × D, puis moitié'),
        erreur('{{eval:s3;d}}', MSG_P6_2, 'π × R'),
    ])],
    [
        '**Aire d\'un demi-disque.** C\'est la moitié de l\'aire du disque entier : '
        '$\\text{Aire} = \\dfrac{\\pi \\times R \\times R}{2}$, où $R$ est le rayon.',
        'Ici $R = {{r}}~\\unit{cm}$. La valeur qui sert est $\\pi \\times R^2 \\approx {{eval:c;d2}}$.',
        '$$\\text{Aire} \\approx \\dfrac{{{eval:c;d2}}}{2} = {{eval:c/2;d}} \\approx '
        + couleur('{{eval:p;d}}~\\unit{cm^2}') + '$$',
    ],
    'Un demi-disque est la moitié d\'un disque : quelle valeur donnée faut-il couper en deux ?',
)


def specs_p6():
    out = []
    for r, g in ((R_P6_ENTIER[0], 0), (R_P6_ENTIER[-1], 1)):
        v = tirage(P6_DISQUE, g=g, r=r)
        nom = 'Disque, %s tracé, R = %d' % ('rayon' if g == 0 else 'diamètre', r)
        out += [
            spec('%s : %s' % (nom, tex(v['p'])), 0, v, 'correct', [tex(v['p'])]),
            spec('%s : %s (π × D × D)' % (nom, tex(v['s1'])), 0, v, 'incorrect', [tex(v['s1'])], MSG_P6_1),
            spec('%s : %s (π × R)' % (nom, tex(v['s2'])), 0, v, 'incorrect', [tex(v['s2'])], MSG_P6_2),
            spec('%s : %s (périmètre)' % (nom, tex(v['s3'])), 0, v, 'incorrect', [tex(v['s3'])], MSG_P6_3),
        ]
    for r in (R_P6_DEMI[0], R_P6_DEMI[-1]):
        v = tirage(P6_DEMI, r=r)
        nom = 'Demi-disque, R = %d' % r
        out += [
            spec('%s : %s' % (nom, tex(v['p'])), 1, v, 'correct', [tex(v['p'])]),
            spec('%s : %s (disque entier)' % (nom, tex(v['s1'])), 1, v, 'incorrect', [tex(v['s1'])], MSG_P6_4),
            spec('%s : %s (π × D × D, puis moitié)' % (nom, tex(v['s2'])), 1, v, 'incorrect',
                 [tex(v['s2'])], MSG_P6_5),
            spec('%s : %s (π × R)' % (nom, tex(v['s3'])), 1, v, 'incorrect', [tex(v['s3'])], MSG_P6_2),
        ]
    return out


# =============================================================================================
# 47971d3d — 5-053, volume d'un cylindre. P7.
# =============================================================================================

MSG_P7_1 = 'Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre.'
MSG_P7_2 = ('Tu as oublié de convertir : la hauteur est en centimètres, le diamètre en décimètres. '
            'Mets les deux dans la même unité avant de calculer.')
MSG_P7_3 = ('Tu as calculé $2 \\times \\pi \\times R \\times h$ : c\'est le périmètre de la base '
            'multiplié par la hauteur. Le volume est $\\pi \\times R^2 \\times h$.')

P7_DM = variation(
    'Un cylindre a un diamètre de ${{d}}~\\unit{dm}$ et une hauteur de ${{h}}~\\unit{cm}$.\n\n'
    'Donne la valeur **exacte** de son volume, en $\\unit{cm^3}$ (en fonction de $\\pi$).\n\n'
    '$?~\\unit{cm^3}$',
    [var('d', '2..6'), var('k', '2..8'), var('h', 'eval:10*k'), var('x', 'eval:5*d')],
    [case('{{eval:25*d^2*h}}\\pi', [
        erreur('{{eval:100*d^2*h}}\\pi', MSG_P7_1, 'Diamètre pris pour le rayon'),
        erreur('{{eval:d^2*h/4;d}}\\pi', MSG_P7_2, 'dm non convertis'),
        erreur('{{eval:10*d*h}}\\pi', MSG_P7_3, '2πrh'),
    ])],
    [
        '**Volume d\'un cylindre.** $\\text{Volume} = \\text{aire de la base} \\times \\text{hauteur} '
        '= \\pi r^2 \\times h$. Le volume est demandé en $\\unit{cm^3}$ : on met tout en $\\unit{cm}$.',
        'Diamètre : ${{d}}~\\unit{dm} = {{eval:10*d}}~\\unit{cm}$. Le rayon est la moitié : '
        '${{eval:10*d}}~\\unit{cm} \\div 2 = {{x}}~\\unit{cm}$.',
        'Aire de la base : $\\pi \\times {{x}} \\times {{x}} = {{eval:x^2}}\\pi~\\unit{cm^2}$.',
        'Volume : ${{eval:x^2}}\\pi~\\unit{cm^2} \\times {{h}}~\\unit{cm} = '
        + couleur('{{eval:25*d^2*h}}\\pi~\\unit{cm^3}') + '$.',
    ],
    'Le diamètre et la hauteur ne sont pas dans la même unité : commence par les écrire en '
    '$\\unit{cm}$, puis passe au rayon.',
    ['d^2*k < 40'],
)


def specs_p7():
    v = tirage(P7_DM, d=3, k=2)      # R = 15 cm, h = 20 cm : 4500π
    w = tirage(P7_DM, d=2, k=6)      # R = 10 cm, h = 60 cm : 6000π
    return [
        spec('Diamètre 3 dm, hauteur 20 cm : 4500π', 0, v, 'correct', ['4500\\pi']),
        spec('Diamètre 3 dm, hauteur 20 cm : 4500 × π accepté', 0, v, 'correct', ['4500\\times\\pi']),
        spec('Diamètre 3 dm, hauteur 20 cm : 225π × 20, calcul pas fini', 0, v, 'bad_form',
             ['225\\pi\\times20']),
        spec('Erreur : 18000π (diamètre pris pour le rayon)', 0, v, 'incorrect', ['18000\\pi'], MSG_P7_1),
        spec('Erreur : 45π (dm non convertis)', 0, v, 'incorrect', ['45\\pi'], MSG_P7_2),
        spec('Erreur : 600π (2 × π × R × h)', 0, v, 'incorrect', ['600\\pi'], MSG_P7_3),
        spec('Valeur approchée au lieu de la valeur exacte', 0, v, 'incorrect', ['14137{,}17']),
        spec('Diamètre 2 dm, hauteur 60 cm : 6000π', 0, w, 'correct', ['6000\\pi']),
        spec('Diamètre 2 dm, hauteur 60 cm : 24000π (diamètre pris pour le rayon)', 0, w, 'incorrect',
             ['24000\\pi'], MSG_P7_1),
    ]


# =============================================================================================
# 35002b15 — 4-076, volume d'un cône. P8.
# =============================================================================================
# Six couples d'unités (diamètre, hauteur), 0 = mm, 1 = cm, 2 = dm. R rayon en cm, H hauteur en cm.

UNITE_DU = [1, 2, 1, 0, 2, 0]
UNITE_HU = [2, 1, 0, 1, 0, 2]


def unite(v):
    return '\\unit{{{if:%s==0|mm|}}{{if:%s==1|cm|}}{{if:%s==2|dm|}}}' % (v, v, v)


MSG_P8_1 = ('Tu n\'as pas mis les deux longueurs dans la même unité : le volume est demandé en '
            'centimètres cubes, convertis d\'abord en centimètres.')
MSG_P8_2 = 'Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre.'
MSG_P8_3 = ('C\'est le volume du cylindre de même base et de même hauteur : le cône en est le tiers.')

P8_UNITES = variation(
    'Un cône de révolution a une base de **diamètre** ${{Dv}}~' + unite('du') + '$ et une hauteur de '
    '${{Hv}}~' + unite('hu') + '$.\n\nCalcule la valeur **exacte** de son volume, en $\\unit{cm^3}$.\n\n'
    '$\\mathcal{V} = ?~\\unit{cm^3}$',
    [var('s', '0..5'), var('R', '2|3|4|5|6|7|8|9|10|15'), var('H', '3..30'),
     var('du', choisir('s', UNITE_DU)), var('hu', choisir('s', UNITE_HU)),
     var('Dv', choisir('du', ['20*R', '2*R', 'R/5'])), var('Hv', choisir('hu', ['10*H', 'H', 'H/10']))],
    [case('{{eval:R^2*H/3}}\\pi', [
        erreur('\\dfrac{ {{eval:Dv^2*Hv/gcd(Dv^2*Hv,12)}} }{ {{eval:12/gcd(Dv^2*Hv,12)}} }\\pi', MSG_P8_1, 'Unités non converties'),
        erreur('{{eval:4*R^2*H/3}}\\pi', MSG_P8_2, 'Diamètre pris pour le rayon'),
        erreur('{{eval:R^2*H}}\\pi', MSG_P8_3, '÷ 3 oublié'),
    ])],
    [
        'Le volume est demandé en $\\unit{cm^3}$ : on écrit les longueurs en $\\unit{cm}$.',
        '{{if:du==1|Le diamètre est déjà en centimètres : ${{eval:2*R}}~\\unit{cm}$.|Diamètre : '
        '${{Dv}}~' + unite('du') + ' = {{eval:2*R}}~\\unit{cm}$.}} Le rayon est la moitié : '
        '$r = {{R}}~\\unit{cm}$.',
        '{{if:hu==1|La hauteur est déjà en centimètres : ${{H}}~\\unit{cm}$.|Hauteur : ${{Hv}}~'
        + unite('hu') + ' = {{H}}~\\unit{cm}$.}}',
        'Volume d\'un cône de révolution : $$\\mathcal{V} = \\dfrac{\\pi \\times r^2 \\times h}{3}$$',
        '$$\\mathcal{V} = \\dfrac{\\pi \\times {{R}}^2 \\times {{H}}}{3} = \\dfrac{{{eval:R^2*H}}\\pi}{3} = '
        + couleur('{{eval:R^2*H/3}}\\pi~\\unit{cm^3}') + '$$',
    ],
    'Le diamètre et la hauteur ne sont pas dans la même unité, et le volume est demandé en '
    '$\\unit{cm^3}$ : écris d\'abord les deux longueurs en $\\unit{cm}$.',
    ['du != 2 || R % 5 == 0', 'hu != 2 || H % 10 == 0', '(R^2*H) % 3 == 0'],
)


def specs_p8():
    out = []
    for desc, s, R, H in [('cm et dm', 0, 3, 10), ('dm et mm', 4, 5, 6), ('mm et cm', 3, 6, 5)]:
        v = tirage(P8_UNITES, s=s, R=R, H=H)
        bonne = R * R * H // 3
        non_conv = Fraction_str(v['Dv'] ** 2 * v['Hv'], 12)
        out += [
            spec('Cône, diamètre et hauteur en %s : %dπ' % (desc, bonne), 0, v, 'correct',
                 ['%d\\pi' % bonne]),
            spec('Cône en %s : %s (unités non converties)' % (desc, non_conv[0]), 0, v, 'incorrect',
                 [non_conv[1]], MSG_P8_1),
            spec('Cône en %s : %dπ (diamètre pris pour le rayon)' % (desc, 4 * bonne), 0, v,
                 'incorrect', ['%d\\pi' % (4 * bonne)], MSG_P8_2),
            spec('Cône en %s : %dπ (÷ 3 oublié)' % (desc, 3 * bonne), 0, v, 'incorrect',
                 ['%d\\pi' % (3 * bonne)], MSG_P8_3),
        ]
    v = tirage(P8_UNITES, s=0, R=3, H=10)
    out += [
        spec('Cône : π × 30, nombre à écrire en premier', 0, v, 'unoptimal_form', ['\\pi\\times30'],
             None, ['numberFirst']),
        spec('Cône : valeur approchée au lieu de la valeur exacte', 0, v, 'incorrect', ['94{,}2']),
    ]
    return out


def Fraction_str(num, den):
    """(texte lisible, écriture saisie) de num/den × π, simplifiée"""
    from fractions import Fraction
    q = Fraction(int(round(num)), den)
    if q.denominator == 1:
        return ('%dπ' % q.numerator, '%d\\pi' % q.numerator)
    return ('%d/%dπ' % (q.numerator, q.denominator),
            '\\dfrac{%d}{%d}\\pi' % (q.numerator, q.denominator))


# =============================================================================================
# 9dea9199 — 5-108, volume d'un prisme droit. P9.
# =============================================================================================

MSG_P9_1 = ('Tu as oublié de convertir : la hauteur est en décimètres, l\'aire de la base en '
            'centimètres carrés. Mets la hauteur en centimètres avant de calculer.')
MSG_P9_2 = ('Tu as divisé par 3 : c\'est la formule d\'une pyramide. Pour un prisme, le volume est '
            'l\'aire de la base multipliée par la hauteur.')
MSG_P9_3 = '$1~\\unit{dm} = 10~\\unit{cm}$, pas $100~\\unit{cm}$.'

P9_DM = variation(
    'Un **prisme droit** a pour base un pentagone d\'aire ${{B}}~\\unit{cm^2}$. Sa hauteur est '
    '${{h}}~\\unit{dm}$.\n\n```solide\nforme: prisme pentagone 3 6\n```\n\n'
    'Quel est son volume, en $\\unit{cm^3}$ ?\n\n$?~\\unit{cm^3}$',
    [var('m', '10..30'), var('B', 'eval:3*m'), var('h', '2..6'), var('H', 'eval:10*h')],
    [case('{{eval:B*H}}', [
        erreur('{{eval:B*h}}', MSG_P9_1, 'dm non convertis'),
        erreur('{{eval:B*H/3}}', MSG_P9_2, 'Divisé par 3'),
        erreur('{{eval:100*B*h}}', MSG_P9_3, 'Conversion par 100'),
    ])],
    [
        '**Volume d\'un prisme droit.** $\\text{Volume} = \\text{aire de la base} \\times \\text{hauteur}$. '
        'Le volume est demandé en $\\unit{cm^3}$ : la hauteur doit être en $\\unit{cm}$.',
        'Hauteur : ${{h}}~\\unit{dm} = {{H}}~\\unit{cm}$.',
        'Volume : ${{B}}~\\unit{cm^2} \\times {{H}}~\\unit{cm} = ' + couleur('{{eval:B*H}}~\\unit{cm^3}')
        + '$.',
    ],
    'L\'aire est en $\\unit{cm^2}$ et la hauteur en $\\unit{dm}$ : écris d\'abord la hauteur en '
    '$\\unit{cm}$.',
    [],
)


def specs_p9():
    out = []
    for B, h in ((30, 2), (45, 4)):
        v = tirage(P9_DM, m=B // 3, h=h)
        H = 10 * h
        out += [
            spec('Base %d cm², hauteur %d dm : %d' % (B, h, B * H), 0, v, 'correct', [str(B * H)]),
            spec('Base %d, hauteur %d dm : %d (dm non convertis)' % (B, h, B * h), 0, v, 'incorrect',
                 [str(B * h)], MSG_P9_1),
            spec('Base %d, hauteur %d dm : %d (divisé par 3)' % (B, h, B * H // 3), 0, v, 'incorrect',
                 [str(B * H // 3)], MSG_P9_2),
            spec('Base %d, hauteur %d dm : %d (conversion par 100)' % (B, h, 100 * B * h), 0, v,
                 'incorrect', [str(100 * B * h)], MSG_P9_3),
        ]
    return out


# =============================================================================================
# Écriture
# =============================================================================================

ajouter('cfb4c692', [P5_EXACT, P5_DEMI], specs_p5_exact() + [dict(s, variationIndex=1)
                                                             for s in specs_p5_demi()])
ajouter('28d7ad74', [P6_DISQUE, P6_DEMI], specs_p6())
ajouter('47971d3d', [P7_DM], specs_p7())
ajouter('35002b15', [P8_UNITES], specs_p8())
ajouter('9dea9199', [P9_DM], specs_p9())
print('R P5 demi-disque :', R_P5, '; R P6 disque :', R_P6_ENTIER, '; R P6 demi-disque :', R_P6_DEMI)
