"""Écrit les 18 modèles neufs de la partie « Valeurs intermédiaires » du chantier
series-tspe-continuite (Terminale spécialité) dans scripts/questions/tspe-series-continuite-b/.

Phase 0 : docs/wip/series-tspe-continuite-progress.md, section « Lot des modèles : phase 0 »,
groupes F à K :
- F. TVI · Cours (F1 à F3) : marqueur « question de cours » ; F2 = carte (`courseCard`), modèle à
  part (le marqueur vaut pour le modèle entier) ;
- G. TVI · Méthodes (G1 à G5) : choix de la démarche sans calcul, bonne proposition écrite en
  premier ; G4 = étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts) ;
- H. TVI · Applications (H1, H2), I. TVI · Problèmes (I1 à I4), J. Encadrer une solution ·
  Applications (J1 à J3), K. Encadrer une solution · Algorithmes (K1) : cases, erreurs prévues
  (de vraies erreurs d'élèves, pas de valeur inventée pour atteindre trois), spec `incorrect`
  qui nomme chaque message.

Un coup de pouce par variation, qui ne donne jamais la réponse. Rangement : nœuds vérifiés dans
des modèles publiés (« Fonctions > Continuité > valeurs intermédiaires », « Fonctions >
Continuité > encadrement d'une solution », apostrophe droite).

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues sans formule que la résolution
réécrirait ; dans un bloc ```python, aucun `{{eval:…}}` (K1 écrit `10**(-p)`).

Usage : python3 docs/wip/questions/series-tspe-continuite-b.py scripts/questions/tspe-series-continuite-b
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VI = 'Fonctions > Continuité > valeurs intermédiaires'
ENC = 'Fonctions > Continuité > encadrement d\'une solution'
R428 = {'noeud': VI, 'point': 'TSPE-428'}
R429 = {'noeud': VI, 'point': 'TSPE-429'}
R430 = {'noeud': VI, 'point': 'TSPE-430'}
R431 = {'noeud': ENC, 'point': 'TSPE-431'}
R433 = {'noeud': ENC, 'point': 'TSPE-433'}

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
COURS = {'courseQuestion': True}
DECIMAUX = {'blankDefaults': {'acceptDecimal': True}}


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, level, variations, specs, rangement, delay=60, shared=None,
           options=None):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['T_SPE'], 'level': level, 'delay': delay, 'status': 'draft',
         'shared': shared if shared is not None else {},
         'variations': variations, 'testSpecs': specs}
    if options is not None:
        m['options'] = options
    return m


def bloc_choix(propositions):
    return '\n\n```choix\n' + ''.join('- ' + p + '\n' for p in propositions) + '```'


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    return {'statement': enonce + bloc_choix([bonne] + autres), 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, n, variables=None, juste='Bonne réponse'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


def dec(x, n=None):
    """Nombre en écriture d'élève (virgule), arrondi à n décimales si demandé."""
    if n is not None:
        x = round(x, n)
    s = repr(float(x))
    if s.endswith('.0'):
        s = s[:-2]
    return s.replace('.', '{,}')


MODELES = []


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
    MODELES.append(nom)


AB = '$\\left[a\\,;b\\right]$'

# =============================================================================================
# F. Théorème des valeurs intermédiaires · Cours
# =============================================================================================

# F1 — conclusion du TVI (TSPE-428)
H_F1 = ('Le théorème des valeurs intermédiaires garantit l\'existence d\'une solution ; pour '
        'l\'unicité, il faut une hypothèse de plus.')
f1 = [
    choix('Soit $f$ une fonction **continue** sur ' + AB + ' et $k$ un réel compris entre $f(a)$ '
          'et $f(b)$. D\'après le théorème des valeurs intermédiaires, l\'équation $f(x)=k$ admet '
          'dans ' + AB + ' :', 'au moins une solution',
          ['exactement une solution', 'aucune solution', 'au plus une solution'],
          ['Le théorème des valeurs intermédiaires dit que $f$ prend **au moins une fois** la '
           'valeur $k$ sur ' + AB + '. Il ne dit rien du nombre exact de solutions : une courbe '
           'peut couper plusieurs fois la droite d\'équation $y=k$.'], H_F1),
    choix('Soit $f$ une fonction **continue et strictement monotone** sur ' + AB + ' et $k$ un '
          'réel compris entre $f(a)$ et $f(b)$. L\'équation $f(x)=k$ admet dans ' + AB + ' :',
          'exactement une solution',
          ['au moins deux solutions', 'aucune solution',
           'au moins une solution, sans qu\'on puisse savoir combien'],
          ['Le théorème des valeurs intermédiaires donne au moins une solution.',
           'Strictement monotone, $f$ ne prend jamais deux fois la même valeur : la solution est '
           'unique (corollaire du théorème des valeurs intermédiaires).'], H_F1),
    choix('Le théorème des valeurs intermédiaires s\'applique à une fonction $f$ sur ' + AB
          + ' et à un réel $k$ lorsque :',
          '$f$ est continue sur ' + AB + ' et $k$ est compris entre $f(a)$ et $f(b)$',
          ['$f$ est strictement monotone sur ' + AB + ' et $k$ est compris entre $f(a)$ et $f(b)$',
           '$f$ est continue sur ' + AB + ' et $k$ est compris entre $a$ et $b$',
           '$f$ est définie sur ' + AB + ' et $f(a)\\neq f(b)$'],
          ['Les deux hypothèses sont la **continuité** de $f$ sur ' + AB + ' et un réel $k$ compris '
           'entre les **images** $f(a)$ et $f(b)$ (pas entre $a$ et $b$).'],
          'Il faut une hypothèse sur la fonction et une sur le réel $k$ : $k$ se compare-t-il à des '
          'abscisses ou à des images ?'),
]
ecrire('F1-cours-conclusion-du-tvi', modele(
    'Cours : ce que conclut le théorème des valeurs intermédiaires',
    'Question de cours : « au moins une » solution (TVI), « exactement une » (strictement '
    'monotone), hypothèses du théorème.',
    1, f1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R428, delay=30,
    options=COURS))

# F2 — carte : énoncer le TVI (TSPE-428)
VERSO_TVI = [
    '**Théorème des valeurs intermédiaires.** Soit $f$ une fonction **continue** sur un intervalle '
    + AB + '. Pour tout réel $k$ compris entre $f(a)$ et $f(b)$, l\'équation $f(x)=k$ admet **au '
    'moins une** solution dans ' + AB + '.',
    'Autrement dit, $f$ prend sur ' + AB + ' toutes les valeurs comprises entre $f(a)$ et $f(b)$.',
    'Si de plus $f$ est **strictement monotone** sur ' + AB + ', la solution est **unique**.']
ecrire('F2-cours-carte-theoreme-des-valeurs-intermediaires', modele(
    'Cours : énoncer le théorème des valeurs intermédiaires',
    'Carte de cours : théorème des valeurs intermédiaires et cas strictement monotone.',
    1,
    [carte('Énonce le théorème des valeurs intermédiaires.', VERSO_TVI,
           'Commence par l\'hypothèse sur $f$, puis dis ce que l\'on sait de l\'équation '
           '$f(x)=k$.'),
     carte('$f$ est continue sur ' + AB + ' et $k$ est compris entre $f(a)$ et $f(b)$. Que '
           'peut-on dire de l\'équation $f(x)=k$ ? Et si $f$ est de plus strictement monotone ?',
           VERSO_TVI, 'Distingue « au moins une » et « exactement une » solution.')],
    [], R428, delay=30, options={'courseQuestion': True, 'courseCard': True}))

# F3 — fonction non continue (TSPE-428)
H_F3 = ('Pense à une fonction « en escalier » qui saute de $-1$ à $1$ en $0$ : est-elle '
        'continue ? s\'annule-t-elle ?')
SAUT = ('$f$ est définie sur $\\left[-1\\,;1\\right]$ par $f(x)=-1$ si $x<0$ et $f(x)=1$ si '
        '$x\\geqslant0$')
f3 = [
    vrai_faux('Soit $f$ une fonction définie sur ' + AB + ' telle que $f(a)<0<f(b)$. Même si $f$ '
              'n\'est pas continue sur ' + AB + ', $f$ s\'annule forcément sur ' + AB + '.', False,
              [' : sans continuité, $f$ peut « sauter » par-dessus $0$. Par exemple, ' + SAUT
               + ' : $f(-1)<0<f(1)$, mais $f$ ne prend jamais la valeur $0$.'], H_F3),
    vrai_faux(SAUT[0].upper() + SAUT[1:] + '. Comme $f(-1)<0<f(1)$, le théorème des valeurs '
              'intermédiaires prouve que $f$ s\'annule sur $\\left[-1\\,;1\\right]$.', False,
              [' : $f$ n\'est pas continue en $0$ (elle saute de $-1$ à $1$), donc le théorème des '
               'valeurs intermédiaires ne s\'applique pas. D\'ailleurs, $f$ ne prend que les '
               'valeurs $-1$ et $1$ : elle ne s\'annule jamais.'],
              'Vérifie d\'abord l\'hypothèse du théorème : $f$ est-elle continue sur '
              '$\\left[-1\\,;1\\right]$ ?'),
    vrai_faux('Une fonction $f$ **non continue** sur ' + AB + ', avec $f(a)<0<f(b)$, peut quand '
              'même s\'annuler sur ' + AB + '.', True,
              [' : le théorème des valeurs intermédiaires ne s\'applique pas, mais cela ne prouve '
               'pas que $f$ ne s\'annule pas. Par exemple, une fonction égale à $x$ sur '
               '$\\left[-1\\,;0{,}5\\right]$ et à $1$ sur $\\left]0{,}5\\,;1\\right]$ n\'est pas '
               'continue en $0{,}5$, et pourtant elle s\'annule en $0$.'],
              'Quand l\'hypothèse d\'un théorème manque, le théorème ne conclut rien : ni oui, ni '
              'non.'),
    vrai_faux('Si $f$ est continue sur ' + AB + ' et si $f(a)\\times f(b)<0$, alors $f$ s\'annule '
              'au moins une fois sur ' + AB + '.', True,
              [' : $f(a)\\times f(b)<0$ signifie que $f(a)$ et $f(b)$ sont de signes contraires, '
               'donc $0$ est compris entre $f(a)$ et $f(b)$. $f$ est continue : d\'après le '
               'théorème des valeurs intermédiaires, $f(x)=0$ a au moins une solution dans '
               + AB + '.'],
              'Que signifie un produit strictement négatif pour les signes de $f(a)$ et $f(b)$ ?'),
]
ecrire('F3-cours-tvi-sans-continuite', modele(
    'Cours : le théorème des valeurs intermédiaires sans continuité',
    'Vrai ou faux : sans continuité, f(a) < 0 < f(b) ne garantit pas que f s\'annule ; le TVI '
    'ne s\'applique pas à une fonction qui saute.',
    2, f3, specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True), R428,
    delay=30, options=COURS))

# =============================================================================================
# G. Théorème des valeurs intermédiaires · Méthodes
# =============================================================================================

# G1 — au moins une solution : que vérifier ? (TSPE-428)
H_G1 = ('Rappelle-toi les deux hypothèses du théorème des valeurs intermédiaires : une sur la '
        'fonction, une sur le réel cherché.')
g1 = [
    choix('Pour montrer que l\'équation $f(x)=k$ admet **au moins une** solution dans ' + AB
          + ', il faut vérifier :',
          'que $f$ est continue sur ' + AB + ' et que $k$ est compris entre $f(a)$ et $f(b)$',
          ['que $f$ est strictement croissante sur ' + AB,
           'que $f$ est continue sur ' + AB + ' et que $k$ est compris entre $a$ et $b$',
           'que $f(a)=k$ ou $f(b)=k$'],
          ['On applique le théorème des valeurs intermédiaires : $f$ continue sur ' + AB + ' et '
           '$k$ compris entre $f(a)$ et $f(b)$.'], H_G1),
    choix('On veut montrer que l\'équation $x^3+x={{k}}$ admet au moins une solution dans '
          '$\\left[1\\,;2\\right]$. Sans faire le calcul, quelle démarche choisir ?',
          'Justifier que $x\\mapsto x^3+x$ est continue, calculer ses valeurs en $1$ et en $2$, '
          'et vérifier que ${{k}}$ est compris entre elles',
          ['Résoudre l\'équation $x^3+x={{k}}$ par le calcul',
           'Vérifier que ${{k}}$ est compris entre $1$ et $2$',
           'Calculer la dérivée de $x\\mapsto x^3+x$ et vérifier qu\'elle est positive'],
          ['On ne sait pas résoudre cette équation de degré $3$ : on applique le théorème des '
           'valeurs intermédiaires à $g:x\\mapsto x^3+x$, continue (c\'est un polynôme).',
           '$g(1)=2$ et $g(2)=10$ : ${{k}}$ est compris entre $g(1)$ et $g(2)$, donc l\'équation '
           'a au moins une solution dans $\\left[1\\,;2\\right]$.'],
          'On ne demande pas la solution, seulement son existence : quel théorème le permet ?',
          [var('k', '3..9')]),
    choix('Pour montrer qu\'une fonction $f$ **s\'annule** au moins une fois sur ' + AB + ', il '
          'faut vérifier :',
          'que $f$ est continue sur ' + AB + ' et que $f(a)$ et $f(b)$ sont de signes contraires',
          ['que $f$ est continue sur ' + AB + ' et que $f(a)$ et $f(b)$ sont de même signe',
           'que $f$ est strictement monotone sur ' + AB,
           'que $f(a)+f(b)=0$'],
          ['S\'annuler, c\'est résoudre $f(x)=0$ : on applique le théorème des valeurs '
           'intermédiaires avec $k=0$.',
           '$0$ est compris entre $f(a)$ et $f(b)$ exactement quand $f(a)$ et $f(b)$ sont de '
           'signes contraires.'], 'Ici, le réel $k$ du théorème vaut $0$.'),
]
ecrire('G1-methode-montrer-l-existence-d-une-solution', modele(
    'Méthode : montrer qu\'une équation a au moins une solution',
    'Choisir la démarche sans calculer : continuité et k entre f(a) et f(b) (TVI).',
    1, g1, specs_choix(0, 4) + specs_choix(1, 4, {'k': 5}) + specs_choix(2, 4), R428))

# G2 — exactement une solution : que faut-il de plus ? (TSPE-429)
H_G2 = 'Pour que $f$ ne prenne pas deux fois la même valeur, que faut-il sur ses variations ?'
g2 = [
    choix('Le théorème des valeurs intermédiaires a montré que l\'équation $f(x)=k$ admet au moins '
          'une solution dans ' + AB + '. Pour montrer que cette solution est **unique**, il faut '
          'de plus :',
          'que $f$ soit strictement monotone sur ' + AB,
          ['que $f$ soit dérivable sur ' + AB,
           'que $f(a)$ et $f(b)$ soient de signes contraires',
           'que $k$ soit égal à $0$'],
          ['Une fonction strictement monotone ne prend jamais deux fois la même valeur : la '
           'solution est unique (corollaire du théorème des valeurs intermédiaires).'], H_G2),
    choix('Pour justifier qu\'une fonction dérivable $f$ est strictement monotone sur ' + AB
          + ', on peut :',
          'étudier le signe de $f\'(x)$ sur ' + AB,
          ['comparer $f(a)$ et $f(b)$',
           'vérifier que $f$ est continue sur ' + AB,
           'calculer $f\\left(\\dfrac{a+b}{2}\\right)$'],
          ['Si $f\'(x)>0$ sur ' + AB + ' (sauf éventuellement en des points isolés), $f$ est '
           'strictement croissante ; si $f\'(x)<0$, strictement décroissante.',
           'Comparer $f(a)$ et $f(b)$ ne suffit pas : $f$ peut monter puis descendre entre les '
           'deux.'], 'Quel outil relie le sens de variation d\'une fonction à un signe ?'),
    choix('Une fonction $f$ est continue sur ' + AB + ', avec $f(a)<0<f(b)$, mais elle n\'est pas '
          'monotone sur ' + AB + '. Que peut-on dire du nombre de solutions de $f(x)=0$ dans '
          + AB + ' ?',
          'Il y en a au moins une, mais on ne peut pas dire combien',
          ['Il y en a exactement une', 'Il n\'y en a aucune', 'Il y en a exactement deux'],
          ['Le théorème des valeurs intermédiaires donne au moins une solution.',
           'Sans monotonie, la courbe peut couper plusieurs fois l\'axe des abscisses : on ne peut '
           'pas conclure à l\'unicité.'], H_G2),
]
ecrire('G2-methode-montrer-l-unicite-d-une-solution', modele(
    'Méthode : montrer qu\'une équation a exactement une solution',
    'Choisir la démarche sans calculer : l\'unicité demande la stricte monotonie (signe de la '
    'dérivée).',
    2, g2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R429))

# G3 — nombre de solutions sur ℝ d'après un tableau de variations (TSPE-430)
H_G3 = ('Découpe le domaine en intervalles où $f$ est strictement monotone, et traite chaque '
        'intervalle à part.')
TABLEAU_G3 = ('\n\n```variation\nvariable: x\ndomain: -inf, -1, 2, +inf\n\nvariation: f(x)\n'
              '  -inf: -inf, bottom\n  -1: 3, top\n  2: -2, bottom\n  +inf: +inf, top\n```\n\n')
g3 = [
    choix('Pour compter les solutions de l\'équation $f(x)=k$ à partir du tableau de variations '
          'd\'une fonction continue $f$, on :',
          'applique le corollaire du théorème des valeurs intermédiaires sur chaque intervalle où '
          '$f$ est strictement monotone, puis on additionne',
          ['compte les flèches du tableau de variations',
           'applique une seule fois le théorème des valeurs intermédiaires sur tout le domaine',
           'vérifie seulement que $k$ est compris entre le minimum et le maximum de $f$'],
          ['Sur chaque intervalle où $f$ est continue et strictement monotone, l\'équation a une '
           'solution si $k$ est compris entre les valeurs (ou limites) aux bornes, aucune sinon.',
           'Le nombre total de solutions est la somme des nombres trouvés sur chaque intervalle.'],
          H_G3),
    choix('Le tableau ci-dessous donne les variations d\'une fonction $f$ continue sur '
          '$\\mathbb{R}$.' + TABLEAU_G3 + 'Pour compter les solutions de $f(x)=k$, sur quels '
          'intervalles applique-t-on le corollaire du théorème des valeurs intermédiaires ?',
          '$\\left]-\\infty\\,;-1\\right]$, $\\left[-1\\,;2\\right]$ et $\\left[2\\,;+\\infty\\right[$',
          ['$\\left]-\\infty\\,;0\\right]$ et $\\left[0\\,;+\\infty\\right[$',
           '$\\left[-2\\,;3\\right]$',
           '$\\left]-\\infty\\,;-1\\right]$ et $\\left[2\\,;+\\infty\\right[$ seulement'],
          ['$f$ change de sens de variation en $-1$ et en $2$ : elle est strictement monotone sur '
           'chacun des trois intervalles $\\left]-\\infty\\,;-1\\right]$, $\\left[-1\\,;2\\right]$ '
           'et $\\left[2\\,;+\\infty\\right[$.'], H_G3),
    choix('Sur un intervalle où $f$ est continue et strictement monotone, le réel $k$ n\'est pas '
          'compris entre les valeurs (ou les limites) de $f$ aux bornes. On en conclut que, sur '
          'cet intervalle, l\'équation $f(x)=k$ :',
          'n\'a aucune solution',
          ['a exactement une solution', 'a au moins une solution',
           'peut avoir une solution : on ne peut pas conclure'],
          ['Strictement monotone, $f$ prend sur cet intervalle seulement les valeurs comprises '
           'entre ses valeurs (ou limites) aux bornes : $k$ n\'en fait pas partie, il n\'est '
           'jamais atteint.'],
          'Une fonction strictement croissante sur $\\left[a\\,;b\\right]$ prend-elle des valeurs '
          'plus grandes que $f(b)$ ?'),
]
ecrire('G3-methode-nombre-de-solutions-tableau-de-variations', modele(
    'Méthode : compter les solutions de f(x) = k avec un tableau de variations',
    'Choisir la démarche sans calculer : découper en intervalles de stricte monotonie, '
    'appliquer le corollaire du TVI sur chacun, additionner.',
    2, g3, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R430))

# G4 — rédaction du cas strictement monotone : étapes à ranger (TSPE-430)
# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts (variables
# vides : variations sans tirage).
ORDRES = {'G4-0': ['3', '0', '1', '2'], 'G4-1': ['3', '0', '1', '2']}
H_G4 = ('Chaque étape s\'appuie sur la précédente : par quoi faut-il commencer pour pouvoir '
        'parler du signe de la dérivée ?')
g4 = [
    ranger('On veut rédiger que l\'équation $x^3+3x-5=0$ admet une unique solution dans '
           '$\\left[0\\,;2\\right]$. On note $f(x)=x^3+3x-5$. Remets les étapes de la rédaction '
           'dans l\'ordre.',
           ['$f$ est dérivable sur $\\left[0\\,;2\\right]$ (c\'est un polynôme), donc continue sur '
            '$\\left[0\\,;2\\right]$.',
            'Pour tout $x$, $f\'(x)=3x^2+3>0$, donc $f$ est strictement croissante sur '
            '$\\left[0\\,;2\\right]$.',
            'Comme $f$ est strictement croissante, elle va de $f(0)=-5$ à $f(2)=9$ sur '
            '$\\left[0\\,;2\\right]$ : $0$ est compris entre $f(0)$ et $f(2)$.',
            'D\'après le corollaire du théorème des valeurs intermédiaires, l\'équation $f(x)=0$ '
            'admet une unique solution dans $\\left[0\\,;2\\right]$.'],
           ['On justifie d\'abord la dérivabilité, qui donne la continuité et permet de calculer '
            '$f\'$.',
            'Le signe de $f\'$ donne la stricte monotonie, puis les valeurs aux bornes situent $0$.',
            'Les trois hypothèses réunies (continuité, stricte monotonie, $0$ entre les images), '
            'on conclut.'], H_G4),
    ranger('On veut rédiger que l\'équation $\\mathrm{e}^x+x=2$ admet une unique solution dans '
           '$\\left[-1\\,;1\\right]$. On note $g(x)=\\mathrm{e}^x+x$. Remets les étapes de la '
           'rédaction dans l\'ordre.',
           ['$g$ est dérivable sur $\\mathbb{R}$, donc continue sur $\\left[-1\\,;1\\right]$.',
            'Pour tout $x$, $g\'(x)=\\mathrm{e}^x+1>0$, donc $g$ est strictement croissante sur '
            '$\\left[-1\\,;1\\right]$.',
            'Comme $g$ est strictement croissante, elle va de $g(-1)=\\mathrm{e}^{-1}-1$ à '
            '$g(1)=\\mathrm{e}+1$ sur $\\left[-1\\,;1\\right]$ : $2$ est compris entre ces deux '
            'valeurs.',
            'D\'après le corollaire du théorème des valeurs intermédiaires, l\'équation $g(x)=2$ '
            'admet une unique solution dans $\\left[-1\\,;1\\right]$.'],
           ['On justifie d\'abord la dérivabilité, qui donne la continuité et permet de calculer '
            '$g\'$.',
            'Le signe de $g\'$ donne la stricte monotonie ; $g(-1)\\approx-0{,}63$ et '
            '$g(1)\\approx3{,}72$ encadrent $2$.',
            'Les trois hypothèses réunies, on conclut.'], H_G4),
]
ecrire('G4-methode-rediger-le-corollaire-du-tvi-etapes', modele(
    'Méthode : rédiger le corollaire du TVI (étapes)',
    'Remettre dans l\'ordre la rédaction du cas strictement monotone : continuité, monotonie, k '
    'entre les images, conclusion.',
    2, g4, specs_ranger(0, ORDRES['G4-0']) + specs_ranger(1, ORDRES['G4-1']), R430, delay=90))

# G5 — intervalle ouvert ou infini : les limites (TSPE-429)
H_G5 = ('Sur un intervalle ouvert ou infini, $f(a)$ ou $f(b)$ n\'existe pas : par quoi le '
        'remplacer ?')
g5 = [
    choix('$f$ est continue et strictement croissante sur $\\mathbb{R}$. Pour appliquer le '
          'corollaire du théorème des valeurs intermédiaires à l\'équation $f(x)=k$ sur '
          '$\\mathbb{R}$, on remplace $f(a)$ et $f(b)$ par :',
          'les limites de $f$ en $-\\infty$ et en $+\\infty$',
          ['$f(0)$ et $f(1)$', 'les valeurs $f(-1000)$ et $f(1000)$',
           'les valeurs de $f\'$ en $-\\infty$ et en $+\\infty$'],
          ['Sur un intervalle infini, on utilise les limites aux bornes : si $k$ est strictement '
           'compris entre $\\displaystyle\\lim_{x\\to-\\infty}f(x)$ et '
           '$\\displaystyle\\lim_{x\\to+\\infty}f(x)$, l\'équation a une unique solution.'], H_G5),
    choix('$f$ est continue et strictement décroissante sur $\\left]0\\,;+\\infty\\right[$, avec '
          '$\\displaystyle\\lim_{x\\to0}f(x)=+\\infty$ et $\\displaystyle\\lim_{x\\to+\\infty}f(x)'
          '={{L}}$. Pour quels réels $k$ l\'équation $f(x)=k$ admet-elle une unique solution sur '
          '$\\left]0\\,;+\\infty\\right[$ ?',
          'pour $k>{{L}}$',
          ['pour $k\\geqslant{{L}}$', 'pour $k<{{L}}$', 'pour tout réel $k$'],
          ['$f$ prend toutes les valeurs strictement comprises entre ses limites ${{L}}$ et '
           '$+\\infty$.',
           'La limite ${{L}}$ n\'est **pas atteinte** : $f(x)={{L}}$ n\'a pas de solution. '
           'L\'équation a une unique solution exactement quand $k>{{L}}$.'],
          'Une limite en $+\\infty$ est-elle une valeur prise par la fonction ?',
          [var('L', '-3..3')]),
    choix('$f$ est continue et strictement croissante sur $\\left]a\\,;b\\right]$ (elle n\'est pas '
          'définie en $a$). Pour appliquer le corollaire du théorème des valeurs intermédiaires '
          'sur $\\left]a\\,;b\\right]$, on utilise :',
          'la limite de $f$ en $a$ et la valeur $f(b)$',
          ['$f(a)$ et $f(b)$', 'la limite de $f$ en $b$ et la valeur $f(a)$',
           'les valeurs $f\'(a)$ et $f\'(b)$'],
          ['En $b$, $f$ est définie : on utilise $f(b)$. En $a$, la borne est ouverte : on '
           'remplace $f(a)$ par la limite de $f$ en $a$.'], H_G5),
]
ecrire('G5-methode-tvi-sur-un-intervalle-ouvert-ou-infini', modele(
    'Méthode : théorème des valeurs intermédiaires sur un intervalle ouvert ou infini',
    'Choisir la démarche : remplacer f(a), f(b) par les limites aux bornes ouvertes ; une limite '
    'n\'est pas atteinte.',
    2, g5, specs_choix(0, 4) + specs_choix(1, 4, {'L': 2}) + specs_choix(2, 4), R429))

# =============================================================================================
# H. Théorème des valeurs intermédiaires · Applications
# =============================================================================================

# H1 — f(x) = x³ + 3x − c sur [a ; a + 1] (TSPE-430)
SIGNE_H1 = bloc_choix(['$f\'(x)>0$ pour tout réel $x$', '$f\'(x)<0$ pour tout réel $x$',
                       '$f\'(x)$ change de signe sur l\'intervalle'])
M_CONST = 'N\'oublie pas le terme constant de $f$.'
M_SIGNE_C = 'Le terme constant de $f$ est retranché : attention à son signe.'
M_CUBE_TRIPLE = 'Le cube d\'un nombre, c\'est ce nombre multiplié trois fois par lui-même, pas son triple.'
M_CUBE_NEG = 'Le cube d\'un nombre négatif est négatif.'
M_NB_SIGNES = ('Compare les signes de $f$ aux deux bornes : $f$ est continue et strictement '
               'croissante.')


def h1_variation(a_expr, variables, conditions):
    enonce = ('Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)=x^3+3x-{{c}}$. On étudie '
              'l\'équation $f(x)=0$ sur l\'intervalle $\\left[{{a}}\\,;{{b}}\\right]$.\n\n'
              'Quel est le signe de $f\'(x)$ ?' + SIGNE_H1 + '\n\n$f({{a}})=?$\n\n$f({{b}})=?$'
              '\n\nCombien de solutions l\'équation $f(x)=0$ admet-elle dans '
              '$\\left[{{a}}\\,;{{b}}\\right]$ ?\n\n$?$')
    return variation(
        enonce, variables,
        [case('0'),
         case('{{fa}}', [erreur('{{eval:a^3+3*a}}', M_CONST, 'Terme constant oublié'),
                         erreur('{{eval:a^3+3*a+c}}', M_SIGNE_C, 'Signe du terme constant'),
                         erreur('{{eval:3*a+3*a-c}}', M_CUBE_TRIPLE, 'Cube pris pour le triple')]
              + ([erreur('{{eval:-(a^3)+3*a-c}}', M_CUBE_NEG, 'Cube d\'un négatif')]
                 if a_expr == 'neg' else [])),
         case('{{fb}}', [erreur('{{eval:b^3+3*b}}', M_CONST, 'Terme constant oublié'),
                         erreur('{{eval:b^3+3*b+c}}', M_SIGNE_C, 'Signe du terme constant'),
                         erreur('{{eval:3*b+3*b-c}}', M_CUBE_TRIPLE, 'Cube pris pour le triple')]),
         case('{{n}}', [erreur('{{eval:1-n}}', M_NB_SIGNES, 'Signes aux bornes mal lus')])],
        ['$f\'(x)=3x^2+3$ : un carré est positif, donc $f\'(x)\\geqslant3>0$. $f$ est '
         'strictement croissante sur $\\mathbb{R}$, et continue (c\'est un polynôme).',
         '$f({{a}})=({{a}})^3+3\\times({{a}})-{{c}}={{fa}}$ et $f({{b}})={{b}}^3+3\\times{{b}}-{{c}}'
         '={{fb}}$.',
         '{{if:n==1|$f({{a}})$ et $f({{b}})$ sont de signes contraires : $0$ est compris entre '
         'eux. $f$ étant continue et strictement croissante, l\'équation $f(x)=0$ admet '
         '$\\textcolor{{{color:primary.0}}}{\\text{exactement une solution}}$ dans '
         '$\\left[{{a}}\\,;{{b}}\\right]$.|$f({{a}})$ et $f({{b}})$ sont de même signe : $f$ étant '
         'strictement croissante, ses valeurs sur $\\left[{{a}}\\,;{{b}}\\right]$ restent entre '
         '$f({{a}})$ et $f({{b}})$, et $0$ n\'est pas atteint : '
         '$\\textcolor{{{color:primary.0}}}{\\text{aucune solution}}$.}}'],
        'Calcule $f\'(x)$ pour le sens de variation, puis regarde les signes de $f$ aux deux '
        'bornes.', conditions)


V_H1_DERIVEES = [var('fa', '{{eval:a^3+3*a-c}}'),
                 var('fb', '{{eval:b^3+3*b-c}}'), var('n', '{{eval:(1-sign(fa*fb))/2}}')]
h1 = [
    h1_variation('pos', [var('a', '0..2'), var('c', '3..40'), var('b', '{{eval:a+1}}')]
                 + V_H1_DERIVEES,
                 ['fa != 0', 'fb != 0']),
    h1_variation('neg', [var('a', '{{eval:-1}}'), var('c', '3..7'), var('b', '{{eval:1}}')]
                 + V_H1_DERIVEES,
                 ['fa != 0', 'fb != 0']),
]
# v0, a = 1, c = 10 : f(1) = −6, f(2) = 4 → 1 solution ; a = 2, c = 10 : f(2) = 4, f(3) = 26 → 0
V0 = {'a': 1, 'c': 10}
V0b = {'a': 2, 'c': 10}
V1 = {'c': 3}  # [−1 ; 1] : f(−1) = −7, f(1) = 1 → 1 solution
h1s = [
    spec('a = 1, c = 10 : une solution', 0, ['0', '-6', '4', '1'], 'correct', V0),
    spec('Erreur : signe de f\' faux', 0, ['1', '-6', '4', '1'], 'incorrect', V0),
    spec('Erreur : terme constant oublié', 0, ['0', '4', '4', '1'], 'incorrect', V0, M_CONST),
    spec('Erreur : signe du terme constant', 0, ['0', '14', '4', '1'], 'incorrect', V0, M_SIGNE_C),
    spec('Erreur : cube pris pour le triple', 0, ['0', '-4', '4', '1'], 'incorrect', V0,
         M_CUBE_TRIPLE),
    spec('Erreur : aucune solution', 0, ['0', '-6', '4', '0'], 'incorrect', V0, M_NB_SIGNES),
    spec('a = 2, c = 10 : aucune solution', 0, ['0', '4', '26', '0'], 'correct', V0b),
    spec('Erreur : une solution', 0, ['0', '4', '26', '1'], 'incorrect', V0b, M_NB_SIGNES),
    spec('Erreur : f(3) constante oubliée', 0, ['0', '4', '36', '0'], 'incorrect', V0b, M_CONST),
    spec('[−1 ; 1], c = 3 : une solution', 1, ['0', '-7', '1', '1'], 'correct', V1),
    spec('Erreur : cube d\'un négatif', 1, ['0', '-5', '1', '1'], 'incorrect', V1, M_CUBE_NEG),
    spec('Erreur : aucune solution', 1, ['0', '-7', '1', '0'], 'incorrect', V1, M_NB_SIGNES),
    spec('Erreur : f(1) cube pris pour le triple', 1, ['0', '-7', '3', '1'], 'incorrect', V1,
         M_CUBE_TRIPLE),
    spec('[−1 ; 1], c = 6 : aucune solution', 1, ['0', '-10', '-2', '0'], 'correct', {'c': 6}),
]
ecrire('H1-application-x3-plus-3x-moins-c', modele(
    'Théorème des valeurs intermédiaires : x³ + 3x − c sur un intervalle',
    'Signe de la dérivée, valeurs aux bornes, nombre de solutions de f(x) = 0 sur un intervalle '
    '(corollaire du TVI).',
    2, h1, h1s, R430, delay=120))

# H2 — g(x) = eˣ + x sur ℝ (TSPE-430)
M_LIM_EXP0 = ('$\\mathrm{e}^x$ tend vers $0$, mais $x$ tend vers $-\\infty$ : la somme tend vers '
              '$-\\infty$.')
M_LIM_MOINS_X = 'Quand $x$ tend vers $-\\infty$, $-x$ tend vers $+\\infty$.'
M_FI = ('C\'est une forme indéterminée : factorise par $x$ pour voir quel terme l\'emporte.')
M_H2_UNE = ('$g$ est strictement croissante : elle ne prend jamais deux fois la même valeur, et '
            'ses limites lui font prendre toutes les valeurs.')
h2 = [
    variation('Soit $g$ la fonction définie sur $\\mathbb{R}$ par $g(x)=\\mathrm{e}^x+x$. Elle est '
              'continue, et strictement croissante car $g\'(x)=\\mathrm{e}^x+1>0$.\n\n'
              '$\\displaystyle\\lim_{x\\to-\\infty}g(x)=?$\n\n'
              '$\\displaystyle\\lim_{x\\to+\\infty}g(x)=?$\n\n'
              'Combien de solutions l\'équation $g(x)={{k}}$ admet-elle sur $\\mathbb{R}$ ?\n\n$?$',
              [var('k', '-6..6')],
              [case('-\\infty', [erreur('0', M_LIM_EXP0, 'Limite de e^x prise pour celle de g'),
                                 erreur('+\\infty', M_LIM_EXP0, 'Signe de la limite')]),
               case('+\\infty'),
               case('1', [erreur('0', M_H2_UNE, 'Aucune solution'),
                          erreur('2', M_H2_UNE, 'Deux solutions')])],
              ['En $-\\infty$ : $\\mathrm{e}^x\\to0$ et $x\\to-\\infty$, donc $g(x)\\to-\\infty$. En '
               '$+\\infty$ : $\\mathrm{e}^x\\to+\\infty$ et $x\\to+\\infty$, donc '
               '$g(x)\\to+\\infty$.',
               '$g$ est continue et strictement croissante sur $\\mathbb{R}$, et ${{k}}$ est '
               'compris entre $-\\infty$ et $+\\infty$ : l\'équation $g(x)={{k}}$ admet '
               '$\\textcolor{{{color:primary.0}}}{\\text{exactement une solution}}$ (corollaire du '
               'théorème des valeurs intermédiaires).'],
              'Sur $\\mathbb{R}$, on remplace $g(a)$ et $g(b)$ par les limites de $g$ en $-\\infty$ '
              'et en $+\\infty$.'),
    variation('Soit $g$ la fonction définie sur $\\mathbb{R}$ par $g(x)=\\mathrm{e}^x-x$. Elle est '
              'continue ; $g\'(x)=\\mathrm{e}^x-1$, donc $g$ est strictement décroissante sur '
              '$\\left]-\\infty\\,;0\\right]$, strictement croissante sur '
              '$\\left[0\\,;+\\infty\\right[$, et $g(0)=1$.\n\n'
              '$\\displaystyle\\lim_{x\\to-\\infty}g(x)=?$\n\n'
              '$\\displaystyle\\lim_{x\\to+\\infty}g(x)=?$\n\n'
              'Combien de solutions l\'équation $g(x)={{k}}$ admet-elle sur $\\mathbb{R}$ ?\n\n$?$',
              [var('k', '-4..6'), var('n', '{{eval:1+sign(k-1)}}')],
              [case('+\\infty', [erreur('-\\infty', M_LIM_MOINS_X, 'Signe de −x')]),
               case('+\\infty', [erreur('0', M_FI, 'Forme indéterminée'),
                                 erreur('-\\infty', M_FI, 'Forme indéterminée')]),
               case('{{n}}', [erreur('{{eval:2-n}}',
                                     'Traite à part chacun des deux intervalles où $g$ est '
                                     'strictement monotone, et compare ${{k}}$ au minimum $1$.',
                                     'Minimum mal utilisé'),
                              erreur('1', 'Il y a deux intervalles où $g$ est strictement '
                                     'monotone : chacun peut donner une solution.',
                                     'Un seul intervalle traité')])],
              ['En $-\\infty$ : $\\mathrm{e}^x\\to0$ et $-x\\to+\\infty$, donc $g(x)\\to+\\infty$. '
               'En $+\\infty$ : $g(x)=x\\left(\\dfrac{\\mathrm{e}^x}{x}-1\\right)$ et '
               '$\\dfrac{\\mathrm{e}^x}{x}\\to+\\infty$, donc $g(x)\\to+\\infty$.',
               'Sur $\\left]-\\infty\\,;0\\right]$, $g$ décroît de $+\\infty$ à $1$ ; sur '
               '$\\left[0\\,;+\\infty\\right[$, elle croît de $1$ à $+\\infty$.',
               '{{if:k>1|${{k}}>1$ : une solution sur chaque intervalle, soit '
               '$\\textcolor{{{color:primary.0}}}{2}$ solutions.|${{k}}<1$ : ${{k}}$ est plus petit '
               'que le minimum de $g$, $\\textcolor{{{color:primary.0}}}{0}$ solution.}}'],
              'Applique le corollaire du théorème des valeurs intermédiaires sur chacun des deux '
              'intervalles de monotonie, avec les limites et le minimum.', ['k != 1']),
]
h2s = [
    spec('k = 3 : −∞, +∞, 1', 0, ['-\\infty', '+\\infty', '1'], 'correct', {'k': 3}),
    spec('k = −2 : une solution aussi', 0, ['-\\infty', '+\\infty', '1'], 'correct', {'k': -2}),
    spec('Erreur : limite 0 en −∞', 0, ['0', '+\\infty', '1'], 'incorrect', {'k': 3}, M_LIM_EXP0),
    spec('Erreur : +∞ en −∞', 0, ['+\\infty', '+\\infty', '1'], 'incorrect', {'k': 3},
         M_LIM_EXP0),
    spec('Erreur : aucune solution pour k négatif', 0, ['-\\infty', '+\\infty', '0'], 'incorrect',
         {'k': -2}, M_H2_UNE),
    spec('Erreur : deux solutions', 0, ['-\\infty', '+\\infty', '2'], 'incorrect', {'k': 3},
         M_H2_UNE),
    spec('k = 4 : deux solutions', 1, ['+\\infty', '+\\infty', '2'], 'correct', {'k': 4}),
    spec('k = −1 : aucune solution', 1, ['+\\infty', '+\\infty', '0'], 'correct', {'k': -1}),
    spec('Erreur : signe de −x', 1, ['-\\infty', '+\\infty', '2'], 'incorrect', {'k': 4},
         M_LIM_MOINS_X),
    spec('Erreur : forme indéterminée lue 0', 1, ['+\\infty', '0', '2'], 'incorrect', {'k': 4},
         M_FI),
    spec('Erreur : une seule solution', 1, ['+\\infty', '+\\infty', '1'], 'incorrect', {'k': 4},
         'Il y a deux intervalles où $g$ est strictement monotone : chacun peut donner une '
         'solution.'),
    spec('Erreur : deux solutions sous le minimum', 1, ['+\\infty', '+\\infty', '2'], 'incorrect',
         {'k': -1}),
]
ecrire('H2-application-exponentielle-plus-x-sur-r', modele(
    'Théorème des valeurs intermédiaires sur ℝ : eˣ + x et eˣ − x',
    'Limites aux bornes de ℝ, puis nombre de solutions de g(x) = k (corollaire du TVI sur un '
    'intervalle infini).',
    2, h2, h2s, R430, delay=120))

# =============================================================================================
# I. Théorème des valeurs intermédiaires · Problèmes
# =============================================================================================

# I1 — bénéfice B(x) = −x³ + 3x² + 9x − c sur [0 ; 5] (TSPE-430)
CTX_I1 = ('Une entreprise fabrique chaque jour entre $0$ et $500$ objets. Son bénéfice, en milliers '
          'd\'euros, pour $x$ centaines d\'objets fabriqués est $B(x)=-x^3+3x^2+9x-{{c}}$, avec '
          '$x\\in\\left[0\\,;5\\right]$. La fonction $B$ est continue ; son tableau de variations '
          'est le suivant.\n\n```variation\nvariable: x\ndomain: 0, 3, 5\n\nvariation: B(x)\n'
          '  0: {{b0}}, bottom\n  3: {{b3}}, top\n  5: {{b5}}, bottom\n```\n\n')
M_I1_UN = ('$B$ change de sens de variation en $3$ : applique le théorème sur '
           '$\\left[0\\,;3\\right]$, puis sur $\\left[3\\,;5\\right]$.')
M_I1_ZERO = ('$B \\left( 0 \\right)$ et $B \\left( 5 \\right)$ sont négatifs, mais $B$ devient positif entre les deux : découpe '
             '$\\left[0\\,;5\\right]$ en deux intervalles.')
V_I1 = [var('c', '{{c0}}'), var('b0', '{{eval:-c}}'), var('b3', '{{eval:27-c}}'),
        var('b5', '{{eval:-5-c}}')]
i1 = [
    variation(CTX_I1 + 'Pour combien de quantités d\'objets fabriqués le bénéfice est-il nul ?'
              '\n\n$?$',
              [var('c0', '12..26')] + V_I1,
              [case('2', [erreur('1', M_I1_UN, 'Un seul intervalle traité'),
                          erreur('0', M_I1_ZERO, 'Bornes seules regardées')])],
              ['Sur $\\left[0\\,;3\\right]$, $B$ est continue et strictement croissante de '
               '${{b0}}$ à ${{b3}}$ : $0$ est compris entre ces valeurs, donc $B(x)=0$ a une '
               'unique solution.',
               'Sur $\\left[3\\,;5\\right]$, $B$ est continue et strictement décroissante de '
               '${{b3}}$ à ${{b5}}$ : de même, une unique solution.',
               'Le bénéfice est nul pour $\\textcolor{{{color:primary.0}}}{2}$ quantités '
               'd\'objets fabriqués.'],
              'Applique le corollaire du théorème des valeurs intermédiaires sur chaque intervalle '
              'où $B$ est strictement monotone.'),
    variation(CTX_I1 + 'Pour combien de quantités d\'objets fabriqués le bénéfice vaut-il '
              '${{k}}$ milliers d\'euros ?\n\n$?$',
              [var('c0', '15..26'), var('k', '1..6')] + V_I1
              + [var('n', '{{eval:1+sign(27-c-k)}}')],
              [case('{{n}}', [erreur('{{eval:2-n}}',
                                     'Compare ${{k}}$ au bénéfice maximal ${{b3}}$, atteint pour '
                                     '$x=3$.', 'Maximum mal lu'),
                              erreur('1', M_I1_UN, 'Un seul intervalle traité')])],
              ['Le bénéfice maximal est $B(3)={{b3}}$.',
               '{{if:n==2|${{k}}$ est compris entre ${{b0}}$ et ${{b3}}$ et entre ${{b5}}$ et '
               '${{b3}}$ : une solution sur $\\left[0\\,;3\\right]$, une sur '
               '$\\left[3\\,;5\\right]$, soit $\\textcolor{{{color:primary.0}}}{2}$ quantités.|'
               '${{k}}$ est plus grand que le bénéfice maximal ${{b3}}$ : '
               '$\\textcolor{{{color:primary.0}}}{0}$ quantité ne convient.}}'],
              'Compare la valeur cherchée aux valeurs du tableau, intervalle par intervalle.',
              ['27-c != k']),
]
i1s = [
    spec('c = 21 : deux quantités', 0, '2', 'correct', {'c0': 21}),
    spec('Erreur : une seule', 0, '1', 'incorrect', {'c0': 21}, M_I1_UN),
    spec('Erreur : aucune', 0, '0', 'incorrect', {'c0': 21}, M_I1_ZERO),
    spec('c = 21, k = 3 : deux quantités', 1, '2', 'correct', {'c0': 21, 'k': 3}),
    spec('c = 24, k = 5 : aucune', 1, '0', 'correct', {'c0': 24, 'k': 5}),
    spec('Erreur : une seule', 1, '1', 'incorrect', {'c0': 21, 'k': 3}, M_I1_UN),
    spec('Erreur : aucune au lieu de deux', 1, '0', 'incorrect', {'c0': 21, 'k': 3},
         'Compare $3$ au bénéfice maximal $6$, atteint pour $x = 3$.'),
]
ecrire('I1-probleme-benefice-nul', modele(
    'Problème : pour quelles productions le bénéfice est-il nul ?',
    'Bénéfice cubique sur [0 ; 5], tableau de variations donné : nombre de solutions de B(x) = 0 '
    'ou B(x) = k, intervalle par intervalle.',
    3, i1, i1s, R430, delay=180))

# I2 — température continue sur une journée (TSPE-428)
H_I2 = ('La température varie sans sauter d\'une valeur à l\'autre : c\'est une fonction continue '
        'du temps. Où se trouve $20$ par rapport aux deux relevés ?')
i2 = [
    choix('La température $T$ (en °C) dans une serre varie de façon continue au cours de la '
          'journée. À $0$ h, elle vaut ${{t0}}$ °C ; à $12$ h, elle vaut ${{t1}}$ °C. La '
          'température a-t-elle été égale à $20$ °C entre $0$ h et $12$ h ?',
          'Oui : $T$ est continue et $20$ est compris entre $T(0)$ et $T(12)$',
          ['Oui, et une seule fois, car $T$ est continue',
           'On ne peut pas savoir sans l\'expression de $T$',
           'Non : la température a pu monter sans passer par $20$ °C'],
          ['$T$ est continue sur $\\left[0\\,;12\\right]$, $T(0)={{t0}}<20$ et $T(12)={{t1}}>20$.',
           'D\'après le théorème des valeurs intermédiaires, il existe au moins un instant entre '
           '$0$ h et $12$ h où $T=20$. On ne sait pas s\'il est unique : la température a pu '
           'monter et descendre plusieurs fois.'], H_I2,
          [var('t0', '8..17'), var('t1', '23..31')]),
    choix('La température $T$ (en °C) dans une serre varie de façon continue au cours de la '
          'journée. À $0$ h, elle vaut ${{t0}}$ °C ; à $12$ h, elle vaut ${{t1}}$ °C. La '
          'température a-t-elle été égale à $20$ °C entre $0$ h et $12$ h ?',
          'On ne peut pas conclure : $20$ n\'est pas compris entre $T(0)$ et $T(12)$',
          ['Non, jamais : $20$ n\'est pas compris entre $T(0)$ et $T(12)$',
           'Oui : $T$ est continue, d\'après le théorème des valeurs intermédiaires',
           'Oui, exactement une fois'],
          ['$T(0)={{t0}}$ et $T(12)={{t1}}$ sont tous deux supérieurs à $20$ : le théorème des '
           'valeurs intermédiaires ne s\'applique pas avec $k=20$.',
           'Il ne permet pas non plus de dire « jamais » : la température a pu descendre '
           'sous $20$ °C pendant la nuit, puis remonter.'], H_I2,
          [var('t0', '21..25'), var('t1', '24..31')]),
]
ecrire('I2-probleme-temperature-a-t-elle-valu-20-degres', modele(
    'Problème : la température a-t-elle valu 20 °C ?',
    'Température continue, deux relevés : le TVI conclut (au moins une fois, sans unicité) ou ne '
    'conclut rien.',
    2, i2, specs_choix(0, 4, {'t0': 12, 't1': 27}) + specs_choix(1, 4, {'t0': 22, 't1': 28}), R428,
    delay=90))

# I3 — population strictement croissante, seuil atteint une seule fois (TSPE-430)
def pop(t):
    return '{{eval:round(n0*exp(r*' + str(t) + '/100))}}'


LIGNES_I3 = ''.join('| $' + str(t) + '$ | $' + pop(t) + '$ |\n' for t in range(0, 9))
M_I3_POP = 'Tu as recopié une population : on encadre l\'instant $t_0$, en années.'
M_I3_APRES = ('À cette année-là, la population a déjà dépassé le seuil : l\'encadrement commence '
              'l\'année d\'avant.')
M_I3_DROITE = ('La borne de droite est la première année où la population dépasse le seuil.')
i3 = [
    variation('La population d\'une ville est modélisée par $P(t)={{n0}}\\,\\mathrm{e}^{ {{rd}} t}$ '
              'habitants, où $t$ est le temps en années depuis le $1^{\\text{er}}$ janvier 2020, '
              'pour $t\\in\\left[0\\,;8\\right]$. On admet que $P$ est continue et strictement '
              'croissante. Voici quelques valeurs, arrondies à l\'unité.\n\n'
              '| $t$ | $P(t)$ |\n|---|---|\n' + LIGNES_I3 + '\nLa ville veut savoir quand sa '
              'population atteindra ${{s}}$ habitants. Combien de fois la population vaut-elle '
              '${{s}}$ habitants sur $\\left[0\\,;8\\right]$ ?' + bloc_choix([
                  'Exactement une fois : $P$ est continue, strictement croissante, et ${{s}}$ est '
                  'compris entre $P(0)$ et $P(8)$',
                  'Au moins une fois, sans qu\'on puisse savoir combien',
                  'Une fois par année du tableau',
                  'On ne peut pas savoir sans résoudre l\'équation']) + '\n\nOn note $t_0$ '
              'l\'instant où la population vaut ${{s}}$ habitants. Encadre $t_0$ entre deux '
              'nombres entiers consécutifs.\n\n$?<t_0<?$',
              [var('n0', '1000|1200|1500|2000|2500'), var('r', '4..7'),
               var('rd', '{{eval:r/100;d}}'), var('j', '1..6'),
               var('pj', '{{eval:n0*exp(r*j/100)}}'), var('pk', '{{eval:n0*exp(r*(j+1)/100)}}'),
               var('s', '{{eval:round((pj+pk)/20)*10}}')],
              [case('0'),
               case('{{j}}', [erreur('{{eval:j+1}}', M_I3_APRES, 'Encadrement décalé'),
                              erreur('{{eval:round(pj)}}', M_I3_POP, 'Population recopiée')]),
               case('{{eval:j+1}}', [erreur('{{eval:j+2}}', M_I3_DROITE, 'Encadrement décalé'),
                                     erreur('{{eval:round(pk)}}', M_I3_POP,
                                            'Population recopiée')])],
              ['$P$ est continue et strictement croissante sur $\\left[0\\,;8\\right]$, et ${{s}}$ '
               'est compris entre $P(0)$ et $P(8)$ : d\'après le corollaire du théorème des valeurs '
               'intermédiaires, la population vaut ${{s}}$ habitants **exactement une fois**.',
               'D\'après le tableau, $P({{j}})<{{s}}<P({{eval:j+1}})$ : comme $P$ est strictement '
               'croissante, $\\textcolor{{{color:primary.0}}}{ {{j}}<t_0<{{eval:j+1}} }$.',
               'La population atteint ${{s}}$ habitants au cours de l\'année '
               '${{eval:2020+j}}$.'],
              'Pour l\'unicité, pense au sens de variation de $P$ ; pour l\'encadrement, cherche '
              'dans le tableau les deux années entre lesquelles le seuil est franchi.'),
]
V_I3 = {'n0': 1500, 'r': 5, 'j': 3}  # P(3) ≈ 1742,75 ; P(4) ≈ 1832,10 → s = 1790
i3s = [
    spec('Une fois, 3 < t0 < 4', 0, ['0', '3', '4'], 'correct', V_I3),
    spec('Erreur : au moins une fois', 0, ['1', '3', '4'], 'incorrect', V_I3),
    spec('Erreur : on ne peut pas savoir', 0, ['3', '3', '4'], 'incorrect', V_I3),
    spec('Erreur : encadrement décalé', 0, ['0', '4', '5'], 'incorrect', V_I3, M_I3_APRES),
    spec('Erreur : populations recopiées', 0, ['0', '1743', '1832'], 'incorrect', V_I3, M_I3_POP),
]
ecrire('I3-probleme-population-seuil-atteint-une-fois', modele(
    'Problème : quand la population atteint-elle un seuil ?',
    'Population continue et strictement croissante : le seuil est atteint une seule fois, année '
    'encadrée à l\'aide d\'un tableau de valeurs.',
    3, i3, i3s, R430, delay=180))

# I4 — altitude d'un objet lancé (TSPE-430)
CTX_I4 = ('On lance un objet depuis le haut d\'un bâtiment. Son altitude (en mètres) à l\'instant '
          '$t$ (en secondes) est $h(t)$, pour $t\\in\\left[0\\,;{{tf}}\\right]$, où ${{tf}}$ est '
          'l\'instant où l\'objet touche le sol. On admet que $h$ est continue ; son tableau de '
          'variations est le suivant.\n\n```variation\nvariable: t\ndomain: 0, {{ts}}, {{tf}}\n\n'
          'variation: h(t)\n  0: {{h0}}, bottom\n  {{ts}}: {{hm}}, top\n  {{tf}}: 0, bottom\n'
          '```\n\n')
M_I4_MONTEE_NON = ('Pendant la montée, l\'altitude part de ${{h0}}$ m, au-dessus de ${{k}}$ m : '
                   'elle ne passe pas par ${{k}}$ m.')
M_I4_MONTEE_OUI = ('Pendant la montée aussi, l\'altitude passe de ${{h0}}$ m à ${{hm}}$ m, et '
                   '${{k}}$ est entre les deux.')
i4 = [
    variation(CTX_I4 + 'Pourquoi l\'objet passe-t-il **une seule fois** à l\'altitude ${{k}}$ m '
              'pendant la descente, c\'est-à-dire sur $\\left[{{ts}}\\,;{{tf}}\\right]$ ?'
              + bloc_choix([
                  '$h$ est continue et strictement décroissante sur $\\left[{{ts}}\\,;{{tf}}\\right]$,'
                  ' et ${{k}}$ est compris entre $h({{tf}})=0$ et $h({{ts}})={{hm}}$',
                  '$h$ est continue sur $\\left[{{ts}}\\,;{{tf}}\\right]$ et ${{k}}$ est compris '
                  'entre $0$ et ${{hm}}$',
                  '$h$ est strictement décroissante sur $\\left[{{ts}}\\,;{{tf}}\\right]$',
                  '${{k}}$ est compris entre ${{ts}}$ et ${{tf}}$'])
              + '\n\nCombien de fois, entre $0$ et ${{tf}}$ s, l\'objet est-il à l\'altitude '
              '${{k}}$ m ?\n\n$?$',
              [var('ts', '1..3'), var('d', '2..4'), var('tf', '{{eval:ts+d}}'),
               var('h0', '6..20'), var('dh', '5..30'), var('hm', '{{eval:h0+dh}}'),
               var('k', '2..40'), var('n', '{{eval:(3+sign(k-h0))/2}}')],
              [case('0'),
               case('{{n}}', [erreur('{{eval:3-n}}',
                                     '{{if:n==1|' + M_I4_MONTEE_NON + '|' + M_I4_MONTEE_OUI
                                     + '}}', 'Montée mal traitée')])],
              ['Sur $\\left[{{ts}}\\,;{{tf}}\\right]$, $h$ est continue et strictement '
               'décroissante, de ${{hm}}$ à $0$, et ${{k}}$ est compris entre $0$ et ${{hm}}$ : '
               'd\'après le corollaire du théorème des valeurs intermédiaires, l\'objet passe une '
               'seule fois à ${{k}}$ m pendant la descente.',
               'Sur $\\left[0\\,;{{ts}}\\right]$, $h$ est strictement croissante de ${{h0}}$ à '
               '${{hm}}$ : {{if:n==2|${{k}}$ est compris entre ces valeurs, l\'objet y passe '
               'aussi une fois pendant la montée.|${{k}}<{{h0}}$, l\'objet n\'y passe pas pendant '
               'la montée.}}',
               'Au total, l\'objet est à l\'altitude ${{k}}$ m '
               '$\\textcolor{{{color:primary.0}}}{ {{n}} }$ fois.'],
              'L\'unicité demande une hypothèse de plus que la continuité. Pour le nombre total, '
              'traite la montée et la descente à part.', ['k != h0', 'k < hm']),
]
V_I4 = {'ts': 2, 'd': 3, 'h0': 10, 'dh': 15, 'k': 5}  # k < h0 : une fois
V_I4b = {'ts': 2, 'd': 3, 'h0': 10, 'dh': 15, 'k': 18}  # h0 < k < hm : deux fois
i4s = [
    spec('k = 5 sous le point de départ : une fois', 0, ['0', '1'], 'correct', V_I4),
    spec('k = 18 : deux fois', 0, ['0', '2'], 'correct', V_I4b),
    spec('Erreur : monotonie oubliée', 0, ['1', '1'], 'incorrect', V_I4),
    spec('Erreur : continuité oubliée', 0, ['2', '1'], 'incorrect', V_I4),
    spec('Erreur : k comparé aux instants', 0, ['3', '1'], 'incorrect', V_I4),
    spec('Erreur : deux fois sous le départ', 0, ['0', '2'], 'incorrect', V_I4,
         'Pendant la montée, l\'altitude part de $10$ m, au-dessus de $5$ m : elle ne passe pas '
         'par $5$ m.'),
    spec('Erreur : une fois au-dessus du départ', 0, ['0', '1'], 'incorrect', V_I4b,
         'Pendant la montée aussi, l\'altitude passe de $10$ m à $25$ m, et $18$ est entre les '
         'deux.'),
]
ecrire('I4-probleme-altitude-d-un-objet-lance', modele(
    'Problème : à quels instants l\'objet est-il à une altitude donnée ?',
    'Altitude continue, strictement décroissante après le sommet : instant unique pendant la '
    'descente, puis nombre total de passages.',
    3, i4, i4s, R430, delay=180))

# =============================================================================================
# J. Encadrer une solution · Applications
# =============================================================================================

# J1 — balayage au pas 0,01 (TSPE-431)
M_J1_APRES = ('En cette valeur, $f\\left( x \\right)$ est déjà positif : $\\alpha$ est plus petit. Prends la '
              'dernière valeur où $f\\left( x \\right)$ est négatif.')
M_J1_DROITE = 'Prends la première valeur du tableau où $f\\left( x \\right)$ est positif.'
M_J1_AMPL = 'L\'encadrement demandé a pour amplitude $0{,}01$, pas $0{,}1$.'
M_J1_VAL = 'Tu as recopié une valeur de $f\\left( x \\right)$ : on encadre $\\alpha$, qui est une valeur de $x$.'


def j1_variation(nom_f, expr_tex, expr_eval, a_choix, hint):
    """Tableau de 6 valeurs au pas 0,01 à partir de a ; K arrondi au centième, entre f(x_j) et
    f(x_{j+1}) (marge d'au moins 0,008, donc le signe arrondi au millième est sûr)."""
    def fx(i):
        return expr_eval.replace('X', '(a+' + str(i) + '/100)')
    # Tableau vertical (une ligne par valeur) : à 7 colonnes, un petit téléphone cachait le
    # changement de signe hors de l'écran.
    lignes = ''.join('\n| ${{eval:a+' + str(i) + '/100;d}}$ | ${{eval:' + fx(i) + '-K;a3}}$ |'
                     for i in range(6))
    enonce = ('La fonction $f$ définie sur $\\mathbb{R}$ par $f(x)=' + expr_tex + '-{{eval:K;d}}$ '
              'est continue et strictement croissante. L\'équation $f(x)=0$ admet une unique '
              'solution $\\alpha$. Voici des valeurs de $f(x)$, arrondies au millième.\n\n'
              '| $x$ | $f(x)$ |\n|---|---|' + lignes
              + '\n\nDonne un encadrement de $\\alpha$ d\'amplitude $0{,}01$.\n\n$?<\\alpha<?$')
    variables = [var('a', a_choix), var('j', '0..4'),
                 var('K', '{{eval:round((' + fx('j') + '+' + fx('(j+1)') + ')/2, 2)}}'),
                 var('fj', '{{eval:round(' + fx('j') + '-K, 3)}}'),
                 var('fk', '{{eval:round(' + fx('(j+1)') + '-K, 3)}}')]
    return variation(
        enonce, variables,
        [case('{{eval:a+j/100;d}}', [erreur('{{eval:a+(j+1)/100}}', M_J1_APRES, 'Encadrement décalé'),
                                   erreur('{{fj}}', M_J1_VAL, 'Valeur de f recopiée')]),
         case('{{eval:a+(j+1)/100;d}}', [erreur('{{eval:a+j/100+1/10}}', M_J1_AMPL, 'Amplitude 0,1'),
                                       erreur('{{eval:a+(j+2)/100}}', M_J1_DROITE,
                                              'Encadrement décalé'),
                                       erreur('{{fk}}', M_J1_VAL, 'Valeur de f recopiée')])],
        ['D\'après le tableau, $f({{eval:a+j/100;d}})\\approx{{eval:fj;d}}<0$ et '
         '$f({{eval:a+(j+1)/100;d}})\\approx{{eval:fk;d}}>0$.',
         '$f$ est continue et strictement croissante, et $0$ est compris entre ces deux valeurs : '
         'd\'après le corollaire du théorème des valeurs intermédiaires, '
         '$\\textcolor{{{color:primary.0}}}{ {{eval:a+j/100;d}}<\\alpha<{{eval:a+(j+1)/100;d}} }$.'],
        hint)


H_J1 = ('Cherche dans le tableau l\'endroit où $f(x)$ change de signe : $\\alpha$ est entre les '
        'deux valeurs de $x$ correspondantes.')
j1 = [
    j1_variation('f', 'x^3+x', 'X^3+X', '1.1|1.2|1.3|1.4|1.5', H_J1),
    j1_variation('f', '\\mathrm{e}^x+x', 'exp(X)+X', '0.4|0.5|0.6|0.7|0.8', H_J1),
]


def j1_valeurs(a, j, f):
    K = round((f(a + j / 100) + f(a + (j + 1) / 100)) / 2 + 1e-12, 2)
    return K, round(f(a + j / 100) - K, 3), round(f(a + (j + 1) / 100) - K, 3)


# Vérification des marges (signe sûr au millième, quel que soit le sens de l'arrondi de K)
for f, choix_a in ((lambda x: x ** 3 + x, (1.1, 1.2, 1.3, 1.4, 1.5)),
                  (lambda x: math.exp(x) + x, (0.4, 0.5, 0.6, 0.7, 0.8))):
    for a in choix_a:
        for j in range(5):
            u, v = f(a + j / 100), f(a + (j + 1) / 100)
            for K in (math.floor((u + v) * 50 + 0.5) / 100, math.ceil((u + v) * 50 - 0.5) / 100):
                assert u - K <= -0.005 and v - K >= 0.005, (a, j, K, u, v)

# Spec : a = 1,2, j = 2 → f(x)=x³+x−K, K = round((1,22³+1,22+1,23³+1,23)/2, 2)
K0, FJ0, FK0 = j1_valeurs(1.2, 2, lambda x: x ** 3 + x)
K1, FJ1, FK1 = j1_valeurs(0.6, 1, lambda x: math.exp(x) + x)
S0 = {'a': '1.2', 'j': 2}
S1 = {'a': '0.6', 'j': 1}
j1s = [
    spec('1,22 < α < 1,23', 0, ['1{,}22', '1{,}23'], 'correct', S0),
    spec('Avec des points', 0, ['1.22', '1.23'], 'correct', S0),
    spec('Erreur : décalé à gauche', 0, ['1{,}23', '1{,}24'], 'incorrect', S0, M_J1_APRES),
    spec('Erreur : amplitude 0,1', 0, ['1{,}22', '1{,}32'], 'incorrect', S0, M_J1_AMPL),
    spec('Erreur : valeurs de f recopiées', 0, [dec(FJ0), dec(FK0)], 'incorrect', S0, M_J1_VAL),
    spec('0,61 < α < 0,62', 1, ['0{,}61', '0{,}62'], 'correct', S1),
    spec('Erreur : décalé à droite', 1, ['0{,}61', '0{,}63'], 'incorrect', S1, M_J1_DROITE),
    spec('Erreur : valeurs de f recopiées', 1, [dec(FJ1), dec(FK1)], 'incorrect', S1, M_J1_VAL),
]
ecrire('J1-application-balayage-au-centieme', modele(
    'Encadrer une solution par balayage au pas 0,01',
    'Tableau de valeurs au pas 0,01 d\'une fonction continue strictement croissante : '
    'encadrement d\'amplitude 0,01 de la solution de f(x) = 0.',
    2, j1, j1s, R431, delay=90, shared=DECIMAUX))

# J2 — une étape de dichotomie à la main (TSPE-431)
M_J2_MOITIE = ('{{if:fm>0|$f\\left( m \\right)$ est positif, comme $f$ à la borne de droite : $\\alpha$ est dans '
               'la moitié de gauche.|$f\\left( m \\right)$ est négatif, comme $f$ à la borne de gauche : '
               '$\\alpha$ est dans la moitié de droite.}}')
H_J2 = ('Garde la moitié aux bornes de laquelle $f$ prend des valeurs de signes contraires.')


def j2_variation(intro, variables, steps):
    enonce = (intro + '\n\nOn applique une étape de la méthode de dichotomie : le milieu de '
              '$\\left[{{a}}\\,;{{b}}\\right]$ est $m={{m}}$, et $f(m)={{fmt}}$. Dans quel intervalle '
              'd\'amplitude $0{,}5$ se trouve $\\alpha$ ?\n\n$?<\\alpha<?$')
    return variation(enonce, variables,
                     [case('{{eval:a+(1-sign(fm))/2*(m-a);d}}',
                           [erreur('{{eval:a+(1+sign(fm))/2*(m-a)}}', M_J2_MOITIE,
                                   'Mauvaise moitié')]),
                      case('{{eval:m+(1-sign(fm))/2*(b-m);d}}',
                           [erreur('{{eval:m+(1+sign(fm))/2*(b-m)}}', M_J2_MOITIE,
                                   'Mauvaise moitié')])],
                     steps, H_J2, ['fm != 0'])


STEPS_J2 = ['$f({{a}})<0$, $f({{b}})>0$ et $f(m)={{fmt}}$ {{if:fm>0|est positif : $f$ change de '
            'signe entre ${{a}}$ et $m$.|est négatif : $f$ change de signe entre $m$ et ${{b}}$.}}',
            '$f$ est continue et strictement croissante : d\'après le corollaire du théorème des '
            'valeurs intermédiaires, '
            '$\\textcolor{{{color:primary.0}}}{ {{eval:a+(1-sign(fm))/2*(m-a);d}}<\\alpha<'
            '{{eval:m+(1-sign(fm))/2*(b-m);d}} }$.']
j2 = [
    j2_variation('La fonction $f$ définie par $f(x)=x^2-{{c}}$ est continue et strictement '
                 'croissante sur $\\left[0\\,;+\\infty\\right[$. L\'équation $f(x)=0$ admet une '
                 'unique solution $\\alpha=\\sqrt{ {{c}} }$ dans $\\left[{{a}}\\,;{{b}}\\right]$, '
                 'car $f({{a}})={{eval:a^2-c}}<0$ et $f({{b}})={{eval:b^2-c}}>0$.',
                 [var('c', '2|3|5|6|7|8|10|11|12|13|14|15|17|18|19|20|21|22|23|24'),
                  var('a', '{{eval:floor(sqrt(c))}}'), var('b', '{{eval:a+1}}'),
                  var('m', '{{eval:(a+b)/2;d}}'), var('fm', '{{eval:m^2-c}}'),
                  var('fmt', '{{eval:fm;d}}')],
                 STEPS_J2),
    j2_variation('La fonction $f$ définie par $f(x)=x^3+2x-{{c}}$ est continue et strictement '
                 'croissante sur $\\mathbb{R}$. L\'équation $f(x)=0$ admet une unique solution '
                 '$\\alpha$ dans $\\left[{{a}}\\,;{{b}}\\right]$, car $f({{a}})={{eval:3-c}}<0$ et '
                 '$f({{b}})={{eval:12-c}}>0$.',
                 [var('c', '4..11'), var('a', '{{eval:1}}'), var('b', '{{eval:2}}'),
                  var('m', '{{eval:3/2;d}}'), var('fm', '{{eval:6.375-c}}'),
                  var('fmt', '{{eval:fm;d}}')],
                 STEPS_J2),
]
j2s = [
    spec('c = 7 : f(2,5) < 0 → 2,5 < α < 3', 0, ['2{,}5', '3'], 'correct', {'c': 7}),
    spec('Erreur : mauvaise moitié', 0, ['2', '2{,}5'], 'incorrect', {'c': 7},
         '$f\\left( m \\right)$ est négatif, comme $f$ à la borne de gauche : $\\alpha$ est dans la moitié de '
         'droite.'),
    spec('c = 5 : f(2,5) > 0 → 2 < α < 2,5', 0, ['2', '2{,}5'], 'correct', {'c': 5}),
    spec('Erreur : mauvaise moitié (c = 5)', 0, ['2{,}5', '3'], 'incorrect', {'c': 5},
         '$f\\left( m \\right)$ est positif, comme $f$ à la borne de droite : $\\alpha$ est dans la moitié de '
         'gauche.'),
    spec('c = 9 : f(1,5) < 0 → 1,5 < α < 2', 1, ['1{,}5', '2'], 'correct', {'c': 9}),
    spec('c = 5 : f(1,5) > 0 → 1 < α < 1,5', 1, ['1', '1{,}5'], 'correct', {'c': 5}),
    spec('Erreur : mauvaise moitié (c = 5)', 1, ['1{,}5', '2'], 'incorrect', {'c': 5},
         '$f\\left( m \\right)$ est positif, comme $f$ à la borne de droite : $\\alpha$ est dans la moitié de '
         'gauche.'),
]
ecrire('J2-application-une-etape-de-dichotomie', modele(
    'Une étape de dichotomie à la main',
    'Le signe de f au milieu de l\'intervalle donne la moitié qui contient la solution : '
    'intervalle suivant de la dichotomie.',
    2, j2, j2s, R431, delay=90, shared=DECIMAUX))

# J3 — arrondi au centième à partir du signe au milieu (TSPE-431)
M_J3_MILIEU = 'Tu as donné le milieu de l\'encadrement : on demande un arrondi au centième.'
M_J3_AUTRE = ('{{if:s>0|$f$ est positive au milieu, donc $\\alpha$ est dans la moitié de gauche de '
              'l\'encadrement.|$f$ est négative au milieu, donc $\\alpha$ est dans la moitié de '
              'droite de l\'encadrement.}}')
M_J3_AUTRE_D = ('{{if:s>0|$f$ est positive au milieu et décroissante, donc $\\alpha$ est dans la '
                'moitié de droite de l\'encadrement.|$f$ est négative au milieu et décroissante, '
                'donc $\\alpha$ est dans la moitié de gauche de l\'encadrement.}}')


def j3_variation(sens, msg_autre):
    # croissante : f(milieu) > 0 → α < milieu → arrondi = borne gauche
    gauche = '(1+sign(s))/2' if sens == 'croissante' else '(1-sign(s))/2'
    attendu = '{{eval:(n+1-' + gauche + ')/100;d}}'
    autre = '{{eval:(n+' + gauche + ')/100}}'
    return variation(
        'La fonction $f$ est continue et strictement ' + sens + ' sur $\\mathbb{R}$, et '
        'l\'équation $f(x)=0$ admet une unique solution $\\alpha$, avec '
        '${{eval:n/100;d}}<\\alpha<{{eval:(n+1)/100;d}}$.\n\nOn calcule $f({{eval:(2*n+1)/200;d}})$ '
        'et on trouve un nombre {{if:s>0|strictement positif|strictement négatif}}.\n\n'
        'Donne l\'arrondi de $\\alpha$ au centième.\n\n$?$',
        [var('n', '101..299'), var('s', '-1|1')],
        [case(attendu, [erreur(autre, msg_autre, 'Mauvaise moitié'),
                        erreur('{{eval:(2*n+1)/200}}', M_J3_MILIEU, 'Milieu donné')])],
        ['${{eval:(2*n+1)/200;d}}$ est le milieu de l\'encadrement. $f$ est strictement ' + sens
         + ' et $f({{eval:(2*n+1)/200;d}})$ est {{if:s>0|positif|négatif}}, alors que '
         '$f(\\alpha)=0$ : '
         + ('{{if:s>0|$\\alpha<{{eval:(2*n+1)/200;d}}$|$\\alpha>{{eval:(2*n+1)/200;d}}$}}'
            if sens == 'croissante' else
            '{{if:s>0|$\\alpha>{{eval:(2*n+1)/200;d}}$|$\\alpha<{{eval:(2*n+1)/200;d}}$}}') + '.',
         '$\\alpha$ est donc plus proche de $' + attendu + '$ : son arrondi '
         'au centième est $\\textcolor{{{color:primary.0}}}{' + attendu + '}$.'],
        'Compare le signe de $f$ au milieu avec celui de $f(\\alpha)=0$ : de quel côté du milieu '
        'se trouve $\\alpha$ ?',
        ['floor(n/10)*10 != n', 'floor((n+1)/10)*10 != n+1'])


j3 = [j3_variation('croissante', M_J3_AUTRE), j3_variation('décroissante', M_J3_AUTRE_D)]
j3s = [
    spec('Croissante, f(1,235) > 0 → 1,23', 0, '1{,}23', 'correct', {'n': 123, 's': 1}),
    spec('Erreur : mauvaise moitié', 0, '1{,}24', 'incorrect', {'n': 123, 's': 1},
         '$f$ est positive au milieu, donc $\\alpha$ est dans la moitié de gauche de '
         'l\'encadrement.'),
    spec('Erreur : milieu donné', 0, '1{,}235', 'incorrect', {'n': 123, 's': 1}, M_J3_MILIEU),
    spec('Croissante, f(1,235) < 0 → 1,24', 0, '1{,}24', 'correct', {'n': 123, 's': -1}),
    spec('Erreur : troncature', 0, '1{,}23', 'incorrect', {'n': 123, 's': -1},
         '$f$ est négative au milieu, donc $\\alpha$ est dans la moitié de droite de '
         'l\'encadrement.'),
    spec('Décroissante, f(2,575) > 0 → 2,58', 1, '2{,}58', 'correct', {'n': 257, 's': 1}),
    spec('Erreur : sens oublié', 1, '2{,}57', 'incorrect', {'n': 257, 's': 1},
         '$f$ est positive au milieu et décroissante, donc $\\alpha$ est dans la moitié de droite '
         'de l\'encadrement.'),
    spec('Décroissante, f(2,575) < 0 → 2,57', 1, '2{,}57', 'correct', {'n': 257, 's': -1}),
]
ecrire('J3-application-arrondi-au-centieme', modele(
    'Arrondi au centième d\'une solution',
    'D\'un encadrement d\'amplitude 0,01 et du signe de f au milieu, déduire l\'arrondi au '
    'centième de la solution (fonction croissante ou décroissante).',
    2, j3, j3s, R431, delay=60, shared=DECIMAUX))

# =============================================================================================
# K. Encadrer une solution · Algorithmes
# =============================================================================================

# K1 — nombre d'étapes de dichotomie (TSPE-433)
M_K1_DIX = 'Une étape divise l\'amplitude par $2$, pas par $10$.'
M_K1_MOINS = ('Avec une étape de moins, l\'amplitude est encore trop grande : vérifie la '
              'précision obtenue.')
H_K1 = ('Après $n$ étapes, l\'amplitude de l\'intervalle a été divisée par $2^n$ : cherche le '
        'plus petit $n$ qui la rend assez petite.')


def k1_n(L, p):
    n = 0
    while L / 2 ** n > 10 ** (-p):
        n += 1
    return n


for L in range(1, 6):
    for p in range(1, 5):
        assert math.ceil(math.log2(L * 10 ** p)) == k1_n(L, p), (L, p)

K1_NOMBRE = '{{eval:ceil(ln(L*10^p)/ln(2))}}'
k1 = [
    variation('On applique la méthode de dichotomie à une fonction continue et strictement '
              'monotone, en partant de l\'intervalle $\\left[{{a}}\\,;{{eval:a+1}}\\right]$. À '
              'chaque étape, on coupe l\'intervalle en deux et on garde la moitié qui contient la '
              'solution.\n\nCombien d\'étapes faut-il au minimum pour obtenir un encadrement '
              'd\'amplitude inférieure ou égale à $10^{-{{p}}}$ ?\n\n$?$',
              [var('a', '0..3'), var('p', '1..4'), var('L', '{{eval:1}}'), var('nb', K1_NOMBRE)],
              [case('{{nb}}', [erreur('{{p}}', M_K1_DIX, 'Division par 10'),
                               erreur('{{eval:nb-1}}', M_K1_MOINS, 'Une étape de moins')])],
              ['Au départ, l\'amplitude vaut $1$ ; après $n$ étapes, elle vaut '
               '$\\dfrac{1}{2^n}$.',
               'On cherche le plus petit $n$ tel que $\\dfrac{1}{2^n}\\leqslant10^{-{{p}}}$, '
               'c\'est-à-dire $2^n\\geqslant{{eval:10^p}}$.',
               '$2^{ {{eval:nb-1}} }={{eval:2^(nb-1)}}<{{eval:10^p}}$ et '
               '$2^{ {{nb}} }={{eval:2^nb}}\\geqslant{{eval:10^p}}$ : il faut '
               '$\\textcolor{{{color:primary.0}}}{ {{nb}} }$ étapes.'], H_K1),
    variation('On applique la méthode de dichotomie à une fonction continue et strictement '
              'monotone, en partant de l\'intervalle $\\left[{{a}}\\,;{{eval:a+L}}\\right]$. À '
              'chaque étape, on coupe l\'intervalle en deux et on garde la moitié qui contient la '
              'solution.\n\nCombien d\'étapes faut-il au minimum pour obtenir un encadrement '
              'd\'amplitude inférieure ou égale à $10^{-{{p}}}$ ?\n\n$?$',
              [var('a', '-2..2'), var('L', '3..5'), var('p', '1..3'), var('nb', K1_NOMBRE),
               var('nb0', '{{eval:ceil(ln(10^p)/ln(2))}}')],
              [case('{{nb}}', [erreur('{{p}}', M_K1_DIX, 'Division par 10'),
                               erreur('{{eval:nb-1}}', M_K1_MOINS, 'Une étape de moins'),
                               erreur('{{nb0}}',
                                      'L\'intervalle de départ a pour amplitude ${{L}}$, pas $1$.',
                                      'Amplitude de départ oubliée')])],
              ['Au départ, l\'amplitude vaut ${{L}}$ ; après $n$ étapes, elle vaut '
               '$\\dfrac{ {{L}} }{2^n}$.',
               'On cherche le plus petit $n$ tel que $\\dfrac{ {{L}} }{2^n}\\leqslant10^{-{{p}}}$, '
               'c\'est-à-dire $2^n\\geqslant{{eval:L*10^p}}$.',
               '$2^{ {{eval:nb-1}} }={{eval:2^(nb-1)}}<{{eval:L*10^p}}$ et '
               '$2^{ {{nb}} }={{eval:2^nb}}\\geqslant{{eval:L*10^p}}$ : il faut '
               '$\\textcolor{{{color:primary.0}}}{ {{nb}} }$ étapes.'], H_K1, ['nb - 1 != nb0']),
    variation('On considère la fonction Python suivante.\n\n```python\ndef etapes(L, p):\n'
              '    n = 0\n    while L > 10**(-p):\n        L = L / 2\n        n = n + 1\n'
              '    return n\n```\n\nDans la méthode de dichotomie, `L` est l\'amplitude de '
              'l\'intervalle de départ. Que renvoie l\'appel `etapes({{L}}, {{p}})` ?\n\n$?$',
              [var('L', '1..5'), var('p', '1..3'), var('nb', K1_NOMBRE)],
              [case('{{nb}}', [erreur('{{p}}', M_K1_DIX, 'Division par 10'),
                               erreur('{{eval:nb-1}}', 'La boucle s\'arrête seulement quand `L` '
                                      'est inférieur ou égal à la précision : compte le dernier '
                                      'tour.', 'Dernier tour oublié')])],
              ['La boucle divise `L` par $2$ tant que `L` est strictement plus grand que '
               '$10^{-{{p}}}$, et compte les tours dans `n`.',
               'Après $n$ tours, `L` vaut $\\dfrac{ {{L}} }{2^n}$ : la boucle s\'arrête au premier '
               '$n$ tel que $2^n\\geqslant{{eval:L*10^p}}$.',
               '$2^{ {{eval:nb-1}} }={{eval:2^(nb-1)}}<{{eval:L*10^p}}$ et '
               '$2^{ {{nb}} }={{eval:2^nb}}\\geqslant{{eval:L*10^p}}$ : la fonction renvoie '
               '$\\textcolor{{{color:primary.0}}}{ {{nb}} }$.'],
              'Fais tourner la boucle à la main en notant `L` et `n`, ou cherche le plus petit $n$ '
              'tel que `L` divisé par $2^n$ ne dépasse plus la précision.'),
]
k1s = [
    spec('[a ; a+1], 10⁻² : 7 étapes', 0, '7', 'correct', {'a': 1, 'p': 2}),
    spec('Erreur : division par 10', 0, '2', 'incorrect', {'a': 1, 'p': 2}, M_K1_DIX),
    spec('Erreur : une étape de moins', 0, '6', 'incorrect', {'a': 1, 'p': 2}, M_K1_MOINS),
    spec('10⁻³ : 10 étapes', 0, '10', 'correct', {'a': 0, 'p': 3}),
    spec('Amplitude 3, 10⁻² : 9 étapes', 1, '9', 'correct', {'a': 1, 'L': 3, 'p': 2}),
    spec('Erreur : amplitude de départ oubliée', 1, '7', 'incorrect', {'a': 1, 'L': 3, 'p': 2},
         'L\'intervalle de départ a pour amplitude $3$, pas $1$.'),
    spec('Erreur : une étape de moins', 1, '8', 'incorrect', {'a': 1, 'L': 3, 'p': 2}, M_K1_MOINS),
    spec('etapes(2, 2) = 8', 2, '8', 'correct', {'L': 2, 'p': 2}),
    spec('Erreur : dernier tour oublié', 2, '7', 'incorrect', {'L': 2, 'p': 2},
         'La boucle s\'arrête seulement quand `L` est inférieur ou égal à la précision : compte le '
         'dernier tour.'),
    spec('Erreur : division par 10', 2, '2', 'incorrect', {'L': 2, 'p': 2}, M_K1_DIX),
]
ecrire('K1-algorithme-nombre-d-etapes-de-dichotomie', modele(
    'Dichotomie : combien d\'étapes pour une précision donnée ?',
    'Nombre minimal d\'étapes de dichotomie pour une amplitude inférieure ou égale à 10⁻ᵖ, '
    'à partir de [a ; b], et lecture d\'une fonction Python qui le calcule.',
    2, k1, k1s, R433, delay=90))

print(len(MODELES), 'modèles écrits dans', DOSSIER)
