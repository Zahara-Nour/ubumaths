"""Écrit les 12 modèles neufs du chantier series-4e-inverse (4e, « Diviser par une fraction : l'inverse »)
dans scripts/questions/4e-series-inverse/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-4e-inverse-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme les lots series-4e-relatifs et series-4e-fractions) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0,
  options mélangées). Intention `method`.
- Applications (A1, A2, A3) : saisie, résultat en fraction irréductible, trois erreurs prévues par case ;
  `verifier()` parcourt tous les tirages : aucune erreur n'égale la bonne réponse, deux erreurs d'une case
  ne coïncident pas (les tirages qui le feraient sont écartés par les conditions).
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-010, 4-011 → « inverse » ; 4-012 → « division » ; 4-013 → « Fractions :
calculs ».

Écarts de détail à la phase 0 (options de choix qui coïncidaient) : M1 v1, M2 v2, M3 v0 et v1 ont une
option-piège remplacée (dit dans le journal).

Usage : python3 docs/wip/questions/series-4e-inverse.py scripts/questions/4e-series-inverse
"""
import json
import os
import re
import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles des lots series-4e-relatifs et series-4e-fractions)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=20, instruction=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['4'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_INV = 'Nombres et calculs > Fractions : calculs > inverse'
N_DIV = 'Nombres et calculs > Fractions : calculs > division'
N_CALC = 'Nombres et calculs > Fractions : calculs'


def F(n, d):
    return r'\dfrac{' + n + '}{' + d + '}'


def FRAC(N, D):
    """Gabarit d'une fraction irréductible N/D (D > 0), entier si D divise N, signe devant."""
    g = 'gcd(abs(' + N + '),' + D + ')'
    return ('{{if:mod(abs(' + N + '),' + D + ')==0|{{eval:(' + N + ')/(' + D + ')}}|{{if:(' + N + ')<0|-|}}'
            r'\frac{{{eval:abs(' + N + ')/' + g + '}}}{{{eval:(' + D + ')/' + g + '}}}}}')


def FR_ERR(N, D):
    """Gabarit d'une erreur N/D telle que l'élève l'écrit (non simplifiée), signe devant ; D ≠ 0."""
    return ('{{if:(' + N + ')*(' + D + ')<0|-|}}'
            r'\frac{{{eval:abs(' + N + ')}}}{{{eval:abs(' + D + ')}}}')


def tape(v):
    """Écriture tapée d'une valeur (fraction irréductible, signe devant)."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('-' if v < 0 else '') + r'\frac{' + str(abs(v.numerator)) + '}{' + str(v.denominator) + '}'


def tape_dec(v):
    s = format(float(v), 'g') if Fr(v).denominator != 1 else str(Fr(v).numerator)
    return s.replace('.', ',')


# ---------------------------------------------------------------------------------------------
# Vérification des Applications sur tous les tirages
# ---------------------------------------------------------------------------------------------

def ev(expr, t):
    expr = expr.replace('&&', ' and ')
    return eval(expr, {'gcd': gcd, 'abs': abs, 'mod': lambda a, b: a % b}, dict(t))


def domaine(variables, conditions):
    """Énumère les tirages : `m..M` (bornes entières ou `{{eval:…}}`), `x|y|z`, `eval:…[;d]`."""
    tirages = [{}]
    for nom, expr in variables:
        suivants = []
        for t in tirages:
            if expr.startswith('eval:'):
                valeurs = [Fr(ev(expr[5:].split(';')[0], t)).limit_denominator()]
            elif '|' in expr:
                valeurs = [int(x) for x in expr.split('|')]
            else:
                lo, hi = expr.split('..')
                lo, hi = [int(ev(re.sub(r'\{\{eval:(.*)\}\}', r'\1', x), t)) for x in (lo, hi)]
                valeurs = list(range(lo, hi + 1))
            for v in valeurs:
                suivants.append({**t, nom: v})
        tirages = suivants
    return [t for t in tirages if all(ev(c, t) for c in conditions)]


VERIFS = []  # (nom, vi, variables, conditions, juste(t), [erreur(t)])


def verifier():
    total = 0
    for nom, vi, variables, conditions, juste, errs in VERIFS:
        tirages = domaine(variables, conditions)
        assert tirages, (nom, vi)
        for t in tirages:
            j = Fr(juste(t))
            vals = [Fr(f(t)) for f in errs]
            for k, v in enumerate(vals):
                assert v != j, (nom, vi, k, t)
                for k2 in range(k + 1, len(vals)):
                    assert vals[k2] != v, (nom, vi, k, k2, t)
        total += len(tirages)
        print(f'  {nom} v{vi} : {len(tirages)} tirages')
    print('tirages vérifiés :', total)


def collisions(variables, conditions, juste, errs):
    """Aide au réglage des conditions : tirages où une erreur égale la réponse ou une autre erreur."""
    out = []
    for t in domaine(variables, conditions):
        vals = [Fr(juste(t))] + [Fr(f(t)) for f in errs]
        if len(set(vals)) < len(vals):
            out.append(t)
    return out


# =============================================================================================
# A. Inverse d'un nombre · Cours (4-010)
# =============================================================================================

ajouter('01-C1-carte-inverse', modele(
    "Carte : l'inverse d'un nombre", '4-010', N_INV,
    [carte_v(r"Quand deux nombres sont-ils inverses ? Comment trouve-t-on l'inverse d'un nombre ?",
             [r"Deux nombres sont **inverses** quand leur **produit vaut $1$** : $4 \times 0{,}25 = 1$, donc"
              r" $4$ et $0{,}25$ sont inverses.",
              r"L'inverse d'un nombre $a$ non nul se note $\dfrac{1}{a}$.",
              r"L'inverse de $\dfrac{a}{b}$ est $\dfrac{b}{a}$ : on **renverse** la fraction."
              r" $\dfrac{2}{3} \times \dfrac{3}{2} = 1$.",
              r"$0$ n'a **pas d'inverse** : aucun nombre multiplié par $0$ ne donne $1$.",
              r"Ne pas confondre **inverse** et **opposé** : l'opposé de $4$ est $-4$, son inverse est"
              r" $\dfrac{1}{4} = 0{,}25$.",
              r"Un nombre et son inverse ont le **même signe** : l'inverse de $-\dfrac{2}{3}$ est"
              r" $-\dfrac{3}{2}$."],
             r"Pense à $4$ : par quel nombre le multiplier pour obtenir $1$ ?")],
    [], "Carte de cours : nombres inverses (produit égal à 1), notation 1/a, inverse de a/b, 0 sans inverse,"
    " inverse et opposé, même signe", intent='course', carte=True, delay=30))

ajouter('02-C2-vrai-faux-inverse', modele(
    "Cours : l'inverse d'un nombre, vrai ou faux", '4-010', N_INV,
    [vrai_faux(r'${{n}}$ et ${{x}}$ sont inverses l\'un de l\'autre.', True,
               [r'On calcule leur produit : ${{n}} \times {{x}} = 1$.',
                r'Leur produit vaut $1$ : ils sont inverses.'],
               r'Calcule le produit des deux nombres.',
               [('n', '2|4|5|8'), ('x', 'eval:1/n;d')]),
     vrai_faux(r"L'inverse de ${{n}}$ est $-{{n}}$.", False,
               [r"$-{{n}}$ est l'**opposé** de ${{n}}$ : ${{n}} + (-{{n}}) = 0$.",
                r"L'inverse de ${{n}}$ est $\dfrac{1}{{{n}}}$, car ${{n}} \times \dfrac{1}{{{n}}} = 1$."],
               r'Le produit de ${{n}}$ et de $-{{n}}$ vaut-il $1$ ?',
               [('n', '2..12')]),
     vrai_faux(r"L'inverse de $-" + F('{{a}}', '{{b}}') + r'$ est $' + F('{{b}}', '{{a}}') + '$.', False,
               [r'Un nombre et son inverse ont le **même signe** : leur produit doit valoir $1$, qui est'
                r' positif.',
                r"L'inverse de $-\dfrac{{{a}}}{{{b}}}$ est $-\dfrac{{{b}}}{{{a}}}$."],
               r'Quel est le signe du produit de ces deux nombres ?',
               [('a', '2..9'), ('b', '2..9')], ['gcd(a,b)==1']),
     vrai_faux(r'Le nombre $0$ a un inverse.', False,
               [r'Pour tout nombre $x$, $0 \times x = 0$ : on n\'obtient jamais $1$.',
                r'$0$ n\'a donc pas d\'inverse.'],
               r'Par quel nombre faudrait-il multiplier $0$ pour obtenir $1$ ?')],
    specs_vf(0, True, {'n': 4, 'x': '0.25'}) + specs_vf(1, False, {'n': 7})
    + specs_vf(2, False, {'a': 2, 'b': 3}) + specs_vf(3, False),
    "Vrai ou faux : n et 1/n en décimal sont inverses ; l'inverse de n est −n (faux) ; l'inverse de −a/b"
    " est b/a (faux) ; 0 a un inverse (faux)", intent='course'))

# =============================================================================================
# B. Inverse d'un nombre · Méthodes (4-011)
# =============================================================================================

ajouter('03-M1-methode-inverse', modele(
    "Méthode : trouver l'inverse d'un nombre, que faire ?", '4-011', N_INV,
    [choix(r"Pour trouver l'inverse de ${{x}}$, on…",
           r'écrit ${{x}}$ en fraction, $\dfrac{{{N}}}{10}$, puis on renverse la fraction.',
           [r'change son signe : $-{{x}}$.',
            r'enlève la virgule : ${{N}}$.',
            r'décale la virgule : $0{,}0{{N}}$.'],
           [r'${{x}} = \dfrac{{{N}}}{10}$ ; l\'inverse d\'une fraction s\'obtient en la renversant :'
            r' $\dfrac{10}{{{N}}}$.',
            r'$-{{x}}$ est l\'opposé ; ${{N}}$ et $0{,}0{{N}}$ ne donnent pas $1$ quand on les multiplie'
            r' par ${{x}}$.'],
           r'Un nombre décimal s\'écrit aussi en fraction.',
           [('N', '2|4|5|8'), ('x', 'eval:N/10;d')]),
     choix(r"Pour trouver l'inverse de $-" + F('{{a}}', '{{b}}') + r'$, on…',
           r'renverse la fraction et on garde le signe : $-' + F('{{b}}', '{{a}}') + '$.',
           [r'renverse la fraction et on change le signe : $' + F('{{b}}', '{{a}}') + '$.',
            r'change le signe sans renverser : $' + F('{{a}}', '{{b}}') + '$.',
            r'calcule $1 - \left(-' + F('{{a}}', '{{b}}') + r'\right)$.'],
           [r'On renverse la fraction : le numérateur et le dénominateur échangent leur place.',
            r'Le signe reste : $\left(-\dfrac{{{a}}}{{{b}}}\right) \times \left(-\dfrac{{{b}}}{{{a}}}\right)'
            r' = 1$, alors qu\'un produit de signes contraires serait négatif.'],
           r'Un nombre et son inverse ont-ils le même signe ?',
           [('a', '2..9'), ('b', '2..9')], ['gcd(a,b)==1']),
     choix(r'Pour savoir si ${{n}}$ et ${{y}}$ sont inverses, on…',
           r'calcule leur produit et on regarde s\'il vaut $1$.',
           [r'calcule leur somme et on regarde si elle vaut $0$.',
            r'compare leurs chiffres.',
            r'calcule leur différence et on regarde si elle vaut $1$.'],
           [r'Deux nombres sont inverses quand leur **produit** vaut $1$.',
            r'Une somme nulle, c\'est pour deux nombres **opposés** ; les chiffres et la différence ne'
            r' disent rien.'],
           r'Quelle est la définition de deux nombres inverses ?',
           [('n', '2|4|5'), ('y', 'eval:1/n;d')])],
    specs_choix(0, 'écrire en fraction puis renverser', ['opposé', 'virgule enlevée', 'virgule décalée'],
                {'N': 4, 'x': '0.4'})
    + specs_choix(1, 'renverser et garder le signe', ['signe changé', 'opposé', '1 moins le nombre'],
                  {'a': 2, 'b': 3})
    + specs_choix(2, 'produit égal à 1', ['somme nulle', 'chiffres', 'différence'], {'n': 4, 'y': '0.25'}),
    "Choix de la démarche : inverse d'un décimal (fraction puis renverser), inverse de −a/b (renverser,"
    " garder le signe), reconnaître deux inverses (produit égal à 1)", intent='method'))

# =============================================================================================
# C. Inverse d'un nombre · Applications (4-011)
# =============================================================================================

M_SIGNE_INV = "Tu as oublié le signe moins : un nombre et son inverse ont le même signe."
M_OPPOSE = "Tu as donné l'opposé : l'inverse est le nombre qui, multiplié par lui, donne $1$."
M_RECOPIE = "Tu as recopié le nombre : son inverse est le nombre qui, multiplié par lui, donne $1$."

A1_VARS = {0: ([('n', '2..12')], []),
           1: ([('a', '2..9'), ('b', '2..9')], ['gcd(a,b)==1']),
           2: ([('C', '50|25|20|40|80|125|250'), ('x', 'eval:C/100;d')], [])}
VERIFS += [
    ('A1', 0, *A1_VARS[0], lambda t: Fr(-1, t['n']),
     [lambda t: Fr(1, t['n']), lambda t: t['n'], lambda t: -t['n']]),
    ('A1', 1, *A1_VARS[1], lambda t: Fr(-t['b'], t['a']),
     [lambda t: Fr(t['b'], t['a']), lambda t: Fr(t['a'], t['b']), lambda t: Fr(-t['a'], t['b'])]),
    ('A1', 2, *A1_VARS[2], lambda t: Fr(-100, t['C']),
     [lambda t: Fr(100, t['C']), lambda t: Fr(t['C'], 100), lambda t: Fr(-t['C'], 100)]),
]


def saisie(enonce, reponse, erreurs, steps, hint, variables, conditions, decimal=False):
    b = {'expectedAnswer': reponse,
         'expectedErrors': [{'answer': a, 'message': m, 'label': l} for a, m, l in erreurs]}
    if decimal:
        b['acceptDecimal'] = True
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [b],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_saisie(vi, t, juste, erreurs, variables=None):
    """juste : écriture tapée ; erreurs : [(écriture tapée, message, label)]."""
    variables = variables or t
    out = [spec('Réponse juste : ' + juste, vi, juste, 'correct', variables)]
    for tap, msg, label in erreurs:
        out.append(spec('Erreur prévue : ' + label, vi, tap, 'incorrect', variables, msg))
    return out


ajouter('04-A1-inverse-negatif', modele(
    "Inverse d'un nombre négatif", '4-011', N_INV,
    [saisie(r"L'inverse de $-{{n}}$ est $?$.", r'-\frac{1}{{{n}}}',
            [(r'\frac{1}{{{n}}}', M_SIGNE_INV, 'signe oublié'), ('{{n}}', M_OPPOSE, 'opposé'),
             ('-{{n}}', M_RECOPIE, 'nombre recopié')],
            [r'$-{{n}} = -\dfrac{{{n}}}{1}$ : on renverse la fraction et on garde le signe.',
             r'$-{{n}} \times \left(-\dfrac{1}{{{n}}}\right) = 1$, donc l\'inverse de $-{{n}}$ est'
             r' $-\dfrac{1}{{{n}}}$.'],
            r'Par quel nombre multiplier $-{{n}}$ pour obtenir $1$ ? Pense au signe.',
            *A1_VARS[0]),
     saisie(r"L'inverse de $-" + F('{{a}}', '{{b}}') + r'$ est $?$.', r'-\frac{{{b}}}{{{a}}}',
            [(r'\frac{{{b}}}{{{a}}}', M_SIGNE_INV, 'signe oublié'),
             (r'\frac{{{a}}}{{{b}}}', M_OPPOSE, 'opposé'),
             (r'-\frac{{{a}}}{{{b}}}', M_RECOPIE, 'nombre recopié')],
            [r'On renverse la fraction et on garde le signe.',
             r'$\left(-\dfrac{{{a}}}{{{b}}}\right) \times \left(-\dfrac{{{b}}}{{{a}}}\right) = 1$, donc'
             r' l\'inverse de $-\dfrac{{{a}}}{{{b}}}$ est $-\dfrac{{{b}}}{{{a}}}$.'],
            r'Renverse la fraction. Quel signe garde-t-elle ?',
            *A1_VARS[1]),
     saisie(r"L'inverse de $-{{x}}$ est $?$.", FRAC('-100', 'C'),
            [(FRAC('100', 'C'), M_SIGNE_INV, 'signe oublié'), ('{{x}}', M_OPPOSE, 'opposé'),
             ('-{{x}}', M_RECOPIE, 'nombre recopié')],
            [r'On écrit $-{{x}}$ en fraction : $-{{x}} = -\dfrac{{{C}}}{100}$.',
             r'On renverse la fraction et on garde le signe : l\'inverse est $-\dfrac{100}{{{C}}} = '
             + FRAC('-100', 'C') + '$.'],
            r'Écris d\'abord $-{{x}}$ sous la forme d\'une fraction.',
            *A1_VARS[2], decimal=True)],
    specs_saisie(0, {'n': 7}, r'-\frac{1}{7}',
                 [(r'\frac{1}{7}', M_SIGNE_INV, 'signe oublié'), ('7', M_OPPOSE, 'opposé'),
                  ('-7', M_RECOPIE, 'nombre recopié')])
    + specs_saisie(1, {'a': 2, 'b': 5}, r'-\frac{5}{2}',
                   [(r'\frac{5}{2}', M_SIGNE_INV, 'signe oublié'), (r'\frac{2}{5}', M_OPPOSE, 'opposé'),
                    (r'-\frac{2}{5}', M_RECOPIE, 'nombre recopié')])
    + specs_saisie(2, None, r'-\frac{5}{2}',
                   [(r'\frac{5}{2}', M_SIGNE_INV, 'signe oublié'), ('0,4', M_OPPOSE, 'opposé'),
                    ('-0,4', M_RECOPIE, 'nombre recopié')], {'C': '40', 'x': '0.4'})
    + [spec('Réponse juste en décimal : -2,5', 2, '-2,5', 'correct', {'C': '40', 'x': '0.4'})],
    "Inverse d'un nombre négatif : −n, −a/b, −x décimal ; erreurs prévues : signe oublié, opposé, nombre"
    " recopié", delay=30))

# =============================================================================================
# D. Diviser des fractions · Cours (4-012)
# =============================================================================================

ajouter('05-C3-carte-diviser', modele(
    'Carte : diviser par une fraction', '4-012', N_DIV,
    [carte_v(r'Comment divise-t-on par une fraction ?',
             [r'Diviser par un nombre non nul, c\'est **multiplier par son inverse**.',
              r'$$\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c}$$',
              r'Une fraction « à étages » se lit comme une division :'
              r' $\dfrac{\dfrac{a}{b}}{\dfrac{c}{d}} = \dfrac{a}{b} \div \dfrac{c}{d}$.',
              r'Diviser par un entier $n$, c\'est multiplier par $\dfrac{1}{n}$ :'
              r' $\dfrac{a}{b} \div n = \dfrac{a}{b \times n}$.',
              r'Le signe du quotient suit la règle des signes, comme pour un produit.',
              r'Exemple : $\dfrac{2}{3} \div \dfrac{4}{5} = \dfrac{2}{3} \times \dfrac{5}{4} = \dfrac{10}{12}'
              r' = \dfrac{5}{6}$.'],
             r'Pense à « diviser par $2$ », c\'est « prendre la moitié » : multiplier par $\dfrac{1}{2}$.')],
    [], "Carte de cours : diviser par une fraction = multiplier par son inverse ; fraction à étages ;"
    " diviser par un entier ; signe ; exemple", intent='course', carte=True, delay=30))

ajouter('06-C4-vrai-faux-diviser', modele(
    'Cours : diviser des fractions, vrai ou faux', '4-012', N_DIV,
    [vrai_faux('$$' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + ' = ' + F('{{a}}', '{{b}}')
               + r' \times ' + F('{{d}}', '{{c}}') + '$$', True,
               [r'Diviser par $\dfrac{{{c}}}{{{d}}}$, c\'est multiplier par son inverse,'
                r' $\dfrac{{{d}}}{{{c}}}$.'],
               r'Par quoi multiplie-t-on quand on divise par une fraction ?',
               [('a', '1..9'), ('b', '2..9'), ('c', '1..9'), ('d', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,d)==1', 'c!=d']),
     vrai_faux('$$' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + ' = ' + F('{{b}}', '{{a}}')
               + r' \times ' + F('{{c}}', '{{d}}') + '$$', False,
               [r'On renverse la fraction **par laquelle on divise**, $\dfrac{{{c}}}{{{d}}}$, pas la'
                r' première.',
                r'$\dfrac{{{a}}}{{{b}}} \div \dfrac{{{c}}}{{{d}}} = \dfrac{{{a}}}{{{b}}} \times'
                r' \dfrac{{{d}}}{{{c}}}$.'],
               r'Quelle fraction faut-il renverser ?',
               [('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,d)==1', 'a*a*d*d!=b*b*c*c']),
     vrai_faux(r'Diviser par $\dfrac{1}{{{n}}}$, c\'est multiplier par ${{n}}$.', True,
               [r'L\'inverse de $\dfrac{1}{{{n}}}$ est ${{n}}$ : diviser par $\dfrac{1}{{{n}}}$, c\'est'
                r' multiplier par ${{n}}$.'],
               r'Quel est l\'inverse de $\dfrac{1}{{{n}}}$ ?',
               [('n', '2..12')]),
     vrai_faux(r'$\left(-' + F('{{a}}', '{{b}}') + r'\right) \div \left(-' + F('{{c}}', '{{d}}')
               + r'\right)$ est un nombre négatif.', False,
               [r'Le quotient de deux nombres **négatifs** est **positif**, comme pour un produit.'],
               r'Quelle est la règle des signes pour un quotient ?',
               [('a', '1..9'), ('b', '2..9'), ('c', '1..9'), ('d', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,d)==1'])],
    specs_vf(0, True, {'a': 2, 'b': 3, 'c': 4, 'd': 5}) + specs_vf(1, False, {'a': 2, 'b': 3, 'c': 4, 'd': 5})
    + specs_vf(2, True, {'n': 5}) + specs_vf(3, False, {'a': 2, 'b': 3, 'c': 4, 'd': 5}),
    'Vrai ou faux : a/b ÷ c/d = a/b × d/c ; = b/a × c/d (faux) ; diviser par 1/n = multiplier par n ;'
    ' (−a/b) ÷ (−c/d) négatif (faux)', intent='course'))

# =============================================================================================
# E. Diviser des fractions · Méthodes (4-012)
# =============================================================================================

ajouter('07-M2-methode-diviser', modele(
    'Méthode : diviser par une fraction, que faire ?', '4-012', N_DIV,
    [choix(r'Pour calculer $' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + r'$, on…',
           r'multiplie $' + F('{{a}}', '{{b}}') + '$ par $' + F('{{d}}', '{{c}}') + '$.',
           [r'multiplie $' + F('{{b}}', '{{a}}') + '$ par $' + F('{{c}}', '{{d}}') + '$.',
            r'divise ${{a}}$ par ${{c}}$ et ${{b}}$ par ${{d}}$.',
            r'met d\'abord les deux fractions au même dénominateur.'],
           [r'Diviser par $\dfrac{{{c}}}{{{d}}}$, c\'est multiplier par son inverse,'
            r' $\dfrac{{{d}}}{{{c}}}$ : on ne renverse que la fraction par laquelle on divise.',
            r'Le même dénominateur sert à additionner ou soustraire, pas à diviser.'],
           r'Par quoi remplace-t-on « diviser par une fraction » ?',
           [('a', '1..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')],
           ['gcd(a,b)==1', 'gcd(c,d)==1', 'a!=c', 'b!=d']),
     choix(r'Pour calculer $\dfrac{\dfrac{{{a}}}{{{b}}}}{\dfrac{{{c}}}{{{d}}}}$, on…',
           r'la lit comme $' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}')
           + r'$, puis on multiplie par l\'inverse de $' + F('{{c}}', '{{d}}') + '$.',
           [r'multiplie les quatre nombres entre eux.',
            r'calcule ${{a}} \div {{b}}$ et ${{c}} \div {{d}}$, puis on les multiplie.',
            r'calcule $' + F('{{a}}', '{{b}}') + r' \times ' + F('{{c}}', '{{d}}') + '$.'],
           [r'Le grand trait de fraction est une division : c\'est $\dfrac{{{a}}}{{{b}}} \div'
            r' \dfrac{{{c}}}{{{d}}}$.',
            r'Puis on multiplie par l\'inverse : $\dfrac{{{a}}}{{{b}}} \times \dfrac{{{d}}}{{{c}}}$.'],
           r'Que veut dire le grand trait de fraction ?',
           [('a', '1..9'), ('b', '2..9'), ('c', '1..9'), ('d', '2..9')],
           ['gcd(a,b)==1', 'gcd(c,d)==1', 'c!=d']),
     choix(r'Pour calculer $' + F('{{a}}', '{{b}}') + r' \div {{n}}$, on…',
           r'multiplie par $\dfrac{1}{{{n}}}$ : le dénominateur est multiplié par ${{n}}$.',
           [r'divise ${{a}}$ et ${{b}}$ par ${{n}}$.',
            r'multiplie le numérateur par ${{n}}$.',
            r'multiplie le numérateur et le dénominateur par ${{n}}$.'],
           [r'Diviser par ${{n}}$, c\'est multiplier par son inverse, $\dfrac{1}{{{n}}}$ :'
            r' $\dfrac{{{a}}}{{{b}}} \times \dfrac{1}{{{n}}} = \dfrac{{{a}}}{{{b}} \times {{n}}}$.',
            r'Diviser les deux termes ou les multiplier tous les deux ne change pas la fraction ; multiplier'
            r' le numérateur, c\'est multiplier par ${{n}}$.'],
           r'Quel est l\'inverse de ${{n}}$ ?',
           [('a', '1..9'), ('b', '2..9'), ('n', '2..9')], ['gcd(a,b)==1'])],
    specs_choix(0, 'multiplier par l\'inverse', ['première renversée', 'termes divisés', 'même dénominateur'],
                {'a': 2, 'b': 3, 'c': 4, 'd': 5})
    + specs_choix(1, 'lire une division', ['quatre nombres multipliés', 'deux quotients', 'produit'],
                  {'a': 2, 'b': 3, 'c': 4, 'd': 5})
    + specs_choix(2, 'multiplier par 1/n', ['termes divisés', 'numérateur multiplié', 'deux termes multipliés'],
                  {'a': 2, 'b': 3, 'n': 4}),
    'Choix de la démarche : a/b ÷ c/d = a/b × d/c ; fraction à étages lue comme une division ;'
    ' a/b ÷ n = a/(b × n)', intent='method'))

# =============================================================================================
# F. Diviser des fractions · Applications (4-012)
# =============================================================================================

M_SIGNE_Q = ("Tu t'es trompé de signe : le quotient de deux nombres de signes contraires est négatif, celui de "
             "deux nombres de même signe est positif.")
M_PREM_RENV = ("Tu as renversé la première fraction : on renverse seulement la fraction par laquelle on "
               "divise.")
M_SANS_RENV = "Tu as multiplié sans renverser : diviser par une fraction, c'est multiplier par son inverse."
M_NUM_MULT = "Tu as multiplié le numérateur : diviser par un entier, c'est multiplier le dénominateur."
M_RES_RENV = "Tu as renversé le résultat : on renverse seulement le nombre par lequel on divise."

A2_VARS = {
    0: ([('a', '1..9'), ('b', '2..9'), ('c', '1..9'), ('d', '2..9')],
        ['gcd(a,b)==1', 'gcd(c,d)==1', 'a*d!=b*c', 'c!=d', 'a!=b']),
    2: ([('a', '1..9'), ('b', '2..9'), ('n', '2..9')], ['gcd(a,b)==1']),
}
A2_VARS[1] = A2_VARS[0]
for vi in (0, 1):
    VERIFS.append(('A2', vi, *A2_VARS[vi], lambda t: Fr(-t['a'] * t['d'], t['b'] * t['c']),
                   [lambda t: Fr(t['a'] * t['d'], t['b'] * t['c']), lambda t: Fr(-t['b'] * t['c'], t['a'] * t['d']),
                    lambda t: Fr(-t['a'] * t['c'], t['b'] * t['d'])]))
VERIFS.append(('A2', 2, *A2_VARS[2], lambda t: Fr(t['a'], t['b'] * t['n']),
               [lambda t: Fr(-t['a'], t['b'] * t['n']), lambda t: Fr(t['a'] * t['n'], t['b']),
                lambda t: Fr(t['b'] * t['n'], t['a'])]))

A2_ERRS_01 = [(r'\frac{{{eval:a*d}}}{{{eval:b*c}}}', M_SIGNE_Q, 'signe'),
              (r'-\frac{{{eval:b*c}}}{{{eval:a*d}}}', M_PREM_RENV, 'première fraction renversée'),
              (r'-\frac{{{eval:a*c}}}{{{eval:b*d}}}', M_SANS_RENV, 'sans renverser')]


def a2_steps(gauche, droite):
    return [r'Diviser par $\dfrac{{{c}}}{{{d}}}$, c\'est multiplier par $\dfrac{{{d}}}{{{c}}}$ ; les deux'
            r' nombres sont de signes contraires, donc le résultat est négatif.',
            '$$' + gauche + r' \div ' + droite + r' = -\dfrac{{{a}} \times {{d}}}{{{b}} \times {{c}}} = '
            + FRAC('-a*d', 'b*c') + '$$']


A2_SPEC = {'a': 2, 'b': 3, 'c': 5, 'd': 7}

ajouter('08-A2-diviser-signes', modele(
    'Diviser des fractions avec des signes', '4-012', N_DIV,
    [saisie(r'$$\left(-' + F('{{a}}', '{{b}}') + r'\right) \div ' + F('{{c}}', '{{d}}') + ' = ?$$',
            FRAC('-a*d', 'b*c'), A2_ERRS_01,
            a2_steps(r'\left(-\dfrac{{{a}}}{{{b}}}\right)', r'\dfrac{{{c}}}{{{d}}}'),
            r'Remplace la division par une multiplication, puis pense au signe.', *A2_VARS[0]),
     saisie('$$' + F('{{a}}', '{{b}}') + r' \div \left(-' + F('{{c}}', '{{d}}') + r'\right) = ?$$',
            FRAC('-a*d', 'b*c'), A2_ERRS_01,
            a2_steps(r'\dfrac{{{a}}}{{{b}}}', r'\left(-\dfrac{{{c}}}{{{d}}}\right)'),
            r'Remplace la division par une multiplication, puis pense au signe.', *A2_VARS[1]),
     saisie(r'$$\left(-' + F('{{a}}', '{{b}}') + r'\right) \div (-{{n}}) = ?$$',
            FRAC('a', 'b*n'),
            [(r'-\frac{{{a}}}{{{eval:b*n}}}', M_SIGNE_Q, 'signe'),
             (r'\frac{{{eval:a*n}}}{{{b}}}', M_NUM_MULT, 'numérateur multiplié'),
             (r'\frac{{{eval:b*n}}}{{{a}}}', M_RES_RENV, 'résultat renversé')],
            [r'Diviser par $-{{n}}$, c\'est multiplier par $-\dfrac{1}{{{n}}}$ ; les deux nombres sont'
             r' négatifs, donc le résultat est positif.',
             r'$$\left(-\dfrac{{{a}}}{{{b}}}\right) \div (-{{n}}) = \dfrac{{{a}}}{{{b}} \times {{n}}} = '
             + FRAC('a', 'b*n') + '$$'],
            r'Diviser par un entier, c\'est multiplier par son inverse.', *A2_VARS[2])],
    specs_saisie(0, A2_SPEC, r'-\frac{14}{15}',
                 [(r'\frac{14}{15}', M_SIGNE_Q, 'signe'), (r'-\frac{15}{14}', M_PREM_RENV, 'première renversée'),
                  (r'-\frac{10}{21}', M_SANS_RENV, 'sans renverser')])
    + [spec('Non simplifié : ambre', 0, r'-\frac{28}{30}', 'unoptimal_form', A2_SPEC)]
    + specs_saisie(1, A2_SPEC, r'-\frac{14}{15}',
                   [(r'\frac{14}{15}', M_SIGNE_Q, 'signe'), (r'-\frac{15}{14}', M_PREM_RENV, 'première renversée'),
                    (r'-\frac{10}{21}', M_SANS_RENV, 'sans renverser')])
    + specs_saisie(2, {'a': 5, 'b': 3, 'n': 4}, r'\frac{5}{12}',
                   [(r'-\frac{5}{12}', M_SIGNE_Q, 'signe'), (r'\frac{20}{3}', M_NUM_MULT, 'numérateur multiplié'),
                    (r'\frac{12}{5}', M_RES_RENV, 'résultat renversé')]),
    'Diviser des fractions avec des signes : (−a/b) ÷ c/d, a/b ÷ (−c/d), (−a/b) ÷ (−n) ; résultat'
    ' irréductible ; erreurs prévues : signe, fraction renversée, sans renverser', delay=60,
    instruction='Calcule.'))

# Correction de la spec « non simplifié » : le statut d'une fraction réductible juste
MODELES[-1][1]['testSpecs'][4]['expected']['constraintViolations'] = ['reducedFractions']

# =============================================================================================
# G. Calculs avec des fractions · Cours (4-013)
# =============================================================================================

ajouter('09-C5-carte-expression', modele(
    'Carte : calculer une expression avec des fractions', '4-013', N_CALC,
    [carte_v(r'Dans quel ordre calcule-t-on une expression avec des fractions ?',
             [r'Les **priorités** sont les mêmes qu\'avec les entiers : d\'abord les parenthèses, puis'
              r' les multiplications et les divisions, enfin les additions et les soustractions.',
              r'Le **même dénominateur** ne sert qu\'à additionner ou soustraire ; pour multiplier ou'
              r' diviser, on n\'en a pas besoin.',
              r'On **simplifie** à chaque étape, pour garder des nombres petits.',
              r'$$\dfrac{1}{2} + \dfrac{3}{4} \times \dfrac{2}{3} = \dfrac{1}{2} + \dfrac{6}{12} ='
              r' \dfrac{1}{2} + \dfrac{1}{2} = 1$$',
              r'$$\left(\dfrac{1}{2} + \dfrac{1}{3}\right) \div \dfrac{5}{6} = \dfrac{5}{6} \div'
              r' \dfrac{5}{6} = 1$$'],
             r'Pense à $2 + 3 \times 4$ : par quoi commence-t-on ?')],
    [], 'Carte de cours : priorités avec des fractions, même dénominateur pour + et − seulement, simplifier'
    ' à chaque étape, deux exemples', intent='course', carte=True, delay=30))

ajouter('10-C6-vrai-faux-priorites', modele(
    'Cours : priorités avec des fractions, vrai ou faux', '4-013', N_CALC,
    [vrai_faux(r'Pour calculer $' + F('{{a}}', '{{b}}') + ' + ' + F('{{c}}', '{{d}}') + r' \times '
               + F('{{f}}', '{{g}}') + r'$, on commence par l\'addition.', False,
               [r'La multiplication passe avant l\'addition, avec des fractions comme avec des entiers.',
                r'On calcule d\'abord $\dfrac{{{c}}}{{{d}}} \times \dfrac{{{f}}}{{{g}}}$.'],
               r'Quelles sont les priorités opératoires ?',
               [('a', '1..5'), ('b', '2..9'), ('c', '1..5'), ('d', '2..9'), ('f', '1..5'), ('g', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,d)==1', 'gcd(f,g)==1']),
     vrai_faux(r'Pour calculer $\left(' + F('{{a}}', '{{b}}') + ' + ' + F('{{c}}', '{{b}}') + r'\right) \times '
               + F('{{f}}', '{{g}}') + r'$, on calcule d\'abord la parenthèse.', True,
               [r'Ce qui est entre parenthèses se calcule en premier :'
                r' $\dfrac{{{a}}}{{{b}}} + \dfrac{{{c}}}{{{b}}} = \dfrac{{{eval:a+c}}}{{{b}}}$.'],
               r'Quelles sont les priorités opératoires ?',
               [('a', '1..5'), ('b', '2..9'), ('c', '1..5'), ('f', '1..5'), ('g', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,b)==1', 'gcd(f,g)==1', 'a!=c']),
     vrai_faux(r'Pour calculer $' + F('{{a}}', '{{b}}') + ' - ' + F('{{c}}', '{{d}}') + r' \div '
               + F('{{f}}', '{{g}}') + r'$, on met d\'abord les trois fractions au même dénominateur.', False,
               [r'La division passe avant la soustraction : on calcule d\'abord'
                r' $\dfrac{{{c}}}{{{d}}} \div \dfrac{{{f}}}{{{g}}}$, sans dénominateur commun.',
                r'Le même dénominateur ne sert qu\'à la soustraction, à la fin.'],
               r'Le même dénominateur sert-il pour une division ?',
               [('a', '1..5'), ('b', '2..9'), ('c', '1..5'), ('d', '2..9'), ('f', '1..5'), ('g', '2..9')],
               ['gcd(a,b)==1', 'gcd(c,d)==1', 'gcd(f,g)==1'])],
    specs_vf(0, False, {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'f': 2, 'g': 3})
    + specs_vf(1, True, {'a': 1, 'b': 3, 'c': 4, 'f': 2, 'g': 5})
    + specs_vf(2, False, {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'f': 2, 'g': 3}),
    'Vrai ou faux : a/b + c/d × f/g, l\'addition d\'abord (faux) ; (a/b + c/b) × f/g, la parenthèse'
    ' d\'abord ; a/b − c/d ÷ f/g, même dénominateur d\'abord (faux)', intent='course'))

# =============================================================================================
# H. Calculs avec des fractions · Méthodes (4-013)
# =============================================================================================

M3_VARS = ([('a', '1..5'), ('b', '2..9'), ('c', '1..5'), ('d', '2..9'), ('f', '1..5'), ('g', '2..9')],
           ['gcd(a,b)==1', 'gcd(c,d)==1', 'gcd(f,g)==1', 'b!=d', 'd!=g', 'b!=g'])
M3_SPEC = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'f': 2, 'g': 5}

ajouter('11-M3-methode-expression', modele(
    'Méthode : expression avec des fractions, par où commencer ?', '4-013', N_CALC,
    [choix(r'Pour calculer $' + F('{{a}}', '{{b}}') + ' - ' + F('{{c}}', '{{d}}') + r' \times '
           + F('{{f}}', '{{g}}') + r'$, on commence par…',
           r'le produit $' + F('{{c}}', '{{d}}') + r' \times ' + F('{{f}}', '{{g}}') + '$.',
           [r'la soustraction $' + F('{{a}}', '{{b}}') + ' - ' + F('{{c}}', '{{d}}') + '$.',
            r'mettre les trois fractions au même dénominateur.',
            r'renverser $' + F('{{f}}', '{{g}}') + '$.'],
           [r'La multiplication passe avant la soustraction.',
            r'Le même dénominateur ne sert qu\'à la soustraction, à la fin ; on ne renverse une fraction'
            r' que pour diviser.'],
           r'Quelle opération est prioritaire ?', *M3_VARS),
     choix(r'Pour calculer $\left(' + F('{{a}}', '{{b}}') + ' + ' + F('{{c}}', '{{d}}') + r'\right) \div '
           + F('{{f}}', '{{g}}') + r'$, on commence par…',
           r'la somme entre parenthèses, en mettant les deux fractions au même dénominateur.',
           [r'renverser $' + F('{{a}}', '{{b}}') + '$.',
            r'multiplier $' + F('{{c}}', '{{d}}') + '$ par $' + F('{{f}}', '{{g}}') + '$.',
            r'additionner les numérateurs entre eux et les dénominateurs entre eux.'],
           [r'Ce qui est entre parenthèses se calcule en premier ; pour additionner deux fractions, on les'
            r' met au même dénominateur.',
            r'Ensuite seulement, on divise par $\dfrac{{{f}}}{{{g}}}$ en multipliant par'
            r' $\dfrac{{{g}}}{{{f}}}$.'],
           r'Que calcule-t-on en premier dans une expression ?', *M3_VARS),
     choix(r'Pour calculer $' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + ' + '
           + F('{{f}}', '{{g}}') + r'$, on commence par…',
           r'la division, en multipliant $' + F('{{a}}', '{{b}}') + '$ par $' + F('{{d}}', '{{c}}') + '$.',
           [r'la somme $' + F('{{c}}', '{{d}}') + ' + ' + F('{{f}}', '{{g}}') + '$.',
            r'mettre les trois fractions au même dénominateur.',
            r'la division, en multipliant $' + F('{{a}}', '{{b}}') + '$ par $' + F('{{g}}', '{{f}}') + '$.'],
           [r'La division passe avant l\'addition.',
            r'Diviser par $\dfrac{{{c}}}{{{d}}}$, c\'est multiplier par son inverse, $\dfrac{{{d}}}{{{c}}}$.'],
           r'Quelle opération est prioritaire ? Par quelle fraction divise-t-on ?', *M3_VARS)],
    specs_choix(0, 'le produit', ['la soustraction', 'même dénominateur', 'renverser'], M3_SPEC)
    + specs_choix(1, 'la parenthèse', ['renverser', 'multiplier', 'numérateurs et dénominateurs'], M3_SPEC)
    + specs_choix(2, 'la division', ['la somme', 'même dénominateur', 'mauvaise fraction renversée'], M3_SPEC),
    'Choix de la démarche : a/b − c/d × f/g (le produit) ; (a/b + c/d) ÷ f/g (la parenthèse) ;'
    ' a/b ÷ c/d + f/g (la division, par l\'inverse)', intent='method'))

# =============================================================================================
# I. Calculs avec des fractions · Applications (4-013)
# =============================================================================================

M_G2D_DIV = "Tu as calculé de gauche à droite : la division passe avant l'addition et la soustraction."
M_SANS_RENV3 = "Tu as multiplié sans renverser : diviser par une fraction, c'est multiplier par son inverse."
M_MAUV_RENV = ("Tu as renversé la mauvaise fraction : on renverse celle par laquelle on divise, celle qui suit "
               "le signe ÷.")
M_PAR_IGN = "Tu as ignoré les parenthèses : ce qui est entre parenthèses se calcule en premier."
M_QUOT_RENV = ("Tu as renversé le quotient : c'est la parenthèse qu'on divise par la fraction, pas "
               "l'inverse.")
M_SOUS_DAB = "Tu as soustrait d'abord : la division passe avant la soustraction."
M_PREM_RENV3 = ("Tu as renversé les deux fractions de la division : on renverse seulement celle par laquelle "
                "on divise.")

# Petites fractions irréductibles, plus petites que 1
PETITES = [('b', '2..6'), ('a', '1..{{eval:b-1}}'), ('d', '2..6'), ('c', '1..{{eval:d-1}}'),
           ('g', '2..6'), ('f', '1..{{eval:g-1}}')]
IRRED = ['gcd(a,b)==1', 'gcd(c,d)==1', 'gcd(f,g)==1']

# v0 : a/b + c/d ÷ f/g = (adf + bcg) / (bdf)
A3_0 = (lambda t: Fr(t['a'], t['b']) + Fr(t['c'] * t['g'], t['d'] * t['f']),
        [lambda t: (Fr(t['a'], t['b']) + Fr(t['c'], t['d'])) * Fr(t['g'], t['f']),
         lambda t: Fr(t['a'], t['b']) + Fr(t['c'] * t['f'], t['d'] * t['g']),
         lambda t: Fr(t['a'], t['b']) + Fr(t['d'] * t['f'], t['c'] * t['g'])])
# v1 : (a/b − c/d) ÷ f/g = (ad − bc) g / (bdf), avec ad > bc
A3_1 = (lambda t: (Fr(t['a'], t['b']) - Fr(t['c'], t['d'])) * Fr(t['g'], t['f']),
        [lambda t: Fr(t['a'], t['b']) - Fr(t['c'] * t['g'], t['d'] * t['f']),
         lambda t: (Fr(t['a'], t['b']) - Fr(t['c'], t['d'])) * Fr(t['f'], t['g']),
         lambda t: Fr(t['f'], t['g']) / (Fr(t['a'], t['b']) - Fr(t['c'], t['d']))])
# v2 : a/b ÷ c/d − f/g = (adg − bcf) / (bcg), avec cg ≠ df
A3_2 = (lambda t: Fr(t['a'] * t['d'], t['b'] * t['c']) - Fr(t['f'], t['g']),
        [lambda t: Fr(t['a'], t['b']) / (Fr(t['c'], t['d']) - Fr(t['f'], t['g'])),
         lambda t: Fr(t['a'] * t['c'], t['b'] * t['d']) - Fr(t['f'], t['g']),
         lambda t: Fr(t['b'] * t['d'], t['a'] * t['c']) - Fr(t['f'], t['g'])])


def sans_collision(variables, conditions, juste, errs, nom):
    """Condition qui écarte les tirages où deux valeurs (réponse, erreurs) coïncident, par liste explicite."""
    mauvais = collisions(variables, conditions, juste, errs)
    print(f'  {nom} : {len(mauvais)} tirage(s) écarté(s) par collision')
    return mauvais


# Conditions : tailles bornées, puis tirages où deux valeurs coïncideraient (relevés par `collisions()`)
A3_VARS = {0: (PETITES, IRRED + ['b*d*f<=72', 'c*g!=d*f', '(a*d+b*c)*c*g*g!=(a*c*g+b*d*f)*d*f']),
           1: (PETITES, IRRED + ['a*d>b*c', 'b*d*f<=72', '(a*d-b*c)*g!=b*d*f',
                                 '(a*d*f-b*c*g)*g!=(a*d-b*c)*f*f']),
           2: (PETITES, IRRED + ['c*g!=d*f', 'b*c*g<=72', 'a*d*g*d*g!=(a*c*g-b*d*f)*(c*g-d*f)',
                                 '(a*d*g-b*c*f)*(c*g-d*f)!=a*d*g*c*g'])}

for vi, (juste, errs) in enumerate((A3_0, A3_1, A3_2)):
    variables, conditions = A3_VARS[vi]
    mauvais = sans_collision(variables, conditions, juste, errs, f'A3 v{vi}')
    assert not mauvais, (vi, mauvais[:10])
    VERIFS.append(('A3', vi, variables, conditions, juste, errs))

A3_SPEC = {0: {'b': 2, 'a': 1, 'd': 3, 'c': 2, 'g': 5, 'f': 4},
           1: {'b': 2, 'a': 1, 'd': 3, 'c': 1, 'g': 5, 'f': 2},
           2: {'b': 3, 'a': 2, 'd': 4, 'c': 3, 'g': 2, 'f': 1}}

ajouter('12-A3-expression-division', modele(
    'Expression avec une division de fractions', '4-013', N_CALC,
    [saisie('$$' + F('{{a}}', '{{b}}') + ' + ' + F('{{c}}', '{{d}}') + r' \div ' + F('{{f}}', '{{g}}')
            + ' = ?$$', FRAC('a*d*f+b*c*g', 'b*d*f'),
            [(FR_ERR('(a*d+b*c)*g', 'b*d*f'), M_G2D_DIV, 'de gauche à droite'),
             (FR_ERR('a*d*g+b*c*f', 'b*d*g'), M_SANS_RENV3, 'sans renverser'),
             (FR_ERR('a*c*g+b*d*f', 'b*c*g'), M_MAUV_RENV, 'mauvaise fraction renversée')],
            [r'La division passe avant l\'addition : diviser par $\dfrac{{{f}}}{{{g}}}$, c\'est multiplier'
             r' par $\dfrac{{{g}}}{{{f}}}$.',
             r'$$\begin{align} \dfrac{{{a}}}{{{b}}} + \dfrac{{{c}}}{{{d}}} \div \dfrac{{{f}}}{{{g}}} &='
             r' \dfrac{{{a}}}{{{b}}} + \dfrac{{{c}}}{{{d}}} \times \dfrac{{{g}}}{{{f}}} \\ &='
             r' \dfrac{{{a}}}{{{b}}} + \dfrac{{{eval:c*g}}}{{{eval:d*f}}} \\ &= '
             + FRAC('a*d*f+b*c*g', 'b*d*f') + r' \end{align}$$'],
            r'Commence par la division : par quoi la remplace-t-on ?', *A3_VARS[0]),
     saisie(r'$$\left(' + F('{{a}}', '{{b}}') + ' - ' + F('{{c}}', '{{d}}') + r'\right) \div '
            + F('{{f}}', '{{g}}') + ' = ?$$', FRAC('(a*d-b*c)*g', 'b*d*f'),
            [(FR_ERR('a*d*f-b*c*g', 'b*d*f'), M_PAR_IGN, 'parenthèses ignorées'),
             (FR_ERR('(a*d-b*c)*f', 'b*d*g'), M_SANS_RENV3, 'sans renverser'),
             (FR_ERR('b*d*f', '(a*d-b*c)*g'), M_QUOT_RENV, 'quotient renversé')],
            [r'On calcule d\'abord la parenthèse, au même dénominateur :'
             r' $\dfrac{{{a}}}{{{b}}} - \dfrac{{{c}}}{{{d}}} = \dfrac{{{eval:a*d-b*c}}}{{{eval:b*d}}}$.',
             r'Puis on multiplie par l\'inverse de $\dfrac{{{f}}}{{{g}}}$ :'
             r' $\dfrac{{{eval:a*d-b*c}}}{{{eval:b*d}}} \times \dfrac{{{g}}}{{{f}}} = '
             + FRAC('(a*d-b*c)*g', 'b*d*f') + '$.'],
            r'Commence par la parenthèse.', *A3_VARS[1]),
     saisie('$$' + F('{{a}}', '{{b}}') + r' \div ' + F('{{c}}', '{{d}}') + ' - ' + F('{{f}}', '{{g}}')
            + ' = ?$$', FRAC('a*d*g-b*c*f', 'b*c*g'),
            [(FR_ERR('a*d*g', 'b*(c*g-d*f)'), M_SOUS_DAB, 'soustraction d\'abord'),
             (FR_ERR('a*c*g-b*d*f', 'b*d*g'), M_SANS_RENV3, 'sans renverser'),
             (FR_ERR('b*d*g-a*c*f', 'a*c*g'), M_PREM_RENV3, 'les deux renversées')],
            [r'La division passe avant la soustraction : diviser par $\dfrac{{{c}}}{{{d}}}$, c\'est'
             r' multiplier par $\dfrac{{{d}}}{{{c}}}$.',
             r'$$\begin{align} \dfrac{{{a}}}{{{b}}} \div \dfrac{{{c}}}{{{d}}} - \dfrac{{{f}}}{{{g}}} &='
             r' \dfrac{{{eval:a*d}}}{{{eval:b*c}}} - \dfrac{{{f}}}{{{g}}} \\ &= '
             + FRAC('a*d*g-b*c*f', 'b*c*g') + r' \end{align}$$'],
            r'Commence par la division.', *A3_VARS[2])],
    [],  # specs ajoutées plus bas, calculées
    'Expression avec une division de fractions : a/b + c/d ÷ f/g, (a/b − c/d) ÷ f/g, a/b ÷ c/d − f/g ;'
    ' résultat irréductible ; erreurs prévues : priorités, sans renverser, mauvaise fraction renversée',
    delay=90, instruction='Calcule.'))


def specs_calculees(vi, t, juste, errs, messages):
    out = [spec('Réponse juste : ' + tape(juste(t)), vi, tape(juste(t)), 'correct', t)]
    for f, (msg, label) in zip(errs, messages):
        out.append(spec('Erreur prévue : ' + label, vi, tape(f(t)), 'incorrect', t, msg))
    return out


A3_MSG = {0: [(M_G2D_DIV, 'de gauche à droite'), (M_SANS_RENV3, 'sans renverser'),
              (M_MAUV_RENV, 'mauvaise fraction renversée')],
          1: [(M_PAR_IGN, 'parenthèses ignorées'), (M_SANS_RENV3, 'sans renverser'),
              (M_QUOT_RENV, 'quotient renversé')],
          2: [(M_SOUS_DAB, "soustraction d'abord"), (M_SANS_RENV3, 'sans renverser'),
              (M_PREM_RENV3, 'les deux renversées')]}
for vi, (juste, errs) in enumerate((A3_0, A3_1, A3_2)):
    t = A3_SPEC[vi]
    assert t in domaine(*A3_VARS[vi]), (vi, t)
    MODELES[-1][1]['testSpecs'] += specs_calculees(vi, t, juste, errs, A3_MSG[vi])


# =============================================================================================
# Écriture
# =============================================================================================

def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, m):
    m = sans_barre(m)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    verifier()
    for nom, m in MODELES:
        ecrire(sys.argv[1], nom, m)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
