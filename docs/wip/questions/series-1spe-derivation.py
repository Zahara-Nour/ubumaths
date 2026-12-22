"""Écrit les modèles neufs du chantier series-1spe-derivation dans scripts/questions/1spe-series-derivation/.

Phase 0 : docs/wip/series-1spe-derivation-progress.md, section « Lot des modèles : phase 0 », validée par
David le 2026-12-11 (« je valide ») : 41 modèles (A à P).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Vrai/faux en
  `melanger: non` (Vrai = 0, Faux = 1). Étapes à ranger : ```ranger, `signe: aucun`, étapes écrites
  dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ (ranger-attendus.ts).
- Cases : erreurs prévues (3 par case), chacune avec sa spec `incorrect`.
- Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune exponentielle.

Usage : python3 docs/wip/questions/series-1spe-derivation.py scripts/questions/1spe-series-derivation
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

DER = 'Fonctions > Dérivation'


def R(sous_notion, code):
    return {'noeud': DER + ' > ' + sous_notion, 'point': code}


R_259 = R('taux de variation', '1SPE-259')
R_388 = R('taux de variation', '1SPE-388')
R_260 = R('nombre dérivé', '1SPE-260')
R_269 = R('nombre dérivé', '1SPE-269')
R_270 = R('nombre dérivé', '1SPE-270')
R_261 = R('tangente', '1SPE-261')
R_271 = R('tangente', '1SPE-271')
R_272 = R('tangente', '1SPE-272')
R_389 = R('tangente', '1SPE-389')
R_262 = R('approximation affine', '1SPE-262')
R_390 = R('approximation affine', '1SPE-390')
R_267 = R('dérivabilité en un point', '1SPE-267')
R_263 = R('fonctions dérivées', '1SPE-263')
R_266 = R('fonctions dérivées', '1SPE-266')
R_265 = R('opérations sur les dérivées', '1SPE-265')
R_274 = R('opérations sur les dérivées', '1SPE-274')
R_394 = R('opérations sur les dérivées', '1SPE-394')
R_395 = R('opérations sur les dérivées', '1SPE-395')
R_396 = R('opérations sur les dérivées', '1SPE-396')
R_281 = R('variations et extremums', '1SPE-281')
R_282 = R('variations et extremums', '1SPE-282')
R_283 = R('variations et extremums', '1SPE-283')
R_284 = R('variations et extremums', '1SPE-284')
R_285 = R('variations et extremums', '1SPE-285')
R_401 = R('variations et extremums', '1SPE-401')
R_286 = R('position relative de deux courbes', '1SPE-286')

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if status == 'bad_form':
        expected['constraintViolations'] = ['form']
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft', 'shared': {},
         'variations': variations, 'testSpecs': specs}
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint, variables=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs):
    return {'expectedAnswer': attendue, 'expectedErrors': erreurs}


def specs_choix(vi, n, variables=None, juste='Bonne réponse'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché sous ces variables (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs, relevées par
# scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"C1-0":["3","0","1","2"],"C1-1":["3","0","1","2"],"G2-0":["3","0","1","2"],"L3-0":["3","0","1","2"],"L3-1":["3","0","1","2"],"N1-0":["3","0","1","2"],"P1-0":["3","0","1","2"],"P1-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# =============================================================================================
# A. Taux de variation · Cours
# =============================================================================================

a1 = [
    choix('Soit $f$ une fonction, et $a$, $b$ deux réels distincts de son ensemble de définition. '
          'Le taux de variation de $f$ entre $a$ et $b$ est :',
          '$\\dfrac{f(b)-f(a)}{b-a}$',
          ['$\\dfrac{b-a}{f(b)-f(a)}$', '$f(b)-f(a)$', '$\\dfrac{f(b)+f(a)}{b+a}$'],
          ['Le taux de variation de $f$ entre $a$ et $b$ est le quotient de la variation des '
           'images par la variation des abscisses :',
           '$$\\dfrac{f(b)-f(a)}{b-a}$$'],
          'On divise la variation de quoi par la variation de quoi ?'),
    choix('On sait que $f({{a}})={{ya}}$ et $f({{b}})={{yb}}$. Quel calcul donne le taux de '
          'variation de $f$ entre ${{a}}$ et ${{b}}$ ?',
          '$\\dfrac{ {{yb}}-{{ya}} }{ {{b}}-{{a}} }$',
          ['$\\dfrac{ {{b}}-{{a}} }{ {{yb}}-{{ya}} }$', '${{yb}}-{{ya}}$',
           '$\\dfrac{ {{yb}}-{{ya}} }{ {{b}}+{{a}} }$'],
          ['Le taux de variation entre ${{a}}$ et ${{b}}$ est '
           '$\\dfrac{f({{b}})-f({{a}})}{ {{b}}-{{a}} }=\\dfrac{ {{yb}}-{{ya}} }{ {{b}}-{{a}} }$.'],
          'Au numérateur, la variation des images ; au dénominateur, celle des abscisses.',
          [var('a', '1..4'), var('b', '5..8'), var('ya', '1..5'), var('yb', '6..15')]),
]
a1s = specs_choix(0, 4) + specs_choix(1, 4, {'a': 2, 'b': 6, 'ya': 5, 'yb': 13})
ecrire('A1-cours-taux-de-variation', modele(
    'Cours : le taux de variation entre deux réels',
    'Choisir l\'écriture du taux de variation de f entre a et b.',
    a1, a1s, R_259, delay=30))

a2 = [
    choix('$A$ et $B$ sont les points de la courbe de $f$ d\'abscisses $a$ et $b$. Le taux de '
          'variation de $f$ entre $a$ et $b$ est :',
          'le coefficient directeur de la droite $(AB)$',
          ['l\'ordonnée à l\'origine de la droite $(AB)$', 'la longueur du segment $[AB]$',
           'le coefficient directeur de la tangente à la courbe en $A$'],
          ['Le coefficient directeur de $(AB)$ est $\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{f(b)-f(a)}{b-a}$.',
           'C\'est exactement le taux de variation de $f$ entre $a$ et $b$ : la pente de la '
           'sécante $(AB)$.'],
          'Écris le coefficient directeur de $(AB)$ avec les coordonnées de $A$ et de $B$.'),
    choix('La sécante à la courbe de $f$ passant par les points d\'abscisses ${{a}}$ et ${{b}}$ a '
          'pour équation $y={{m}}x{{p;+}}$. Que vaut le taux de variation de $f$ entre ${{a}}$ et '
          '${{b}}$ ?',
          '${{m}}$',
          ['${{p}}$', '$\\dfrac{1}{ {{m}} }$', '${{eval:b-a}}$'],
          ['Le taux de variation de $f$ entre ${{a}}$ et ${{b}}$ est le coefficient directeur de '
           'la sécante passant par les points d\'abscisses ${{a}}$ et ${{b}}$.',
           'Dans $y={{m}}x{{p;+}}$, ce coefficient directeur est ${{m}}$.'],
          'Quel lien entre le taux de variation et la droite qui joint les deux points ?',
          [var('a', '-3..0'), var('b', '1..4'), var('m', '2..6'), var('p', '1..9')],
          ['p != m', 'b - a != m']),
]
a2s = specs_choix(0, 4) + specs_choix(1, 4, {'a': -1, 'b': 2, 'm': 4, 'p': 7})
ecrire('A2-cours-taux-et-secante', modele(
    'Cours : taux de variation et pente d\'une sécante',
    'Le taux de variation entre a et b est le coefficient directeur de la sécante (AB).',
    a2, a2s, R_388, delay=30))

a3 = [
    carte('Taux de variation de $f$ entre $a$ et $a+h$ ($h\\neq0$) ?',
          ['$$\\dfrac{f(a+h)-f(a)}{h}$$',
           'C\'est le coefficient directeur de la sécante passant par les points de la courbe '
           'd\'abscisses $a$ et $a+h$.'],
          'Le dénominateur est la différence des abscisses : $(a+h)-a$.'),
]
ecrire('A3-carte-taux-entre-a-et-a-plus-h', modele(
    'Cours : taux de variation entre a et a + h',
    'Carte de cours : l\'écriture du taux de variation entre a et a + h.',
    a3, [], R_259, delay=30, carte=True))

# =============================================================================================
# B. Nombre dérivé · Cours
# =============================================================================================

b1 = [
    choix('Soit $f$ une fonction dérivable en $a$. Son nombre dérivé $f\'(a)$ est :',
          'la limite de $\\dfrac{f(a+h)-f(a)}{h}$ quand $h$ tend vers $0$',
          ['la valeur de $\\dfrac{f(a+h)-f(a)}{h}$ pour $h=0$',
           'la limite de $f(a+h)$ quand $h$ tend vers $0$',
           'la valeur de $\\dfrac{f(a+1)-f(a)}{1}$'],
          ['On ne peut pas prendre $h=0$ : le quotient n\'aurait pas de sens.',
           '$f\'(a)$ est la **limite** du taux de variation $\\dfrac{f(a+h)-f(a)}{h}$ quand $h$ '
           'tend vers $0$.'],
          'Peut-on diviser par $h$ quand $h=0$ ?'),
    choix('Pour tout réel $h\\neq0$, le taux de variation d\'une fonction $f$ entre ${{a}}$ et '
          '${{a}}+h$ vaut ${{m}}+{{k}}h$. Que vaut $f\'({{a}})$ ?',
          '${{m}}$',
          ['${{eval:m+k}}$', '${{k}}$', 'on ne peut pas savoir'],
          ['$f\'({{a}})$ est la limite du taux de variation quand $h$ tend vers $0$.',
           'Quand $h$ tend vers $0$, ${{m}}+{{k}}h$ tend vers ${{m}}$ : $f\'({{a}})={{m}}$.'],
          'Que devient ${{k}}h$ quand $h$ tend vers $0$ ?',
          [var('a', '1..5'), var('m', '2..9'), var('k', '1..5')], ['m != k', 'm + k != k']),
]
b1s = specs_choix(0, 4) + specs_choix(1, 4, {'a': 2, 'm': 7, 'k': 3})
ecrire('B1-cours-nombre-derive-limite-du-taux', modele(
    'Cours : le nombre dérivé, limite du taux de variation',
    'f′(a) est la limite du taux de variation entre a et a + h quand h tend vers 0.',
    b1, b1s, R_260, delay=30))

b2 = [
    carte('Définition du nombre dérivé de $f$ en $a$ ?',
          ['$f$ est dérivable en $a$ si le taux de variation $\\dfrac{f(a+h)-f(a)}{h}$ tend vers '
           'un réel quand $h$ tend vers $0$.',
           'Ce réel est le nombre dérivé de $f$ en $a$ : '
           '$$f\'(a)=\\lim\\limits_{h\\to0}\\dfrac{f(a+h)-f(a)}{h}$$'],
          'Pars du taux de variation entre $a$ et $a+h$.'),
]
ecrire('B2-carte-definition-nombre-derive', modele(
    'Cours : définition du nombre dérivé',
    'Carte de cours : f′(a), limite du taux de variation quand h tend vers 0.',
    b2, [], R_260, delay=30, carte=True))

b3 = [
    choix('Soit $f$ une fonction dérivable en $a$. Le nombre dérivé $f\'(a)$ est :',
          'le coefficient directeur de la tangente à la courbe de $f$ au point d\'abscisse $a$',
          ['l\'ordonnée du point de la courbe d\'abscisse $a$',
           'l\'ordonnée à l\'origine de la tangente au point d\'abscisse $a$',
           'le coefficient directeur de la sécante entre les points d\'abscisses $0$ et $a$'],
          ['Quand $h$ tend vers $0$, les sécantes entre $a$ et $a+h$ se rapprochent de la '
           'tangente au point d\'abscisse $a$.',
           'Leurs pentes tendent donc vers celle de la tangente : $f\'(a)$ est le coefficient '
           'directeur de la tangente.'],
          'À quoi correspond le taux de variation sur le graphique ? Et sa limite ?'),
    choix('On sait que $f\'({{a}})={{m}}$. Que peut-on dire de la tangente à la courbe de $f$ au '
          'point d\'abscisse ${{a}}$ ?',
          'son coefficient directeur est ${{m}}$',
          ['elle passe par le point $({{a}}\\,;{{m}})$', 'son ordonnée à l\'origine est ${{m}}$',
           'elle est parallèle à l\'axe des abscisses'],
          ['$f\'({{a}})$ est le coefficient directeur de la tangente au point d\'abscisse ${{a}}$ : '
           'il vaut ${{m}}$.',
           'Le point de contact est $({{a}}\\,;f({{a}}))$ : on ne connaît pas $f({{a}})$.'],
          'Que représente $f\'(a)$ pour la tangente : un point, ou une pente ?',
          [var('a', '-3..3'), var('m', '1..5;±')], ['a != m']),
    vrai_faux('Vrai ou faux : si $f\'(a)=0$, la tangente à la courbe de $f$ au point d\'abscisse $a$ '
              'est parallèle à l\'axe des abscisses.',
              True,
              [' La tangente a pour coefficient directeur $f\'(a)=0$ : elle est horizontale, donc '
               'parallèle à l\'axe des abscisses.'],
              'Une droite de coefficient directeur $0$, comment est-elle ?'),
]
b3s = specs_choix(0, 4) + specs_choix(1, 4, {'a': 2, 'm': -3}) + specs_vf(2, True)
ecrire('B3-cours-nombre-derive-et-tangente', modele(
    'Cours : nombre dérivé et pente de la tangente',
    'f′(a) est le coefficient directeur de la tangente au point d\'abscisse a.',
    b3, b3s, R_261, delay=30))

b4 = [
    choix('La distance parcourue par un mobile au bout de $t$ secondes est $d(t)$ mètres. Que '
          'représente $\\dfrac{d(t_1)-d(t_0)}{t_1-t_0}$ ?',
          'la vitesse moyenne du mobile entre $t_0$ et $t_1$',
          ['la vitesse instantanée du mobile à l\'instant $t_0$',
           'la distance parcourue entre $t_0$ et $t_1$', 'la durée du trajet'],
          ['C\'est le taux de variation de $d$ entre $t_0$ et $t_1$ : la distance parcourue '
           'divisée par la durée.',
           'C\'est la vitesse moyenne entre $t_0$ et $t_1$.'],
          'Une distance divisée par une durée, c\'est quoi ?'),
    choix('La distance parcourue par un mobile au bout de $t$ secondes est $d(t)$ mètres. Que '
          'représente $d\'(t_0)$ ?',
          'la vitesse instantanée du mobile à l\'instant $t_0$',
          ['la vitesse moyenne du mobile entre $0$ et $t_0$',
           'la distance parcourue au bout de $t_0$ secondes',
           'la durée mise pour parcourir $t_0$ mètres'],
          ['$d\'(t_0)$ est la limite des vitesses moyennes entre $t_0$ et $t_0+h$ quand $h$ tend '
           'vers $0$.',
           'C\'est la vitesse à l\'instant précis $t_0$ : la vitesse instantanée.'],
          '$d\'(t_0)$ est la limite de quel taux de variation ?'),
    choix('En physique, on note une dérivée $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$. Si $y=f(x)$, '
          '$\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ désigne :',
          '$f\'(x)$',
          ['$\\dfrac{f(x)}{x}$', 'le taux de variation de $f$ entre $0$ et $x$', '$f(x)\\times x$'],
          ['$\\dfrac{\\Delta y}{\\Delta x}$ note un taux de variation ; $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$, '
           'sa limite, la dérivée.',
           'Si $y=f(x)$ : $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=f\'(x)$.'],
          'Le « d » remplace le « $\\Delta$ » du taux de variation quand l\'écart devient très '
          'petit.'),
]
b4s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('B4-cours-vitesse-moyenne-et-instantanee', modele(
    'Cours : vitesse moyenne, vitesse instantanée, dy/dx',
    'Taux de variation ↔ vitesse moyenne, nombre dérivé ↔ vitesse instantanée ; notation dy/dx.',
    b4, b4s, R_269, delay=30))

# =============================================================================================
# C. Nombre dérivé · Méthodes
# =============================================================================================

C1_ETAPES = ['On écrit le taux de variation $\\dfrac{f(a+h)-f(a)}{h}$, pour $h\\neq0$.',
             'On développe et on réduit le numérateur $f(a+h)-f(a)$.',
             'On simplifie le quotient par $h$.',
             'On cherche la limite quand $h$ tend vers $0$ : c\'est $f\'(a)$.']
c1 = [
    ranger('On veut calculer $f\'(a)$ à partir de la définition. Remets les étapes dans l\'ordre.',
           C1_ETAPES,
           ['On part du taux de variation, on le simplifie, puis on prend sa limite.',
            '1. ' + C1_ETAPES[0] + '\n2. ' + C1_ETAPES[1] + '\n3. ' + C1_ETAPES[2] + '\n4. '
            + C1_ETAPES[3]],
           'Par quoi la définition de $f\'(a)$ commence-t-elle ? Par quoi finit-elle ?'),
    ranger('Soit $f(x)=x^2{{b;+}}x$. On calcule $f\'({{a}})$ par la définition. Remets les étapes '
           'dans l\'ordre.',
           ['Pour $h\\neq0$, on écrit $\\dfrac{f({{a}}+h)-f({{a}})}{h}$.',
            'On développe : $f({{a}}+h)-f({{a}})=h^2+{{eval:2*a+b}}h$.',
            'On simplifie : $\\dfrac{h^2+{{eval:2*a+b}}h}{h}=h+{{eval:2*a+b}}$.',
            'Quand $h$ tend vers $0$, $h+{{eval:2*a+b}}$ tend vers ${{eval:2*a+b}}$ : '
            '$f\'({{a}})={{eval:2*a+b}}$.'],
           ['Taux de variation, développement, simplification par $h$, puis limite.'],
           'On ne peut simplifier par $h$ qu\'après avoir développé.',
           [var('a', '1..3'), var('b', '1..4')]),
]
c1s = specs_ranger(0, ordre('C1-0')) + specs_ranger(1, ordre('C1-1'), {'a': 2, 'b': 3})
ecrire('C1-methode-nombre-derive-par-la-definition', modele(
    'Méthode : calculer un nombre dérivé par la définition',
    'Ranger les étapes : taux de variation, développer, simplifier par h, limite.',
    c1, c1s, R_260))

c2 = [
    choix('On a tracé la courbe de $f$ et sa tangente $T$ au point $A$ d\'abscisse $a$. Pour lire '
          '$f\'(a)$ sur le graphique, on lit :',
          'le coefficient directeur de la tangente $T$',
          ['l\'ordonnée du point $A$', 'l\'ordonnée à l\'origine de $T$',
           'le coefficient directeur de la droite qui joint $A$ à l\'origine'],
          ['$f\'(a)$ est le coefficient directeur de la tangente en $A$.',
           'L\'ordonnée de $A$, c\'est $f(a)$, pas $f\'(a)$.'],
          'Quel lien entre $f\'(a)$ et la tangente ?'),
    choix('Pour lire le coefficient directeur de la tangente $T$, on repère deux points $A$ et $B$ '
          'de $T$ sur le quadrillage, puis on calcule :',
          '$\\dfrac{y_B-y_A}{x_B-x_A}$',
          ['$\\dfrac{x_B-x_A}{y_B-y_A}$', '$y_B-y_A$', '$\\dfrac{y_B+y_A}{x_B+x_A}$'],
          ['Le coefficient directeur d\'une droite est $\\dfrac{y_B-y_A}{x_B-x_A}$ : la variation '
           'verticale divisée par la variation horizontale.'],
          'Quand on avance de $1$ horizontalement, de combien monte ou descend la droite ?'),
    choix('Sur le graphique, la tangente à la courbe de $f$ au point $A$ d\'abscisse $a$ est '
          'horizontale. Sans rien mesurer, $f\'(a)$ vaut :',
          '$0$',
          ['l\'ordonnée de $A$', '$1$', 'on ne peut pas savoir sans calcul'],
          ['Une droite horizontale a pour coefficient directeur $0$.',
           'Donc $f\'(a)=0$.'],
          'Quel est le coefficient directeur d\'une droite horizontale ?'),
]
c2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('C2-methode-lire-un-nombre-derive', modele(
    'Méthode : que lire pour trouver f′(a) sur un graphique ?',
    'Lire la pente de la tangente, pas l\'ordonnée du point ni celle d\'une sécante.',
    c2, c2s, R_270))

TAUX = 'un taux de variation $\\dfrac{f(b)-f(a)}{b-a}$'
DERIVE = 'un nombre dérivé $f\'(a)$'
IMAGE = 'une image $f(a)$'
DIFF = 'une différence $f(b)-f(a)$'
c3 = [
    choix('Un cycliste a parcouru $d(t)$ kilomètres au bout de $t$ heures. On veut sa vitesse '
          'moyenne entre la $1^\\text{re}$ et la $3^\\text{e}$ heure. Sans faire le calcul : '
          'que calcule-t-on ?',
          TAUX, [DERIVE, IMAGE, DIFF],
          ['Une vitesse moyenne est une distance divisée par une durée : '
           '$\\dfrac{d(3)-d(1)}{3-1}$, un taux de variation.'],
          'Moyenne sur une durée, ou valeur à un instant précis ?'),
    choix('Un cycliste a parcouru $d(t)$ kilomètres au bout de $t$ heures. On veut la vitesse '
          'qu\'affiche son compteur à l\'instant $t=2$. Sans faire le calcul : que calcule-t-on ?',
          DERIVE, [TAUX, IMAGE, DIFF],
          ['Le compteur affiche la vitesse à un instant précis : la vitesse instantanée '
           '$d\'(2)$, un nombre dérivé.'],
          'Moyenne sur une durée, ou valeur à un instant précis ?'),
    choix('Le coût de production de $q$ objets est $C(q)$ euros. On veut le coût marginal pour '
          '$q=100$ : le coût, à peu près, d\'un objet de plus. Sans faire le calcul : que '
          'calcule-t-on ?',
          DERIVE, [TAUX, IMAGE, DIFF],
          ['Le coût marginal pour $q=100$ est le nombre dérivé $C\'(100)$.'],
          'Le coût marginal est la « vitesse » à laquelle le coût augmente.'),
    choix('Une population compte $P(t)$ habitants au bout de $t$ années. On veut savoir de '
          'combien d\'habitants elle a augmenté en tout entre $t=0$ et $t=5$. Sans faire le '
          'calcul : que calcule-t-on ?',
          DIFF, [TAUX, DERIVE, IMAGE],
          ['L\'augmentation totale est $P(5)-P(0)$ : une différence, sans division.',
           'Le taux de variation $\\dfrac{P(5)-P(0)}{5}$ donnerait l\'augmentation moyenne par '
           'an.'],
          'Veut-on une augmentation totale, une augmentation par an, ou une valeur à un '
          'instant ?'),
]
c3s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('C3-methode-taux-ou-nombre-derive', modele(
    'Méthode : taux de variation ou nombre dérivé ?',
    'En contexte : moyenne sur une durée → taux ; valeur à un instant → nombre dérivé ; total → '
    'différence.',
    c3, c3s, R_269))

# =============================================================================================
# D. Nombre dérivé · Problèmes
# =============================================================================================

d1 = [
    choix('Le coût de production, en euros, de $q$ objets est $C(q)$. On a '
          '$C\'({{n}})={{k}}$. Comment interpréter ce nombre ?',
          'Produire un objet de plus, au-delà de ${{n}}$, coûte environ ${{k}}$ €.',
          ['Produire ${{n}}$ objets coûte ${{k}}$ €.',
           'Chaque objet coûte en moyenne ${{k}}$ €.',
           'Produire ${{k}}$ objets coûte ${{n}}$ €.'],
          ['$C\'({{n}})$ est le coût marginal : pour $h$ petit, '
           '$C({{n}}+h)\\approx C({{n}})+{{k}}h$.',
           'Pour $h=1$ : un objet de plus coûte environ ${{k}}$ €.'],
          '$C\'({{n}})$ dit-il combien coûte toute la production, ou à quelle vitesse le coût '
          'augmente ?',
          [var('n', '100|200|500'), var('k', '3..12')]),
    choix('La température d\'un four, en °C, est $T(t)$ au bout de $t$ minutes. On a '
          '$T\'({{u}})={{w}}$. Comment interpréter ce nombre ?',
          'Au bout de ${{u}}$ minutes, la température augmente d\'environ ${{w}}$ °C par minute.',
          ['Au bout de ${{u}}$ minutes, la température est de ${{w}}$ °C.',
           'En ${{u}}$ minutes, la température a augmenté de ${{w}}$ °C.',
           'La température augmente de ${{w}}$ °C toutes les ${{u}}$ minutes.'],
          ['$T\'({{u}})$ est la vitesse d\'évolution de la température à l\'instant ${{u}}$ : '
           'en °C par minute.',
           'Juste après ${{u}}$ minutes, la température monte d\'environ ${{w}}$ °C par '
           'minute.'],
          'Quelle est l\'unité de $T\'(t)$ : des °C, ou des °C par minute ?',
          [var('u', '5..20'), var('w', '2..9')], ['u != w']),
]
d1s = specs_choix(0, 4, {'n': 200, 'k': 7}) + specs_choix(1, 4, {'u': 10, 'w': 8})
ecrire('D1-interpreter-cout-marginal', modele(
    'Interpréter un nombre dérivé : coût marginal, vitesse d\'évolution',
    'Lire le sens de C′(n) ou de T′(u) en contexte.',
    d1, d1s, R_269, level=2, cours=False))


def courbe_distance(coef, xmax, ymax, t_expr_b):
    return ('```courbe\nx: 0 ; ' + str(xmax) + '\ny: 0 ; ' + str(ymax) + '\ngrille: 1 ; 1\n'
            'f(x) = ' + coef + '*x^2   bleu\n'
            'g(x) = (' + t_expr_b + ')*(x-({{t}}))+' + coef + '*({{t}})^2   rouge   pointillé\n'
            'points: A({{t}} ; f({{t}}))\ntaille: moyenne\n'
            'description: Courbe de la distance parcourue en fonction du temps et sa tangente, en '
            'pointillés, au point A.\n```')


d2 = [
    variation('Un mobile part à l\'instant $t=0$. La courbe donne la distance $d(t)$ parcourue, en '
              'mètres, au bout de $t$ secondes ; la droite en pointillés est la tangente à la '
              'courbe au point $A$ d\'abscisse ${{t}}$.\n\n' + courbe_distance('1/4', 8, 10, '{{t}}/2')
              + '\n\nQuelle est la vitesse instantanée du mobile à l\'instant $t={{t}}$ s ?\n\n'
              '$v=?~\\unit{m/s}$',
              [var('t', '2|4|6')],
              [case('{{eval:t/2}}', [
                  erreur('{{eval:t^2/4}}',
                         'C\'est la distance parcourue au bout de ${{t}}$ s : la vitesse est la pente de la '
                         'tangente.', 'Distance lue'),
                  erreur('{{eval:t/4}}',
                         'C\'est la vitesse moyenne entre $0$ et ${{t}}$ s : la vitesse instantanée '
                         'est la pente de la tangente en $A$.', 'Vitesse moyenne'),
                  erreur('{{eval:2/t}}',
                         'Le coefficient directeur se calcule « vertical sur horizontal », pas '
                         'l\'inverse.', 'Quotient renversé')])],
              ['La vitesse instantanée à $t={{t}}$ est $d\'({{t}})$ : le coefficient directeur de la '
               'tangente en $A$.',
               'La tangente passe par $A({{t}}\\,;{{eval:t^2/4}})$ et $B({{eval:t+2}}\\,;'
               '{{eval:t^2/4+t}})$ : quand $t$ augmente de $2$, la distance augmente de ${{t}}$.',
               '$v=\\dfrac{ {{t}} }{2}=\\mathbf{ {{eval:t/2}} }~\\unit{m/s}$.'],
              'Choisis deux points de la tangente sur le quadrillage.'),
    variation('Un mobile part à l\'instant $t=0$. La courbe donne la distance $d(t)$ parcourue, en '
              'mètres, au bout de $t$ secondes ; la droite en pointillés est la tangente à la '
              'courbe au point $A$ d\'abscisse ${{t}}$.\n\n' + courbe_distance('1/2', 6, 10, '{{t}}')
              + '\n\nQuelle est la vitesse instantanée du mobile à l\'instant $t={{t}}$ s ?\n\n'
              '$v=?~\\unit{m/s}$',
              [var('t', '2|3|4')],
              [case('{{t}}', [
                  erreur('{{eval:t^2/2}}',
                         'C\'est la distance parcourue au bout de ${{t}}$ s : la vitesse est la pente de la '
                         'tangente.', 'Distance lue'),
                  erreur('{{eval:t/2}}',
                         'C\'est la vitesse moyenne entre $0$ et ${{t}}$ s : la vitesse instantanée '
                         'est la pente de la tangente en $A$.', 'Vitesse moyenne'),
                  erreur('{{eval:1/t}}',
                         'Le coefficient directeur se calcule « vertical sur horizontal », pas '
                         'l\'inverse.', 'Quotient renversé')])],
              ['La vitesse instantanée à $t={{t}}$ est $d\'({{t}})$ : le coefficient directeur de la '
               'tangente en $A$.',
               'La tangente passe par $A({{t}}\\,;{{eval:t^2/2}})$ et $B({{eval:t+1}}\\,;'
               '{{eval:t^2/2+t}})$ : quand $t$ augmente de $1$, la distance augmente de ${{t}}$.',
               '$v=\\mathbf{ {{t}} }~\\unit{m/s}$.'],
              'Choisis deux points de la tangente sur le quadrillage.'),
]
d2s = [
    spec('t = 4 : v = 2', 0, '2', 'correct', {'t': 4}),
    spec('Distance lue', 0, '4', 'incorrect', {'t': 4},
         'C\'est la distance parcourue au bout de $4$ s : la vitesse est la pente de la tangente.'),
    spec('Vitesse moyenne', 0, '1', 'incorrect', {'t': 4},
         'C\'est la vitesse moyenne entre $0$ et $4$ s : la vitesse instantanée est la pente de la '
         'tangente en $A$.'),
    spec('Quotient renversé', 0, '0.5', 'incorrect', {'t': 4},
         'Le coefficient directeur se calcule « vertical sur horizontal », pas l\'inverse.'),
    spec('t = 3 : v = 3', 1, '3', 'correct', {'t': 3}),
    spec('Distance lue', 1, '4.5', 'incorrect', {'t': 3},
         'C\'est la distance parcourue au bout de $3$ s : la vitesse est la pente de la tangente.'),
    spec('Vitesse moyenne', 1, '1.5', 'incorrect', {'t': 3},
         'C\'est la vitesse moyenne entre $0$ et $3$ s : la vitesse instantanée est la pente de la '
         'tangente en $A$.'),
]
ecrire('D2-vitesse-instantanee-sur-un-graphique', modele(
    'Lire une vitesse instantanée sur la courbe des distances',
    'Courbe distance-temps et tangente tracée : la vitesse instantanée est la pente de la tangente.',
    d2, d2s, R_269, level=2, cours=False))

# =============================================================================================
# E. Dérivabilité en un point · Cours
# =============================================================================================

e1 = [
    vrai_faux('Vrai ou faux : la fonction valeur absolue est dérivable en $0$.',
              False,
              [' Entre $0$ et $h$, le taux de variation de $x\\mapsto|x|$ vaut $\\dfrac{|h|}{h}$ : '
               '$1$ si $h>0$, $-1$ si $h<0$.',
               'Il n\'a pas de limite quand $h$ tend vers $0$ : la valeur absolue n\'est pas '
               'dérivable en $0$.'],
              'Calcule le taux de variation entre $0$ et $h$, pour $h>0$ puis pour $h<0$.'),
    vrai_faux('Vrai ou faux : une fonction définie en $a$ est toujours dérivable en $a$.',
              False,
              [' La valeur absolue est définie en $0$ mais n\'y est pas dérivable ; la racine '
               'carrée aussi.'],
              'Pense à la valeur absolue en $0$.'),
    vrai_faux('Vrai ou faux : la fonction racine carrée est définie en $0$, mais n\'est pas dérivable '
              'en $0$.',
              True,
              [' Entre $0$ et $h>0$, le taux de variation vaut $\\dfrac{\\sqrt h}{h}=\\dfrac{1}{\\sqrt h}$, '
               'qui devient aussi grand qu\'on veut quand $h$ tend vers $0$ : pas de limite réelle.'],
              'Simplifie le taux de variation $\\dfrac{\\sqrt h-\\sqrt0}{h}$.'),
    vrai_faux('Vrai ou faux : la fonction valeur absolue est dérivable en $2$, et son nombre dérivé '
              'en $2$ vaut $1$.',
              True,
              [' Près de $2$, $|x|=x$ : la fonction coïncide avec $x\\mapsto x$, de dérivée $1$.',
               'Seul $0$ pose problème.'],
              'Que vaut $|x|$ quand $x$ est proche de $2$ ?'),
]
e1s = specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True)
ecrire('E1-cours-definie-et-derivable', modele(
    'Cours : définie en a, dérivable en a ?',
    'Vrai ou faux sur la dérivabilité : valeur absolue et racine carrée en 0.',
    e1, e1s, R_267, delay=30))

# =============================================================================================
# F. Tangente · Cours
# =============================================================================================

f1 = [
    carte('Équation de la tangente à la courbe de $f$ au point d\'abscisse $a$ ?',
          ['$$y=f(a)+f\'(a)(x-a)$$',
           'Elle passe par le point $A(a\\,;f(a))$ et a pour coefficient directeur $f\'(a)$.'],
          'Il te faut un point et un coefficient directeur.'),
]
ecrire('F1-carte-equation-de-la-tangente', modele(
    'Cours : équation de la tangente en a',
    'Carte de cours : y = f(a) + f′(a)(x − a).',
    f1, [], R_389, delay=30, carte=True))

# =============================================================================================
# G. Tangente · Méthodes
# =============================================================================================

g1 = [
    choix('Soit $f(x)=x^3-{{b}}x$. On veut l\'équation de la tangente à la courbe de $f$ au point '
          'd\'abscisse ${{a}}$. Sans faire le calcul : que faut-il calculer ?',
          '$f({{a}})$ et $f\'({{a}})$',
          ['$f\'({{a}})$ seulement', '$f({{a}})$ et $f(0)$', '$f\'(0)$ et $f\'({{a}})$'],
          ['La tangente a pour équation $y=f({{a}})+f\'({{a}})(x-{{a}})$.',
           'Il faut le point de contact, donc $f({{a}})$, et la pente, donc $f\'({{a}})$.'],
          'Écris la formule de la tangente : quels nombres y apparaissent ?',
          [var('a', '1..3'), var('b', '2..5')]),
    choix('On sait que $f\'({{a}})={{m}}$, mais on ne connaît pas encore $f({{a}})$. Que manque-t-il '
          'pour écrire l\'équation de la tangente au point d\'abscisse ${{a}}$ ?',
          '$f({{a}})$, l\'ordonnée du point de contact',
          ['rien : la tangente a pour équation $y={{m}}x$', '$f\'(0)$',
           'un deuxième nombre dérivé, $f\'({{eval:a+1}})$'],
          ['On connaît la pente ${{m}}$, mais pas le point de contact $({{a}}\\,;f({{a}}))$.',
           'Une droite est connue par sa pente **et** un de ses points : il faut $f({{a}})$.'],
          'Une pente suffit-elle à connaître une droite ?',
          [var('a', '1..4'), var('m', '2..6;±')]),
]
g1s = specs_choix(0, 4, {'a': 2, 'b': 3}) + specs_choix(1, 4, {'a': 3, 'm': -2})
ecrire('G1-methode-tangente-que-calculer', modele(
    'Méthode : que calculer pour l\'équation d\'une tangente ?',
    'Choisir : f(a) et f′(a), le point de contact et la pente.',
    g1, g1s, R_272))

G2_ETAPES = ['On calcule la dérivée $f\'(x)$.',
             'On en déduit $f(a)$ et $f\'(a)$.',
             'On remplace dans $y=f(a)+f\'(a)(x-a)$.',
             'On développe et on réduit : on obtient $y=mx+p$.']
g2 = [
    ranger('On veut l\'équation réduite de la tangente à la courbe d\'une fonction $f$ au point '
           'd\'abscisse $a$. Remets les étapes dans l\'ordre.',
           G2_ETAPES,
           ['On calcule ce dont la formule a besoin, on remplace, puis on réduit.',
            '1. ' + G2_ETAPES[0] + '\n2. ' + G2_ETAPES[1] + '\n3. ' + G2_ETAPES[2] + '\n4. '
            + G2_ETAPES[3]],
           'Pour avoir $f\'(a)$, que faut-il calculer avant ?'),
]
g2s = specs_ranger(0, ordre('G2-0'))
ecrire('G2-methode-tangente-etapes', modele(
    'Méthode : les étapes de l\'équation d\'une tangente',
    'Ranger : dériver, calculer f(a) et f′(a), remplacer dans la formule, réduire.',
    g2, g2s, R_272))

g3 = [
    choix('$A({{a}}\\,;{{b}})$ est un point de la courbe de $f$, et $f\'({{a}})={{m}}$. Pour tracer la '
          'tangente en $A$, on part de $A$ et on place un deuxième point en se déplaçant de :',
          '$1$ vers la droite et ${{m}}$ vers le haut',
          ['${{m}}$ vers la droite et $1$ vers le haut', '$1$ vers la droite et ${{m}}$ vers le bas',
           '${{m}}$ vers le haut seulement'],
          ['La tangente a pour coefficient directeur ${{m}}$ : quand on avance de $1$, on monte de '
           '${{m}}$.'],
          'Le coefficient directeur dit de combien on monte quand on avance de $1$.',
          [var('a', '-2..2'), var('b', '-2..2'), var('m', '2..4')]),
    choix('$A({{a}}\\,;{{b}})$ est un point de la courbe de $f$, et $f\'({{a}})=-{{k}}$. Pour tracer '
          'la tangente en $A$, on part de $A$ et on place un deuxième point en se déplaçant de :',
          '$1$ vers la droite et ${{k}}$ vers le bas',
          ['$1$ vers la droite et ${{k}}$ vers le haut', '${{k}}$ vers la droite et $1$ vers le bas',
           '${{k}}$ vers le bas seulement'],
          ['La tangente a pour coefficient directeur $-{{k}}$ : quand on avance de $1$, on descend '
           'de ${{k}}$.'],
          'Un coefficient directeur négatif : la droite monte-t-elle ou descend-elle ?',
          [var('a', '-2..2'), var('b', '-2..2'), var('k', '2..4')]),
    choix('$A({{a}}\\,;{{b}})$ est un point de la courbe de $f$, et $f\'({{a}})=\\dfrac{1}{2}$. Pour '
          'tracer la tangente en $A$, on part de $A$ et on place un deuxième point du quadrillage en '
          'se déplaçant de :',
          '$2$ vers la droite et $1$ vers le haut',
          ['$1$ vers la droite et $2$ vers le haut', '$2$ vers la droite et $1$ vers le bas',
           '$1$ vers la droite et $1$ vers le haut'],
          ['Pente $\\dfrac12$ : quand on avance de $1$, on monte de $\\dfrac12$ ; quand on avance '
           'de $2$, on monte de $1$.'],
          'Pour rester sur le quadrillage, de combien faut-il avancer ?',
          [var('a', '-2..2'), var('b', '-2..2')]),
]
g3s = (specs_choix(0, 4, {'a': 1, 'b': -1, 'm': 3}) + specs_choix(1, 4, {'a': 0, 'b': 2, 'k': 2})
       + specs_choix(2, 4, {'a': -1, 'b': 1}))
ecrire('G3-methode-tracer-une-tangente', modele(
    'Méthode : tracer une tangente connaissant f′(a)',
    'Choisir le déplacement depuis A qui donne un deuxième point de la tangente.',
    g3, g3s, R_271))

g4 = [
    choix('On cherche les points de la courbe de $f$ où la tangente est parallèle à la droite '
          '$y={{m}}x{{p;+}}$. Sans faire le calcul : quelle équation résout-on ?',
          '$f\'(x)={{m}}$',
          ['$f(x)={{m}}x{{p;+}}$', '$f\'(x)=0$', '$f(x)={{m}}$'],
          ['Deux droites parallèles ont le même coefficient directeur.',
           'La tangente au point d\'abscisse $x$ a pour pente $f\'(x)$ : on résout $f\'(x)={{m}}$.'],
          'Que doivent avoir en commun deux droites parallèles ?',
          [var('m', '2..6;±'), var('p', '1..9;±')], ['p != m']),
    choix('On cherche les points de la courbe de $f$ où la tangente est horizontale. Sans faire le '
          'calcul : quelle équation résout-on ?',
          '$f\'(x)=0$',
          ['$f(x)=0$', '$f\'(x)=1$', '$f(x)=f\'(x)$'],
          ['Une tangente horizontale a pour coefficient directeur $0$ : on résout $f\'(x)=0$.'],
          'Quel est le coefficient directeur d\'une droite horizontale ?'),
]
g4s = specs_choix(0, 4, {'m': 3, 'p': -5}) + specs_choix(1, 4)
ecrire('G4-methode-tangente-parallele', modele(
    'Méthode : tangente parallèle à une droite donnée',
    'Choisir l\'équation à résoudre : f′(x) = m, ou f′(x) = 0 pour une tangente horizontale.',
    g4, g4s, R_272))

# =============================================================================================
# H. Approximation affine · Cours
# =============================================================================================

h1 = [
    choix('Soit $f$ une fonction dérivable en $a$. Pour $h$ proche de $0$ :',
          '$f(a+h)\\approx f(a)+f\'(a)h$',
          ['$f(a+h)\\approx f(a)+f\'(a)$', '$f(a+h)\\approx f\'(a)h$', '$f(a+h)\\approx f(a)+h$'],
          ['Près de $a$, la courbe est proche de sa tangente $y=f(a)+f\'(a)(x-a)$.',
           'En $x=a+h$ : $f(a+h)\\approx f(a)+f\'(a)h$.'],
          'Remplace $x$ par $a+h$ dans l\'équation de la tangente.'),
    choix('La fonction affine tangente à $f$ en $a$ est :',
          '$x\\mapsto f(a)+f\'(a)(x-a)$',
          ['$x\\mapsto f\'(a)x+f(a)$', '$x\\mapsto f(a)(x-a)+f\'(a)$', '$x\\mapsto f\'(a)(x-a)$'],
          ['C\'est la fonction dont la droite est la tangente en $a$ : '
           '$x\\mapsto f(a)+f\'(a)(x-a)$.'],
          'Sa courbe est la tangente à la courbe de $f$ au point d\'abscisse $a$.'),
    vrai_faux('Vrai ou faux : l\'approximation $f(a+h)\\approx f(a)+f\'(a)h$ est d\'autant meilleure '
              'que $h$ est proche de $0$.',
              True,
              [' Plus on est près de $a$, plus la courbe se confond avec sa tangente.'],
              'Près du point de contact, la courbe s\'écarte-t-elle beaucoup de sa tangente ?'),
]
h1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_vf(2, True)
ecrire('H1-cours-approximation-affine', modele(
    'Cours : approcher f(a + h) par la tangente',
    'f(a + h) ≈ f(a) + f′(a)h ; fonction affine tangente.',
    h1, h1s, R_390, delay=30))

h2 = [
    carte('Fonction affine tangente à $f$ en $a$ ; approximation de $f(a+h)$ ?',
          ['La fonction affine tangente est $x\\mapsto f(a)+f\'(a)(x-a)$ : sa droite est la '
           'tangente en $a$.',
           'Pour $h$ proche de $0$ : $f(a+h)\\approx f(a)+f\'(a)h$. Exemple : '
           '$\\sqrt{1+h}\\approx1+\\dfrac{h}{2}$.'],
          'Pense à la tangente au point d\'abscisse $a$.'),
]
ecrire('H2-carte-approximation-affine', modele(
    'Cours : fonction affine tangente',
    'Carte de cours : fonction affine tangente et approximation de f(a + h).',
    h2, [], R_262, delay=30, carte=True))

# =============================================================================================
# I. Dérivées des fonctions usuelles · Cours
# =============================================================================================

i1 = [
    choix('Pour $n$ entier naturel non nul, la dérivée de $x\\mapsto x^n$ est :',
          '$x\\mapsto nx^{n-1}$',
          ['$x\\mapsto nx^{n+1}$', '$x\\mapsto x^{n-1}$', '$x\\mapsto (n-1)x^{n}$'],
          ['On multiplie par l\'exposant, puis on le diminue de $1$ : $(x^n)\'=nx^{n-1}$.'],
          'Vérifie avec $n=2$ : la dérivée de $x^2$ est $2x$.'),
    choix('La dérivée de $x\\mapsto x^{ {{n}} }$ est :',
          '$x\\mapsto {{n}}x^{ {{eval:n-1}} }$',
          ['$x\\mapsto {{n}}x^{ {{eval:n+1}} }$', '$x\\mapsto x^{ {{eval:n-1}} }$',
           '$x\\mapsto {{eval:n-1}}x^{ {{n}} }$'],
          ['$(x^n)\'=nx^{n-1}$ avec $n={{n}}$ : $(x^{ {{n}} })\'={{n}}x^{ {{eval:n-1}} }$.'],
          'On multiplie par l\'exposant, puis on le diminue de $1$.',
          [var('n', '4..9')]),
    choix('Sur $\\mathbb{R}^*$, la dérivée de $x\\mapsto x^{-{{n}}}$ est :',
          '$x\\mapsto -{{n}}x^{-{{eval:n+1}}}$',
          ['$x\\mapsto -{{n}}x^{-{{eval:n-1}}}$', '$x\\mapsto {{n}}x^{-{{eval:n+1}}}$',
           '$x\\mapsto -{{n}}x^{ {{eval:n-1}} }$'],
          ['La formule $(x^n)\'=nx^{n-1}$ vaut aussi pour $n$ entier négatif.',
           'Avec l\'exposant $-{{n}}$ : $-{{n}}x^{-{{n}}-1}=-{{n}}x^{-{{eval:n+1}}}$.'],
          'Diminuer l\'exposant $-{{n}}$ de $1$, cela donne combien ?',
          [var('n', '2..5')]),
]
i1s = specs_choix(0, 4) + specs_choix(1, 4, {'n': 5}) + specs_choix(2, 4, {'n': 3})
ecrire('I1-cours-derivee-de-x-puissance-n', modele(
    'Cours : dérivée de x puissance n, n entier relatif',
    'Choisir (xⁿ)′ = nxⁿ⁻¹, n positif ou négatif.',
    i1, i1s, R_266, delay=30))

i2 = [
    carte('Dérivées des fonctions usuelles ?',
          ['- $k$ (constante) : $0$ ; $x$ : $1$\n'
           '- $x^2$ : $2x$ ; $x^3$ : $3x^2$\n'
           '- $x^n$ ($n$ entier relatif) : $nx^{n-1}$ (sur $\\mathbb{R}^*$ si $n<0$)\n'
           '- $\\dfrac{1}{x}$ : $-\\dfrac{1}{x^2}$, sur $]-\\infty\\,;0[$ et sur $]0\\,;+\\infty[$\n'
           '- $\\sqrt{x}$ : $\\dfrac{1}{2\\sqrt{x}}$, sur $]0\\,;+\\infty[$ (pas en $0$)'],
          'Commence par $x^n$ : beaucoup en découlent.'),
]
ecrire('I2-carte-derivees-usuelles', modele(
    'Cours : tableau des dérivées usuelles',
    'Carte de cours : dérivées des fonctions usuelles et ensembles de dérivabilité.',
    i2, [], R_263, delay=30, carte=True))

# =============================================================================================
# J. Dérivées des fonctions usuelles · Applications
# =============================================================================================

j1 = [
    variation('Soit $f$ la fonction définie sur $\\mathbb{R}^*$ par '
              '$f(x)=\\dfrac{ {{k}} }{x^{ {{n}} }}$. Calcule $f\'(x)$ et donne le résultat sous la forme d\'un quotient.\n\n$f\'(x)=?$',
              [var('k', '2..5'), var('n', '2..4')],
              [case('-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}', [
                  erreur('-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n-1}} }}',
                         'Écris $f(x)={{k}}x^{-{{n}}}$ : en diminuant l\'exposant $-{{n}}$ de $1$, on '
                         'obtient $-{{eval:n+1}}$, pas $-{{eval:n-1}}$.', 'Exposant n − 1'),
                  erreur('\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}',
                         'L\'exposant $-{{n}}$ est négatif : il descend devant avec son signe.',
                         'Signe oublié'),
                  erreur('{{eval:k*n}}x^{ {{eval:n-1}} }',
                         'Tu as dérivé ${{k}}x^{ {{n}} }$ : ici $x^{ {{n}} }$ est au dénominateur.',
                         'xⁿ au lieu de 1/xⁿ')])],
              ['On écrit $f(x)={{k}}x^{-{{n}}}$.',
               '$f\'(x)={{k}}\\times(-{{n}})x^{-{{n}}-1}=-{{eval:k*n}}x^{-{{eval:n+1}}}'
               '=\\mathbf{-\\dfrac{ {{eval:k*n}} }{x^{ {{eval:n+1}} }}}$.'],
              'Écris $\\dfrac{1}{x^{ {{n}} }}$ sous la forme $x^{\\ldots}$.'),
    variation('Soit $f$ la fonction définie sur $\\mathbb{R}^*$ par '
              '$f(x)=\\dfrac{1}{x^{ {{n}} }}$. Calcule $f\'(x)$ et donne le résultat sous la forme d\'un quotient.\n\n$f\'(x)=?$',
              [var('n', '3..6')],
              [case('-\\dfrac{ {{n}} }{x^{ {{eval:n+1}} }}', [
                  erreur('-\\dfrac{ {{n}} }{x^{ {{eval:n-1}} }}',
                         'Écris $f(x)=x^{-{{n}}}$ : en diminuant l\'exposant $-{{n}}$ de $1$, on '
                         'obtient $-{{eval:n+1}}$, pas $-{{eval:n-1}}$.', 'Exposant n − 1'),
                  erreur('\\dfrac{ {{n}} }{x^{ {{eval:n+1}} }}',
                         'L\'exposant $-{{n}}$ est négatif : il descend devant avec son signe.',
                         'Signe oublié'),
                  erreur('-\\dfrac{1}{x^{ {{eval:2*n}} }}',
                         'La formule de $\\dfrac{1}{x}$ ne se généralise pas ainsi : écris '
                         '$f(x)=x^{-{{n}}}$.', 'Carré du dénominateur')])],
              ['On écrit $f(x)=x^{-{{n}}}$.',
               '$f\'(x)=-{{n}}x^{-{{eval:n+1}}}=\\mathbf{-\\dfrac{ {{n}} }{x^{ {{eval:n+1}} }}}$.'],
              'Écris $\\dfrac{1}{x^{ {{n}} }}$ sous la forme $x^{\\ldots}$.'),
]
j1s = [
    spec('3/x² : −6/x³', 0, '-\\frac{6}{x^3}', 'correct', {'k': 3, 'n': 2}),
    spec('3/x² : −6x⁻³, forme refusée', 0, '-6x^{-3}', 'bad_form', {'k': 3, 'n': 2}),
    spec('Exposant n − 1', 0, '-\\frac{6}{x}', 'incorrect', {'k': 3, 'n': 2},
         'Écris $f\\left( x \\right) = 3 x^{-2}$ : en diminuant l\'exposant $-2$ de $1$, on obtient $-3$, pas $-1$.'),
    spec('Signe oublié', 0, '\\frac{6}{x^3}', 'incorrect', {'k': 3, 'n': 2},
         'L\'exposant $-2$ est négatif : il descend devant avec son signe.'),
    spec('xⁿ au lieu de 1/xⁿ', 0, '6x', 'incorrect', {'k': 3, 'n': 2},
         'Tu as dérivé $3 x^2$ : ici $x^2$ est au dénominateur.'),
    spec('1/x⁴ : −4/x⁵', 1, '-\\frac{4}{x^5}', 'correct', {'n': 4}),
    spec('1/x⁴ : −4x⁻⁵, forme refusée', 1, '-4x^{-5}', 'bad_form', {'n': 4}),
    spec('Exposant n − 1', 1, '-\\frac{4}{x^3}', 'incorrect', {'n': 4},
         'Écris $f\\left( x \\right) = x^{-4}$ : en diminuant l\'exposant $-4$ de $1$, on obtient $-5$, pas $-3$.'),
    spec('Signe oublié', 1, '\\frac{4}{x^5}', 'incorrect', {'n': 4},
         'L\'exposant $-4$ est négatif : il descend devant avec son signe.'),
    spec('Carré du dénominateur', 1, '-\\frac{1}{x^8}', 'incorrect', {'n': 4},
         'La formule de $\\dfrac{1}{x}$ ne se généralise pas ainsi : écris $f\\left( x \\right) = x^{-4}$.'),
]
ecrire('J1-deriver-un-sur-x-puissance-n', modele(
    'Dériver k/xⁿ en l\'écrivant kx⁻ⁿ',
    'Dériver k/xⁿ avec la formule de xⁿ pour un exposant négatif.',
    j1, j1s, R_266, level=2, cours=False))

# =============================================================================================
# K. Opérations sur les dérivées · Cours
# =============================================================================================

k1 = [
    choix('$u$ et $v$ sont deux fonctions dérivables sur un intervalle $I$. La dérivée de $uv$ est :',
          '$u\'v+uv\'$', ['$u\'v\'$', '$u\'v-uv\'$', '$u\'+v\'$'],
          ['$(uv)\'=u\'v+uv\'$ : on dérive chaque facteur à son tour, l\'autre restant tel quel.'],
          'Vérifie avec $u(x)=v(x)=x$ : $(x\\times x)\'=(x^2)\'=2x$.'),
    choix('On dérive $f(x)=({{a}}x{{b;+}})(x^2{{c;+}})$ avec $u(x)={{a}}x{{b;+}}$ et '
          '$v(x)=x^2{{c;+}}$. Sans réduire, $f\'(x)$ vaut :',
          '${{a}}(x^2{{c;+}})+({{a}}x{{b;+}})\\times2x$',
          ['${{a}}\\times2x$', '${{a}}(x^2{{c;+}})-({{a}}x{{b;+}})\\times2x$',
           '${{a}}(x^2{{c;+}})\\times({{a}}x{{b;+}})\\times2x$'],
          ['$u\'(x)={{a}}$ et $v\'(x)=2x$.',
           '$f\'(x)=u\'(x)v(x)+u(x)v\'(x)={{a}}(x^2{{c;+}})+({{a}}x{{b;+}})\\times2x$.'],
          'Calcule $u\'$ et $v\'$, puis applique $(uv)\'=u\'v+uv\'$.',
          [var('a', '2..5'), var('b', '1..9;±'), var('c', '1..9;±')]),
]
k1s = specs_choix(0, 4) + specs_choix(1, 4, {'a': 3, 'b': 1, 'c': -2})
ecrire('K1-cours-derivee-d-un-produit', modele(
    'Cours : dérivée d\'un produit',
    'Choisir (uv)′ = u′v + uv′, en général puis sur un exemple.',
    k1, k1s, R_394, delay=30))

k2 = [
    choix('$u$ et $v$ sont dérivables sur $I$, et $v$ ne s\'annule pas sur $I$. La dérivée de '
          '$\\dfrac{u}{v}$ est :',
          '$\\dfrac{u\'v-uv\'}{v^2}$',
          ['$\\dfrac{u\'v+uv\'}{v^2}$', '$\\dfrac{uv\'-u\'v}{v^2}$', '$\\dfrac{u\'}{v\'}$'],
          ['$\\left(\\dfrac{u}{v}\\right)\'=\\dfrac{u\'v-uv\'}{v^2}$ : attention au signe « $-$ » et '
           'à l\'ordre.'],
          'Le numérateur ressemble à celui du produit, avec un signe qui change.'),
    vrai_faux('Vrai ou faux : si $u$ et $v$ sont dérivables et $v$ ne s\'annule pas, '
              '$\\left(\\dfrac{u}{v}\\right)\'=\\dfrac{u\'}{v\'}$.',
              False,
              [' $\\left(\\dfrac{u}{v}\\right)\'=\\dfrac{u\'v-uv\'}{v^2}$.',
               'Contre-exemple : $\\dfrac{x}{x}=1$ a pour dérivée $0$, alors que '
               '$\\dfrac{1}{1}=1$.'],
              'Teste avec $u(x)=v(x)=x$.'),
]
k2s = specs_choix(0, 4) + specs_vf(1, False)
ecrire('K2-cours-derivee-d-un-quotient', modele(
    'Cours : dérivée d\'un quotient',
    'Choisir (u/v)′ = (u′v − uv′)/v² ; (u/v)′ n\'est pas u′/v′.',
    k2, k2s, R_396, delay=30))

k3 = [
    choix('$v$ est dérivable sur $I$ et ne s\'annule pas sur $I$. La dérivée de $\\dfrac{1}{v}$ est :',
          '$-\\dfrac{v\'}{v^2}$',
          ['$\\dfrac{v\'}{v^2}$', '$\\dfrac{1}{v\'}$', '$-\\dfrac{1}{v^2}$'],
          ['$\\left(\\dfrac{1}{v}\\right)\'=-\\dfrac{v\'}{v^2}$.',
           'Avec $v(x)=x$, on retrouve $\\left(\\dfrac1x\\right)\'=-\\dfrac{1}{x^2}$.'],
          'Vérifie ta réponse avec $v(x)=x$.'),
    choix('Sur $\\mathbb{R}$, la dérivée de $x\\mapsto\\dfrac{1}{x^2+{{c}}}$ est :',
          '$x\\mapsto-\\dfrac{2x}{(x^2+{{c}})^2}$',
          ['$x\\mapsto\\dfrac{1}{2x}$', '$x\\mapsto-\\dfrac{1}{(x^2+{{c}})^2}$',
           '$x\\mapsto\\dfrac{2x}{(x^2+{{c}})^2}$'],
          ['Avec $v(x)=x^2+{{c}}$ : $v\'(x)=2x$.',
           '$\\left(\\dfrac{1}{v}\\right)\'=-\\dfrac{v\'}{v^2}$, donc la dérivée est '
           '$x\\mapsto-\\dfrac{2x}{(x^2+{{c}})^2}$.'],
          'Repère $v$, calcule $v\'$, puis applique la formule de $\\dfrac1v$.',
          [var('c', '1..9')]),
]
k3s = specs_choix(0, 4) + specs_choix(1, 4, {'c': 4})
ecrire('K3-cours-derivee-de-un-sur-v', modele(
    'Cours : dérivée de 1/v',
    'Choisir (1/v)′ = −v′/v², en général puis sur un exemple.',
    k3, k3s, R_395, delay=30))

k4 = [
    vrai_faux('Vrai ou faux : si $u$ et $v$ sont dérivables sur $I$, alors $(u+v)\'=u\'+v\'$.',
              True, [' La dérivée d\'une somme est la somme des dérivées.'],
              'Teste avec $u(x)=x^2$ et $v(x)=x$.'),
    vrai_faux('Vrai ou faux : si $u$ est dérivable sur $I$ et $k$ est un réel, alors $(ku)\'=ku\'$.',
              True, [' Un facteur constant se garde : $(ku)\'=ku\'$. Exemple : $(5x^2)\'=10x$.'],
              'Teste avec $k=5$ et $u(x)=x^2$.'),
    vrai_faux('Vrai ou faux : si $u$ et $v$ sont dérivables sur $I$, alors $(uv)\'=u\'v\'$.',
              False,
              [' $(uv)\'=u\'v+uv\'$.',
               'Contre-exemple : $u(x)=v(x)=x$ ; $(x^2)\'=2x$, alors que $u\'v\'=1$.'],
              'Teste avec $u(x)=v(x)=x$.'),
]
k4s = specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False)
ecrire('K4-cours-somme-produit-par-un-reel', modele(
    'Cours : vrai ou faux sur les opérations',
    'Vrai ou faux : (u + v)′ = u′ + v′, (ku)′ = ku′, (uv)′ = u′v′.',
    k4, k4s, R_265, delay=30))

k5 = [
    carte('Formules de dérivation : somme, $ku$, produit, inverse, quotient ?',
          ['- $(u+v)\'=u\'+v\'$\n'
           '- $(ku)\'=ku\'$ ($k$ réel)\n'
           '- $(uv)\'=u\'v+uv\'$\n'
           '- $\\left(\\dfrac{1}{v}\\right)\'=-\\dfrac{v\'}{v^2}$ ($v$ ne s\'annule pas)\n'
           '- $\\left(\\dfrac{u}{v}\\right)\'=\\dfrac{u\'v-uv\'}{v^2}$ ($v$ ne s\'annule pas)'],
          'Cinq formules : deux faciles, trois à savoir par cœur.'),
]
ecrire('K5-carte-formules-des-operations', modele(
    'Cours : formules des opérations sur les dérivées',
    'Carte de cours : dérivée d\'une somme, de ku, d\'un produit, de 1/v, d\'un quotient.',
    k5, [], R_265, delay=30, carte=True))

# =============================================================================================
# L. Opérations sur les dérivées · Méthodes
# =============================================================================================

SOMME = 'la dérivée d\'une somme, avec $(ku)\'=ku\'$'
PRODUIT = 'la formule du produit $(uv)\'$'
QUOTIENT = 'la formule du quotient $\\left(\\dfrac{u}{v}\\right)\'$'
INVERSE = 'la formule de l\'inverse $\\left(\\dfrac{1}{v}\\right)\'$, multipliée par un réel'
L1_HINT = 'Regarde la dernière opération qu\'on ferait pour calculer $f(x)$.'
l1 = [
    choix('Soit $f(x)={{a}}x^3-\\dfrac{ {{b}} }{x}$. Sans faire le calcul : quelle formule utilise-t-on '
          'pour dériver $f$ ?',
          SOMME, [PRODUIT, QUOTIENT, INVERSE],
          ['$f$ est la somme de ${{a}}x^3$ et de $-{{b}}\\times\\dfrac1x$ : on dérive chaque terme.'],
          L1_HINT, [var('a', '2..5'), var('b', '2..9')]),
    choix('Soit $f(x)=(x^2+{{c}})\\sqrt{x}$, sur $]0\\,;+\\infty[$. Sans faire le calcul : quelle '
          'formule utilise-t-on pour dériver $f$ ?',
          PRODUIT, [SOMME, QUOTIENT, INVERSE],
          ['$f$ est le produit de $u(x)=x^2+{{c}}$ et de $v(x)=\\sqrt x$.'],
          L1_HINT, [var('c', '1..9')]),
    choix('Soit $f(x)=\\dfrac{ {{a}}x+1}{x^2+{{c}}}$. Sans faire le calcul : quelle formule '
          'utilise-t-on pour dériver $f$ ?',
          QUOTIENT, [SOMME, PRODUIT, INVERSE],
          ['$f$ est le quotient de $u(x)={{a}}x+1$ par $v(x)=x^2+{{c}}$, qui ne s\'annule pas.'],
          L1_HINT, [var('a', '2..5'), var('c', '1..9')]),
    choix('Soit $f(x)=\\dfrac{ {{k}} }{x^2+{{c}}}$. Sans faire le calcul : quelle formule est la plus '
          'simple pour dériver $f$ ?',
          INVERSE, [SOMME, PRODUIT, QUOTIENT],
          ['$f={{k}}\\times\\dfrac{1}{v}$ avec $v(x)=x^2+{{c}}$ : le numérateur est un nombre.',
           'La formule du quotient marche aussi, mais avec $u\'=0$ : c\'est plus long.'],
          'Le numérateur dépend-il de $x$ ?', [var('k', '2..9'), var('c', '1..9')]),
]
l1s = (specs_choix(0, 4, {'a': 3, 'b': 5}) + specs_choix(1, 4, {'c': 2})
       + specs_choix(2, 4, {'a': 2, 'c': 3}) + specs_choix(3, 4, {'k': 5, 'c': 1}))
ecrire('L1-methode-quelle-formule-de-derivation', modele(
    'Méthode : quelle formule pour dériver cette fonction ?',
    'Reconnaître la forme (somme, produit, quotient, inverse) avant de dériver.',
    l1, l1s, R_274))

l2 = [
    choix('Soit $f(x)=\\dfrac{ {{a}}x{{b;+}} }{ {{k}} }$. Pour dériver $f$, le plus simple est '
          'd\'écrire :',
          '$f(x)=\\dfrac{1}{ {{k}} }\\times({{a}}x{{b;+}})$, un réel fois une fonction',
          ['$f=\\dfrac{u}{v}$ avec $v(x)={{k}}$, et la formule du quotient',
           '$f=\\dfrac{1}{v}$ avec $v(x)={{a}}x{{b;+}}$',
           '$f=uv$ avec deux fonctions de $x$'],
          ['Le dénominateur ${{k}}$ est un nombre : $f$ est ${{a}}x{{b;+}}$ multipliée par '
           '$\\dfrac{1}{ {{k}} }$.',
           'Donc $f\'(x)=\\dfrac{ {{a}} }{ {{k}} }$, sans formule du quotient.'],
          'Le dénominateur dépend-il de $x$ ?',
          [var('a', '2..9'), var('b', '1..9;±'), var('k', '2..9')], ['a != k']),
    choix('Soit $f(x)=\\dfrac{ {{k}} }{ {{a}}x{{b;+}} }$. Pour dériver $f$, le plus simple est '
          'd\'écrire :',
          '$f={{k}}\\times\\dfrac{1}{v}$ avec $v(x)={{a}}x{{b;+}}$',
          ['$f(x)=\\dfrac{ {{k}} }{ {{a}} }\\times\\dfrac{1}{x}$',
           '$f(x)={{k}}\\times({{a}}x{{b;+}})$',
           '$f\'(x)=\\dfrac{0}{ {{a}} }$ : la dérivée du numérateur sur celle du dénominateur'],
          ['Le numérateur ${{k}}$ est un nombre, le dénominateur dépend de $x$.',
           '$f={{k}}\\times\\dfrac{1}{v}$, et $\\left(\\dfrac1v\\right)\'=-\\dfrac{v\'}{v^2}$.'],
          'Qu\'est-ce qui dépend de $x$ : le numérateur, le dénominateur ?',
          [var('a', '2..9'), var('b', '1..9;±'), var('k', '2..9')], ['a != k']),
]
l2s = specs_choix(0, 4, {'a': 2, 'b': 1, 'k': 3}) + specs_choix(1, 4, {'a': 2, 'b': -5, 'k': 3})
ecrire('L2-methode-quotient-ou-reel-fois-fonction', modele(
    'Méthode : quotient, inverse ou réel fois une fonction ?',
    'Un dénominateur constant n\'impose pas la formule du quotient ; un numérateur constant → 1/v.',
    l2, l2s, R_274))

l3 = [
    ranger('Remets dans l\'ordre les étapes pour dériver $f(x)=(x^2+{{c}})\\sqrt{x}$ sur '
           '$]0\\,;+\\infty[$.',
           ['On repère un produit $uv$, avec $u(x)=x^2+{{c}}$ et $v(x)=\\sqrt x$.',
            'On dérive : $u\'(x)=2x$ et $v\'(x)=\\dfrac{1}{2\\sqrt x}$.',
            'On applique $(uv)\'=u\'v+uv\'$.',
            'On réduit l\'expression obtenue.'],
           ['Reconnaître la forme, dériver chaque morceau, appliquer la formule, réduire.'],
           'Que faut-il connaître avant d\'appliquer la formule du produit ?',
           [var('c', '1..9')]),
    ranger('Remets dans l\'ordre les étapes pour dériver $f(x)=\\dfrac{2x+1}{x^2+{{c}}}$.',
           ['On repère un quotient $\\dfrac uv$, avec $u(x)=2x+1$ et $v(x)=x^2+{{c}}$.',
            'On dérive : $u\'(x)=2$ et $v\'(x)=2x$.',
            'On applique $\\left(\\dfrac uv\\right)\'=\\dfrac{u\'v-uv\'}{v^2}$.',
            'On développe et on réduit le numérateur.'],
           ['Reconnaître la forme, dériver chaque morceau, appliquer la formule, réduire.'],
           'Que faut-il connaître avant d\'appliquer la formule du quotient ?',
           [var('c', '1..9')]),
]
l3s = specs_ranger(0, ordre('L3-0'), {'c': 3}) + specs_ranger(1, ordre('L3-1'), {'c': 3})
ecrire('L3-methode-deriver-produit-quotient-etapes', modele(
    'Méthode : les étapes pour dériver un produit ou un quotient',
    'Ranger : repérer u et v, dériver u et v, appliquer la formule, réduire.',
    l3, l3s, R_274))

# =============================================================================================
# M. Variations et extremums · Cours
# =============================================================================================

m1 = [
    choix('$f$ est dérivable sur un intervalle $I$, et $f\'(x)>0$ pour tout $x$ de $I$. Alors :',
          '$f$ est strictement croissante sur $I$',
          ['$f$ est positive sur $I$', '$f$ est strictement décroissante sur $I$',
           '$f$ est constante sur $I$'],
          ['Le signe de $f\'$ donne le sens de variation de $f$ : $f\'>0$ sur $I$, donc $f$ '
           'strictement croissante sur $I$.',
           'Il ne dit rien du signe de $f$.'],
          'Le signe de $f\'$ renseigne-t-il sur le signe de $f$, ou sur ses variations ?'),
    choix('$f$ est dérivable sur un intervalle $I$, et $f\'(x)=0$ pour tout $x$ de $I$. Alors :',
          '$f$ est constante sur $I$',
          ['$f$ est nulle sur $I$', '$f$ s\'annule en un point de $I$',
           '$f$ est croissante puis décroissante sur $I$'],
          ['Une fonction de dérivée nulle sur un intervalle est constante sur cet intervalle.',
           'Elle n\'est pas forcément nulle : $x\\mapsto5$ a pour dérivée $0$.'],
          'Pense à $x\\mapsto5$.'),
    choix('$f$ est dérivable et décroissante sur un intervalle $I$. Alors :',
          '$f\'(x)\\leqslant0$ pour tout $x$ de $I$',
          ['$f(x)\\leqslant0$ pour tout $x$ de $I$', '$f\'$ est décroissante sur $I$',
           '$f\'(x)\\geqslant0$ pour tout $x$ de $I$'],
          ['Une fonction dérivable décroissante sur $I$ a une dérivée négative ou nulle sur $I$.'],
          'Le sens de variation de $f$ renseigne sur le signe de quelle fonction ?'),
]
m1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('M1-cours-signe-de-la-derivee-et-variations', modele(
    'Cours : signe de f′ et sens de variation de f',
    'f′ > 0 ⟹ f croissante ; f′ = 0 ⟹ f constante ; f décroissante ⟹ f′ ≤ 0.',
    m1, m1s, R_281, delay=30))

m2 = [
    vrai_faux('Vrai ou faux : si $f\'(a)=0$, alors $f$ admet un extremum en $a$.',
              False,
              [' Contre-exemple : $f(x)=x^3$. On a $f\'(0)=0$, mais $f$ est croissante sur '
               '$\\mathbb{R}$ : pas d\'extremum en $0$.',
               'Il faut que $f\'$ **change de signe** en $a$.'],
              'Pense à la fonction cube en $0$.'),
    vrai_faux('Vrai ou faux : si $f\'$ s\'annule en $a$ en changeant de signe, alors $f$ admet un '
              'extremum en $a$.',
              True,
              [' Si $f\'$ passe de $+$ à $-$, $f$ croît puis décroît : maximum en $a$.',
               'Si $f\'$ passe de $-$ à $+$ : minimum en $a$.'],
              'Dessine le tableau de variations correspondant.'),
    vrai_faux('Vrai ou faux : pour $f(x)=x^3$, on a $f\'(0)=0$, et $f$ admet un extremum en $0$.',
              False,
              [' $f\'(0)=3\\times0^2=0$, mais $f\'(x)=3x^2\\geqslant0$ ne change pas de signe : $f$ '
               'est croissante sur $\\mathbb{R}$.',
               'Pas d\'extremum en $0$.'],
              'Étudie le signe de $f\'(x)=3x^2$.'),
]
m2s = specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False)
ecrire('M2-cours-derivee-nulle-et-extremum', modele(
    'Cours : f′(a) = 0 suffit-il pour un extremum ?',
    'Vrai ou faux : une dérivée nulle ne suffit pas, il faut un changement de signe (x³ en 0).',
    m2, m2s, R_282, delay=30))

m3 = [
    choix('$f$ est dérivable sur un intervalle ouvert $I$ et admet un maximum en $a$, un réel de $I$. '
          'Alors :',
          '$f\'(a)=0$', ['$f(a)=0$', '$f\'(a)>0$', '$f\'(a)<0$'],
          ['En un extremum situé à l\'intérieur de l\'intervalle, le nombre dérivé est nul.'],
          'Juste avant $a$, $f$ croît ; juste après, elle décroît. Et en $a$ ?'),
    choix('$f$ est dérivable sur un intervalle ouvert $I$ et admet un minimum en $a$, un réel de $I$. '
          'La tangente à la courbe de $f$ au point d\'abscisse $a$ est :',
          'parallèle à l\'axe des abscisses',
          ['parallèle à l\'axe des ordonnées', 'la droite d\'équation $y=x$',
           'une droite qui passe par l\'origine'],
          ['En $a$, $f\'(a)=0$ : la tangente a pour coefficient directeur $0$, elle est '
           'horizontale.'],
          'Que vaut $f\'(a)$ en un extremum ?'),
]
m3s = specs_choix(0, 4) + specs_choix(1, 4)
ecrire('M3-cours-extremum-et-tangente-horizontale', modele(
    'Cours : extremum et tangente horizontale',
    'En un extremum intérieur, f′(a) = 0 et la tangente est horizontale.',
    m3, m3s, R_282, delay=30))

# =============================================================================================
# N. Variations et extremums · Méthodes
# =============================================================================================

N1_ETAPES = ['On calcule $f\'(x)$.',
             'On étudie le signe de $f\'(x)$.',
             'On en déduit les variations de $f$ et on dresse son tableau de variations.',
             'On lit les extremums dans le tableau et on calcule leurs valeurs.']
n1 = [
    ranger('$f$ est dérivable sur un intervalle $I$. Remets dans l\'ordre les étapes de l\'étude de ses '
           'variations.',
           N1_ETAPES,
           ['Dérivée, signe de la dérivée, variations, extremums.',
            '1. ' + N1_ETAPES[0] + '\n2. ' + N1_ETAPES[1] + '\n3. ' + N1_ETAPES[2] + '\n4. '
            + N1_ETAPES[3]],
           'Les variations de $f$ se déduisent du signe de quelle fonction ?'),
]
n1s = specs_ranger(0, ordre('N1-0'))
ecrire('N1-methode-etudier-les-variations', modele(
    'Méthode : les étapes de l\'étude des variations',
    'Ranger : f′, signe de f′, tableau de variations, extremums.',
    n1, n1s, R_283))

n2 = [
    choix('$f\'(x)={{a}}x{{b;+}}$. Sans faire le calcul : comment étudier le signe de $f\'(x)$ ?',
          'on cherche où ${{a}}x{{b;+}}$ s\'annule ; à droite de cette valeur, le signe est celui '
          'de ${{a}}$',
          ['on calcule le discriminant', 'on calcule $f\'(0)$ : son signe est celui de $f\'$',
           '$f\'(x)$ est toujours du signe de ${{b}}$'],
          ['$f\'(x)$ est affine : elle s\'annule une fois et change de signe à cet endroit.',
           'Son signe à droite est celui du coefficient de $x$.'],
          'Quelle sorte de fonction est $x\\mapsto{{a}}x{{b;+}}$ ?',
          [var('a', '2..5;±'), var('b', '1..9;±')]),
    choix('$f\'(x)={{a}}x^2{{b;+}}x{{c;+}}$. Sans faire le calcul : comment étudier le signe de '
          '$f\'(x)$ ?',
          'on calcule le discriminant et les racines ; le signe est celui de ${{a}}$ à l\'extérieur '
          'des racines',
          ['on regarde seulement le signe de ${{a}}$', 'on calcule $f\'(0)$',
           'on résout $f(x)=0$'],
          ['$f\'(x)$ est un trinôme du second degré : son signe se lit avec ses racines et le signe '
           'de son coefficient ${{a}}$.'],
          'Quelle sorte de fonction est $f\'$ ? Que sait-on de son signe ?',
          [var('a', '2..5;±'), var('b', '1..9;±'), var('c', '1..9;±')]),
    choix('$f\'(x)=\\dfrac{ {{a}}x{{b;+}} }{(x{{c;+}})^2}$, pour $x\\neq{{eval:-c}}$. Sans faire le '
          'calcul : comment étudier le signe de $f\'(x)$ ?',
          'le dénominateur est un carré, positif : $f\'(x)$ a le signe de son numérateur',
          ['on étudie le signe du dénominateur', '$f\'(x)$ est positif, car c\'est un quotient',
           'on développe le dénominateur'],
          ['$(x{{c;+}})^2>0$ pour $x\\neq{{eval:-c}}$ : le signe de $f\'(x)$ est celui de '
           '${{a}}x{{b;+}}$.'],
          'Quel est le signe d\'un carré non nul ?',
          [var('a', '2..5;±'), var('b', '1..9;±'), var('c', '1..9;±')]),
]
n2s = (specs_choix(0, 4, {'a': -3, 'b': 6}) + specs_choix(1, 4, {'a': 2, 'b': -6, 'c': 4})
       + specs_choix(2, 4, {'a': 2, 'b': -4, 'c': 1}))
ecrire('N2-methode-signe-de-la-derivee', modele(
    'Méthode : comment étudier le signe de f′(x) ?',
    'Selon la forme de f′ : affine, trinôme, quotient à dénominateur carré.',
    n2, n2s, R_283))

n3 = [
    choix('Sur $[{{m}}\\,;{{n}}]$, $f$ est croissante sur $[{{m}}\\,;{{p}}]$ puis décroissante sur '
          '$[{{p}}\\,;{{n}}]$. Sans faire le calcul : comment trouver le minimum de $f$ sur '
          '$[{{m}}\\,;{{n}}]$ ?',
          'on compare $f({{m}})$ et $f({{n}})$',
          ['on calcule $f({{p}})$', 'on résout $f\'(x)=0$', 'on calcule $f\'({{m}})$'],
          ['$f$ croît puis décroît : $f({{p}})$ est le **maximum**.',
           'Le minimum est atteint à une des bornes : le plus petit de $f({{m}})$ et $f({{n}})$.'],
          'Dessine le tableau de variations : où peut se trouver la plus petite valeur ?',
          [var('m', '-2..0'), var('p', '1..3'), var('n', '4..6')]),
    choix('Sur $[{{m}}\\,;{{n}}]$, $f$ est croissante sur $[{{m}}\\,;{{p}}]$ puis décroissante sur '
          '$[{{p}}\\,;{{n}}]$. Sans faire le calcul : comment trouver le maximum de $f$ sur '
          '$[{{m}}\\,;{{n}}]$ ?',
          'on calcule $f({{p}})$',
          ['on compare $f({{m}})$ et $f({{n}})$', 'on calcule $f\'({{p}})$',
           'on calcule $f({{n}})$, la plus grande borne'],
          ['$f$ croît jusqu\'en ${{p}}$, puis décroît : le maximum est $f({{p}})$.'],
          'Dessine le tableau de variations : où peut se trouver la plus grande valeur ?',
          [var('m', '-2..0'), var('p', '1..3'), var('n', '4..6')]),
]
n3s = specs_choix(0, 4, {'m': 0, 'p': 2, 'n': 5}) + specs_choix(1, 4, {'m': -1, 'p': 3, 'n': 6})
ecrire('N3-methode-extremum-sur-un-intervalle-ferme', modele(
    'Méthode : maximum et minimum sur un intervalle fermé',
    'Comparer l\'extremum local et les valeurs aux bornes, d\'après les variations.',
    n3, n3s, R_401))

# =============================================================================================
# O. Optimisation · Problèmes
# =============================================================================================

o1 = [
    variation('Une entreprise fabrique $q$ objets par jour, avec $0\\leqslant q\\leqslant100$. La '
              'recette est $R(q)={{r}}q$ et le coût $C(q)=q^2+{{c}}q+{{f}}$, en euros. Le bénéfice '
              'est $B(q)=R(q)-C(q)$.\n\nPour quelle quantité le bénéfice est-il maximal ? Quel est ce '
              'bénéfice maximal ?\n\n$q=?$ objets ; bénéfice maximal : $?$ €.',
              [var('r', '60|70|80|90|100'), var('c', '10|20|30'), var('f', '100|200|300')],
              [case('{{eval:(r-c)/2}}', [
                  erreur('{{eval:r-c}}',
                         '$B\'(q)=-2q+{{eval:r-c}}$ s\'annule pour $q=\\dfrac{ {{eval:r-c}} }{2}$.',
                         'Facteur 2 oublié'),
                  erreur('{{eval:r/2}}',
                         'Le bénéfice est $R(q)-C(q)$ : le coût ${{c}}q$ compte aussi.',
                         'Coût variable oublié'),
                  erreur('100',
                         'Produire le plus possible ne rend pas le bénéfice maximal : étudie le '
                         'signe de $B\'(q)$.', 'Borne')]),
               case('{{eval:(r-c)^2/4-f}}', [
                   erreur('{{eval:(r-c)^2/4}}',
                          'N\'oublie pas les frais fixes : $-{{f}}$ dans $B(q)$.', 'Frais fixes oubliés'),
                   erreur('{{eval:r*(r-c)/2}}',
                          'C\'est la recette : le bénéfice est la recette moins le coût.',
                          'Recette'),
                   erreur('{{eval:(r-c)^2/2-f}}',
                          'Calcule $B$ en $q={{eval:(r-c)/2}}$ : $-q^2+{{eval:r-c}}q-{{f}}$.',
                          'Carré oublié')])],
              ['$B(q)={{r}}q-(q^2+{{c}}q+{{f}})=-q^2+{{eval:r-c}}q-{{f}}$.',
               '$B\'(q)=-2q+{{eval:r-c}}$ : positive pour $q<{{eval:(r-c)/2}}$, négative après. '
               '$B$ est maximal pour $q=\\mathbf{ {{eval:(r-c)/2}} }$.',
               '$B({{eval:(r-c)/2}})=\\mathbf{ {{eval:(r-c)^2/4-f}} }$ €.'],
              'Écris $B(q)$, dérive-le, et étudie le signe de $B\'(q)$.',
              ['(r-c)^2/4 > f']),
    variation('Une entreprise fabrique $q$ milliers d\'objets, avec $0\\leqslant q\\leqslant20$. Son '
              'bénéfice, en milliers d\'euros, est $B(q)=-q^3+{{eval:3*k^2}}q-{{f}}$.\n\nPour quelle '
              'quantité le bénéfice est-il maximal ? Quel est ce bénéfice maximal ?\n\n$q=?$ milliers '
              'd\'objets ; bénéfice maximal : $?$ milliers d\'euros.',
              [var('k', '4..9'), var('f', '50|100|150')],
              [case('{{k}}', [
                  erreur('{{eval:3*k^2}}',
                         '$B\'(q)=-3q^2+{{eval:3*k^2}}$ s\'annule quand $q^2={{eval:k^2}}$.',
                         'Équation mal résolue'),
                  erreur('{{eval:k^2}}',
                         '$q^2={{eval:k^2}}$ donne $q={{k}}$ : prends la racine carrée.',
                         'Racine oubliée'),
                  erreur('20',
                         'Produire le plus possible ne rend pas le bénéfice maximal : étudie le '
                         'signe de $B\'(q)$.', 'Borne')]),
               case('{{eval:2*k^3-f}}', [
                   erreur('{{eval:2*k^3}}',
                          'N\'oublie pas le $-{{f}}$ dans $B(q)$.', 'Constante oubliée'),
                   erreur('{{eval:3*k^3-f}}',
                          'Calcule $B({{k}})=-{{k}}^3+{{eval:3*k^2}}\\times{{k}}-{{f}}$ : le terme '
                          '$-{{k}}^3$ compte.', 'Cube oublié'),
                   erreur('{{eval:4*k^3-f}}',
                          '$-{{k}}^3+{{eval:3*k^3}}={{eval:2*k^3}}$, pas ${{eval:4*k^3}}$.',
                          'Signe du cube')])],
              ['$B\'(q)=-3q^2+{{eval:3*k^2}}=3({{eval:k^2}}-q^2)$ : positive sur $[0\\,;{{k}}[$, '
               'négative sur $]{{k}}\\,;20]$.',
               '$B$ est maximal pour $q=\\mathbf{ {{k}} }$.',
               '$B({{k}})=-{{eval:k^3}}+{{eval:3*k^3}}-{{f}}=\\mathbf{ {{eval:2*k^3-f}} }$.'],
              'Dérive $B$ et cherche où $B\'(q)$ change de signe sur $[0\\,;20]$.'),
]
o1s = [
    spec('r 80, c 20, f 200 : q = 30, B = 700', 0, ['30', '700'], 'correct',
         {'r': 80, 'c': 20, 'f': 200}),
    spec('Facteur 2 oublié', 0, ['60', '700'], 'incorrect', {'r': 80, 'c': 20, 'f': 200},
         '$B\'(q)=-2q+60$ s\'annule pour $q = \\dfrac{60}{2}$.'),
    spec('Coût variable oublié', 0, ['40', '700'], 'incorrect', {'r': 80, 'c': 20, 'f': 200},
         'Le bénéfice est $R \\left( q \\right) - C \\left( q \\right)$ : le coût $20 q$ compte aussi.'),
    spec('Frais fixes oubliés', 0, ['30', '900'], 'incorrect', {'r': 80, 'c': 20, 'f': 200},
         'N\'oublie pas les frais fixes : $-200$ dans $B \\left( q \\right)$.'),
    spec('Recette', 0, ['30', '2400'], 'incorrect', {'r': 80, 'c': 20, 'f': 200},
         'C\'est la recette : le bénéfice est la recette moins le coût.'),
    spec('k 5, f 100 : q = 5, B = 150', 1, ['5', '150'], 'correct', {'k': 5, 'f': 100}),
    spec('Racine oubliée', 1, ['25', '150'], 'incorrect', {'k': 5, 'f': 100},
         '$q^2 = 25$ donne $q = 5$ : prends la racine carrée.'),
    spec('Constante oubliée', 1, ['5', '250'], 'incorrect', {'k': 5, 'f': 100},
         'N\'oublie pas le $-100$ dans $B \\left( q \\right)$.'),
    spec('Cube oublié', 1, ['5', '275'], 'incorrect', {'k': 5, 'f': 100},
         'Calcule $B(5)=-5^3+75\\times5-100$ : le terme $-5^3$ compte.'),
]
ecrire('O1-optimisation-benefice-maximal', modele(
    'Optimisation : bénéfice maximal',
    'Bénéfice B(q) du second degré ou de degré 3 : quantité qui le rend maximal, bénéfice maximal.',
    o1, o1s, R_284, level=3, delay=240, cours=False))

o2 = [
    variation('Pour $0<x<{{k}}\\sqrt3$, on construit un rectangle sous la parabole '
              '$y={{eval:3*k^2}}-x^2$ : ses sommets sont $(-x\\,;0)$, $(x\\,;0)$, '
              '$(x\\,;{{eval:3*k^2}}-x^2)$ et $(-x\\,;{{eval:3*k^2}}-x^2)$. Son aire est '
              '$A(x)=2x({{eval:3*k^2}}-x^2)$.\n\nPour quelle valeur de $x$ l\'aire est-elle maximale ? '
              'Quelle est l\'aire maximale ?\n\n$x=?$ ; aire maximale : $?$',
              [var('k', '1..4')],
              [case('{{k}}', [
                  erreur('{{eval:k^2}}',
                         '$A\'(x)={{eval:6*k^2}}-6x^2$ s\'annule quand $x^2={{eval:k^2}}$ : prends la '
                         'racine carrée.', 'Racine oubliée'),
                  erreur('{{eval:3*k^2}}',
                         'C\'est la hauteur maximale de la parabole : étudie le signe de $A\'(x)$.',
                         'Sommet de la parabole'),
                  erreur('{{eval:2*k}}',
                         '$x$ est la demi-largeur du rectangle : résous $A\'(x)=0$.',
                         'Largeur')]),
               case('{{eval:4*k^3}}', [
                   erreur('{{eval:2*k^3}}',
                          'Le rectangle va de $-x$ à $x$ : sa largeur est $2 x$.', 'Demi-rectangle'),
                   erreur('{{eval:6*k^3}}',
                          'La hauteur en $x={{k}}$ est ${{eval:3*k^2}}-{{eval:k^2}}={{eval:2*k^2}}$.',
                          'Hauteur fausse'),
                   erreur('{{eval:2*k^2}}',
                          'C\'est la hauteur du rectangle : multiplie par sa largeur $2 x$.',
                          'Hauteur seule')])],
              ['$A(x)={{eval:6*k^2}}x-2x^3$, donc $A\'(x)={{eval:6*k^2}}-6x^2=6({{eval:k^2}}-x^2)$.',
               '$A\'(x)>0$ pour $0<x<{{k}}$ et $A\'(x)<0$ pour $x>{{k}}$ : l\'aire est maximale pour '
               '$x=\\mathbf{ {{k}} }$.',
               '$A({{k}})=2\\times{{k}}\\times{{eval:2*k^2}}=\\mathbf{ {{eval:4*k^3}} }$.'],
              'Développe $A(x)$, dérive, et étudie le signe de $A\'(x)$.'),
    variation('Pour $0<x<{{k}}\\sqrt3$, on construit un rectangle dont un sommet est l\'origine, deux '
              'côtés sont sur les axes, et le sommet opposé est le point $(x\\,;{{eval:3*k^2}}-x^2)$ '
              'de la parabole $y={{eval:3*k^2}}-x^2$. Son aire est $A(x)=x({{eval:3*k^2}}-x^2)$.'
              '\n\nPour quelle valeur de $x$ l\'aire est-elle maximale ? Quelle est l\'aire '
              'maximale ?\n\n$x=?$ ; aire maximale : $?$',
              [var('k', '1..4')],
              [case('{{k}}', [
                  erreur('{{eval:k^2}}',
                         '$A\'(x)={{eval:3*k^2}}-3x^2$ s\'annule quand $x^2={{eval:k^2}}$ : prends '
                         'la racine carrée.', 'Racine oubliée'),
                  erreur('{{eval:3*k^2}}',
                         'C\'est la hauteur maximale de la parabole : étudie le signe de $A\'(x)$.',
                         'Sommet de la parabole'),
                  erreur('{{eval:k*k*3/2}}',
                         'Résous $A\'(x)=0$, avec $A\'(x)={{eval:3*k^2}}-3x^2$.',
                         'Équation fausse')]),
               case('{{eval:2*k^3}}', [
                   erreur('{{eval:3*k^3}}',
                          'La hauteur en $x={{k}}$ est ${{eval:3*k^2}}-{{eval:k^2}}={{eval:2*k^2}}$.',
                          'Hauteur fausse'),
                   erreur('{{eval:2*k^2}}',
                          'C\'est la hauteur du rectangle : multiplie par sa largeur $x$.',
                          'Hauteur seule'),
                   erreur('{{eval:4*k^3}}',
                          'Le rectangle va de $0$ à $x$ : sa largeur est $x$, pas $2 x$.',
                          'Largeur doublée')])],
              ['$A(x)={{eval:3*k^2}}x-x^3$, donc $A\'(x)={{eval:3*k^2}}-3x^2=3({{eval:k^2}}-x^2)$.',
               '$A\'(x)>0$ pour $0<x<{{k}}$ et $A\'(x)<0$ pour $x>{{k}}$ : l\'aire est maximale pour '
               '$x=\\mathbf{ {{k}} }$.',
               '$A({{k}})={{k}}\\times{{eval:2*k^2}}=\\mathbf{ {{eval:2*k^3}} }$.'],
              'Développe $A(x)$, dérive, et étudie le signe de $A\'(x)$.'),
]
o2s = [
    spec('k 2 : x = 2, A = 32', 0, ['2', '32'], 'correct', {'k': 2}),
    spec('Racine oubliée', 0, ['4', '32'], 'incorrect', {'k': 2},
         '$A\'(x)=24-6x^2$ s\'annule quand $x^2 = 4$ : prends la racine carrée.'),
    spec('Demi-rectangle', 0, ['2', '16'], 'incorrect', {'k': 2},
         'Le rectangle va de $-x$ à $x$ : sa largeur est $2 x$.'),
    spec('Hauteur seule', 0, ['2', '8'], 'incorrect', {'k': 2},
         'C\'est la hauteur du rectangle : multiplie par sa largeur $2 x$.'),
    spec('k 3 : x = 3, A = 54', 1, ['3', '54'], 'correct', {'k': 3}),
    spec('Racine oubliée', 1, ['9', '54'], 'incorrect', {'k': 3},
         '$A\'(x)=27-3x^2$ s\'annule quand $x^2 = 9$ : prends la racine carrée.'),
    spec('Hauteur seule', 1, ['3', '18'], 'incorrect', {'k': 3},
         'C\'est la hauteur du rectangle : multiplie par sa largeur $x$.'),
    spec('Largeur doublée', 1, ['3', '108'], 'incorrect', {'k': 3},
         'Le rectangle va de $0$ à $x$ : sa largeur est $x$, pas $2 x$.'),
]
ecrire('O2-optimisation-rectangle-sous-une-parabole', modele(
    'Optimisation : rectangle d\'aire maximale sous une parabole',
    'Aire A(x) d\'un rectangle inscrit sous une parabole : x qui la rend maximale, aire maximale.',
    o2, o2s, R_284, level=3, delay=240, cours=False))

# =============================================================================================
# P. Inégalités et position de deux courbes · Méthodes
# =============================================================================================

P1_ETAPES = ['On pose $h(x)=f(x)-g(x)$.',
             'On étudie les variations de $h$ : dérivée, signe de la dérivée.',
             'On en déduit le minimum de $h$ et on montre qu\'il est positif ou nul.',
             'On conclut : $h(x)\\geqslant0$, donc $f(x)\\geqslant g(x)$.']
p1 = [
    ranger('On veut démontrer que $f(x)\\geqslant g(x)$ pour tout $x$ d\'un intervalle $I$. Remets les '
           'étapes dans l\'ordre.',
           P1_ETAPES,
           ['On ramène l\'inégalité au signe d\'une différence, qu\'on étudie par ses variations.',
            '1. ' + P1_ETAPES[0] + '\n2. ' + P1_ETAPES[1] + '\n3. ' + P1_ETAPES[2] + '\n4. '
            + P1_ETAPES[3]],
           'Comparer deux nombres, c\'est étudier le signe de leur différence.'),
    ranger('On veut démontrer que $x^3+{{eval:2*a^3}}\\geqslant{{eval:3*a^2}}x$ pour tout '
           '$x\\geqslant0$. Remets les étapes dans l\'ordre.',
           ['On pose $h(x)=x^3-{{eval:3*a^2}}x+{{eval:2*a^3}}$, pour $x\\geqslant0$.',
            'On dérive : $h\'(x)=3x^2-{{eval:3*a^2}}=3(x-{{a}})(x+{{a}})$.',
            'Sur $[0\\,;+\\infty[$, $h$ décroît puis croît : son minimum est '
            '$h({{a}})={{eval:a^3}}-{{eval:3*a^3}}+{{eval:2*a^3}}=0$.',
            'Donc $h(x)\\geqslant0$, c\'est-à-dire $x^3+{{eval:2*a^3}}\\geqslant{{eval:3*a^2}}x$.'],
           ['Différence, dérivée, minimum, conclusion.'],
           'Par quelle fonction commence-t-on ?',
           [var('a', '1..3')]),
]
p1s = specs_ranger(0, ordre('P1-0')) + specs_ranger(1, ordre('P1-1'), {'a': 2})
ecrire('P1-methode-inegalite-par-les-variations', modele(
    'Méthode : établir une inégalité par les variations',
    'Ranger : poser f − g, l\'étudier, montrer que son minimum est positif, conclure.',
    p1, p1s, R_285))

p2 = [
    choix('Pour étudier la position relative des courbes de $f$ et de $g$ sur un intervalle $I$, on '
          'étudie :',
          'le signe de $f(x)-g(x)$',
          ['le signe de $f\'(x)-g\'(x)$', 'le signe de $f(x)$, puis celui de $g(x)$',
           'les variations de $f$'],
          ['La courbe de $f$ est au-dessus de celle de $g$ là où $f(x)-g(x)\\geqslant0$, '
           'au-dessous là où $f(x)-g(x)\\leqslant0$.'],
          'Être au-dessus, c\'est avoir une ordonnée plus grande.'),
    choix('Sur un intervalle $I$, on a $f(x)-g(x)<0$. Alors, sur $I$ :',
          'la courbe de $f$ est au-dessous de celle de $g$',
          ['la courbe de $f$ est au-dessus de celle de $g$', '$f$ est décroissante',
           'les deux courbes se coupent'],
          ['$f(x)-g(x)<0$ signifie $f(x)<g(x)$ : la courbe de $f$ est au-dessous de celle de $g$.'],
          'Traduis $f(x)-g(x)<0$ en comparant $f(x)$ et $g(x)$.'),
    choix('Les courbes de $f$ et de $g$ se coupent aux points dont l\'abscisse est solution de :',
          '$f(x)=g(x)$',
          ['$f\'(x)=g\'(x)$', '$f(x)=0$', '$f(x)\\times g(x)=0$'],
          ['Un point commun aux deux courbes a la même abscisse et la même ordonnée : '
           '$f(x)=g(x)$.'],
          'Un point d\'intersection est sur les deux courbes : que vaut son ordonnée ?'),
]
p2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('P2-methode-position-relative', modele(
    'Méthode : position relative de deux courbes',
    'Étudier le signe de f − g : au-dessus, au-dessous, points d\'intersection.',
    p2, p2s, R_286))
