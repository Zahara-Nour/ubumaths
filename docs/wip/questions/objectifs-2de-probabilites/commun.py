"""Briques communes aux scripts g1.py à g5.py (objectifs des probabilités, 2de).

Paquets : docs/wip/objectifs-2de-probabilites-progress.md. S'appuie sur `objectifs_hasard_commun` (1re spé), avec en
plus : variables `eval:` déduites du tirage, conditions vérifiées, format `;d`, guillemets jamais séparés de leur mot.
"""
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_hasard_commun as base  # noqa: E402
from objectifs_hasard_commun import FORME, case, decimal, err, latex, valeur, var  # noqa: E402,F401

base.FONCTIONS.update(floor=lambda x: Fraction(math.floor(x)), min=min, max=max, round=lambda x: Fraction(math.floor(x + Fraction(1, 2))), gcd=lambda a, b: Fraction(math.gcd(int(a), int(b))))
DECIMAL = 'Réponds par un nombre décimal.'


def _resolu(modele, valeurs):
    def un(m):
        f = valeur(m[1], valeurs)
        return (decimal(f) if m[2] else None) or latex(f)
    def proche(m):  # `;a1` : arrondi à une décimale, écrit en décimal
        p = 10 ** int(m[2])
        return decimal(Fraction(math.floor(valeur(m[1], valeurs) * p + Fraction(1, 2)), p)).replace('{,}', '.')
    modele = re.sub(r'\{\{eval:([^};]+);a(\d)\}\}', proche, modele)
    texte = re.sub(r'\{\{eval:([^};]+)(;d)?\}\}', un, modele)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(valeurs[m[1]]), texte)


base.resolu = _resolu


def lier(t):
    return t.replace('« ', '«\u00a0').replace(' »', '\u00a0»')


def variation(enonce, variables, cases, etapes, hint, conditions=()):
    v = base.variation(lier(enonce), variables, cases, [lier(e) for e in etapes], lier(hint), list(conditions))
    for c in cases:
        for e in c.get('expectedErrors', []):
            e['message'] = lier(e['message'])
    return v


def choix(options, melanger=False):
    return '```choix\n' + ('' if melanger else 'melanger: non\n') + ''.join('- %s\n' % o for o in options) + '```'


def qcm(enonce, options, juste, erreurs, etapes, hint, variables=(), conditions=(), melanger=False):
    """`erreurs` : {indice: message}. Une bonne option, `juste`."""
    assert set(erreurs) == set(range(len(options))) - {juste}, enonce
    return variation(enonce + '\n\n' + choix([lier(o) for o in options], melanger), list(variables),
                     [case(juste, [err(i, 'Choix %d' % (i + 1), m) for i, m in sorted(erreurs.items())])], etapes, hint, conditions)


def distinctes(*expressions):
    """Conditions : une erreur prévue ne tombe ni sur la réponse ni sur une autre erreur."""
    return ['(%s) - (%s) != 0' % (a, b) for i, a in enumerate(expressions) for b in expressions[i + 1:]]


def tableau(entetes, lignes):
    """Tableau en colonne : en largeur, il est coupé à droite sur téléphone."""
    return '\n'.join('| ' + ' | '.join(x) + ' |' for x in [entetes, ['---'] * len(entetes)] + lignes)


def _vraie(condition, valeurs):
    m = re.fullmatch(r'(.+?)\s*(<=|>=|!=|<|>|=)\s*(.+)', condition)
    a, b = valeur(m[1], valeurs), valeur(m[3], valeurs)
    return {'<': a < b, '>': a > b, '<=': a <= b, '>=': a >= b, '!=': a != b, '=': a == b}[m[2]]


def dossier(chemin):
    ecrire = base.dossier(chemin)

    def modele(nom, titre, description, noeud, point, variations, tirages, **autres):
        complets = []
        for v, t in zip(variations, tirages, strict=True):
            t = dict(t)
            for x in v['variables']:
                if x['name'] not in t:
                    assert x['expression'].startswith('eval:'), ('valeur manquante', nom, x['name'])
                    t[x['name']] = decimal(valeur(x['expression'][5:], t)).replace('{,}', '.')
            for c in v['conditions']:
                assert _vraie(c, t), ('condition fausse', nom, c, t)
            complets.append(t)
        ecrire(nom, titre, description, noeud, point, variations, complets, grades=('2',), **autres)

    return modele


def arrondi(attendu, chiffres, erreurs):
    """Case dont la réponse est arrondie à `chiffres` décimales."""
    return case(attendu, erreurs, precision={'type': 'decimal', 'digits': chiffres})


def programme(enonce, fonction, depart, solution, essais, etapes, hint, variables=(), exiger=None):
    """Variation où l'élève complète une fonction Python (jugée dans le navigateur, sans spec)."""
    v = base.programme(lier(enonce), fonction, depart, solution, essais, [lier(e) for e in etapes], lier(hint), variables, exiger or 'boucle')
    if not exiger:
        v['statement'] = v['statement'].replace('exiger: boucle\n', '')
    return v


def python(code):
    return '```python\n' + code.strip('\n') + '\n```'
