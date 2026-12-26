"""Écrit N1 du chantier automatismes-lycee-geometrie dans
scripts/questions/automatismes-lycee-geometrie-neufs/ (brouillon, jamais publié par ce script).

Fiche validée (docs/archive/wip/automatismes-lycee-geometrie/automatismes-lycee-geometrie-fiches.md, § Modèle neuf, N1).
Modèle de Seconde : grades ["2"], niveau 1, `rangement` écrit dans le fichier (nœud, point nul : hors
programme, comme h1-enigmes-puissances), ni theme, ni domain, ni subdomain, ni id.
Forme et règles : docs/pratiques/couvrir-un-niveau.md § 3 bis et § 5.

N1 « Longueur exacte avec un angle remarquable » (3 variations). Triangle rectangle en son premier
sommet (lettres tirées : ABC, RST ou EFG, variable `s`, figure à gauche ou à droite, variable `o`),
angle donné au deuxième sommet (variable `b`), figure comme celle de 57c73be1 (hypoténuse de 7 unités
de dessin, fenêtre de largeur 10 et de hauteur adaptée à l'angle : le triangle reste dans le cadre).
- v1 : angle de 60° ou 30°, hypoténuse de 2k cm (k de 2 à 8). Côté cherché dont la valeur est entière :
  AB si l'angle est de 60° (cosinus), AC s'il est de 30° (sinus) ; réponse k. Case nombre ordinaire.
- v2 : même énoncé, côté qui demande √3 : AC si 60° (sinus), AB si 30° (cosinus) ; réponse k√3.
  Forme `exactReduced` (« toute écriture exacte réduite ») : √3 × k, k√3, √(3k²) simplifiable refusé
  avec « Simplifie la racine. » ; une valeur approchée (5,196) n'a pas la valeur exacte : fausse.
- v3 : angle de 45° ou 60°, côté AB (adjacent) de a cm (a de 2 à 12) : AC par la tangente, a ou a√3.
  Même forme `exactReduced`.
Aucune variable `e` ni `i`.

ÉCART À LA FICHE : la fiche dit « forme a√3 attendue ». La forme `exactReduced` (convention du moteur,
comme n4-calculer-expression-valeur-donnee) juge par la valeur : √3 × a et a × √3 sont de même valeur mais
valent `unoptimal_form` (½ point), la forme a√3 est la seule pleinement juste ; √48 ou 2×2√3 sont
refusés (`bad_form`). Une valeur approchée (5,196) est fausse.

Contrôles faits par le script sur TOUS les tirages : erreur prévue jamais égale à la bonne réponse,
deux erreurs jamais confondues ; chaque triangle tient dans la fenêtre (marge de 1 unité de dessin).

Usage : python3 docs/wip/questions/automatismes-lycee-geometrie-neufs.py [dossier]
"""
import json
import os
import sys
from math import cos, pi, sin, sqrt

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else 'scripts/questions/automatismes-lycee-geometrie-neufs'
NOEUD = 'Géométrie > Trigonométrie du triangle rectangle > calcul de longueurs'


# =============================================================================================
# Outils
# =============================================================================================

def chaine(nom, table, defaut):
    """Chaîne de `{{if}}` : table = [(valeur, texte), …] ; `defaut` si aucune valeur ne convient."""
    s = defaut
    for valeur, texte in reversed(table):
        s = '{{if:' + nom + '==' + str(valeur) + '|' + texte + '|' + s + '}}'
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
            'expected': attendu, 'answers': answers}


# Lettres du triangle : sommet de l'angle droit, sommet de l'angle donné, troisième sommet
P0 = chaine('s', [(0, 'A'), (1, 'R')], 'E')
P1 = chaine('s', [(0, 'B'), (1, 'S')], 'F')
P2 = chaine('s', [(0, 'C'), (1, 'T')], 'G')
TRI = P0 + P1 + P2
ANGLE = '\\widehat{' + P0 + P1 + P2 + '}'  # comme 57c73be1 : l'angle porte le nom des trois sommets
COTE_A = P0 + P1   # côté adjacent à l'angle donné (de l'angle droit à l'angle donné)
COTE_B = P0 + P2   # côté opposé à l'angle donné
HYP = P1 + P2


def figure():
    """Triangle rectangle en P0, angle b en P1, hypoténuse de 7 unités de dessin (comme 57c73be1)."""
    cb = '{{eval:round(100*(1+7*cos(b*\\pi/180)))/100;d}}'
    sb = '{{eval:round(100*(1+7*sin(b*\\pi/180)))/100;d}}'
    haut = '{{eval:round(10*(2.2+7*sin(b*\\pi/180)))/10;d}}'
    return ('```figure\nfenetre: 0 ; 10 ; 0 ; ' + haut + '\n'
            'description: Triangle ' + TRI + ' rectangle en ' + P0 + ', angle en ' + P1 + ' marqué.\n---\n'
            + P0 + ' = point({{if:o==0|1|9}}, 1, etiquette="{{if:o==0|bas-gauche|bas-droite}}")\n'
            + P1 + ' = point({{if:o==0|' + cb + '|10 - (' + cb + ')}}, 1, etiquette="{{if:o==0|bas-droite|bas-gauche}}")\n'
            + P2 + ' = point({{if:o==0|1|9}}, ' + sb + ', etiquette="{{if:o==0|haut-gauche|haut-droite}}")\n'
            'segment(' + P0 + ', ' + P1 + ')\nsegment(' + P1 + ', ' + P2 + ')\nsegment(' + P2 + ', ' + P0 + ')\n'
            'angle(' + P1 + ', ' + P0 + ', ' + P2 + ', marque="carre")\n'
            'angle(' + P2 + ', ' + P1 + ', ' + P0 + ')\n```')


def variation(statement, variables, conditions, blank, steps, hint):
    return {'statement': statement, 'variables': variables, 'conditions': conditions,
            'blanks': [blank], 'correction': {'steps': steps}, 'hint': hint}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


COMMUNES = [var('s', '0..2'), var('o', '0..1')]


# =============================================================================================
# Valeurs numériques (contrôle des tirages)
# =============================================================================================

R3, R2 = sqrt(3), sqrt(2)


def tirages_v1():
    for b in (30, 60):
        for k in range(2, 9):
            yield {'b': b, 'k': k}


def tirages_v3():
    for b in (45, 60):
        for a in range(2, 13):
            yield {'b': b, 'a': a}


def valeurs_v1(t):
    k = t['k']
    return k, [k * R3, 4 * k, k * R2]


def valeurs_v2(t):
    k = t['k']
    return k * R3, [k, 4 * k * R3 / 3, round(1000 * k * R3) / 1000]


def valeurs_v3(t):
    a, b = t['a'], t['b']
    bonne = a if b == 45 else a * R3
    sinus = a * R2 / 2 if b == 45 else a * R3 / 2
    hyp = a * R2 if b == 45 else 2 * a
    autre = a * R3 if b == 45 else a
    return bonne, [sinus, hyp, autre]


def controle(nom, tirages, valeurs):
    n = 0
    for t in tirages:
        bonne, erreurs = valeurs(t)
        assert all(abs(e - bonne) > 1e-9 for e in erreurs), (nom, t)
        for i in range(3):
            for j in range(i + 1, 3):
                assert abs(erreurs[i] - erreurs[j]) > 1e-9, (nom, t, i, j)
        n += 1
    print(f'{nom} : {n} tirages, erreurs prévues toutes distinctes de la bonne réponse et entre elles')


def controle_cadre():
    """Le triangle tient dans la fenêtre de 10 de large (marge d'une unité) pour chaque angle."""
    for b in (30, 45, 60):
        largeur = 1 + 7 * cos(b * pi / 180)
        haut = 1 + 7 * sin(b * pi / 180)
        assert 1 <= largeur <= 9 and haut <= 2.2 + 7 * sin(b * pi / 180) - 1, b
    print('Figures : triangle dans le cadre pour 30°, 45° et 60°')


# =============================================================================================
# v1, v2 : angle de 30° ou 60°, hypoténuse donnée
# =============================================================================================

def enonce_hypotenuse(cherche, consigne):
    return ('Le triangle $' + TRI + '$ est rectangle en $' + P0 + '$. On donne $' + ANGLE +
            ' = {{b}}^{\\circ}$ et $' + HYP + ' = {{eval:2*k}}~\\unit{cm}$. ' + consigne + '\n\n'
            + figure() + '\n\n$' + cherche + ' = ?~\\unit{cm}$')


def v1():
    cote = chaine('b', [(60, COTE_A)], COTE_B)
    fonc = chaine('b', [(60, '\\cos')], '\\sin')
    rapport = chaine('b', [(60, '\\dfrac{' + COTE_A + '}{' + HYP + '}')], '\\dfrac{' + COTE_B + '}{' + HYP + '}')
    place = chaine('b', [(60, 'adjacent'), (30, 'opposé')], '')
    stmt = enonce_hypotenuse(cote, 'Calcule $' + cote + '$ (valeur exacte).')
    steps = [
        'Dans le triangle $' + TRI + '$ rectangle en $' + P0 + '$, le côté $[' + cote + ']$ est **' + place +
        '** à l\'angle de ${{b}}^\\circ$ et $[' + HYP + ']$ est l\'hypoténuse : on utilise le **' +
        chaine('b', [(60, 'cosinus')], 'sinus') + '**. $$' + fonc + '({{b}}^\\circ) = ' + rapport + '$$',
        'On connaît ' + chaine('b', [(60, '$\\cos 60^\\circ=\\dfrac12$')], '$\\sin 30^\\circ=\\dfrac12$') +
        ' : $$' + cote + ' = ' + HYP + ' \\times ' + fonc + '({{b}}^\\circ) = {{eval:2*k}} \\times \\dfrac12 = ' +
        couleur('{{k}}~\\unit{cm}') + '$$',
    ]
    hint = ('Repère le côté cherché par rapport à l\'angle donné (adjacent ou opposé), puis choisis entre '
            'cosinus et sinus. Les valeurs de cos, sin et tan de 30°, 45° et 60° se retiennent.')
    erreurs = [
        {'answer': '{{k}}\\sqrt{3}',
         'message': 'Tu as échangé le cosinus et le sinus : $\\cos 60^\\circ=\\sin 30^\\circ=\\dfrac12$ '
                    'et $\\sin 60^\\circ=\\cos 30^\\circ=\\dfrac{\\sqrt{3}}{2}$.',
         'label': 'cos et sin échangés'},
        {'answer': '{{eval:4*k}}',
         'message': 'Tu as divisé l\'hypoténuse par le cosinus (ou le sinus) : le côté cherché est plus '
                    'court que l\'hypoténuse, on multiplie.',
         'label': 'Rapport inversé'},
        {'answer': '{{k}}\\sqrt{2}',
         'message': 'Tu as pris la valeur d\'un angle de $45^\\circ$ : ici l\'angle vaut ${{b}}^\\circ$ '
                    'et sa valeur est $\\dfrac12$ ou $\\dfrac{\\sqrt{3}}{2}$.',
         'label': 'Valeur de 45°'},
    ]
    blank = {'expectedAnswer': '{{k}}', 'expectedErrors': erreurs}
    return variation(stmt, COMMUNES + [var('b', '30|60'), var('k', '2..8')], [], blank, steps, hint)


def v2():
    cote = chaine('b', [(60, COTE_B)], COTE_A)
    fonc = chaine('b', [(60, '\\sin')], '\\cos')
    rapport = chaine('b', [(60, '\\dfrac{' + COTE_B + '}{' + HYP + '}')], '\\dfrac{' + COTE_A + '}{' + HYP + '}')
    place = chaine('b', [(60, 'opposé')], 'adjacent')
    stmt = enonce_hypotenuse(cote, 'Calcule $' + cote + '$ : donne la valeur exacte, sous la forme '
                             '$a\\sqrt{3}$ avec $a$ entier.')
    steps = [
        'Dans le triangle $' + TRI + '$ rectangle en $' + P0 + '$, le côté $[' + cote + ']$ est **' + place +
        '** à l\'angle de ${{b}}^\\circ$ et $[' + HYP + ']$ est l\'hypoténuse : on utilise le **' +
        chaine('b', [(60, 'sinus')], 'cosinus') + '**. $$' + fonc + '({{b}}^\\circ) = ' + rapport + '$$',
        'On connaît ' + chaine('b', [(60, '$\\sin 60^\\circ=\\dfrac{\\sqrt{3}}{2}$')],
                               '$\\cos 30^\\circ=\\dfrac{\\sqrt{3}}{2}$') +
        ' : $$' + cote + ' = ' + HYP + ' \\times ' + fonc + '({{b}}^\\circ) = {{eval:2*k}} \\times '
        '\\dfrac{\\sqrt{3}}{2} = ' + couleur('{{k}}\\sqrt{3}~\\unit{cm}') + '$$',
    ]
    hint = ('Repère le côté cherché par rapport à l\'angle donné (adjacent ou opposé), puis choisis entre '
            'cosinus et sinus. Garde $\\sqrt{3}$ dans le résultat : ne calcule pas de valeur approchée.')
    erreurs = [
        {'answer': '{{k}}',
         'message': 'Tu as échangé le cosinus et le sinus : $\\cos 60^\\circ=\\sin 30^\\circ=\\dfrac12$ '
                    'et $\\sin 60^\\circ=\\cos 30^\\circ=\\dfrac{\\sqrt{3}}{2}$.',
         'label': 'cos et sin échangés'},
        {'answer': '\\frac{ {{eval:4*k}}\\sqrt{3} }{3}',
         'message': 'Tu as divisé l\'hypoténuse par le sinus (ou le cosinus) : le côté cherché est plus '
                    'court que l\'hypoténuse, on multiplie.',
         'label': 'Rapport inversé'},
        {'answer': '{{eval:round(1000*k*sqrt(3))/1000;d}}',
         'message': 'Tu as donné une valeur approchée : la consigne demande la valeur exacte, avec '
                    '$\\sqrt{3}$.',
         'label': 'Valeur approchée'},
    ]
    blank = {'expectedAnswer': '{{k}}\\sqrt{3}', 'requiredForm': 'exactReduced', 'expectedErrors': erreurs}
    return variation(stmt, COMMUNES + [var('b', '30|60'), var('k', '2..8')], [], blank, steps, hint)


# =============================================================================================
# v3 : angle de 45° ou 60°, côté adjacent donné, tangente
# =============================================================================================

def v3():
    stmt = ('Le triangle $' + TRI + '$ est rectangle en $' + P0 + '$. On donne $' + ANGLE +
            ' = {{b}}^{\\circ}$ et $' + COTE_A + ' = {{a}}~\\unit{cm}$. Calcule $' + COTE_B +
            '$ : donne la valeur exacte.\n\n' + figure() + '\n\n$' + COTE_B + ' = ?~\\unit{cm}$')
    tan = chaine('b', [(45, '\\tan 45^\\circ = 1')], '\\tan 60^\\circ = \\sqrt{3}')
    steps = [
        'Dans le triangle $' + TRI + '$ rectangle en $' + P0 + '$, on connaît le côté **adjacent** $[' + COTE_A +
        ']$ à l\'angle de ${{b}}^\\circ$ et on cherche le côté **opposé** $[' + COTE_B +
        ']$ : on utilise la **tangente**. $$\\tan({{b}}^\\circ) = \\dfrac{' + COTE_B + '}{' + COTE_A + '}$$',
        'On connaît $' + tan + '$ : $$' + COTE_B + ' = ' + COTE_A + ' \\times \\tan({{b}}^\\circ) = {{a}} \\times '
        + chaine('b', [(45, '1')], '\\sqrt{3}') + ' = ' +
        couleur(chaine('b', [(45, '{{a}}')], '{{a}}\\sqrt{3}') + '~\\unit{cm}') + '$$',
    ]
    hint = ('Le côté donné est adjacent à l\'angle, le côté cherché est opposé : quel rapport '
            'trigonométrique relie les deux ? Les valeurs de cos, sin et tan de 30°, 45° et 60° se retiennent.')
    erreurs = [
        {'answer': '{{if:b==45|\\frac{ {{a}}\\sqrt{2} }{2}|\\frac{ {{a}}\\sqrt{3} }{2}}}',
         'message': 'Tu as utilisé le sinus : le côté donné est adjacent et le côté cherché opposé, '
                    'c\'est la tangente qui les relie.',
         'label': 'Sinus au lieu de tangente'},
        {'answer': '{{if:b==45|{{a}}\\sqrt{2}|{{eval:2*a}}}}',
         'message': 'Tu as calculé l\'hypoténuse avec le cosinus : on cherche le côté opposé à l\'angle, '
                    'pas l\'hypoténuse.',
         'label': 'Hypoténuse calculée'},
        {'answer': '{{if:b==45|{{a}}\\sqrt{3}|{{a}}}}',
         'message': 'Tu as pris la tangente de l\'autre angle : $\\tan 45^\\circ = 1$ et '
                    '$\\tan 60^\\circ = \\sqrt{3}$.',
         'label': 'Tangente de l\'autre angle'},
    ]
    blank = {'expectedAnswer': '{{if:b==45|{{a}}|{{a}}\\sqrt{3}}}', 'requiredForm': 'exactReduced',
             'expectedErrors': erreurs}
    return variation(stmt, COMMUNES + [var('b', '45|60'), var('a', '2..12')], [], blank, steps, hint)


# =============================================================================================
# Specs
# =============================================================================================

MSG_SWAP = ('Tu as échangé le cosinus et le sinus : $\\cos 60^\\circ=\\sin 30^\\circ=\\dfrac12$ '
            'et $\\sin 60^\\circ=\\cos 30^\\circ=\\dfrac{\\sqrt{3}}{2}$.')


def specs_v1():
    s = []
    for b, k, st, o in ((60, 4, 0, 0), (30, 6, 1, 1), (60, 8, 2, 0), (30, 2, 0, 1)):
        v = {'s': st, 'o': o, 'b': b, 'k': k}
        cote = 'AB' if b == 60 else 'AC'
        s.append(spec(f'{b}°, BC = {2 * k} : {cote} = {k}', 0, v, 'correct', [str(k)]))
    v = {'s': 0, 'o': 0, 'b': 60, 'k': 4}
    s.append(spec('Erreur : cos et sin échangés (4√3)', 0, v, 'incorrect', ['4\\sqrt{3}'], MSG_SWAP))
    s.append(spec('Erreur : rapport inversé (16)', 0, v, 'incorrect', ['16'],
                  'Tu as divisé l\'hypoténuse par le cosinus (ou le sinus) : le côté cherché est plus '
                  'court que l\'hypoténuse, on multiplie.'))
    s.append(spec('Erreur : valeur de 45° (4√2)', 0, v, 'incorrect', ['4\\sqrt{2}'],
                  'Tu as pris la valeur d\'un angle de $45^\\circ$ : ici l\'angle vaut $60^\\circ$ '
                  'et sa valeur est $\\dfrac12$ ou $\\dfrac{\\sqrt{3}}{2}$.'))
    v30 = {'s': 1, 'o': 1, 'b': 30, 'k': 6}
    s.append(spec('Erreur à 30° : cos et sin échangés (6√3)', 0, v30, 'incorrect', ['6\\sqrt{3}'], MSG_SWAP))
    s.append(spec('Valeur approchée (6,9) : fausse', 0, v, 'incorrect', ['6{,}9']))
    return s


def specs_v2():
    s = []
    for b, k, st, o in ((60, 4, 0, 0), (30, 6, 1, 1), (60, 8, 2, 0), (30, 2, 0, 1)):
        v = {'s': st, 'o': o, 'b': b, 'k': k}
        cote = 'AC' if b == 60 else 'AB'
        s.append(spec(f'{b}°, BC = {2 * k} : {cote} = {k}√3', 1, v, 'correct', [f'{k}\\sqrt{{3}}']))
    v = {'s': 0, 'o': 0, 'b': 60, 'k': 4}
    s.append(spec('√3 × 4 : bonne valeur, forme a√3 attendue (½ point)', 1, v, 'unoptimal_form', ['\\sqrt{3}\\times4'], violations=['numberFirst']))
    s.append(spec('4 × √3 : bonne valeur, forme a√3 attendue (½ point)', 1, v, 'unoptimal_form', ['4\\times\\sqrt{3}'], violations=['products']))
    s.append(spec('Erreur : cos et sin échangés (4)', 1, v, 'incorrect', ['4'], MSG_SWAP))
    s.append(spec('Erreur : rapport inversé (16√3/3)', 1, v, 'incorrect', ['\\frac{16\\sqrt{3}}{3}'],
                  'Tu as divisé l\'hypoténuse par le sinus (ou le cosinus) : le côté cherché est plus '
                  'court que l\'hypoténuse, on multiplie.'))
    s.append(spec('Erreur : valeur approchée (6,928)', 1, v, 'incorrect', ['6{,}928'],
                  'Tu as donné une valeur approchée : la consigne demande la valeur exacte, avec '
                  '$\\sqrt{3}$.'))
    s.append(spec('Forme refusée : √48 (racine à simplifier)', 1, v, 'bad_form', ['\\sqrt{48}'],
                  violations=['form']))
    s.append(spec('Forme refusée : √3 × 2 × 2 (calcul laissé)', 1, v, 'bad_form', ['2\\times2\\sqrt{3}'],
                  violations=['form']))
    v30 = {'s': 1, 'o': 1, 'b': 30, 'k': 6}
    s.append(spec('Erreur à 30° : cos et sin échangés (6)', 1, v30, 'incorrect', ['6'], MSG_SWAP))
    return s


def specs_v3():
    s = []
    for b, a, st, o in ((45, 5, 0, 0), (60, 4, 1, 1), (45, 12, 2, 0), (60, 7, 0, 1)):
        v = {'s': st, 'o': o, 'b': b, 'a': a}
        rep = str(a) if b == 45 else f'{a}\\sqrt{{3}}'
        s.append(spec(f'{b}°, AB = {a} : AC = ' + (str(a) if b == 45 else f'{a}√3'), 2, v, 'correct', [rep]))
    v45 = {'s': 0, 'o': 0, 'b': 45, 'a': 6}
    v60 = {'s': 1, 'o': 1, 'b': 60, 'a': 4}
    m1 = ('Tu as utilisé le sinus : le côté donné est adjacent et le côté cherché opposé, '
          'c\'est la tangente qui les relie.')
    m2 = ('Tu as calculé l\'hypoténuse avec le cosinus : on cherche le côté opposé à l\'angle, '
          'pas l\'hypoténuse.')
    m3 = ('Tu as pris la tangente de l\'autre angle : $\\tan 45^\\circ = 1$ et '
          '$\\tan 60^\\circ = \\sqrt{3}$.')
    s.append(spec('45° : erreur sinus (3√2)', 2, v45, 'incorrect', ['3\\sqrt{2}'], m1))
    s.append(spec('45° : erreur hypoténuse (6√2)', 2, v45, 'incorrect', ['6\\sqrt{2}'], m2))
    s.append(spec('45° : erreur tangente de l\'autre angle (6√3)', 2, v45, 'incorrect', ['6\\sqrt{3}'], m3))
    s.append(spec('60° : erreur sinus (2√3)', 2, v60, 'incorrect', ['2\\sqrt{3}'], m1))
    s.append(spec('60° : erreur hypoténuse (8)', 2, v60, 'incorrect', ['8'], m2))
    s.append(spec('60° : erreur tangente de l\'autre angle (4)', 2, v60, 'incorrect', ['4'], m3))
    s.append(spec('60° : valeur approchée (6,928) fausse', 2, v60, 'incorrect', ['6{,}928']))
    s.append(spec('60° : √3 × 4, forme a√3 attendue (½ point)', 2, v60, 'unoptimal_form', ['\\sqrt{3}\\times4'], violations=['numberFirst']))
    s.append(spec('60° : 4 × √3, forme a√3 attendue (½ point)', 2, v60, 'unoptimal_form', ['4\\times\\sqrt{3}'], violations=['products']))
    s.append(spec('60° : forme refusée √48', 2, v60, 'bad_form', ['\\sqrt{48}'], violations=['form']))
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
    controle('v1', tirages_v1(), valeurs_v1)
    controle('v2', tirages_v1(), valeurs_v2)
    controle('v3', tirages_v3(), valeurs_v3)
    controle_cadre()
    ecrire('n1-longueur-exacte-angle-remarquable', {
        'title': 'Longueur exacte avec un angle remarquable',
        'description': 'Calculer une longueur exacte dans un triangle rectangle dont un angle mesure 30°, 45° '
                       'ou 60° : cosinus et sinus avec l\'hypoténuse (valeur entière, puis a√3), tangente '
                       'avec un côté de l\'angle droit.',
        'grades': ['2'], 'level': 1, 'delay': 90, 'status': 'draft',
        'rangement': {'noeud': NOEUD, 'point': None},
        'variations': [v1(), v2(), v3()],
        'testSpecs': specs_v1() + specs_v2() + specs_v3()})


main()
