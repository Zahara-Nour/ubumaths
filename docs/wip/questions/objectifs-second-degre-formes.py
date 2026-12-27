"""Écrit les modèles neufs des objectifs « Formes » (1 à 4) du second degré de 1re spé.

Paquets validés par David le 2026-12-27 : docs/wip/objectifs-chapitre-progress.md, « Les deux paquets ».
Un modèle « me tester » = un seul type de question. Les modèles publiés d'où viennent les variations
(45e47034, a9aece33, 5d8d9436) restent en place : ils servent encore à des séries.

- Case choix : `answer` d'une erreur prévue = indice de l'option dans l'ordre écrit.
- Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/objectifs-second-degre-formes.py scripts/questions/1spe-objectifs-second-degre-formes
⚠️ Relancé, il garde l'`id` déjà écrit en tête d'un fichier.
"""
import json
import os
import sys

DOSSIER = sys.argv[1]
FORMES = 'Fonctions > Second degré > formes'
CANONIQUE = {'pattern': 'u*($x+v)^2+w'}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


X = var('x', 'x|x')


def err(answer, label, message):
    return {'answer': answer, 'label': label, 'message': message}


def case(attendu, erreurs, forme=None):
    c = {'expectedAnswer': attendu}
    if forme:
        c['requiredForm'] = forme
    c['expectedErrors'] = erreurs
    return c


def variation(enonce, variables, cases, etapes, hint, conditions=None):
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': cases, 'correction': {'steps': etapes}, 'hint': hint}


def spec(desc, vi, reponses, statut, variables, message=None):
    attendu = {'status': statut}
    if statut == 'bad_form':
        attendu['constraintViolations'] = ['form']
    if message:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': reponses if isinstance(reponses, list) else [reponses], 'expected': attendu}


def ecrire(nom, titre, description, point, variations, specs, consigne=None, level=1, delay=60):
    chemin = os.path.join(DOSSIER, nom + '.json')
    m = {}
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            m['id'] = ancien['id']
    m.update({'rangement': {'noeud': FORMES, 'point': point}, 'title': titre,
              'description': description, 'grades': ['1_SPE'], 'level': level, 'delay': delay,
              'status': 'draft', 'shared': {'cleanCoefficients': True}})
    if consigne:
        m['exerciseInstruction'] = consigne
    m.update({'variations': variations, 'testSpecs': specs})
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


os.makedirs(DOSSIER, exist_ok=True)

# --- Objectif 1 : reconnaître -----------------------------------------------------------------

M_CUBE = 'Il y a un terme en $x^3$ : le degré est 3.'
M_REDUIT = 'Développe : les $x^2$ se simplifient, il reste une expression du premier degré.'
M_INVERSE = "$x^2$ est au dénominateur : ce n'est pas un polynôme."
COCHER = 'Coche toutes les expressions du second degré.\n\n```choix\nplusieurs: oui\n'
HINT1 = 'Imagine chaque expression développée et réduite : quelle est la plus grande puissance de $x$ ?'
v = {'a': 2, 'b': 3, 'c': 5, 'r': 4}
ecrire(
    'O1-cocher-second-degre', 'Cocher les expressions du second degré',
    'Quatre expressions, sous des formes variées : cocher celles du second degré.', '1SPE-243',
    [variation(
        COCHER + '- ${{c}}-{{a}}x^2$\n- ${{a}}(x-{{r}})(x+{{b}})$\n- $x^3+{{a}}x^2-{{c}}$\n- $(x+{{b}})^2-x^2$\n```',
        [var('a', '2..5'), var('b', '1..5'), var('c', '1..9'), var('r', '1..5')],
        [case('0;1', [err('2', 'Degré 3', M_CUBE), err('3', 'x² qui se simplifie', M_REDUIT)])],
        ['${{c}}-{{a}}x^2$ est de la forme $ax^2+bx+c$ avec $b=0$ : second degré.',
         '${{a}}(x-{{r}})(x+{{b}})$ se développe en ${{a}}x^2+\\cdots$ : second degré.',
         '$x^3+{{a}}x^2-{{c}}$ est de degré 3.',
         '$(x+{{b}})^2-x^2=x^2+{{eval:2*b}}x+{{eval:b^2}}-x^2={{eval:2*b}}x+{{eval:b^2}}$ : premier degré.'],
        HINT1),
     variation(
        COCHER + '- $(x-{{r}})^2+{{c}}$\n- ${{b}}x-x^2$\n- $\\dfrac{ {{a}} }{x^2}+{{b}}$\n- $x(x^2+{{c}})$\n```',
        [var('a', '2..5'), var('b', '2..7'), var('c', '1..9'), var('r', '1..5')],
        [case('0;1', [err('2', 'Inverse de x²', M_INVERSE),
                      err('3', 'Degré 3 caché', 'Développe : $x\\times x^2=x^3$, le degré est 3.')])],
        ['$(x-{{r}})^2+{{c}}$ est une forme canonique : second degré.',
         '${{b}}x-x^2$ est de la forme $ax^2+bx+c$ avec $a=-1$ et $c=0$ : second degré.',
         "$\\dfrac{ {{a}} }{x^2}+{{b}}$ a $x^2$ au dénominateur : ce n'est pas un polynôme.",
         '$x(x^2+{{c}})=x^3+{{c}}x$ est de degré 3.'],
        HINT1)],
    [spec('les deux bonnes', 0, '0;1', 'correct', v),
     spec('degré 3 coché', 0, '0;1;2', 'incorrect', v),
     spec('x² qui se simplifie coché', 0, '0;1;3', 'incorrect', v),
     spec('les deux bonnes', 1, '0;1', 'correct', v),
     spec('inverse de x² coché', 1, '0;1;2', 'incorrect', v),
     spec('degré 3 caché coché', 1, '0;1;3', 'incorrect', v)])

# --- Objectif 2 : développer ------------------------------------------------------------------

M_DOUBLE = 'Tu as oublié le double produit en développant le carré.'
M_SIGNE_DP = 'Attention au signe du double produit.'
M_A_PREMIER = "Le facteur devant la parenthèse multiplie tous les termes du carré, pas seulement le premier."
M_A_K = 'Le nombre ajouté à la fin est hors de la parenthèse : il ne se multiplie pas.'
HINT_CARRE = "Développe d'abord le carré avec une identité remarquable ; le facteur devant vient après."
v = {'a': 2, 'h': -1, 'k': 3, 'b': 4, 'c': 5}
ecrire(
    'O2a-developper-canonique', 'Développer une forme canonique, avec un facteur devant',
    'a(x − h)² + k avec a ≠ 1 → forme développée réduite.', '1SPE-243',
    [variation(
        '$${{eval:a*(x-h)^2}}{{eval:k;+}}=?$$',
        [X, var('a', '-3..3!0,1'), var('h', '1..5;±'), var('k', '1..9;±'),
         var('b', 'eval:-2*a*h'), var('c', 'eval:a*h^2+k')],
        [case('{{eval:a*x^2+b*x+c}}', [
            err('{{eval:a*x^2+c}}', 'Double produit oublié', M_DOUBLE),
            err('{{eval:a*x^2-2*h*x+h^2+k}}', 'Facteur appliqué au premier terme seulement', M_A_PREMIER),
            err('{{eval:a*x^2+b*x+a*h^2+a*k}}', 'Constante multipliée aussi', M_A_K)])],
        ['On développe le carré, puis on multiplie par ${{a}}$.',
         '$$\\begin{align}{{eval:a*(x-h)^2}}{{eval:k;+}} &= {{if:a==-1|-|{{a}}}}({{eval:x^2-2*h*x+h^2}}){{eval:k;+}} \\\\ '
         '&= {{if:a==-1|-|{{a}}}}x^2{{eval:b;+}}x{{eval:a*h^2;+}}{{eval:k;+}} \\\\ &= {{eval:a*x^2+b*x+c}}\\end{align}$$'],
        HINT_CARRE, ['c != 0'])],
    [spec('2(x+1)²+3', 0, '2x^2+4x+5', 'correct', v),
     spec('ordre croissant', 0, '5+4x+2x^2', 'correct', v),
     spec('non réduit', 0, '2x^2+4x+2+3', 'bad_form', v),
     spec('énoncé recopié', 0, '2(x+1)^2+3', 'bad_form', v),
     spec('double produit oublié', 0, '2x^2+5', 'incorrect', v, M_DOUBLE),
     spec('facteur au premier terme seulement', 0, '2x^2+2x+4', 'incorrect', v, M_A_PREMIER),
     spec('constante multipliée', 0, '2x^2+4x+8', 'incorrect', v, M_A_K),
     spec('a = −3', 0, '-3x^2+12x-13', 'correct', {'a': -3, 'h': 2, 'k': -1, 'b': 12, 'c': -13})],
    consigne='Développe et réduis.', level=2)

M_A_OUBLI = 'Tu as oublié de multiplier par le facteur placé devant les parenthèses.'
M_A_CARRE = "Le facteur ne multiplie qu'une seule des deux parenthèses, pas les deux."
M_SIGNE_X = 'Attention au signe du terme en $x$.'
v = {'a': 2, 'r': 3, 's': -1, 'b': -4, 'c': -6}
ecrire(
    'O2b-developper-factorisee', 'Développer une forme factorisée, avec un facteur devant',
    'a(x − r)(x − s) avec a ≠ 1 → forme développée réduite.', '1SPE-243',
    [variation(
        '$${{if:a==-1|-|{{a}}}}(x{{eval:-r;+}})(x{{eval:-s;+}})=?$$',
        [X, var('a', '-3..3!0,1'), var('r', '1..5;±'), var('s', '1..5;±'),
         var('b', 'eval:-a*(r+s)'), var('c', 'eval:a*r*s')],
        [case('{{eval:a*x^2+b*x+c}}', [
            err('{{eval:x^2-(r+s)*x+r*s}}', 'Facteur oublié', M_A_OUBLI),
            err('{{eval:a^2*x^2-a^2*(r+s)*x+a^2*r*s}}', 'Facteur distribué deux fois', M_A_CARRE),
            err('{{eval:a*x^2-b*x+c}}', 'Signe du terme en x', M_SIGNE_X)])],
        ["On développe d'abord le produit des deux parenthèses, puis on multiplie par ${{a}}$.",
         '$$\\begin{align}{{if:a==-1|-|{{a}}}}(x{{eval:-r;+}})(x{{eval:-s;+}}) &= '
         '{{if:a==-1|-|{{a}}}}({{eval:x^2-(r+s)*x+r*s}}) \\\\ &= {{eval:a*x^2+b*x+c}}\\end{align}$$'],
        'Développe les deux parenthèses entre elles ; le facteur devant vient après.',
        ['r != s && r != -s'])],
    [spec('2(x−3)(x+1)', 0, '2x^2-4x-6', 'correct', v),
     spec('développement partiel', 0, '2(x^2-2x-3)', 'bad_form', v),
     spec('facteur oublié', 0, 'x^2-2x-3', 'incorrect', v, M_A_OUBLI),
     spec('facteur distribué deux fois', 0, '4x^2-8x-12', 'incorrect', v, M_A_CARRE),
     spec('signe du terme en x', 0, '2x^2+4x-6', 'incorrect', v, M_SIGNE_X),
     spec('a = −2', 0, '-2x^2-6x+8', 'correct', {'a': -2, 'r': -4, 's': 1, 'b': -6, 'c': 8})],
    consigne='Développe et réduis.', level=2)

M_CARRE_H = "Le carré d'un nombre est positif, même après un signe moins."
v = {'h': 4, 'k': -5, 'b': -8, 'c': 11}
ecrire(
    'O2c-developper-carre', 'Développer une forme canonique simple',
    '(x − h)² + k → forme développée réduite.', '1SPE-243',
    [variation(
        '$$(x{{eval:-h;+}})^2{{eval:k;+}}=?$$',
        [X, var('h', '1..7;±'), var('k', '1..9;±'), var('b', 'eval:-2*h'), var('c', 'eval:h^2+k')],
        [case('{{eval:x^2+b*x+c}}', [
            err('{{eval:x^2+c}}', 'Double produit oublié', M_DOUBLE),
            err('{{eval:x^2-b*x+c}}', 'Signe du double produit', M_SIGNE_DP),
            err('{{eval:x^2+b*x-h^2+k}}', 'Carré compté négatif', M_CARRE_H)])],
        ['On développe le carré, puis on réduit.',
         '$$\\begin{align}(x{{eval:-h;+}})^2{{eval:k;+}} &= {{eval:x^2-2*h*x+h^2}}{{eval:k;+}} \\\\ '
         '&= {{eval:x^2+b*x+c}}\\end{align}$$'],
        "$(a+b)^2=a^2+2ab+b^2$ et $(a-b)^2=a^2-2ab+b^2$.", ['c != 0'])],
    [spec('(x−4)²−5', 0, 'x^2-8x+11', 'correct', v),
     spec('double produit oublié', 0, 'x^2+11', 'incorrect', v, M_DOUBLE),
     spec('signe du double produit', 0, 'x^2+8x+11', 'incorrect', v, M_SIGNE_DP),
     spec('carré compté négatif', 0, 'x^2-8x-21', 'incorrect', v, M_CARRE_H)],
    consigne='Développe et réduis.')

v = {'n': 1, 'h': 4, 'k': 3, 'b': -4, 'c': 11}
ecrire(
    'O2d-developper-fraction', 'Développer une forme canonique, avec une fraction devant',
    'a(x − h)² + k avec a = n/2 et h pair : coefficients entiers sauf le premier.', '1SPE-243',
    [variation(
        '$${{if:n<0|-|}}\\dfrac{ {{eval:abs(n)}} }{2}(x{{eval:-h;+}})^2{{eval:k;+}}=?$$',
        [X, var('n', '1|3|-1|-3'), var('h', '2|4|6|-2|-4|-6'), var('k', '1..9;±'),
         var('b', 'eval:-n*h'), var('c', 'eval:n*h^2/2+k')],
        [case('{{eval:n/2*x^2+b*x+c}}', [
            err('{{eval:n/2*x^2+c}}', 'Double produit oublié', M_DOUBLE),
            err('{{eval:n/2*x^2-2*h*x+h^2+k}}', 'Facteur appliqué au premier terme seulement', M_A_PREMIER),
            err('{{eval:n/2*x^2-b*x+c}}', 'Signe du double produit', M_SIGNE_DP)])],
        ['On développe le carré : $(x{{eval:-h;+}})^2={{eval:x^2-2*h*x+h^2}}$.',
         'On multiplie chaque terme par ${{eval:n/2}}$, puis on réduit : ${{eval:n/2*x^2+b*x+c}}$.'],
        HINT_CARRE, ['c != 0'])],
    [spec('1/2(x−4)²+3', 0, '\\frac{1}{2}x^2-4x+11', 'correct', v),
     spec('double produit oublié', 0, '\\frac{1}{2}x^2+11', 'incorrect', v, M_DOUBLE),
     spec('facteur au premier terme seulement', 0, '\\frac{1}{2}x^2-8x+19', 'incorrect', v, M_A_PREMIER),
     spec('signe du double produit', 0, '\\frac{1}{2}x^2+4x+11', 'incorrect', v, M_SIGNE_DP)],
    consigne='Développe et réduis.', level=2)

# --- Objectif 3 : forme canonique -------------------------------------------------------------

CANON = 'La forme canonique de $P(x)={{eval:%s}}$ est $P(x)=?$.'
M_SIGNE_A = 'Attention au signe dans la parenthèse : développe pour vérifier le terme en $x$.'
M_C = "Tu as gardé le terme constant de départ : il faut encore retirer le carré que tu as ajouté."
M_PLUS = 'Le carré ajouté pour compléter se retire ensuite, il ne se rajoute pas.'
v = {'h': 3, 'k': -2, 'b': -6, 'c': 7}
ecrire(
    'O3a-canonique-unitaire', 'Trouver la forme canonique, x² seul',
    'x² + bx + c, b pair → (x − h)² + k.', '1SPE-246',
    [variation(
        CANON % 'x^2+b*x+c',
        [X, var('h', '1..5;±'), var('k', '1..9;±'), var('b', 'eval:-2*h'), var('c', 'eval:h^2+k')],
        [case('(x{{eval:-h;+}})^2{{eval:k;+}}', [
            err('(x{{eval:h;+}})^2{{eval:k;+}}', 'Signe dans la parenthèse', M_SIGNE_A),
            err('(x{{eval:-h;+}})^2{{eval:c;+}}', 'Terme constant gardé', M_C),
            err('(x{{eval:-h;+}})^2{{eval:c+h^2;+}}', 'Carré ajouté au lieu de retiré', M_PLUS)], CANONIQUE)],
        ['On complète le carré : $(x{{eval:-h;+}})^2={{eval:x^2+b*x+h^2}}$, donc '
         '${{eval:x^2+b*x}}=(x{{eval:-h;+}})^2-{{eval:h^2}}$.',
         '$$\\begin{align}P(x) &= (x{{eval:-h;+}})^2-{{eval:h^2}}{{eval:c;+}} \\\\ '
         '&= (x{{eval:-h;+}})^2{{eval:k;+}}\\end{align}$$'],
        "Les deux premiers termes sont le début d'un carré : lequel ?", ['c != 0'])],
    [spec('x²−6x+7', 0, '(x-3)^2-2', 'correct', v),
     spec('ordre des termes', 0, '-2+(x-3)^2', 'correct', v),
     spec('énoncé recopié', 0, 'x^2-6x+7', 'bad_form', v),
     spec('signe dans la parenthèse', 0, '(x+3)^2-2', 'incorrect', v, M_SIGNE_A),
     spec('terme constant gardé', 0, '(x-3)^2+7', 'incorrect', v, M_C),
     spec('carré ajouté', 0, '(x-3)^2+16', 'incorrect', v, M_PLUS)], delay=90)

A = '{{if:a==-1|-|{{a}}}}'
M_A_PERDU = 'Tu as perdu le coefficient de $x^2$.'
M_A_CONST = "Le carré retiré est dans la parenthèse : il se multiplie aussi par le facteur placé devant."
v = {'a': -2, 'h': 1, 'k': 5, 'b': 4, 'c': 3}
ecrire(
    'O3b-canonique-facteur', 'Trouver la forme canonique, avec un coefficient devant x²',
    'ax² + bx + c, a ≠ 1, tout entier → a(x − h)² + k.', '1SPE-246',
    [variation(
        CANON % 'a*x^2+b*x+c',
        [X, var('a', '-3..3!0,1'), var('h', '1..4;±'), var('k', '1..9;±'),
         var('b', 'eval:-2*a*h'), var('c', 'eval:a*h^2+k')],
        [case(A + '(x{{eval:-h;+}})^2{{eval:k;+}}', [
            err('(x{{eval:-h;+}})^2{{eval:k;+}}', 'Coefficient perdu', M_A_PERDU),
            err(A + '(x{{eval:h;+}})^2{{eval:k;+}}', 'Signe dans la parenthèse', M_SIGNE_A),
            err(A + '(x{{eval:-h;+}})^2{{eval:c-h^2;+}}', 'Carré retiré sans le facteur', M_A_CONST)], CANONIQUE)],
        ['On met ${{a}}$ en facteur dans les deux premiers termes : '
         '$P(x)=' + A + '\\left({{eval:x^2-2*h*x}}\\right){{eval:c;+}}$.',
         'On complète le carré : ${{eval:x^2-2*h*x}}=(x{{eval:-h;+}})^2-{{eval:h^2}}$.',
         '$$\\begin{align}P(x) &= ' + A + '\\left[(x{{eval:-h;+}})^2-{{eval:h^2}}\\right]{{eval:c;+}} \\\\ '
         '&= ' + A + '(x{{eval:-h;+}})^2{{eval:-a*h^2;+}}{{eval:c;+}} \\\\ '
         '&= ' + A + '(x{{eval:-h;+}})^2{{eval:k;+}}\\end{align}$$'],
        "Mets d'abord le coefficient de $x^2$ en facteur dans les deux premiers termes.",
        ['c != 0', 'c != h^2'])],
    [spec('−2x²+4x+3', 0, '-2(x-1)^2+5', 'correct', v),
     spec('mélange', 0, '-2(x^2-2x+1)+5', 'bad_form', v),
     spec('coefficient perdu', 0, '(x-1)^2+5', 'incorrect', v, M_A_PERDU),
     spec('signe dans la parenthèse', 0, '-2(x+1)^2+5', 'incorrect', v, M_SIGNE_A),
     spec('carré retiré sans le facteur', 0, '-2(x-1)^2+2', 'incorrect', v, M_A_CONST),
     spec('a = 3', 0, '3(x+2)^2-4', 'correct', {'a': 3, 'h': -2, 'k': -4, 'b': 12, 'c': 8})],
    level=2, delay=120)

M_MOITIE = "Il faut la moitié du coefficient de $x$ dans la parenthèse."
v = {'b': 3, 'c': 1}
ecrire(
    'O3c-canonique-impair', 'Trouver la forme canonique, coefficient de x impair',
    'x² + bx + c, b impair : fractions.', '1SPE-246',
    [variation(
        CANON % 'x^2+b*x+c',
        [X, var('b', '1|3|5|7|-1|-3|-5|-7'), var('c', '1..9;±')],
        [case('(x{{eval:b/2;+}})^2{{eval:c-b^2/4;+}}', [
            err('(x{{eval:b;+}})^2{{eval:c-b^2;+}}', 'Coefficient non divisé par 2', M_MOITIE),
            err('(x{{eval:-b/2;+}})^2{{eval:c-b^2/4;+}}', 'Signe dans la parenthèse', M_SIGNE_A),
            err('(x{{eval:b/2;+}})^2{{eval:c;+}}', 'Terme constant gardé', M_C)], CANONIQUE)],
        ['On complète le carré : $\\left(x{{eval:b/2;+}}\\right)^2={{eval:x^2+b*x+b^2/4}}$, donc '
         '${{eval:x^2+b*x}}=\\left(x{{eval:b/2;+}}\\right)^2-{{eval:b^2/4}}$.',
         '$$\\begin{align}P(x) &= \\left(x{{eval:b/2;+}}\\right)^2-{{eval:b^2/4}}{{eval:c;+}} \\\\ '
         '&= \\left(x{{eval:b/2;+}}\\right)^2{{eval:c-b^2/4;+}}\\end{align}$$'],
        'La moitié du coefficient de $x$ va dans la parenthèse, même si ce n\'est pas un entier.',
        ['c != b^2'])],
    [spec('x²+3x+1', 0, '(x+\\frac{3}{2})^2-\\frac{5}{4}', 'correct', v),
     spec('décimaux', 0, '(x+1{,}5)^2-1{,}25', 'correct', v),
     spec('non divisé par 2', 0, '(x+3)^2-8', 'incorrect', v, M_MOITIE),
     spec('signe dans la parenthèse', 0, '(x-\\frac{3}{2})^2-\\frac{5}{4}', 'incorrect', v, M_SIGNE_A),
     spec('terme constant gardé', 0, '(x+\\frac{3}{2})^2+1', 'incorrect', v, M_C)], level=2, delay=120)

M_MILIEU = 'Le sommet est au milieu des deux racines ; attention au signe dans la parenthèse.'
M_BETA_S = "Calcule l'image du milieu des racines ; attention au signe."
M_BETA_A = "Tu as oublié le facteur placé devant en calculant l'image du milieu des racines."
v = {'a': 2, 'k': 2, 'p': 1, 'q': -8, 'r': -1, 's': 3}
ecrire(
    'O3d-canonique-depuis-factorisee', 'Passer de la forme factorisée à la forme canonique',
    'a(x − r)(x − s) → a(x − h)² + k, par le milieu des racines.', '1SPE-246',
    [variation(
        'La forme canonique de $P(x)={{a}}(x{{eval:-r;+}})(x{{eval:-s;+}})$ est $P(x)=?$.',
        [X, var('a', '2..4;±'), var('r', '-5..3'), var('k', '1..4'), var('s', 'eval:r+2*k'),
         var('p', 'eval:r+k'), var('q', 'eval:-a*k^2')],
        [case('{{a}}(x{{eval:-p;+}})^2{{eval:q;+}}', [
            err('{{a}}(x{{eval:-p;+}})^2{{eval:-q;+}}', 'Signe du second terme', M_BETA_S),
            err('{{a}}(x{{eval:-p;+}})^2{{eval:-k^2;+}}', "Facteur oublié dans l'image", M_BETA_A),
            err('{{a}}(x{{eval:p;+}})^2{{eval:q;+}}', 'Signe dans la parenthèse', M_MILIEU)], CANONIQUE)],
        ["Le sommet est au milieu des racines ${{r}}$ et ${{s}}$ : son abscisse est ${{p}}$.",
         '$P({{p}})={{a}}\\times{{eval:p-r;()}}\\times{{eval:p-s;()}}={{q}}$.',
         'Donc $P(x)={{a}}(x{{eval:-p;+}})^2{{eval:q;+}}$.'],
        "L'abscisse du sommet est le milieu des deux racines ; l'autre nombre est l'image de ce milieu.",
        ['r != 0', 's != 0', 'p != 0'])],
    [spec('2(x+1)(x−3)', 0, '2(x-1)^2-8', 'correct', v),
     spec('signe du second terme', 0, '2(x-1)^2+8', 'incorrect', v, M_BETA_S),
     spec("facteur oublié dans l'image", 0, '2(x-1)^2-4', 'incorrect', v, M_BETA_A),
     spec('signe dans la parenthèse', 0, '2(x+1)^2-8', 'incorrect', v, M_MILIEU)], level=2, delay=120)

M_DEMI = "C'est le double produit : prends la moitié du coefficient de $x$."
M_CARRE = "Le nombre à retirer est le carré de celui de la parenthèse."
steps_e = ['$(x%s{{h}})^2=x^2%s{{eval:2*h}}x+{{eval:h^2}}$.',
           'Donc $x^2%s{{eval:2*h}}x=(x%s{{h}})^2-{{eval:h^2}}$.']


def completer(signe):
    s = [steps_e[0] % (signe, signe), steps_e[1] % (signe, signe)]
    return variation(
        '$$x^2' + signe + '{{eval:2*h}}x=(x' + signe + '?)^2-?$$', [var('h', '3..9')],
        [case('{{h}}', [err('{{eval:2*h}}', 'Coefficient non divisé par 2', M_DEMI)]),
         case('{{eval:h^2}}', [err('{{eval:2*h}}', 'Double au lieu du carré', M_CARRE),
                               err('{{h}}', 'Carré oublié', M_CARRE)])],
        s, 'Développe le carré de droite : son double produit doit donner le terme en $x$.')


v = {'h': 3}
ecrire(
    'O3e-completer-le-carre', 'Compléter le début d\'un carré',
    'x² ± 2hx = (x ± h)² − h² : deux cases.', '1SPE-246',
    [completer('-'), completer('+')],
    [s for i in (0, 1) for s in (
        spec('h = 3', i, ['3', '9'], 'correct', v),
        spec('non divisé par 2', i, ['6', '9'], 'incorrect', v, M_DEMI),
        spec('double au lieu du carré', i, ['3', '6'], 'incorrect', v, M_CARRE),
        spec('carré oublié', i, ['3', '3'], 'incorrect', v, M_CARRE))],
    consigne='Complète.')

# --- Objectif 4 : choisir la forme ------------------------------------------------------------

DEV, FAC, CAN = ('$f(x)={{eval:a*x^2+b*x+c}}$', '$f(x)={{a}}(x{{eval:-r;+}})(x{{eval:-s;+}})$',
                 '$f(x)={{a}}(x{{eval:-p;+}})^2{{eval:q;+}}$')
VARS4 = [X, var('a', '2..4;±'), var('r', '-5..3'), var('k', '1..4'), var('s', 'eval:r+2*k'),
         var('p', 'eval:r+k'), var('q', 'eval:-a*k^2'), var('b', 'eval:-a*(r+s)'), var('c', 'eval:a*r*s')]
V4 = {'a': 2, 'r': -1, 'k': 2, 's': 3, 'p': 1, 'q': -8, 'b': -4, 'c': -6}


def choisir(nom, titre, but, bonne, mauvaises, etape, hint):
    ecrire(nom, titre, 'Trois écritures de f avec des nombres : laquelle choisir pour ' + but + '.', '1SPE-254',
           [variation(
               'Voici trois écritures de la même fonction $f$. Coche la plus pratique pour ' + but + '.\n\n'
               '```choix\n- ' + '\n- '.join([bonne] + [m[0] for m in mauvaises]) + '\n```',
               VARS4, [case('0', [err(str(i + 1), m[1], m[2]) for i, m in enumerate(mauvaises)])],
               [etape], hint, ['r != 0', 's != 0', 'p != 0'])],
           [spec('la bonne écriture', 0, '0', 'correct', V4)] +
           [spec(m[1], 0, str(i + 1), 'incorrect', V4, m[2]) for i, m in enumerate(mauvaises)], delay=30)


choisir('O4a-forme-pour-les-racines', 'Choisir la forme pour résoudre f(x) = 0', 'résoudre $f(x)=0$', FAC,
        [(DEV, 'Forme développée', "Avec cette écriture, il faudrait calculer le discriminant : une autre donne les solutions directement."),
         (CAN, 'Forme canonique', "Avec cette écriture, il faudrait encore isoler le carré : une autre donne les solutions directement.")],
        "La forme factorisée donne une équation produit nul : les solutions ${{r}}$ et ${{s}}$ se lisent directement.",
        'Quelle écriture donne une équation que tu sais résoudre sans calcul ?')
choisir('O4b-forme-pour-le-sommet', 'Choisir la forme pour trouver le sommet',
        'trouver le sommet de la parabole', CAN,
        [(DEV, 'Forme développée', "Avec cette écriture, il faudrait calculer l'abscisse du sommet, puis son image."),
         (FAC, 'Forme factorisée', "Avec cette écriture, il faudrait calculer le milieu des racines, puis son image.")],
        'La forme canonique donne le sommet directement : $S({{p}}\\,;{{q}})$.',
        'Quelle écriture montre les deux coordonnées du sommet ?')
choisir('O4c-forme-pour-image-de-zero', 'Choisir la forme pour calculer f(0)', 'calculer $f(0)$', DEV,
        [(FAC, 'Forme factorisée', "Avec cette écriture, il reste un produit à calculer : une autre donne le résultat sans calcul."),
         (CAN, 'Forme canonique', "Avec cette écriture, il reste un carré à calculer : une autre donne le résultat sans calcul.")],
        'Dans la forme développée, les termes en $x$ valent $0$ : $f(0)={{c}}$, sans calcul.',
        'Remplace $x$ par $0$ dans chaque écriture : où reste-t-il le moins de calcul ?')
