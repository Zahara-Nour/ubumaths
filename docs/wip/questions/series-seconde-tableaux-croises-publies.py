"""Ajoute les erreurs prévues (et leurs specs) aux 2 modèles publiés en Python repris dans les séries du
chantier series-seconde-tableaux-croises, exportés dans scripts/questions/2-series-tableaux-croises-publies/.

Seule la variation 0 de chacun en reçoit (la case du résultat) ; les variations 1 et 2 (choix) ne
changent pas. Rien d'autre ne change : ni variables, ni conditions, ni énoncés (les tirages déjà vus
restent les mêmes).

82101744 (« Filtrer des individus avec ET, OU, NON ») : le filtre dépend du tirage (`o` : 1 = `and`,
2 = `or`, 3 = `and not`). Trois erreurs par filtre, chacune écrite comme une erreur à part : son
réponse vaut l'erreur pour son filtre et `nc` (la bonne réponse, que le juge ignore) pour les deux
autres. Trois erreurs à trois branches ne tiennent pas dans les 500 caractères d'une réponse (les
effectifs `bus` et `sport` s'écrivent `(t1+…+t8)` et `(p1+…+p8)`). Une erreur qui, sur un tirage,
vaudrait la bonne réponse ou une erreur écrite avant elle pour le même filtre est éteinte par une garde
(produit `!=0`) : elle vaut alors `nc`. Effectifs, avec u = bus sans sport, v = sport sans bus,
X = bus et sport, w = ni l'un ni l'autre (u + v + X + w = 8) :
  - `and` (réponse X) : ET lu comme OU X+u+v (garde u+v), effectifs additionnés 2X+u+v (garde X),
    un seul test X+u (garde u·v) ;
  - `or` (réponse X+u+v) : OU lu comme ET X (garde u+v), effectifs additionnés 2X+u+v (garde X),
    OU exclusif u+v (garde X·(u+v−X)) ;
  - `and not` (réponse u) : NON oublié X (garde X−u), ET lu comme OU 8−v (garde (X+w)·(u+w)),
    un seul test X+u (garde X·u·w).

e5da67bb (« Fréquence conditionnelle à partir de deux listes ») : six jeux de listes (`j`) ; divisé par
l'effectif total, lu dans l'autre sens (bus parmi les sportifs), effectif au lieu de fréquence. Les six
jeux donnent trois erreurs distinctes et différentes de la réponse (vérifié ci-dessous), sans garde.

Idempotent : les `expectedErrors` des cases listées sont réécrites, et seules ses propres specs d'un
passage précédent sont remplacées (préfixe « Erreur prévue : ») ; les specs déjà publiées restent.

Usage : python3 docs/wip/questions/series-seconde-tableaux-croises-publies.py \
          scripts/questions/2-series-tableaux-croises-publies
"""
import json
import os
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import product

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


# --- 82101744 : filtrer avec ET, OU, NON -------------------------------------------------------------

B = '(' + '+'.join(f't{k}' for k in range(1, 9)) + ')'
S = '(' + '+'.join(f'p{k}' for k in range(1, 9)) + ')'


def erreur_filtre(o, garde, valeur):
    """Réponse : l'erreur pour le filtre o quand la garde ne s'annule pas, sinon nc (éteinte)"""
    v = valeur.replace('B', B).replace('S', S)
    g = garde.replace('B', B).replace('S', S)
    return f'{{{{if:o=={o}|{{{{if:{g}!=0|{{{{eval:{v}}}}}|{{{{eval:nc}}}}}}}}|{{{{eval:nc}}}}}}}}'


# Chaque erreur : (filtre, libellé, garde, valeur, message, garde_py, valeur_py) ; dans garde et valeur,
# B et S sont les effectifs « bus » et « sport », nc la bonne réponse. En Python : fonctions de
# (u, v, X, w).
FILTRE = [
    (1, 'ET lu comme OU', 'B+S-2*nc', 'B+S-nc',
     "Le test relie les deux conditions par `and` : un élève n'est compté que s'il vient en bus ET "
     "pratique un sport en club. Tu as compté ceux qui vérifient l'une OU l'autre.",
     lambda u, v, X, w: u + v, lambda u, v, X, w: X + u + v),
    (1, 'Effectifs additionnés (ET)', 'nc', 'B+S',
     "Tu as additionné le nombre d'élèves qui viennent en bus et le nombre de sportifs. Avec `and`, "
     "on ne compte que les élèves qui vérifient les deux conditions à la fois.",
     lambda u, v, X, w: X, lambda u, v, X, w: 2 * X + u + v),
    (1, 'Un seul test (ET)', '(B-nc)*(S-nc)', 'B',
     "Tu n'as regardé que le moyen de transport. Avec `and`, l'élève doit aussi pratiquer un sport en "
     "club pour être compté.",
     lambda u, v, X, w: u * v, lambda u, v, X, w: X + u),
    (2, 'OU lu comme ET', '2*nc-B-S', 'B+S-nc',
     "Le test relie les deux conditions par `or` : un élève est compté dès qu'il vient en bus OU "
     "pratique un sport en club. Tu n'as compté que ceux qui vérifient les deux.",
     lambda u, v, X, w: u + v, lambda u, v, X, w: X),
    (2, 'Effectifs additionnés (OU)', 'B+S-nc', 'B+S',
     "Tu as additionné le nombre d'élèves qui viennent en bus et le nombre de sportifs : ceux qui "
     "vérifient les deux conditions sont comptés deux fois. La fonction compte chaque élève une "
     "seule fois.",
     lambda u, v, X, w: X, lambda u, v, X, w: 2 * X + u + v),
    (2, 'OU exclusif', '(B+S-nc)*(3*nc-2*B-2*S)', '2*nc-B-S',
     "Avec `or`, un élève qui vient en bus ET pratique un sport en club est compté lui aussi : le "
     "« ou » de Python est inclusif.",
     lambda u, v, X, w: X * (u + v - X), lambda u, v, X, w: u + v),
    (3, 'NON oublié', 'B-2*nc', 'B-nc',
     "Tu as oublié `not` : on compte les élèves qui viennent en bus et ne pratiquent PAS de sport en "
     "club.",
     lambda u, v, X, w: X - u, lambda u, v, X, w: X),
    (3, 'ET lu comme OU (ET NON)', '(8+B-S-2*nc)*(8-S)', '8-S+B-nc',
     "Le test relie les deux conditions par `and` : l'élève doit venir en bus ET ne pas pratiquer de "
     "sport en club. Tu as compté ceux qui vérifient l'une OU l'autre.",
     lambda u, v, X, w: (X + w) * (u + w), lambda u, v, X, w: 8 - v),
    (3, 'Un seul test (ET NON)', '(B-nc)*nc*(8-S-nc)', 'B',
     "Tu n'as regardé que le moyen de transport : l'élève ne doit pas non plus pratiquer de sport en "
     "club pour être compté.",
     lambda u, v, X, w: X * u * w, lambda u, v, X, w: X + u),
]


def reponse_filtre(o, u, v, X, w):
    return {1: X, 2: X + u + v, 3: u}[o]


def valeurs_filtre(o, u, v, X, w):
    """Valeur de chaque erreur prévue sur ce tirage (nc quand elle est éteinte ou d'un autre filtre)"""
    nc = reponse_filtre(o, u, v, X, w)
    return [val(u, v, X, w) if fo == o and g(u, v, X, w) != 0 else nc
            for fo, _, _, _, _, g, val in FILTRE]


def tirages_filtre():
    for o in (1, 2, 3):
        for bits in product((0, 1), repeat=16):
            t, p = bits[:8], bits[8:]
            yield o, t, p


def effectifs(t, p):
    X = sum(a * b for a, b in zip(t, p))
    u = sum(t) - X
    v = sum(p) - X
    return u, v, X, 8 - u - v - X


def variables_filtre(o, t, p):
    c = [a * b if o == 1 else (a + b - a * b if o == 2 else a * (1 - b)) for a, b in zip(t, p)]
    d = {'o': o}
    d.update({f't{k + 1}': t[k] for k in range(8)})
    d.update({f'p{k + 1}': p[k] for k in range(8)})
    d.update({f'c{k + 1}': c[k] for k in range(8)})
    d['nc'] = sum(c)
    return d


def parcours_filtre():
    """Tous les tirages (3 × 2^16) : coïncidences des erreurs actives, et un tirage témoin par erreur"""
    collisions = 0
    actives = Counter()
    temoins = {}
    for o, t, p in tirages_filtre():
        u, v, X, w = effectifs(t, p)
        nc = reponse_filtre(o, u, v, X, w)
        vals = valeurs_filtre(o, u, v, X, w)
        act = [(k, x) for k, x in enumerate(vals) if x != nc]
        if len({x for _, x in act}) < len(act):
            collisions += 1
        actives[(o, len(act))] += 1
        # témoin : un tirage où les trois erreurs du filtre sont actives et u, v, X, w > 0
        if len(act) == 3 and min(u, v, X, w) > 0:
            for k, x in act:
                temoins.setdefault(k, (o, t, p, x))
    return collisions, actives, temoins


# --- e5da67bb : fréquence conditionnelle -------------------------------------------------------------

# j → (nb, nbs, ns) : élèves en bus, en bus et sportifs, sportifs (variables du modèle)
JEUX = {1: (5, 1, 4), 2: (4, 1, 3), 3: (4, 3, 6), 4: (5, 2, 6), 5: (4, 2, 5), 6: (5, 4, 6)}

FREQUENCE = [
    ('Divisé par l\'effectif total', '{{eval:nbs/10;d}}',
     "Tu as divisé par l'effectif total, $10$ élèves : la fonction divise `bus_sport` par `bus`, le "
     "nombre d'élèves qui viennent en bus.",
     lambda nb, nbs, ns: Fr(nbs, 10)),
    ('Lu dans l\'autre sens', '\\frac{{{eval:nbs}}}{{{eval:ns}}}',
     "Tu as divisé par le nombre de sportifs : c'est la fréquence des élèves qui viennent en bus parmi "
     "les sportifs. La fonction divise `bus_sport` par `bus` : la fréquence des sportifs parmi les "
     "élèves qui viennent en bus.",
     lambda nb, nbs, ns: Fr(nbs, ns)),
    ('Effectif au lieu de fréquence', '{{eval:nbs}}',
     "C'est l'effectif `bus_sport`, le nombre d'élèves en bus qui pratiquent un sport en club : la "
     "fonction renvoie la fréquence `bus_sport / bus`.",
     lambda nb, nbs, ns: Fr(nbs)),
]

VARIABLES_FREQUENCE = ['j', 't1', 't2', 't3', 't4', 't5', 't6', 't7', 't8', 't9', 't10',
                       'p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9', 'p10', 'nb', 'nbs', 'ns']


def nombre_latex(x):
    """Fraction en LaTeX (entier, décimal exact à virgule, sinon \\frac)"""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        return f'{x.numerator / x.denominator:g}'.replace('.', ',')
    return f'\\frac{{{x.numerator}}}{{{x.denominator}}}'


def parcours_frequence():
    collisions = 0
    for nb, nbs, ns in JEUX.values():
        rep = Fr(nbs, nb)
        vals = [f(nb, nbs, ns) for _, _, _, f in FREQUENCE]
        if rep in vals or len(set(vals)) < len(vals):
            collisions += 1
    return collisions


# --- Specs ---------------------------------------------------------------------------------------------

def spec(vi, variables, answer, message, desc):
    return {'description': PREFIXE + desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': [answer],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def lot_filtre():
    collisions, actives, temoins = parcours_filtre()
    erreurs = []
    specs = []
    for k, (o, label, garde, valeur, message, _, _) in enumerate(FILTRE):
        erreurs.append({'answer': erreur_filtre(o, garde, valeur), 'message': message, 'label': label})
        to, t, p, x = temoins[k]
        specs.append(spec(0, variables_filtre(to, t, p), str(x), message, label))
    return erreurs, specs, collisions, actives


def lot_frequence(variables_du_modele):
    erreurs = [{'answer': a, 'message': m, 'label': lab} for lab, a, m, _ in FREQUENCE]
    specs = []
    # un jeu par erreur (jeux 3, 4, 6), variables lues dans une spec existante du jeu ou calculées
    for (lab, _, m, f), j in zip(FREQUENCE, (3, 4, 6)):
        nb, nbs, ns = JEUX[j]
        specs.append(spec(0, variables_du_modele(j), nombre_latex(f(nb, nbs, ns)), m, f'{lab} (jeu {j})'))
    return erreurs, specs, parcours_frequence()


# --- Écriture ------------------------------------------------------------------------------------------

def fichier(id8):
    chemin = os.path.join(DOSSIER, id8 + '.json')
    if not os.path.exists(chemin):
        raise SystemExit('introuvable : ' + chemin)
    return chemin


def variables_jeu(modele):
    """Variables d'un jeu j de e5da67bb, résolues depuis les expressions `{{if:j==…}}` du modèle"""
    exprs = {v['name']: v['expression'] for v in modele['variations'][0]['variables']}

    def resoudre(j):
        d = {'j': j}
        for nom in VARIABLES_FREQUENCE[1:]:
            e = exprs[nom]
            # {{if:j==1|a|{{if:j==2|b|…|f}}…}} : le j-ième terme (le 6e est le dernier repli)
            termes = []
            reste = e
            while reste.startswith('{{if:'):
                _, a, reste = reste.split('|', 2)
                termes.append(a)
                reste = reste[: -2]
            termes.append(reste)
            d[nom] = int(termes[j - 1])
        return d
    return resoudre


def ecrire(id8, erreurs, nouvelles):
    chemin = fichier(id8)
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    for x in erreurs:
        if len(x['answer']) > 500 or len(x['message']) > 500 or len(x['label']) > 80:
            raise SystemExit(f"{id8} : erreur trop longue ({x['label']}, {len(x['answer'])}/"
                             f"{len(x['message'])}/{len(x['label'])})")
    m['variations'][0]['blanks'][0]['expectedErrors'] = erreurs
    specs = [sp for sp in m.get('testSpecs', []) if not sp['description'].startswith(PREFIXE)]
    m['testSpecs'] = specs + nouvelles
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(id8, len(erreurs), 'erreurs prévues,', len(nouvelles), 'specs')
    return m


erreurs, specs, collisions, actives = lot_filtre()
ecrire('82101744', erreurs, specs)
print('82101744 : 3 × 2^16 =', sum(actives.values()), 'tirages, collisions entre erreurs actives :',
      collisions)
for (o, n), c in sorted(actives.items()):
    print(f'  filtre {o} : {n} erreur(s) active(s) sur {c} tirages')

with open(fichier('e5da67bb'), encoding='utf-8') as f:
    modele_frequence = json.load(f)
for j, (nb, nbs, ns) in JEUX.items():
    lu = variables_jeu(modele_frequence)(j)
    if (lu['nb'], lu['nbs'], lu['ns']) != (nb, nbs, ns):
        raise SystemExit(f'e5da67bb : jeu {j} différent du modèle')
erreurs, specs, collisions = lot_frequence(variables_jeu(modele_frequence))
ecrire('e5da67bb', erreurs, specs)
print('e5da67bb : 6 jeux, collisions (erreur = réponse ou erreurs égales) :', collisions)
