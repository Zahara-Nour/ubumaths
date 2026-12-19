"""Ajoute les erreurs prévues (et leurs specs) aux 3 modèles publiés de 5e repris dans les séries du chapitre
« Raisonner sur des parts : proportionnalité et pourcentages », qui n'en avaient pas. Chantier
series-5e-proportionnalite, section « Lot des modèles : phase 0 », groupe F du journal ; validée par David le
2026-12-19.

Source : l'instantané de prod `scripts/questions/5e-series-proportionnalite-publies/` (export du 2026-12-19) ;
sortie : `scripts/questions/5e-series-proportionnalite-erreurs/`, lot `proportionnalite-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases (qui n'en avaient pas) et les `testSpecs` (une spec `incorrect`
par erreur prévue, avec son message, sous les variables de la première spec de la variation).

Une erreur prévue est reconnue par sa VALEUR : sur TOUS les tirages (plages des variables de la variation,
`!m(x)` = pas multiple de x, `!d(x)` = pas diviseur de x, conditions), aucune erreur ne vaut la bonne réponse,
ni une autre erreur de sa case ; sinon une garde `{{if}}` la remplace par une autre vraie erreur.

Usage : python3 docs/wip/questions/series-5e-proportionnalite-erreurs.py
"""
import copy
import json
import math
import os
import re
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-proportionnalite-publies'
SORTIE = 'scripts/questions/5e-series-proportionnalite-erreurs'


def E(answer, message, label):
    return {'label': label, 'answer': answer, 'message': message}


M_DIX = r"Tu as divisé par $10$ : $1~\%$, c'est $1$ sur $100$, on divise par $100$."
M_MILLE = r"Tu as divisé par $1\,000$ : $1~\%$, c'est $1$ sur $100$, on divise par $100$."
M_MOINS_UN = r"Tu as enlevé $1$ : $1~\%$ n'est pas $1$ unité, c'est $1$ sur $100$."
M_P_FOIS_Q = r"Tu as multiplié par la quantité entière : ${{p}}~\%$, c'est ${{p}}$ fois $1~\%$ de la quantité."
M_P_PLUS = r"Tu as ajouté au lieu de multiplier : ${{p}}~\%$, c'est ${{p}}$ fois $1~\%$."
M_DIX_P = r"Tu as divisé par $10$ : ${{p}}~\%$, c'est ${{p}}$ sur $100$, on divise par $100$."
M_Q_MOINS_P = r"Tu as enlevé le pourcentage à la quantité : ${{p}}~\%$ n'est pas ${{p}}$ unités, c'est ${{p}}$ fois $1~\%$."
M_VOIX = r"Tu as recopié le nombre : le pourcentage, c'est la part sur $100$."
M_SANS_100 = r"Tu as calculé la proportion, mais il faut l'écrire sur $100$ : multiplie par $100$."
M_RESTE = r"Tu as calculé ce qui reste : on demande la part de ceux dont parle la question."
M_INVERSE = (r"Tu as divisé dans le mauvais sens : le coefficient multiplie les nombres de la première ligne pour"
             r" donner ceux de la deuxième.")
M_DIFF = (r"Tu as calculé une différence : dans un tableau de proportionnalité, on passe d'une ligne à l'autre en"
          r" multipliant.")
M_RECOPIE = r"Tu as recopié un nombre du tableau : le coefficient est le quotient de deux nombres l'un sous l'autre."
M_COLONNES = (r"Tu as divisé deux nombres de la même ligne : le coefficient fait passer d'une **ligne** à l'autre,"
              r" dans une même colonne.")

POUR_UN = [E('{{eval:q/10;d}}', M_DIX, 'divisé par 10'), E('{{eval:q/1000;d}}', M_MILLE, 'divisé par 1 000'),
           E('{{eval:q-1}}', M_MOINS_UN, 'moins 1')]
ERREURS = {
    '950cfa36': [[POUR_UN], [POUR_UN],
                 [[E('{{eval:q/10}}', M_DIX, 'divisé par 10'), E('{{eval:q/1000;d}}', M_MILLE, 'divisé par 1 000'),
                   E('{{eval:q-1}}', M_MOINS_UN, 'moins 1')],
                  [E('{{eval:p*q}}', M_P_FOIS_Q, 'p fois la quantité'), E('{{if:p*c==p+c|{{eval:p*q/10}}|{{eval:p+q/100}}}}', '{{if:p*c==p+c|' + M_DIX_P + '|' + M_P_PLUS + '}}',
                     'p plus 1 % (ou divisé par 10)'),
                   E('{{eval:q-p}}', M_Q_MOINS_P, 'quantité moins p')]]],
    'ade95ae4': [[[E('{{n}}', M_VOIX, 'nombre recopié'), E('{{eval:n/t;d}}', M_SANS_100, 'sans × 100'),
                   E('{{eval:t-n}}', M_RESTE, 'le reste')]]] * 3,
    '8a3191ce': [[[E(r'\frac{1}{{{c}}}', M_INVERSE, 'coefficient inversé'),
                   E('{{eval:a*c}}', M_RECOPIE, 'nombre recopié'),
                   E(r'{{if:a*c-a==c|\frac{{{b}}}{{{a}}}|{{eval:a*c-a}}}}',
                     '{{if:a*c-a==c|' + M_COLONNES + '|' + M_DIFF + '}}', 'différence (ou quotient de deux colonnes)')]]],
}


# ---------------------------------------------------------------------------------------------
# Évaluation (syntaxe des modèles)
# ---------------------------------------------------------------------------------------------

G = {'gcd': lambda a, b: math.gcd(int(a), int(b)), '__builtins__': {}}


def code(texte):
    s = re.sub(r'\{\{eval:([^{}]*?)(;d)?\}\}', r'(\1)', texte)
    s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s)
    s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    return s.replace('&&', ' and ')


def si(texte, env):
    """Résout un {{if:cond|oui|non}} qui occupe tout le texte (seule forme employée ici)."""
    if not texte.startswith('{{if:'):
        return texte
    corps = texte[5:-2]
    parts, prof, k0, k = [], 0, 0, 0
    while k < len(corps):
        if corps.startswith('{{', k):
            prof += 1
            k += 2
            continue
        if corps.startswith('}}', k):
            prof -= 1
            k += 2
            continue
        if corps[k] == '|' and prof == 0:
            parts.append(corps[k0:k])
            k0 = k + 1
        k += 1
    parts.append(corps[k0:])
    cond, oui, non = parts
    return oui if eval(code(cond), G, env) else non


def valeur(texte, env):
    return Fr(eval(code(si(texte, env)), G, env))


def nombre(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = f'{float(x):.6f}'.rstrip('0')
    assert Fr(s) == x, x
    return s.replace('.', ',')


def ecrit(texte, env):
    """Ce que l'élève tape (ou le message affiché), avec les nombres du tirage."""
    t = si(texte, env)
    t = re.sub(r'\{\{eval:([^{}]*?)(?:;d)?\}\}', lambda m: nombre(eval(code(m.group(1)), G, env)), t)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: nombre(env[m.group(1)]), t)


def plage(expr, env):
    if expr.startswith('eval:'):
        return [Fr(eval(code(expr[5:]), G, env))]
    base, _, excl = expr.partition('!')
    if '|' in base:
        xs = [int(x) for x in base.split('|')]
    else:
        lo, hi = map(int, base.split('..'))
        xs = range(lo, hi + 1)
    out = []
    for x in xs:
        ok = True
        for kind, var in re.findall(r'([md])\((\w)\)', excl):
            y = int(env[var])
            if kind == 'm' and x % y == 0:
                ok = False
            if kind == 'd' and y % x == 0:
                ok = False
        if ok:
            out.append(Fr(x))
    return out


def tirages(variation):
    variables = [(d['name'], d['expression']) for d in variation.get('variables', [])]
    conditions = variation.get('conditions') or []

    def suite(k, env):
        if k == len(variables):
            if all(eval(code(c), G, env) for c in conditions):
                yield dict(env)
            return
        nom, expr = variables[k]
        for x in plage(expr, env):
            env[nom] = x
            yield from suite(k + 1, env)
        env.pop(nom, None)
    yield from suite(0, {})


def main():
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for id8, par_variation in ERREURS.items():
        m = json.load(open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8'))
        sortie = copy.deepcopy(m)
        assert len(par_variation) == len(sortie['variations']), id8
        for vi, (v, par_case) in enumerate(zip(sortie['variations'], par_variation)):
            assert len(par_case) == len(v['blanks']), (id8, vi)
            for b, errs in zip(v['blanks'], par_case):
                assert 'expectedErrors' not in b, (id8, vi)
                b['expectedErrors'] = copy.deepcopy(errs)
            n = 0
            for env in tirages(v):
                for b, errs in zip(v['blanks'], par_case):
                    juste = valeur(b['expectedAnswer'], env)
                    vals = [valeur(e['answer'], env) for e in errs]
                    assert all(x != juste for x in vals), (id8, vi, env, juste, vals)
                    assert len(set(vals)) == len(vals), (id8, vi, env, vals)
                    assert all(x > 0 for x in vals), (id8, vi, env, vals)
                n += 1
            assert n > 0
            total += n
            base = next(s['variables'] for s in m['testSpecs'] if s['variationIndex'] == vi)
            env = {k: Fr(int(x)) for k, x in base.items()}
            justes = [ecrit(b['expectedAnswer'], env) for b in v['blanks']]
            for k, (b, errs) in enumerate(zip(v['blanks'], par_case)):
                for e in errs:
                    reps = list(justes)
                    reps[k] = ecrit(e['answer'], env)
                    s = {'description': 'Erreur prévue : ' + e['label'], 'variationIndex': vi, 'variables': base,
                         'answers': reps, 'expected': {'status': 'incorrect'}}
                    if len(v['blanks']) == 1:
                        s['expected']['expectedErrorMessage'] = ecrit(e['message'], env)
                    sortie['testSpecs'].append(s)
            print(f'  {id8} v{vi} : {n} tirages vérifiés')
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(sortie, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print('tirages vérifiés :', total)


if __name__ == '__main__':
    main()
