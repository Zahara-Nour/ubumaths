"""Ajoute les erreurs prévues (et leurs specs) aux 4 modèles publiés de 5e repris dans les séries du chapitre
« Ajouter des parts différentes : les fractions », qui n'en avaient pas. Chantier series-5e-fractions, section
« Lot des modèles : phase 0 », groupe E du journal ; validée par David le 2026-12-19.

Source : l'instantané de prod `scripts/questions/5e-series-fractions-publies/` (export du 2026-12-19) ;
sortie : `scripts/questions/5e-series-fractions-erreurs/`, lot `fractions-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases (qui n'en avaient pas) et les `testSpecs` (une spec `incorrect`
par erreur prévue, avec son message, sous les variables de la première spec de la variation).

Une erreur prévue est reconnue par sa VALEUR (expected-errors.ts) : sur TOUS les tirages (plages de
`shared.variables`, `!cd(x)` = premier avec x, conditions du modèle), aucune erreur ne vaut la bonne réponse,
ni une autre erreur de sa case ; sinon une garde `{{if}}` la remplace par une autre vraie erreur.

Usage : python3 docs/wip/questions/series-5e-fractions-erreurs.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-fractions-publies'
SORTIE = 'scripts/questions/5e-series-fractions-erreurs'


def F(num, den):
    return r'\frac{{{eval:' + num + r'}}}{{{eval:' + den + r'}}}'


def E(answer, message, label):
    return {'label': label, 'answer': answer, 'message': message}


M_TOUT = (r"Tu as additionné les numérateurs entre eux et les dénominateurs entre eux : écris d'abord les deux"
          r" fractions avec le même dénominateur.")
M_TOUT_MOINS = (r"Tu as soustrait les numérateurs entre eux et les dénominateurs entre eux : écris d'abord les"
                r" deux fractions avec le même dénominateur.")
M_NUM = (r"Tu as changé le dénominateur d'une fraction sans changer son numérateur : on les multiplie tous les"
         r" deux par le même nombre.")
M_MAUVAISE = (r"Tu as multiplié le numérateur de la mauvaise fraction : c'est celle dont le dénominateur change"
              r" dont on multiplie aussi le numérateur.")
M_DEN_GARDE = (r"Tu as multiplié le numérateur de $\frac{{{a}}}{{{c}}}$ par ${{d}}$, mais gardé son dénominateur :"
               r" on multiplie les deux par le même nombre.")
M_ENTIER_NUM = (r"Tu as ajouté l'entier au numérateur seulement : écris d'abord l'entier comme une fraction de même"
                r" dénominateur.")
M_ENTIER_UN = (r"Tu as écrit l'entier sur $1$, puis additionné numérateurs et dénominateurs : écris d'abord"
               r" l'entier comme une fraction de même dénominateur.")
M_ENTIER_FOIS = r"Tu as multiplié l'entier par la fraction : ici on les additionne."
M_ENTIER_DEN = (r"Tu as ajouté l'entier au numérateur et au dénominateur : écris d'abord l'entier comme une"
                r" fraction de même dénominateur.")
M_SIMPL_TOUT = (r"Tu as simplifié la seconde fraction, puis additionné les dénominateurs : on garde le"
                r" dénominateur commun.")
M_NUM_SEUL = (r"Tu as simplifié le numérateur de la seconde fraction sans simplifier son dénominateur : on"
              r" divise les deux par le même nombre.")

# Collision de bc/a (176e619d) avec la bonne réponse ou avec (b + c)/a : (b + c)/(a + c) à la place.
COLL_176 = '(b*c-b-a*c)*(b*c-b-c)==0'
# Collision de (a + b)/(cd) (79a9aaa1) avec (a + bd)/(c + cd) : (a + b)/(c + cd) à la place.
COLL_79 = '(a+b*d)*c*d==(a+b)*(c+c*d)'
ERREURS = {
    '71ee6212': [[E(F('a+b', 'c+c*d'), M_TOUT, 'tout additionné'), E(F('a+b', 'c*d'), M_NUM, 'numérateur inchangé'),
                  E('{{if:a==b|' + F('a*d+b', 'c') + '|' + F('a+b*d', 'c*d') + '}}',
                    '{{if:a==b|' + M_DEN_GARDE + '|' + M_MAUVAISE + '}}', 'mauvaise fraction multipliée (ou dénominateur gardé)')]] * 2,
    'e100ea6c': [[E(F('a-b', 'c*d-c'), M_TOUT_MOINS, 'tout soustrait'),
                  E('{{if:a==b|' + F('a-b*d', 'c*d') + '|' + F('a-b', 'c*d') + '}}',
                    '{{if:a==b|' + M_MAUVAISE + '|' + M_NUM + '}}', 'numérateur inchangé (ou mauvaise fraction)'),
                  E(F('a*d-b', 'c'), M_DEN_GARDE, 'dénominateur gardé')]],
    '176e619d': [[E(F('b+c', 'a'), M_ENTIER_NUM, 'entier ajouté au numérateur'),
                  E(F('b+c', 'a+1'), M_ENTIER_UN, 'entier sur 1, tout additionné'),
                  E('{{if:' + COLL_176 + '|' + F('b+c', 'a+c') + '|' + F('b*c', 'a') + '}}',
                    '{{if:' + COLL_176 + '|' + M_ENTIER_DEN + '|' + M_ENTIER_FOIS + '}}', 'produit (ou tout ajouté)')]] * 2,
    '79a9aaa1': [[E(F('a+b*d', 'c+c*d'), M_TOUT, 'tout additionné'), E(F('a+b*d', 'c*d'), M_NUM, 'numérateur inchangé'),
                  E('{{if:' + COLL_79 + '|' + F('a+b', 'c+c*d') + '|' + F('a+b', 'c*d') + '}}',
                    '{{if:' + COLL_79 + '|' + M_SIMPL_TOUT + '|' + M_NUM_SEUL + '}}',
                    'numérateur seul simplifié (ou dénominateurs additionnés)')]] * 2,
}


# ---------------------------------------------------------------------------------------------
# Évaluation (syntaxe des modèles)
# ---------------------------------------------------------------------------------------------

def _gcd(a, b):
    return math.gcd(int(a), int(b))


G = {'gcd': _gcd, 'mod': lambda a, b: a % b, 'abs': abs, '__builtins__': {}}


def code(texte):
    s = re.sub(r'\{\{eval:([^{}]*?)\}\}', r'(\1)', texte)
    s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s)
    s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
    s = re.sub(r'(?<![<>!=])=(?!=)', '==', s).replace('&&', ' and ')
    return s


def si(texte, env):
    """Résout un {{if:cond|oui|non}} qui occupe tout le texte (seule forme employée ici)."""
    if not texte.startswith('{{if:'):
        return texte
    assert texte.endswith('}}'), texte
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


def ecrit(texte, env):
    """Ce que l'élève tape : la fraction écrite avec les nombres du tirage."""
    t = si(texte, env)
    t = re.sub(r'\{\{eval:([^{}]*)\}\}', lambda m: str(int(eval(code(m.group(1)), G, env))), t)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(int(env[m.group(1)])), t)


def tirages(shared, conditions):
    noms, plages = [], []
    for v in shared['variables']:
        expr = v['expression']
        base, _, excl = expr.partition('!')
        lo, hi = map(int, base.split('..'))
        noms.append(v['name'])
        plages.append((lo, hi, re.findall(r'cd\((\w)\)', excl)))

    def suite(k, env):
        if k == len(noms):
            if all(eval(code(c), G, env) for c in conditions):
                yield dict(env)
            return
        lo, hi, premiers = plages[k]
        for x in range(lo, hi + 1):
            if all(math.gcd(x, int(env[p])) == 1 for p in premiers):
                env[noms[k]] = Fr(x)
                yield from suite(k + 1, env)
        env.pop(noms[k], None)
    yield from suite(0, {})


def main():
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for id8, par_variation in ERREURS.items():
        m = json.load(open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8'))
        sortie = copy.deepcopy(m)
        assert len(par_variation) == len(m['variations']), id8
        for vi, (v, errs) in enumerate(zip(sortie['variations'], par_variation)):
            b = v['blanks'][0]
            assert 'expectedErrors' not in b, (id8, vi)
            b['expectedErrors'] = copy.deepcopy(errs)
            conds = (m['shared'].get('conditions') or []) + (v.get('conditions') or [])
            n = 0
            for env in tirages(m['shared'], conds):
                juste = valeur(b['expectedAnswer'], env)
                vals = [valeur(e['answer'], env) for e in errs]
                assert all(x != juste for x in vals), (id8, vi, env, juste, vals)
                assert len(set(vals)) == len(vals), (id8, vi, env, vals)
                n += 1
            assert n > 0
            total += n
            base = next(s['variables'] for s in m['testSpecs'] if s['variationIndex'] == vi)
            env = {k: Fr(int(x)) for k, x in base.items()}
            for e in errs:
                sortie['testSpecs'].append({
                    'description': 'Erreur prévue : ' + e['label'], 'variationIndex': vi, 'variables': base,
                    'answers': [ecrit(e['answer'], env)],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': ecrit(e['message'], env)}})
            print(f'  {id8} v{vi} : {n} tirages vérifiés')
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(sortie, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print('tirages vérifiés :', total)


if __name__ == '__main__':
    main()
