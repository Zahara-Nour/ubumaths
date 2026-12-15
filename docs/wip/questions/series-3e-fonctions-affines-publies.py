"""Complète 3 modèles publiés repris dans les séries du chantier series-3e-fonctions-affines (3e,
« Lire une droite : les fonctions affines »), exportés de la prod dans
scripts/questions/3-series-fonctions-affines-publies/ (`export-question-templates.ts`).

Phase 0 validée par David le 2026-12-15 (journal docs/wip/series-3e-fonctions-affines-progress.md,
section « Lot des modèles : phase 0 », D) :
- 15ddcc75 v0 (image de c par f(x) = ax + b) : erreurs a + c + b ; a × c (b oublié) ; a × (c + b).
  a + c + b vaut la bonne réponse quand a = c = 2 (2 + 2 = 2 × 2) : sur ce tirage, l'erreur bascule
  par `{{if}}` sur une autre vraie erreur, a × c − b (signe de b).
- d4f38d30 v0 (lire les coordonnées de A) : par case, coordonnées inversées et signe oublié ; « la
  même coordonnée deux fois » est l'inversion de la case 2 (abscisse recopiée). Deux erreurs par case :
  la phase 0 n'en nomme pas d'autre.
- b213f446 v2 (et non v0, comme l'écrivait la phase 0 : v0 a la condition a ≠ b, qui exclut a = b = ±3) :
  correction seule ; f(x) = n/2·x + b, le point B(2 ; n + b) sort du repère quand n = b = ±3 (n b = 9) ;
  B est alors pris en x = −2 : f(−2) = −n + b = 0.

Seules ces cases et cette correction changent ; ni variables, ni conditions, ni specs d'origine. Chaque
erreur est vérifiée sur TOUS les tirages (énumération des variables) : le script refuse d'écrire si une
erreur vaut la bonne réponse sur un tirage ; il compte les doublons entre erreurs (la première écrite
l'emporte, en QCM le doublon est retiré).

Idempotent : relancé, il réécrit les mêmes erreurs et remplace ses propres specs (description
préfixée « Erreur prévue : »). Indentation : tabulations, comme l'export.

Usage : python3 docs/wip/questions/series-3e-fonctions-affines-publies.py scripts/questions/3-series-fonctions-affines-publies
"""
import itertools
import json
import os
import sys

DOSSIER = sys.argv[1]
PREFIXE = 'Erreur prévue : '


def nb(texte):
    """`\\'` des chaînes brutes → apostrophe simple (sinon l'élève voit la barre)."""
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
    """tirages : liste de dicts ; juste(t) ; erreurs : [(label, f(t))]. Refuse toute coïncidence avec
    la bonne réponse ; rend le nombre de doublons entre erreurs."""
    doublons = 0
    for t in tirages:
        valeurs = []
        for label, f in erreurs:
            v = f(t)
            if v == juste(t):
                sys.exit(f'⛔ {nom} : « {label} » vaut la bonne réponse sur {t}')
            if v in valeurs:
                doublons += 1
            valeurs.append(v)
    return doublons


# =============================================================================================
# 15ddcc75 v0 : f(c) = a c + b, a ∈ ±2..9, b ∈ ±1..9, c ∈ −9..9
# =============================================================================================
M_SOMME = r'Tu as additionné : le coefficient $a$ **multiplie** $x$.'
M_SIGNE_B = r'Attention au signe : on **ajoute** $b$ au produit, avec son signe.'
M_OUBLI_B = r'Tu as oublié d\'ajouter $b$ au produit.'
M_ORDRE = r'Tu as ajouté $b$ avant de multiplier : on multiplie d\'abord, puis on ajoute $b$.'
BASCULE = 'a==2 && c==2'

m = lire('15ddcc75')
m['variations'][0]['blanks'][0]['expectedErrors'] = [
    e('{{if:' + BASCULE + '|{{eval:a*(c)-(b)}}|{{eval:a+(c)+(b)}}}}',
      '{{if:' + BASCULE + '|' + M_SIGNE_B + '|' + M_SOMME + '}}', 'Somme (signe de b si a = c = 2)'),
    e('{{eval:a*(c)}}', M_OUBLI_B, 'b oublié'),
    e('{{eval:a*((c)+(b))}}', M_ORDRE, 'b ajouté avant de multiplier')]
A = [x for x in range(-9, 10) if abs(x) >= 2]
B = [x for x in range(-9, 10) if x != 0]
T = [{'a': a, 'b': b, 'c': c} for a, b, c in itertools.product(A, B, range(-9, 10))]
d = verifier('15ddcc75', T, lambda t: t['a'] * t['c'] + t['b'],
             [('somme', lambda t: t['a'] * t['c'] - t['b'] if (t['a'], t['c']) == (2, 2)
               else t['a'] + t['c'] + t['b']),
              ('b oublié', lambda t: t['a'] * t['c']),
              ('ordre', lambda t: t['a'] * (t['c'] + t['b']))])
print('15ddcc75 :', len(T), 'tirages,', d, 'doublon(s) entre erreurs')
V = {'a': 9, 'b': -7, 'c': -6}
specs_propres(m, [
    s(0, V, ['-4'], M_SOMME, 'a + c + b'),
    s(0, V, ['-54'], M_OUBLI_B, 'b oublié'),
    s(0, V, ['-117'], M_ORDRE, 'a × (c + b)'),
    s(0, {'a': 2, 'b': 5, 'c': 2}, ['-1'], M_SIGNE_B, 'a = c = 2 : bascule sur le signe de b'),
    s(0, {'a': 2, 'b': 5, 'c': 2}, ['9'], None, 'a = c = 2 : bonne réponse', 'correct')])
ecrire('15ddcc75', m)

# =============================================================================================
# d4f38d30 v0 : A(x ; y), x, y ∈ ±1..4, x ≠ y
# =============================================================================================
M_INV = (r'Tu as inversé : on écrit d\'abord l\'abscisse (axe horizontal), puis l\'ordonnée (axe'
         r' vertical).')
M_SIGNE_X = ('Attention au signe : {{if:x>0|à droite de l\'origine, l\'abscisse est positive|à gauche'
             ' de l\'origine, l\'abscisse est négative}}.')
M_SIGNE_Y = ('Attention au signe : {{if:y>0|au-dessus de l\'origine, l\'ordonnée est positive|en'
             ' dessous de l\'origine, l\'ordonnée est négative}}.')

m = lire('d4f38d30')
cases = m['variations'][0]['blanks']
cases[0]['expectedErrors'] = [e('{{y}}', M_INV, 'Coordonnées inversées'),
                              e('{{eval:-(x)}}', M_SIGNE_X, 'Signe de l\'abscisse')]
cases[1]['expectedErrors'] = [e('{{x}}', M_INV, 'Coordonnées inversées (abscisse deux fois)'),
                              e('{{eval:-(y)}}', M_SIGNE_Y, 'Signe de l\'ordonnée')]
C = [x for x in range(-4, 5) if x != 0]
T = [{'x': x, 'y': y} for x, y in itertools.product(C, C) if x != y]
d1 = verifier('d4f38d30 case 1', T, lambda t: t['x'], [('inv', lambda t: t['y']),
                                                       ('signe', lambda t: -t['x'])])
d2 = verifier('d4f38d30 case 2', T, lambda t: t['y'], [('inv', lambda t: t['x']),
                                                       ('signe', lambda t: -t['y'])])
print('d4f38d30 :', len(T), 'tirages,', d1 + d2, 'doublon(s) entre erreurs (x = −y)')
V = {'x': 3, 'y': -2}
specs_propres(m, [
    s(0, V, ['-2', '-2'], M_INV, 'ordonnée écrite deux fois'),
    s(0, V, ['-3', '-2'], 'Attention au signe : à droite de l\'origine, l\'abscisse est positive.',
      'signe de l\'abscisse'),
    s(0, V, ['3', '3'], M_INV, 'abscisse écrite deux fois'),
    s(0, V, ['3', '2'], 'Attention au signe : en dessous de l\'origine, l\'ordonnée est négative.',
      'signe de l\'ordonnée')])
ecrire('d4f38d30', m)

# =============================================================================================
# b213f446 v2 : correction, B en x = −2 quand n = b = ±3
# =============================================================================================
m = lire('b213f446')
v = m['variations'][2]
HORS = 'n*b==9'
v['correction']['steps'][1] = v['correction']['steps'][1].replace(
    'B(2 ; {{eval:n+b}})',
    'B({{if:' + HORS + '|-2|2}} ; {{if:' + HORS + '|{{eval:b-n}}|{{eval:n+b}}}})')
ancien = ('Une abscisse paire donne une image entière : $f(2)={{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }'
          '{2}\\times2{{b;+}}={{eval:n+b}}$, d\'où $B(2\\,;{{eval:n+b}})$.')
assert ancien in v['correction']['steps'][2] or HORS in v['correction']['steps'][2], \
    'étape 3 de b213f446 v2 inattendue'
if ancien in v['correction']['steps'][2]:
    v['correction']['steps'][2] = nb(v['correction']['steps'][2].replace(
        ancien,
        'Une abscisse paire donne une image entière : {{if:' + HORS
        + '|$f(-2)={{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }{2}\\times(-2){{b;+}}={{eval:b-n}}$, d\'où'
        ' $B(-2\\,;{{eval:b-n}})$ ($x=2$ donnerait un point hors du repère)'
        '|$f(2)={{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }{2}\\times2{{b;+}}={{eval:n+b}}$, d\'où'
        ' $B(2\\,;{{eval:n+b}})$}}.'))
for n, b in itertools.product([1, 3, -1, -3], [1, 2, 3, -1, -2, -3]):
    xb, yb = (-2, b - n) if n * b == 9 else (2, n + b)
    assert abs(yb) <= 5 and n / 2 * xb + b == yb, (n, b)
specs_propres(m, [
    s(2, {'n': 3, 'b': 3}, ['0;3/-2;0'], None, 'n = b = 3 : (0 ; 3) et (−2 ; 0)', 'correct'),
    s(2, {'n': -3, 'b': -3}, ['0;-3/-2;0'], None, 'n = b = −3 : (0 ; −3) et (−2 ; 0)', 'correct')])
ecrire('b213f446', m)
print('b213f446 : B dans le repère sur les 24 tirages de v2')
