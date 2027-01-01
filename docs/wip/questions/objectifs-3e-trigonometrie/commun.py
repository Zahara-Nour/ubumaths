"""Briques communes aux scripts g1.py à g4.py (objectifs de la trigonométrie, 3e).

Paquets : docs/archive/wip/objectifs-3e-trigonometrie-progress.md. Un cas = une variation, avec ses lettres et sa figure en clair.
Lettres d'un triangle : (sommet de l'angle droit, sommet de l'angle aigu étudié, troisième sommet).
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))

import objectifs_suites_commun as base  # noqa: E402
from objectifs_suites_commun import case, choix, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('3',)
N = 'Géométrie > Trigonométrie du triangle rectangle'
LONG, ANGLE = N + ' > calcul de longueurs', N + " > calcul d'angles"
L1, L2, L3, L4, L5, L6 = tuple('ABC'), tuple('RST'), tuple('EFG'), tuple('KLM'), tuple('DIJ'), tuple('PUV')
RAD = '*\\pi/180'


def _valeur(expression, valeurs):
    """Comme l'évaluateur commun, avec les fonctions trigonométriques (en radians, comme le site)."""
    e = expression.replace('\\pi', 'PI').replace('^', '**').replace('||', ' or ').replace('&&', ' and ')
    env = {k: Fraction(str(v)) for k, v in valeurs.items() if re.fullmatch(r'-?\d+(\.\d+)?(e-?\d+)?', str(v))}
    e = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'Fraction("\1")', e)
    return eval(e, {'Fraction': Fraction, 'PI': math.pi, 'abs': abs, 'min': min, 'max': max, 'round': lambda x: math.floor(x + Fraction(1, 2)),
                    'floor': math.floor, 'gcd': lambda a, b: math.gcd(int(a), int(b)), 'mod': lambda a, b: a % b,
                    **{f: getattr(math, f) for f in ('cos', 'sin', 'tan', 'acos', 'asin', 'atan', 'sqrt')}}, env)


base._valeur = _valeur


def E(x, fmt='d'):
    return f'{{{{eval:{x}{";" + fmt if fmt else ""}}}}}'


def q(haut, bas):
    """Espaces autour d'un gabarit : `{{{` se lit mal."""
    haut, bas = (f' {x} ' if x.startswith('{{') or x.endswith('}}') else x for x in (haut, bas))
    return f'\\dfrac{{{haut}}}{{{bas}}}'


def hat(noms):
    a, b, c = noms
    a, c = sorted((a, c))
    return f'\\widehat{{{a}{b}{c}}}'


def deg(x):
    return f'{x}^{{\\circ}}'


def cotes(noms):
    a, b, c = noms
    return {r: ''.join(sorted(x)) for r, x in (('adj', a + b), ('opp', a + c), ('hyp', b + c))}


FN = {'cos': ('adj', 'hyp'), 'sin': ('opp', 'hyp'), 'tan': ('opp', 'adj')}
NOM = {'cos': 'le cosinus', 'sin': 'le sinus', 'tan': 'la tangente'}
ROLE = {'adj': 'côté adjacent', 'opp': 'côté opposé', 'hyp': 'hypoténuse'}
DEF = {'cos': 'Le cosinus est le quotient du côté adjacent par l\'hypoténuse.', 'sin': 'Le sinus est le quotient du côté opposé par l\'hypoténuse.',
       'tan': 'La tangente est le quotient du côté opposé par le côté adjacent.'}


def quotient(f, noms):
    c = cotes(noms)
    return q(c[FN[f][0]], c[FN[f][1]])


def reperer(noms):
    c = cotes(noms)
    return (f'Regarde l\'angle ${hat(noms)}$ de ce triangle. L\'hypoténuse est $[{c["hyp"]}]$ (en face de l\'angle droit), le côté adjacent est '
            f'$[{c["adj"]}]$ (il touche l\'angle) et le côté opposé est $[{c["opp"]}]$ (en face de l\'angle).')


def cote_etiquette(x, y):
    n = math.hypot(x, y) or 1
    v = 'haut' if y / n > 0.38 else 'bas' if y / n < -0.38 else ''
    h = 'droite' if x / n > 0.38 else 'gauche' if x / n < -0.38 else ''
    return '-'.join(t for t in (v, h) if t)


def bloc(lignes, description, haut='7.2', larg='10'):
    return f'```figure\nfenetre: 0 ; {larg} ; 0 ; {haut}\ndescription: {description}\n---\n' + '\n'.join(lignes) + '\n```'


def arr(x):
    return E(f'round(100*({x}))/100')


def triangle(noms, al='40', incline=0, g=1, hauteur=None, marque=True):
    """Triangle rectangle inscrit dans un cercle de centre (5 ; 3,6) : il tient dans la fenêtre quels que soient l'angle `al`
    (en degrés, au sommet noms[1]) et l'inclinaison (direction du côté adjacent)."""
    a, b, c = noms
    R = 3.1

    def pt(nom, signe, t, nominal):
        x, y = (f'{centre}{signe}{R}*{f}(({incline}{t})*\\pi/180)' for centre, f in (('5', 'cos'), ('3.6', 'sin')))
        s = 1 if signe == '+' else -1
        th = math.radians(nominal)
        return f'{nom} = point({arr(x)}, {arr(y)}, etiquette="{cote_etiquette(s * math.cos(th), s * math.sin(th))}")'
    plus, moins = ('+', '-') if g > 0 else ('-', '+')
    lignes = [pt(a, '+', f'{moins}({al})', incline - g * 42), pt(b, '-', f'{plus}({al})', incline + g * 42), pt(c, '+', f'{plus}({al})', incline + g * 42),
              f'segment({a}, {b})', f'segment({b}, {c})', f'segment({c}, {a})', f'angle({b}, {a}, {c}, marque="carre")']
    texte = f'Triangle {a}{b}{c} rectangle en {a}'
    if hauteur:
        k = f'cos(({al})*\\pi/180)*cos(({al})*\\pi/180)'
        hx, hy = (f'{centre}+{R}*(2*{k}-1)*{f}(({incline}{plus}({al}))*\\pi/180)' for centre, f in (('5', 'cos'), ('3.6', 'sin')))
        th = math.radians(incline + g * 42 + g * 90)
        lignes += [f'{hauteur} = point({arr(hx)}, {arr(hy)}, etiquette="{cote_etiquette(math.cos(th), math.sin(th))}")', f'segment({a}, {hauteur})',
                   f'angle({b}, {hauteur}, {a}, marque="carre")']
        texte += f', {hauteur} pied de la hauteur issue de {a}'
    if marque:
        lignes.append(f'angle({c}, {b}, {a})')
        texte += f', angle en {b} marqué'
    return bloc(lignes, texte + '.')


def rect(noms):
    a, b, c = noms
    return f'Le triangle ${a}{b}{c}$ est rectangle en ${a}$ sur cette figure.'


def long(nom, valeur, unite='cm'):
    return f'${nom}={valeur}~\\unit{{{unite}}}$'


# --- Calculs arrondis --------------------------------------------------------------------------------------------
PRES = {1: ('10', '10'), 0: ('1', '1')}
RADIANS = ('Calculatrice en radians', 'Ta calculatrice est réglée en radians : règle-la en degrés, puis refais le calcul.')


def arrondi(x, d=1):
    return f'round(10*({x}))/10' if d else f'round({x})'


def conditions(x, erreurs, d=1, ecart=None):
    """Arrondi sans ambiguïté, et réponses fausses deux à deux différentes."""
    k = '10*' if d else ''
    tout = [x, *(e[0] for e in erreurs)]
    entier = [f'mod(round(10*({x})),10) != 0', f'abs(10*({x})-round(10*({x}))) > 0.001'] if d else []  # « au dixième » : jamais 15 pour 15,0, ni « ≈ 4,5 » pour 4,5 exact (cosinus de 60°)
    return [f'abs({k}({x})-round({k}({x}))) < 0.4', *entier] + [f'abs(({u})-({v})) > {ecart or (0.11 if d else 1.1)}' for i, u in enumerate(tout) for v in tout[i + 1:]]


def reponse(x, erreurs, d=1, libres=()):
    """`libres` : erreurs qui peuvent tomber sur la bonne réponse (le juge les ignore alors)."""
    return case(E(arrondi(x, d)), [err(E(arrondi(e, d)), n, m) for e, n, m in [*erreurs, *libres]])


def environ(nom, x, unite, d=1):
    return f'${nom}\\approx {E(arrondi(x, d))}~\\unit{{{unite}}}$'


# --- Modèles de calcul, communs aux groupes 2 à 4 -------------------------------------------------------------------
LE = {'adj': 'le côté adjacent', 'opp': 'le côté opposé', 'hyp': 'l\'hypoténuse'}
HL = 'Repère ce que tu connais et ce que tu cherches : hypoténuse, côté adjacent ou côté opposé ? Puis choisis entre cosinus, sinus et tangente.'
HA = 'Repère les deux côtés connus : hypoténuse, côté adjacent ou côté opposé ? Puis choisis entre cosinus, sinus et tangente.'
BANDE = ['b != 45']


def f_de(f, angle, degres=True):
    return f'{f}({angle}{RAD if degres else ""})'


def puces(*l):
    return '\n'.join(f'- {x}' for x in l)


def etapes_longueur(f, noms, cherche, unite, x, d=1, k='{{k}}', b='{{b}}'):
    """Le quotient, le calcul, le résultat : une égalité par ligne."""
    co = cotes(noms)
    connu = [r for r in FN[f] if r != cherche][0]
    haut = cherche == FN[f][0]
    return [f'Par rapport à l\'angle connu, on a {LE[connu]} et on cherche {LE[cherche]} : on utilise {NOM[f]}.',
            f'$$\\{f}{hat(noms)}={quotient(f, noms)}$$',
            f'$$\\{f}({deg(b)})={q(co[cherche], k) if haut else q(k, co[cherche])}$$',
            f'$${co[cherche]}={k}\\times\\{f}({deg(b)})$$' if haut else f'$${co[cherche]}={q(k, chr(92) + f + "(" + deg(b) + ")")}$$',
            environ(co[cherche], x, unite, d) + ' en réglant la calculatrice en degrés.']


def longueur(f, noms, cherche, incline=0, g=1, unite='cm', texte=None, phrase=None, figure=True, b='20..70', k='3..15', cond=(), d=1):
    """Un angle `b` et un côté `k` connus ; `cherche` : 'adj', 'opp' ou 'hyp'."""
    co = cotes(noms)
    connu = [r for r in FN[f] if r != cherche][0]
    F, haut = f_de(f, 'b'), cherche == FN[f][0]
    x = f'k*{F}' if haut else f'k/{F}'
    autre = {'cos': 'sin', 'sin': 'cos', 'tan': 'sin'}[f]
    FA = f_de(autre, 'b')
    faux = [(f'k/{F}' if haut else f'k*{F}', 'Division au lieu de multiplication' if haut else 'Multiplication au lieu de division',
             f'La longueur cherchée est au {"numérateur : on multiplie" if haut else "dénominateur : on divise"}, on ne {"divise" if haut else "multiplie"} pas.'),
            (f'k*{FA}' if haut else f'k/{FA}', f'{NOM[autre].split()[-1].capitalize()} au lieu de {NOM[f].split()[-1]}',
             f'Tu as utilisé {NOM[autre]}. Ici, les deux côtés en jeu sont {LE[FN[f][0]]} et {LE[FN[f][1]]} : il faut {NOM[f]}.'),
            (f'k*{f_de(f, "b", False)}' if haut else f'k/{f_de(f, "b", False)}', *RADIANS)]
    dessin = triangle(noms, 'b', incline, g)
    donnees = puces(f'{long(co[connu], "{{k}}", unite)} et ${hat(noms)}={deg("{{b}}")}$')
    a, s, c = noms
    intro = (texte or f'Le triangle ${a}{s}{c}$ est rectangle en ${a}$' + (' sur cette figure.' if figure else ' et voici ses mesures connues. Tu peux faire un schéma.')) + ' On donne :'
    etapes = etapes_longueur(f, noms, cherche, unite, x, d)
    if not figure:
        etapes[0] = f'{dessin}\n\n{etapes[0]}'
    return variation(f'{intro}\n\n{donnees}\n\n{dessin + chr(10) * 2 if figure else ""}{phrase or "Calcule la longueur"} ${co[cherche]}$ arrondie {"au dixième" if d else "à l" + chr(39) + "unité"}.\n\n${co[cherche]}\\approx ?~\\unit{{{unite}}}$',
                     [var('b', b), var('k', k)], [reponse(x, faux, d)], etapes, HL, [*conditions(x, faux, d), *cond])


INV = '*180/\\pi'


def mesure(f, noms, incline=0, g=1, unite='cm', texte=None, phrase=None, plages=('30..140', '40..150'), cond=(), entre=(15, 75)):
    """Deux côtés connus, en dixièmes ; on cherche l'angle, au degré."""
    co = cotes(noms)
    haut, bas = FN[f]
    x = f'a{f}(m/n){INV}'
    faux = [(f'90-a{f}(m/n){INV}', 'L\'autre angle aigu', 'C\'est l\'autre angle aigu du triangle. Vérifie quel côté touche l\'angle demandé et lequel est en face.')]
    if f == 'tan':
        faux.append((f'asin(m/n){INV}', 'Sinus au lieu de tangente', 'Tu as utilisé le sinus, mais aucun des deux côtés connus n\'est l\'hypoténuse : il faut la tangente.'))
    else:
        faux.append((f'atan(m/n){INV}', 'Tangente à la place', f'Tu as utilisé la tangente, mais l\'hypoténuse est connue : il faut {NOM[f]}.'))
    a, s, c = noms
    intro = (texte or f'Le triangle ${a}{s}{c}$ est rectangle en ${a}$ sur cette figure.') + ' On donne :'
    vs = [var('mm', plages[0]), var('nn', plages[1]), var('m', 'eval:mm/10'), var('n', 'eval:nn/10')]
    return variation(f'{intro}\n\n{puces(long(co[haut], E("m"), unite) + " et " + long(co[bas], E("n"), unite))}\n\n{triangle(noms, x, incline, g)}\n\n'
                     f'{phrase or "Calcule la mesure de l" + chr(39) + "angle"} ${hat(noms)}$ arrondie au degré.\n\n${hat(noms)}\\approx ?^{{\\circ}}$',
                     vs, [reponse(x, faux, 0)], etapes_mesure(f, noms, x), HA,
                     ['mm < nn', f'{x} >= {entre[0]}', f'{x} <= {entre[1]}', *conditions(x, faux, 0), *cond])


def touche(f):
    return f'\\{f}^{{-1}}'


def etapes_mesure(f, noms, x):
    haut, bas = FN[f]
    return [f'Par rapport à l\'angle cherché, on connaît {LE[haut]} et {LE[bas]} : on utilise {NOM[f]}.',
            f'$$\\{f}{hat(noms)}={quotient(f, noms)}={q(E("m"), E("n"))}$$',
            f'Avec la touche ${touche(f)}$ de la calculatrice en degrés, on trouve ${hat(noms)}\\approx {E(f"round({x})")}^{{\\circ}}$ au degré près.']


# --- Tirage valide pour les specs, et part des tirages valides ------------------------------------------------------
def tirer(v, essais=600):
    """Un tirage qui respecte les conditions et où chaque erreur prévue diffère de la réponse et des autres."""
    import random
    alea, bons, jeu_retenu = random.Random(3), 0, None
    for _ in range(essais):
        jeu = {}
        for x in v['variables']:
            e = x['expression']
            if e.startswith('eval:'):
                jeu[x['name']] = base._ecrire(_valeur(e[5:], jeu), 'd')
            elif '..' in e:
                a, b = map(int, e.split('..'))
                jeu[x['name']] = alea.randint(a, b)
            else:
                jeu[x['name']] = alea.choice(e.split('|'))
        try:
            if not all(_valeur(c, jeu) for c in v['conditions']):
                continue
        except (ValueError, ZeroDivisionError, TypeError):
            continue
        bons += 1
        if jeu_retenu is None:
            tout = [[base.rendre(c['expectedAnswer'], jeu), *(base.rendre(e['answer'], jeu) for e in c.get('expectedErrors', []))] for c in v['blanks']]
            if all(len(set(t)) == len(t) for t in tout):
                jeu_retenu = {x['name']: jeu[x['name']] for x in v['variables'] if not x['expression'].startswith('eval:')}
    print(f'   {100 * bons // essais} % de tirages valides', end='')
    assert bons >= essais / 10 and jeu_retenu is not None, (bons, v['statement'][:300], v['conditions'])
    return jeu_retenu


def insecable(texte):
    """Espace insécable devant « : », « ? » et entre un mot court et sa formule, hors des blocs : sinon le signe passe seul à la ligne."""
    morceaux = re.split(r'(```.*?```)', texte, flags=re.S)
    return ''.join(m if m.startswith('```') else re.sub(r' (?=[:?](\s|$))', '\u00a0', m) for m in morceaux)


def ecrire_modeles(modele):
    """Enveloppe `modele` : sans valeurs données, les specs prennent un tirage valide au hasard (toujours le même)."""
    def m(nom, titre, description, point, variations, valeurs=None, *reste, **autres):
        for v in variations:
            v['statement'] = insecable(v['statement'])
            v['correction']['steps'] = [insecable(e) for e in v['correction']['steps']]
            v['hint'] = insecable(v['hint'])
        if valeurs is None:
            print(nom, end='')
            valeurs = [tirer(v) for v in variations]
            print()
        return modele(nom, titre, description, point, variations, valeurs, *reste, **autres)
    return m
