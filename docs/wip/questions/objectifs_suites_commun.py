"""Briques communes aux scripts `objectifs-suites-<groupe>.py` (objectifs des suites, 1re spé).

`tester(variations, valeurs)` écrit les specs : pour chaque jeu de valeurs, la réponse juste, puis chaque erreur
prévue avec son message. Les gabarits `{{nom}}`, `{{eval:…}}`, `{{…;+}}`, `{{…;d}}`, `{{…;()}}` et `{{if:…|…|…}}` sont
calculés ici ; ne pas y mettre de calcul littéral (`{{eval:a*n+b}}`) : écrire `{{a}}n{{b;+}}`.
"""
import itertools
import re
from fractions import Fraction

from objectifs_second_degre_commun import case as _case, dossier, err as _err, spec, var, variation

__all__ = ['groupe', 'qcm', 'case', 'dossier', 'err', 'spec', 'var', 'variation', 'choix', 'tester', 'distinctes', 'suite', 'rendre']

GEN = 'Suites > Généralités sur les suites'
FORME = GEN + ' > explicite ou par récurrence'


def case(attendu, erreurs=None, forme=None, **options):
    """Réponse littérale (avec n) sans forme demandée par l'énoncé : toute écriture juste est acceptée."""
    if forme is None and re.search(r'(?<![a-z:])n(?![a-z])', re.sub(r'\{\{(?!if:).*?\}\}', '', attendu)):
        forme = {'pattern': 'u'}
    return {**_case(attendu, erreurs, forme), **options}


def err(answer, label, message):
    """Le juge réécrit `$n+1$` en `$n + 1$` : le message est écrit d'emblée ainsi."""
    return _err(answer, label, re.sub(r'\$n([+-])(\d)\$', r'$n \1 \2$', message))


def choix(options, plusieurs=False, melanger=True):
    return ('```choix\n' + ('plusieurs: oui\n' if plusieurs else '') + ('' if melanger else 'melanger: non\n')
            + ''.join('- ' + o + '\n' for o in options) + '```')


def qcm(enonce, options, juste, erreurs, variables, etapes, hint, conditions=None, melanger=False):
    """Question à une bonne option ; `erreurs` : {indice: (nom, message)}."""
    return variation(enonce + '\n\n' + choix(options, melanger=melanger), variables,
                     [case(str(juste), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def suite(formule, debut='pour tout entier naturel $n$'):
    return f'La suite $(u_n)$ est définie, {debut}, par $u_n={formule}$.'


def distinctes(*expressions):
    """Conditions : deux à deux différentes (une erreur prévue ne tombe ni sur la réponse ni sur une autre)."""
    return [f'({a}) - ({b}) != 0' for a, b in itertools.combinations(expressions, 2)]


def _valeur(expression, valeurs):
    e = re.sub(r'\bmod\(', 'mod(', expression).replace('^', '**').replace('||', ' or ').replace('&&', ' and ')
    env = {k: Fraction(str(v)) for k, v in valeurs.items() if re.fullmatch(r'-?\d+(\.\d+)?', str(v))}
    e = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'Fraction("\1")', e)
    return eval(e, {'Fraction': Fraction, 'abs': abs, 'min': min, 'max': max, 'round': round,
                    'mod': lambda a, b: a % b}, env)


def _ecrire(v, fmt):
    if isinstance(v, bool):
        return v
    v = Fraction(v)
    if v.denominator == 1:
        t = str(v.numerator)
    elif fmt and 'd' in fmt:
        t = repr(float(v))
    else:
        t = ('-' if v < 0 else '') + '\\frac{%d}{%d}' % (abs(v.numerator), v.denominator)
    if fmt and '+' in fmt and v >= 0:
        t = '+' + t
    if fmt and '()' in fmt and v < 0:
        t = '(' + t + ')'
    return t


def rendre(gabarit, valeurs):
    def un(m):
        corps = m.group(1)
        if corps.startswith('if:'):
            cond, oui, non = (corps[3:].split('|') + [''])[:3]
            return oui if _valeur(cond, valeurs) else non
        expression, _, fmt = corps.partition(';')
        if expression.startswith('eval:'):
            expression = expression[5:]
        return _ecrire(_valeur(expression, valeurs), fmt)

    avant = None
    while avant != gabarit:
        avant = gabarit
        gabarit = re.sub(r'\{\{((?:(?!\{\{|\}\}).)*)\}\}', un, gabarit)
    return gabarit


def tester(variations, valeurs, en_plus=()):
    """`valeurs` : une liste de dictionnaires par variation (les variables calculées se déduisent)."""
    specs = []
    for vi, (v, jeux) in enumerate(zip(variations, valeurs, strict=True)):
        for jeu in jeux if isinstance(jeux, list) else [jeux]:
            jeu = dict(jeu)
            for x in v['variables']:
                if x['name'] not in jeu:
                    assert x['expression'].startswith('eval:'), ('valeur manquante', x['name'], v['statement'])
                    jeu[x['name']] = _ecrire(_valeur(x['expression'][5:], jeu), 'd')
            for c in v['conditions']:
                assert _valeur(c, jeu), ('condition fausse', c, jeu)
            if not v['blanks']:
                continue  # geste (points à placer) : specs écrites par le script
            justes = [rendre(b['expectedAnswer'], jeu) for b in v['blanks']]
            specs.append(spec('juste', vi, justes, 'correct', jeu))
            for i, b in enumerate(v['blanks']):
                for e in b.get('expectedErrors', []):
                    fausses = list(justes)
                    fausses[i] = rendre(e['answer'], jeu)
                    specs.append(spec(e['label'], vi, fausses, 'incorrect', jeu, rendre(e['message'], jeu)))
    return specs + list(en_plus)


def groupe(chemin, noeud_defaut):
    """Rend la fonction `modele` d'un groupe : elle écrit le fichier et ses specs.

    Une formule en n à trouver : la remarque « symbole de multiplication » (½ point) est coupée.
    """
    ecrire = dossier(chemin, noeud_defaut)

    def modele(nom, titre, description, point, variations, valeurs, en_plus=(), options=None, **autres):
        if any(b.get('requiredForm') == {'pattern': 'u'} for v in variations for b in v['blanks']):
            options = {'constraints': {'products': 'off'}, **(options or {})}
        specs = tester(variations, valeurs, en_plus)
        for v in variations:
            if not v['blanks']:
                del v['blanks']
        ecrire(nom, titre, description, point, variations, specs, options=options, **autres)

    return modele
