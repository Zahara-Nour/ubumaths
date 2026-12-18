"""Ajoute les erreurs prévues (et leurs specs) aux 7 modèles publiés repris dans les séries du chapitre
« Prévoir le signe : multiplier et diviser les relatifs » de 4e : 2da974f7, 995bd551, 92be516e (4e) et
32469cec, 1d41e370, 8c7942e4, b92b4b51 (5e, séries de Préparation). Chantier series-4e-relatifs, phase 0
du lot (groupe M), validée par David le 2026-12-18. 8e571049 et 78feafed, prévus d'abord, sont laissés au
chantier series-5e-priorites, qui leur ajoute déjà des erreurs (PR #4234).

Source : l'instantané de prod `scripts/questions/4e-series-relatifs-publies/` (export du 2026-12-18) ;
sortie : `scripts/questions/4e-series-relatifs-erreurs/`, lot `relatifs-erreurs-4` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases (aucune n'en avait) et les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.

Une erreur peut porter une garde : sur les tirages où elle tomberait sur la bonne réponse ou sur une autre
erreur de la case, elle reprend la première erreur de la case (« doublon inerte » : même valeur, même message),
par `{{if:garde|erreur|première}}` dans la réponse et dans le message. `verifier()` parcourt TOUS les tirages.

92be516e v0 et v1 : deux erreurs seulement (−x + x : « −2x », « 2x » ; −x + ? = 0 : « −x », « 0 ») ; une
troisième ne serait pas une erreur d'élève.

Usage : python3 docs/wip/questions/series-4e-relatifs-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr
from itertools import product

SOURCE = 'scripts/questions/4e-series-relatifs-publies'
SORTIE = 'scripts/questions/4e-series-relatifs-erreurs'

AB = [{'a': a, 'b': b} for a, b in product(range(2, 10), repeat=2)]
X_DEC = [{'X': X} for X in range(1, 1000) if X % 10 != 0]
X_B = [{'X': X, 'b': b} for X in range(1, 1000) if X % 10 != 0 for b in range(2, 21)]
ABC = [{'a': a, 'b': b, 'c': c} for a, b, c in product(range(2, 10), repeat=3)]
ABC_DIFF = [t for t in ABC if t['b'] != t['c'] and t['a'] != t['b'] and t['a'] != t['c']]

# Messages
SIGNE_P = 'Tu t\'es trompé de signe : revois la règle des signes du produit.'
SIGNE_Q = 'Tu t\'es trompé de signe : revois la règle des signes du quotient.'
SOMME_P = 'Tu as additionné les nombres au lieu de les multiplier.'
DIST_P = 'Tu as additionné les distances à zéro : il faut les multiplier.'
MULT_Q = 'Tu as multiplié au lieu de diviser.'
INV_Q = 'Tu as divisé dans le mauvais sens : c\'est le premier nombre que l\'on divise par le second.'
OPP_2X = 'Deux nombres opposés ne s\'ajoutent pas en doublant : leur somme est nulle.'
OPP_MOINS = 'Le nombre cherché est l\'opposé de celui qui est écrit : ajoute-le pour obtenir zéro.'
OPP_ZERO = 'Zéro est le résultat de la somme : le nombre cherché est celui qu\'il faut ajouter pour l\'obtenir.'
OPP_GARDE = 'Les deux nombres opposés s\'annulent : il ne reste que l\'autre terme.'
OPP_SIGNE = 'Tu t\'es trompé de signe : les deux nombres opposés s\'annulent et il reste un nombre positif.'
SIGNE_S = 'Tu t\'es trompé de signe : le résultat a le signe du nombre le plus éloigné de zéro.'
DIST_S = 'Tu as additionné les distances à zéro : les deux nombres sont de signes contraires, il faut les soustraire.'
SANS_SIGNE = 'Tu as oublié les signes moins : ce sont des nombres négatifs.'
SOUS_S = 'Les deux nombres sont négatifs : il faut additionner leurs distances à zéro.'
SIGNE_S2 = 'Tu t\'es trompé de signe : les deux nombres sont négatifs, la somme aussi.'
MOINS_MOINS = 'Soustraire un nombre négatif revient à ajouter son opposé : « − (−…) » devient « + ».'
MOINS_ADD = 'Soustraire un nombre revient à ajouter son opposé : « − » suivi d\'un nombre positif devient « + (−…) ».'
DOUBLE_SIGNE = 'Tu as mal simplifié le double signe : « + (−…) » devient « − », et « − (−…) » devient « + ».'
PREMIER = 'Tu as changé le signe du premier nombre : seul le double signe se simplifie.'
TOUS_SIGNES = 'Tu as compté tous les nombres comme négatifs.'
DERNIER = 'Tu as oublié le signe moins du dernier nombre.'
SIGNE_B = 'Tu as oublié que le nombre positif s\'ajoute : seuls les nombres entre parenthèses avec un signe moins sont négatifs.'


def err(val, msg, garde=None):
    """val : (texte de la réponse, fonction de calcul) ; garde : (texte, fonction) ou None."""
    return {'val': val, 'msg': msg, 'garde': garde}


def n(texte, fn):
    return (texte, fn)


# Pour chaque modèle : {variation: (tirages, valeur juste, [erreurs])}.
# La valeur juste n'est qu'un contrôle (les réponses attendues ne changent pas).
LOTS = {
    '2da974f7': {
        0: (AB, lambda t: -t['a'] * t['b'], [
            err(n('{{eval:a*b}}', lambda t: t['a'] * t['b']), SIGNE_P),
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), SOMME_P),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), DIST_P,
                ('a*b-a-b!=0', lambda t: t['a'] * t['b'] - t['a'] - t['b'] != 0))]),
        1: (AB, lambda t: t['a'] * t['b'], [
            err(n('{{eval:-a*b}}', lambda t: -t['a'] * t['b']), SIGNE_P),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), SOMME_P,
                ('a*b-a-b!=0', lambda t: t['a'] * t['b'] - t['a'] - t['b'] != 0)),
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), DIST_P,
                ('a*b-a-b!=0', lambda t: t['a'] * t['b'] - t['a'] - t['b'] != 0))]),
        2: (AB, lambda t: -t['a'] * t['b'], [
            err(n('{{eval:a*b}}', lambda t: t['a'] * t['b']), SIGNE_P),
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), SOMME_P),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), DIST_P,
                ('a*b-a-b!=0', lambda t: t['a'] * t['b'] - t['a'] - t['b'] != 0))]),
    },
    '995bd551': {
        0: (AB, lambda t: -t['a'], [
            err(n('{{a}}', lambda t: t['a']), SIGNE_Q),
            err(n('{{eval:-a*b*b}}', lambda t: -t['a'] * t['b'] ** 2), MULT_Q),
            err(n('{{eval:-b}}', lambda t: -t['b']), INV_Q, ('a!=b', lambda t: t['a'] != t['b']))]),
        1: (AB, lambda t: t['a'], [
            err(n('{{eval:-a}}', lambda t: -t['a']), SIGNE_Q),
            err(n('{{eval:a*b*b}}', lambda t: t['a'] * t['b'] ** 2), MULT_Q),
            err(n('{{b}}', lambda t: t['b']), INV_Q, ('a!=b', lambda t: t['a'] != t['b']))]),
        2: (AB, lambda t: -t['a'], [
            err(n('{{a}}', lambda t: t['a']), SIGNE_Q),
            err(n('{{eval:-a*b*b}}', lambda t: -t['a'] * t['b'] ** 2), MULT_Q),
            err(n('{{eval:-b}}', lambda t: -t['b']), INV_Q, ('a!=b', lambda t: t['a'] != t['b']))]),
    },
    '92be516e': {
        0: (X_DEC, lambda t: 0, [
            err(n('{{eval:-X/5}}', lambda t: Fr(-t['X'], 5)), OPP_2X),
            err(n('{{eval:X/5}}', lambda t: Fr(t['X'], 5)), OPP_2X)]),
        1: (X_DEC, lambda t: Fr(t['X'], 10), [
            err(n('{{eval:-X/10}}', lambda t: Fr(-t['X'], 10)), OPP_MOINS),
            err(n('0', lambda t: 0), OPP_ZERO)]),
        2: (X_B, lambda t: t['b'], [
            err(n('{{eval:b-X/5}}', lambda t: t['b'] - Fr(t['X'], 5)), OPP_GARDE),
            err(n('{{eval:b+X/5}}', lambda t: t['b'] + Fr(t['X'], 5)), OPP_GARDE),
            err(n('{{eval:-b}}', lambda t: -t['b']), OPP_SIGNE)]),
    },
    '32469cec': {
        0: (AB, lambda t: t['b'] - t['a'], [
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), DIST_S),
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), SANS_SIGNE),
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), SIGNE_S, ('a!=b', lambda t: t['a'] != t['b']))]),
        1: (AB, lambda t: -t['a'] - t['b'], [
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), SIGNE_S2),
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), SOUS_S),
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), SOUS_S, ('a!=b', lambda t: t['a'] != t['b']))]),
        2: (AB, lambda t: t['a'] - t['b'], [
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), DIST_S),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), SIGNE_S2.replace('les deux nombres sont négatifs, la somme aussi', 'un seul des nombres est négatif')),
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), SIGNE_S, ('a!=b', lambda t: t['a'] != t['b']))]),
    },
    '1d41e370': {
        0: (AB, lambda t: t['b'] - t['a'], [
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), MOINS_MOINS),
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), SANS_SIGNE),
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), SIGNE_S, ('a!=b', lambda t: t['a'] != t['b']))]),
        1: (AB, lambda t: t['a'] + t['b'], [
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), MOINS_MOINS),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), SIGNE_S2.replace('les deux nombres sont négatifs, la somme aussi', 'le résultat est positif')),
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), MOINS_MOINS, ('a!=b', lambda t: t['a'] != t['b']))]),
        2: (AB, lambda t: t['a'] - t['b'], [
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), MOINS_ADD),
            err(n('{{eval:-a-b}}', lambda t: -t['a'] - t['b']), MOINS_ADD),
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), SIGNE_S, ('a!=b', lambda t: t['a'] != t['b']))]),
        3: (AB, lambda t: -t['a'] - t['b'], [
            err(n('{{eval:b-a}}', lambda t: t['b'] - t['a']), MOINS_ADD),
            err(n('{{eval:a+b}}', lambda t: t['a'] + t['b']), SIGNE_S2),
            err(n('{{eval:a-b}}', lambda t: t['a'] - t['b']), MOINS_ADD, ('a!=b', lambda t: t['a'] != t['b']))]),
    },
    '8c7942e4': {
        0: (AB, lambda t: -t['a'] - t['b'], [
            err(n('-{{a}}+{{b}}', lambda t: -t['a'] + t['b']), DOUBLE_SIGNE),
            err(n('{{a}}+{{b}}', lambda t: t['a'] + t['b']), PREMIER),
            err(n('{{a}}-{{b}}', lambda t: t['a'] - t['b']), PREMIER, ('a!=b', lambda t: t['a'] != t['b']))]),
        1: (AB, lambda t: t['a'] - t['b'], [
            err(n('{{a}}+{{b}}', lambda t: t['a'] + t['b']), DOUBLE_SIGNE),
            err(n('-{{a}}-{{b}}', lambda t: -t['a'] - t['b']), PREMIER),
            err(n('-{{a}}+{{b}}', lambda t: -t['a'] + t['b']), PREMIER, ('a!=b', lambda t: t['a'] != t['b']))]),
        2: (AB, lambda t: -t['a'] + t['b'], [
            err(n('-{{a}}-{{b}}', lambda t: -t['a'] - t['b']), DOUBLE_SIGNE),
            err(n('{{a}}+{{b}}', lambda t: t['a'] + t['b']), PREMIER),
            err(n('{{a}}-{{b}}', lambda t: t['a'] - t['b']), PREMIER, ('a!=b', lambda t: t['a'] != t['b']))]),
        3: (AB, lambda t: t['a'] + t['b'], [
            err(n('{{a}}-{{b}}', lambda t: t['a'] - t['b']), DOUBLE_SIGNE),
            err(n('-{{a}}-{{b}}', lambda t: -t['a'] - t['b']), PREMIER),
            err(n('-{{a}}+{{b}}', lambda t: -t['a'] + t['b']), PREMIER, ('a!=b', lambda t: t['a'] != t['b']))]),
    },
    'b92b4b51': {
        0: (ABC, lambda t: -t['a'] + t['b'] - t['c'], [
            err(n('{{eval:a+b+c}}', lambda t: t['a'] + t['b'] + t['c']), SANS_SIGNE),
            err(n('{{eval:-a-b-c}}', lambda t: -t['a'] - t['b'] - t['c']), TOUS_SIGNES),
            err(n('{{eval:-a+b+c}}', lambda t: -t['a'] + t['b'] + t['c']), DERNIER)]),
        1: (ABC_DIFF, lambda t: t['b'] - t['c'], [
            err(n('{{eval:c-b}}', lambda t: t['c'] - t['b']), SIGNE_S),
            err(n('{{eval:b+c}}', lambda t: t['b'] + t['c']), DERNIER),
            err(n('{{eval:-b-c}}', lambda t: -t['b'] - t['c']), SIGNE_B)]),
    },
}

# Variables des specs ajoutées (toutes les gardes vraies)
SPEC_VARS = {
    '2da974f7': {'a': 3, 'b': 5}, '995bd551': {'a': 3, 'b': 5}, '32469cec': {'a': 3, 'b': 5},
    '1d41e370': {'a': 3, 'b': 5}, '8c7942e4': {'a': 3, 'b': 5},
    '92be516e': {'X': 75, 'b': 9}, 'b92b4b51': {'a': 7, 'b': 4, 'c': 2},
}


def effectif(errs, t):
    """Valeurs et messages effectifs sur un tirage (garde fausse → première erreur)."""
    out = []
    for e in errs:
        if e['garde'] and not e['garde'][1](t):
            out.append((Fr(errs[0]['val'][1](t)), errs[0]['msg']))
        else:
            out.append((Fr(e['val'][1](t)), e['msg']))
    return out


def verifier():
    n_tirages = 0
    for tid, lot in LOTS.items():
        for vi, (tirages, juste, errs) in lot.items():
            for t in tirages:
                j = Fr(juste(t))
                eff = effectif(errs, t)
                assert all(v != j for v, _ in eff), (tid, vi, t, j, eff)
                for v, m in eff:
                    assert all(m2 == m for v2, m2 in eff if v2 == v), (tid, vi, t, eff)
                n_tirages += 1
    print('tirages vérifiés :', n_tirages)


def texte(x):
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    return str(float(x)).replace('.', ',')


def expected_error(e, premiere):
    if not e['garde']:
        return {'answer': e['val'][0], 'message': e['msg'], 'label': 'Erreur prévue'}
    g = e['garde'][0]
    return {'answer': '{{if:' + g + '|' + e['val'][0] + '|' + premiere['val'][0] + '}}',
            'message': '{{if:' + g + '|' + e['msg'] + '|' + premiere['msg'] + '}}',
            'label': 'Erreur prévue'}


def reponse_spec(tid, vi, e, t):
    """Réponse tapée par l'élève : un nombre, ou l'expression pour 8c7942e4."""
    if tid == '8c7942e4':
        return e['val'][0].replace('{{a}}', str(t['a'])).replace('{{b}}', str(t['b']))
    return texte(e['val'][1](t))


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        t = SPEC_VARS[tid]
        for vi, (_tirages, _juste, errs) in lot.items():
            blank = d2['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            blank['expectedErrors'] = [expected_error(e, errs[0]) for e in errs]
            variables = {k: str(v) for k, v in t.items()}
            if tid == '92be516e':
                variables['x'] = texte(Fr(t['X'], 10)).replace(',', '.')
                if vi < 2:
                    variables.pop('b')
            if tid == 'b92b4b51' and vi == 1:
                variables = {'a': '7', 'b': '4', 'c': '2'}
            for e in errs:
                d2['testSpecs'].append({
                    'description': 'Erreur prévue : ' + e['msg'], 'variationIndex': vi,
                    'variables': variables, 'answers': [reponse_spec(tid, vi, e, t)],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e['msg']}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


main()
