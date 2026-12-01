"""Écrit N1, N2 et N3 du chantier automatismes-lycee-statistiques dans
scripts/questions/automatismes-lycee-statistiques-neufs/ (brouillons, jamais publiés par ce script).

Fiches validées (docs/archive/wip/automatismes-lycee-statistiques/automatismes-lycee-statistiques-fiches.md, § Modèles neufs).
Forme et règles : docs/pratiques/couvrir-un-niveau.md § 3 bis et § 5 ; gabarit :
docs/wip/questions/automatismes-lycee-geometrie-neufs.py. Niveau 1, `rangement` écrit dans le fichier
(nœud + point), ni theme, ni domain, ni subdomain, ni id. Aucune variable `e` ni `i`.

N1 « Deux séries : même moyenne, même médiane ? » (4e, point 4-040, nœud de la médiane), 3 variations.
  Séries de 3 ou 5 valeurs entières, moyenne entière (sommes divisibles), valeurs présentées NON triées
  (variables `pa`, `pb` : ordre d'affichage). Le QCM garde l'ordre des phrases (`melanger: non`).
  - v1 : deux séries de 3 valeurs, QCM des quatre phrases ; le cas `c` est tiré (0 les deux, 1 médiane
    seule, 2 moyenne seule, 3 aucune).
  - v2 : deux séries de 5 valeurs, deux cases choix oui / non (moyenne puis médiane), cas tirés `rm`, `rd`
    (0 = oui, 1 = non, c'est l'indice de la case choix).
  - v3 : série A de 5 valeurs et sa moyenne ; série B : quatre valeurs et une valeur manquante x, de
    même moyenne ; case nombre (x) puis case choix (même médiane ?).
N2 « Lire un taux d'évolution sur un graphique » (2de, point 2-367, nœud des variations en pourcentage),
  3 variations. ```courbe `données:` sur 9 années, taux de −2 % à +4 % par pas de 0,5 (entiers `t` en
  demi-pourcents, affichés par `t/2`). Le tirage fixe d'abord la position de ce qui est demandé.
  - v1 : année marquée : case choix (augmente / diminue) puis case nombre (pourcentage sans signe).
  - v2 : année de la plus forte baisse (taux le plus bas, négatif, unique), case nombre.
  - v3 : « entre A et B » : trois taux consécutifs, positifs qui baissent (cas 0) ou négatifs qui montent
    (cas 1), case choix à 4 phrases.
N3 « Histogramme à classes inégales » (2de, hors programme : point nul, nœud des histogrammes), 2 variations.
  ```histogramme avec `légende: 1 carreau = V habitants` : l'aire porte l'effectif, un carreau a pour
  largeur le PGCD des amplitudes (toujours 10 ans ici, car une classe de 10 ans est présente). Les effectifs
  écrits dans le bloc valent hauteur (carreaux, entière) × amplitude/10 × V ; ils ne sont pas affichés.
  - v1 : effectif d'une classe large (amplitude 20 ou 30).
  - v2 : nombre d'habitants de s ans ou plus (classes additionnées, s borne de classe).

ÉCARTS À LA FICHE (à dire à David) :
  - N2 v3 : la fiche ne décrit que le cas « taux positifs qui baissent » ; j'ai ajouté le cas miroir
    « taux négatifs qui montent » (variable `sc`), sinon la bonne réponse serait toujours la même case.
  - N2 v1 : la fiche prévoit trois erreurs dont « diminue » quand le taux baisse mais reste positif ; cette
    erreur est un piège du CHOIX (case choix : pas de message prévu) ; les trois erreurs de la case nombre
    sont : signe gardé, année précédente lue, année suivante lue.
  - N3 v2 : troisième erreur = « moins de s ans » (sens inversé) plutôt qu'une erreur de carreau déjà couverte.
  - Aucune réponse en intervalle dans ces trois modèles : la règle `range` n'a pas servi.

Contrôles faits par le script sur TOUS les tirages utiles : structure des séries (triées, positives, moyenne
entière), cas voulu réellement réalisé (moyennes et médianes comparées à la main), erreur prévue jamais
égale à la bonne réponse, erreurs jamais confondues entre elles.

Usage : python3 docs/wip/questions/automatismes-lycee-statistiques-neufs.py [dossier]
"""
import json
import os
import sys
from itertools import product

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else 'scripts/questions/automatismes-lycee-statistiques-neufs'
NOEUD_MEDIANE = 'Statistiques > Indicateurs > médiane'
NOEUD_TAUX = 'Proportionnalité > Évolutions > variations en pourcentage'
NOEUD_HISTO = 'Statistiques > Représenter des données > histogrammes'


# =============================================================================================
# Outils
# =============================================================================================

def chaine(pairs, defaut):
    """Chaîne de `{{if}}` : pairs = [(condition, texte), …] ; `defaut` si aucune condition ne convient."""
    s = defaut
    for condition, texte in reversed(pairs):
        s = '{{if:' + condition + '|' + texte + '|' + s + '}}'
    return s


def couleur(contenu):
    return '\\textcolor{{{color:primary.0}}}{' + contenu + '}'


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    attendu = {'status': status}
    if message:
        attendu['expectedErrorMessage'] = message
    if violations:
        attendu['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': attendu, 'answers': [str(a) for a in answers]}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def calc(nom, expression):
    return var(nom, 'eval:' + expression)


def variation(statement, variables, conditions, blanks, steps, hint):
    return {'statement': statement, 'variables': variables, 'conditions': conditions,
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def choix(*options):
    return '```choix\nmelanger: non\n' + '\n'.join('- ' + o for o in options) + '\n```'


def liste(items, ordres, sel):
    """Valeurs dans un ordre d'affichage tiré par la variable `sel` (indice dans `ordres`)."""
    pairs = [(sel + '==' + str(i), ' ; '.join(items[j] for j in o)) for i, o in enumerate(ordres[:-1])]
    return chaine(pairs, ' ; '.join(items[j] for j in ordres[-1]))


def val(nom):
    return '{{' + nom + '}}'


def moyenne_entiere(valeurs):
    return sum(valeurs) % len(valeurs) == 0


def median(valeurs):
    return sorted(valeurs)[len(valeurs) // 2]


# Ordres d'affichage NON triés ; la valeur du milieu affichée n'est jamais la médiane
ORD3 = [(1, 2, 0), (2, 0, 1), (0, 2, 1)]
ORD5 = [(3, 1, 4, 0, 2), (1, 4, 0, 3, 2), (2, 0, 3, 1, 4), (4, 2, 0, 3, 1)]


# =============================================================================================
# N1 v1 : deux séries de 3 valeurs, QCM des quatre phrases
# =============================================================================================

PHRASES = ['Les deux séries ont la même moyenne et la même médiane.',
           'Les deux séries ont la même médiane, mais pas la même moyenne.',
           'Les deux séries ont la même moyenne, mais pas la même médiane.',
           'Les deux séries n\'ont ni la même moyenne, ni la même médiane.']


def serie_b_v1(c, m, u, v, d):
    x1, x2, x3 = m - u, m + v, m + u - v
    y = {0: (x1 - d, x2, x3 + d), 1: (x1, x2, x3 + 3 * d), 2: (x1 - d, x2 + d, x3), 3: (x1, x2 + d, x3 + 2 * d)}[c]
    return (x1, x2, x3), y


def inst1(c, m, u, v, d, pa, pb):
    (x1, x2, x3), (y1, y2, y3) = serie_b_v1(c, m, u, v, d)
    mb = m + (d if c in (1, 3) else 0)
    return {'c': c, 'm': m, 'u': u, 'v': v, 'd': d, 'x1': x1, 'x2': x2, 'x3': x3,
            'y1': y1, 'y2': y2, 'y3': y3, 'mb': mb, 'pa': pa, 'pb': pb}


def controle_v1():
    n = 0
    for c, m, u, v, d in product(range(4), range(11, 17), (6, 7, 8), (-2, -1, 1, 2), (1, 2)):
        a, b = serie_b_v1(c, m, u, v, d)
        assert list(a) == sorted(a) and len(set(a)) == 3 and list(b) == sorted(b), (c, m, u, v, d)
        assert min(a + b) > 0 and sum(a) % 3 == 0 and sum(b) % 3 == 0
        meme_moy = sum(a) == sum(b)
        meme_med = a[1] == b[1]
        assert (meme_moy, meme_med) == {0: (True, True), 1: (False, True), 2: (True, False), 3: (False, False)}[c]
        assert a[1] != m, 'médiane de A = moyenne de A : cas confus'
        n += 1
    print(f'N1 v1 : {n} tirages, le cas tiré est bien réalisé, séries triées positives à moyenne entière')


def v1():
    sel = chaine([('c==' + str(i), PHRASES[i]) for i in range(3)], PHRASES[3])
    stmt = ('Deux élèves ont noté la durée de leur trajet pour venir au collège (en minutes), trois jours de suite.\n\n'
            '- Élève A : $' + liste(['{{x1}}', '{{x2}}', '{{x3}}'], ORD3, 'pa') + '$\n'
            '- Élève B : $' + liste(['{{y1}}', '{{y2}}', '{{y3}}'], ORD3, 'pb') + '$\n\n'
            'Quelle phrase est vraie ?\n\n' + choix(*PHRASES))
    steps = [
        'On range les valeurs de chaque série dans l\'ordre croissant : élève A : ${{x1}} ; {{x2}} ; {{x3}}$ ; '
        'élève B : ${{y1}} ; {{y2}} ; {{y3}}$.',
        '**Médianes** : c\'est la valeur du milieu. Élève A : ${{x2}}$ ; élève B : ${{y2}}$.',
        '**Moyennes** : élève A : $\\dfrac{{{x1}}+{{x2}}+{{x3}}}{3} = {{m}}$ ; '
        'élève B : $\\dfrac{{{y1}}+{{y2}}+{{y3}}}{3} = {{mb}}$.',
        'Conclusion : ' + sel,
    ]
    hint = ('Calcule la moyenne et la médiane de chaque série. Pour la médiane, pense à ranger les valeurs '
            'dans l\'ordre croissant avant de chercher celle du milieu.')
    variables = [var('c', '0..3'), var('m', '11..16'), var('u', '6..8'), var('v', '-2|-1|1|2'), var('d', '1..2'),
                 var('pa', '0..2'), var('pb', '0..2'),
                 calc('x1', 'm-u'), calc('x2', 'm+v'), calc('x3', 'm+u-v'),
                 calc('y1', chaine([('c==0', 'x1-d'), ('c==1', 'x1'), ('c==2', 'x1-d')], 'x1')),
                 calc('y2', chaine([('c==2', 'x2+d'), ('c==3', 'x2+d')], 'x2')),
                 calc('y3', chaine([('c==0', 'x3+d'), ('c==1', 'x3+3*d'), ('c==2', 'x3')], 'x3+2*d')),
                 calc('mb', chaine([('c==1', 'm+d'), ('c==3', 'm+d')], 'm'))]
    return variation(stmt, variables, [], [{'expectedAnswer': '{{c}}'}], steps, hint)


def specs_v1():
    s = []
    draws = {0: (12, 7, 1, 1, 0, 1), 1: (13, 6, -2, 2, 1, 2), 2: (11, 8, 2, 1, 2, 0), 3: (15, 7, -1, 2, 0, 2)}
    resume = ['mêmes moyenne et médiane', 'même médiane seulement', 'même moyenne seulement', 'aucune des deux']
    for c, (m, u, v, d, pa, pb) in draws.items():
        w = inst1(c, m, u, v, d, pa, pb)
        s.append(spec(f'{resume[c]} : phrase {c}', 0, w, 'correct', [c]))
        for faux in range(4):
            if faux != c:
                s.append(spec(f'{resume[c]} : phrase {faux} refusée', 0, w, 'incorrect', [faux]))
    return s


# =============================================================================================
# N1 v2 : deux séries de 5 valeurs, deux cases choix oui / non
# =============================================================================================

def serie_b_v2(a, rm, rd, d):
    a1, a2, a3, a4, a5 = a
    return {(0, 0): (a1 - d, a2, a3, a4, a5 + d),
            (0, 1): (a1 - d, a2, a3 + d, a4, a5),
            (1, 0): (a1, a2, a3, a4, a5 + 5 * d),
            (1, 1): (a1, a2, a3 + d, a4 + d, a5 + 3 * d)}[(rm, rd)]


def serie_a_v2(a1, g1, g2, g3, g4):
    return (a1, a1 + g1, a1 + g1 + g2, a1 + g1 + g2 + g3, a1 + g1 + g2 + g3 + g4)


def tirages_a_v2():
    for a1, g1, g2, g3, g4 in product(range(3, 8), range(1, 5), range(1, 5), range(2, 5), range(1, 5)):
        a = serie_a_v2(a1, g1, g2, g3, g4)
        if sum(a) % 5 == 0 and sum(a) != 5 * a[2]:
            yield (a1, g1, g2, g3, g4), a


def inst2(g, rm, rd, d, pa, pb):
    a = serie_a_v2(*g)
    y = serie_b_v2(a, rm, rd, d)
    w = {'a1': g[0], 'g1': g[1], 'g2': g[2], 'g3': g[3], 'g4': g[4]}
    for j in range(5):
        w['a' + str(j + 1)] = a[j]
        w['y' + str(j + 1)] = y[j]
    w.update({'rm': rm, 'rd': rd, 'd': d, 'ma': sum(a) // 5, 'mb': sum(y) // 5, 'pa': pa, 'pb': pb})
    return w


def controle_v2():
    n = 0
    for g, a in tirages_a_v2():
        for rm, rd, d in product((0, 1), (0, 1), (1, 2)):
            y = serie_b_v2(a, rm, rd, d)
            assert list(y) == sorted(y) and min(y) > 0 and sum(y) % 5 == 0 and y != a, (g, rm, rd, d)
            assert (sum(a) != sum(y)) == (rm == 1) and (a[2] != y[2]) == (rd == 1), (g, rm, rd, d)
            n += 1
    print(f'N1 v2 : {n} tirages, les deux réponses oui / non sont bien celles voulues')


def v2():
    stmt = ('Deux joueurs de basket ont marqué ces nombres de points lors de cinq matchs.\n\n'
            '- Joueur A : $' + liste([val('a' + str(j)) for j in range(1, 6)], ORD5, 'pa') + '$\n'
            '- Joueur B : $' + liste([val('y' + str(j)) for j in range(1, 6)], ORD5, 'pb') + '$\n\n'
            'Les deux séries ont-elles la même moyenne ?\n\n' + choix('oui', 'non') + '\n\n'
            'Les deux séries ont-elles la même médiane ?\n\n' + choix('oui', 'non'))
    steps = [
        'On range les valeurs dans l\'ordre croissant : joueur A : ${{a1}} ; {{a2}} ; {{a3}} ; {{a4}} ; {{a5}}$ ; '
        'joueur B : ${{y1}} ; {{y2}} ; {{y3}} ; {{y4}} ; {{y5}}$.',
        '**Moyennes** : joueur A : $\\dfrac{{{a1}}+{{a2}}+{{a3}}+{{a4}}+{{a5}}}{5} = {{ma}}$ ; '
        'joueur B : $\\dfrac{{{y1}}+{{y2}}+{{y3}}+{{y4}}+{{y5}}}{5} = {{mb}}$. '
        + chaine([('rm==0', '**Même moyenne : oui.**')], '**Même moyenne : non.**'),
        '**Médianes** : avec cinq valeurs, c\'est la troisième. Joueur A : ${{a3}}$ ; joueur B : ${{y3}}$. '
        + chaine([('rd==0', '**Même médiane : oui.**')], '**Même médiane : non.**'),
    ]
    hint = ('Calcule la moyenne de chaque série, puis sa médiane. Pour la médiane, range d\'abord les cinq '
            'valeurs dans l\'ordre croissant : c\'est la troisième.')
    c = {'rm0rd0': 'rm==0 and rd==0', 'rm0rd1': 'rm==0 and rd==1', 'rm1rd0': 'rm==1 and rd==0'}
    variables = [var('a1', '3..7'), var('g1', '1..4'), var('g2', '1..4'), var('g3', '2..4'), var('g4', '1..4'),
                 var('rm', '0..1'), var('rd', '0..1'), var('d', '1..2'), var('pa', '0..3'), var('pb', '0..3'),
                 calc('a2', 'a1+g1'), calc('a3', 'a2+g2'), calc('a4', 'a3+g3'), calc('a5', 'a4+g4'),
                 calc('y1', chaine([('rm==0', 'a1-d')], 'a1')),
                 calc('y2', 'a2'),
                 calc('y3', chaine([('rd==1', 'a3+d')], 'a3')),
                 calc('y4', chaine([('rm==1 and rd==1', 'a4+d')], 'a4')),
                 calc('y5', chaine([(c['rm0rd0'], 'a5+d'), (c['rm0rd1'], 'a5'), (c['rm1rd0'], 'a5+5*d')], 'a5+3*d')),
                 calc('ma', '(a1+a2+a3+a4+a5)/5'),
                 calc('mb', 'ma+' + chaine([('rm==1', 'd')], '0'))]
    conditions = ['(a1+a2+a3+a4+a5) % 5 == 0', '(a1+a2+a3+a4+a5) != 5*a3']
    return variation(stmt, variables, conditions, [{'expectedAnswer': '{{rm}}'}, {'expectedAnswer': '{{rd}}'}],
                     steps, hint)


def specs_v2():
    s = []
    cas = {(0, 0): 'mêmes moyenne et médiane', (0, 1): 'même moyenne seulement',
           (1, 0): 'même médiane seulement', (1, 1): 'aucune des deux'}
    tir = list(tirages_a_v2())
    choix_g = {(0, 0): tir[0][0], (0, 1): tir[len(tir) // 3][0], (1, 0): tir[len(tir) // 2][0], (1, 1): tir[-1][0]}
    for (rm, rd), g in choix_g.items():
        w = inst2(g, rm, rd, 1 + (rm + rd) % 2, rm + rd, (2 * rm + rd) % 4)
        s.append(spec(f'{cas[(rm, rd)]} : non / oui bons', 1, w, 'correct', [rm, rd]))
        s.append(spec(f'{cas[(rm, rd)]} : moyenne inversée refusée', 1, w, 'incorrect', [1 - rm, rd]))
        s.append(spec(f'{cas[(rm, rd)]} : médiane inversée refusée', 1, w, 'incorrect', [rm, 1 - rd]))
    s.append(spec('Médiane prise sans trier ou confondue avec la moyenne : les deux inversées', 1,
                  inst2(choix_g[(1, 0)], 1, 0, 1, 0, 0), 'incorrect', [0, 1]))
    return s


# =============================================================================================
# N1 v3 : valeur manquante qui donne la même moyenne, puis médiane
# =============================================================================================

def serie_b_v3(a, rd, d):
    a1, a2, a3, a4, a5 = a
    return (a1 - d, a2, a3, a4, a5 + d) if rd == 0 else (a1 - d, a2, a3 + d, a4, a5)


def tirages_v3():
    for a1, g1, g2, g3, g4 in product(range(4, 9), range(1, 5), range(1, 5), range(2, 5), range(1, 5)):
        a = serie_a_v2(a1, g1, g2, g3, g4)
        if sum(a) % 5 == 0 and sum(a) != 5 * a[2]:
            yield (a1, g1, g2, g3, g4), a


def cache_v3(rd, hq):
    """Indice (0 à 4) de la valeur effacée : en bas (0) ; sinon en haut (4) si médianes égales, au milieu (2) sinon."""
    return 0 if hq == 0 else (4 if rd == 0 else 2)


def conditions_v3(a, y, hi):
    m, x = sum(a) // 5, y[hi]
    return x != m and x != 2 * m and a[0] != x - m and a[0] != x


def inst3(g, rd, hq, d, pa, pb):
    a = serie_a_v2(*g)
    y = serie_b_v3(a, rd, d)
    w = {'a1': g[0], 'g1': g[1], 'g2': g[2], 'g3': g[3], 'g4': g[4]}
    for j in range(5):
        w['a' + str(j + 1)] = a[j]
        w['y' + str(j + 1)] = y[j]
    hi = cache_v3(rd, hq)
    w.update({'rd': rd, 'hq': hq, 'hi': hi + 1, 'd': d, 'm': sum(a) // 5, 'xv': y[hi], 's4': sum(y) - y[hi],
              'pa': pa, 'pb': pb})
    return w


def erreurs_v3(a, y, hi):
    m = sum(a) // 5
    return {'moyenne': m, 'quatre': y[hi] - m, 'premiere': a[0]}


def controle_v3():
    n = ecartes = 0
    positions = {0: 0, 2: 0, 4: 0}
    for g, a in tirages_v3():
        for rd, hq, d in product((0, 1), (0, 1), (1, 2)):
            y = serie_b_v3(a, rd, d)
            assert list(y) == sorted(y) and min(y) > 0 and sum(y) == sum(a), (g, rd, d)
            assert (a[2] != y[2]) == (rd == 1)
            hi = cache_v3(rd, hq)
            x = y[hi]
            valeurs = [x] + list(erreurs_v3(a, y, hi).values())
            if not conditions_v3(a, y, hi):
                ecartes += 1
                continue
            assert len(set(valeurs)) == 4, (g, rd, hq, d, valeurs)
            positions[hi] += 1
            n += 1
    print(f'N1 v3 : {n} tirages gardés ({ecartes} écartés par les conditions), valeur effacée en bas / au milieu / '
          f'en haut : {positions[0]} / {positions[2]} / {positions[4]}, trois erreurs distinctes de la bonne réponse')


def v3():
    stmt = ('Deux élèves ont noté le nombre de pages lues pendant cinq jours (séries A et B). Dans la série B, '
            'un des nombres est effacé.\n\n'
            '- Série A : $' + liste([val('a' + str(j)) for j in range(1, 6)], ORD5, 'pa') + '$ ; sa moyenne est ${{m}}$.\n'
            '- Série B : $' + liste([chaine([('hi==' + str(j), 'x')], val('y' + str(j))) for j in range(1, 6)], ORD5, 'pb') + '$.\n\n'
            'La série B a la même moyenne que la série A. Quelle est la valeur effacée ?\n\n$x = ?$\n\n'
            'Les deux séries ont-elles la même médiane ?\n\n' + choix('oui', 'non'))
    connues = chaine([('hi==' + str(h), '+'.join(val('y' + str(j)) for j in range(1, 6) if j != h))
                      for h in range(1, 5)], '+'.join(val('y' + str(j)) for j in range(1, 5)))
    steps = [
        'La série A compte 5 valeurs et sa moyenne est ${{m}}$ : la somme des valeurs vaut '
        '$5 \\times {{m}} = {{eval:5*m}}$. La série B a la même moyenne et le même nombre de valeurs : sa somme vaut aussi ${{eval:5*m}}$.',
        'Les quatre valeurs connues de B ont pour somme $' + connues + ' = {{s4}}$, donc '
        '$$x = {{eval:5*m}} - {{s4}} = ' + couleur('{{xv}}') + '$$',
        'On range B : ${{y1}} ; {{y2}} ; {{y3}} ; {{y4}} ; {{y5}}$. La médiane de B est la troisième valeur, '
        '${{y3}}$ ; celle de A est ${{a3}}$ (A rangée : ${{a1}} ; {{a2}} ; {{a3}} ; {{a4}} ; {{a5}}$). '
        + chaine([('rd==0', '**Même médiane : oui.**')], '**Même médiane : non.**'),
    ]
    hint = ('La moyenne multipliée par le nombre de valeurs donne la somme de toutes les valeurs. Une fois la valeur '
            'effacée retrouvée, range la série B pour trouver sa médiane.')
    erreurs = [
        {'answer': '{{m}}',
         'message': 'Tu as répondu la moyenne elle-même : la valeur effacée n\'est pas la moyenne, c\'est la somme des cinq '
                    'valeurs qui doit valoir cinq fois la moyenne.',
         'label': 'Moyenne donnée'},
        {'answer': '{{eval:xv-m}}',
         'message': 'Tu as multiplié la moyenne par 4, mais la série compte 5 valeurs : la somme des valeurs doit '
                    'valoir 5 fois la moyenne.',
         'label': 'Multiplié par 4'},
        {'answer': '{{a1}}',
         'message': 'Tu as repris la première valeur de la série A : la série B est différente, c\'est la '
                    'somme des valeurs qui doit être la même.',
         'label': 'Valeur de la série A'},
    ]
    variables = [var('a1', '4..8'), var('g1', '1..4'), var('g2', '1..4'), var('g3', '2..4'), var('g4', '1..4'),
                 var('rd', '0..1'), var('d', '1..2'), var('pa', '0..3'), var('pb', '0..3'),
                 calc('a2', 'a1+g1'), calc('a3', 'a2+g2'), calc('a4', 'a3+g3'), calc('a5', 'a4+g4'),
                 calc('m', '(a1+a2+a3+a4+a5)/5'),
                 calc('y1', 'a1-d'), calc('y2', 'a2'),
                 calc('y3', chaine([('rd==1', 'a3+d')], 'a3')),
                 calc('y4', 'a4'),
                 calc('y5', chaine([('rd==0', 'a5+d')], 'a5')),
                 var('hq', '0..1'),
                 calc('hi', chaine([('hq==0', '1'), ('rd==0', '5')], '3')),
                 calc('xv', chaine([('hi==1', 'y1'), ('hi==5', 'y5')], 'y3')),
                 calc('s4', '5*m-xv')]
    conditions = ['(a1+a2+a3+a4+a5) % 5 == 0', '(a1+a2+a3+a4+a5) != 5*a3', 'xv != m', 'xv != 2*m', 'a1 != xv-m', 'a1 != xv']
    return variation(stmt, variables, conditions,
                     [{'expectedAnswer': '{{xv}}', 'expectedErrors': erreurs}, {'expectedAnswer': '{{rd}}'}],
                     steps, hint)


MSG_V3 = ['Tu as répondu la moyenne elle-même : la valeur effacée n\'est pas la moyenne, c\'est la somme des cinq '
          'valeurs qui doit valoir cinq fois la moyenne.',
          'Tu as multiplié la moyenne par 4, mais la série compte 5 valeurs : la somme des valeurs doit '
          'valoir 5 fois la moyenne.',
          'Tu as repris la première valeur de la série A : la série B est différente, c\'est la '
          'somme des valeurs qui doit être la même.']


def specs_v3():
    s = []
    tir = list(tirages_v3())
    lieu = {0: 'en bas', 2: 'au milieu', 4: 'en haut'}
    for k, (rd, hq, d, pa, pb) in enumerate([(0, 0, 1, 0, 1), (1, 1, 2, 1, 2), (0, 1, 2, 2, 3), (1, 0, 1, 3, 0)]):
        j = k * 7 + 3
        while True:
            g, a = tir[j % len(tir)]
            y = serie_b_v3(a, rd, d)
            if conditions_v3(a, y, cache_v3(rd, hq)):
                break
            j += 1
        w = inst3(g, rd, hq, d, pa, pb)
        x = w['xv']
        s.append(spec(f'x = {x} effacé {lieu[cache_v3(rd, hq)]}, médiane ' + ('égale' if rd == 0 else 'différente'), 2, w, 'correct', [x, rd]))
        s.append(spec('x juste, médiane : mauvaise réponse refusée', 2, w, 'incorrect', [x, 1 - rd]))
    j = 5
    while True:
        g, a = tir[j]
        y = serie_b_v3(a, 0, 1)
        if conditions_v3(a, y, 4):
            break
        j += 1
    w = inst3(g, 0, 1, 1, 1, 0)
    er = erreurs_v3(a, y, 4)
    s.append(spec('x écrit avec un zéro inutile (x,0) : bonne valeur, forme non optimale', 2, w, 'unoptimal_form', [str(y[4]) + '{,}0', 0], violations=['zeros']))
    s.append(spec('Erreur : moyenne donnée', 2, w, 'incorrect', [er['moyenne'], 0], MSG_V3[0]))
    s.append(spec('Erreur : moyenne multipliée par 4', 2, w, 'incorrect', [er['quatre'], 0], MSG_V3[1]))
    s.append(spec('Erreur : première valeur de A', 2, w, 'incorrect', [er['premiere'], 0], MSG_V3[2]))
    return s


# =============================================================================================
# N2 : taux d'évolution lu sur un graphique
# =============================================================================================

def courbe(fenetre_y, noms):
    """Bloc courbe de 9 points (année, taux = t_j / 2) ; `noms` : variables des demi-pourcents."""
    pts = ' ; '.join('({{eval:Y0+' + str(j) + '}} ; {{eval:' + noms[j] + '/2;d}})' for j in range(9))
    return ('```courbe\nx: {{eval:Y0-1}} ; {{eval:Y0+9}}\ny: ' + fenetre_y + '\ngrille: 1 ; 0.5\n'
            'axes: x = Année ; y = Taux d\'évolution (%)\ntaille: grande\n'
            'description: Taux d\'évolution annuel, en pourcentage, de {{Y0}} à {{eval:Y0+8}}.\n'
            'données: ' + pts + '\n```')


def selection(sel, position, noms):
    """Nom de la variable `noms[position]`, choisi par la variable `sel` (valeurs 0..8)."""
    return chaine([(sel + '==' + str(j), noms[j]) for j in range(8)], noms[8])


T = ['t' + str(j) for j in range(9)]


# ---- v1 : année marquée -------------------------------------------------------------------

def tir_v1():
    for k in range(1, 8):
        yield k


def abs_dm(t):
    return abs(t) / 2


def fmt(x):
    """Demi-pourcent -> texte décimal comme `;d` (3.5, 2)."""
    return str(int(x)) if x == int(x) else str(x)


def controle_n2v1():
    n = 0
    # le tirage des t_j est libre ; on énumère les triplets (précédent, courant, suivant)
    for rp, r0, rn in product(range(-4, 9), repeat=3):
        if r0 == 0 or rp * rp == r0 * r0 or rn * rn == r0 * r0 or rp * rp == rn * rn:
            continue
        bonne = abs(r0) / 2
        erreurs = [-abs(r0) / 2, abs(rp) / 2, abs(rn) / 2]
        assert all(e != bonne for e in erreurs) and len(set(erreurs)) == 3, (rp, r0, rn)
        n += 1
    print(f'N2 v1 : {n} triplets de taux admis, trois erreurs distinctes de la bonne réponse et entre elles')


def n2v1():
    stmt = ('Le graphique donne le taux d\'évolution annuel de la population d\'une ville : chaque point '
            'compare la population d\'une année à celle de l\'année précédente.\n\n'
            + courbe('-3 ; 5', T) + '\n\n'
            'Entre {{eval:Y0+k-1}} et {{eval:Y0+k}}, la population a-t-elle augmenté ou diminué ?\n\n'
            + choix('Elle a augmenté.', 'Elle a diminué.') + '\n\n'
            'De combien de pour cent ?\n\n$?$ %')
    steps = [
        'Le point de {{eval:Y0+k}} donne le taux d\'évolution de la population entre {{eval:Y0+k-1}} et {{eval:Y0+k}} : '
        '$$t = {{eval:r0/2;d}}~\\%$$',
        chaine([('r0>0', 'Le taux est **positif** : la population **a augmenté**, de $' + couleur('{{eval:abs(r0)/2;d}}~\\%') + '$.')],
               'Le taux est **négatif** : la population **a diminué**, de $' + couleur('{{eval:abs(r0)/2;d}}~\\%') + '$ '
               '(on dit « diminue de », sans écrire le signe moins).'),
    ]
    hint = ('Le point de l\'année donne le taux entre l\'année précédente et cette année. Son signe dit si la '
            'population augmente ou diminue ; le sens se dit avec « augmente » ou « diminue », pas avec le signe.')
    erreurs = [
        {'answer': '-{{eval:abs(r0)/2;d}}',
         'message': 'Tu as écrit le signe : on dit déjà « augmente » ou « diminue », le pourcentage s\'écrit '
                    'sans signe.',
         'label': 'Signe gardé'},
        {'answer': '{{eval:abs(rp)/2;d}}',
         'message': 'Tu as lu le point de l\'année d\'avant : le taux d\'une année se lit sur le point de cette '
                    'année.',
         'label': 'Année précédente lue'},
        {'answer': '{{eval:abs(rn)/2;d}}',
         'message': 'Tu as lu le point de l\'année d\'après : le taux d\'une année se lit sur le point de cette '
                    'année.',
         'label': 'Année suivante lue'},
    ]
    variables = [var('Y0', '2012..2016'), var('k', '1..7')] + [var(t, '-4..8') for t in T] + [
        calc('r0', selection('k', 0, T)),
        calc('rp', chaine([('k==' + str(j), 't' + str(j - 1)) for j in range(1, 7)], 't6')),
        calc('rn', chaine([('k==' + str(j), 't' + str(j + 1)) for j in range(1, 7)], 't8'))]
    conditions = ['r0 != 0', 'rp*rp != r0*r0', 'rn*rn != r0*r0', 'rp*rp != rn*rn']
    blanks = [{'expectedAnswer': '{{if:r0>0|0|1}}'},
              {'expectedAnswer': '{{eval:abs(r0)/2;d}}', 'expectedErrors': erreurs}]
    return variation(stmt, variables, conditions, blanks, steps, hint)


def inst_n2v1(Y0, k, t):
    w = {'Y0': Y0, 'k': k}
    for j in range(9):
        w['t' + str(j)] = t[j]
    w.update({'r0': t[k], 'rp': t[k - 1], 'rn': t[k + 1]})
    return w


MSG_N2V1 = ['Tu as écrit le signe : on dit déjà « augmente » ou « diminue », le pourcentage s\'écrit '
            'sans signe.',
            'Tu as lu le point de l\'année d\'avant : le taux d\'une année se lit sur le point de cette '
            'année.',
            'Tu as lu le point de l\'année d\'après : le taux d\'une année se lit sur le point de cette '
            'année.']


def specs_n2v1():
    s = []
    sens = lambda r: 0 if r > 0 else 1
    cas = [(2014, 3, (1, 3, -2, -3, 4, 5, 6, 2, 7)),    # r0 = -3 : diminue de 1,5
           (2012, 1, (4, 3, 5, -1, 2, 6, 0, 8, -2)),    # r0 = 3 : augmente de 1,5
           (2016, 5, (2, 5, 6, 7, 1, -4, -2, 3, 5)),    # r0 = -4 : diminue de 2
           (2013, 7, (0, 1, 2, 3, 4, 5, 6, 8, 4))]      # r0 = 8 : augmente de 4
    for Y0, k, t in cas:
        w = inst_n2v1(Y0, k, t)
        r = t[k]
        bonne = fmt(abs(r) / 2)
        s.append(spec(f'{Y0 + k} : ' + ('augmente' if r > 0 else 'diminue') + f' de {bonne} %', 0, w, 'correct',
                      [sens(r), bonne.replace('.', '{,}')]))
        s.append(spec(f'{Y0 + k} : mauvais sens refusé', 0, w, 'incorrect', [1 - sens(r), bonne]))
    w = inst_n2v1(*cas[0])
    r, rp, rn = cas[0][2][3], cas[0][2][2], cas[0][2][4]
    s.append(spec('Écriture « 1.5 » (point décimal) : acceptée', 0, w, 'correct', [1, '1.5']))
    s.append(spec('Écriture fraction 3/2 : forme refusée (un décimal est attendu)', 0, w, 'bad_form', [1, '\\frac{3}{2}'], violations=['form']))
    s.append(spec('Erreur : signe gardé (−1,5)', 0, w, 'incorrect', [1, '-1{,}5'], MSG_N2V1[0]))
    s.append(spec('Erreur : année précédente lue (1)', 0, w, 'incorrect', [1, fmt(abs(rp) / 2)], MSG_N2V1[1]))
    s.append(spec('Erreur : année suivante lue (2)', 0, w, 'incorrect', [1, fmt(abs(rn) / 2)], MSG_N2V1[2]))
    return s


# ---- v2 : la baisse la plus forte ---------------------------------------------------------

def controle_n2v2():
    n = 0
    for p, q in product(range(1, 8), range(9)):
        if (q - p) ** 2 <= 1:
            continue
        annees = [p, q, p - 1, p + 1]
        assert len(set(annees)) == 4 and all(0 <= a <= 8 for a in annees), (p, q)
        n += 1
    print(f'N2 v2 : {n} couples (p, q) admis, trois erreurs d\'année distinctes de la bonne réponse et entre elles')


def n2v2():
    cases = [(str(j), 'p==' + str(j)) for j in range(9)]
    def tj(j):
        return '{{if:p==' + str(j) + '|mn|{{if:q==' + str(j) + '|mx|u' + str(j) + '}}}}'
    stmt = ('Le graphique donne le taux d\'évolution annuel du prix d\'un forfait : chaque point compare le prix '
            'd\'une année à celui de l\'année précédente.\n\n'
            + courbe('-3 ; 5', ['t' + str(j) for j in range(9)]) + '\n\n'
            'En quelle année la baisse du prix a-t-elle été la plus forte ?\n\n$?$')
    steps = [
        'Une baisse correspond à un taux **négatif** : on cherche le point le plus **bas**, sous l\'axe des abscisses.',
        'Le point le plus bas est celui de {{eval:Y0+p}}, avec un taux de ${{eval:mn/2;d}}~\\%$ : '
        'la plus forte baisse a eu lieu en $' + couleur('{{eval:Y0+p}}') + '$.',
    ]
    hint = ('Une baisse correspond à un taux négatif. Parmi les points sous l\'axe, le plus bas est celui où le '
            'prix a le plus baissé.')
    erreurs = [
        {'answer': '{{eval:Y0+q}}',
         'message': 'Tu as pris le point le plus haut : on cherche la plus forte baisse, donc le point le plus bas.',
         'label': 'Point le plus haut'},
        {'answer': '{{eval:Y0+p-1}}',
         'message': 'Tu as donné l\'année d\'avant : relis l\'année qui est sous le point le plus bas.',
         'label': 'Année d\'avant'},
        {'answer': '{{eval:Y0+p+1}}',
         'message': 'Tu as donné l\'année d\'après : relis l\'année qui est sous le point le plus bas.',
         'label': 'Année d\'après'},
    ]
    variables = [var('Y0', '2012..2016'), var('p', '1..7'), var('q', '0..8'), var('mn', '-4..-2'),
                 var('mx', '6..8')] + [var('u' + str(j), '-1..5') for j in range(9)] + [
        calc('t' + str(j), chaine([('p==' + str(j), 'mn'), ('q==' + str(j), 'mx')], 'u' + str(j))) for j in range(9)]
    conditions = ['(q-p)*(q-p) > 1']
    return variation(stmt, variables, conditions,
                     [{'expectedAnswer': '{{eval:Y0+p}}', 'expectedErrors': erreurs}], steps, hint)


def inst_n2v2(Y0, p, q, mn, mx, u):
    w = {'Y0': Y0, 'p': p, 'q': q, 'mn': mn, 'mx': mx}
    for j in range(9):
        w['u' + str(j)] = u[j]
        w['t' + str(j)] = mn if j == p else mx if j == q else u[j]
    return w


MSG_N2V2 = ['Tu as pris le point le plus haut : on cherche la plus forte baisse, donc le point le plus bas.',
            'Tu as donné l\'année d\'avant : relis l\'année qui est sous le point le plus bas.',
            'Tu as donné l\'année d\'après : relis l\'année qui est sous le point le plus bas.']


def specs_n2v2():
    s = []
    cas = [(2014, 4, 1, -3, 7, (0, 1, 2, 3, 4, 5, 3, 2, 1)),
           (2012, 1, 6, -2, 8, (2, 3, 4, 0, 1, -1, 5, 2, 0)),
           (2016, 7, 3, -4, 6, (5, -1, 0, 4, 2, 1, 3, 2, 4))]
    for Y0, p, q, mn, mx, u in cas:
        w = inst_n2v2(Y0, p, q, mn, mx, u)
        s.append(spec(f'plus forte baisse en {Y0 + p}', 1, w, 'correct', [Y0 + p]))
    Y0, p, q, mn, mx, u = cas[0]
    w = inst_n2v2(*cas[0])
    s.append(spec('Erreur : année du point le plus haut', 1, w, 'incorrect', [Y0 + q], MSG_N2V2[0]))
    s.append(spec('Erreur : année d\'avant', 1, w, 'incorrect', [Y0 + p - 1], MSG_N2V2[1]))
    s.append(spec('Erreur : année d\'après', 1, w, 'incorrect', [Y0 + p + 1], MSG_N2V2[2]))
    s.append(spec('Le taux (-1,5) écrit à la place de l\'année : refusé', 1, w, 'incorrect', ['-1{,}5']))
    return s


# ---- v3 : taux qui baissent mais restent positifs -------------------------------------------

OPT_V3 = ['Il augmente chaque année, mais de moins en moins vite.',
          'Il diminue chaque année.',
          'Il diminue, puis il augmente.',
          'On ne peut pas savoir sans connaître sa valeur de départ.']


def controle_n2v3():
    n = 0
    for sc, b, g, h in product((0, 1), (1, 2, 3), (1, 2), (1, 2)):
        s3, s2, s1 = b, b + g, b + g + h
        r = (s1, s2, s3) if sc == 0 else (-s1, -s2, -s3)
        assert (r[0] > r[1] > r[2] > 0) if sc == 0 else (r[0] < r[1] < r[2] < 0), r
        assert all(-8 <= x <= 8 for x in r) and all(abs(x) / 2 <= 3.5 for x in r)
        n += 1
    print(f'N2 v3 : {n} tirages, trois taux consécutifs de même signe, qui baissent (cas 0) ou montent (cas 1)')


def n2v3():
    stmt = ('Le graphique donne le taux d\'évolution annuel du nombre d\'abonnés d\'un club : chaque point '
            'compare le nombre d\'abonnés d\'une année à celui de l\'année précédente.\n\n'
            + courbe('-4 ; 5', T) + '\n\n'
            'Entre {{eval:Y0+k-1}} et {{eval:Y0+k+2}}, que fait le nombre d\'abonnés ?\n\n' + choix(*OPT_V3))
    steps = [
        'On lit les taux des trois années : {{eval:Y0+k}} : ${{eval:ra/2;d}}~\\%$ ; {{eval:Y0+k+1}} : ${{eval:rb/2;d}}~\\%$ ; '
        '{{eval:Y0+k+2}} : ${{eval:rc/2;d}}~\\%$.',
        chaine([('sc==0', 'Ces trois taux sont **positifs** : chaque année, le nombre d\'abonnés **augmente**. Le taux '
                          'baisse, donc il augmente de moins en moins vite, mais il augmente toujours : '
                          '**' + OPT_V3[0] + '**')],
               'Ces trois taux sont **négatifs** : chaque année, le nombre d\'abonnés **diminue**. Le taux monte, '
               'donc il diminue de moins en moins vite, mais il diminue toujours : **' + OPT_V3[1] + '**'),
    ]
    hint = ('Un taux d\'évolution compare une année à la précédente : demande-toi ce que dit son signe, avant de '
            'regarder si la courbe monte ou descend.')
    positions = [calc('t' + str(j), chaine([('k==' + str(j), 'ra'), ('k==' + str(j - 1), 'rb'), ('k==' + str(j - 2), 'rc')],
                                          'u' + str(j))) for j in range(9)]
    variables = [var('Y0', '2012..2016'), var('k', '1..6'), var('sc', '0..1'), var('b', '1..3'), var('g', '1..2'),
                 var('h', '1..2')] + [var('u' + str(j), '-4..8') for j in range(9)] + [
        calc('ra', chaine([('sc==0', 'b+g+h')], '-(b+g+h)')),
        calc('rb', chaine([('sc==0', 'b+g')], '-(b+g)')),
        calc('rc', chaine([('sc==0', 'b')], '-b'))] + positions
    return variation(stmt, variables, [], [{'expectedAnswer': '{{sc}}'}], steps, hint)


def inst_n2v3(Y0, k, sc, b, g, h, u):
    s3, s2, s1 = b, b + g, b + g + h
    ra, rb, rc = (s1, s2, s3) if sc == 0 else (-s1, -s2, -s3)
    w = {'Y0': Y0, 'k': k, 'sc': sc, 'b': b, 'g': g, 'h': h}
    for j in range(9):
        w['u' + str(j)] = u[j]
        w['t' + str(j)] = ra if k == j else rb if k == j - 1 else rc if k == j - 2 else u[j]
    w.update({'ra': ra, 'rb': rb, 'rc': rc})
    return w


def specs_n2v3():
    s = []
    u = (2, -1, 3, 0, 5, -2, 4, 1, 6)
    for Y0, k, sc, b, g, h in [(2014, 2, 0, 1, 1, 1), (2012, 6, 0, 3, 2, 1), (2015, 1, 1, 2, 1, 2), (2016, 4, 1, 1, 2, 2)]:
        w = inst_n2v3(Y0, k, sc, b, g, h, u)
        nom = 'taux positifs qui baissent' if sc == 0 else 'taux négatifs qui montent'
        s.append(spec(f'{nom} : phrase {sc}', 2, w, 'correct', [sc]))
        for faux in range(4):
            if faux != sc:
                s.append(spec(f'{nom} : phrase {faux} refusée', 2, w, 'incorrect', [faux]))
    return s


# =============================================================================================
# N3 : histogramme à classes inégales
# =============================================================================================

SCHEMAS = [(0, 10, 20, 40, 60, 90), (0, 10, 30, 50, 60, 80), (0, 20, 30, 40, 60, 90)]
VALEURS_V = (10, 20, 25, 50)


def bornes(sc):
    return SCHEMAS[sc]


def largeurs(sc):
    b = bornes(sc)
    return [b[j + 1] - b[j] for j in range(5)]


def aires(sc, hauteurs):
    return [hauteurs[j] * largeurs(sc)[j] // 10 for j in range(5)]


def histogramme():
    lignes = '\n'.join('[{{b' + str(j - 1) + '}} ; {{b' + str(j) + '}}[ = {{n' + str(j) + '}}' for j in range(1, 6))
    return ('```histogramme\naxes: Âge (en années) ;\n' + lignes + '\nlégende: 1 carreau = {{V}} habitants\n'
            'description: Histogramme des âges des habitants d\'un village, classes de largeurs différentes ; '
            'l\'aire de chaque rectangle est proportionnelle au nombre d\'habitants.\ntaille: grande\n```')


def vars_histo():
    v = [var('sc', '0..2'), var('V', '10|20|25|50')] + [var('H' + str(j), '1..6') for j in range(1, 6)]
    for j in range(6):
        v.append(calc('b' + str(j), chaine([('sc==0', str(SCHEMAS[0][j])), ('sc==1', str(SCHEMAS[1][j]))],
                                           str(SCHEMAS[2][j]))))
    for j in range(1, 6):
        v.append(calc('w' + str(j), 'b' + str(j) + '-b' + str(j - 1)))
        v.append(calc('A' + str(j), 'H' + str(j) + '*w' + str(j) + '/10'))
        v.append(calc('n' + str(j), 'A' + str(j) + '*V'))
    return v


def inst_histo(sc, V, H):
    w = {'sc': sc, 'V': V}
    b = bornes(sc)
    ar = aires(sc, H)
    for j in range(5):
        w['H' + str(j + 1)] = H[j]
        w['w' + str(j + 1)] = largeurs(sc)[j]
        w['A' + str(j + 1)] = ar[j]
        w['n' + str(j + 1)] = ar[j] * V
    for j in range(6):
        w['b' + str(j)] = b[j]
    return w


def conditions_n3v2(sc, V, H, ks):
    """Les `conditions` du modèle N3 v2, évaluées en Python (mêmes variables Tc, Th, Tm)."""
    ar = aires(sc, H)
    Tc, Th, Tm = sum(ar[ks:]), sum(H[ks:]), sum(ar[:ks])
    return Tc != Th and Tc != Tm and Th != Tm and Th * V != Tc and Tc != Tm * V


def controle_n3():
    n1 = n2 = ecartes = 0
    for sc in range(3):
        assert all(x % 10 == 0 for x in largeurs(sc)) and 10 in largeurs(sc)
        for V, H in product(VALEURS_V, product(range(1, 7), repeat=5)):
            ar = aires(sc, H)
            for cl in range(5):
                if largeurs(sc)[cl] < 20:
                    continue
                bonne = ar[cl] * V
                err = [H[cl] * V, ar[cl], H[cl]]
                assert len({bonne, *err}) == 4, (sc, V, H, cl)
                n1 += 1
            for ks in (1, 2, 3):          # classes 2..5, 3..5, 4..5 (indices 0-based : ks..4)
                bonne = sum(ar[ks:]) * V
                err = [sum(H[ks:]) * V, sum(ar[ks:]), sum(ar[:ks]) * V]
                if len({bonne, *err}) < 4:      # tirage écarté par les `conditions` du modèle
                    ecartes += 1
                    assert not conditions_n3v2(sc, V, H, ks), (sc, V, H, ks)
                    continue
                assert conditions_n3v2(sc, V, H, ks), (sc, V, H, ks)
                n2 += 1
    print(f'N3 v1 : {n1} tirages, v2 : {n2} tirages gardés ({ecartes} écartés par les conditions), '
          'trois erreurs distinctes de la bonne réponse et entre elles')


def n3v1():
    stmt = ('Voici l\'histogramme des âges des habitants d\'un village. Les classes n\'ont pas toutes la même '
            'largeur : c\'est l\'**aire** des rectangles qui est proportionnelle au nombre d\'habitants.\n\n'
            + histogramme() + '\n\n'
            'Combien d\'habitants ont entre {{eval:' + chaine([('cl==' + str(j), 'b' + str(j - 1)) for j in range(1, 5)], 'b4')
            + '}} et {{eval:' + chaine([('cl==' + str(j), 'b' + str(j)) for j in range(1, 5)], 'b5')
            + '}} ans (la borne de droite exclue) ?\n\n$?$ habitants')
    steps = [
        'Les classes n\'ont pas la même largeur : on compte les **carreaux** de l\'aire du rectangle. Un carreau '
        'représente ${{V}}$ habitants.',
        'Le rectangle de la classe $[{{eval:' + chaine([('cl==' + str(j), 'b' + str(j - 1)) for j in range(1, 5)], 'b4')
        + '}} ; {{eval:' + chaine([('cl==' + str(j), 'b' + str(j)) for j in range(1, 5)], 'b5')
        + '}}[$ a une largeur de ${{wc}}$ ans, soit ${{eval:wc/10}}$ carreaux, et une hauteur de ${{Hc}}$ carreaux : '
        'il contient ${{eval:wc/10}} \\times {{Hc}} = {{Ac}}$ carreaux.',
        'Chaque carreau représente ${{V}}$ habitants : $${{Ac}} \\times {{V}} = ' + couleur('{{eval:Ac*V}}') + '$$',
    ]
    hint = ('Le nombre d\'habitants n\'est pas la hauteur du rectangle : il faut tenir compte de sa largeur. '
            'Compte les carreaux du rectangle, puis regarde ce que vaut un carreau.')
    erreurs = [
        {'answer': '{{eval:Hc*V}}',
         'message': 'Tu as oublié la largeur du rectangle : avec des classes de largeurs différentes, on compte '
                    'tous les carreaux du rectangle, pas seulement sa hauteur.',
         'label': 'Largeur oubliée'},
        {'answer': '{{Ac}}',
         'message': 'Tu as bien compté les carreaux du rectangle, mais chaque carreau représente plusieurs '
                    'habitants : relis la légende.',
         'label': 'Carreau compté pour 1'},
        {'answer': '{{Hc}}',
         'message': 'Tu as lu la hauteur du rectangle comme un nombre d\'habitants : la hauteur est un nombre de '
                    'carreaux, et la largeur compte aussi.',
         'label': 'Hauteur lue comme effectif'},
    ]
    sel = lambda pref: chaine([('cl==' + str(j), pref + str(j)) for j in range(1, 5)], pref + '5')
    variables = vars_histo() + [var('cl', '1..5'), calc('wc', sel('w')), calc('Hc', sel('H')), calc('Ac', sel('A'))]
    return variation(stmt, variables, ['wc >= 20'],
                     [{'expectedAnswer': '{{eval:Ac*V}}', 'expectedErrors': erreurs}], steps, hint)


def inst_n3v1(sc, V, H, cl):
    w = inst_histo(sc, V, H)
    w.update({'cl': cl, 'wc': w['w' + str(cl)], 'Hc': w['H' + str(cl)], 'Ac': w['A' + str(cl)]})
    return w


MSG_N3V1 = ['Tu as oublié la largeur du rectangle : avec des classes de largeurs différentes, on compte '
            'tous les carreaux du rectangle, pas seulement sa hauteur.',
            'Tu as bien compté les carreaux du rectangle, mais chaque carreau représente plusieurs '
            'habitants : relis la légende.',
            'Tu as lu la hauteur du rectangle comme un nombre d\'habitants : la hauteur est un nombre de '
            'carreaux, et la largeur compte aussi.']


def specs_n3v1():
    s = []
    cas = [(0, 20, (2, 3, 4, 2, 1), 3), (1, 50, (1, 2, 3, 4, 2), 5), (2, 10, (3, 4, 2, 5, 1), 1), (0, 25, (4, 1, 2, 3, 2), 4)]
    for sc, V, H, cl in cas:
        w = inst_n3v1(sc, V, H, cl)
        s.append(spec(f'classe {cl}, un carreau = {V} : {w["Ac"] * V} habitants', 0, w, 'correct', [w['Ac'] * V]))
    w = inst_n3v1(*cas[0])
    s.append(spec('Écriture avec un zéro inutile (x,0) : bonne valeur, forme non optimale', 0, w, 'unoptimal_form',
                  [str(w['Ac'] * w['V']) + '{,}0'], violations=['zeros']))
    s.append(spec('Erreur : largeur oubliée', 0, w, 'incorrect', [w['Hc'] * w['V']], MSG_N3V1[0]))
    s.append(spec('Erreur : carreau compté pour 1 habitant', 0, w, 'incorrect', [w['Ac']], MSG_N3V1[1]))
    s.append(spec('Erreur : hauteur lue comme effectif', 0, w, 'incorrect', [w['Hc']], MSG_N3V1[2]))
    return s


def n3v2():
    stmt = ('Voici l\'histogramme des âges des habitants d\'un village. Les classes n\'ont pas toutes la même '
            'largeur : c\'est l\'**aire** des rectangles qui est proportionnelle au nombre d\'habitants.\n\n'
            + histogramme() + '\n\n'
            'Combien d\'habitants ont {{s}} ans ou plus ?\n\n$?$ habitants')
    ligne = lambda j: ('$[{{b' + str(j - 1) + '}} ; {{b' + str(j) + '}}[$ : ${{eval:w' + str(j) + '/10}} \\times {{H' + str(j)
                       + '}} = {{A' + str(j) + '}}$')
    detail = chaine([('ks==2', ' ; '.join(ligne(j) for j in range(2, 6))), ('ks==3', ' ; '.join(ligne(j) for j in range(3, 6)))],
                    ' ; '.join(ligne(j) for j in range(4, 6)))
    steps = [
        'Les habitants de {{s}} ans ou plus sont dans les classes à partir de ${{s}}$ ans. Pour chaque rectangle, on '
        'compte les carreaux de son aire (largeur en carreaux × hauteur en carreaux), puis on les additionne.',
        'Rectangle par rectangle (largeur en carreaux × hauteur en carreaux) : ' + detail + ', soit '
        '${{Tc}}$ carreaux au total. Chaque carreau représente ${{V}}$ habitants : $${{Tc}} \\times {{V}} = '
        + couleur('{{eval:Tc*V}}') + '$$',
    ]
    hint = ('Plusieurs rectangles sont concernés. Pour chacun, compte les carreaux de son aire (sa largeur compte), '
            'additionne, puis regarde ce que vaut un carreau.')
    erreurs = [
        {'answer': '{{eval:Th*V}}',
         'message': 'Tu as additionné les hauteurs des rectangles en oubliant leur largeur : avec des classes de '
                    'largeurs différentes, on compte tous les carreaux de chaque rectangle.',
         'label': 'Largeur oubliée'},
        {'answer': '{{Tc}}',
         'message': 'Tu as bien compté les carreaux des rectangles, mais chaque carreau représente plusieurs '
                    'habitants : relis la légende.',
         'label': 'Carreau compté pour 1'},
        {'answer': '{{eval:Tm*V}}',
         'message': 'Tu as compté les habitants de moins de cet âge : on te demande ceux qui ont cet âge ou plus, '
                    'donc les rectangles à droite.',
         'label': 'Sens inversé'},
    ]
    cum = lambda f: chaine([('ks==2', f(2)), ('ks==3', f(3))], f(4))
    somme = lambda pref, ks: '+'.join(pref + str(j) for j in range(ks, 6))
    avant = lambda ks: '+'.join('A' + str(j) for j in range(1, ks))
    variables = vars_histo() + [
        var('ks', '2..4'),
        calc('s', chaine([('ks==2', 'b1'), ('ks==3', 'b2')], 'b3')),
        calc('Tc', cum(lambda ks: somme('A', ks))),
        calc('Th', cum(lambda ks: somme('H', ks))),
        calc('Tm', cum(avant))]
    conditions = ['Tc != Th', 'Tc != Tm', 'Th != Tm', 'Th*V != Tc', 'Tc != Tm*V']
    return variation(stmt, variables, conditions,
                     [{'expectedAnswer': '{{eval:Tc*V}}', 'expectedErrors': erreurs}], steps, hint)


def inst_n3v2(sc, V, H, ks):
    w = inst_histo(sc, V, H)
    ar = aires(sc, H)
    w.update({'ks': ks, 's': bornes(sc)[ks - 1], 'Tc': sum(ar[ks - 1:]), 'Th': sum(H[ks - 1:]), 'Tm': sum(ar[:ks - 1])})
    return w


MSG_N3V2 = ['Tu as additionné les hauteurs des rectangles en oubliant leur largeur : avec des classes de '
            'largeurs différentes, on compte tous les carreaux de chaque rectangle.',
            'Tu as bien compté les carreaux des rectangles, mais chaque carreau représente plusieurs '
            'habitants : relis la légende.',
            'Tu as compté les habitants de moins de cet âge : on te demande ceux qui ont cet âge ou plus, '
            'donc les rectangles à droite.']


def specs_n3v2():
    s = []
    cas = [(0, 20, (2, 3, 4, 2, 1), 3), (1, 50, (1, 2, 3, 4, 2), 2), (2, 10, (3, 4, 2, 5, 1), 4), (0, 25, (4, 1, 2, 3, 2), 2)]
    for sc, V, H, ks in cas:
        w = inst_n3v2(sc, V, H, ks)
        s.append(spec(f'{w["s"]} ans ou plus, un carreau = {V} : {w["Tc"] * V} habitants', 1, w, 'correct', [w['Tc'] * V]))
    w = inst_n3v2(*cas[0])
    s.append(spec('Erreur : hauteurs additionnées, largeur oubliée', 1, w, 'incorrect', [w['Th'] * w['V']], MSG_N3V2[0]))
    s.append(spec('Erreur : carreau compté pour 1 habitant', 1, w, 'incorrect', [w['Tc']], MSG_N3V2[1]))
    s.append(spec('Erreur : moins de cet âge', 1, w, 'incorrect', [w['Tm'] * w['V']], MSG_N3V2[2]))
    s.append(spec('Une seule classe (la dernière) comptée : refusé', 1, w, 'incorrect', [w['A5'] * w['V']]))
    return s


# =============================================================================================
# Écriture
# =============================================================================================

def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


def main():
    controle_v1()
    controle_v2()
    controle_v3()
    controle_n2v1()
    controle_n2v2()
    controle_n2v3()
    controle_n3()
    ecrire('n1-deux-series-moyenne-mediane', {
        'title': 'Deux séries : même moyenne, même médiane ?',
        'description': 'Comparer deux séries de valeurs brutes non rangées : calculer la moyenne et la médiane de '
                       'chacune (trois puis cinq valeurs), et chercher la valeur qui donne la même moyenne.',
        'grades': ['4'], 'level': 1, 'delay': 90, 'status': 'draft',
        'rangement': {'noeud': NOEUD_MEDIANE, 'point': '4-040'},
        'variations': [v1(), v2(), v3()],
        'testSpecs': specs_v1() + specs_v2() + specs_v3()})
    ecrire('n2-lire-un-taux-d-evolution-sur-un-graphique', {
        'title': 'Lire un taux d\'évolution sur un graphique',
        'description': 'Lire un taux d\'évolution annuel sur une courbe de taux : sens et pourcentage de '
                       'l\'évolution, année de la plus forte baisse, effet de taux positifs qui baissent.',
        'grades': ['2'], 'level': 1, 'delay': 90, 'status': 'draft',
        'rangement': {'noeud': NOEUD_TAUX, 'point': '2-367'},
        'variations': [n2v1(), n2v2(), n2v3()],
        'testSpecs': specs_n2v1() + specs_n2v2() + specs_n2v3()})
    ecrire('n3-histogramme-classes-inegales', {
        'title': 'Histogramme à classes inégales',
        'description': 'Lire un effectif sur un histogramme dont les classes n\'ont pas la même largeur : '
                       'l\'aire des rectangles, en carreaux, est proportionnelle à l\'effectif.',
        'grades': ['2'], 'level': 1, 'delay': 120, 'status': 'draft',
        'rangement': {'noeud': NOEUD_HISTO, 'point': None},
        'variations': [n3v1(), n3v2()],
        'testSpecs': specs_n3v1() + specs_n3v2()})


main()
