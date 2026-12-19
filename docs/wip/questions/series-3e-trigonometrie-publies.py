"""Complète le modèle publié 22d947f4 « Calculer une longueur avec Pythagore » (4e), repris dans la
Préparation « Le triangle rectangle » du chantier series-3e-trigonometrie (3e), exporté de la prod
dans scripts/questions/3-series-trigonometrie-publies/ (`export-question-templates.ts`).

Phase 0 validée par David le 2026-12-15 (journal docs/wip/series-3e-trigonometrie-progress.md,
section « Lot des modèles : phase 0 », H) :
- v3 (hypoténuse BC, arrondie au dixième) : racine oubliée (AB² + AC²) ; différence au lieu de somme
  (√|AB² − AC²|) ; longueurs additionnées (AB + AC).
- v4 (côté AB, arrondi au dixième) : racine oubliée (BC² − AC²) ; somme au lieu de différence
  (√(BC² + AC²)) ; longueurs soustraites (BC − AC), pendant de « AB + AC » quand AB est cherché.

Seules ces cases changent ; ni variables, ni conditions, ni specs d'origine. Chaque erreur est
vérifiée sur TOUS les tirages (énumération des variables, conditions du modèle) : le script refuse
d'écrire si une erreur vaut la bonne réponse, ou une autre erreur de la même case, sur un tirage.
Les messages ne nomment pas les sommets (lettres tirées : ABC, RST ou EFG).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »). Indentation : tabulations, comme l'export.

Usage : python3 docs/wip/questions/series-3e-trigonometrie-publies.py scripts/questions/3-series-trigonometrie-publies
"""
import itertools
import json
import math
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


def js_round(x):
    """Math.round de JavaScript (demi vers +∞)."""
    return math.floor(x + 0.5)


def dixieme(x):
    return js_round(10 * x) / 10


def ecrit(x):
    t = ('%.6f' % x).rstrip('0').rstrip('.')
    return t.replace('.', '{,}')


def nb(texte):
    return texte.replace("\\'", "'")


def e(answer, message, label):
    return {'answer': answer, 'message': nb(message), 'label': nb(label)}


def s(vi, variables, answers, message, desc, status='incorrect'):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = nb(message)
    return {'description': PREFIXE + nb(desc), 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': answers, 'expected': expected}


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
    for t in tirages:
        vus = []
        for label, f in erreurs:
            v = f(t)
            if v == juste(t):
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in vus:
                sys.exit(f'⛔ {nom} : « {label} » vaut une autre erreur sur {t}')
            vus.append(v)
    return len(tirages)


M_RACINE = ('Tu as calculé le **carré** de la longueur cherchée : il reste à prendre sa racine'
            ' carrée.')
M_DIFF = ('On cherche l\'hypoténuse, le plus long côté : son carré est la **somme** des carrés des'
          ' deux autres côtés, pas leur différence.')
M_SOMME_L = ('On n\'additionne pas les longueurs : ce sont leurs **carrés** qui s\'additionnent'
             ' (théorème de Pythagore), puis on prend la racine carrée.')
M_SOMME = ('On cherche un côté de l\'angle droit, plus court que l\'hypoténuse : son carré est la'
           ' **différence** du carré de l\'hypoténuse et du carré de l\'autre côté.')
M_DIFF_L = ('On ne soustrait pas les longueurs : ce sont leurs **carrés** qui se soustraient'
            ' (théorème de Pythagore), puis on prend la racine carrée.')

m = lire('22d947f4')

# =============================================================================================
# v3 : BC = √(AB² + AC²), arrondie au dixième ; ab, ac ∈ 2..12
# =============================================================================================
v = m['variations'][3]
assert v['blanks'][0]['expectedAnswer'] == '{{eval:round(10*(sqrt(ab^2+ac^2)))/10;d}}', 'v3 inattendue'
v['blanks'][0]['expectedErrors'] = [
    e('{{eval:ab^2+ac^2}}', M_RACINE, 'Racine oubliée'),
    e('{{eval:round(10*(sqrt(abs(ab^2-ac^2))))/10;d}}', M_DIFF, 'Différence au lieu de somme'),
    e('{{eval:ab+ac}}', M_SOMME_L, 'Longueurs additionnées')]
T = []
for ab, ac in itertools.product(range(2, 13), range(2, 13)):
    r = math.sqrt(ab ** 2 + ac ** 2)
    if abs(r - js_round(r)) > 0.01 and abs(10 * r - js_round(10 * r)) < 0.4:
        T.append({'ab': ab, 'ac': ac})
n3 = verifier('22d947f4 v3', T, lambda t: dixieme(math.sqrt(t['ab'] ** 2 + t['ac'] ** 2)),
              [('racine', lambda t: t['ab'] ** 2 + t['ac'] ** 2),
               ('différence', lambda t: dixieme(math.sqrt(abs(t['ab'] ** 2 - t['ac'] ** 2)))),
               ('somme', lambda t: t['ab'] + t['ac'])])

# =============================================================================================
# v4 : AB = √(BC² − AC²), arrondie au dixième ; bc ∈ 5..15, ac ∈ 2..14, ac < bc, AB ≥ 2
# =============================================================================================
v = m['variations'][4]
assert v['blanks'][0]['expectedAnswer'] == '{{eval:round(10*(ab))/10;d}}', 'v4 inattendue'
v['blanks'][0]['expectedErrors'] = [
    e('{{eval:bc^2-ac^2}}', M_RACINE, 'Racine oubliée'),
    e('{{eval:round(10*(sqrt(bc^2+ac^2)))/10;d}}', M_SOMME, 'Somme au lieu de différence'),
    e('{{eval:bc-ac}}', M_DIFF_L, 'Longueurs soustraites')]
T4 = []
for bc, ac in itertools.product(range(5, 16), range(2, 15)):
    if ac >= bc:
        continue
    r = math.sqrt(bc ** 2 - ac ** 2)
    ab = round(1000 * r) / 1000
    if abs(r - js_round(r)) > 0.01 and abs(10 * r - js_round(10 * r)) < 0.4 and ab >= 2:
        T4.append({'bc': bc, 'ac': ac, 'ab': ab})
n4 = verifier('22d947f4 v4', T4, lambda t: dixieme(t['ab']),
              [('racine', lambda t: t['bc'] ** 2 - t['ac'] ** 2),
               ('somme', lambda t: dixieme(math.sqrt(t['bc'] ** 2 + t['ac'] ** 2))),
               ('soustraites', lambda t: t['bc'] - t['ac'])])
print('22d947f4 :', n3, 'tirages en v3,', n4, 'en v4 ; aucune erreur ne vaut la bonne réponse ni'
      ' une autre erreur')

V3 = {'s': 0, 'o': 0, 'ab': 4, 'ac': 7}
V4 = {'s': 0, 'o': 0, 'bc': 9, 'ac': 5, 'ab': '7.483'}
specs_propres(m, [
    s(3, V3, ['65'], M_RACINE, 'v3, racine oubliée'),
    s(3, V3, [ecrit(dixieme(math.sqrt(33)))], M_DIFF, 'v3, différence au lieu de somme'),
    s(3, V3, ['11'], M_SOMME_L, 'v3, AB + AC'),
    s(4, V4, ['56'], M_RACINE, 'v4, racine oubliée'),
    s(4, V4, [ecrit(dixieme(math.sqrt(106)))], M_SOMME, 'v4, somme au lieu de différence'),
    s(4, V4, ['4'], M_DIFF_L, 'v4, BC − AC')])
ecrire('22d947f4', m)
