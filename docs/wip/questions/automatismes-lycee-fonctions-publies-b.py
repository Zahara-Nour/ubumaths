"""Ajoute les variations validées à 7 modèles publiés exportés de prod dans
scripts/questions/automatismes-lycee-fonctions-publies/ (chantier automatismes-lycee-fonctions :
fiches P8 à P14, la suite -a- ayant les fiches P1 à P7).

Phase 0 : section « Variations de modèles publiés » de docs/archive/wip/automatismes-lycee-fonctions/automatismes-lycee-fonctions-fiches.md
(validée par le prof). Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de
leur variation) ; seuls `variations` et `testSpecs` changent, jamais `shared`, `options`, `title`,
`level`, `grades`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) :
le relancer réécrit les ajouts sans les doubler.

Décisions et pièges du lot :
- Aucune variable `e` (Euler) ni `i`. Tous les modèles portent `shared.blankDefaults.acceptDecimal`
  (et `cleanCoefficients` sauf 5397c20f) : on n'y touche pas.
- Un coup de pouce (`hint`) par variation, sans valeur du tirage ni résultat.
- Le script énumère TOUS les tirages (verifier) : une erreur prévue qui vaut la bonne réponse, ou deux
  erreurs qui se confondent, sont refusées ; pour un tableau de signes, les cases attendues lues dans
  l'énoncé résolu sont comparées, tirage par tirage, aux signes calculés ici sur les fonctions.
- ÉCART À LA FICHE (P8, P9, P10, P11 v3 : tableaux de signes, de variations, tracés) : « trois erreurs
  prévues par case avec message » ne vaut que pour une case d'écriture ordinaire ; une case de tableau
  (signe, marque, valeur de x), un choix et un tracé n'en portent pas (instance-generator : « une erreur
  prévue ne va que dans une case à écriture mathématique ordinaire »). Leurs erreurs typiques sont des
  specs `incorrect` sans message (comme les variations d'origine).
- P8 (f0163416 v7) : deux droites tracées, g en bleu et h en rouge, racines entières ra < rb tirées
  parmi -4 à 4 ; la droite g a l'une ou l'autre racine (variable w) ; pentes ±1 ou ±2 : rien ne sort du
  repère de -6 à 6. Tableau à trois lignes (g, h, produit A), comme les v1 et v2 d'origine : valeurs
  qui annulent à compléter, signes, zéros et « rien ».
- P9 (3810a06c v3) : cubique f(x) = s·(t³/4 − 3t) + k, t = x − h, sur [h − 4 ; h + 4] : extremums en
  h − 2 et h + 2, valeurs k ± 4, quatre colonnes au tableau. Les trois autres courbes : sens inversé
  (−s), mêmes abscisses mais valeurs k ± 2, cubique monotone (aucun extremum).
  ÉCART À LA FICHE : la fiche prévoit « quatre cubiques » ; la quatrième est une cubique sans
  extremum, qui garde la forme d'une cubique (« à deux extremums » est justement ce qu'il faut lire).
- P10 (5397c20f v3) : droite f(x) = a(x − r) sur [r − 3 ; r + 3], a de ±1 à ±2, r de -3 à 3 :
  l'ordonnée à l'origine -ar est en général différente de la racine r (l'erreur « racine lue sur l'axe
  des ordonnées »).
- P11 (8d4bd94d v3 et v4) : y = mx (m de ±1 à ±3) puis y = p. ÉCART À LA FICHE : p non nul (de ±1 à ±4,
  jamais l'axe des abscisses lui-même, qui n'apprend rien de plus).
- P12 (f381c646 v4) : droite horizontale y = p (p de ±1 à ±4), points A(0 ; p) et B(q ; p) marqués,
  q de 2 à 4. ÉCART À LA FICHE : « pas de pente » n'est pas un nombre, il ne peut pas être une erreur
  prévue ; les trois erreurs sont l'ordonnée p, l'écart horizontal q et le rapport p/q des coordonnées
  de B. Conditions p != q et p != q² pour que ces trois valeurs restent distinctes.
- P13 (f5585668 v4 et v5) : v4 droite horizontale, équation y = p (réduite, answerKind equation) ; v5
  équation puis ordonnée du point d'abscisse X de 50 à 100 (signe tiré), p non nul et m != 1 pour que
  les erreurs « m·X seul », « m·X − p » et « X + p » ne tombent pas sur la bonne valeur. Les trois erreurs
  de l'équation : m et p échangés, signe de p, signe de m.
  ÉCART À LA FICHE : « ordonnée estimée sur le dessin » n'est pas une valeur précise : pas une
  erreur prévue (la bonne réponse est la seule valeur qui vaille).
- P14 (7d6cf480 v4 et v5) : v4 mêle A et B de même ordonnée (m = 0, une fois sur quatre) et pente
  fractionnaire à simplifier avec des coordonnées de -10 à 10 ; les erreurs prévues changent de forme
  avec le tirage ({{if:dy==0|…|…}} dans la réponse et dans le message, évalué par checkTemplate sur
  chaque tirage) : m = 0 : ordonnée commune, écart horizontal, rapport ordonnée/écart horizontal ;
  m != 0 : rapport inversé, différences dans deux ordres (−m), écart vertical seul. v5 « f(a) = b et
  f(c) = d » : rapport inversé, −m, et division par c seul (au lieu de c − a). ÉCART À LA FICHE :
  « pas de pente pour m = 0 » n'est pas un nombre (voir P12) ; la fraction non simplifiée est déjà
  jugée par la case (spec `unoptimal_form`).

Usage : python3 docs/wip/questions/automatismes-lycee-fonctions-publies-b.py scripts/questions/automatismes-lycee-fonctions-publies
"""
import itertools
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

P0 = '\\textcolor{{{color:primary.0}}}'
P1 = '\\textcolor{{{color:primary.1}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-12-01)
ORIGINE = {'f0163416': (6, 17), '3810a06c': (2, 5), '5397c20f': (2, 9), '8d4bd94d': (2, 12),
           'f381c646': (3, 8), 'f5585668': (3, 16), '7d6cf480': (3, 10)}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    expected = {'status': status}
    if violations is None and status == 'bad_form':
        violations = ['form']
    if violations:
        expected['constraintViolations'] = violations
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': expected, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if blanks:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def couleur(contenu):
    return P0 + '{' + contenu + '}'


# ---------------------------------------------------------------------------------------------
# Résolution et vérification : énumère tous les tirages d'une variation (variables, conditions),
# résout les gabarits comme le fait le jeu et compare chaque erreur prévue à la bonne réponse.
# ---------------------------------------------------------------------------------------------

def _mod(a, b):
    return a % b


def _pool(expression):
    """Valeurs d'une variable tirée au hasard : `a|b|c`, `a..b`, `a..b;±`, `a..b!0` (None : `eval:`)"""
    if expression.startswith('eval:'):
        return None
    base, signe, exclus = expression, False, set()
    if ';±' in base:
        base, signe = base.replace(';±', ''), True
    if '!' in base:
        base, ex = base.split('!', 1)
        exclus = {int(x) for x in ex.split(',')}
    if '..' in base:
        a, b = base.split('..')
        valeurs = list(range(int(a), int(b) + 1))
    else:
        valeurs = [int(x) for x in base.split('|')]
    if signe:
        valeurs = valeurs + [-x for x in valeurs]
    return [x for x in valeurs if x not in exclus]


ENV_FONCTIONS = {'floor': math.floor, 'abs': abs, 'min': min, 'max': max, 'gcd': math.gcd,
                 'mod': _mod, 'round': round}


def _evaluer(expression, valeurs):
    expression = expression.split(';')[0]
    return eval(expression, {'__builtins__': {}}, dict(ENV_FONCTIONS, **valeurs))


def _texte_nombre(v, signe=False, parentheses=False):
    if isinstance(v, float):
        v = round(v, 10)
        if v == int(v):
            v = int(v)
    texte = str(v)
    if signe and v >= 0:
        texte = '+' + texte
    if parentheses and v < 0:
        texte = '(' + texte + ')'
    return texte


def _separer(corps):
    """Sépare sur les `|` de premier niveau (hors `{{ }}`)"""
    morceaux, profondeur, courant, k = [], 0, '', 0
    while k < len(corps):
        if corps.startswith('{{', k):
            profondeur += 1
            courant += '{{'
            k += 2
        elif corps.startswith('}}', k):
            profondeur -= 1
            courant += '}}'
            k += 2
        elif corps[k] == '|' and profondeur == 0:
            morceaux.append(courant)
            courant = ''
            k += 1
        else:
            courant += corps[k]
            k += 1
    morceaux.append(courant)
    return morceaux


def _contenu(contenu, valeurs):
    if contenu.startswith('if:'):
        morceaux = _separer(contenu[3:])
        choisi = morceaux[1] if _evaluer(morceaux[0], valeurs) else (morceaux[2] if len(morceaux) > 2 else '')
        return resoudre(choisi, valeurs)
    if contenu.startswith('eval:'):
        reste = contenu[5:].split(';')
        return _texte_nombre(_evaluer(reste[0], valeurs), signe='+' in reste[1:])
    nom, *drapeaux = contenu.split(';')
    return _texte_nombre(valeurs[nom.strip()], signe='+' in drapeaux, parentheses='()' in drapeaux)


def resoudre(modele, valeurs):
    """Remplace les `{{…}}` (variables, `eval:`, `if:` imbriqués) comme le fait le jeu"""
    sortie, k = [], 0
    while k < len(modele):
        if modele.startswith('{{', k):
            profondeur, j = 0, k
            while j < len(modele):
                if modele.startswith('{{', j):
                    profondeur += 1
                    j += 2
                elif modele.startswith('}}', j):
                    profondeur -= 1
                    j += 2
                    if profondeur == 0:
                        break
                else:
                    j += 1
            sortie.append(_contenu(modele[k + 2:j - 2].strip(), valeurs))
            k = j
        else:
            sortie.append(modele[k])
            k += 1
    return ''.join(sortie)


def _nombre(modele, valeurs):
    """Valeur numérique d'une réponse (fractions `\\dfrac`, `%`, virgule)."""
    texte = resoudre(modele, valeurs)
    texte = texte.replace('\\%', '').replace('%', '').replace('{,}', '.')
    texte = re.sub(r'\\d?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', texte)
    return float(eval(texte, {'__builtins__': {}}, {}))


def _droite(modele, valeurs):
    """Équation réduite `y=ax+b` ou verticale `x=c` : (pente, ordonnée) ou ('x', c)"""
    texte = resoudre(modele, valeurs).replace(' ', '')
    gauche, droite = texte.split('=')
    if gauche == 'x':
        return ('x', float(eval(droite, {'__builtins__': {}}, {})))
    droite = re.sub(r'(?<=[\d)])x', '*x', droite)
    droite = re.sub(r'(?<![\d)*.])x', '1*x', droite)
    f = lambda xx: eval(droite, {'__builtins__': {}}, {'x': xx})
    return (round(f(1) - f(0), 9), round(f(0), 9))


def _tirages(v):
    """Tous les tirages (variables, conditions respectées) d'une variation"""
    pools = [(x['name'], _pool(x['expression'])) for x in v['variables']]
    tirees = [(n, p) for n, p in pools if p is not None]
    for combinaison in itertools.product(*[p for _, p in tirees]):
        valeurs = dict(zip([n for n, _ in tirees], combinaison))
        for x in v['variables']:
            if x['expression'].startswith('eval:'):
                valeurs[x['name']] = _evaluer(x['expression'][5:], valeurs)
        if all(_evaluer(c, valeurs) for c in v.get('conditions', [])):
            yield valeurs


def verifier(nom, v, entiere=False, controle=None):
    total = 0
    for valeurs in _tirages(v):
        total += 1
        if controle:
            controle(valeurs, resoudre(v['statement'], valeurs))
        for i, b in enumerate(v.get('blanks', [])):
            equation = b.get('answerKind') == 'equation'
            lire = _droite if equation else _nombre
            bonne = lire(b['expectedAnswer'], valeurs)
            if not equation and entiere and abs(bonne - round(bonne)) > 1e-9:
                raise SystemExit(f'{nom} : réponse non entière {bonne} pour {valeurs}')
            vus = []
            for e in b.get('expectedErrors', []):
                val = lire(e['answer'], valeurs)
                comp = (lambda x, y: x == y) if equation else (lambda x, y: abs(x - y) < 1e-9)
                if comp(val, bonne):
                    raise SystemExit(f'{nom} case {i} : l\'erreur « {e["label"]} » vaut la bonne '
                                     f'réponse ({bonne}) pour {valeurs}')
                if any(comp(val, w) for w in vus):
                    raise SystemExit(f'{nom} case {i} : deux erreurs identiques ({val}) pour {valeurs}')
                vus.append(val)
    if total == 0:
        raise SystemExit(f'{nom} : aucun tirage possible')
    print(f'  vérifié : {nom}, {total} tirages')


# ---------------------------------------------------------------------------------------------
# Tableaux de signes : vérité calculée sur les fonctions, lue dans l'énoncé résolu
# ---------------------------------------------------------------------------------------------

def signe(valeur):
    return '+' if valeur > 0 else '-'


def verite_lignes(lignes, points):
    """Cases d'un tableau de signes, de gauche à droite : pour chaque ligne (fonction),
    signe, zéro ou rien, signe, zéro ou rien… ; `points` : les valeurs qui annulent, rangées."""
    sortie = []
    for f in lignes:
        cellules = []
        for k in range(len(points) + 1):
            if k == 0:
                test = points[0] - 1
            elif k == len(points):
                test = points[-1] + 1
            else:
                test = (points[k - 1] + points[k]) / 2
            cellules.append(signe(f(test)))
            if k < len(points):
                cellules.append('z' if abs(f(points[k])) < 1e-9 else 'rien')
        sortie.append(cellules)
    return sortie


def _position(texte):
    """Clé d'ordre d'une ligne `a,b` (intervalle) ou `a` (point) d'un tableau"""
    def val(s, defaut):
        s = s.strip()
        if s in ('-inf', '+inf', 'inf'):
            return defaut
        return float(s)
    morceaux = texte.split(',')
    if len(morceaux) == 1:
        return val(morceaux[0], 0)
    a, b = morceaux
    fa, fb = a.strip() in ('-inf', '+inf'), b.strip() in ('-inf', '+inf')
    if fa:
        return val(b, 0) - 0.5
    if fb:
        return val(a, 0) + 0.5
    return (val(a, 0) + val(b, 0)) / 2


def cases_du_tableau(enonce):
    """Lit le bloc ```variation de l'énoncé résolu : valeurs de `domain` puis, ligne par ligne,
    les cases `?` de gauche à droite"""
    bloc = enonce.split('```variation')[1].split('```')[0]
    domaine, lignes, courante = [], [], None
    for ligne in bloc.strip().split('\n'):
        if ligne.startswith('domain:'):
            domaine = [m.group(1) for m in re.finditer(r'\?\s*(-?[\d.]+)', ligne)]
        elif ligne.startswith('sign:'):
            courante = []
            lignes.append(courante)
        elif ligne.startswith('  ') and courante is not None and '?' in ligne:
            position, reponse = ligne.strip().split(': ?')
            courante.append((_position(position), reponse.strip()))
    return domaine, [[r for _, r in sorted(c, key=lambda t: t[0])] for c in lignes]


def reponses_tableau(domaine, lignes):
    return [str(int(x)) for x in domaine] + [c for ligne in lignes for c in ligne]


def ajouter(court, variations, specs, entieres=(), controles=None):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv]
    m['testSpecs'] = m['testSpecs'][:ns]
    for j, v in enumerate(variations):
        verifier(f'{court} v{nv + j + 1}', v, entiere=j in entieres,
                 controle=(controles or {}).get(j))
    for s in specs:
        s['variationIndex'] += nv
    m['variations'] += variations
    m['testSpecs'] += specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{court} : {nv} + {len(variations)} variations, {ns} + {len(specs)} specs')


# =============================================================================================
# f0163416 — 2-330, tableau de signes d'un produit. P8.
# =============================================================================================

P8_BLOC = '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\ng(x) = ({{ag}})*(x-({{rg}}))   bleu   nom=g\nh(x) = ({{ah}})*(x-({{rh}}))   rouge   nom=h\ntaille: moyenne\ndescription: Deux droites tracées dans un repère gradué de 1 en 1, g en bleu et h en rouge.\n```'


def _p8_table(avec_trous):
    q = '?' if avec_trous else ''
    return (
        '```variation\nvariable: x\ndomain: -inf, %s{{ra}}, %s{{rb}}, +inf\n\n' % (q, q)
        + 'sign: g(x)\n'
        + '  -inf,{{ra}}: %s{{if:g1>0|+|-}}\n' % q
        + '  {{ra}}: %s{{if:w==0|z|rien}}\n' % q
        + '  {{ra}},{{rb}}: %s{{if:g2>0|+|-}}\n' % q
        + '  {{rb}},+inf: %s{{if:g3>0|+|-}}\n' % q
        + '  {{rb}}: %s{{if:w==0|rien|z}}\n\n' % q
        + 'sign: h(x)\n'
        + '  -inf,{{ra}}: %s{{if:h1>0|+|-}}\n' % q
        + '  {{ra}}: %s{{if:w==0|rien|z}}\n' % q
        + '  {{ra}},{{rb}}: %s{{if:h2>0|+|-}}\n' % q
        + '  {{rb}},+inf: %s{{if:h3>0|+|-}}\n' % q
        + '  {{rb}}: %s{{if:w==0|z|rien}}\n\n' % q
        + 'sign: A(x)\n'
        + '  -inf,{{ra}}: %s{{if:q1>0|+|-}}\n' % q
        + '  {{ra}}: %sz\n' % q
        + '  {{ra}},{{rb}}: %s{{if:q2>0|+|-}}\n' % q
        + '  {{rb}},+inf: %s{{if:q3>0|+|-}}\n' % q
        + '  {{rb}}: %sz\n' % q
        + '```')


def _p8_corrige_table():
    """Tableau du corrigé : sans `?`, sans case « rien » (le zéro de chaque facteur est à sa valeur)"""
    return (
        '```variation\nvariable: x\ndomain: -inf, {{ra}}, {{rb}}, +inf\n\n'
        'sign: g(x)\n  -inf,{{ra}}: {{if:g1>0|+|-}}\n  {{rg}}: z\n  {{ra}},{{rb}}: {{if:g2>0|+|-}}\n'
        '  {{rb}},+inf: {{if:g3>0|+|-}}\n\n'
        'sign: h(x)\n  -inf,{{ra}}: {{if:h1>0|+|-}}\n  {{rh}}: z\n  {{ra}},{{rb}}: {{if:h2>0|+|-}}\n'
        '  {{rb}},+inf: {{if:h3>0|+|-}}\n\n'
        'sign: A(x)\n  -inf,{{ra}}: {{if:q1>0|+|-}}\n  {{ra}}: z\n  {{ra}},{{rb}}: {{if:q2>0|+|-}}\n'
        '  {{rb}}: z\n  {{rb}},+inf: {{if:q3>0|+|-}}\n```')


P8_DROITES = variation(
    'Les droites $g$ et $h$ ci-dessous représentent deux fonctions affines $g$ et $h$ (la droite '
    'bleue est celle de $g$, la rouge celle de $h$).\n\n' + P8_BLOC
    + '\n\nComplète le tableau de signes de $A(x)=g(x)\\times h(x)$.\n\n' + _p8_table(True),
    [var('ra', '-4..4'), var('rb', '-4..4'), var('w', '0|1'), var('ag', '1..2;±'),
     var('ah', '1..2;±'),
     var('rg', 'eval:(ra)+(w)*((rb)-(ra))'), var('rh', 'eval:(rb)-(w)*((rb)-(ra))'),
     var('g1', 'eval:-(ag)/abs(ag)'), var('g2', 'eval:(ag)/abs(ag)*(1-2*(w))'),
     var('g3', 'eval:(ag)/abs(ag)'),
     var('h1', 'eval:-(ah)/abs(ah)'), var('h2', 'eval:(ah)/abs(ah)*(2*(w)-1)'),
     var('h3', 'eval:(ah)/abs(ah)'),
     var('q1', 'eval:(g1)*(h1)'), var('q2', 'eval:(g2)*(h2)'), var('q3', 'eval:(g3)*(h3)')],
    None,
    [
        'On lit où chaque droite coupe l\'**axe des abscisses** : $g$ en $x=' + P1 + '{{{rg}}}$ et $h$ en '
        '$x=' + P1 + '{{{rh}}}$. Une droite qui monte est négative avant cette valeur et positive après ; '
        'une droite qui descend, l\'inverse.',
        'Le produit $A(x)$ est nul là où l\'un des facteurs est nul. Dans chaque colonne, on applique la '
        '**règle des signes** : deux signes identiques donnent $+$, deux signes contraires donnent $-$.',
        _p8_corrige_table(),
    ],
    'Une valeur qui annule se lit là où la droite coupe l\'axe des abscisses. Pour chaque droite, '
    'regarde de quel côté de cet axe elle se trouve avant et après cette valeur.',
    ['ra < rb'],
)


def _p8_verite(valeurs):
    ra, rb = valeurs['ra'], valeurs['rb']
    rg, rh, ag, ah = valeurs['rg'], valeurs['rh'], valeurs['ag'], valeurs['ah']
    g = lambda x: ag * (x - rg)
    h = lambda x: ah * (x - rh)
    a = lambda x: g(x) * h(x)
    return [ra, rb], verite_lignes([g, h, a], [ra, rb])


def _p8_controle(valeurs, enonce):
    domaine, lignes = cases_du_tableau(enonce)
    vd, vl = _p8_verite(valeurs)
    if [int(x) for x in domaine] != vd or lignes != vl:
        raise SystemExit(f'P8 : tableau lu {domaine} {lignes} ≠ calculé {vd} {vl} pour {valeurs}')


def _p8_spec(desc, vals, statut, modif=None):
    domaine, lignes = _p8_verite(vals)
    if modif:
        domaine, lignes = modif(domaine, lignes)
    return spec(desc, 0, {k: vals[k] for k in ('ra', 'rb', 'w', 'ag', 'ah')}, statut,
                reponses_tableau(domaine, lignes))


_P8_A = {'ra': -1, 'rb': 3, 'w': 0, 'ag': 2, 'ah': -1, 'rg': -1, 'rh': 3}   # g = 2(x+1), h = −(x−3)
_P8_B = {'ra': -3, 'rb': 2, 'w': 1, 'ag': -1, 'ah': 2, 'rg': 2, 'rh': -3}   # g = −(x−2), h = 2(x+3)
_P8_C = {'ra': 0, 'rb': 4, 'w': 1, 'ag': 2, 'ah': 1, 'rg': 4, 'rh': 0}      # g = 2(x−4), h = x


def _p8_zero_en_0(d, l):
    return d, [[('0' if c == 'z' else c) for c in ligne] for ligne in l]


def _p8_inverse_g(d, l):
    """Signes de g inversés, ligne du produit refaite avec ce facteur faux"""
    inverse = {'+': '-', '-': '+'}
    g = [inverse.get(c, c) for c in l[0]]
    return d, [g, l[1], [inverse.get(c, c) for c in l[2]]]


SPECS_P8 = [
    _p8_spec('g = 2(x+1) (zéro en −1), h = −(x−3) (zéro en 3)', _P8_A, 'correct'),
    _p8_spec('g = 2(x+1), h = −(x−3) : zéro écrit « 0 »', _P8_A, 'correct', _p8_zero_en_0),
    _p8_spec('g = −(x−2) (zéro en 2), h = 2(x+3) (zéro en −3)', _P8_B, 'correct'),
    _p8_spec('g = 2(x−4) et h = x : zéros 0 et 4', _P8_C, 'correct'),
    _p8_spec('Erreur : racines lues sur l\'axe des ordonnées (2 et 3)', _P8_A, 'incorrect',
             lambda d, l: ([2, 3], l)),
    _p8_spec('Erreur : valeurs dans le mauvais ordre (3 puis −1)', _P8_A, 'incorrect',
             lambda d, l: ([d[1], d[0]], l)),
    _p8_spec('Erreur : signes de g inversés (ligne du produit refaite)', _P8_A, 'incorrect',
             _p8_inverse_g),
    _p8_spec('Erreur : pas de zéro du produit sous les valeurs', _P8_B, 'incorrect',
             lambda d, l: (d, [l[0], l[1], ['rien' if c == 'z' else c for c in l[2]]])),
]

# =============================================================================================
# 3810a06c — 2-349, relier courbe et tableau de variations. P9.
# =============================================================================================

# f(x) = s·(t³/4 − 3t) + k, t = x − h : max ou min en h − 2 (valeur k + 4s) et en h + 2 (k − 4s)
_P9_COURBE_ENTETE = ('x: {{eval:(h)-5}} ; {{eval:(h)+5}}\ny: {{eval:(k)-5}} ; {{eval:(k)+5}}\n'
                     'grille: 1 ; 1\n')
_P9_SUR = ' sur [{{eval:(h)-4}} ; {{eval:(h)+4}}]   bleu\n'
_P9_F_BONNE = 'f(x) = {{s}}*((x-({{h}}))^3/4-3*(x-({{h}})))+({{k}})' + _P9_SUR
_P9_F_ENVERS = 'f(x) = -({{s}})*((x-({{h}}))^3/4-3*(x-({{h}})))+({{k}})' + _P9_SUR
_P9_F_VALEURS = 'f(x) = {{s}}*((x-({{h}}))^3/8-3/2*(x-({{h}})))+({{k}})' + _P9_SUR
_P9_F_MONOTONE = 'f(x) = {{s}}*(x-({{h}}))^3/16+({{k}})' + _P9_SUR


def _p9_courbe(fonction, description, indent='  '):
    corps = _P9_COURBE_ENTETE + fonction + 'taille: petite\ndescription: ' + description + '\n'
    return '- ```courbe\n' + ''.join(indent + ligne + '\n' for ligne in corps.strip().split('\n')) \
        + indent + '```'


_P9_TABLEAU = (
    '```variation\nvariable: x\ndomain: {{eval:(h)-4}}, {{eval:(h)-2}}, {{eval:(h)+2}}, {{eval:(h)+4}}\n\n'
    'variation: f(x)\n'
    '  {{eval:(h)-4}}: {{eval:(k)-4*(s)}}, {{if:s>0|bottom|top}}\n'
    '  {{eval:(h)-2}}: {{eval:(k)+4*(s)}}, {{if:s>0|top|bottom}}\n'
    '  {{eval:(h)+2}}: {{eval:(k)-4*(s)}}, {{if:s>0|bottom|top}}\n'
    '  {{eval:(h)+4}}: {{eval:(k)+4*(s)}}, {{if:s>0|top|bottom}}\n```')

_P9_ALLURE = '{{if:s>0|monte, puis descend, puis monte|descend, puis monte, puis descend}}'

P9_CUBIQUE = variation(
    'Voici le tableau de variations d\'une fonction $f$ définie sur '
    '$\\left[{{eval:(h)-4}}\\,;{{eval:(h)+4}}\\right]$.\n\n' + _P9_TABLEAU
    + '\n\nQuelle courbe peut représenter $f$ ?\n\n````choix\n'
    + '\n'.join([
        _p9_courbe(_P9_F_BONNE, 'Courbe qui ' + _P9_ALLURE + ', de minimum local {{eval:(k)-4}} et de '
                   'maximum local {{eval:(k)+4}}.'),
        _p9_courbe(_P9_F_ENVERS, 'Courbe qui {{if:s>0|descend, puis monte, puis descend|monte, puis '
                   'descend, puis monte}}.'),
        _p9_courbe(_P9_F_VALEURS, 'Courbe à deux extremums, de valeurs {{eval:(k)-2}} et '
                   '{{eval:(k)+2}}.'),
        _p9_courbe(_P9_F_MONOTONE, 'Courbe {{if:s>0|croissante|décroissante}} sur tout l\'intervalle.'),
    ])
    + '\n````',
    [var('h', '-3..3'), var('k', '-2..2'), var('s', '-1|1')],
    [case('0')],
    [
        'Le tableau a **quatre** colonnes et trois flèches : la courbe {{if:s>0|monte, puis descend, '
        'puis monte|descend, puis monte, puis descend}}, avec un extremum en $x=\\textcolor{{{color:primary.1}}}'
        '{{{eval:(h)-2}}}$ et un autre en $x=\\textcolor{{{color:primary.1}}}{{{eval:(h)+2}}}$.',
        'Valeurs aux extremums : $f({{eval:(h)-2}})={{eval:(k)+4*(s)}}$ et $f({{eval:(h)+2}})='
        '{{eval:(k)-4*(s)}}$. Seule la première courbe a ces deux extremums et ce sens de variation.',
        '```courbe\n' + _P9_COURBE_ENTETE + _P9_F_BONNE
        + 'taille: moyenne\ndescription: Courbe qui ' + _P9_ALLURE + '.\n```',
    ],
    'Compte les changements de sens du tableau, puis regarde la valeur de $f$ à chaque extremum : '
    'une seule courbe réunit le bon nombre de flèches et les bonnes valeurs.',
)

SPECS_P9 = [
    spec('Bonne courbe (s = 1)', 0, {'h': 1, 'k': -1, 's': 1}, 'correct', ['0']),
    spec('Bonne courbe (s = −1)', 0, {'h': -2, 'k': 1, 's': -1}, 'correct', ['0']),
    spec('Erreur : sens des variations à l\'envers', 0, {'h': 1, 'k': -1, 's': 1}, 'incorrect', ['1']),
    spec('Erreur : mêmes abscisses, mauvaises valeurs des extremums', 0, {'h': 1, 'k': -1, 's': 1},
         'incorrect', ['2']),
    spec('Erreur : courbe sans extremum (monotone)', 0, {'h': 1, 'k': -1, 's': 1}, 'incorrect', ['3']),
    spec('Erreur : sens à l\'envers (s = −1)', 0, {'h': -2, 'k': 1, 's': -1}, 'incorrect', ['1']),
]

# =============================================================================================
# 5397c20f — 1SPE-432, tableau de signes lu sur la courbe. P10.
# =============================================================================================

P10_DROITE = variation(
    'La fonction $f$ est définie sur $\\left[{{eval:r-3}}\\,;{{eval:r+3}}\\right]$ ; sa courbe '
    '$\\mathcal{C}_f$ est la droite tracée ci-dessous.\n\n```courbe\nx: -6 ; 6\ny: -7 ; 7\ngrille: 1 ; 1\n'
    'f(x) = ({{a}})*(x-({{r}})) sur [{{eval:r-3}} ; {{eval:r+3}}]   bleu   nom=C_f\ntaille: moyenne\n'
    'description: Segment de droite qui {{if:a>0|monte|descend}} et coupe l\'axe des abscisses en un '
    'point.\n```\n\nComplète le tableau de signes de $f(x)$.\n\n```variation\nvariable: x\n'
    'domain: {{eval:r-3}}, ?{{r}}, {{eval:r+3}}\n\nsign: f(x)\n'
    '  {{eval:r-3}},{{r}}: ?{{if:a>0|-|+}}\n  {{r}}: ?z\n  {{r}},{{eval:r+3}}: ?{{if:a>0|+|-}}\n```',
    [var('a', '1..2;±'), var('r', '-3..3')],
    None,
    [
        '$f(x)$ est **positif** là où $\\mathcal{C}_f$ est au-dessus de l\'axe des abscisses, **négatif** là '
        'où elle est au-dessous, et **nul** là où elle le coupe : en $x=\\textcolor{{{color:primary.1}}}{{{r}}}$.',
        'La droite {{if:a>0|monte|descend}} : elle est {{if:a>0|au-dessous|au-dessus}} de l\'axe avant ${{r}}$ '
        'et {{if:a>0|au-dessus|au-dessous}} après.',
        '```variation\nvariable: x\ndomain: {{eval:r-3}}, {{r}}, {{eval:r+3}}\n\nsign: f(x)\n'
        '  {{eval:r-3}},{{r}}: {{if:a>0|-|+}}\n  {{r}}: z\n  {{r}},{{eval:r+3}}: {{if:a>0|+|-}}\n```',
    ],
    'La valeur qui annule $f$ se lit là où la droite coupe l\'axe des abscisses. De part et d\'autre, '
    'regarde de quel côté de cet axe se trouve la droite.',
)


def _p10_controle(valeurs, enonce):
    r, a = valeurs['r'], valeurs['a']
    domaine, lignes = cases_du_tableau(enonce)
    verite = verite_lignes([lambda x: a * (x - r)], [r])
    if [int(x) for x in domaine] != [r] or lignes != verite:
        raise SystemExit(f'P10 : tableau lu {domaine} {lignes} ≠ calculé {[r]} {verite} pour {valeurs}')


def _p10_reponses(r, a, modif=None):
    domaine, lignes = [r], verite_lignes([lambda x: a * (x - r)], [r])
    if modif:
        domaine, lignes = modif(domaine, lignes)
    return reponses_tableau(domaine, lignes)


SPECS_P10 = [
    spec('f(x) = 2(x − 1) : zéro en 1, − 0 +', 0, {'a': 2, 'r': 1}, 'correct', _p10_reponses(1, 2)),
    spec('f(x) = 2(x − 1) : zéro écrit « 0 »', 0, {'a': 2, 'r': 1}, 'correct',
         ['1', '-', '0', '+']),
    spec('f(x) = −(x + 2) : zéro en −2, + 0 −', 0, {'a': -1, 'r': -2}, 'correct', _p10_reponses(-2, -1)),
    spec('f(x) = −2(x − 3) : zéro en 3, + 0 −', 0, {'a': -2, 'r': 3}, 'correct', _p10_reponses(3, -2)),
    spec('Erreur : signes inversés (− 0 + au lieu de + 0 −)', 0, {'a': -1, 'r': -2}, 'incorrect',
         ['-2', '-', 'z', '+']),
    spec('Erreur : racine lue sur l\'axe des ordonnées (−2 au lieu de 1)', 0, {'a': 2, 'r': 1},
         'incorrect', ['-2', '-', 'z', '+']),
    spec('Erreur : signe de la pente pris pour celui de f (+ + )', 0, {'a': 2, 'r': 1},
         'incorrect', ['1', '+', 'z', '+']),
    spec('Erreur : pas de zéro sous la valeur', 0, {'a': 2, 'r': 1}, 'incorrect',
         ['1', '-', 'rien', '+']),
]

# =============================================================================================
# 8d4bd94d — 2-316, tracer une droite. P11.
# =============================================================================================

P11_PROPORTIONNELLE = variation(
    'Dans un repère du plan, on considère la droite $d$ d\'équation $y={{m}}x$.\n\n'
    'Trace la droite $d$ : place deux de ses points.\n\n```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\n'
    'tracer: y = {{m}}x\ntaille: moyenne\n'
    'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.\n```',
    [var('m', '1..3;±')],
    None,
    [
        'Une droite d\'équation $y=mx$ passe par l\'**origine** $(0\\,;\\,0)$ : c\'est un premier point. '
        'Pour un second, on avance de $1$ et on {{if:m>0|monte|descend}} de ${{eval:abs(m)}}$.',
        '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = ({{m}})*x   bleu   nom=d\n'
        'points: A(0 ; 0), B(1 ; {{m}})\ntaille: moyenne\n'
        'description: Droite d passant par l\'origine A et par le point B d\'abscisse 1.\n```',
        'Ici $d$ passe par $A(0\\,;\\,0)$ et par $B(1\\,;\\,{{m}})$.',
    ],
    'Une droite d\'équation $y=mx$ passe par l\'origine du repère : un premier point est tout trouvé. '
    'Pour un second, choisis une abscisse simple et calcule son ordonnée.',
)

P11_HORIZONTALE = variation(
    'Dans un repère du plan, on considère la droite $d$ d\'équation $y={{p}}$.\n\n'
    'Trace la droite $d$ : place deux de ses points.\n\n```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\n'
    'tracer: y = {{p}}\ntaille: moyenne\n'
    'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.\n```',
    [var('p', '1..4;±')],
    None,
    [
        'L\'équation $y={{p}}$ ne contient pas $x$ : tous les points de $d$ ont pour **ordonnée** ${{p}}$, '
        'quelle que soit leur abscisse. La droite $d$ est **horizontale**.',
        '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = {{p}}   bleu   nom=d\n'
        'points: A(0 ; {{p}}), B(2 ; {{p}})\ntaille: moyenne\n'
        'description: Droite horizontale d passant par les points A et B d\'ordonnée {{p}}.\n```',
        'On place par exemple $A(0\\,;\\,{{p}})$ et $B(2\\,;\\,{{p}})$.',
    ],
    'Relis l\'équation : elle ne contient pas $x$. Que vaut l\'ordonnée d\'un point de la droite quand '
    'son abscisse change ?',
)

SPECS_P11 = [
    spec('y = 2x : (0 ; 0) et (1 ; 2)', 0, {'m': 2}, 'correct', ['0;0/1;2']),
    spec('y = 2x : deux autres points (−2 ; −4) et (3 ; 6)', 0, {'m': 2}, 'correct', ['-2;-4/3;6']),
    spec('y = −3x : (0 ; 0) et (1 ; −3)', 0, {'m': -3}, 'correct', ['0;0/1;-3']),
    spec('Erreur : pente opposée (y = −2x)', 0, {'m': 2}, 'incorrect', ['0;0/1;-2']),
    spec('Erreur : y = 2x tracée par (0 ; 2), m pris pour l\'ordonnée à l\'origine', 0, {'m': 2},
         'incorrect', ['0;2/1;4']),
    spec('Erreur : un seul point posé', 0, {'m': 2}, 'incorrect', ['0;0/']),
    spec('y = 3 : (0 ; 3) et (2 ; 3)', 1, {'p': 3}, 'correct', ['0;3/2;3']),
    spec('y = 3 : deux autres points (−4 ; 3) et (5 ; 3)', 1, {'p': 3}, 'correct', ['-4;3/5;3']),
    spec('y = −2 : (0 ; −2) et (3 ; −2)', 1, {'p': -2}, 'correct', ['0;-2/3;-2']),
    spec('Erreur : y = 3 tracée verticale (x = 3)', 1, {'p': 3}, 'incorrect', ['3;0/3;2']),
    spec('Erreur : signe de p (y = −3)', 1, {'p': 3}, 'incorrect', ['0;-3/2;-3']),
    spec('Erreur : droite oblique par (0 ; 3)', 1, {'p': 3}, 'incorrect', ['0;3/1;4']),
    spec('Erreur : deux fois le même point', 1, {'p': 3}, 'incorrect', ['0;3/0;3']),
]

# =============================================================================================
# f381c646 — 2-315, lire la pente. P12.
# =============================================================================================

MSG_P12_1 = ('Tu as donné l\'ordonnée à l\'origine : la pente dit comment $y$ varie quand $x$ augmente, '
             'pas où la droite coupe l\'axe des ordonnées.')
MSG_P12_2 = ('Tu as donné l\'écart horizontal entre $A$ et $B$ : la pente compare l\'écart vertical à '
             'l\'écart horizontal.')
MSG_P12_3 = ('Tu as divisé les coordonnées de $B$ : la pente se calcule avec les écarts entre $A$ et $B$, '
             'pas avec leurs coordonnées.')

P12_HORIZONTALE = variation(
    'La droite $d$ est tracée dans le repère ci-dessous ; elle passe par les points $A$ et $B$.\n\n'
    '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = {{p}}   bleu   nom=d\n'
    'points: A(0 ; {{p}}), B({{q}} ; {{p}})\ntaille: moyenne\n'
    'description: Droite d horizontale passant par les points A et B.\n```\n\n'
    'Quelle est la pente $m$ de la droite $d$ ?\n\n$m=?$',
    [var('p', '1..4;±'), var('q', '2..4')],
    [case('0', [
        erreur('{{p}}', MSG_P12_1, 'Ordonnée à l\'origine donnée pour la pente'),
        erreur('{{q}}', MSG_P12_2, 'Écart horizontal donné pour la pente'),
        erreur('{{eval:(p)/(q)}}', MSG_P12_3, 'Rapport des coordonnées de B'),
    ])],
    [
        'La pente se lit entre deux points de la droite : $m=\\dfrac{\\text{déplacement vertical}}'
        '{\\text{déplacement horizontal}}$.',
        'De $A(0\\,;\\,{{p}})$ à $B({{q}}\\,;\\,{{p}})$ : on avance de ${{q}}$ et on ne monte ni ne descend '
        'd\'un carreau : le déplacement vertical est nul.',
        'Donc $m=\\dfrac{0}{ {{q}} }=' + couleur('0') + '$ : une droite horizontale a une pente nulle.',
    ],
    'La pente compare le déplacement vertical au déplacement horizontal entre $A$ et $B$ : de combien '
    'monte-t-on, ou descend-on, en allant de $A$ à $B$ ?',
    ['p != q', 'p != q*q'],
)

SPECS_P12 = [
    spec('y = 3 : m = 0', 0, {'p': 3, 'q': 2}, 'correct', ['0']),
    spec('y = −2 : m = 0', 0, {'p': -2, 'q': 4}, 'correct', ['0']),
    spec('m = 0 écrit 0,0 : juste mais perfectible', 0, {'p': 3, 'q': 2}, 'unoptimal_form',
         ['0{,}0'], None, ['zeros']),
    spec('Erreur : ordonnée à l\'origine (3)', 0, {'p': 3, 'q': 2}, 'incorrect', ['3'], MSG_P12_1),
    spec('Erreur : ordonnée à l\'origine (−2)', 0, {'p': -2, 'q': 4}, 'incorrect', ['-2'], MSG_P12_1),
    spec('Erreur : écart horizontal (2)', 0, {'p': 3, 'q': 2}, 'incorrect', ['2'], MSG_P12_2),
    spec('Erreur : rapport des coordonnées de B (3/2)', 0, {'p': 3, 'q': 2}, 'incorrect',
         ['\\frac{3}{2}'], MSG_P12_3),
    spec('Erreur : rapport des coordonnées de B (−1/2)', 0, {'p': -2, 'q': 4}, 'incorrect',
         ['-\\frac{1}{2}'], MSG_P12_3),
]

# =============================================================================================
# f5585668 — 2-314, équation réduite lue sur un graphique. P13.
# =============================================================================================

MSG_P13_1 = ('Tu as écrit l\'équation d\'une droite verticale : $d$ est horizontale, tous ses points ont '
             'la même ordonnée.')
MSG_P13_2 = ('Tu as pris l\'ordonnée commune pour une pente : une droite horizontale a une pente nulle, '
             'son équation ne contient pas $x$.')
MSG_P13_3 = ('Tu as mal lu le signe de l\'ordonnée : regarde si la droite est au-dessus ou au-dessous de '
             'l\'axe des abscisses.')

P13_HORIZONTALE = variation(
    'La droite $d$ est tracée dans le repère ci-dessous ; elle passe par les points $A$ et $B$.\n\n'
    '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = {{p}}   bleu   nom=d\n'
    'points: A(-2 ; {{p}}), B(3 ; {{p}})\ntaille: moyenne\n'
    'description: Droite horizontale d tracée dans un repère gradué de 1 en 1, passant par les points '
    'A et B, qui ont la même ordonnée.\n```\n\nDonne l\'**équation réduite** de la droite $d$.\n\n$?$',
    [var('p', '1..4;±')],
    [case('y={{p}}', [
        erreur('x={{p}}', MSG_P13_1, 'Verticale au lieu d\'horizontale'),
        erreur('y={{p}}x', MSG_P13_2, 'Ordonnée prise pour la pente'),
        erreur('y={{eval:-(p)}}', MSG_P13_3, 'Signe de l\'ordonnée'),
    ], {'answerKind': 'equation', 'requiredForm': 'reduite'})],
    [
        '$A$ et $B$ ont la même **ordonnée**, ${{p}}$ : la droite $d$ est **horizontale**. Sa pente est nulle.',
        'Tous les points de $d$, et eux seuls, ont pour ordonnée ${{p}}$ : $d$ a pour équation réduite '
        '$' + couleur('y={{p}}') + '$ (forme $y=mx+p$ avec $m=0$).',
    ],
    'Compare les ordonnées de $A$ et de $B$ : que remarques-tu ? Que devient alors la pente ?',
)

MSG_P13_4 = ('Tu as échangé la pente et l\'ordonnée à l\'origine : la pente est le déplacement vertical '
             'pour un déplacement horizontal de $1$, l\'ordonnée à l\'origine est là où la droite coupe '
             'l\'axe des ordonnées.')
MSG_P13_5 = ('Tu as mal lu le signe de l\'ordonnée à l\'origine : regarde où la droite coupe l\'axe des '
             'ordonnées, au-dessus ou au-dessous de l\'origine.')
MSG_P13_6 = ('Tu as pris le signe contraire pour la pente : une droite qui monte a une pente positive, '
             'une droite qui descend une pente négative.')
MSG_P13_7 = ('Tu as multiplié la pente par l\'abscisse mais tu as oublié l\'ordonnée à l\'origine : '
             '$y = m x + p$.')
MSG_P13_8 = ('Tu as retranché l\'ordonnée à l\'origine au lieu de l\'ajouter : relis son signe sur le '
             'dessin.')
MSG_P13_9 = ('Tu as ajouté l\'abscisse à l\'ordonnée à l\'origine : il faut multiplier l\'abscisse par la '
             'pente.')

P13_HORS_CADRE = variation(
    'La droite $d$ est tracée dans le repère ci-dessous ; elle passe par les points $A$ et $B$.\n\n'
    '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = ({{m}})*x+({{p}})   bleu   nom=d\n'
    'points: A(1 ; {{eval:(m)+(p)}}), B(2 ; {{eval:2*(m)+(p)}})\ntaille: moyenne\n'
    'description: Droite d tracée dans un repère gradué de 1 en 1, passant par les points A et B.\n```\n\n'
    'Donne l\'**équation réduite** de la droite $d$.\n\n$?$\n\n'
    'Le point $M$ de la droite $d$ d\'abscisse ${{X}}$ est hors du dessin. Quelle est son ordonnée ?\n\n'
    '$y_M=?$',
    [var('m', '1..3;±'), var('p', '1..4;±'), var('X', '50..100;±')],
    [
        case('y={{m}}x{{p;+}}', [
            erreur('y={{p}}x{{m;+}}', MSG_P13_4, 'Pente et ordonnée à l\'origine échangées'),
            erreur('y={{m}}x{{eval:-(p);+}}', MSG_P13_5, 'Signe de l\'ordonnée à l\'origine'),
            erreur('y={{eval:-(m)}}x{{p;+}}', MSG_P13_6, 'Signe de la pente'),
        ], {'answerKind': 'equation', 'requiredForm': 'reduite'}),
        case('{{eval:(m)*(X)+(p)}}', [
            erreur('{{eval:(m)*(X)}}', MSG_P13_7, 'Ordonnée à l\'origine oubliée'),
            erreur('{{eval:(m)*(X)-(p)}}', MSG_P13_8, 'Ordonnée à l\'origine retranchée'),
            erreur('{{eval:(X)+(p)}}', MSG_P13_9, 'Abscisse ajoutée au lieu d\'être multipliée'),
        ]),
    ],
    [
        'L\'équation réduite s\'écrit $y=mx+p$. L\'ordonnée à l\'origine se lit là où $d$ coupe l\'axe des '
        'ordonnées : $p={{p}}$ ; la pente se lit de $A$ à $B$ : $m={{m}}$.',
        'La droite $d$ a pour équation réduite $y={{if:m==1|x}}{{if:m==-1|-x}}{{if:abs(m)>1|{{m}}x}}{{p;+}}$.',
        'Le point d\'abscisse ${{X}}$ est hors du dessin : on remplace $x$ par ${{X}}$ dans l\'équation '
        '(le dessin ne sert plus).',
        '$y_M={{m}}\\times{{X;()}}{{p;+}}=' + couleur('{{eval:(m)*(X)+(p)}}') + '$.',
    ],
    'Lis l\'ordonnée à l\'origine, puis la pente entre $A$ et $B$ ; pour un point hors du dessin, '
    'remplace $x$ dans l\'équation au lieu de prolonger le tracé à l\'œil.',
    ['m != 1', 'm != p', 'abs((m)+(p)) <= 5', 'abs(2*(m)+(p)) <= 5'],
)

SPECS_P13 = [
    spec('Horizontale y = 3', 0, {'p': 3}, 'correct', ['y=3']),
    spec('Horizontale y = −2', 0, {'p': -2}, 'correct', ['y=-2']),
    spec('Erreur : x = 3 (verticale)', 0, {'p': 3}, 'incorrect', ['x=3'], MSG_P13_1),
    spec('Erreur : y = 3x (ordonnée prise pour la pente)', 0, {'p': 3}, 'incorrect', ['y=3x'],
         MSG_P13_2),
    spec('Erreur : y = −3 (signe)', 0, {'p': 3}, 'incorrect', ['y=-3'], MSG_P13_3),
    spec('Erreur : y = 2 pour y = −2 (signe)', 0, {'p': -2}, 'incorrect', ['y=2'], MSG_P13_3),
    spec('y = 2x − 1 puis point d\'abscisse 60 : 119', 1, {'m': 2, 'p': -1, 'X': 60}, 'correct',
         ['y=2x-1', '119']),
    spec('y = −3x + 2 puis point d\'abscisse −70 : 212', 1, {'m': -3, 'p': 2, 'X': -70}, 'correct',
         ['y=-3x+2', '212']),
    spec('y = 2x − 1 : termes dans l\'autre ordre', 1, {'m': 2, 'p': -1, 'X': 60}, 'correct',
         ['y=-1+2x', '119']),
    spec('Erreur : m et p échangés (y = −x + 2)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=-x+2', '119'], MSG_P13_4),
    spec('Erreur : signe de p (y = 2x + 1)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=2x+1', '119'], MSG_P13_5),
    spec('Erreur : signe de m (y = −2x − 1)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=-2x-1', '119'], MSG_P13_6),
    spec('Erreur : ordonnée à l\'origine oubliée (120)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=2x-1', '120'], MSG_P13_7),
    spec('Erreur : ordonnée à l\'origine retranchée (121)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=2x-1', '121'], MSG_P13_8),
    spec('Erreur : abscisse ajoutée (59)', 1, {'m': 2, 'p': -1, 'X': 60}, 'incorrect',
         ['y=2x-1', '59'], MSG_P13_9),
]

# =============================================================================================
# 7d6cf480 — 1SPE-434, 2-313, pente par deux points. P14.
# =============================================================================================

# Les erreurs prévues de P14 v4 changent de forme avec le tirage (dy == 0 : A et B de même ordonnée).
MSG_P14_ZERO = [
    'Tu as donné l\'ordonnée commune des deux points : la pente n\'est pas une ordonnée, elle compare '
    'l\'écart vertical à l\'écart horizontal.',
    'Tu as donné l\'écart horizontal entre $A$ et $B$ : la pente compare l\'écart vertical à l\'écart '
    'horizontal.',
    'Tu as divisé les coordonnées de $B$ : la pente se calcule avec les écarts entre $A$ et $B$, pas '
    'avec leurs coordonnées.',
]
MSG_P14_PENTE = [
    'Tu as inversé le rapport : la pente est l\'écart vertical divisé par l\'écart horizontal, dans cet '
    'ordre.',
    'Tu as pris les différences dans deux ordres : garde le même ordre en haut et en bas de la fraction.',
    'Tu as donné l\'écart vertical sans le diviser par l\'écart horizontal.',
]


def _selon(zero, pente):
    return '{{if:dy==0|' + zero + '|' + pente + '}}'


def _msg_selon(k):
    return _selon(MSG_P14_ZERO[k], MSG_P14_PENTE[k])


P14_GRANDES = variation(
    'Dans un repère du plan, on considère les points $A({{ax}}\\,;\\,{{ay}})$ et '
    '$B({{bx}}\\,;\\,{{by}})$.\n\nDétermine la pente $m$ de la droite $(AB)$.\n\n$m=?$',
    [var('ax', '-10..10'), var('ay', '-10..10'), var('g', '2..3'), var('u', '2..4;±'),
     var('v', '1..5;±'), var('w', '0..6'), var('dx', 'eval:(g)*(u)'),
     var('dy', 'eval:(g)*(v)*min(w,1)'), var('gg', 'eval:gcd(abs(u),abs(v))'),
     var('dyg', 'eval:(dy)+1-min(abs(dy),1)'),
     var('bx', 'eval:(ax)+(dx)'), var('by', 'eval:(ay)+(dy)')],
    [case('{{eval:(dy)/(dx)}}', [
        erreur(_selon('{{ay}}', '{{eval:(dx)/(dyg)}}'), _msg_selon(0),
               'Ordonnée donnée, ou rapport à l\'envers'),
        erreur(_selon('{{dx}}', '{{eval:-(dy)/(dx)}}'), _msg_selon(1),
               'Écart horizontal donné, ou différences dans deux ordres'),
        erreur(_selon('{{eval:(by)/(bx)}}', '{{dy}}'), _msg_selon(2),
               'Rapport des coordonnées, ou écart vertical seul'),
    ])],
    [
        'La pente de la droite $(AB)$, quand $x_A\\neq x_B$, est $m=\\dfrac{y_B-y_A}{x_B-x_A}$ : déplacement '
        'vertical sur déplacement horizontal.',
        '$$m=\\dfrac{ {{by}}-{{ay;()}} }{ {{bx}}-{{ax;()}} }=\\dfrac{ {{dy}} }{ {{dx}} }$$',
        '{{if:dy==0|Les deux points ont la même ordonnée : la droite est horizontale. |On simplifie la '
        'fraction, qui n\'est pas irréductible. }}Donc $m=' + couleur('{{eval:(dy)/(dx)}}') + '$.',
    ],
    'La pente compare le déplacement vertical $y_B-y_A$ au déplacement horizontal $x_B-x_A$, dans cet '
    'ordre. Pense à simplifier le résultat.',
    ['abs((ax)+(dx)) <= 10', 'abs((ay)+(dy)) <= 10', 'bx != 0',
     'min(w,1)*(gg-1) == 0',
     'dx != (dy)*(dy)',
     'min(w,1)+min(abs(ay),1) >= 1',
     'min(w,1)+min(abs((ay)-(dx)),1) >= 1',
     'min(w,1)+min(abs((ay)-(bx)*(dx)),1) >= 1',
     'min(w,1)+min(abs((bx)-1),1) >= 1'],
)

MSG_P14_1 = ('Tu as inversé le rapport : la pente est l\'écart des valeurs de $f$ divisé par l\'écart des '
             'valeurs de $x$, dans cet ordre.')
MSG_P14_2 = ('Tu as pris les différences dans deux ordres : garde le même ordre en haut et en bas de la '
             'fraction.')
MSG_P14_3 = ('Tu as divisé par la seconde abscisse seule : la pente se calcule avec l\'écart entre les deux '
             'abscisses.')

P14_IMAGES = variation(
    'Une fonction affine $f$ vérifie $f({{a}})={{b}}$ et $f({{c}})={{d}}$.\n\n'
    'Quel est le coefficient directeur $m$ de $f$ ?\n\n$m=?$',
    [var('a', '-5..5'), var('b', '-5..5'), var('dx', '2..5;±'), var('dy', '2..9;±'),
     var('c', 'eval:(a)+(dx)'), var('d', 'eval:(b)+(dy)')],
    [case('{{eval:(dy)/(dx)}}', [
        erreur('{{eval:(dx)/(dy)}}', MSG_P14_1, 'Rapport à l\'envers'),
        erreur('{{eval:-(dy)/(dx)}}', MSG_P14_2, 'Différences dans deux ordres'),
        erreur('{{eval:(dy)/(c)}}', MSG_P14_3, 'Division par c seul'),
    ])],
    [
        '$f$ est affine : son coefficient directeur est $m=\\dfrac{f(c)-f(a)}{c-a}$, l\'écart des images '
        'divisé par l\'écart des antécédents.',
        '$$m=\\dfrac{ {{d}}-{{b;()}} }{ {{c}}-{{a;()}} }=\\dfrac{ {{dy}} }{ {{dx}} }=' + couleur('{{eval:(dy)/(dx)}}')
        + '$$',
    ],
    'Le coefficient directeur d\'une fonction affine est l\'écart des images divisé par l\'écart des '
    'antécédents de deux valeurs de $x$ : quelles valeurs de $x$ et de $f(x)$ connais-tu ?',
    ['abs(dy) != abs(dx)', 'abs(dy) >= 2', 'c != 0', 'a != 0', 'dx != (dy)*(dy)', '(c)*(dx) != (dy)*(dy)', 'c != -(dx)'],
)

# P14 v4 (A et B) : tirages d'essai
_P14_A = {'ax': -3, 'ay': 2, 'g': 2, 'u': 2, 'v': 3, 'w': 1}      # B(1 ; 8), m = 6/4 = 3/2
_P14_B = {'ax': -7, 'ay': 5, 'g': 3, 'u': 2, 'v': -3, 'w': 1}     # B(−1 ; −4), m = −9/6 = −3/2
_P14_C = {'ax': -3, 'ay': 4, 'g': 2, 'u': 3, 'v': 1, 'w': 0}      # B(3 ; 4), m = 0

SPECS_P14 = [
    spec('A(−3 ; 2), B(1 ; 8) : 6/4 → 3/2', 0, _P14_A, 'correct', ['\\frac{3}{2}']),
    spec('A(−3 ; 2), B(1 ; 8) : 1,5', 0, _P14_A, 'correct', ['1.5']),
    spec('A(−3 ; 2), B(1 ; 8) : 6/4 non simplifiée', 0, _P14_A, 'unoptimal_form', ['\\frac{6}{4}'],
         None, ['reducedFractions']),
    spec('A(−7 ; 5), B(−1 ; −4) : −9/6 → −3/2', 0, _P14_B, 'correct', ['-\\frac{3}{2}']),
    spec('A(−3 ; 4), B(3 ; 4) : m = 0', 0, _P14_C, 'correct', ['0']),
    spec('Erreur : rapport à l\'envers (4/6 = 2/3)', 0, _P14_A, 'incorrect', ['\\frac{2}{3}'],
         MSG_P14_PENTE[0]),
    spec('Erreur : différences dans deux ordres (−3/2)', 0, _P14_A, 'incorrect', ['-\\frac{3}{2}'],
         MSG_P14_PENTE[1]),
    spec('Erreur : écart vertical seul (6)', 0, _P14_A, 'incorrect', ['6'], MSG_P14_PENTE[2]),
    spec('Erreur : m = 0 donné comme l\'ordonnée commune (4)', 0, _P14_C, 'incorrect', ['4'],
         MSG_P14_ZERO[0]),
    spec('Erreur : m = 0 donné comme l\'écart horizontal (6)', 0, _P14_C, 'incorrect', ['6'],
         MSG_P14_ZERO[1]),
    spec('Erreur : m = 0 donné comme le rapport y_B/x_B = 4/3', 0, _P14_C, 'incorrect', ['\\frac{4}{3}'],
         MSG_P14_ZERO[2]),
    spec('f(2) = 5 et f(6) = −3 : m = −2', 1, {'a': 2, 'b': 5, 'dx': 4, 'dy': -8}, 'correct', ['-2']),
    spec('f(−1) = 3 et f(2) = 5 : m = 2/3', 1, {'a': -1, 'b': 3, 'dx': 3, 'dy': 2}, 'correct',
         ['\\frac{2}{3}']),
    spec('f(−1) = 3 et f(3) = 9 : 6/4 non simplifiée', 1, {'a': -1, 'b': 3, 'dx': 4, 'dy': 6},
         'unoptimal_form', ['\\frac{6}{4}'], None, ['reducedFractions']),
    spec('Erreur : f(−1) = 3 et f(2) = 5, rapport à l\'envers (3/2)', 1,
         {'a': -1, 'b': 3, 'dx': 3, 'dy': 2}, 'incorrect', ['\\frac{3}{2}'], MSG_P14_1),
    spec('Erreur : f(−1) = 3 et f(2) = 5, signe contraire (−2/3)', 1,
         {'a': -1, 'b': 3, 'dx': 3, 'dy': 2}, 'incorrect', ['-\\frac{2}{3}'], MSG_P14_2),
    spec('Erreur : f(−1) = 3 et f(2) = 5, divisé par 2 seul (1)', 1,
         {'a': -1, 'b': 3, 'dx': 3, 'dy': 2}, 'incorrect', ['1'], MSG_P14_3),
]
# les specs de la variation 0 (A et B) portent les tirages libres ; w = 0 et w = 1 selon le cas
SPECS_P14_V4 = [s for s in SPECS_P14 if s['variationIndex'] == 0]
SPECS_P14_V5 = [s for s in SPECS_P14 if s['variationIndex'] == 1]

ajouter('f0163416', [P8_DROITES], SPECS_P8, controles={0: _p8_controle})
ajouter('3810a06c', [P9_CUBIQUE], SPECS_P9)
ajouter('5397c20f', [P10_DROITE], SPECS_P10, controles={0: _p10_controle})
ajouter('8d4bd94d', [P11_PROPORTIONNELLE, P11_HORIZONTALE], SPECS_P11)
ajouter('f381c646', [P12_HORIZONTALE], SPECS_P12)
ajouter('f5585668', [P13_HORIZONTALE, P13_HORS_CADRE], SPECS_P13)
ajouter('7d6cf480', [P14_GRANDES, P14_IMAGES], SPECS_P14)
