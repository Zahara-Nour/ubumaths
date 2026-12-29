"""Briques communes aux scripts `objectifs-suites-<groupe>.py` (objectifs des suites, 1re spé).

`tester(variations, valeurs)` écrit les specs : pour chaque jeu de valeurs, la réponse juste, puis chaque erreur
prévue avec son message. Les gabarits `{{nom}}`, `{{eval:…}}`, `{{…;+}}`, `{{…;d}}`, `{{…;()}}` et `{{if:…|…|…}}` sont
calculés ici ; ne pas y mettre de calcul littéral (`{{eval:a*n+b}}`) : écrire `{{a}}n{{b;+}}`.
"""
import itertools
import json
import math
import os
import re
from fractions import Fraction

from objectifs_second_degre_commun import case as _case, dossier, err as _err, spec, var, variation

__all__ = ['groupe', 'qcm', 'cocher', 'sens', 'case', 'dossier', 'err', 'spec', 'var', 'variation', 'choix', 'tester', 'distinctes', 'suite', 'rendre']

GEN = 'Suites > Généralités sur les suites'
FORME = GEN + ' > explicite ou par récurrence'


def case(attendu, erreurs=None, forme=None, **options):
    """Réponse littérale (avec n) sans forme demandée par l'énoncé : toute écriture juste est acceptée."""
    if forme is None and re.search(r'(?<![a-z:])n(?![a-z])', re.sub(r'\{\{(?!if:).*?\}\}', '', attendu)):
        forme = {'pattern': 'u'}
    return {**_case(attendu, erreurs, forme), **options}


def err(answer, label, message):
    """Le juge réécrit `$n+1$` en `$n + 1$` : le message est écrit d'emblée ainsi."""
    return _err(answer, label, re.sub(r'\$([nk])([+-])(\d)\$', r'$\1 \2 \3$', message))


def choix(options, plusieurs=False, melanger=True):
    return ('```choix\n' + ('plusieurs: oui\n' if plusieurs else '') + ('' if melanger else 'melanger: non\n')
            + ''.join('- ' + o + '\n' for o in options) + '```')


def qcm(enonce, options, juste, erreurs, variables, etapes, hint, conditions=None, melanger=False):
    """Question à une bonne option ; `erreurs` : {indice: (nom, message)}."""
    return variation(enonce + '\n\n' + choix(options, melanger=melanger), variables,
                     [case(str(juste), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)


def cocher(enonce, options, erreurs, variables, etapes, hint, conditions=None):
    """Choix à plusieurs réponses : les deux premières options sont justes ; `erreurs` : une par mauvaise option."""
    assert len(erreurs) == len(options) - 2
    return variation(enonce + '\n\n' + choix(options, plusieurs=True), variables,
                     [case('0;1', [err(str(i + 2), *e) for i, e in enumerate(erreurs)])], etapes, hint, conditions)


SENS3 = ['croissante', 'décroissante', 'ni croissante, ni décroissante']


def sens(definition, juste, messages, variables, etapes, hint, conditions=None):
    """« La suite est : » croissante, décroissante, ni l'une ni l'autre ; `messages` : {indice: message}."""
    noms = ['Croissante', 'Décroissante', 'Ni l\'une ni l\'autre']
    return qcm(definition + '\n\nLa suite $(u_n)$ est :', SENS3, juste,
               {i: (noms[i], m) for i, m in messages.items() if i != juste}, variables, etapes, hint, conditions)


def suite(formule, debut='pour tout entier naturel $n$'):
    return f'La suite $(u_n)$ est définie, {debut}, par $u_n={formule}$.'


def distinctes(*expressions):
    """Conditions : deux à deux différentes (une erreur prévue ne tombe ni sur la réponse ni sur une autre)."""
    return [f'({a}) - ({b}) != 0' for a, b in itertools.combinations(expressions, 2)]


def _valeur(expression, valeurs):
    e = re.sub(r'\bmod\(', 'mod(', expression).replace('^', '**').replace('||', ' or ').replace('&&', ' and ')
    env = {k: Fraction(str(v)) for k, v in valeurs.items() if re.fullmatch(r'-?\d+(\.\d+)?', str(v))}
    e = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'Fraction("\1")', e)
    return eval(e, {'Fraction': Fraction, 'abs': abs, 'min': min, 'max': max, 'round': round, 'floor': math.floor, 'gcd': lambda a, b: math.gcd(int(a), int(b)),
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


def _message(texte):
    """Le message tel que le juge le réécrit : `u_{ 4 }` → `u_4`, `u_{ 12 }` → `u_{12}`, `$(-3)$` → `\\left( -3 \\right)`."""
    texte = re.sub(r'_\{ (\d+) \}', lambda m: '_' + m[1] if len(m[1]) == 1 else '_{' + m[1] + '}', texte)
    texte = re.sub(r'\$\((-\d+)\)\$', r'$\\left( \1 \\right)$', texte)
    return re.sub(r'\$([^$]+)\$', lambda m: '$' + _espacer(m[1]) + '$', texte)


def _espacer(formule):
    """Les espaces que le juge met dans une formule : `2k+3` → `2 k + 3`, `k(k+1)` → `k \\left( k + 1 \\right)`."""
    if '\\times' in formule or '\\sqrt' in formule or '\\overrightarrow' in formule:
        return formule
    if '\\left' not in formule:
        formule = re.sub(r'(?<=[\da-zP}])\((?=[^)]*\))', r' \\left( ', formule)
        formule = re.sub(r'(?<!\\left)\(', r'\\left( ', formule)
        formule = re.sub(r'\)', r' \\right)', formule).replace('f \\left', 'f\\left')
    formule = re.sub(r'(?<=\d)(?=[a-z])', ' ', formule)
    return re.sub(r'(?<=[\da-z)}])([+=-])(?=[\da-z\\{(-])', r' \1 ', formule)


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
                    fausse = rendre(e['answer'], jeu)
                    fausses[i] = f'{justes[i]};{fausse}' if 'plusieurs: oui' in v['statement'] else fausse
                    specs.append(spec(e['label'], vi, fausses, 'incorrect', jeu, _message(rendre(e['message'], jeu))))
    return specs + list(en_plus)


def groupe(chemin, noeud_defaut, grades=('1_SPE',)):
    """Rend la fonction `modele` d'un groupe : elle écrit le fichier et ses specs.

    Une formule en n à trouver : la remarque « symbole de multiplication » (½ point) est coupée.
    """
    ecrire = dossier(chemin, noeud_defaut, grades)

    def sans_specs(nom):
        chemin_fichier = os.path.join(chemin, nom + '.json')
        m = json.load(open(chemin_fichier, encoding='utf-8'))
        del m['testSpecs']
        with open(chemin_fichier, 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')

    def modele(nom, titre, description, point, variations, valeurs, en_plus=(), options=None, **autres):
        if any(b.get('requiredForm') == {'pattern': 'u'} for v in variations for b in v['blanks']):
            options = {'constraints': {'products': 'off'}, **(options or {})}
        specs = tester(variations, valeurs, en_plus)
        for v in variations:
            if not v['blanks']:
                del v['blanks']
        ecrire(nom, titre, description, point, variations, specs, options=options, **autres)
        if not specs:  # programme Python : jugé dans le navigateur, aucune spec possible
            sans_specs(nom)

    return modele
