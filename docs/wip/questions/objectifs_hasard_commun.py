"""Briques communes aux scripts `objectifs-hasard-<groupe>.py` (objectifs de « Quantifier le hasard », 1re spé).

`dossier(chemin)` rend la fonction `ecrire` du groupe. Relancé, un script garde l'`id` déjà écrit en tête d'un
fichier. `specs_de` tire d'une variation une spec juste et une spec par erreur prévue : les réponses `{{eval:…}}`
sont calculées ici, en fractions exactes, sans passer par le moteur du site.

- Pas de `cleanCoefficients` : il abîme `P_A(B)` et `\\sigma(X)`.
- Messages d'erreur en mots, sans formule : le site réécrit les formules d'un message, la spec serait rouge.
"""
import ast
import json
import operator
import os
import re
from fractions import Fraction

FORME = 'Réponds par une fraction irréductible ou par un nombre décimal exact.'
OPERATIONS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

FONCTIONS = {'abs': abs, 'mod': operator.mod}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def err(answer, label, message):
    return {'answer': str(answer), 'label': label, 'message': message}


def case(attendu, erreurs=None, **reglages):
    c = {'expectedAnswer': str(attendu), **reglages}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, variables, cases, etapes, hint, conditions=None):
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': cases, 'correction': {'steps': etapes}, 'hint': hint}


def programme(enonce, fonction, depart, solution, essais, etapes, hint, variables=(), exiger='boucle'):
    """Variation où l'élève écrit une fonction Python (bloc `python-a-ecrire`, sans `blanks`)."""
    def retrait(code):
        return ''.join('  %s\n' % ligne if ligne else '\n' for ligne in code.strip('\n').split('\n'))
    bloc = ('```python-a-ecrire\nfonction: %s\ndepart: |\n%ssolution: |\n%sessais: %s\nexiger: %s\ntolérance: 1e-9\n```'
            % (fonction, retrait(depart), retrait(solution), ' ; '.join(essais), exiger))
    return {'statement': enonce + '\n\n' + bloc, 'variables': list(variables), 'conditions': [],
            'correction': {'steps': etapes}, 'hint': hint}


def valeur(expression, valeurs):
    """Valeur exacte (Fraction) d'une expression + − × ÷ ^ abs mod sur les variables tirées."""
    def calcul(n):
        if isinstance(n, ast.Expression):
            return calcul(n.body)
        if isinstance(n, ast.Constant):
            return Fraction(n.value)
        if isinstance(n, ast.Name):
            return Fraction(valeurs[n.id])
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -calcul(n.operand)
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, ast.Pow):
                return calcul(n.left) ** int(calcul(n.right))
            return OPERATIONS[type(n.op)](calcul(n.left), calcul(n.right))
        if isinstance(n, ast.Call) and n.func.id in FONCTIONS:
            return FONCTIONS[n.func.id](*[calcul(a) for a in n.args])
        raise ValueError(ast.dump(n))
    return calcul(ast.parse(expression.replace('^', '**'), mode='eval'))


def latex(f):
    if f.denominator == 1:
        return str(f.numerator)
    return '%s\\frac{%d}{%d}' % ('-' if f < 0 else '', abs(f.numerator), f.denominator)


def decimal(f):
    """Écriture décimale exacte (virgule), ou None si le nombre n'est pas décimal."""
    d = f.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    if d != 1:
        return None
    n = 0
    while (f * 10 ** n).denominator != 1:
        n += 1
    entier = str(abs((f * 10 ** n).numerator)).rjust(n + 1, '0')
    texte = entier[:-n] + '{,}' + entier[-n:] if n else entier
    return ('-' if f < 0 else '') + texte


def resolu(modele, valeurs):
    texte = re.sub(r'\{\{eval:([^};]+)\}\}', lambda m: latex(valeur(m.group(1), valeurs)), modele)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(valeurs[m.group(1)]), texte)


def spec(desc, vi, reponses, statut, valeurs, message=None):
    attendu = {'status': statut}
    if statut == 'bad_form':
        attendu['constraintViolations'] = ['form']
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': {k: str(v) for k, v in valeurs.items()},
            'answers': reponses if isinstance(reponses, list) else [reponses], 'expected': attendu}


def specs_de(v, vi, valeurs):
    """La réponse juste (et en décimal s'il est exact), puis chaque erreur prévue, case par case."""
    if 'blanks' not in v:  # programme Python : jugé dans le navigateur, aucune spec
        return []
    justes = [resolu(b['expectedAnswer'], valeurs) for b in v['blanks']]
    specs = [spec('réponse juste', vi, justes, 'correct', valeurs)]
    for i, b in enumerate(v['blanks']):
        m = re.fullmatch(r'\{\{eval:([^};]+)\}\}', b['expectedAnswer'])
        d = decimal(valeur(m.group(1), valeurs)) if m else None
        if d and d != justes[i]:
            specs.append(spec('en écriture décimale', vi, justes[:i] + [d] + justes[i + 1:], 'correct', valeurs))
        vues = {justes[i]}
        for e in b.get('expectedErrors', []):
            r = resolu(e['answer'], valeurs)
            if r == justes[i]:  # ce tirage-là rend l'erreur juste : le site l'ignore aussi
                continue
            assert r not in vues, ('deux réponses de même valeur', e['label'], r)
            vues.add(r)
            specs.append(spec(e['label'], vi, justes[:i] + [r] + justes[i + 1:], 'incorrect', valeurs, e['message']))
    return specs


def dossier(chemin_dossier):
    os.makedirs(chemin_dossier, exist_ok=True)

    def ecrire(nom, titre, description, noeud, point, variations, tirages, consigne=None, level=1, delay=60,
               grades=('1_SPE',), specs=(), options=None):
        """`tirages` : un dictionnaire de valeurs par variation ; `specs` : celles qu'on ajoute à la main."""
        assert len(tirages) == len(variations), nom
        chemin = os.path.join(chemin_dossier, nom + '.json')
        m = {}
        if os.path.exists(chemin):
            ancien = json.load(open(chemin, encoding='utf-8'))
            if 'id' in ancien:
                m['id'] = ancien['id']
        m.update({'rangement': {'noeud': noeud, 'point': point}, 'title': titre, 'description': description,
                  'grades': list(grades), 'level': level, 'delay': delay, 'status': 'draft',
                  'options': options or {'constraints': {'spaces': 'off'}}, 'shared': {}})
        if any('{{eval:' in str(b['expectedAnswer']) for v in variations for b in v.get('blanks', [])):
            m['shared'] = {'blankDefaults': {'acceptDecimal': True}}
        if consigne:
            m['exerciseInstruction'] = consigne
        toutes = [s for i, (v, t) in enumerate(zip(variations, tirages)) for s in specs_de(v, i, t)]
        m.update({'variations': variations, 'testSpecs': toutes + list(specs)})
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')

    return ecrire
