"""Ajoute les variations validées à 7 modèles publiés de Seconde exportés de prod dans
scripts/questions/idees-2de-calcul-litteral-publies/ (chantier idees-2de-calcul-litteral, lot b).

Phase 0 validée par David le 2026-11-29 (« je te suis ») : fiches F2, F8, F9, F10, F12, F13, F14
(docs/archive/wip/idees-2de-calcul-litteral/idees-2de-calcul-litteral-fiches.md, § Décisions de David du journal : F2 réduite aux
résistances en parallèle, F8 aux tarifs et à la figure, F10 à une seule variation).
Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
seuls `variations` et `testSpecs` changent (les `options` et `shared` ne sont pas touchés : ils
jugent aussi les variations publiées).

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Pas de variable `e` ni `i` ; lettres dans un `{{eval}}` : variable `x|x`.
- Réponses `intervalles` (F9, F12, F13, F14) : pas d'erreurs prévues (nature exclue), erreurs typiques
  en specs `incorrect`. Les specs d'ensembles sont CALCULÉES par un solveur numérique indépendant
  (fractions exactes, échantillonnage des signes), pas recopiées des formules du modèle.
- F12 / F13 : racines entières (comme les variations publiées), l'ordre des racines est tiré (`oo`)
  et le tableau du corrigé s'écrit dans l'ordre croissant des racines (clés des cellules = valeurs).
- F12 / F13 : pas de tableau dans l'énoncé ; le coup de pouce propose d'en dresser un ; le corrigé,
  lui, en montre un (bloc ```variation, comme les modèles 2de-signes).
- F10 : la variation « m négatif » de la fiche existe déjà dans d15b096f (v2 : m de −5 à −2, ⩽). La
  variation écrite traite autre chose : inégalités STRICTES et écriture `p − kx` (coefficient
  négatif lu comme une soustraction), voir le rapport.

Usage : python3 docs/wip/questions/idees-2de-calcul-litteral-publies-b.py scripts/questions/idees-2de-calcul-litteral-publies
"""
import json
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'

# id court → (variations, specs) d'origine en prod (export commité)
ORIGINE = {'c1c9cfc3': (5, 12), 'ab668c94': (2, 6), 'bb5fa6ef': (3, 10), 'd15b096f': (3, 9),
           '71174c9c': (4, 8), '118c4696': (8, 12), '610a25fb': (3, 7)}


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


# ---------------------------------------------------------------------------------------------
# Outils communs : symboles, ensembles de solutions, tableaux de signes
# ---------------------------------------------------------------------------------------------

def SYM(v):
    """Symbole d'inégalité de la variable v : 0 <, 1 ⩽, 2 >, 3 ⩾ (même codage que bb5fa6ef)"""
    return ('{{if:%s==0|<|{{if:%s==1|\\leqslant |{{if:%s==2|>|\\geqslant }}}}}}' % (v, v, v))


SYM_LATEX = {0: '<', 1: '\\leqslant', 2: '>', 3: '\\geqslant'}
REL_PY = {0: '<', 1: '<=', 2: '>', 3: '>='}


def fac(a, b):
    """Facteur ax + b écrit comme dans les variations publiées (a = ±1 : sans chiffre)"""
    return ('{{if:%s==-1|-|}}{{if:%s*%s>1|{{%s}}|}}x{{%s;+}}' % (a, a, a, a, b))


def tree(levels, leaf, chosen=()):
    """Arbre de `{{if:…}}` : levels = liste de (conditions, valeurs) ; la dernière valeur est le
    « sinon ». leaf(*chosen) donne le texte d'une feuille."""
    if not levels:
        return leaf(*chosen)
    conds, values = levels[0]
    reste = levels[1:]
    s = ''
    for k, v in enumerate(values):
        branche = tree(reste, leaf, chosen + (v,))
        if k == len(values) - 1:
            s += branche
        else:
            s += '{{if:' + conds[k] + '|' + branche + '|'
    return s + '}}' * (len(values) - 1)


def lvl_sens(v='s'):
    return ([f'{v}==0', f'{v}==1', f'{v}==2'], [0, 1, 2, 3])


def runs_to_latex(tokens, isel, psel, sep=';'):
    """Ensemble de solutions : intervalles (isel, n+1 booléens) et points (psel, n booléens) retenus"""
    n = len(tokens)
    items = []
    for k in range(n + 1):
        items.append(isel[k])
        if k < n:
            items.append(psel[k])
    pieces = []
    k = 0
    while k < len(items):
        if not items[k]:
            k += 1
            continue
        start = k
        while k + 1 < len(items) and items[k + 1]:
            k += 1
        end = k
        k += 1
        if start == end and start % 2 == 1:
            pieces.append('\\{ ' + tokens[(start - 1) // 2] + ' \\}')
            continue
        if start % 2 == 0:
            ki = start // 2
            lo, lc = ('-\\infty', False) if ki == 0 else (tokens[ki - 1], False)
        else:
            lo, lc = tokens[(start - 1) // 2], True
        if end % 2 == 0:
            ki = end // 2
            hi, rc = ('+\\infty', False) if ki == n else (tokens[ki], False)
        else:
            hi, rc = tokens[(end - 1) // 2], True
        pieces.append(('[' if lc else ']') + lo + sep + hi + (']' if rc else '['))
    return '\\cup '.join(pieces) if sep != ';' else '\\cup'.join(pieces)


def fmt_fr(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ('-' if x < 0 else '') + '\\frac{%d}{%d}' % (abs(x.numerator), x.denominator)


def solve_num(f, roots, excl, rel):
    """Solveur numérique indépendant : signe de f échantillonné entre les racines (fractions
    exactes), valeurs exclues retirées. Rend l'ensemble en LaTeX tapé par l'élève."""
    pts = sorted(set(Fr(r) for r in roots))

    def ok(v):
        return {'<': v < 0, '<=': v <= 0, '>': v > 0, '>=': v >= 0}[rel]
    samples = [pts[0] - 1] + [(pts[k] + pts[k + 1]) / 2 for k in range(len(pts) - 1)] + [pts[-1] + 1]
    isel = [ok(f(x)) for x in samples]
    psel = [(p not in excl) and ok(f(p)) for p in pts]
    return runs_to_latex([fmt_fr(p) for p in pts], isel, psel)


def table(domain, rows):
    """Bloc ```variation : domain = jetons croissants ; rows = [(label, signes, marques)] avec
    signes = n+1 chaînes, marques = {jeton: 'z' | '||'} (clés = valeurs : l'ordre d'écriture est libre)"""
    n = len(domain)
    lines = ['```variation', 'variable: x', 'domain: -inf, ' + ', '.join(domain) + ', +inf', '']
    for label, signes, marques in rows:
        lines.append('sign: ' + label)
        bornes = ['-inf'] + domain + ['+inf']
        for k in range(n + 1):
            lines.append(f'  {bornes[k]},{bornes[k + 1]}: {signes[k]}')
        for tok, mk in marques.items():
            lines.append(f'  {tok}: {mk}')
        lines.append('')
    lines[-1] = '```'
    return '\n'.join(lines)


def cell_sg(cond, flip=False):
    """Signe + si cond (flip : inversé)"""
    return '{{if:%s|%s|%s}}' % (cond, '-' if flip else '+', '+' if flip else '-')


def facteur_signes(v, jr, n):
    """Signes d'un facteur ax + b (v = a) dont la racine est la jr-ième ; jr peut être une
    chaîne d'expression ('oo' = 0 ou 1) pour n = 2 colonnes"""
    gauche = '{{if:%s>0|-|+}}' % v
    droite = '{{if:%s>0|+|-}}' % v
    if isinstance(jr, int):
        return [gauche if i <= jr else droite for i in range(n + 1)]
    # jr = 'oo' : racine d'indice oo parmi 2 (intervalle du milieu : gauche si oo == 1)
    return [gauche, '{{if:%s==1|%s|%s}}' % (jr, gauche, droite), droite]


def large(s, si_large, si_strict):
    return '{{if:%s==1|%s|{{if:%s==3|%s|%s}}}}' % (s, si_large, s, si_large, si_strict)


# =============================================================================================
# c1c9cfc3 — 2-496, application numérique. F2 (réduite par David) : résistances en parallèle.
# =============================================================================================

ERR_R_INV = ('Cette somme vaut l\'inverse de $R$, pas $R$ : il reste à retourner la fraction.')
ERR_R_SERIE = ('Additionner $R_1$ et $R_2$ vaut pour des résistances en série. En parallèle, ce '
               'sont les inverses qui s\'additionnent.')
ERR_R_DEN = ('On n\'additionne pas des fractions en additionnant leurs dénominateurs : mets les '
             'deux fractions au même dénominateur.')

R_PARALLELE = variation(
    'En électricité, quand deux résistances sont montées **en parallèle**, la résistance '
    'équivalente $R$ vérifie $\\dfrac{1}{R}=\\dfrac{1}{R_1}+\\dfrac{1}{R_2}$ : $R$, $R_1$ et $R_2$ '
    'sont en ohms.\n\nCalcule la résistance équivalente $R$, en ohms, pour $R_1={{s}}$ et '
    '$R_2={{t}}$ (le résultat est un nombre entier).\n\n$R=?$',
    [var('p', '1..3'), var('g', '1..2'), var('q', 'eval:(p)+(g)'), var('k', '1..4'),
     var('s', 'eval:(k)*(p)*((p)+(q))'), var('t', 'eval:(k)*(q)*((p)+(q))'),
     var('w', 'eval:(k)*(p)*(q)')],
    [case('{{w}}', [
        erreur('\\frac{ {{eval:(s)+(t)}} }{ {{eval:(s)*(t)}} }', ERR_R_INV,
               'Inverse de R donné au lieu de R'),
        erreur('{{eval:(s)+(t)}}', ERR_R_SERIE, 'Résistances additionnées (montage en série)'),
        erreur('\\frac{1}{ {{eval:(s)+(t)}} }', ERR_R_DEN, 'Dénominateurs additionnés'),
    ])],
    [
        'La formule donne l\'inverse de $R$ : on calcule d\'abord la somme des deux fractions, puis '
        'on en déduit $R$.',
        '$$\\dfrac{1}{R}=\\dfrac{1}{ {{s}} }+\\dfrac{1}{ {{t}} }=\\dfrac{ {{t}} }{ {{eval:(s)*(t)}} }'
        '+\\dfrac{ {{s}} }{ {{eval:(s)*(t)}} }=\\dfrac{ {{eval:(s)+(t)}} }{ {{eval:(s)*(t)}} }'
        '=\\dfrac{1}{ {{w}} }$$',
        'Si $\\dfrac{1}{R}=\\dfrac{1}{ {{w}} }$, alors $R=' + couleur('{{w}}') + '$ ohms.',
    ],
    'Commence par additionner les deux fractions $\\dfrac{1}{R_1}$ et $\\dfrac{1}{R_2}$. Demande-toi '
    'ensuite ce que représente le résultat : est-ce $R$ ?',
)

# p = 1, q = 2, k = 2 : R1 = 2·1·3 = 6, R2 = 2·2·3 = 12, R = 2·1·2 = 4 (1/6 + 1/12 = 1/4)
V_R = {'p': 1, 'g': 1, 'q': 2, 'k': 2, 's': 6, 't': 12, 'w': 4}
V_R2 = {'p': 2, 'g': 1, 'q': 3, 'k': 1, 's': 10, 't': 15, 'w': 6}  # 1/10 + 1/15 = 1/6
SPECS_R = [
    spec('F2b : R1 = 6, R2 = 12 → R = 4', 0, V_R, 'correct', ['4']),
    spec('F2b : R1 = 10, R2 = 15 → R = 6', 0, V_R2, 'correct', ['6']),
    spec('F2b : fraction non réduite 24/6', 0, V_R, 'unoptimal_form', ['\\frac{24}{6}'],
         violations=['reducedFractions']),
    spec('F2b : inverse de R', 0, V_R, 'incorrect', ['\\frac{1}{4}'], ERR_R_INV),
    spec('F2b : somme R1 + R2', 0, V_R, 'incorrect', ['18'], ERR_R_SERIE),
    spec('F2b : 1/(R1 + R2)', 0, V_R, 'incorrect', ['\\frac{1}{18}'], ERR_R_DEN),
    spec('F2b : produit R1 × R2', 0, V_R, 'incorrect', ['72']),
]

ajouter('c1c9cfc3', [R_PARALLELE], SPECS_R)



# =============================================================================================
# ab668c94 — 2-278, mettre en inéquation. F8 (réduite par David) : tarifs, figure. Deux cases :
# le choix de l'inéquation (case choix, sans erreurs prévues) puis la valeur entière.
# =============================================================================================

SYMW = '{{if:w==0|<|\\leqslant }}'
SYMW_INV = '{{if:w==0|>|\\geqslant }}'
SYMF = '{{if:w==0|\\leqslant |<}}'  # figure : w = 0 « ne pas dépasser » (⩽), w = 1 strict

ERR_T_STRICT = ('Regarde si l\'inégalité est stricte ou large : le nombre où les deux tarifs sont '
                'égaux est-il lui-même solution ?')
ERR_T_FLOOR = ('Tu as arrondi du mauvais côté : le nombre de séances doit vérifier l\'inégalité '
               'de l\'énoncé.')
ERR_T_DIV = ('Les termes en $x$ sont des deux côtés : regroupe-les avant de diviser, par la '
             'différence des deux prix par séance.')
ERR_F_STRICT = ('Regarde si l\'inégalité est stricte ou large : la valeur où le périmètre est '
                'égal à la limite est-elle solution ?')
ERR_F_ARRONDI = ('Tu as arrondi du mauvais côté : la valeur de $x$ doit vérifier l\'inégalité de '
                 'l\'énoncé.')
ERR_F_DEMI = ('Tu as résolu avec le demi-périmètre : le périmètre compte chaque côté du '
              'rectangle deux fois.')

# Tarif A : abonnement f puis a € par séance ; tarif B : b = a + g € par séance, sans abonnement.
# w = 0 : « strictement moins cher » (<) ; w = 1 : « ne coûte pas plus cher » (⩽).
# f < gx (w = 0) : plus petit entier floor(f/g) + 1 ; f ⩽ gx (w = 1) : ceil(f/g).
CEIL_T = '{{eval:-floor(-(f)/(g))}}'
FLOOR1_T = '{{eval:floor((f)/(g))+1}}'
AB_TARIFS = variation(
    'Une salle de sport propose deux formules. **Tarif A** : un abonnement de ${{f}}~\\unit{€}$, '
    'puis ${{a}}~\\unit{€}$ par séance. **Tarif B** : ${{b}}~\\unit{€}$ par séance, sans '
    'abonnement. On note $x$ le nombre de séances.\n\n'
    'Léo veut que le tarif A {{if:w==0|soit **strictement moins cher** que|'
    'ne coûte **pas plus cher** que}} le tarif B.\n\n'
    'Quelle inéquation traduit la situation ?\n\n'
    '```choix\n'
    '- ${{f}}+{{a}}x' + SYMW + '{{b}}x$\n'
    '- ${{f}}+{{a}}x{{if:w==0|\\leqslant |<}}{{b}}x$\n'
    '- ${{f}}+{{a}}x' + SYMW_INV + '{{b}}x$\n'
    '- ${{f}}+{{b}}x' + SYMW + '{{a}}x$\n'
    '```\n\n'
    'Combien de séances faut-il faire au minimum ?\n\n$$?$$',
    [var('a', '3..8'), var('g', '2..6'), var('b', 'eval:(a)+(g)'), var('m', '4..14'), var('t', '0..1'), var('j', '1..5'),
     var('f', 'eval:(g)*(m)+(t)*(j)'),
     var('w', '0..1')],
    [case('0'),
     case(si('w==0', FLOOR1_T, CEIL_T), [
         erreur(si('w==0', CEIL_T, FLOOR1_T), ERR_T_STRICT,
                'Inégalité stricte et large confondues'),
         erreur('{{eval:floor((f)/(g))}}', ERR_T_FLOOR, 'Arrondi à l\'entier inférieur'),
         erreur(si('w==0', '{{eval:floor((f)/(a))+1}}', '{{eval:-floor(-(f)/(a))}}'), ERR_T_DIV,
                'Division par le prix du tarif A seul'),
     ])],
    [
        'Le tarif A coûte ${{f}}+{{a}}x$ et le tarif B ${{b}}x$. '
        '{{if:w==0|« **Strictement moins cher** » se traduit par « $<$ ».|'
        '« Ne coûte **pas plus cher** » se traduit par « $\\leqslant$ » (l\'égalité est permise).}}',
        '$$' + couleur('{{f}}+{{a}}x' + SYMW + '{{b}}x') + '\\iff {{f}}' + SYMW
        + '{{g}}x\\iff x' + SYMW_INV + '\\dfrac{ {{f}} }{ {{g}} }$$',
        'On divise par ${{g}}$, un nombre positif : le sens ne change pas. Le plus petit nombre '
        'entier de séances qui convient est $'
        + couleur('{{if:w==0|' + FLOOR1_T + '|' + CEIL_T + '}}', P1) + '$.',
    ],
    'Écris le prix de chaque tarif en fonction de $x$, puis demande-toi si « moins cher » et « pas '
    'plus cher » désignent la même inégalité.',
)

# Rectangle de côtés x et x + a ; périmètre 4x + 2a ; w = 0 : « ne doit pas dépasser » (⩽) ;
# w = 1 : « strictement inférieur » (<). Plus grand entier : floor((P − 2a)/4) ou ceil(...) − 1.
FL_F = '{{eval:floor(((P)-2*(a))/4)}}'
CE_F = '{{eval:-floor(-((P)-2*(a))/4)}}'
CE1_F = '{{eval:-floor(-((P)-2*(a))/4)-1}}'
AB_FIGURE = variation(
    'Un rectangle a pour côtés $x$ et $x+{{a}}$, en cm. Son périmètre '
    '{{if:w==0|ne doit **pas dépasser**|doit être **strictement inférieur à**}} '
    '${{P}}~\\unit{cm}$.\n\n'
    'Quelle inéquation traduit la situation ?\n\n'
    '```choix\n'
    '- $2x+2(x+{{a}})' + SYMF + '{{P}}$\n'
    '- $2x+2(x+{{a}}){{if:w==0|<|\\leqslant }}{{P}}$\n'
    '- $x+(x+{{a}})' + SYMF + '{{P}}$\n'
    '- $x(x+{{a}})' + SYMF + '{{P}}$\n'
    '```\n\n'
    'Quelle est la plus grande valeur entière de $x$, en cm ?\n\n$$?~\\unit{cm}$$',
    [var('a', '2..9'), var('m', '6..15'), var('t', '0..1'), var('j', '1..3'),
     var('P', 'eval:2*(a)+4*(m)+(t)*(j)'), var('w', '0..1')],
    [case('0'),
     case(si('w==0', FL_F, CE1_F), [
         erreur(si('w==0', CE1_F, FL_F), ERR_F_STRICT, 'Inégalité stricte et large confondues'),
         erreur(CE_F, ERR_F_ARRONDI, 'Arrondi à l\'entier supérieur'),
         erreur(si('w==0', '{{eval:floor(((P)-(a))/2)}}', '{{eval:-floor(-((P)-(a))/2)-1}}'),
                ERR_F_DEMI, 'Demi-périmètre (le 2 oublié)'),
     ])],
    [
        'Le périmètre est la somme des quatre côtés : $x+(x+{{a}})+x+(x+{{a}})=2x+2(x+{{a}})$. '
        '{{if:w==0|« Ne doit pas dépasser » se traduit par « $\\leqslant$ ».|'
        '« Strictement inférieur » se traduit par « $<$ ».}}',
        '$$' + couleur('2x+2(x+{{a}})' + SYMF + '{{P}}') + '\\iff 4x+{{eval:2*(a)}}' + SYMF
        + '{{P}}\\iff 4x' + SYMF + '{{eval:(P)-2*(a)}}\\iff x' + SYMF
        + '\\dfrac{ {{eval:(P)-2*(a)}} }{4}$$',
        'On divise par $4$, un nombre positif : le sens ne change pas. La plus grande valeur '
        'entière de $x$ est $' + couleur('{{if:w==0|' + FL_F + '|' + CE1_F + '}}', P1)
        + '~\\unit{cm}$.',
    ],
    'Le périmètre d\'un rectangle compte chaque côté deux fois. Attention : « ne pas dépasser » et '
    '« strictement inférieur » ne donnent pas la même inégalité.',
)

SPECS_AB = [
    spec('F8a : 42 + 5x < 12x : 7 séances', 0, {'a': 5, 'g': 7, 'f': 42, 'w': 0}, 'correct',
         ['0', '7']),
    spec('F8a : 40 + 5x < 12x : 6 séances', 0, {'a': 5, 'g': 7, 'f': 40, 'w': 0}, 'correct',
         ['0', '6']),
    spec('F8a : 42 + 5x ⩽ 12x : 6 séances', 0, {'a': 5, 'g': 7, 'f': 42, 'w': 1}, 'correct',
         ['0', '6']),
    spec('F8a : égalité comptée pour une inégalité stricte', 0,
         {'a': 5, 'g': 7, 'f': 42, 'w': 0}, 'incorrect', ['0', '6'], ERR_T_STRICT),
    spec('F8a : inégalité large lue comme stricte', 0, {'a': 5, 'g': 7, 'f': 42, 'w': 1},
         'incorrect', ['0', '7'], ERR_T_STRICT),
    spec('F8a : arrondi à l\'entier inférieur', 0, {'a': 5, 'g': 7, 'f': 40, 'w': 0}, 'incorrect',
         ['0', '5'], ERR_T_FLOOR),
    spec('F8a : division par a seul', 0, {'a': 5, 'g': 7, 'f': 40, 'w': 0}, 'incorrect',
         ['0', '9'], ERR_T_DIV),
    spec('F8a : inégalité de sens inverse', 0, {'a': 5, 'g': 7, 'f': 40, 'w': 0}, 'incorrect',
         ['2', '6']),
    spec('F8a : tarifs échangés', 0, {'a': 5, 'g': 7, 'f': 40, 'w': 0}, 'incorrect', ['3', '6']),
    spec('F8b : 4x + 6 ⩽ 50 : x = 11', 1, {'a': 3, 'P': 50, 'w': 0}, 'correct', ['0', '11']),
    spec('F8b : 4x + 6 < 50 : x = 10', 1, {'a': 3, 'P': 50, 'w': 1}, 'correct', ['0', '10']),
    spec('F8b : 4x + 8 ⩽ 45 : x = 9', 1, {'a': 4, 'P': 45, 'w': 0}, 'correct', ['0', '9']),
    spec('F8b : strict sans égalité : 9', 1, {'a': 4, 'P': 45, 'w': 1}, 'correct', ['0', '9']),
    spec('F8b : « ne pas dépasser » lu comme strict', 1, {'a': 3, 'P': 50, 'w': 0}, 'incorrect',
         ['0', '10'], ERR_F_STRICT),
    spec('F8b : « strictement inférieur » lu comme large', 1, {'a': 3, 'P': 50, 'w': 1},
         'incorrect', ['0', '11'], ERR_F_STRICT),
    spec('F8b : arrondi à l\'entier supérieur', 1, {'a': 4, 'P': 45, 'w': 0}, 'incorrect',
         ['0', '10'], ERR_F_ARRONDI),
    spec('F8b : demi-périmètre', 1, {'a': 3, 'P': 50, 'w': 0}, 'incorrect', ['0', '23'],
         ERR_F_DEMI),
    spec('F8b : sans le 2 dans l\'inéquation', 1, {'a': 3, 'P': 50, 'w': 0}, 'incorrect',
         ['2', '11']),
    spec('F8b : aire au lieu du périmètre', 1, {'a': 3, 'P': 50, 'w': 0}, 'incorrect',
         ['3', '11']),
]

ajouter('ab668c94', [AB_TARIFS, AB_FIGURE], SPECS_AB)


# =============================================================================================
# bb5fa6ef — 2-280, inéquation ax + b ⩾ cx + d. F9 : (v4) a(bx + c) ⩽ dx + g ; (v5) (ax + b)/c < d.
# Ensembles de solutions (`intervalles`, hérité de `shared`) : pas d'erreurs prévues, erreurs
# typiques en specs `incorrect`. s : 0 <, 1 ⩽, 2 >, 3 ⩾ ; sp = sens après division par un négatif.
# =============================================================================================

def borne_ens(sp, r, disp=False):
    """Solution x SENS r selon sp (0 <, 1 ⩽, 2 >, 3 ⩾), r = texte de la valeur"""
    sep = '\\,;' if disp else ';'
    lb = '\\left' if disp else ''
    rb = '\\right' if disp else ''
    return ('{{if:%s==0|%s]-\\infty%s%s%s[|{{if:%s==1|%s]-\\infty%s%s%s]|'
            '{{if:%s==2|%s]%s%s+\\infty%s[|%s[%s%s+\\infty%s[}}}}}}'
            % (sp, lb, sep, r, rb, sp, lb, sep, r, rb, sp, lb, r, sep, rb, lb, r, sep, rb))


R_DIST = '{{eval:((g)-(a)*(c))/((a)*(b)-(d))}}'
F9_DIST = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation ${{a}}({{eval:(b)*x+(c)}})' + SYM('s')
    + '{{eval:(d)*x+(g)}}$.\n\nL\'ensemble des solutions est $S=?$.',
    [var('x', 'x|x'), var('a', '2..5;±'), var('b', '1..4;±'), var('c', '1..9;±'),
     var('d', '1..9;±'), var('g', '1..9;±'), var('s', '0..3'), var('h', '0..1'),
     var('u', 'eval:(a)*(b)-(d)'), var('n', 'eval:(g)-(a)*(c)'),
     var('sp', 'eval:(s)+2*(h)-4*floor(((s)+2*(h))/4)')],
    [case(borne_ens('sp', R_DIST))],
    [
        'On développe le membre de gauche : ${{a}}({{eval:(b)*x+(c)}})={{eval:(a)*(b)*x+(a)*(c)}}$.',
        '$${{eval:(a)*(b)*x+(a)*(c)}}' + SYM('s') + '{{eval:(d)*x+(g)}}\\iff {{eval:(u)*x}}'
        + SYM('s') + '{{n}}$$',
        'On regroupe les termes en $x$ d\'un côté et les nombres de l\'autre, puis on divise par '
        '${{u}}$, un nombre {{if:h==0|**positif** : le sens **ne change pas**.|'
        '**négatif** : le sens **change**.}} $x' + SYM('sp') + R_DIST + '$.',
        '$S=' + couleur(borne_ens('sp', R_DIST, True)) + '$.',
    ],
    'Développe d\'abord le membre de gauche, puis regroupe les termes en $x$ d\'un côté et les '
    'nombres de l\'autre. Regarde le signe du nombre par lequel tu divises.',
    ['(1-2*(h))*(u) > 0'],
)

R_FRAC = '{{eval:((c)*(d)-(b))/(a)}}'
F9_FRAC = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $\\dfrac{ {{eval:(a)*x+(b)}} }{ {{c}} }' + SYM('s')
    + '{{d}}$.\n\nL\'ensemble des solutions est $S=?$.',
    [var('x', 'x|x'), var('ha', '0..1'), var('hc', '0..1'), var('m', '1..5'), var('k', '2..5'),
     var('a', 'eval:(1-2*(ha))*(m)'), var('c', 'eval:(1-2*(hc))*(k)'), var('b', '1..9;±'),
     var('d', '1..9;±'), var('s', '0..3'),
     var('s1', 'eval:(s)+2*(hc)-4*floor(((s)+2*(hc))/4)'),
     var('sp', 'eval:(s)+2*(hc)+2*(ha)-4*floor(((s)+2*(hc)+2*(ha))/4)')],
    [case(borne_ens('sp', R_FRAC))],
    [
        'On multiplie les deux membres par ${{c}}$, un nombre {{if:hc==0|**positif** : le sens '
        '**ne change pas**.|**négatif** : le sens **change**.}}',
        '$$\\dfrac{ {{eval:(a)*x+(b)}} }{ {{c}} }' + SYM('s') + '{{d}}\\iff {{eval:(a)*x+(b)}}'
        + SYM('s1') + '{{eval:(c)*(d)}}\\iff {{eval:(a)*x}}' + SYM('s1') + '{{eval:(c)*(d)-(b)}}$$',
        'On divise par ${{a}}$, un nombre {{if:ha==0|**positif** : le sens **ne change pas**.|'
        '**négatif** : le sens **change**.}} $x' + SYM('sp') + R_FRAC + '$.',
        '$S=' + couleur(borne_ens('sp', R_FRAC, True)) + '$.',
    ],
    'Pour supprimer le dénominateur, multiplie les deux membres par le même nombre. Le sens de '
    'l\'inégalité change chaque fois que ce nombre est négatif.',
)


def sol_aff(sp, r):
    r = fmt_fr(r)
    return {0: ']-\\infty;%s[', 1: ']-\\infty;%s]', 2: ']%s;+\\infty[', 3: '[%s;+\\infty['}[sp] % r


# (v4) 2(3x − 1) ⩽ 4x + 5 : 2x ⩽ 7, x ⩽ 7/2 (u = 2 > 0)
V_D1 = {'a': 2, 'b': 3, 'c': -1, 'd': 4, 'g': 5, 's': 1, 'h': 0}
# (v4) 2(x + 5) < 6x + 1 : −4x < −9, x > 9/4 (u = −4 < 0)
V_D2 = {'a': 2, 'b': 1, 'c': 5, 'd': 6, 'g': 1, 's': 0, 'h': 1}
# (v5) (3x − 5)/(−2) > 4 : x < −1 (c < 0, a > 0)
V_Q1 = {'ha': 0, 'hc': 1, 'm': 3, 'k': 2, 'b': -5, 'd': 4, 's': 2}
# (v5) (−2x + 1)/3 ⩾ 2 : x ⩽ −5/2 (c > 0, a < 0)
V_Q2 = {'ha': 1, 'hc': 0, 'm': 2, 'k': 3, 'b': 1, 'd': 2, 's': 3}
SPECS_BB = [
    spec('F9a : 2(3x − 1) ⩽ 4x + 5 : S = ]−∞ ; 7/2]', 0, V_D1, 'correct', [sol_aff(1, Fr(7, 2))]),
    spec('F9a : écriture décimale ]−∞ ; 3,5]', 0, V_D1, 'correct', [']-\\infty;3{,}5]']),
    spec('F9a : distribution oubliée sur c', 0, V_D1, 'incorrect', [sol_aff(1, 3)]),
    spec('F9a : crochet ouvert', 0, V_D1, 'incorrect', [sol_aff(0, Fr(7, 2))]),
    spec('F9a : sens inversé', 0, V_D1, 'incorrect', [sol_aff(3, Fr(7, 2))]),
    spec('F9a : 2(x + 5) < 6x + 1 : division par −4, S = ]9/4 ; +∞[', 0, V_D2, 'correct',
         [sol_aff(2, Fr(9, 4))]),
    spec('F9a : sens gardé après division par un négatif', 0, V_D2, 'incorrect',
         [sol_aff(0, Fr(9, 4))]),
    spec('F9a : crochet fermé pour une inégalité stricte', 0, V_D2, 'incorrect',
         [sol_aff(3, Fr(9, 4))]),
    spec('F9b : (3x − 5)/(−2) > 4 : S = ]−∞ ; −1[', 1, V_Q1, 'correct', [sol_aff(0, -1)]),
    spec('F9b : multiplication par −2 sans changer le sens', 1, V_Q1, 'incorrect',
         [sol_aff(2, -1)]),
    spec('F9b : (−2x + 1)/3 ⩾ 2 : S = ]−∞ ; −5/2]', 1, V_Q2, 'correct', [sol_aff(1, Fr(-5, 2))]),
    spec('F9b : division par −2 sans changer le sens', 1, V_Q2, 'incorrect',
         [sol_aff(3, Fr(-5, 2))]),
    spec('F9b : b ajouté au lieu d\'être retiré', 1, V_Q2, 'incorrect', [sol_aff(1, Fr(-7, 2))]),
]

ajouter('bb5fa6ef', [F9_DIST, F9_FRAC], SPECS_BB)


# =============================================================================================
# d15b096f — 2-424, multiplier une inégalité par un réel. F10 (réduite par David à la première
# variation, « m négatif »). La variation « a ⩽ x ⩽ b, m de −5 à −2 » EXISTE DÉJÀ (v2 de prod) :
# on écrit donc une variation voisine qui ne la répète pas : inégalités STRICTES, expression
# écrite p − kx (le coefficient négatif se lit comme une soustraction, une erreur de plus : le
# signe −), bornes de x entières de signe quelconque.
# =============================================================================================

ERR_E_SENS = ('Multiplier par un nombre négatif change le sens des inégalités : la plus petite '
              'valeur de l\'expression correspond à la plus grande valeur de $x$.')
ERR_E_P = 'Après la multiplication, il faut aussi ajouter ${{p}}$ à chaque borne.'
ERR_E_SIGN = ('Ici on retranche le terme en $x$ : le signe $-$ compte dans le calcul de chaque '
              'borne.')

F10_STRICT = variation(
    'On sait que ${{a}}<x<{{b}}$.\n\nEncadre $f(x)={{p}}-{{k}}x$.\n\n$$?<{{p}}-{{k}}x<?$$',
    [var('a', '-6..3!0'), var('d', '2..7'), var('b', 'eval:(a)+(d)'), var('k', '2..6'),
     var('p', '1..12')],
    [case('{{eval:(p)-(k)*(b)}}', [
              erreur('{{eval:(p)-(k)*(a)}}', ERR_E_SENS, 'Bornes dans le désordre (sens non changé)'),
              erreur('{{eval:-(k)*(b)}}', ERR_E_P, 'Terme constant oublié'),
              erreur('{{eval:(p)+(k)*(b)}}', ERR_E_SIGN, 'Signe − du terme en x oublié'),
          ]),
     case('{{eval:(p)-(k)*(a)}}', [
              erreur('{{eval:(p)-(k)*(b)}}', ERR_E_SENS, 'Bornes dans le désordre (sens non changé)'),
              erreur('{{eval:-(k)*(a)}}', ERR_E_P, 'Terme constant oublié'),
              erreur('{{eval:(p)+(k)*(a)}}', ERR_E_SIGN, 'Signe − du terme en x oublié'),
          ])],
    [
        'On écrit ${{p}}-{{k}}x={{p}}+({{eval:-(k)}})x$ et on multiplie d\'abord l\'encadrement par '
        '${{eval:-(k)}}$, un réel **négatif** : **le sens des inégalités change**.',
        '$${{eval:-(k)*(a)}}>{{eval:-(k)}}x>{{eval:-(k)*(b)}}$$',
        'On ajoute ${{p}}$ à chaque membre (le sens ne change pas) :',
        '$$' + couleur('{{eval:(p)-(k)*(b)}}') + '<{{p}}-{{k}}x<'
        + couleur('{{eval:(p)-(k)*(a)}}', P1) + '$$',
        'C\'est le **sens de variation** de la fonction affine $f$ : son coefficient ${{eval:-(k)}}$ '
        'est négatif, $f$ est **décroissante**, donc $f({{b}})<f(x)<f({{a}})$ : l\'ordre des '
        'images est inversé.',
    ],
    'Pars de l\'encadrement de $x$ : multiplie-le par ${{eval:-(k)}}$ (attention au sens des '
    'inégalités), puis ajoute ${{p}}$.',
    ['(b) != 0'],
)

V_E = {'a': -1, 'd': 5, 'b': 4, 'k': 3, 'p': 7}  # −1 < x < 4 : −5 < 7 − 3x < 10


def msg_p(p):
    return f'Après la multiplication, il faut aussi ajouter ${p}$ à chaque borne.'


SPECS_D15 = [
    spec('F10b : −1 < x < 4 : −5 < 7 − 3x < 10', 0, V_E, 'correct', ['-5', '10']),
    spec('F10b : bornes dans le désordre', 0, {**V_E}, 'incorrect', ['10', '10'], ERR_E_SENS),
    spec('F10b : bornes dans le désordre (borne haute)', 0, V_E, 'incorrect', ['-5', '-5'],
         ERR_E_SENS),
    spec('F10b : terme constant oublié (borne basse)', 0, V_E, 'incorrect', ['-12', '10'],
         msg_p(7)),
    spec('F10b : terme constant oublié (borne haute)', 0, V_E, 'incorrect', ['-5', '3'],
         msg_p(7)),
    spec('F10b : signe − oublié (borne basse)', 0, V_E, 'incorrect', ['19', '10'], ERR_E_SIGN),
    spec('F10b : signe − oublié (borne haute)', 0, V_E, 'incorrect', ['-5', '4'], ERR_E_SIGN),
    spec('F10b : −4 < x < 1 : 5 − 2x', 0, {'a': -4, 'd': 5, 'b': 1, 'k': 2, 'p': 5}, 'correct',
         ['3', '13']),
]

# F10 retirée par David le 2026-11-29 (« je te suis ») : la variation « m négatif » existe déjà
# (v2 de d15b096f), la voisine écrite n'apportait presque rien. d15b096f n'est pas modifié.
# ajouter('d15b096f', [F10_STRICT], SPECS_D15)


# =============================================================================================
# 71174c9c — 2-450, inéquation produit. F12 : SANS tableau dans l'énoncé (les 4 variations de prod
# le donnent) ; le coup de pouce propose d'en dresser un, le corrigé en montre un.
#   v5 : deux facteurs (quatre sens tirés) ; v6 : trois facteurs ; v7 : (ax + b)²(cx + d),
#   réponse avec un point isolé ou exclu.
# Racines entières (comme les variations publiées), tirées dans l'ordre croissant : `oo` dit si la
# racine du facteur au carré (v7) / du numérateur (F13) est la plus petite (0) ou la plus grande (1).
# Cases `intervalles` : pas d'erreurs prévues ; erreurs typiques en specs `incorrect`.
# =============================================================================================

CONSIGNE_S = ('Écris l\'ensemble des solutions sous la forme d\'un intervalle ou d\'une réunion '
              'd\'intervalles.\n\n$S=?$')
CONSIGNE_S_POINT = ('Écris l\'ensemble des solutions avec des intervalles, des réunions '
                    'd\'intervalles et, si besoin, un point isolé écrit $\\{ a \\}$.\n\n$S=?$')
HINT_PRODUIT = ('Cherche les valeurs de $x$ qui annulent chaque facteur, puis dresse un tableau de '
                'signes : une ligne par facteur et une ligne pour le produit.')


def facteur_signes_oo(v, cond_milieu_gauche):
    """Signes d'un facteur ax + b sur 3 colonnes dont l'intervalle du milieu dépend de oo"""
    gauche = '{{if:%s>0|-|+}}' % v
    droite = '{{if:%s>0|+|-}}' % v
    return [gauche, '{{if:%s|%s|%s}}' % (cond_milieu_gauche, gauche, droite), droite]


def signes_produit(pos_cond, n):
    """Signes d'un produit de n facteurs simples sur n + 1 colonnes (droite : + si pos_cond)"""
    return [cell_sg(pos_cond, (n - i) % 2 == 1) for i in range(n + 1)]


def reponse(levels, leaf, disp=False):
    return tree(levels, leaf)


def intervalles_signes(signes_plus, want, large_, jetons, points_ok=None):
    """signes_plus : liste de +1/-1 par intervalle ; want : +1/-1 ; large_ : zéros inclus"""
    n = len(jetons)
    isel = [sg == want for sg in signes_plus]
    pts = points_ok if points_ok is not None else [large_] * n
    return isel, pts


def want_de(s):
    return -1 if s < 2 else 1  # s : 0 <, 1 ⩽, 2 >, 3 ⩾


def large_de(s):
    return s in (1, 3)


def feuille_produit(jetons, signes_fn, sep):
    """Feuille d'arbre pour un produit de facteurs simples ; signes_fn(*choisis) → (signes, pts?)"""
    def leaf(*chosen):
        s = chosen[-1]
        signes = signes_fn(*chosen[:-1])
        isel = [sg == want_de(s) for sg in signes]
        psel = [large_de(s)] * len(jetons)
        return runs_to_latex(jetons, isel, psel, sep)
    return leaf


# --- v5 : (ax + b)(cx + d) --------------------------------------------------------------------
FA, FC = fac('a', 'b'), fac('c', 'd')
JET2 = ['{{ra}}', '{{rb}}']
LV2 = [(['ac>0'], [True, False]), lvl_sens()]


def sg2(pos):
    sg = 1 if pos else -1
    return [sg, -sg, sg]


F12_DEUX = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $'
    + '{{if:sw==0|(' + FA + ')(' + FC + ')|(' + FC + ')(' + FA + ')}}' + SYM('s') + '0$.\n\n'
    + CONSIGNE_S,
    [var('a', '1..3;±'), var('ra', '-6..6!0'), var('b', 'eval:-(a)*(ra)'), var('c', '1..3;±'),
     var('rb', '-6..6!0'), var('d', 'eval:-(c)*(rb)'), var('ac', 'eval:(a)*(c)'),
     var('sw', '0..1'), var('s', '0..3')],
    [case(tree(LV2, feuille_produit(JET2, sg2, ';')), extra={'answerKind': 'intervalles'})],
    [
        'On note $A(x)$ le produit. Il s\'annule quand l\'un de ses facteurs s\'annule : on cherche '
        'd\'abord les valeurs de $x$ qui annulent chaque facteur.',
        '$${{if:sw==0|' + FA + '|' + FC + '}}=0\\iff x=' + couleur('{{if:sw==0|{{ra}}|{{rb}}}}')
        + '\\qquad ' + '{{if:sw==0|' + FC + '|' + FA + '}}=0\\iff x='
        + couleur('{{if:sw==0|{{rb}}|{{ra}}}}', P1) + '$$',
        'On range les racines dans l\'ordre croissant et on dresse le tableau de signes :',
        table(JET2, [(FA, facteur_signes('a', 0, 2), {'{{ra}}': 'z'}),
                     (FC, facteur_signes('c', 1, 2), {'{{rb}}': 'z'}),
                     ('A(x)', signes_produit('ac>0', 2), {'{{ra}}': 'z', '{{rb}}': 'z'})]),
        'On cherche les valeurs de $x$ pour lesquelles $A(x)' + SYM('s') + '0$ : on garde les '
        'intervalles où la ligne de $A(x)$ porte {{if:s<2|$-$|$+$}}'
        + large('s', ', **et** les valeurs où elle porte $0$.', ', **sans** les valeurs où elle '
                'porte $0$.'),
        '$S=' + couleur(tree(LV2, feuille_produit(JET2, sg2, '\\,;'))) + '$.',
    ],
    HINT_PRODUIT,
    ['ra < rb'],
)


# --- v6 : trois facteurs ----------------------------------------------------------------------
FG = fac('g', 'h')
JET3 = ['{{ra}}', '{{rb}}', '{{rc}}']
LV3 = [(['pf>0'], [True, False]), lvl_sens()]


def sg3(pos):
    sg = 1 if pos else -1
    return [-sg, sg, -sg, sg]


F12_TROIS = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $'
    + '{{if:sw==0|(' + FA + ')(' + FC + ')(' + FG + ')|{{if:sw==1|(' + FC + ')(' + FG + ')(' + FA
    + ')|(' + FG + ')(' + FA + ')(' + FC + ')}}}}' + SYM('s') + '0$.\n\n' + CONSIGNE_S,
    [var('a', '1..2;±'), var('ra', '-6..6!0'), var('b', 'eval:-(a)*(ra)'), var('c', '1..2;±'),
     var('rb', '-6..6!0'), var('d', 'eval:-(c)*(rb)'), var('g', '1..2;±'),
     var('rc', '-6..6!0'), var('h', 'eval:-(g)*(rc)'), var('pf', 'eval:(a)*(c)*(g)'),
     var('sw', '0..2'), var('s', '0..3')],
    [case(tree(LV3, feuille_produit(JET3, sg3, ';')), extra={'answerKind': 'intervalles'})],
    [
        'On note $A(x)$ le produit. Il s\'annule quand l\'un de ses facteurs s\'annule : on cherche '
        'd\'abord les valeurs de $x$ qui annulent chaque facteur.',
        '$$' + FA + '=0\\iff x=' + couleur('{{ra}}') + '\\qquad ' + FC + '=0\\iff x='
        + couleur('{{rb}}', P1) + '\\qquad ' + FG + '=0\\iff x=' + couleur('{{rc}}') + '$$',
        'On range les racines dans l\'ordre croissant et on dresse le tableau de signes :',
        table(JET3, [(FA, facteur_signes('a', 0, 3), {'{{ra}}': 'z'}),
                     (FC, facteur_signes('c', 1, 3), {'{{rb}}': 'z'}),
                     (FG, facteur_signes('g', 2, 3), {'{{rc}}': 'z'}),
                     ('A(x)', signes_produit('pf>0', 3),
                      {'{{ra}}': 'z', '{{rb}}': 'z', '{{rc}}': 'z'})]),
        'On cherche les valeurs de $x$ pour lesquelles $A(x)' + SYM('s') + '0$ : on garde les '
        'intervalles où la ligne de $A(x)$ porte {{if:s<2|$-$|$+$}}'
        + large('s', ', **et** les valeurs où elle porte $0$.', ', **sans** les valeurs où elle '
                'porte $0$.'),
        '$S=' + couleur(tree(LV3, feuille_produit(JET3, sg3, '\\,;'))) + '$.',
    ],
    HINT_PRODUIT,
    ['ra < rb', 'rb < rc'],
)


# --- v7 : (ax + b)²(cx + d) -------------------------------------------------------------------
JETO = ['{{rl}}', '{{rh}}']
LV7 = [(['oo==0'], [0, 1]), (['c>0'], [True, False]), lvl_sens()]


def feuille_carre(sep):
    def leaf(oo, cpos, s):
        jc = 1 - oo
        sgc = 1 if cpos else -1
        signes = [(-sgc if i <= jc else sgc) for i in range(3)]
        isel = [sg == want_de(s) for sg in signes]
        return runs_to_latex(JETO, isel, [large_de(s)] * 2, sep)
    return leaf


F12_CARRE = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $(' + FA + ')^2(' + FC + ')' + SYM('s') + '0$.\n\n'
    + CONSIGNE_S_POINT,
    [var('a', '1..3;±'), var('rl', '-6..6!0'), var('rh', '-6..6!0'), var('oo', '0..1'),
     var('ra', 'eval:(1-(oo))*(rl)+(oo)*(rh)'), var('rb', 'eval:(oo)*(rl)+(1-(oo))*(rh)'),
     var('b', 'eval:-(a)*(ra)'), var('c', '1..3;±'), var('d', 'eval:-(c)*(rb)'),
     var('s', '0..3')],
    [case(tree(LV7, feuille_carre(';')), extra={'answerKind': 'intervalles'})],
    [
        'On note $A(x)$ le produit. Les valeurs de $x$ qui annulent un facteur sont $' + couleur('{{ra}}') + '$ (pour $'
        + FA + '$, facteur au carré) et $' + couleur('{{rb}}', P1) + '$ (pour $' + FC + '$).',
        'Un carré est toujours positif ou nul, et nul seulement pour $x={{ra}}$ : en dehors de '
        'cette valeur, le produit a le signe de $' + FC + '$. Tableau de signes :',
        table(JETO, [('(' + FA + ')^2', ['+', '+', '+'], {'{{ra}}': 'z'}),
                     (FC, facteur_signes_oo('c', 'oo==0'), {'{{rb}}': 'z'}),
                     ('A(x)', facteur_signes_oo('c', 'oo==0'), {'{{ra}}': 'z', '{{rb}}': 'z'})]),
        'On cherche les valeurs de $x$ pour lesquelles $A(x)' + SYM('s') + '0$ : on garde les '
        'intervalles où la ligne de $A(x)$ porte {{if:s<2|$-$|$+$}}'
        + large('s', ', **et** les valeurs où elle porte $0$ : ${{ra}}$ et ${{rb}}$ sont des '
                'solutions, même si l\'une d\'elles reste isolée.',
                ', **sans** les valeurs où elle porte $0$ : ${{ra}}$ et ${{rb}}$ ne sont pas des '
                'solutions.'),
        '$S=' + couleur(tree(LV7, feuille_carre('\\,;'))) + '$.',
    ],
    'Un carré est toujours positif ou nul : que reste-t-il pour décider du signe du produit ? '
    'Dresse un tableau de signes en pensant à la valeur qui annule le carré.',
    ['rl < rh'],
)


# --- specs : réponses CALCULÉES par un solveur numérique indépendant ------------------------------
def specs_ensemble(prefixe, vi, variables_, f, roots, excl, sens, faux=True):
    """Un spec juste par sens de `sens`, puis des erreurs : sens inverse, crochets confondus"""
    out = []
    for s in sens:
        v = dict(variables_, s=s)
        juste = solve_num(f, roots, excl, REL_PY[s])
        out.append(spec(f'{prefixe} {SYM_TEXT[s]} 0 : S = {juste}', vi, v, 'correct', [juste]))
        if faux:
            for nom, s2 in (('sens inversé', (s + 2) % 4), ('crochets confondus', s ^ 1)):
                autre = solve_num(f, roots, excl, REL_PY[s2])
                if autre != juste:
                    out.append(spec(f'{prefixe} {SYM_TEXT[s]} 0 : {nom}', vi, v, 'incorrect',
                                    [autre]))
    return out


SYM_TEXT = {0: '<', 1: '⩽', 2: '>', 3: '⩾'}


def v_deux(a, ra, c, rb, sw):
    return {'a': a, 'ra': ra, 'b': -a * ra, 'c': c, 'rb': rb, 'd': -c * rb, 'ac': a * c, 'sw': sw}


def v_trois(a, ra, c, rb, g, rc, sw):
    return {'a': a, 'ra': ra, 'b': -a * ra, 'c': c, 'rb': rb, 'd': -c * rb, 'g': g, 'rc': rc,
            'h': -g * rc, 'pf': a * c * g, 'sw': sw}


def v_carre(a, c, rl, rh, oo):
    ra, rb = (rl, rh) if oo == 0 else (rh, rl)
    return {'a': a, 'rl': rl, 'rh': rh, 'oo': oo, 'ra': ra, 'rb': rb, 'b': -a * ra,
            'c': c, 'd': -c * rb}


SPECS_71 = []
# v5 : (2x + 2)(−x + 3), ac < 0 ; (x + 2)(3x − 12), ac > 0, facteurs permutés
VD1 = v_deux(2, -1, -1, 3, 0)
VD2 = v_deux(1, -2, 3, 4, 1)
SPECS_71 += specs_ensemble('F12a : (2x+2)(−x+3)', 0, VD1,
                           lambda x: (2 * x + 2) * (-x + 3), [-1, 3], set(), [0, 3])
SPECS_71 += specs_ensemble('F12a : (3x−12)(x+2)', 0, VD2,
                           lambda x: (x + 2) * (3 * x - 12), [-2, 4], set(), [1, 2])
# v6 : (−x − 2)(x − 1)(2x − 6) : racines −2, 1, 3, pf < 0 ; (x+3)(2x−2)(x−4), pf > 0
VT1 = v_trois(-1, -2, 1, 1, 2, 3, 0)
VT2 = v_trois(1, -3, 2, 1, 1, 4, 2)
SPECS_71 += specs_ensemble('F12b : (−x−2)(x−1)(2x−6)', 1, VT1,
                           lambda x: (-x - 2) * (x - 1) * (2 * x - 6), [-2, 1, 3], set(), [2, 1])
SPECS_71 += specs_ensemble('F12b : (x+3)(2x−2)(x−4)', 1, VT2,
                           lambda x: (x + 3) * (2 * x - 2) * (x - 4), [-3, 1, 4], set(), [0, 3])
# v7 : (x − 2)²(−x − 1), double 2, simple −1 (rl = −1 < rh = 2, oo = 1) ;
#      (2x + 6)²(x − 1) : double −3, simple 1 (oo = 0) ; (−x + 1)²(x + 4) : double 1, simple −4
VC1 = v_carre(1, -1, -1, 2, 1)
VC2 = v_carre(2, 1, -3, 1, 0)
VC3 = v_carre(-1, 1, -4, 1, 1)
SPECS_71 += specs_ensemble('F12c : (x−2)²(−x−1)', 2, VC1,
                           lambda x: (x - 2) ** 2 * (-x - 1), [-1, 2], set(), [0, 1, 2, 3])
SPECS_71 += specs_ensemble('F12c : (2x+6)²(x−1)', 2, VC2,
                           lambda x: (2 * x + 6) ** 2 * (x - 1), [-3, 1], set(), [1, 2])
SPECS_71 += specs_ensemble('F12c : (−x+1)²(x+4)', 2, VC3,
                           lambda x: (-x + 1) ** 2 * (x + 4), [-4, 1], set(), [0, 3], faux=False)

ajouter('71174c9c', [F12_DEUX, F12_TROIS, F12_CARRE], SPECS_71)


# =============================================================================================
# 118c4696 — 2-451, inéquation quotient. F13 : SANS tableau dans l'énoncé.
#   v9 : (ax + b)/(cx + d) (quatre sens tirés, valeur interdite toujours exclue) ;
#   v10 : (ax + b)/(cx + d)² (le dénominateur ne change pas de signe : valeur interdite isolée).
# oo = 0 : la racine du numérateur est la plus petite ; 1 : la plus grande.
# =============================================================================================

JETQ = ['{{rl}}', '{{rh}}']
HINT_QUOTIENT = ('Dresse un tableau de signes : une ligne pour le numérateur, une pour le '
                 'dénominateur et une pour le quotient. Que se passe-t-il quand le dénominateur '
                 'est nul ?')
HINT_QUOTIENT_CARRE = ('Dresse un tableau de signes. Quel est le signe d\'un carré ? Et que se '
                       'passe-t-il pour le quotient quand le dénominateur est nul ?')
VARS_QUOT = [var('a', '1..3;±'), var('rl', '-6..6!0'), var('rh', '-6..6!0'), var('oo', '0..1'),
             var('ra', 'eval:(1-(oo))*(rl)+(oo)*(rh)'), var('rb', 'eval:(oo)*(rl)+(1-(oo))*(rh)'),
             var('b', 'eval:-(a)*(ra)'), var('c', '1..3;±'), var('d', 'eval:-(c)*(rb)')]
LVQ = [(['oo==0'], [0, 1]), (['ac>0'], [True, False]), lvl_sens()]
LVQ2 = [(['oo==0'], [0, 1]), (['a>0'], [True, False]), lvl_sens()]


def feuille_quotient(sep):
    def leaf(oo, pos, s):
        sg = 1 if pos else -1
        signes = [sg, -sg, sg]
        psel = [False, False]
        psel[oo] = large_de(s)  # zéro du numérateur ; la valeur interdite n'est jamais solution
        return runs_to_latex(JETQ, [x == want_de(s) for x in signes], psel, sep)
    return leaf


def feuille_quotient_carre(sep):
    def leaf(oo, apos, s):
        sga = 1 if apos else -1
        signes = [(-sga if i <= oo else sga) for i in range(3)]
        psel = [False, False]
        psel[oo] = large_de(s)
        return runs_to_latex(JETQ, [x == want_de(s) for x in signes], psel, sep)
    return leaf


TEXTE_SELECTION_Q = (
    'On cherche les valeurs de $x$ pour lesquelles $B(x)' + SYM('s') + '0$ : on garde les '
    'intervalles où la ligne de $B(x)$ porte {{if:s<2|$-$|$+$}}'
    + large('s', ', **et** le zéro du numérateur ${{ra}}$.', ', **sans** le zéro du numérateur '
            '${{ra}}$.') + ' La valeur interdite ${{rb}}$ est **toujours exclue** (crochet ouvert).')

F13_QUOTIENT = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $\\dfrac{ ' + FA + ' }{ ' + FC + ' }' + SYM('s')
    + '0$.\n\n' + CONSIGNE_S,
    VARS_QUOT + [var('ac', 'eval:(a)*(c)'), var('s', '0..3')],
    [case(tree(LVQ, feuille_quotient(';')), extra={'answerKind': 'intervalles'})],
    [
        'On note $B(x)$ le quotient. Le numérateur $' + FA + '$ s\'annule en $x='
        + couleur('{{ra}}') + '$. Le dénominateur $' + FC + '$ s\'annule en $x='
        + couleur('{{rb}}', P1) + '$ : c\'est la **valeur interdite**, marquée d\'une double barre.',
        'Le signe d\'un quotient suit la règle des signes d\'un produit. Tableau de signes :',
        table(JETQ, [(FA, facteur_signes_oo('a', 'oo==1'), {'{{ra}}': 'z'}),
                     (FC, facteur_signes_oo('c', 'oo==0'), {'{{rb}}': 'z'}),
                     ('B(x)', signes_produit('ac>0', 2), {'{{ra}}': 'z', '{{rb}}': '||'})]),
        TEXTE_SELECTION_Q,
        '$S=' + couleur(tree(LVQ, feuille_quotient('\\,;'))) + '$.',
    ],
    HINT_QUOTIENT,
    ['rl < rh'],
)

F13_CARRE = variation(
    'Résous dans $\\mathbb{R}$ l\'inéquation $\\dfrac{ ' + FA + ' }{ (' + FC + ')^2 }' + SYM('s')
    + '0$.\n\n' + CONSIGNE_S,
    VARS_QUOT + [var('s', '0..3')],
    [case(tree(LVQ2, feuille_quotient_carre(';')), extra={'answerKind': 'intervalles'})],
    [
        'On note $B(x)$ le quotient. Le numérateur $' + FA + '$ s\'annule en $x='
        + couleur('{{ra}}') + '$. Le dénominateur $(' + FC + ')^2$ s\'annule en $x='
        + couleur('{{rb}}', P1) + '$ : c\'est la **valeur interdite**, marquée d\'une double barre.',
        'Un carré est toujours positif ou nul : le dénominateur ne change jamais de signe, donc '
        'le quotient a le signe du numérateur, sauf en ${{rb}}$. Tableau de signes :',
        table(JETQ, [(FA, facteur_signes_oo('a', 'oo==1'), {'{{ra}}': 'z'}),
                     ('(' + FC + ')^2', ['+', '+', '+'], {'{{rb}}': 'z'}),
                     ('B(x)', facteur_signes_oo('a', 'oo==1'), {'{{ra}}': 'z', '{{rb}}': '||'})]),
        TEXTE_SELECTION_Q,
        '$S=' + couleur(tree(LVQ2, feuille_quotient_carre('\\,;'))) + '$.',
    ],
    HINT_QUOTIENT_CARRE,
    ['rl < rh'],
)


def v_quot(a, c, rl, rh, oo, avec_ac=True):
    ra, rb = (rl, rh) if oo == 0 else (rh, rl)
    v = {'a': a, 'rl': rl, 'rh': rh, 'oo': oo, 'ra': ra, 'rb': rb, 'b': -a * ra, 'c': c,
         'd': -c * rb}
    if avec_ac:
        v['ac'] = a * c
    return v


SPECS_118 = []
# v9 : (2x + 2)/(−x + 3) : num −1, den 3 (oo = 0), ac < 0 ; (x − 4)/(3x + 6) : num 4, den −2 (oo = 1)
SPECS_118 += specs_ensemble('F13a : (2x+2)/(−x+3)', 0, v_quot(2, -1, -1, 3, 0),
                            lambda x: (2 * x + 2) / (-x + 3), [-1, 3], {Fr(3)}, [0, 1, 2, 3])
SPECS_118 += specs_ensemble('F13a : (x−4)/(3x+6)', 0, v_quot(1, 3, -2, 4, 1),
                            lambda x: (x - 4) / (3 * x + 6), [-2, 4], {Fr(-2)}, [0, 1, 2, 3])
# v10 : (x + 3)/(2x − 4)² : num −3, den 2 (oo = 0) ; (−x + 5)/(x + 2)² : num 5, den −2 (oo = 1)
SPECS_118 += specs_ensemble('F13b : (x+3)/(2x−4)²', 1, v_quot(1, 2, -3, 2, 0, False),
                            lambda x: (x + 3) / (2 * x - 4) ** 2, [-3, 2], {Fr(2)}, [0, 1, 2, 3])
SPECS_118 += specs_ensemble('F13b : (−x+5)/(x+2)²', 1, v_quot(-1, 1, -2, 5, 1, False),
                            lambda x: (-x + 5) / (x + 2) ** 2, [-2, 5], {Fr(-2)}, [0, 1, 2, 3])

ajouter('118c4696', [F13_QUOTIENT, F13_CARRE], SPECS_118)


# =============================================================================================
# 610a25fb — 2-275, choisir la forme adaptée. F14 : a ≠ 1, f(x) = a(x − p)(x − q) ; mêmes trois
# questions que les variations publiées (f(0), f(x) = 0, f(x) = f(0)), seules les deux formes du
# programme (la forme canonique est hors bornes). Choix de forme (case choix) PUIS case.
# =============================================================================================

ENONCE_F14 = ('Pour tout réel $x$, $f(x)={{a}}(x{{eval:-(p);+}})(x{{eval:-(q);+}})$ (forme '
              'factorisée) $={{a}}x^2{{eval:-(a)*((p)+(q));+}}x{{eval:(a)*(p)*(q);+}}$ (forme '
              'développée réduite).\n\n')
CHOIX_FORME = ('```choix\nmelanger: non\n- la forme factorisée\n- la forme développée réduite\n'
               '```\n\n')
VARS_F14 = [var('a', '2..4;±'), var('p', '1..9;±'), var('q', '1..9;±!p')]
COND_F14 = ['(p)+(q) != 0', '(p)*(q) != 0']

ERR_F14_A = 'N\'oublie pas le facteur ${{a}}$ devant les parenthèses : il multiplie tout le produit.'
ERR_F14_X = ('Tu as lu le coefficient de $x$ : la valeur en $0$ est le terme constant, celui '
             'qui ne porte pas de $x$.')

F14_ZERO = variation(
    ENONCE_F14 + 'Pour calculer $f(0)$, la forme la plus adaptée est :\n\n' + CHOIX_FORME
    + '$f(0)=?$',
    VARS_F14,
    [case('1'),
     case('{{eval:(a)*(p)*(q)}}', [
         erreur('{{eval:(p)*(q)}}', ERR_F14_A, 'Facteur a oublié'),
         erreur('{{eval:-(a)*((p)+(q))}}', ERR_F14_X, 'Coefficient de x lu à la place du terme '
                'constant'),
     ])],
    [
        'Dans la **forme développée**, $f(0)$ est le **terme constant** : on le lit sans calcul.',
        '$$f(0)=\\textcolor{{{color:primary.0}}}{{{eval:(a)*(p)*(q)}}}$$',
    ],
    'Remplace $x$ par $0$ dans chaque forme : laquelle est la plus rapide à lire ?',
    COND_F14,
)

F14_RACINES = variation(
    ENONCE_F14 + 'Pour résoudre $f(x)=0$, la forme la plus adaptée est :\n\n' + CHOIX_FORME
    + 'L\'ensemble des solutions de $f(x)=0$ est $S=?$.',
    VARS_F14,
    [case('0'), case('\\{ {{p}} ; {{q}} \\}', extra={'answerKind': 'intervalles'})],
    [
        'Avec la **forme factorisée**, on reconnaît une **équation produit nul** (le facteur '
        '${{a}}$ n\'est jamais nul) :',
        '$${{a}}(x{{eval:-(p);+}})(x{{eval:-(q);+}})=0\\iff x={{p}}\\ \\text{ou}\\ x={{q}}$$',
        '$S=\\textcolor{{{color:primary.0}}}{\\{ {{p}} ; {{q}} \\}}$.',
    ],
    'Pour résoudre une équation dont le second membre est $0$, quelle écriture permet de conclure '
    'directement ?',
    COND_F14,
)

F14_EGAL = variation(
    ENONCE_F14 + 'Pour résoudre $f(x)={{eval:(a)*(p)*(q)}}$, la forme la plus adaptée est :\n\n'
    + CHOIX_FORME + 'L\'ensemble des solutions de $f(x)={{eval:(a)*(p)*(q)}}$ est $S=?$.',
    VARS_F14,
    [case('1'), case('\\{ 0 ; {{eval:(p)+(q)}} \\}', extra={'answerKind': 'intervalles'})],
    [
        'Avec la **forme développée**, le terme constant ${{eval:(a)*(p)*(q)}}$ disparaît des deux '
        'membres :',
        '$${{a}}x^2{{eval:-(a)*((p)+(q));+}}x{{eval:(a)*(p)*(q);+}}={{eval:(a)*(p)*(q)}}\\iff '
        '{{a}}x^2{{eval:-(a)*((p)+(q));+}}x=0\\iff {{a}}x(x{{eval:-((p)+(q));+}})=0$$',
        'Produit nul : $x=0$ ou $x={{eval:(p)+(q)}}$, '
        '$S=\\textcolor{{{color:primary.0}}}{\\{ 0 ; {{eval:(p)+(q)}} \\}}$.',
    ],
    'Compare avec la valeur de $f(0)$ : que devient l\'équation quand tu retranches le terme '
    'constant aux deux membres ?',
    COND_F14,
)


def msg_a(a):
    return f'N\'oublie pas le facteur ${a}$ devant les parenthèses : il multiplie tout le produit.'


VF = {'a': 2, 'p': 1, 'q': -3}  # f(x) = 2(x − 1)(x + 3) = 2x² + 4x − 6 ; f(0) = −6
VF2 = {'a': -3, 'p': 2, 'q': 5}  # f(x) = −3(x − 2)(x − 5) = −3x² + 21x − 30
SPECS_610 = [
    spec('F14a : f(0) = −6 par la forme développée', 0, VF, 'correct', ['1', '-6']),
    spec('F14a : a négatif, f(0) = −30', 0, VF2, 'correct', ['1', '-30']),
    spec('F14a : forme factorisée choisie', 0, VF, 'incorrect', ['0', '-6']),
    spec('F14a : facteur a oublié (−3)', 0, VF, 'incorrect', ['1', '-3'], msg_a(2)),
    spec('F14a : facteur a oublié, a négatif', 0, VF2, 'incorrect', ['1', '10'], msg_a(-3)),
    spec('F14a : coefficient de x lu (4)', 0, VF, 'incorrect', ['1', '4'], ERR_F14_X),
    spec('F14b : f(x) = 0 : forme factorisée, S = {1 ; −3}', 1, VF, 'correct',
         ['0', '\\{1;-3\\}']),
    spec('F14b : a négatif, S = {2 ; 5}', 1, VF2, 'correct', ['0', '\\{2;5\\}']),
    spec('F14b : solutions de signe opposé', 1, VF, 'incorrect', ['0', '\\{-1;3\\}']),
    spec('F14b : forme développée choisie', 1, VF, 'incorrect', ['1', '\\{1;-3\\}']),
    spec('F14c : f(x) = −6 : forme développée, S = {0 ; −2}', 2, VF, 'correct',
         ['1', '\\{0;-2\\}']),
    spec('F14c : a négatif, f(x) = −30 : S = {0 ; 7}', 2, VF2, 'correct', ['1', '\\{0;7\\}']),
    spec('F14c : forme factorisée choisie', 2, VF, 'incorrect', ['0', '\\{0;-2\\}']),
    spec('F14c : x = 0 oublié', 2, VF, 'incorrect', ['1', '\\{-2\\}']),
    spec('F14c : solutions de f(x) = 0 données', 2, VF, 'incorrect', ['1', '\\{1;-3\\}']),
]

ajouter('610a25fb', [F14_ZERO, F14_RACINES, F14_EGAL], SPECS_610)
