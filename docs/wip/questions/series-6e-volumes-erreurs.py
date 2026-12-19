"""Ajoute les erreurs prévues aux 5 modèles publiés repris dans les séries du chapitre « Voir dans
l'espace : cubes et volumes » (6e) : 9 cases.

Chantier series-6e-volumes, section « Lot des modèles : phase 0 » du journal (dernier paragraphe) ;
validée par David le 2026-12-15. Source : l'instantané de prod `scripts/questions/6e-series-volumes-publies/`
(export du 2026-12-15) ; sortie : `scripts/questions/6e-series-volumes-erreurs/`, lot `volumes-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases sans erreur prévue et les `testSpecs` (une spec `incorrect` par
erreur, avec son message). Rien d'autre.

Une case a des erreurs rangées en « places ». La première place a une seule candidate, qui n'égale jamais la
réponse. Les suivantes ont des candidates : la première qui diffère de la réponse et de la première erreur est
prise (`{{if}}` imbriqués) ; sinon la place reprend la première erreur (doublon sans effet : même valeur, même
message). `verifier()` le contrôle sur tous les tirages : aucune erreur n'égale la réponse, deux erreurs d'une
case de même valeur ont le même message, aucune valeur négative. Les messages ne portent aucune variable.

Usage : python3 docs/wip/questions/series-6e-volumes-erreurs.py
"""
import copy
import json
import os
from itertools import product

SOURCE = 'scripts/questions/6e-series-volumes-publies'
SORTIE = 'scripts/questions/6e-series-volumes-erreurs'

# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

FACES6 = ('Tu as compté les faces des cubes, $6$ par cube. Le volume compte les cubes : chacun fait'
          ' un centimètre cube.')
AU_CUBE = ('Tu as mis le nombre au cube. Chaque petit cube fait un centimètre cube : il suffit de'
           ' compter les cubes.')
FOIS3 = ('Tu as multiplié par $3$ parce qu\'un volume a trois dimensions. Chaque petit cube fait un'
         ' centimètre cube : il suffit de compter les cubes.')
CUBES_B = ('Tu as compté les cubes de l\'assemblage B. La question demande combien en ajouter à A :'
           ' cherche ce qui manque à A.')
SOMME_AB = ('Tu as ajouté les cubes des deux assemblages. Cherche combien il manque à A pour en avoir'
            ' autant que B.')
CUBES_A = ('Tu as compté les cubes de l\'assemblage A. Cherche combien il en manque pour arriver au'
           ' nombre de cubes de B.')
VISIBLES = ('Tu as compté seulement les cubes que tu vois : les piles de devant cachent le bas des'
            ' piles du fond. Compte pile par pile.')
PILES = 'Tu as compté chaque pile comme un seul cube. Une pile de $3$ compte $3$ cubes.'
DEVANT = 'Tu as compté seulement la rangée de devant. Ajoute les piles du fond.'
FOND = 'Tu as compté seulement la rangée du fond. Ajoute les piles de devant.'
TOUTES_HAUTES = ('Tu as compté comme si toutes les piles étaient aussi hautes que la plus haute.'
                 ' Compte chaque pile avec sa hauteur.')
UNE_OUBLIEE = 'Tu as oublié une pile : compte-les toutes, de gauche à droite.'
AIRE = ('Tu as compté les faces du tour du pavé : c\'est une aire. Le volume compte les cubes : ceux'
        ' d\'un étage, puis le nombre d\'étages.')
UN_ETAGE = 'Tu as compté un seul étage. Multiplie par le nombre d\'étages.'
SOMME_DIM = ('Tu as additionné les trois dimensions. Compte les cubes d\'un étage, puis multiplie par'
             ' le nombre d\'étages.')
COMPLET = ('Tu as compté le pavé complet. Il manque des cubes : retire-les.')
ETAGE_RETIRE = ('Tu as retiré un étage entier. Il ne manque que quelques cubes : compte-les et'
                ' retire-les.')

# ---------------------------------------------------------------------------------------------
# Tirages (énumérés : toutes les valeurs des variables, conditions comprises)
# ---------------------------------------------------------------------------------------------


def R(a, b):
    return range(a, b + 1)


def deux_rangees(haut_fond):
    """a, b, c de haut_fond ; d ≤ a, f ≤ b, g ≤ c (650dcfc6 v1, ce3c4e11 v2, 08337d34 v2)."""
    lo, hi = haut_fond
    for a, b, c in product(R(lo, hi), repeat=3):
        for d, f, g in product(R(1, a), R(1, b), R(1, c)):
            yield dict(a=a, b=b, c=c, d=d, f=f, g=g)


def deux_rangees_08337d34():
    for a, b, c in product(R(2, 4), repeat=3):
        for d, f, g in product(R(1, 2), repeat=3):
            yield dict(a=a, b=b, c=c, d=d, f=f, g=g)


def comparer():
    for a, b, c in product(R(1, 3), repeat=3):
        for d, f, g in product(R(1, a), R(1, b), R(1, c)):
            for m, n, p in product(R(1, 3), repeat=3):
                for q, r, s in product(R(1, m), R(1, n), R(1, p)):
                    if m + n + p + q + r + s > a + b + c + d + f + g:
                        yield dict(a=a, b=b, c=c, d=d, f=f, g=g, m=m, n=n, p=p, q=q, r=r, s=s)


def pave():
    for l, p, h in product(R(2, 4), R(2, 3), R(1, 3)):
        yield dict(l=l, p=p, h=h)


def pave_trou():
    for l, p, h, t in product(R(3, 4), R(2, 3), R(2, 3), R(0, 1)):
        yield dict(l=l, p=p, h=h, t=t, M=l if t == 0 else h)


def une_rangee():
    for a, b, c, d, g in product(R(1, 3), repeat=5):
        yield dict(a=a, b=b, c=c, d=d, g=g)


# ce3c4e11 v3 : tables fixes, k de 1 à 6
TABLES_CE3 = ['3 2 1 / 2 2 1 / 1 1 1', '3 3 3 / 2 2 2 / 1 1 1', '3 2 1 / 2 1 0 / 1 0 0',
              '1 2 3 / 1 2 2 / 1 1 1', '2 3 2 / 1 2 1 / 1 1 1', '3 3 2 / 2 2 1 / 1 1 0']


def info_ce3(t):
    H = [list(map(int, r.split())) for r in t.split('/')]
    piles = sum(1 for r in H for x in r if x)
    return dict(N=sum(map(sum, H)), P=piles, V=sum(H[-1]), Z=piles * max(max(r) for r in H))


def selon_k(valeurs):
    out = str(valeurs[-1])
    for i in range(len(valeurs) - 2, -1, -1):
        out = '{{if:k==' + str(i + 1) + '|' + str(valeurs[i]) + '|' + out + '}}'
    return out


INFO_CE3 = [info_ce3(t) for t in TABLES_CE3]


def tables_ce3():
    for k in R(1, 6):
        yield dict(k=k, **INFO_CE3[k - 1])


# Erreurs de ce3c4e11 v3, écrites selon k (sans variable ajoutée : seuls `expectedErrors` changent)
SELON_K = {nom: selon_k([i[nom] for i in INFO_CE3]) for nom in ('P', 'V', 'Z')}


# ---------------------------------------------------------------------------------------------
# Cases : (id8, variation, réponse, tirages, places) ; place = [(expression, message, label)]
# Les expressions s'écrivent comme dans `{{eval:…}}` (`max`, `^`) et se lisent aussi en Python.
# ---------------------------------------------------------------------------------------------

SA = 'a+b+c+d+f+g'
CASES = [
    ('5db370fc', 1, 'n', lambda: (dict(n=n) for n in R(8, 60)),
     [[('6*n', FACES6, 'faces des cubes')], [('n^3', AU_CUBE, 'nombre au cube')],
      [('3*n', FOIS3, 'fois trois')]]),
    ('0464c3f6', 2, '(m+n+p+q+r+s)-(a+b+c+d+f+g)', comparer,
     [[('m+n+p+q+r+s', CUBES_B, 'cubes de B')], [('m+n+p+q+r+s+a+b+c+d+f+g', SOMME_AB, 'A + B')],
      [('a+b+c+d+f+g', CUBES_A, 'cubes de A')]]),
    ('650dcfc6', 0, SA, lambda: deux_rangees((1, 3)),
     [[('a+b+c', VISIBLES, 'cubes visibles')], [('6', PILES, 'une pile = un cube')],
      [('d+f+g', DEVANT, 'rangée de devant seule')]]),
    ('650dcfc6', 1, 'l*p*h', pave,
     [[('2*(l*p+l*h+p*h)', AIRE, 'faces du tour')], [('l*p', UN_ETAGE, 'un seul étage')],
      [('l+p+h', SOMME_DIM, 'somme des dimensions')]]),
    ('650dcfc6', 2, 'l*p*h-M', pave_trou,
     [[('l*p*h', COMPLET, 'pavé complet')], [('l*p*(h-1)', ETAGE_RETIRE, 'un étage retiré')],
      [('l+p+h', SOMME_DIM, 'somme des dimensions')]]),
    ('ce3c4e11', 0, 'a+b+c+d+g', une_rangee,
     [[('5', PILES, 'une pile = un cube'), ('4', UNE_OUBLIEE, 'une pile oubliée')],
      [('5*max(a,b,c,d,g)', TOUTES_HAUTES, 'toutes à la plus haute')]]),
    ('ce3c4e11', 1, SA, lambda: deux_rangees((1, 3)),
     [[('a+b+c', VISIBLES, 'cubes visibles')], [('6', PILES, 'une pile = un cube')],
      [('d+f+g', DEVANT, 'rangée de devant seule')]]),
    ('ce3c4e11', 2, 'N', tables_ce3,
     [[('P', PILES, 'une pile = un cube')], [('V', DEVANT, 'rangée de devant seule')],
      [('Z', TOUTES_HAUTES, 'toutes à la plus haute')]]),
    ('08337d34', 1, SA, deux_rangees_08337d34,
     [[('a+b+c', VISIBLES, 'cubes visibles')], [('6', PILES, 'une pile = un cube')],
      [('d+f+g', DEVANT, 'rangée de devant seule')]]),
]


def py(expr, t):
    return eval(expr.replace('^', '**'), {'max': max}, dict(t))


def val(expr):
    return expr if expr.isdigit() or expr.isalpha() and len(expr) == 1 and expr.isupper() \
        else '{{eval:' + expr + '}}'


def tpl_valeur(expr):
    if expr.isdigit():
        return expr
    if len(expr) == 1:
        return '{{' + expr + '}}'
    return '{{eval:' + expr + '}}'


def choisir(place, premiere, rep, t):
    """Ce que vaut la place sous le tirage t : (valeur, message)."""
    if premiere is None:
        # Première place : candidates en chaîne, chacune gardée contre la réponse seule
        for expr, msg, _ in place:
            if py(expr, t) != py(rep, t):
                return py(expr, t), msg
        raise AssertionError('première erreur égale à la réponse')
    for expr, msg, _ in place:
        v = py(expr, t)
        if v != py(rep, t) and v != premiere[0]:
            return v, msg
    return premiere


def gabarit(place, premiere, rep, champ, avant=()):
    """`{{if}}` imbriqués : champ 0 = valeur, 1 = message."""
    if premiere is None:
        exprs = place
        fin = place[-1]
        out = tpl_valeur(fin[0]) if champ == 0 else fin[1]
        for expr, msg, _ in reversed(exprs[:-1]):
            cond = '(' + expr + ')-(' + rep + ')!=0'
            out = '{{if:' + cond + '|' + (tpl_valeur(expr) if champ == 0 else msg) + '|' + out + '}}'
        return out
    out = premiere[champ]
    for expr, msg, _ in reversed(place):
        cond = '*'.join('((' + expr + ')-(' + x + '))' for x in (rep, premiere[2], *avant)) + '!=0'
        out = '{{if:' + cond + '|' + (tpl_valeur(expr) if champ == 0 else msg) + '|' + out + '}}'
    return out


def erreurs_de(case):
    _, _, rep, _, places = case
    premiere = places[0]
    v0 = gabarit(premiere, None, rep, 0)
    m0 = gabarit(premiere, None, rep, 1)
    # Expression de la première erreur, pour garder les suivantes : une candidate seule, ou la
    # chaîne (alors on la garde contre sa première candidate, l'autre ne sert qu'au tirage interdit)
    expr0 = premiere[0][0]
    out = [{'answer': v0, 'message': m0, 'label': premiere[0][2]}]
    avant = []
    for place in places[1:]:
        assert len(place) == 1
        out.append({'answer': gabarit(place, (v0, m0, expr0), rep, 0, avant),
                    'message': gabarit(place, (v0, m0, expr0), rep, 1, avant),
                    'label': place[0][2]})
        avant.append(place[0][0])
    return out


def verifier():
    total = 0
    for case in CASES:
        id8, vi, rep, tirages, places = case
        for t in tirages():
            r = py(rep, t)
            vus = {}
            premiere = choisir(places[0], None, rep, t)
            # la garde des places suivantes compare à la première candidate de la première place
            ref = (py(places[0][0][0], t), None)
            valeurs = [premiere]
            avant = []
            for place in places[1:]:
                choix = None
                for expr, msg, _ in place:
                    v = py(expr, t)
                    if v != r and v != ref[0] and v not in avant:
                        choix = (v, msg)
                        break
                valeurs.append(choix or premiere)
                avant.append(py(place[0][0], t))
            for v, msg in valeurs:
                assert v != r, (id8, vi, t, v)
                assert v >= 0, (id8, vi, t, v)
                assert vus.get(v, msg) == msg, (id8, vi, t, v, msg, vus[v])
                vus[v] = msg
            total += 1
    print('erreurs vérifiées sur', total, 'tirages')


def spec(vi, variables, answer, status, message=None, desc=''):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in variables.items()},
         'answers': [str(answer)], 'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def specs_de(case, variables_variation):
    """Specs sous un tirage où chaque place prend sa première candidate."""
    id8, vi, rep, tirages, places = case
    for t in tirages():
        r = py(rep, t)
        firsts = [py(p[0][0], t) for p in places]
        if len(set(firsts + [r])) == len(firsts) + 1:
            break
    variables = {k: v for k, v in t.items() if k in variables_variation}
    out = []
    for place, v in zip(places, firsts):
        out.append(spec(vi, variables, v, 'incorrect', place[0][1],
                        f'Erreur prévue ({place[0][2]}) : {v} au lieu de {r}'))
    return out


# Specs des branches de repli (`{{if}}` de garde) : (id8, variation, variables, réponse, message)
REPLIS = [
    ('ce3c4e11', 0, dict(a=1, b=1, c=1, d=1, g=1), 4, UNE_OUBLIEE),
    ('650dcfc6', 0, dict(a=1, b=3, c=3, d=1, f=2, g=3), 7, VISIBLES),
    ('0464c3f6', 2, dict(a=1, b=1, c=1, d=1, f=1, g=1, m=3, n=3, p=3, q=1, r=1, s=1), 12, CUBES_B),
]


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    par_modele = {}
    for case in CASES:
        par_modele.setdefault(case[0], []).append(case)
    for id8, cases in par_modele.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = json.load(f)
        m = copy.deepcopy(m)
        for case in cases:
            vi = case[1]
            v = m['variations'][vi]
            blank = v['blanks'][0]
            assert 'expectedErrors' not in blank, (id8, vi)
            if id8 == 'ce3c4e11' and vi == 2:
                # Tables fixes : verifier() a montré que les trois erreurs diffèrent toujours de la
                # réponse et entre elles ; pas de garde.
                blank['expectedErrors'] = [{'answer': SELON_K[e], 'message': msg, 'label': lab}
                                           for (e, msg, lab), in case[4]]
            else:
                blank['expectedErrors'] = erreurs_de(case)
            noms = [x['name'] for x in v['variables']]
            m['testSpecs'] = m.get('testSpecs', []) + specs_de(case, noms)
        for rid, vi, variables, reponse, message in REPLIS:
            if rid == id8:
                m['testSpecs'].append(spec(vi, variables, reponse, 'incorrect', message,
                                           f'Erreur prévue, branche de repli : {reponse}'))
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    print(len(par_modele), 'modèles écrits dans', SORTIE)


main()
