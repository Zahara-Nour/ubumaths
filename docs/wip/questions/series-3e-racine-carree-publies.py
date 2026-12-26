"""Ajoute les erreurs prévues (et leurs specs) à 11 modèles publiés repris dans les séries du
chantier series-3e-racine-carree (3e), exportés de la prod dans
scripts/questions/3-series-racine-carree-publies/ (`export-question-templates.ts`) :
3806ee3d, 70449b92, d9eb247d, b14419e7, 7407f328, 8cb2cdfd, 4ce8eb3c (problèmes, algorithmes)
et be35cd63, 99f5a54a, ce6c3465, 207d451a (Préparation).

Phase 0 validée par David (journal docs/wip/series-3e-racine-carree-progress.md). Seules les cases
listées changent : `expectedErrors` des cases et specs ajoutées en fin de `testSpecs` (description
préfixée « Erreur prévue : ») ; ni énoncés, ni variables, ni conditions, ni specs d'origine.

Chaque erreur est vérifiée sur TOUS les tirages (énumération des variables, conditions du
modèle) : le script refuse d'écrire si une erreur vaut la bonne réponse, ou une autre erreur de
la même case, sur un seul tirage. Les ensembles se comparent comme ensembles (ordre libre).
Quand une erreur tombe sur la bonne réponse (ou sur une autre erreur) pour quelques tirages, une
garde `{{if:…|autre erreur|erreur}}` la remplace par une autre vraie erreur, et le message suit la
même garde. Une case peut avoir moins de trois erreurs quand le tirage n'en offre pas trois vraies
et distinctes partout (dit au journal) ; 8cb2cdfd v1 (x² = 0) n'en reçoit aucune (décision de la
phase 0).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs. Indentation :
tabulations, comme l'export.

Usage : python3 docs/wip/questions/series-3e-racine-carree-publies.py scripts/questions/3-series-racine-carree-publies
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '

# Messages réécrits par le juge à la résolution : la spec nomme la forme réécrite.
REECRITURES = [(r'\\sqrt\{ ([^ {}]+) \}', r'\\sqrt{\1}')]  # \sqrt{ 20 } → \sqrt{20}


# =============================================================================================
# Outils
# =============================================================================================

def js_round(x):
    """Math.round de JavaScript (demi vers +∞)."""
    return math.floor(x + 0.5)


def arr(x, n):
    """Arrondi à n décimales, comme round(10^n * x) / 10^n du modèle."""
    return js_round(x * 10 ** n) / 10 ** n


def cle(v):
    """Valeur comparable : nombre ou ensemble de nombres (frozenset), arrondi à 1e-9."""
    if isinstance(v, (set, frozenset)):
        return frozenset(round(float(x), 9) for x in v)
    return round(float(v), 9)


def nb(texte):
    return texte.replace("\\'", "'")


def e(answer, message, label):
    return {'answer': answer, 'message': nb(message), 'label': nb(label)}


def lire(nom):
    with open(os.path.join(DOSSIER, nom + '.json'), encoding='utf-8') as f:
        return json.load(f)


def ecrire(nom, m):
    with open(os.path.join(DOSSIER, nom + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


def specs_propres(m, nouvelles):
    m['testSpecs'] = [x for x in m['testSpecs'] if not x['description'].startswith(PREFIXE)]
    m['testSpecs'] += nouvelles


def verifier(nom, tirages, juste, erreurs):
    """Refuse d'écrire si une erreur vaut la bonne réponse ou une autre erreur de la case."""
    for t in tirages:
        vus = []
        for label, f in erreurs:
            v = cle(f(t))
            if v == cle(juste(t)):
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    return len(tirages)


# --- Résolution des messages pour les specs (gardes {{if}}, {{eval}} entiers, {{variable}}) ---

def _cond(expr, t):
    py = expr.replace('^', '**')
    py = re.sub(r'mod\(([^,]+),([^)]+)\)', r'((\1)%(\2))', py)
    return eval(py, {'floor': math.floor, 'sqrt': math.sqrt, 'abs': abs}, dict(t))


def _fermeture(texte, debut):
    """Indice juste après le `}}` qui ferme le `{{` ouvert en `debut`."""
    prof, i = 0, debut
    while i < len(texte):
        if texte.startswith('{{', i):
            prof += 1
            i += 2
        elif texte.startswith('}}', i):
            prof -= 1
            i += 2
            if prof == 0:
                return i
        else:
            i += 1
    raise ValueError('accolades non fermées : ' + texte)


def _decoupe(texte):
    parts, prof, cur, i = [], 0, '', 0
    while i < len(texte):
        if texte.startswith('{{', i):
            prof += 1
            cur += '{{'
            i += 2
        elif texte.startswith('}}', i):
            prof -= 1
            cur += '}}'
            i += 2
        elif texte[i] == '|' and prof == 0:
            parts.append(cur)
            cur = ''
            i += 1
        else:
            cur += texte[i]
            i += 1
    parts.append(cur)
    return parts


def resout(texte, t):
    out, i = '', 0
    while True:
        j = texte.find('{{', i)
        if j == -1:
            return out + texte[i:]
        out += texte[i:j]
        k = _fermeture(texte, j)
        dedans = texte[j + 2:k - 2]
        if dedans.startswith('if:'):
            c, a, *b = _decoupe(dedans[3:])
            out += resout(a if _cond(c, t) else (b[0] if b else ''), t)
        elif dedans.startswith('eval:'):
            v = _cond(dedans[5:], t)
            assert float(v) == int(v), 'eval non entier dans un message : ' + dedans
            out += str(int(v))
        else:
            out += str(t[dedans.strip()])
        i = k


def rw(texte):
    for avant, apres in REECRITURES:
        texte = re.sub(avant, apres, texte)
    return texte


def s(vi, variables, answers, message, desc):
    return {'description': PREFIXE + nb(desc), 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': 'incorrect',
                         'expectedErrorMessage': rw(resout(nb(message), variables))}}


def ens(*xs):
    """Ensemble « \\{ x ; y \\} » (expressions déjà écrites)."""
    return '\\{ ' + ' ; '.join(xs) + ' \\}'


def si(cond, alors, sinon):
    return '{{if:' + cond + '|' + alors + '|' + sinon + '}}'


def pm(x):
    return frozenset({-x, x})


BILAN = []

# =============================================================================================
# 3806ee3d « Résoudre x² = a » (réponse : ensemble)
# =============================================================================================
M_NEG = 'Il manque une solution : un nombre et son opposé ont le même carré.'
M_DIV2 = ('Tu as divisé par $2$ : pour trouver $x$ à partir de $x^2$, on prend la racine'
          ' carrée.')
M_RAC = 'Tu as oublié de prendre la racine carrée : on cherche $x$, pas $x^2$.'
M_RAC_NEG = 'Tu as oublié de prendre la racine carrée, et il manque une solution.'
M_DIV2_NEG = 'Tu as divisé par $2$ au lieu de prendre la racine carrée, et il manque une solution.'
M_ZERO = 'Attention : un carré peut être égal à $0$.'
M_NEGATIF = 'Un carré est toujours positif ou nul : peut-il valoir $-{{n}}$ ?'
M_DEN = ('Tu n\'as pris la racine carrée que du dénominateur : prends aussi celle du'
         ' numérateur.')
M_NUM = ('Tu n\'as pris la racine carrée que du numérateur : prends aussi celle du'
         ' dénominateur.')
M_SIGNE_X2 = 'Un carré est toujours positif ou nul : regarde le signe de $x^2$ une fois isolé.'
M_ISOLER = ('Isole $x^2$ pas à pas : passe le nombre seul dans l\'autre membre (attention au'
            ' signe), puis divise par le coefficient de $x^2$.')

m = lire('3806ee3d')
V = m['variations']
assert V[0]['blanks'][0]['expectedAnswer'] == '\\{ -{{n}} ; {{n}} \\}', '3806ee3d v0'
assert V[1]['blanks'][0]['expectedAnswer'] == '\\{ -\\sqrt{ {{a}} } ; \\sqrt{ {{a}} } \\}', 'v1'
assert V[2]['blanks'][0]['expectedAnswer'] == '{{if:t==0|\\{ 0 \\}|\\varnothing}}', 'v2'
assert V[3]['blanks'][0]['expectedAnswer'] == '\\{ {{eval:-(p)/(q)}} ; {{eval:p/q}} \\}', 'v3'
assert V[4]['blanks'][0]['expectedAnswer'].startswith('{{if:t==0|\\{ -{{n}} ; {{n}} \\}|'), 'v4'

# v0 : x² = n², n ∈ 1..12
V[0]['blanks'][0]['expectedErrors'] = [
    e(ens('{{n}}'), M_NEG, 'Solution négative oubliée'),
    e(si('n==2', ens('{{eval:n*n}}'), ens('{{eval:-(n*n)/2}}', '{{eval:n*n/2}}')),
      si('n==2', M_RAC_NEG, M_DIV2), 'Division par 2 (x² = 4 : racine et solution oubliées)'),
    e(si('n==1', ens('{{eval:n*n/2}}'), ens('{{eval:-(n*n)}}', '{{eval:n*n}}')),
      si('n==1', M_DIV2_NEG, M_RAC), 'Racine oubliée (x² = 1 : division par 2, une solution)')]
T = [{'n': n} for n in range(1, 13)]
BILAN.append(('3806ee3d v0', verifier('3806ee3d v0', T, lambda t: pm(t['n']), [
    ('négative oubliée', lambda t: {t['n']}),
    ('÷ 2', lambda t: {t['n'] ** 2} if t['n'] == 2 else pm(Fr(t['n'] ** 2, 2))),
    ('racine oubliée', lambda t: {Fr(1, 2)} if t['n'] == 1 else pm(t['n'] ** 2))])))

# v1 : x² = a, a ∈ 2..23 sans facteur 4 ni 9
V[1]['blanks'][0]['expectedErrors'] = [
    e(ens('\\sqrt{ {{a}} }'), M_NEG, 'Solution négative oubliée'),
    e(ens('{{eval:-a/2}}', '{{eval:a/2}}'), M_DIV2, 'Division par 2'),
    e(ens('-{{a}}', '{{a}}'), M_RAC, 'Racine oubliée')]
T = [{'a': a} for a in range(2, 24) if a % 4 != 0 and a % 9 != 0]
BILAN.append(('3806ee3d v1', verifier('3806ee3d v1', T, lambda t: pm(math.sqrt(t['a'])), [
    ('négative oubliée', lambda t: {math.sqrt(t['a'])}),
    ('÷ 2', lambda t: pm(Fr(t['a'], 2))),
    ('racine oubliée', lambda t: pm(t['a']))])))

# v2 : x² = 0 (t = 0) ou x² = −n (t = 1) : une seule vraie erreur pour x² = 0
V[2]['blanks'][0]['expectedErrors'] = [
    e(si('t==0', '\\varnothing', ens('-\\sqrt{ {{n}} }', '\\sqrt{ {{n}} }')),
      si('t==0', M_ZERO, M_NEGATIF), 'Nombre de solutions faux')]
T = [{'t': t, 'n': n} for t in (0, 1) for n in range(1, 21)]
BILAN.append(('3806ee3d v2', verifier('3806ee3d v2', T,
                                      lambda t: {0} if t['t'] == 0 else frozenset(), [
    ('solutions', lambda t: frozenset() if t['t'] == 0 else pm(math.sqrt(t['n'])))])))

# v3 : x² = p²/q², q ∈ 2..10, p ∈ 1..12 premiers entre eux
V[3]['blanks'][0]['expectedErrors'] = [
    e(ens('{{eval:p/q}}'), M_NEG, 'Solution négative oubliée'),
    e(si('p==1', ens('{{eval:-1/(2*q^2)}}', '{{eval:1/(2*q^2)}}'),
         ens('{{eval:-(p^2)/q}}', '{{eval:p^2/q}}')),
      si('p==1', M_DIV2, M_DEN), 'Racine du dénominateur seul (p = 1 : division par 2)'),
    e(ens('{{eval:-(p)/(q^2)}}', '{{eval:p/(q^2)}}'), M_NUM, 'Racine du numérateur seul')]
T = [{'p': p, 'q': q} for p in range(1, 13) for q in range(2, 11) if math.gcd(p, q) == 1]
BILAN.append(('3806ee3d v3', verifier('3806ee3d v3', T, lambda t: pm(Fr(t['p'], t['q'])), [
    ('négative oubliée', lambda t: {Fr(t['p'], t['q'])}),
    ('dénominateur', lambda t: pm(Fr(1, 2 * t['q'] ** 2)) if t['p'] == 1
     else pm(Fr(t['p'] ** 2, t['q']))),
    ('numérateur', lambda t: pm(Fr(t['p'], t['q'] ** 2)))])))

# v4 : kx² − kn² = 0 (t0), q²x² − p² = 0 (t1), kx² − km = 0 (t2), kx² + c = 0 (t3)
UNE = si('t==0', ens('{{n}}'), si('t==1', ens('{{eval:p/q}}'), si(
    't==2', ens('\\sqrt{ {{m}} }'), ens('-\\sqrt{ {{eval:c/k}} }'))))
ISOLE = si('t==0', si('k==1', '\\varnothing',
                      ens('-{{if:n==1||{{n}}}}\\sqrt{ {{k}} }', '{{if:n==1||{{n}}}}\\sqrt{ {{k}} }')),
           si('t==1', ens('-{{p}}', '{{p}}'),
              si('t==2', si('k==1', '\\varnothing',
                            ens('-\\sqrt{ {{eval:k*m}} }', '\\sqrt{ {{eval:k*m}} }')),
                 ens('-\\sqrt{ {{c}} }', '\\sqrt{ {{c}} }'))))
V[4]['blanks'][0]['expectedErrors'] = [
    e(UNE, si('t==3', M_SIGNE_X2, M_NEG), 'Une seule solution'),
    e(ISOLE, M_ISOLER, 'x² mal isolé (sans diviser par le coefficient, ou signe)')]


def v4_juste(t):
    return [pm(t['n']), pm(Fr(t['p'], t['q'])), pm(math.sqrt(t['m'])), frozenset()][t['t']]


def v4_une(t):
    return [{t['n']}, {Fr(t['p'], t['q'])}, {math.sqrt(t['m'])},
            {-math.sqrt(t['c'] / t['k'])}][t['t']]


def v4_isole(t):
    k = t['k']
    if t['t'] == 0:
        return frozenset() if k == 1 else pm(t['n'] * math.sqrt(k))
    if t['t'] == 1:
        return pm(t['p'])
    if t['t'] == 2:
        return frozenset() if k == 1 else pm(math.sqrt(k * t['m']))
    return pm(math.sqrt(t['c']))


T = [dict(zip('tknpqmc', x)) for x in itertools.product(
    range(4), range(1, 4), range(1, 10), range(1, 10), range(2, 4),
    (2, 3, 5, 6, 7, 10, 11, 13, 14, 15), range(1, 21)) if math.gcd(x[3], x[4]) == 1]
BILAN.append(('3806ee3d v4', verifier('3806ee3d v4', T, v4_juste, [
    ('une seule', v4_une), ('mal isolé', v4_isole)])))

specs_propres(m, [
    s(0, {'n': 7}, '\\{7\\}', M_NEG, 'v0, solution négative oubliée'),
    s(0, {'n': 7}, '\\{-\\frac{49}{2};\\frac{49}{2}\\}', si('n==2', M_RAC_NEG, M_DIV2),
      'v0, division par 2'),
    s(0, {'n': 7}, '\\{-49;49\\}', si('n==1', M_DIV2_NEG, M_RAC), 'v0, racine oubliée'),
    s(0, {'n': 2}, '\\{4\\}', si('n==2', M_RAC_NEG, M_DIV2), 'v0, x² = 4 : {4}'),
    s(0, {'n': 1}, '\\{\\frac{1}{2}\\}', si('n==1', M_DIV2_NEG, M_RAC), 'v0, x² = 1 : {1/2}'),
    s(1, {'a': 7}, '\\{\\sqrt{7}\\}', M_NEG, 'v1, solution négative oubliée'),
    s(1, {'a': 7}, '\\{-3{,}5;3{,}5\\}', M_DIV2, 'v1, division par 2'),
    s(1, {'a': 7}, '\\{-7;7\\}', M_RAC, 'v1, racine oubliée'),
    s(2, {'t': 0, 'n': 5}, '\\varnothing', si('t==0', M_ZERO, M_NEGATIF), 'v2, x² = 0 : ∅'),
    s(2, {'t': 1, 'n': 5}, '\\{-\\sqrt{5};\\sqrt{5}\\}', si('t==0', M_ZERO, M_NEGATIF),
      'v2, x² = −5 : deux solutions'),
    s(3, {'p': 7, 'q': 3}, '\\{\\frac{7}{3}\\}', M_NEG, 'v3, solution négative oubliée'),
    s(3, {'p': 7, 'q': 3}, '\\{-\\frac{49}{3};\\frac{49}{3}\\}', si('p==1', M_DIV2, M_DEN),
      'v3, racine du dénominateur seul'),
    s(3, {'p': 1, 'q': 3}, '\\{-\\frac{1}{18};\\frac{1}{18}\\}', si('p==1', M_DIV2, M_DEN),
      'v3, p = 1 : division par 2'),
    s(3, {'p': 7, 'q': 3}, '\\{-\\frac{7}{9};\\frac{7}{9}\\}', M_NUM,
      'v3, racine du numérateur seul'),
    s(4, {'t': 0, 'k': 2, 'n': 3}, '\\{3\\}', si('t==3', M_SIGNE_X2, M_NEG),
      'v4, 2x² − 18 = 0 : une seule solution'),
    s(4, {'t': 0, 'k': 2, 'n': 3}, '\\{-3\\sqrt{2};3\\sqrt{2}\\}', M_ISOLER,
      'v4, 2x² − 18 = 0 : sans diviser par 2'),
    s(4, {'t': 0, 'k': 1, 'n': 3}, '\\varnothing', M_ISOLER, 'v4, x² − 9 = 0 : signe'),
    s(4, {'t': 1, 'p': 3, 'q': 2}, '\\{-3;3\\}', M_ISOLER, 'v4, 4x² − 9 = 0 : sans diviser'),
    s(4, {'t': 2, 'k': 3, 'm': 7}, '\\{\\sqrt{7}\\}', si('t==3', M_SIGNE_X2, M_NEG),
      'v4, 3x² − 21 = 0 : une seule solution'),
    s(4, {'t': 2, 'k': 3, 'm': 7}, '\\{-\\sqrt{21};\\sqrt{21}\\}', M_ISOLER,
      'v4, 3x² − 21 = 0 : sans diviser'),
    s(4, {'t': 3, 'k': 2, 'c': 8}, '\\{-2\\}', si('t==3', M_SIGNE_X2, M_NEG),
      'v4, 2x² + 8 = 0 : x = −2'),
    s(4, {'t': 3, 'k': 2, 'c': 8}, '\\{-\\sqrt{8};\\sqrt{8}\\}', M_ISOLER,
      'v4, 2x² + 8 = 0 : sans diviser ni signe'),
    s(4, {'t': 0, 'k': 3, 'n': 1}, '\\{-\\sqrt{3};\\sqrt{3}\\}', M_ISOLER,
      'v4, 3x² − 3 = 0 : sans diviser')])
ecrire('3806ee3d', m)

# =============================================================================================
# 70449b92 « Problèmes avec la racine carrée » (côté d'un carré d'aire donnée)
# =============================================================================================
M_A2 = ('Tu as divisé l\'aire par $2$ : le côté est le nombre qui, multiplié par lui-même,'
        ' donne l\'aire.')
M_A4 = ('Tu as divisé l\'aire par $4$, comme pour un périmètre : le côté est le nombre qui,'
        ' multiplié par lui-même, donne l\'aire.')
M_AIRE = 'Tu as donné l\'aire : on demande la longueur du côté.'
M_CARRE = 'Tu as élevé l\'aire au carré : il faut au contraire prendre sa racine carrée.'
M_APPROCHE = 'On demande la valeur **exacte**, pas une valeur arrondie.'
M_ARRONDI = 'Arrondis au dixième : regarde le chiffre des centièmes.'
M_MOYENNE = ('Le côté du carré n\'est pas la moyenne des côtés du rectangle : calcule d\'abord'
             ' l\'aire.')

m = lire('70449b92')
V = m['variations']
assert V[0]['blanks'][0]['expectedAnswer'] == '{{n}}', '70449b92 v0'
assert V[1]['blanks'][0]['expectedAnswer'] == '\\sqrt{ {{a}} }', 'v1'
assert V[2]['blanks'][0]['expectedAnswer'] == '{{eval:round(10*sqrt(a))/10;a1}}', 'v2'
assert V[3]['blanks'][0]['expectedAnswer'] == '{{eval:m*k}}', 'v3'

# v0 : aire n², n ∈ 2..15
V[0]['blanks'][0]['expectedErrors'] = [
    e(si('n==2', '{{eval:n^4}}', '{{eval:n*n/2}}'), si('n==2', M_CARRE, M_A2),
      'Aire ÷ 2 (aire 4 : aire au carré)'),
    e(si('n==4', '{{eval:n^4}}', '{{eval:n*n/4}}'), si('n==4', M_CARRE, M_A4),
      'Aire ÷ 4 (aire 16 : aire au carré)'),
    e('{{eval:n*n}}', M_AIRE, 'L\'aire au lieu du côté')]
T = [{'n': n} for n in range(2, 16)]
BILAN.append(('70449b92 v0', verifier('70449b92 v0', T, lambda t: t['n'], [
    ('÷ 2', lambda t: t['n'] ** 4 if t['n'] == 2 else Fr(t['n'] ** 2, 2)),
    ('÷ 4', lambda t: t['n'] ** 4 if t['n'] == 4 else Fr(t['n'] ** 2, 4)),
    ('aire', lambda t: t['n'] ** 2)])))

# v1 : aire a ∈ 10..99 sans facteur carré 4, 9, 25, 49 ; valeur exacte √a
COND_V1 = lambda a: a % 4 and a % 9 and a % 25 and a % 49
V[1]['blanks'][0]['expectedErrors'] = [
    e('{{eval:a/2}}', M_A2, 'Aire ÷ 2'),
    e('{{eval:a/4}}', M_A4, 'Aire ÷ 4'),
    e('{{eval:round(10*sqrt(a))/10;d}}', M_APPROCHE, 'Valeur arrondie au lieu de la valeur exacte')]
T = [{'a': a} for a in range(10, 100) if COND_V1(a)]
BILAN.append(('70449b92 v1', verifier('70449b92 v1', T, lambda t: math.sqrt(t['a']), [
    ('÷ 2', lambda t: Fr(t['a'], 2)), ('÷ 4', lambda t: Fr(t['a'], 4)),
    ('arrondie', lambda t: arr(math.sqrt(t['a']), 1))])))

# v2 : aire a ∈ 10..99 non carré ; côté arrondi au dixième
# Mauvais arrondi : troncature quand l'arrondi monte, arrondi par excès quand il descend
FAUX_ARRONDI = '{{eval:(2*floor(10*sqrt(a))+1-round(10*sqrt(a)))/10;d}}'


def faux_arrondi(a):
    f = math.floor(10 * math.sqrt(a))
    return (2 * f + 1 - js_round(10 * math.sqrt(a))) / 10


V[2]['blanks'][0]['expectedErrors'] = [
    e('{{eval:a/2;d}}', M_A2, 'Aire ÷ 2'),
    e('{{eval:round(10*a/4)/10;d}}', M_A4, 'Aire ÷ 4'),
    e(si('a==15', '{{eval:round(sqrt(a))}}', FAUX_ARRONDI), M_ARRONDI,
      'Mauvais arrondi (troncature ou excès ; aire 15 : à l\'unité)')]
T = [{'a': a} for a in range(10, 100) if math.isqrt(a) ** 2 != a]
BILAN.append(('70449b92 v2', verifier('70449b92 v2', T, lambda t: arr(math.sqrt(t['a']), 1), [
    ('÷ 2', lambda t: t['a'] / 2), ('÷ 4', lambda t: arr(t['a'] / 4, 1)),
    ('mauvais arrondi', lambda t: js_round(math.sqrt(15)) if t['a'] == 15
     else faux_arrondi(t['a']))])))

# v3 : rectangle mk² × m, carré de même aire : côté mk
V[3]['blanks'][0]['expectedErrors'] = [
    e('{{eval:(m*k)^2/2}}', M_A2, 'Aire ÷ 2'),
    e(si('m*k==4', '{{eval:(m*k)^2}}', '{{eval:(m*k)^2/4}}'), si('m*k==4', M_AIRE, M_A4),
      'Aire ÷ 4 (rectangle 8 × 2 : l\'aire)'),
    e('{{eval:m*(k*k+1)/2}}', M_MOYENNE, 'Moyenne des côtés du rectangle')]
T = [{'m': mm, 'k': k} for mm in range(2, 7) for k in range(2, 5) if mm * k * k <= 50]
BILAN.append(('70449b92 v3', verifier('70449b92 v3', T, lambda t: t['m'] * t['k'], [
    ('÷ 2', lambda t: Fr((t['m'] * t['k']) ** 2, 2)),
    ('÷ 4', lambda t: (t['m'] * t['k']) ** 2 if t['m'] * t['k'] == 4
     else Fr((t['m'] * t['k']) ** 2, 4)),
    ('moyenne', lambda t: Fr(t['m'] * (t['k'] ** 2 + 1), 2))])))

specs_propres(m, [
    s(0, {'n': 7}, '24{,}5', si('n==2', M_CARRE, M_A2), 'v0, aire ÷ 2'),
    s(0, {'n': 2}, '16', si('n==2', M_CARRE, M_A2), 'v0, aire 4 : aire au carré'),
    s(0, {'n': 7}, '12{,}25', si('n==4', M_CARRE, M_A4), 'v0, aire ÷ 4'),
    s(0, {'n': 4}, '256', si('n==4', M_CARRE, M_A4), 'v0, aire 16 : aire au carré'),
    s(0, {'n': 7}, '49', M_AIRE, 'v0, l\'aire'),
    s(1, {'a': 21}, '10{,}5', M_A2, 'v1, aire ÷ 2'),
    s(1, {'a': 21}, '5{,}25', M_A4, 'v1, aire ÷ 4'),
    s(1, {'a': 21}, '4{,}6', M_APPROCHE, 'v1, valeur arrondie'),
    s(2, {'a': 20}, '10', M_A2, 'v2, aire ÷ 2'),
    s(2, {'a': 21}, '5{,}3', M_A4, 'v2, aire ÷ 4'),
    s(2, {'a': 20}, '4{,}4', M_ARRONDI, 'v2, troncature (√20 ≈ 4,47)'),
    s(2, {'a': 17}, '4{,}2', M_ARRONDI, 'v2, arrondi par excès (√17 ≈ 4,12)'),
    s(2, {'a': 15}, '4', M_ARRONDI, 'v2, aire 15 : arrondi à l\'unité'),
    s(3, {'m': 2, 'k': 3}, '18', M_A2, 'v3, aire ÷ 2'),
    s(3, {'m': 2, 'k': 3}, '9', si('m*k==4', M_AIRE, M_A4), 'v3, aire ÷ 4'),
    s(3, {'m': 2, 'k': 2}, '16', si('m*k==4', M_AIRE, M_A4), 'v3, 8 × 2 : l\'aire'),
    s(3, {'m': 2, 'k': 3}, '10', M_MOYENNE, 'v3, moyenne des côtés')])
ecrire('70449b92', m)

# =============================================================================================
# d9eb247d « Agrandir une aire », v2 : rayon d'un disque d'aire A, au millimètre
# =============================================================================================
M_PI = 'Tu as oublié $\\pi$ : l\'aire d\'un disque est $\\pi \\times r^2$.'
M_R2 = 'Tu as trouvé $r^2$ : il reste à prendre sa racine carrée.'
M_2PI = 'L\'aire d\'un disque est $\\pi \\times r^2$, pas $2 \\pi \\times r^2$.'

m = lire('d9eb247d')
v = m['variations'][2]
assert v['blanks'][0]['expectedAnswer'] == '{{eval:round(10*sqrt(A/\\pi))/10;d}}', 'd9eb247d v2'
v['blanks'][0]['expectedErrors'] = [
    e('{{eval:round(10*sqrt(A))/10;d}}', M_PI, 'Racine sans diviser par π'),
    e('{{eval:round(10*A/\\pi)/10;d}}', M_R2, 'Racine oubliée'),
    e('{{eval:round(10*sqrt(A/(2*\\pi)))/10;d}}', M_2PI, 'Aire prise pour 2πr²')]
T = [{'A': a} for a in range(20, 301)]
BILAN.append(('d9eb247d v2', verifier('d9eb247d v2', T,
                                      lambda t: arr(math.sqrt(t['A'] / math.pi), 1), [
    ('sans π', lambda t: arr(math.sqrt(t['A']), 1)),
    ('racine oubliée', lambda t: arr(t['A'] / math.pi, 1)),
    ('2π', lambda t: arr(math.sqrt(t['A'] / (2 * math.pi)), 1))])))
specs_propres(m, [
    s(2, {'A': 100}, '10', M_PI, 'v2, racine sans π'),
    s(2, {'A': 100}, '31{,}8', M_R2, 'v2, racine oubliée'),
    s(2, {'A': 100}, '4', M_2PI, 'v2, 2πr²')])
ecrire('d9eb247d', m)

# =============================================================================================
# b14419e7 « Échelle contre un mur », v1 et v2 (Pythagore, côté de l'angle droit, arrondi)
# =============================================================================================
M_SOMME = ('On cherche un côté de l\'angle droit : son carré est la **différence** des carrés,'
           ' pas leur somme.')
M_RACINE = 'C\'est le carré de la hauteur : prends sa racine carrée.'
M_DIFF_L = ('On ne soustrait pas les longueurs : ce sont leurs **carrés** qui se soustraient'
            ' (théorème de Pythagore).')

m = lire('b14419e7')
V = m['variations']
assert V[1]['blanks'][0]['expectedAnswer'] == \
    '{{eval:round(100*sqrt(l*l/4-q*q/100))/100;d}}', 'b14419e7 v1'
assert V[2]['blanks'][0]['expectedAnswer'] == '{{eval:round(10*sqrt(D*D-W*W))/10;d}}', 'v2'
V[1]['blanks'][0]['expectedErrors'] = [
    e('{{eval:round(100*sqrt(l*l/4+q*q/100))/100;d}}', M_SOMME, 'Somme au lieu de différence'),
    e('{{eval:round(100*(l*l/4-q*q/100))/100;d}}', M_RACINE, 'Racine oubliée'),
    e('{{eval:round(100*(l/2-q/10))/100;d}}', M_DIFF_L, 'Différence des longueurs')]
T = [{'l': l, 'q': q} for l in range(6, 13) for q in range(8, 21)
     if q * 5 < l * 10 and math.isqrt(25 * l * l - q * q) ** 2 != 25 * l * l - q * q]
BILAN.append(('b14419e7 v1', verifier('b14419e7 v1', T,
                                      lambda t: arr(math.sqrt(t['l'] ** 2 / 4 - t['q'] ** 2 / 100), 2), [
    ('somme', lambda t: arr(math.sqrt(t['l'] ** 2 / 4 + t['q'] ** 2 / 100), 2)),
    ('racine', lambda t: arr(t['l'] ** 2 / 4 - t['q'] ** 2 / 100, 2)),
    ('longueurs', lambda t: arr(t['l'] / 2 - t['q'] / 10, 2))])))
V[2]['blanks'][0]['expectedErrors'] = [
    e('{{eval:round(10*sqrt(D*D+W*W))/10;d}}', M_SOMME, 'Somme au lieu de différence'),
    e('{{eval:D*D-W*W}}', M_RACINE.replace('hauteur', 'hauteur de l\'écran'), 'Racine oubliée'),
    e('{{eval:D-W}}', M_DIFF_L, 'Différence des longueurs')]
T = []
for D in range(50, 121):
    W = js_round(87 * D / 100)
    if math.isqrt(D * D - W * W) ** 2 != D * D - W * W:
        T.append({'D': D, 'W': W})
BILAN.append(('b14419e7 v2', verifier('b14419e7 v2', T,
                                      lambda t: arr(math.sqrt(t['D'] ** 2 - t['W'] ** 2), 1), [
    ('somme', lambda t: arr(math.sqrt(t['D'] ** 2 + t['W'] ** 2), 1)),
    ('racine', lambda t: t['D'] ** 2 - t['W'] ** 2),
    ('longueurs', lambda t: t['D'] - t['W'])])))
specs_propres(m, [
    s(1, {'l': 10, 'q': 15}, '5{,}22', M_SOMME, 'v1, somme au lieu de différence'),
    s(1, {'l': 10, 'q': 15}, '22{,}75', M_RACINE, 'v1, racine oubliée'),
    s(1, {'l': 10, 'q': 15}, '3{,}5', M_DIFF_L, 'v1, différence des longueurs'),
    s(2, {'D': 100, 'W': 87}, '132{,}5', M_SOMME, 'v2, somme au lieu de différence'),
    s(2, {'D': 100, 'W': 87}, '2431', M_RACINE.replace('hauteur', 'hauteur de l\'écran'),
      'v2, racine oubliée'),
    s(2, {'D': 100, 'W': 87}, '13', M_DIFF_L, 'v2, différence des longueurs')])
ecrire('b14419e7', m)

# =============================================================================================
# 7407f328 « La courbe de la fonction carré », v1 : tableau de valeurs, x = n ∈ ±2..7
# =============================================================================================
M_SIGNE = 'Le carré d\'un nombre négatif est positif.'
M_RACINE_X = 'Tu as pris la racine carrée : le carré de $x$, c\'est $x \\times x$.'
M_DOUBLE = 'Tu as calculé le double : le carré de $x$, c\'est $x \\times x$, pas $2 \\times x$.'
M_CARRE_X = 'Le carré de $x$, c\'est $x \\times x$.'
M_RECOPIE = 'Tu as recopié la valeur de $x$ : il faut calculer son carré.'

m = lire('7407f328')
v = m['variations'][1]
assert v['blanks'][0]['expectedAnswer'] == '{{eval:(n)^2}}', '7407f328 v1'
v['blanks'][0]['expectedErrors'] = [
    e(si('n<0', '{{eval:-(n^2)}}', '\\sqrt{ {{n}} }'), si('n<0', M_SIGNE, M_RACINE_X),
      'Signe du carré (x > 0 : racine au lieu du carré)'),
    e(si('n==2', '1', si('n==-2', '0', '{{eval:2*n}}')), si('n*n==4', M_CARRE_X, M_DOUBLE),
      'Le double (x = 2 : moitié ; x = −2 : x + 2)'),
    e('{{n}}', M_RECOPIE, 'Valeur de x recopiée')]
T = [{'n': n} for n in list(range(2, 8)) + list(range(-7, -1))]
BILAN.append(('7407f328 v1', verifier('7407f328 v1', T, lambda t: t['n'] ** 2, [
    ('signe', lambda t: -t['n'] ** 2 if t['n'] < 0 else math.sqrt(t['n'])),
    ('double', lambda t: {2: 1, -2: 0}.get(t['n'], 2 * t['n'])),
    ('recopie', lambda t: t['n'])])))
specs_propres(m, [
    s(1, {'n': -4}, '-16', si('n<0', M_SIGNE, M_RACINE_X), 'v1, −4² = −16'),
    s(1, {'n': 5}, '\\sqrt{5}', si('n<0', M_SIGNE, M_RACINE_X), 'v1, racine au lieu du carré'),
    s(1, {'n': -4}, '-8', si('n*n==4', M_CARRE_X, M_DOUBLE), 'v1, le double'),
    s(1, {'n': 2}, '1', si('n*n==4', M_CARRE_X, M_DOUBLE), 'v1, x = 2 : la moitié'),
    s(1, {'n': -2}, '0', si('n*n==4', M_CARRE_X, M_DOUBLE), 'v1, x = −2 : x + 2'),
    s(1, {'n': -4}, '-4', M_RECOPIE, 'v1, x recopié')])
ecrire('7407f328', m)

# =============================================================================================
# 8cb2cdfd « Résoudre x² = a graphiquement », v0 : deux cases −r et r (a = r², r ∈ 1..3)
# v1 (x² = 0) : aucune erreur prévue (décision de la phase 0).
# =============================================================================================
M_ORD = 'Les solutions sont les **abscisses** des points d\'intersection, pas leur ordonnée.'
M_DIV2_G = 'Tu as divisé par $2$ : lis les abscisses des points d\'intersection.'
M_PETITE = ('Cette case attend la plus petite solution : un nombre et son opposé ont le même'
            ' carré.')
M_ORDRE = 'Range les solutions dans l\'ordre : la plus petite d\'abord.'

m = lire('8cb2cdfd')
v = m['variations'][0]
assert [b['expectedAnswer'] for b in v['blanks']] == ['{{eval:-(r)}}', '{{r}}'], '8cb2cdfd v0'
v['blanks'][0]['expectedErrors'] = [
    e('{{r}}', M_PETITE, 'Solution négative oubliée ou ordre inversé'),
    e(si('r==1', '{{eval:-a/2}}', '{{eval:-a}}'), si('r==1', M_DIV2_G, M_ORD),
      'Ordonnée lue au lieu de l\'abscisse (x² = 1 : division par 2)')]
v['blanks'][1]['expectedErrors'] = [
    e(si('r==1', '{{eval:a/2}}', '{{a}}'), si('r==1', M_DIV2_G, M_ORD),
      'Ordonnée lue au lieu de l\'abscisse (x² = 1 : division par 2)'),
    e('{{eval:-(r)}}', M_ORDRE, 'Ordre inversé')]
T = [{'r': r, 'a': r * r} for r in range(1, 4)]
BILAN.append(('8cb2cdfd v0 case 1', verifier('8cb2cdfd v0 c1', T, lambda t: -t['r'], [
    ('signe', lambda t: t['r']),
    ('ordonnée', lambda t: Fr(-t['a'], 2) if t['r'] == 1 else -t['a'])])))
BILAN.append(('8cb2cdfd v0 case 2', verifier('8cb2cdfd v0 c2', T, lambda t: t['r'], [
    ('ordonnée', lambda t: Fr(t['a'], 2) if t['r'] == 1 else t['a']),
    ('ordre', lambda t: -t['r'])])))
V3 = {'r': 3, 'a': 9}
V1 = {'r': 1, 'a': 1}
specs_propres(m, [
    s(0, V3, ['3', '3'], M_PETITE, 'v0, case 1 : 3 au lieu de −3'),
    s(0, V3, ['-9', '3'], si('r==1', M_DIV2_G, M_ORD), 'v0, case 1 : −9 (ordonnée)'),
    s(0, V1, ['-\\frac{1}{2}', '1'], si('r==1', M_DIV2_G, M_ORD), 'v0, x² = 1, case 1 : −1/2'),
    s(0, V3, ['-3', '9'], si('r==1', M_DIV2_G, M_ORD), 'v0, case 2 : 9 (ordonnée)'),
    s(0, V1, ['-1', '\\frac{1}{2}'], si('r==1', M_DIV2_G, M_ORD), 'v0, x² = 1, case 2 : 1/2'),
    s(0, V3, ['-3', '-3'], M_ORDRE, 'v0, case 2 : −3')])
ecrire('8cb2cdfd', m)

# =============================================================================================
# 4ce8eb3c « Boucle répéter jusqu'à ce que », v1 à v3
# =============================================================================================
M_TROP = 'Tu as compté un tour de trop : la boucle s\'arrête dès que la condition est vraie.'
M_MOINS = ('Tu as compté un tour de moins : refais le programme pas à pas en notant la variable'
           ' à chaque tour.')
M_RESTE = ('Le programme dit une valeur de reste ; la question demande combien de fois la'
           ' boucle est exécutée.')
# Variable i écrite hors formule : en formule, le juge la lit comme le nombre imaginaire
M_MOINS_I = ('La boucle continue tant que la variable i n\'a pas **dépassé** ${{s}}$ : il manque'
             ' un tour.')
M_TROP_I = 'Tu as fait un tour de trop : la boucle s\'arrête dès que la variable i dépasse ${{s}}$.'
M_SEUIL_I = ('Le programme ne s\'arrête pas sur le seuil : la variable i augmente de ${{k}}$ à'
             ' chaque tour.')
M_MOINS_X = 'La boucle continue tant que $x$ n\'a pas **dépassé** ${{s}}$ : il manque un tour.'
M_TROP_X = 'Tu as fait un tour de trop : la boucle s\'arrête dès que $x$ dépasse ${{s}}$.'
M_SEUIL_X = 'Le programme ne s\'arrête pas sur le seuil : $x$ double à chaque tour.'

m = lire('4ce8eb3c')
V = m['variations']
assert V[1]['blanks'][0]['expectedAnswer'] == '{{eval:floor(n/d)}}', '4ce8eb3c v1'
assert V[2]['blanks'][0]['expectedAnswer'] == '{{eval:k*(floor(s/k)+1)}}', 'v2'
assert V[3]['blanks'][0]['expectedAnswer'] == '{{eval:2^t}}', 'v3'

# v1 : nombre de tours q = floor(n/d) ; reste final r (n, valeur de départ de reste, si r est
# à un tour près de q)
PRES = '(r-floor(n/d)+1)*(r-floor(n/d))*(r-floor(n/d)-1)==0'
V[1]['blanks'][0]['expectedErrors'] = [
    e('{{eval:floor(n/d)+1}}', M_TROP, 'Un tour de trop'),
    e('{{eval:floor(n/d)-1}}', M_MOINS, 'Un tour de moins'),
    e(si(PRES, '{{n}}', '{{r}}'), M_RESTE, 'Valeur de reste au lieu du nombre de tours')]
T = [{'d': d, 'n': n, 'r': n % d} for d in range(3, 10) for n in range(20, 61)
     if n >= 3 * d and n // d <= 12]
BILAN.append(('4ce8eb3c v1', verifier('4ce8eb3c v1', T, lambda t: t['n'] // t['d'], [
    ('trop', lambda t: t['n'] // t['d'] + 1), ('moins', lambda t: t['n'] // t['d'] - 1),
    ('reste', lambda t: t['n'] if abs(t['r'] - t['n'] // t['d']) <= 1 else t['r'])])))

# v2 : i augmente de k jusqu'à dépasser s ; réponse k(q + 1), q = floor(s/k)
V[2]['blanks'][0]['expectedErrors'] = [
    e('{{eval:k*floor(s/k)}}', M_MOINS_I, 'Un tour de moins'),
    e('{{eval:k*(floor(s/k)+2)}}', M_TROP_I, 'Un tour de trop'),
    e(si('mod(s,k)==0', '{{eval:s+1}}', '{{s}}'), M_SEUIL_I,
      'Seuil donné tel quel (s multiple de k : s + 1)')]
T = [{'k': k, 's': s_} for k in range(2, 10) for s_ in range(10, 61)
     if s_ // k + 1 <= 12 and s_ // k >= 3]
BILAN.append(('4ce8eb3c v2', verifier('4ce8eb3c v2', T, lambda t: t['k'] * (t['s'] // t['k'] + 1), [
    ('moins', lambda t: t['k'] * (t['s'] // t['k'])),
    ('trop', lambda t: t['k'] * (t['s'] // t['k'] + 2)),
    ('seuil', lambda t: t['s'] + 1 if t['s'] % t['k'] == 0 else t['s'])])))

# v3 : x double jusqu'à dépasser s ; réponse 2^t
V[3]['blanks'][0]['expectedErrors'] = [
    e('{{eval:2^(t-1)}}', M_MOINS_X, 'Un tour de moins'),
    e('{{eval:2^(t+1)}}', M_TROP_X, 'Un tour de trop'),
    e(si('s==2^(t-1)', '{{eval:s+1}}', '{{s}}'), M_SEUIL_X,
      'Seuil donné tel quel (seuil puissance de 2 : s + 1)')]
T = []
for t_, u in itertools.product(range(4, 10), range(10)):
    T.append({'t': t_, 'u': u, 's': 2 ** (t_ - 1) + (u * 2 ** (t_ - 1)) // 10})
BILAN.append(('4ce8eb3c v3', verifier('4ce8eb3c v3', T, lambda t: 2 ** t['t'], [
    ('moins', lambda t: 2 ** (t['t'] - 1)), ('trop', lambda t: 2 ** (t['t'] + 1)),
    ('seuil', lambda t: t['s'] + 1 if t['s'] == 2 ** (t['t'] - 1) else t['s'])])))

V1 = {'d': 6, 'n': 47, 'r': 5}
specs_propres(m, [
    s(1, V1, '8', M_TROP, 'v1, un tour de trop'),
    s(1, V1, '6', M_MOINS, 'v1, un tour de moins'),
    s(1, V1, '5', M_RESTE, 'v1, le reste'),
    s(1, {'d': 9, 'n': 50, 'r': 5}, '50', M_RESTE, 'v1, reste à un tour près : la valeur de départ'),
    s(2, {'k': 5, 's': 23}, '20', M_MOINS_I, 'v2, un tour de moins'),
    s(2, {'k': 5, 's': 23}, '30', M_TROP_I, 'v2, un tour de trop'),
    s(2, {'k': 5, 's': 23}, '23', M_SEUIL_I, 'v2, le seuil'),
    s(2, {'k': 4, 's': 20}, '21', M_SEUIL_I, 'v2, seuil multiple de k : s + 1'),
    s(3, {'t': 6, 'u': 2, 's': 40}, '32', M_MOINS_X, 'v3, un tour de moins'),
    s(3, {'t': 6, 'u': 2, 's': 40}, '128', M_TROP_X, 'v3, un tour de trop'),
    s(3, {'t': 6, 'u': 2, 's': 40}, '40', M_SEUIL_X, 'v3, le seuil'),
    s(3, {'t': 6, 'u': 0, 's': 32}, '33', M_SEUIL_X, 'v3, seuil puissance de 2 : s + 1')])
ecrire('4ce8eb3c', m)

# =============================================================================================
# Préparation
# =============================================================================================
# --- be35cd63 « Connaître les carrés » : a², a ∈ 0..12 ----------------------------------------
M_DOUBLE_A = 'Le carré n\'est pas le double : on multiplie le nombre par lui-même.'
M_PLUS2 = 'Le carré n\'est pas « plus $2$ » : on multiplie le nombre par lui-même.'
M_DIX = 'Le carré n\'est pas $10$ fois le nombre : on multiplie le nombre par lui-même.'
M_GEN = 'Le carré d\'un nombre, c\'est ce nombre multiplié par lui-même.'

m = lire('be35cd63')
v = m['variations'][0]
assert v['blanks'][0]['expectedAnswer'] == '{{eval:a*a}}', 'be35cd63 v0'
v['blanks'][0]['expectedErrors'] = [
    e(si('a==0', '1', si('a==2', '2', '{{eval:2*a}}')), si('a*(a-2)==0', M_GEN, M_DOUBLE_A),
      'Le double (0 : 1 ; 2 : 2)'),
    e(si('a==2', '22', '{{eval:a+2}}'), si('a==2', M_GEN, M_PLUS2), 'a + 2 (2 : 22)'),
    e(si('a==0', '20', si('a==10', '1000', '{{eval:10*a}}')), si('a*(a-10)==0', M_GEN, M_DIX),
      '10 fois a (0 : 20 ; 10 : 1 000)')]
T = [{'a': a} for a in range(13)]
BILAN.append(('be35cd63 v0', verifier('be35cd63 v0', T, lambda t: t['a'] ** 2, [
    ('double', lambda t: {0: 1, 2: 2}.get(t['a'], 2 * t['a'])),
    ('+ 2', lambda t: 22 if t['a'] == 2 else t['a'] + 2),
    ('10 a', lambda t: {0: 20, 10: 1000}.get(t['a'], 10 * t['a']))])))
specs_propres(m, [
    s(0, {'a': 5}, '10', si('a*(a-2)==0', M_GEN, M_DOUBLE_A), 'v0, le double'),
    s(0, {'a': 0}, '1', si('a*(a-2)==0', M_GEN, M_DOUBLE_A), 'v0, 0² = 1'),
    s(0, {'a': 2}, '2', si('a*(a-2)==0', M_GEN, M_DOUBLE_A), 'v0, 2² = 2'),
    s(0, {'a': 5}, '7', si('a==2', M_GEN, M_PLUS2), 'v0, a + 2'),
    s(0, {'a': 2}, '22', si('a==2', M_GEN, M_PLUS2), 'v0, 2² = 22'),
    s(0, {'a': 5}, '50', si('a*(a-10)==0', M_GEN, M_DIX), 'v0, 10 fois a'),
    s(0, {'a': 0}, '20', si('a*(a-10)==0', M_GEN, M_DIX), 'v0, 0² = 20'),
    s(0, {'a': 10}, '1000', si('a*(a-10)==0', M_GEN, M_DIX), 'v0, 10² = 1 000')])
ecrire('be35cd63', m)

# --- 99f5a54a « Trouver une racine carrée » : √(a²) = a, a ∈ 1..12 ----------------------------
M_AU_CARRE = 'Tu as élevé au carré : la racine carrée fait l\'inverse.'
M_MOITIE = 'La racine carrée n\'est pas la moitié du nombre.'
M_NEGATIVE = 'Une racine carrée n\'est jamais négative.'
M_FOIS_LUI = 'Cherche le nombre qui, multiplié par lui-même, donne le nombre sous la racine.'

m = lire('99f5a54a')
v = m['variations'][0]
assert v['blanks'][0]['expectedAnswer'] == '{{a}}', '99f5a54a v0'
v['blanks'][0]['expectedErrors'] = [
    e(si('a==1', '-1', '{{eval:a^4}}'), si('a==1', M_NEGATIVE, M_AU_CARRE),
      'Nombre sous la racine élevé au carré (1 : −1)'),
    e(si('a==2', '-2', '{{eval:a*a/2}}'), si('a==2', M_NEGATIVE, M_MOITIE),
      'La moitié du nombre sous la racine (2 : −2)'),
    e(si('a==2', '1', si('a==4', '-4', '{{eval:2*a}}')),
      si('a==2', M_MOITIE, si('a==4', M_NEGATIVE, M_FOIS_LUI)), 'Le double (2 : 1 ; 4 : −4)')]
T = [{'a': a} for a in range(1, 13)]
BILAN.append(('99f5a54a v0', verifier('99f5a54a v0', T, lambda t: t['a'], [
    ('carré', lambda t: -1 if t['a'] == 1 else t['a'] ** 4),
    ('moitié', lambda t: -2 if t['a'] == 2 else Fr(t['a'] ** 2, 2)),
    ('double', lambda t: {2: 1, 4: -4}.get(t['a'], 2 * t['a']))])))
M_DBL = si('a==2', M_MOITIE, si('a==4', M_NEGATIVE, M_FOIS_LUI))
specs_propres(m, [
    s(0, {'a': 9}, '6561', si('a==1', M_NEGATIVE, M_AU_CARRE), 'v0, 81 élevé au carré'),
    s(0, {'a': 1}, '-1', si('a==1', M_NEGATIVE, M_AU_CARRE), 'v0, √1 = −1'),
    s(0, {'a': 9}, '40{,}5', si('a==2', M_NEGATIVE, M_MOITIE), 'v0, la moitié'),
    s(0, {'a': 2}, '-2', si('a==2', M_NEGATIVE, M_MOITIE), 'v0, √4 = −2'),
    s(0, {'a': 9}, '18', M_DBL, 'v0, le double'),
    s(0, {'a': 2}, '1', M_DBL, 'v0, √4 = 1'),
    s(0, {'a': 4}, '-4', M_DBL, 'v0, √16 = −4')])
ecrire('99f5a54a', m)

# --- ce6c3465 « Carré d'une racine » : (√a)² et √a × √a, a à deux chiffres -------------------
M_RECOPIE_R = ['Tu as recopié la racine : il reste à l\'élever au carré.',
               'Tu as recopié un seul facteur : il reste à le multiplier par l\'autre.']
M_DOUBLE_R = ['Le carré n\'est pas le double : $\\left( \\sqrt{a} \\right)^2$ veut dire'
              ' $\\sqrt{a} \\times \\sqrt{a}$.',
              'Multiplier un nombre par lui-même ne donne pas son double.']
M_A_CARRE = 'Tu as élevé ${{a}}$ au carré, mais c\'est $\\sqrt{ {{a}} }$ qui est au carré.'
M_A_CARRE_2 = 'Tu as calculé ${{a}} \\times {{a}}$, mais on multiplie $\\sqrt{ {{a}} }$ par lui-même.'

m = lire('ce6c3465')
V = m['variations']
nouvelles = []
for i, (m_carre) in enumerate([M_A_CARRE, M_A_CARRE_2]):
    assert V[i]['blanks'][0]['expectedAnswer'] == '{{a}}', f'ce6c3465 v{i}'
    V[i]['blanks'][0]['expectedErrors'] = [
        e('\\sqrt{ {{a}} }', M_RECOPIE_R[i], 'Racine recopiée'),
        e('{{eval:2*a}}', M_DOUBLE_R[i], 'Le double'),
        e('{{eval:a*a}}', m_carre, 'Le carré du nombre sous la racine')]
    T = [{'a': a} for a in range(10, 100)]
    BILAN.append((f'ce6c3465 v{i}', verifier(f'ce6c3465 v{i}', T, lambda t: t['a'], [
        ('racine', lambda t: math.sqrt(t['a'])), ('double', lambda t: 2 * t['a']),
        ('carré', lambda t: t['a'] ** 2)])))
    nouvelles += [
        s(i, {'a': 47}, '\\sqrt{47}', M_RECOPIE_R[i], f'v{i}, racine recopiée'),
        s(i, {'a': 47}, '94', M_DOUBLE_R[i], f'v{i}, le double'),
        s(i, {'a': 47}, '2209', m_carre, f'v{i}, 47 au carré')]
specs_propres(m, nouvelles)
ecrire('ce6c3465', m)

# --- 207d451a « Encadrer une racine carrée », v0 : m < √n < m + 1, n = m² + r ----------------
M_DECALE_B = ('Ton nombre est bien plus petit que $\\sqrt{ {{n}} }$, mais il y a un entier plus'
              ' proche : compare les carrés avec ${{n}}$.')
M_DECALE_H = 'Calcule le carré de ton nombre : il doit être plus grand que ${{n}}$.'
M_AUTOUR_N = 'Tu as encadré ${{n}}$ : c\'est $\\sqrt{ {{n}} }$ qu\'il faut encadrer.'
M_MOITIE_N = 'La racine carrée d\'un nombre n\'est pas sa moitié.'
M_ENCADRE = 'Cherche les deux carrés parfaits consécutifs qui encadrent ${{n}}$.'

m = lire('207d451a')
v = m['variations'][0]
assert [b['expectedAnswer'] for b in v['blanks']] == ['{{m}}', '{{eval:m+1}}'], '207d451a v0'
MOITIE_PILE = 'floor(n/2)==m'
v['blanks'][0]['expectedErrors'] = [
    e('{{eval:m-1}}', M_DECALE_B, 'Un entier trop bas (m − 1 et m)'),
    e(si('n==2', '{{eval:m+1}}', '{{eval:n-1}}'), si('n==2', M_ENCADRE, M_AUTOUR_N),
      'Entiers autour de n au lieu de √n (n = 2 : bornes inversées)'),
    e(si(MOITIE_PILE, si('m==1', '{{eval:m+2}}', '{{eval:m+1}}'), '{{eval:floor(n/2)}}'),
      si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N), 'La moitié de n (n = 2, 3, 5 : autre borne)')]
v['blanks'][1]['expectedErrors'] = [
    e('{{m}}', M_DECALE_H, 'Un entier trop bas (m − 1 et m)'),
    e('{{eval:n+1}}', M_AUTOUR_N, 'Entiers autour de n au lieu de √n'),
    e(si(MOITIE_PILE, si('n==3', '{{eval:m+2}}', '{{eval:(m+1)^2}}'), '{{eval:floor(n/2)+1}}'),
      si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N), 'La moitié de n (n = 2, 3, 5 : autre borne)')]
T = [{'m': mm, 'r': r, 'n': mm * mm + r} for mm in range(1, 12) for r in range(1, 2 * mm + 1)]


def moitie_b(t):
    if t['n'] // 2 == t['m']:
        return t['m'] + 2 if t['m'] == 1 else t['m'] + 1
    return t['n'] // 2


def moitie_h(t):
    if t['n'] // 2 == t['m']:
        return t['m'] + 2 if t['n'] == 3 else (t['m'] + 1) ** 2
    return t['n'] // 2 + 1


BILAN.append(('207d451a v0 case 1', verifier('207d451a v0 c1', T, lambda t: t['m'], [
    ('m − 1', lambda t: t['m'] - 1),
    ('n − 1', lambda t: t['m'] + 1 if t['n'] == 2 else t['n'] - 1),
    ('moitié', moitie_b)])))
BILAN.append(('207d451a v0 case 2', verifier('207d451a v0 c2', T, lambda t: t['m'] + 1, [
    ('m', lambda t: t['m']), ('n + 1', lambda t: t['n'] + 1), ('moitié', moitie_h)])))
V20 = {'m': 4, 'n': 20, 'r': 4}
specs_propres(m, [
    s(0, V20, ['3', '5'], M_DECALE_B, 'v0, case 1 : 3'),
    s(0, V20, ['19', '5'], si('n==2', M_ENCADRE, M_AUTOUR_N), 'v0, case 1 : 19'),
    s(0, V20, ['10', '5'], si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N), 'v0, case 1 : la moitié'),
    s(0, {'m': 1, 'n': 2, 'r': 1}, ['2', '2'], si('n==2', M_ENCADRE, M_AUTOUR_N),
      'v0, √2, case 1 : 2'),
    s(0, {'m': 1, 'n': 3, 'r': 2}, ['3', '2'], si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N),
      'v0, √3, case 1 : 3'),
    s(0, V20, ['4', '4'], M_DECALE_H, 'v0, case 2 : 4'),
    s(0, V20, ['4', '21'], M_AUTOUR_N, 'v0, case 2 : 21'),
    s(0, V20, ['4', '11'], si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N), 'v0, case 2 : la moitié'),
    s(0, {'m': 2, 'n': 5, 'r': 1}, ['2', '9'], si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N),
      'v0, √5, case 2 : 9'),
    s(0, {'m': 1, 'n': 3, 'r': 2}, ['1', '3'], si(MOITIE_PILE, M_ENCADRE, M_MOITIE_N),
      'v0, √3, case 2 : 3')])
ecrire('207d451a', m)

for nom, n in BILAN:
    print(f'{nom} : {n} tirages vérifiés')
print('Aucune erreur ne vaut la bonne réponse ni une autre erreur de sa case.')
