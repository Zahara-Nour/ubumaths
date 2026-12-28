"""Briques communes aux scripts `objectifs-denombrement-<groupe>.py` (objectifs du dénombrement, Tle spé).

`M(…)` rend une variation et ses specs : la juste, dont la réponse est donnée à la main, puis une par erreur prévue, dont la
réponse fausse est calculée ici (`valeur`), sans le moteur du site. Les réponses justes sont aussi recomptées par énumération
dans `objectifs-denombrement-controle.py`.

- Variables et valeurs s'écrivent en une chaîne : 'n=5..9 k=3|4'.
- Messages d'erreur en mots, sans formule : le site réécrit les formules d'un message, la spec serait rouge.
- Une puissance non calculée est refusée (`bad_form`) : une question dont la réponse en contient une dit ENTIER.
"""
import json
import math
import os
import re
from fractions import Fraction

PRINCIPES = 'Dénombrement > Principes de dénombrement > '
ARR = 'Dénombrement > Arrangements et permutations > '
COMB = 'Dénombrement > Combinaisons > '
PROBLEMES = 'Dénombrement > Problèmes de dénombrement'
CARTESIEN = 'Ensembles > Cardinal et produit cartésien > produit cartésien'
ENTIER = ' (écris le résultat calculé)'  # jamais « sans puissance » : ce serait souffler la méthode
FONCTIONS = {'binom': math.comb, 'factorial': math.factorial, 'floor': math.floor, 'min': min, 'max': max, 'abs': abs,
             'mod': lambda a, b: a % b}


def paires(texte):
    return [p.split('=', 1) for p in texte.split()]


def valeur(gabarit, vals):
    """Résout {{eval:…}} et {{x}} avec des fractions exactes."""
    def calcul(m):
        contenu = m.group(1)
        if not contenu.startswith('eval:'):
            return str(vals[contenu])
        expression = re.sub(r'\b(\d+)\b', r'F(\1)', contenu[5:].replace('^', '**'))
        noms = {k: Fraction(v) for k, v in vals.items() if re.fullmatch(r'-?\d+', v)}
        ent = {nom: (lambda f: lambda *a: Fraction(f(*[int(x) if x.denominator == 1 else x for x in a])))(f)
               for nom, f in FONCTIONS.items()}
        r = Fraction(eval(expression, {'F': Fraction, '__builtins__': {}, **ent}, noms))
        return str(r.numerator) if r.denominator == 1 else '\\frac{%d}{%d}' % (r.numerator, r.denominator)
    return re.sub(r'\{\{([^{}]+)\}\}', calcul, gabarit)


def E(reponse, label, message):
    return {'answer': str(reponse), 'label': label, 'message': message}


def case(attendu, *erreurs, **reglages):
    c = {'expectedAnswer': str(attendu), **reglages}
    if erreurs:
        c['expectedErrors'] = list(erreurs)
    return c


def choix(*options, plusieurs=False):
    return '```choix\n' + ('plusieurs: oui\n' if plusieurs else '') + ''.join('- %s\n' % o for o in options) + '```'


def M(enonce, variables, cases, etapes, indice, vals, justes, conditions=(), autres=(), multiple=False):
    """`autres` : (description, réponses, statut) ; `multiple` : case à plusieurs choix, l'erreur s'ajoute aux bons choix."""
    vals = dict(paires(vals))
    v = {'statement': enonce, 'variables': [{'name': n, 'expression': x} for n, x in paires(variables)],
         'conditions': list(conditions), 'blanks': cases, 'correction': {'steps': etapes}, 'hint': indice}
    specs = [('juste', justes, 'correct', None)]
    for i, c in enumerate(cases):
        for e in c.get('expectedErrors', []):
            r = valeur(e['answer'], vals)
            if multiple:
                r = justes[i] + ';' + r
            assert r != justes[i], (enonce[:70], e['label'], r)
            specs.append((e['label'] + (' (case %d)' % (i + 1) if len(cases) > 1 else ''), justes[:i] + [r] + justes[i + 1:],
                          'incorrect', valeur(e['message'], vals)))
    specs += [(d, r, s, None) for d, r, s in autres]
    return v, [(d, vals, r, s, m) for d, r, s, m in specs]


def groupe(chemin):
    os.makedirs(chemin, exist_ok=True)

    def modele(nom, titre, description, noeud, point, morceaux, level=1, delay=60, consigne=None, comb=False):
        fichier = os.path.join(chemin, nom + '.json')
        m = {}
        if os.path.exists(fichier):
            ancien = json.load(open(fichier, encoding='utf-8'))
            if 'id' in ancien:
                m['id'] = ancien['id']
        m.update({'rangement': {'noeud': noeud, 'point': point}, 'title': titre, 'description': description, 'grades': ['T_SPE'],
                  'level': level, 'delay': delay, 'status': 'draft', 'options': {'constraints': {'spaces': 'off'}},
                  'shared': {'blankDefaults': {'acceptCombinatorialNotation': True}} if comb else {}})
        if consigne:
            m['exerciseInstruction'] = consigne
        specs = []
        for i, (_, ss) in enumerate(morceaux):
            for d, vals, r, s, msg in ss:
                attendu = {'status': s}
                if s == 'bad_form':
                    attendu['constraintViolations'] = ['form']
                if msg:
                    attendu['expectedErrorMessage'] = msg
                specs.append({'description': d, 'variationIndex': i, 'variables': vals, 'answers': r, 'expected': attendu})
        m.update({'variations': [v for v, _ in morceaux], 'testSpecs': specs})
        with open(fichier, 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')

    return modele
