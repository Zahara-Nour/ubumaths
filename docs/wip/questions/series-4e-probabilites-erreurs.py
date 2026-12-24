"""Ajoute les erreurs prévues (et leurs specs) à deux modèles publiés repris dans les séries de 4e « Calculer ses
chances : les probabilités » : 4d716358 (v0 à v2) et abd1eeb7 (v0, v3). Erreurs validées par David (phase 0 du
2026-12-23).

Source : l'instantané de prod `scripts/questions/4e-series-probabilites-publies/` ; sortie :
`scripts/questions/4e-series-probabilites-erreurs/`. Seuls changent les `expectedErrors` des cases ciblées et les
`testSpecs` (une spec par erreur prévue ET par tirage, avec son message).

Toutes les réponses sont des ensembles, choisis par un indice tiré : `verifier()` contrôle, pour chaque tirage, que
la bonne réponse et les trois erreurs sont quatre ensembles différents, et que la bonne réponse est celle du fichier.

Usage : python3 docs/wip/questions/series-4e-probabilites-erreurs.py
"""
import json
import os

SOURCE = 'scripts/questions/4e-series-probabilites-publies'
SORTIE = 'scripts/questions/4e-series-probabilites-erreurs'

D6, D12 = set(range(1, 7)), set(range(1, 13))


def si(v, xs):
    r = xs[-1]
    for k in reversed(range(len(xs) - 1)):
        r = '{{if:%s==%d|%s|%s}}' % (v, k, xs[k], r)
    return r


def ens(xs):
    return r'\{ ' + ';'.join(map(str, sorted(xs))) + r' \}' if xs else r'\varnothing'


# (id, variation) -> (variable, bonnes réponses, [(label, ensembles, message ou messages par tirage)])
LOT = {}

N = [6, 8, 10]
LOT['4d716358', 0] = ('k', [set(range(1, n + 1)) for n in N], [
    ('Dernière issue oubliée', [set(range(1, n)) for n in N],
     "Il manque la dernière issue : l'univers contient **tous** les nombres qui peuvent sortir."),
    ('0 en trop', [set(range(0, n + 1)) for n in N], "$0$ n'est pas une issue : la numérotation commence à $1$."),
    ('Nombre de faces seul', [{n} for n in N],
     "Tu as écrit seulement le plus grand nombre : l'univers contient **tous** les nombres qui peuvent sortir.")])

A = [{2, 4, 6}, {1, 3, 5}, {3, 6}, {4, 5, 6}, {1, 2}]
CONTRAIRE = "Tu as écrit les issues qui ne réalisent **pas** l'évènement : c'est son contraire."
LOT['4d716358', 1] = ('j', A, [
    ('Contraire', [D6 - a for a in A], CONTRAIRE),
    ('Une issue oubliée', [{2, 4}, {3, 5}, {3}, {5, 6}, {2}],
     ["Il manque $6$ : c'est aussi un nombre pair.", "Il manque $1$ : c'est aussi un nombre impair.",
      "Il manque $6$ : c'est aussi un multiple de $3$.",
      "Il manque $4$ : « supérieur **ou égal** à $4$ » contient $4$.",
      "Il manque $1$ : c'est aussi un nombre inférieur à $3$."]),
    ('Une issue en trop', [{0, 2, 4, 6}, {1, 3, 5, 7}, {0, 3, 6}, {3, 4, 5, 6}, {1, 2, 3}],
     ["$0$ n'est pas une face du dé.", "$7$ n'est pas une face du dé.", "$0$ n'est pas une face du dé.",
      "$3$ est en trop : il est plus petit que $4$.",
      "$3$ est en trop : « inférieur à $3$ » ne contient pas $3$."])])

B = [{4, 8, 12}, {1, 2, 3, 4, 6, 12}, {2, 3, 5, 7, 11}, {5, 10}, {9, 10, 11, 12}]
LOT['4d716358', 2] = ('j', B, [
    ('Contraire', [D12 - b for b in B], CONTRAIRE),
    ('Issue oubliée', [{8, 12}, {2, 3, 4, 6}, {3, 5, 7, 11}, {10}, {10, 11, 12}],
     ["Il manque $4$ : $4$ est un multiple de $4$.", "Il manque $1$ et $12$ : ils divisent $12$, eux aussi.",
      "Il manque $2$ : c'est le seul nombre premier pair.", "Il manque $5$ : $5$ est un multiple de $5$.",
      "Il manque $9$ : « supérieur **ou égal** à $9$ » contient $9$."]),
    ('Une issue en trop', [{0, 4, 8, 12}, {1, 2, 3, 4, 6, 8, 12}, {1, 2, 3, 5, 7, 11}, {0, 5, 10}, {8, 9, 10, 11, 12}],
     ["$0$ n'est pas une face du dé.", "$8$ est en trop : il ne divise pas $12$.",
      "$1$ est en trop : il n'a qu'un seul diviseur, il n'est pas premier.", "$0$ n'est pas une face du dé.",
      "$8$ est en trop : il est plus petit que $9$."])])

A0 = [{2, 4, 6, 8, 10, 12}, {2, 3, 5, 7, 11}, {4, 8, 12}]
B0 = [{3, 6, 9, 12}, {8, 9, 10, 11, 12}, {1, 2, 3, 4, 6, 12}]
LOT['abd1eeb7', 0] = ('j', [D12 - a for a in A0], [
    ('A au lieu du contraire', A0, "Tu as écrit $A$ : son contraire contient les issues qui ne sont **pas** dans $A$."),
    ('B', B0, "Tu as écrit $B$ : le contraire de $A$ ne dépend que de $A$."),
    ('Contraire de B', [D12 - b for b in B0], "Tu as écrit le contraire de $B$ : on demande celui de $A$.")])

A3 = [{2, 4, 6, 8, 10, 12}, {1, 2, 3}, {5, 10}]
B3 = [{1, 3, 5, 7, 9, 11}, {10, 11, 12}, {7}]
LOT['abd1eeb7', 3] = ('j', [set()] * 3, [
    ("Réunion au lieu de l'intersection", [a | b for a, b in zip(A3, B3)],
     "Tu as écrit « $A$ ou $B$ ». Pour « $A$ et $B$ », cherche les issues communes aux deux."),
    ('A seul', A3, "Tu as écrit $A$ : garde seulement les issues de $A$ qui sont aussi dans $B$."),
    ('B seul', B3, "Tu as écrit $B$ : garde seulement les issues de $B$ qui sont aussi dans $A$.")])


def main():
    os.makedirs(SORTIE, exist_ok=True)
    for tid in sorted({t for t, _ in LOT}):
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        for (t2, vi), (var, justes, errs) in LOT.items():
            if t2 != tid:
                continue
            blank = d['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            attendu = r'\varnothing' if not justes[0] else si(var, [ens(j) for j in justes])
            assert blank['expectedAnswer'] == attendu, (tid, vi, blank['expectedAnswer'], attendu)
            blank['expectedErrors'] = []
            for k, j in enumerate(justes):
                vus = [frozenset(j)] + [frozenset(e[1][k]) for e in errs]
                assert len(set(vus)) == 4, (tid, vi, k, vus)
            for label, xs, msg in errs:
                rep = si(var, [ens(x) for x in xs])
                m = msg if isinstance(msg, str) else si(var, msg)
                assert len(rep) <= 500 and len(m) <= 500, (tid, vi, label, len(rep), len(m))
                blank['expectedErrors'].append({'label': label, 'answer': rep, 'message': m})
                for k, x in enumerate(xs):
                    d['testSpecs'].append({
                        'description': f'Erreur prévue : v{vi} {var}={k}, {label[0].lower() + label[1:]}',
                        'variationIndex': vi, 'variables': {var: str(k)}, 'answers': [ens(x)],
                        'expected': {'status': 'incorrect',
                                     'expectedErrorMessage': msg if isinstance(msg, str) else msg[k]}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print(tid, 'écrit')


if __name__ == '__main__':
    main()
